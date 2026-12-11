"""Control the coordinator process launched by this desktop window."""

import sys
from pathlib import Path

from PySide6.QtCore import QObject, QProcess
from PySide6.QtWidgets import QFileDialog, QMessageBox

from .coordinator import READY, bound_exchange, setup


class CoordinatorMenu(QObject):
    def __init__(self, window, menu):
        super().__init__(window)
        self.window = window
        self.process = QProcess(self)
        self.process.setWorkingDirectory(str(Path(__file__).resolve().parents[1]))
        self.process.setProgram(sys.executable)
        self.process.readyReadStandardOutput.connect(self.read_output)
        self.process.readyReadStandardError.connect(self.read_errors)
        self.process.errorOccurred.connect(self.process_error)
        self.process.finished.connect(self.finished)
        self.start_action = menu.addAction("Avvia Coordinatore", self.start)
        self.stop_action = menu.addAction("Ferma Coordinatore", self.stop)
        self.init_action = menu.addAction("Inizializza cartelle del coordinatore…", self.initialize)
        self.active = False
        self.stopping = False
        self.errors = b""
        self.set_actions(idle=True)

    def set_actions(self, *, idle):
        self.start_action.setEnabled(idle)
        self.init_action.setEnabled(idle)
        self.stop_action.setEnabled(self.active and not self.stopping)

    def report(self, message):
        self.window.statusBar().showMessage(message)

    def initialize(self):
        remembered = self.window.settings.value("coordinator/boards", str(Path.home()), type=str)
        board_path = QFileDialog.getExistingDirectory(self.window, "Scegli la cartella Board", remembered)
        if not board_path:
            return
        exchange_path = QFileDialog.getExistingDirectory(
            self.window, "Scegli la cartella Scambio", str(Path(board_path).parent),
        )
        if not exchange_path:
            return
        try:
            boards, exchange = Path(board_path).resolve(), Path(exchange_path).resolve()
            setup(boards, exchange)
        except (OSError, RuntimeError, ValueError) as error:
            self.failure("Inizializzazione del coordinatore non riuscita", str(error))
            return
        self.window.settings.setValue("coordinator/boards", str(boards))
        self.report("Cartelle del coordinatore associate.")
        QMessageBox.information(self.window, "Cartelle del coordinatore associate",
                                f"Board: {boards}\nScambio: {exchange}")

    def start(self):
        remembered = self.window.settings.value("coordinator/boards", str(Path.home()), type=str)
        selected = QFileDialog.getExistingDirectory(self.window, "Scegli la cartella Board associata", remembered)
        if not selected:
            return
        try:
            boards = Path(selected).resolve()
            exchange = bound_exchange(boards)
        except (OSError, RuntimeError, ValueError) as error:
            self.failure("Avvio del coordinatore non riuscito", str(error))
            return
        self.window.settings.setValue("coordinator/boards", str(boards))
        self.errors = b""
        self.report("Avvio del coordinatore…")
        self.set_actions(idle=False)
        self.process.setArguments([
            "-m", "gpo_kanban.coordinator", "--boards", str(boards), "--exchange", str(exchange),
        ])
        self.process.start()

    def read_output(self):
        while self.process.canReadLine():
            if bytes(self.process.readLine()).rstrip() == READY and not self.stopping:
                self.active = True
                self.set_actions(idle=False)
                self.report("Coordinatore in esecuzione.")

    def read_errors(self):
        self.errors = (self.errors + bytes(self.process.readAllStandardError()))[-4096:]

    def process_error(self, error):
        if error == QProcess.ProcessError.FailedToStart:
            self.set_actions(idle=True)
            self.failure("Avvio del coordinatore non riuscito", self.process.errorString())

    def failure(self, title, detail):
        self.report(title)
        QMessageBox.warning(self.window, title, detail)

    def stop(self):
        if self.process.state() != QProcess.ProcessState.NotRunning and not self.stopping:
            self.stopping = True
            self.set_actions(idle=False)
            self.report("Arresto del coordinatore…")
            self.process.terminate()

    def shutdown(self):
        if self.process.state() == QProcess.ProcessState.NotRunning:
            return True
        if not self.active and not self.stopping:
            self.report("Attendi l’esito dell’avvio del coordinatore, poi chiudi GPO Kanban.")
            return False
        self.stop()
        if not self.process.waitForFinished(3000):
            self.report("Arresto ancora in corso. Riprova a chiudere GPO Kanban quando è terminato.")
            return False
        return True

    def finished(self, exit_code, exit_status):
        expected = self.stopping and exit_code == 0 and exit_status == QProcess.ExitStatus.NormalExit
        title = "Arresto anomalo del coordinatore" if self.active else "Avvio del coordinatore non riuscito"
        self.active = self.stopping = False
        self.set_actions(idle=True)
        if expected:
            self.report("Coordinatore fermato.")
        else:
            self.read_errors()
            detail = self.errors.decode("utf-8", errors="replace").strip()
            fallback = f"Il processo è terminato con codice {exit_code}."
            if exit_status == QProcess.ExitStatus.CrashExit:
                fallback = self.process.errorString()
            self.failure(title, detail or fallback)
