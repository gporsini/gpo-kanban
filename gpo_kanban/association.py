"""Pair only sibling directories, never a path supplied by a client."""

import json
import time
from uuid import uuid4

from .coordinator import (IDENTIFIER, bounded_read, encode, existing_workspace,
                          setup, workspace_marker, write_once)

TIMEOUT = 180


def validate(boards, exchange):
    if (boards.is_symlink() or exchange.is_symlink() or boards.name != "Board" or exchange.name != "Scambio" or
            boards.parent != exchange.parent or not boards.is_dir() or not exchange.is_dir()):
        raise ValueError("Scegli Board e Scambio nella stessa cartella.")
    key = workspace_marker(boards, "boards")
    if workspace_marker(exchange, "exchange") != key:
        raise ValueError("Associazioni diverse o incomplete.")
    return key


def request_pair(boards, exchange):
    key = validate(boards, exchange)
    token = uuid4().hex
    expires = int(time.time()) + TIMEOUT
    data = encode(dict(id=token, workspace=key, expires=expires))
    for folder in (boards, exchange):
        write_once(folder / f"init-{token}.json", data)
    return token, expires


def confirmed(boards, exchange, token):
    result = exchange / f"paired-{token}.json"
    if not result.exists():
        return False
    key = validate(boards, exchange)
    return bool(key and bounded_read(result, 1024) == encode(dict(id=token, workspace=key)))


def respond(boards, exchange, workspace, state_root=None):
    for request in exchange.glob("init-*.json"):
        token = request.stem[5:]
        result = exchange / f"paired-{token}.json"
        proof = boards / request.name
        if (not IDENTIFIER.fullmatch(token) or result.exists() or result.is_symlink()
                or request.is_symlink() or proof.is_symlink()):
            continue
        registering = False
        try:
            raw = bounded_read(request, 1024)
            data = json.loads(raw)
            if not isinstance(data, dict) or data.get("id") != token:
                continue
            expires = data.get("expires")
            if type(expires) is not int or not time.time() < expires <= time.time() + TIMEOUT + 30:
                continue
            if not proof.is_file() or bounded_read(proof, 1024) != raw:
                continue
            key = validate(boards, exchange)
            if "workspace" not in data:
                continue
            if data["workspace"] != key:
                # A crash can leave both markers published but the first reply missing.
                if workspace is None or data["workspace"] is not None:
                    continue
                initial = workspace.state / "first-request"
                if not initial.is_file() or bounded_read(initial, 32) != token.encode("ascii"):
                    continue
            if workspace is None and key is None:
                registering = True
                workspace = setup(boards, exchange, state_root, request_id=token)
            elif workspace is None or existing_workspace(boards, exchange, state_root) != workspace:
                continue
            write_once(result, encode(dict(id=token, workspace=workspace.identifier)))
        except (ValueError, OSError) as exc:
            print(f"Associazione sospesa: {exc}", flush=True)
            if registering and state_root:
                # Re-index any partial registration before trying another request.
                break
    return workspace
