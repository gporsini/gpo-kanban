"""Request and observe NAS pairing through Syncthing."""

import time
from pathlib import Path

from PySide6.QtCore import QObject, QTimer
from PySide6.QtWidgets import QFileDialog, QMessageBox

from .association import confirmed, request_pair
from .coordinator import existing_workspace


def check_selection(boards, exchange):
    if boards.is_symlink() or exchange.is_symlink():
        raise ValueError("Seleziona le cartelle reali, senza collegamenti simbolici.")
    if not boards.is_dir() or not exchange.is_dir():
        raise ValueError("Una delle cartelle selezionate manca o è inaccessibile.")
    if boards.parent != exchange.parent:
        raise ValueError("Board e Scambio devono avere la stessa cartella superiore.")
    try:
        existing_workspace(boards, exchange)
    except ValueError:
        pass
    else:
        raise ValueError(
            "Questa coppia è già gestita dal coordinatore locale Fedora. "
            "Per usarla sul NAS occorre migrare l’associazione. "
            "Per la prova scegli una coppia dedicata."
        )
    if boards.name != "Board" or exchange.name != "Scambio":
        raise ValueError(
            f"Hai selezionato «{boards.name}» e «{exchange.name}». "
            "Il NAS richiede prima «Board» e poi «Scambio», con le iniziali maiuscole."
        )


class CoordinatorMenu(QObject):
    def __init__(self, window, menu):
        super().__init__(window)
        self.window = window
        self.init_action = menu.addAction("Inizializza cartelle del coordinatore…", self.initialize)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.check)

    def initialize(self):
        remembered = self.window.settings.value("coordinator/boards", str(Path.home()), type=str)
        selected = QFileDialog.getExistingDirectory(self.window, "Scegli la cartella Board", remembered)
        if not selected:
            return
        other = QFileDialog.getExistingDirectory(
            self.window, "Scegli la cartella Scambio", str(Path(selected).parent))
        if not other:
            return
        try:
            self.boards, self.exchange = Path(selected), Path(other)
            check_selection(self.boards, self.exchange)
            self.token, self.expires = request_pair(self.boards, self.exchange)
        except (OSError, RuntimeError, ValueError) as exc:
            QMessageBox.warning(self.window, "Inizializzazione non avviata", str(exc))
            return
        self.init_action.setEnabled(False)
        self.timer.start(2000)
        self.window.statusBar().showMessage("In attesa della conferma del NAS (fino a 3 minuti)…")

    def check(self):
        try:
            ready = confirmed(self.boards, self.exchange, self.token)
        except (OSError, ValueError):
            ready = False  # The two markers and response can arrive separately.
        if not ready and time.time() < self.expires:
            return
        self.timer.stop()
        self.init_action.setEnabled(True)
        if ready:
            self.window.settings.setValue("coordinator/boards", str(self.boards))
            message = "Associazione confermata dal NAS."
        else:
            message = "Inizializzazione non confermata. Verifica NAS, cartelle e Syncthing."
        self.window.statusBar().showMessage(message)
        if not ready:
            QMessageBox.warning(self.window, "Coordinatore", message)
