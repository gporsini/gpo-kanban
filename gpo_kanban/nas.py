"""One NAS service for explicitly paired Board/Scambio directories."""

import fcntl
import json
import os
import signal
import sys
import time
from contextlib import contextmanager
from pathlib import Path

from .association import respond
from .coordinator import (IDENTIFIER, MARKER, READY, Workspace, bounded_read,
                          existing_workspace, poll, publish_markers)


@contextmanager
def exclusive(path):
    with path.open("a") as stream:
        fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def registrations(root, state):
    """Index private bindings, including the original single-pair layout."""
    pairs = {}
    for folder in state.glob(".gpo-kanban-*"):
        identifier = folder.name.removeprefix(".gpo-kanban-")
        if not IDENTIFIER.fullmatch(identifier) or folder.is_symlink():
            continue
        try:
            binding = json.loads(bounded_read(folder / "binding.json", 32768))
            boards = Path(binding["boards"])
            if boards == Path("/data/Board"):
                boards = root / "Prova-NAS" / "Board"
            if boards.name != "Board" or not boards.is_relative_to(root) or ".." in boards.parts:
                continue
            if boards.parent in pairs:
                report(f"Associazioni duplicate per {boards.parent}")
                pairs[boards.parent] = None
            else:
                pairs[boards.parent] = identifier
        except (OSError, ValueError, TypeError, KeyError) as error:
            print(f"{folder.name}: {error}", file=sys.stderr)
    return pairs


def prepare(root, state=None, registered=None):
    boards, exchange = root / "Board", root / "Scambio"
    if root.is_symlink() or any(p.is_symlink() or not p.is_dir() for p in (boards, exchange)):
        raise ValueError("Servono directory reali Board e Scambio")
    if registered:
        workspace = Workspace(boards, registered, state)
        journal = workspace.state / "initializing.json"
        if journal.exists():
            binding = workspace.binding(exchange)
            if (bounded_read(journal, 32768) != binding or
                    bounded_read(workspace.state / "binding.json", 32768) != binding):
                raise ValueError("Registrazione interrotta non coerente")
            publish_markers(workspace, exchange)
    if (boards / MARKER).exists() or (exchange / MARKER).exists():
        workspace = existing_workspace(boards, exchange, state)
        if state and registered != workspace.identifier:
            raise ValueError("Identità diversa da quella registrata")
        return workspace
    if registered or (state is None and any(root.glob(".gpo-kanban-*"))):
        raise ValueError("Marcatori mancanti per una coppia già registrata")
    if any(not item.name.startswith("init-") for item in exchange.iterdir()):
        raise ValueError("Scambio contiene dati senza associazione")
    return respond(boards, exchange, None, state)


def candidates(root):
    # Never descend into board data, exchange payloads or Syncthing metadata.
    for directory, names, _ in os.walk(root, followlinks=False, onerror=report):
        pair = Path(directory)
        if "Board" in names and "Scambio" in names:
            yield pair
        names[:] = [name for name in names if not name.startswith(".")
                    and name not in ("Board", "Scambio", "@eaDir")]


def report(error):
    print(error, file=sys.stderr, flush=True)


def scan(root, state):
    pairs = registrations(root, state)
    for pair in candidates(root):
        try:
            if pair.resolve(strict=True) != pair or not pair.is_relative_to(root):
                raise ValueError("Percorso esterno o simbolico")
            exchange = pair / "Scambio"
            if pair in pairs and pairs[pair] is None:
                continue
            if exchange.is_symlink() or (pair / "Board").is_symlink():
                continue
            if pair not in pairs and not any(exchange.glob("init-*.json")):
                continue
            workspace = prepare(pair, state, pairs.get(pair))
            if workspace is None:
                continue
            with exclusive(workspace.state / "coordinator.lock"):
                with workspace.transaction():
                    pass  # Recover an interrupted write even if its draft has gone offline.
                respond(workspace.boards, exchange, workspace, state)
                poll(workspace, exchange)
            if pair not in pairs:
                print(f"Associazione registrata: {pair.relative_to(root)}", flush=True)
        except (OSError, ValueError, RuntimeError) as error:
            report(f"{pair}: {error}")


@contextmanager
def root_lock(root):
    # A second container may point at the same share with a different state volume.
    descriptor = os.open(root, os.O_DIRECTORY | os.O_RDONLY)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield
    finally:
        os.close(descriptor)


def main():
    root, state = Path("/kanban"), Path("/data")
    mounts = {line.split()[4] for line in Path("/proc/self/mountinfo").read_text().splitlines()}
    if not {str(root), str(state)} <= mounts:
        raise SystemExit("Verificare i volumi /kanban e /data")
    stopping = False

    def stop(_signum, _frame):
        nonlocal stopping
        stopping = True

    signal.signal(signal.SIGTERM, stop)
    try:
        with exclusive(state / "service.lock"), root_lock(root):
            print(READY.decode(), flush=True)
            while not stopping:
                scan(root, state)
                if not stopping:
                    time.sleep(2)
    except BlockingIOError as error:
        raise SystemExit("Coordinatore già attivo per questo stato.") from error


if __name__ == "__main__":
    main()
