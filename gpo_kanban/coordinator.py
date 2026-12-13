"""Apply Android and Fedora drafts on the coordinator for a dedicated workspace."""

import argparse
import base64
import binascii
import fcntl
import hashlib
import json
import re
import signal
import sys
import time
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from uuid import uuid4

from .markdown import Board
from .storage import atomic_write, read

MARKER = "gpo-kanban-coordinator.json"
PROTOCOL = 1
MAX_BOARD = 4 * 1024 * 1024
MAX_REQUEST = ((MAX_BOARD + 2) // 3) * 4 + 4096
IDENTIFIER = re.compile(r"[0-9a-f]{32}")
DIGEST = re.compile(r"[0-9a-f]{64}")
REQUEST_FILE = re.compile(r"draft-([0-9a-f]{32})\.json")
READY = b"Coordinatore in esecuzione."


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(data):
    return json.dumps(data, sort_keys=True, ensure_ascii=False).encode("utf-8")


def bounded_read(path, limit):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError(f"{path.name} non è un file regolare")
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"{path.name} supera il limite previsto")
    return data


def write_once(path, data):
    if read(path) != data:
        atomic_write(path, data, None, durable=True)


@dataclass(frozen=True)
class Proposal:
    identifier: str
    board: str
    base: str
    draft: bytes
    raw: bytes

    @classmethod
    def parse(cls, raw, workspace):
        payload = json.loads(raw)
        if not isinstance(payload, dict) or payload.get("workspace") != workspace:
            raise ValueError("Richiesta di un altro spazio di lavoro")
        identifier = payload.get("id")
        name = payload.get("board")
        base = payload.get("base")
        if not isinstance(identifier, str) or not IDENTIFIER.fullmatch(identifier):
            raise ValueError("Identificativo della bozza non valido")
        if not isinstance(name, str) or not valid_board_name(name):
            raise ValueError("Nome della board non valido")
        if not isinstance(base, str) or not DIGEST.fullmatch(base):
            raise ValueError("Impronta della base non valida")
        try:
            draft = base64.b64decode(payload["draft"], validate=True)
        except (KeyError, binascii.Error, TypeError, ValueError) as error:
            raise ValueError("Contenuto della bozza non valido") from error
        if not draft or len(draft) > MAX_BOARD:
            raise ValueError("Dimensione della bozza non valida")
        Board.parse(draft.decode("utf-8"))
        return cls(identifier, name, base, draft, raw)


def valid_board_name(name):
    return (len(name.encode("utf-8")) <= 255 and name.lower().endswith(".md")
            and not name.startswith(".") and ".sync-conflict-" not in name
            and all(character not in name for character in ("/", "\\", "\x00")))


def workspace_marker(root, role):
    path = root / MARKER
    if path.is_symlink():
        raise ValueError("Marcatore simbolico non consentito")
    if not path.exists():
        return None
    content = json.loads(bounded_read(path, 1024))
    if (not isinstance(content, dict) or content.get("protocol") != PROTOCOL
            or content.get("role") != role or not isinstance(content.get("workspace"), str)
            or not IDENTIFIER.fullmatch(content["workspace"])):
        raise ValueError(f"Cartella {role} non associata correttamente")
    return content["workspace"]


