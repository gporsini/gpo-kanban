"""One immutable request in transit and one editable local snapshot per replica."""

import base64
import json
import os
from pathlib import Path
from uuid import uuid4

from .coordinator import (MARKER, MAX_BOARD, Proposal, Workspace, bounded_read, digest,
                          encode, workspace_marker, write_once)
from .storage import atomic_write, read


def pending_file(path):
    state = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state")
    return state / "gpo-kanban" / "pending" / (digest(os.fsencode(path)) + ".json")


def replica(path):
    if path is None:
        return None
    boards = path.parent
    try:
        key = workspace_marker(boards, "boards")
    except ValueError as exc:
        raise OSError("Marcatore Board non valido") from exc
    if not key:
        if pending_file(path).exists() or (boards.name == "Board" and (
                (boards.parent / "Scambio" / MARKER).exists() or any(boards.glob("init-*.json")))):
            raise OSError("Associazione in attesa. Attendi il marcatore Board prima di modificare.")
        return None
    if (Workspace(boards, key).state / "binding.json").exists():
        return None
    return Outbox(path, key)


def b64(data):
    return base64.b64encode(data).decode("ascii")


class Outbox:
    def __init__(self, path, key):
        self.path = path
        self.key = key
        self.exchange = path.parent.parent / "Scambio"
        self.file = pending_file(path)
        self.raw = read(self.file)
        self.request = self.latest = None
        self.status = "Board coordinata dal NAS."
        if self.raw is not None:
            try:
                payload = json.loads(self.raw)
                self.request = Proposal.parse(encode(payload["request"]), key)
                self.latest = base64.b64decode(payload["latest"], validate=True)
                if self.request.board != path.name or not 0 < len(self.latest) <= MAX_BOARD:
                    raise ValueError()
            except (KeyError, TypeError, ValueError) as exc:
                raise OSError("Bozza locale non valida o associazione cambiata.") from exc
            self.status = "Bozza locale recuperata. In attesa del NAS."

    def queue(self, data, base, *, advance=False):
        if not 0 < len(data) <= MAX_BOARD:
            raise OSError("La bozza deve essere compresa tra 1 byte e 4 MiB.")
        try:
            request = (None if advance else self.request) or Proposal.parse(encode(dict(
                workspace=self.key, board=self.path.name, id=uuid4().hex,
                base=digest(base), draft=b64(data))), self.key)
        except ValueError as exc:
            raise OSError(str(exc)) from exc
        raw = encode(dict(request=json.loads(request.raw), latest=b64(data)))
        self.file.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
        atomic_write(self.file, raw, self.raw, durable=True)
        self.raw, self.request, self.latest = raw, request, data
        self.status = "Bozza salvata. In attesa del NAS."

    def clear(self):
        if read(self.file) != self.raw:
            raise OSError("Bozza modificata da un’altra finestra.")
        self.file.unlink()
        self.raw = self.request = self.latest = None

    def poll(self):
        req = self.request
        try:
            if workspace_marker(self.path.parent, "boards") != self.key or (
                    workspace_marker(self.exchange, "exchange") != self.key):
                raise ValueError("Verificare le cartelle Board e Scambio.")
            result = self.exchange / f"result-{req.identifier}.json"
            if not result.exists():
                write_once(self.exchange / f"draft-{req.identifier}.json", req.raw)
                self.status = "Bozza salvata. In attesa del NAS."
                return
            receipt = json.loads(bounded_read(result, 2048))
            expected = dict(workspace=self.key, id=req.identifier, board=req.board,
                            request=digest(req.raw))
            if not isinstance(receipt, dict) or any(receipt.get(k) != v for k, v in expected.items()):
                raise ValueError("Ricevuta incoerente.")
            if receipt.get("status") == "conflict":
                self.status = "Conflitto sul NAS. Salva una copia fuori da Board o ricarica."
                return "conflict"
            if receipt.get("status") != "applied":
                raise ValueError("Esito non valido.")
            if self.latest != req.draft:
                self.queue(self.latest, req.draft, advance=True)
                return self.poll()
            current = read(self.path)
            if current != req.draft:
                self.status = "Bozza applicata dal NAS. Attendo la replica della board."
                if current is not None and digest(current) != req.base:
                    self.status = "Bozza applicata. La replica è diversa. Ricarica o salva una copia."
                    return "conflict"
                return
            self.clear()
            self.status = "Bozza applicata dal NAS."
            return "applied"
        except (ValueError, OSError) as exc:
            self.status = f"Bozza conservata localmente. Nuovo tentativo automatico. {exc}"
