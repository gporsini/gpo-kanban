import sys

from PySide6.QtWidgets import QApplication

from . import __version__
from .window import Window


def main():
    app = QApplication(sys.argv[:1])
    app.setApplicationName("GPO Kanban")
    app.setApplicationVersion(__version__)
    window = Window()
    for path in sys.argv[1:]:
        window.open_path(path)
    if not window.tabs.count():
        window.new()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
