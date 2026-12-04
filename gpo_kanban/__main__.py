import sys

from PySide6.QtWidgets import QApplication

from . import __version__
from .window import Window


def main():
    if sys.argv[1:] == ["--version"]:
        print(f"GPO Kanban {__version__}")
        return 0
    app = QApplication(sys.argv[:1])
    app.setApplicationName("GPO Kanban")
    app.setApplicationVersion(__version__)
    app.setDesktopFileName("io.github.gporsini.GpoKanban")
    window = Window()
    for path in sys.argv[1:]:
        window.open_path(path)
    if not window.tabs.count():
        window.new()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