@dataclass(frozen=True)
class Workspace:
    boards: Path
    identifier: str
    state_root: Path | None = None

    @property
    def state(self):
        return (self.state_root or self.boards.parent) / f".gpo-kanban-{self.identifier}"

    def binding(self, exchange):
        # The prototype mounted Prova-NAS directly under /data.
        if self.state_root and self.boards.parent.name == "Prova-NAS":
            legacy = encode({"boards": "/data/Board", "exchange": "/data/Scambio"})
            if read(self.state / "binding.json") == legacy:
                return legacy
        return encode({"boards": str(self.boards), "exchange": str(exchange)})

    @contextmanager
    def transaction(self):
        try:
            binding = json.loads(bounded_read(self.state / "binding.json", 32768))
        except FileNotFoundError:
            binding = None
        except ValueError as error:
            raise OSError("Configurazione locale del coordinatore illeggibile") from error
        if self.state_root:
            valid = encode(binding) == self.binding(self.boards.parent / "Scambio")
        else:
            valid = isinstance(binding, dict) and binding.get("boards") == str(self.boards)
        if not valid:
            raise OSError("Il percorso della board non coincide con la registrazione privata.")
        with (self.state / "lock").open("a") as stream:
            flags = fcntl.LOCK_EX
            if self.state_root:
                flags |= fcntl.LOCK_NB
            fcntl.flock(stream, flags)
            try:
                self.recover()
            except ValueError as error:
                raise OSError("La bozza da recuperare dal giornale del coordinatore è illeggibile") from error
            yield

    def recover(self):
        pending = self.state / "pending.json"
        if pending.exists():
            self.finish(Proposal.parse(bounded_read(pending, MAX_REQUEST), self.identifier))
            pending.unlink()

    def finish(self, proposal):
        receipt = self.state / f"result-{proposal.identifier}.json"
        previous = read(receipt)
        if previous is not None:
            recorded = json.loads(previous)
            if not isinstance(recorded, dict) or recorded.get("request") != digest(proposal.raw):
                raise ValueError("Identificativo già usato per una bozza diversa")
            return previous
        board = self.boards / proposal.board
        current = None
        if not board.is_symlink() and board.is_file():
            try:
                current = bounded_read(board, MAX_BOARD)
            except ValueError:
                pass
        status = "conflict"
        if current == proposal.draft:
            status = "applied"
        elif current is not None and digest(current) == proposal.base:
            atomic_write(board, proposal.draft, current, durable=True)
            status = "applied"
        data = encode({"workspace": self.identifier, "id": proposal.identifier,
                       "board": proposal.board, "request": digest(proposal.raw), "status": status})
        write_once(receipt, data)
        return data

    def apply(self, proposal):
        receipt = self.state / f"result-{proposal.identifier}.json"
        if receipt.exists():
            return self.finish(proposal)
        pending = self.state / "pending.json"
        write_once(pending, proposal.raw)
        data = self.finish(proposal)
        pending.unlink()
        return data


@contextmanager
def board_transaction(boards):
    try:
        identifier = workspace_marker(boards, "boards")
    except (ValueError, UnicodeError) as error:
        raise OSError("Configurazione del coordinatore illeggibile") from error
    if identifier is None:
        yield False
    else:
        with Workspace(boards, identifier).transaction():
            yield True


def setup(boards, exchange, state_root=None, *, request_id=None):
    if boards == exchange or boards in exchange.parents or exchange in boards.parents:
        raise ValueError("Usa due cartelle di prova distinte e non annidate")
    if not boards.is_dir() or not exchange.is_dir():
        raise ValueError("Crea prima le due cartelle di prova")
    board_id = workspace_marker(boards, "boards")
    exchange_id = workspace_marker(exchange, "exchange")
    identifier = board_id or exchange_id or uuid4().hex
    if board_id and exchange_id and board_id != exchange_id:
        raise ValueError("Le due cartelle appartengono a prove diverse")
    workspace = Workspace(boards, identifier, state_root)
    binding = workspace.binding(exchange)
    if board_id or exchange_id:
        if read(workspace.state / "binding.json") != binding:
            raise ValueError("Le cartelle sono già associate a un altro coordinatore")
    else:
        workspace.state.mkdir(mode=0o700, exist_ok=True)
        if state_root:
            if request_id:
                write_once(workspace.state / "first-request", request_id.encode("ascii"))
            write_once(workspace.state / "initializing.json", binding)
        write_once(workspace.state / "binding.json", binding)
    publish_markers(workspace, exchange)
    return workspace


def publish_markers(workspace, exchange):
    for root, role in ((exchange, "exchange"), (workspace.boards, "boards")):
        if (root / MARKER).is_symlink():
            raise ValueError("Marcatore simbolico non consentito")
        write_once(root / MARKER, encode({"protocol": PROTOCOL, "workspace": workspace.identifier, "role": role}))
    if workspace.state_root:
        (workspace.state / "initializing.json").unlink(missing_ok=True)


