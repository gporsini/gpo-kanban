"""Install GPO Kanban and its GNOME launcher for the current user."""

import fcntl
import hashlib
import os
import sys
import tempfile
from pathlib import Path

from gpo_kanban import __version__

SOURCE = Path(__file__).resolve().parent
DESKTOP_ID = "io.github.gporsini.GpoKanban"


def desktop_value(value):
    if any(char in value for char in "\n\r\t"):
        raise ValueError("Il percorso di installazione contiene un carattere di controllo.")
    return value.replace("\\", "\\\\")


def desktop_argument(path):
    value = str(path).replace("%", "%%")
    for char in '\\"$`':
        value = value.replace(char, "\\" + char)
    return '"' + desktop_value(value) + '"'


def launcher(release):
    entry = (
        "[Desktop Entry]\n"
        "Type=Application\n"
        "Name=GPO Kanban\n"
        "Comment=Gestisci board Kanban in Markdown\n"
        f"Exec=/usr/bin/python3 -IB {desktop_argument(release / 'gnome-launch.py')}\n"
        "TryExec=/usr/bin/python3\n"
        f"Icon={desktop_value(str(release / 'gpo-kanban.svg'))}\n"
        "Terminal=false\n"
        "Categories=Office;ProjectManagement;\n"
        "Keywords=Kanban;Board;Markdown;\n"
        "StartupNotify=true\n"
        "StartupWMClass=GPO Kanban\n"
    )
    return entry.encode("utf-8")


def write_atomic(path, content):
    with tempfile.TemporaryDirectory(dir=path.parent) as directory:
        staged = Path(directory) / path.name
        staged.write_bytes(content)
        staged.replace(path)


def install(data):
    root = data / "gpo-software" / "gpo-kanban"
    releases = root / "releases"
    desktop = data / "applications" / f"{DESKTOP_ID}.desktop"
    files = {path.relative_to(SOURCE): path.read_bytes()
             for path in sorted((SOURCE / "gpo_kanban").glob("*.py"))}
    for name in ("gnome-launch.py", "gpo-kanban.svg"):
        files[Path(name)] = (SOURCE / "packaging" / name).read_bytes()
    fingerprint = hashlib.sha256()
    for path, content in files.items():
        fingerprint.update(str(path).encode() + b"\0" + hashlib.sha256(content).digest())
    release = releases / f"{__version__}-{fingerprint.hexdigest()[:16]}"
    entry = launcher(release)

    releases.mkdir(parents=True, exist_ok=True)
    desktop.parent.mkdir(parents=True, exist_ok=True)
    with (root / "install.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if release.exists():
            if any((release / path).read_bytes() != content for path, content in files.items()):
                raise ValueError(f"La copia esistente è diversa dai sorgenti: {release}")
        else:
            with tempfile.TemporaryDirectory(dir=releases) as directory:
                package = Path(directory) / "package"
                for path, content in files.items():
                    target = package / path
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(content)
                package.rename(release)

        previous = desktop.read_bytes() if desktop.exists() else None
        if previous == entry:
            return release
        if previous is not None:
            backups = root / "launchers"
            backups.mkdir(exist_ok=True)
            backup = backups / (hashlib.sha256(previous).hexdigest() + ".desktop")
            if not backup.exists() or backup.read_bytes() != previous:
                write_atomic(backup, previous)
        write_atomic(desktop, entry)
    return release


def main():
    data = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local/share")
    if not data.is_absolute():
        sys.exit("XDG_DATA_HOME deve essere un percorso assoluto.")
    try:
        from PySide6 import QtWidgets  # Verify the system dependency before writing.
    except ImportError:
        sys.exit("PySide6 non disponibile. Installa python3-pyside6 e riprova.")
    try:
        release = install(data)
    except (OSError, ValueError) as error:
        sys.exit(f"Installazione non riuscita: {error}")
    print(f"GPO Kanban {__version__} installato in {release}")


if __name__ == "__main__":
    main()
