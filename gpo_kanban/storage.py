"""File reads and atomic replacement for board persistence."""

import os
import stat
import tempfile
from pathlib import Path


class ExternalChange(OSError):
    pass


def read(path):
    try:
        return path.read_bytes()
    except FileNotFoundError:
        return None


def atomic_write(path, data, expected, *, durable=False):
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".gpo-kanban-", delete=False) as stream:
            temporary = Path(stream.name)
            if expected is not None:
                os.fchmod(stream.fileno(), stat.S_IMODE(path.stat().st_mode))
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        if read(path) != expected:
            raise ExternalChange("Il file è cambiato durante il salvataggio.")
        os.replace(temporary, path)
        if durable:
            descriptor = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(descriptor)
            finally:
                os.close(descriptor)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