def poll(workspace, exchange):
    for path in sorted(exchange.glob("draft-*.json")):
        match = REQUEST_FILE.fullmatch(path.name)
        if not match or path.is_symlink():
            continue
        try:
            proposal = Proposal.parse(bounded_read(path, MAX_REQUEST), workspace.identifier)
            if proposal.identifier != match[1]:
                raise ValueError("Identificativo della bozza diverso dal nome del file")
            with workspace.transaction():
                receipt = workspace.apply(proposal)
                result = exchange / f"result-{proposal.identifier}.json"
                if result.is_symlink():
                    raise ValueError("Ricevuta simbolica non consentita")
                if not result.exists():
                    write_once(result, receipt)
                    print(f"{proposal.board}: {json.loads(receipt)['status']}", flush=True)
                elif bounded_read(result, 2048) != receipt:
                    source = "sul NAS" if workspace.state_root else "dal coordinatore locale"
                    raise ValueError(f"L'esito sincronizzato è diverso da quello registrato {source}")
        except (OSError, ValueError) as error:
            print(f"{path.name}: {error}", file=sys.stderr)


def run(workspace, exchange, once):
    stopping = False

    def request_stop(_signum, _frame):
        nonlocal stopping
        stopping = True

    with (workspace.state / "coordinator.lock").open("a") as stream:
        try:
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            raise ValueError("Un coordinatore è già attivo per queste cartelle.") from error
        signal.signal(signal.SIGTERM, request_stop)
        if not once:
            print(READY.decode("utf-8"), flush=True)
        while not stopping:
            poll(workspace, exchange)
            if once or stopping:
                break
            time.sleep(2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--boards", type=Path, required=True, help="cartella delle board di prova su Fedora")
    parser.add_argument("--exchange", type=Path, required=True, help="cartella separata per bozze ed esiti")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--init", action="store_true", help="associa le due cartelle di prova e termina")
    mode.add_argument("--once", action="store_true", help="elabora una volta le richieste disponibili")
    options = parser.parse_args()
    boards, exchange = options.boards.resolve(), options.exchange.resolve()
    try:
        workspace = setup(boards, exchange) if options.init else existing_workspace(boards, exchange)
        if options.init:
            print("Cartelle di prova associate.")
            return 0
        run(workspace, exchange, options.once)
        return 0
    except KeyboardInterrupt:
        return 0
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


def existing_workspace(boards, exchange, state_root=None):
    identifier = workspace_marker(boards, "boards")
    if identifier is None or workspace_marker(exchange, "exchange") != identifier:
        raise ValueError("Associa prima le due cartelle di prova con --init")
    workspace = Workspace(boards, identifier, state_root)
    if read(workspace.state / "binding.json") != workspace.binding(exchange):
        raise ValueError("La coppia non corrisponde alla registrazione privata del coordinatore")
    return workspace


def bound_exchange(boards):
    identifier = workspace_marker(boards, "boards")
    if identifier is None:
        raise ValueError("Usa Strumenti → Inizializza cartelle del coordinatore… (oppure --init da terminale).")
    workspace = Workspace(boards, identifier)
    binding_path = workspace.state / "binding.json"
    if not binding_path.is_file():
        raise ValueError("Scegli la cartella Board sul Fedora che ha associato le cartelle.")
    binding = json.loads(bounded_read(binding_path, 32768))
    exchange = binding.get("exchange") if isinstance(binding, dict) else None
    if not isinstance(exchange, str) or not Path(exchange).is_absolute():
        raise ValueError("Configurazione locale del coordinatore illeggibile.")
    path = Path(exchange)
    if not path.is_dir():
        raise ValueError(f"Cartella Scambio non disponibile: {path}")
    existing_workspace(boards, path)
    return path


if __name__ == "__main__":
    sys.exit(main())
