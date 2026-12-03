"""Tabbed application window and document recovery workflow."""

from pathlib import Path

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QKeySequence
from PySide6.QtWidgets import (
    QDialog, QFileDialog, QHBoxLayout, QInputDialog, QLabel, QMainWindow, QMessageBox,
    QPushButton, QTabWidget, QTextBrowser, QVBoxLayout, QWidget,
)

from .cards import Column, Editor
from .document import Document, ExternalChange, read
from .markdown import MarkdownError


GUIDE = """
<h2>Usare una board</h2>
<ol>
<li>Scegli <b>File → Nuova board</b> (Ctrl+N). Usa <b>Rinomina board</b> per cambiare il
titolo. Alla prima modifica scegli il percorso del file Markdown.</li>
<li>Premi <b>+ Aggiungi attività</b> nella colonna. Scrivi il titolo e premi Invio.
Ripeti per le attività successive e premi Esc per chiudere il campo.</li>
<li>Fai doppio clic sul titolo per cambiare descrizione, colore e checklist.
Per spostare una scheda, trascina il titolo e rilascialo sulla linea blu.</li>
<li>Le modifiche vengono salvate automaticamente. Con <b>Salva con nome</b>
(Ctrl+Shift+S) puoi scegliere un altro file. Chiudi la scheda (Ctrl+W) e riaprila
da <b>File → Apri</b> (Ctrl+O).</li>
<li>Se il file cambia sul disco, il salvataggio automatico si sospende.
Scegli <b>Salva con nome</b> per conservare la board corrente in un altro file.
Con <b>Ricarica dal disco</b> puoi aprire la versione esterna. Ti verrà chiesta
conferma se ci sono modifiche da scartare.</li>
</ol>
<p><b>Annulla</b> e <b>Ripristina</b> agiscono sulla board attiva. Le frecce sui
riquadri e i comandi del menu <b>Visualizza</b> mostrano o nascondono i dettagli.</p>
"""


class BoardView(QWidget):
    def __init__(self, window, document):
        super().__init__()
        self.window = window
        self.document = document
        self.collapsed = set()

        self.title = QLabel()
        self.title.setTextFormat(Qt.TextFormat.PlainText)
        font = self.title.font()
        font.setPointSize(font.pointSize() + 4)
        font.setBold(True)
        self.title.setFont(font)
        self.title.setWordWrap(True)
        rename = QPushButton("Rinomina board…")
        rename.clicked.connect(self.rename)
        top = QHBoxLayout()
        top.addWidget(self.title, 1)
        top.addWidget(rename)

        self.notice = QWidget()
        notice_row = QHBoxLayout(self.notice)
        notice_row.setContentsMargins(0, 0, 0, 0)
        self.message = QLabel()
        self.message.setWordWrap(True)
        self.save_copy = QPushButton("Salva con nome…")
        self.save_copy.clicked.connect(lambda: self.window.save_as(self))
        self.reload = QPushButton("Ricarica dal disco…")
        self.reload.clicked.connect(self.reload_file)
        self.retry = QPushButton("Riprova")
        self.retry.clicked.connect(lambda: self.window.autosave(self))
        notice_row.addWidget(self.message, 1)
        notice_row.addWidget(self.save_copy)
        notice_row.addWidget(self.reload)
        notice_row.addWidget(self.retry)

        self.columns = [Column(self, index) for index in range(3)]
        columns = QHBoxLayout()
        for column in self.columns:
            columns.addWidget(column, 1)
        layout = QVBoxLayout(self)
        layout.addLayout(top)
        layout.addWidget(self.notice)
        layout.addLayout(columns, 1)
        self.refresh()

    def refresh(self):
        self.title.setText(self.document.board.title)
        for column, cards in zip(self.columns, self.document.board.columns):
            column.populate(cards)
        self.update_status()

    def update_status(self):
        doc = self.document
        if doc.conflict:
            self.message.setText("Il file è cambiato sul disco o non è accessibile. Autosalvataggio sospeso.")
        elif doc.save_error:
            self.message.setText("Salvataggio non riuscito. Le modifiche sono ancora nella scheda.")
        else:
            self.message.setText("La board ha modifiche in memoria. Scegli un file per salvarle.")
        self.notice.setVisible(doc.conflict or doc.save_error or (doc.path is None and doc.dirty))
        self.reload.setVisible(doc.conflict)
        self.retry.setVisible(doc.save_error and not doc.conflict and doc.path is not None)
        self.window.update_tab(self)

    def apply(self, board):
        if self.document.apply(board):
            self.refresh()
            self.window.autosave(self)

    def history(self, redo=False):
        if redo:
            self.document.redo()
        else:
            self.document.undo()
        self.refresh()
        self.window.autosave(self)

    def rename(self):
        board = self.document.board
        title, ok = QInputDialog.getText(self, "Rinomina board", "Titolo", text=board.title)
        if ok and title.strip() != board.title:
            try:
                self.apply(board.rename(title))
            except MarkdownError as error:
                QMessageBox.warning(self, "Titolo", str(error))

    def edit_card(self, column, index):
        board = self.document.board
        editor = Editor(board.columns[column][index], board.ending, self)
        if editor.exec() == QDialog.DialogCode.Accepted:
            self.apply(board.set_card(column, index, editor.result_card))

    def delete_card(self, column, index):
        board = self.document.board
        title = board.columns[column][index].title
        if QMessageBox.question(self, "Elimina attività", f"Eliminare «{title}»?") == QMessageBox.StandardButton.Yes:
            self.apply(board.set_card(column, index, None))

    def check_item(self, column, index, item, state):
        board = self.document.board
        card = board.columns[column][index].toggle(item, state)
        self.apply(board.set_card(column, index, card))

    def toggle_collapsed(self, key):
        self.collapsed.symmetric_difference_update({key})
        self.refresh()

    def collapse_all(self, collapse):
        self.collapsed = ({card.key for column in self.document.board.columns for card in column}
                          if collapse else set())
        self.refresh()

    def reload_file(self):
        if self.document.dirty:
            answer = QMessageBox.question(self, "Ricarica dal disco", "Scartare le modifiche locali?")
            if answer != QMessageBox.StandardButton.Yes:
                return
        try:
            self.document.reload()
        except (OSError, MarkdownError) as error:
            QMessageBox.warning(self, "Impossibile ricaricare il file", str(error))
            return
        self.collapsed.clear()
        self.refresh()


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GPO Kanban")
        self.resize(1040, 660)
        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.setMovable(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)
        self.setCentralWidget(self.tabs)

        file = self.menuBar().addMenu("&File")
        self.action(file, "Nuova board", self.new, "Ctrl+N")
        self.action(file, "Apri…", self.open_dialog, "Ctrl+O")
        self.save_action = self.action(file, "Salva con nome…", lambda: self.save_as(self.active), "Ctrl+Shift+S")
        self.close_action = self.action(file, "Chiudi scheda", lambda: self.close_tab(self.tabs.currentIndex()), "Ctrl+W")
        file.addSeparator()
        self.action(file, "Esci", self.close, "Ctrl+Q")

        edit = self.menuBar().addMenu("&Modifica")
        self.undo = self.action(edit, "Annulla", lambda: self.active.history(), QKeySequence.StandardKey.Undo)
        self.redo = self.action(edit, "Ripristina", lambda: self.active.history(True), QKeySequence.StandardKey.Redo)
        view = self.menuBar().addMenu("&Visualizza")
        self.expand = self.action(view, "Espandi tutte", lambda: self.active.collapse_all(False))
        self.collapse = self.action(view, "Comprimi tutte", lambda: self.active.collapse_all(True))
        help_menu = self.menuBar().addMenu("&Aiuto")
        self.action(help_menu, "Guida", self.help, "F1")
        self.tabs.currentChanged.connect(self.update_actions)
        self.update_actions()
        self.monitor = QTimer(self)
        self.monitor.timeout.connect(self.check_files)
        self.monitor.start(1000)

    @staticmethod
    def action(menu, name, callback, shortcut=None):
        action = menu.addAction(name, callback)
        if shortcut:
            action.setShortcut(QKeySequence(shortcut))
        return action

    @property
    def active(self):
        return self.tabs.currentWidget()

    def views(self):
        return [self.tabs.widget(i) for i in range(self.tabs.count())]

    def update_actions(self):
        view = self.active
        for action in (self.save_action, self.close_action, self.expand, self.collapse):
            action.setEnabled(view is not None)
        self.undo.setEnabled(view is not None and bool(view.document.past))
        self.redo.setEnabled(view is not None and bool(view.document.future))

    def update_tab(self, view):
        index = self.tabs.indexOf(view)
        if index < 0:
            return
        doc = view.document
        marker = " ⚠" if doc.conflict or doc.save_error else " *" if doc.dirty else ""
        self.tabs.setTabText(index, doc.board.title.replace("&", "&&") + marker)
        self.tabs.setTabToolTip(index, str(doc.path) if doc.path else "Board senza file")
        self.update_actions()

    def attach(self, doc):
        view = BoardView(self, doc)
        self.tabs.setCurrentIndex(self.tabs.addTab(view, ""))
        self.update_tab(view)

    def new(self):
        self.attach(Document())

    def open_dialog(self):
        path, _ = QFileDialog.getOpenFileName(self, "Apri board", "", "Markdown (*.md);;Tutti i file (*)")
        if path:
            self.open_path(path)

    def matching_view(self, path):
        for view in self.views():
            opened = view.document.path
            if opened is None:
                continue
            if opened == path:
                return view
            try:
                if opened.samefile(path):
                    return view
            except OSError:
                continue
        return None

    def open_path(self, path):
        try:
            path = Path(path).resolve()
            existing = self.matching_view(path)
            if existing is not None:
                self.tabs.setCurrentWidget(existing)
            else:
                self.attach(Document(path))
        except (OSError, MarkdownError, RuntimeError) as error:
            QMessageBox.warning(self, "Impossibile aprire la board", str(error))

    def autosave(self, view):
        doc = view.document
        if doc.path is None:
            if doc.dirty and not doc.asked_path:
                doc.asked_path = True
                self.save_as(view)
            return
        if doc.check_external():
            view.update_status()
            return
        try:
            doc.save()
        except ExternalChange:
            pass
        except OSError as error:
            doc.save_error = True
            QMessageBox.warning(self, "Salvataggio non riuscito", str(error))
        view.update_status()

    def save_as(self, view):
        doc = view.document
        suggestion = str(doc.path) if doc.path else "board.md"
        if doc.conflict and doc.path:
            suggestion = str(doc.path.with_name(doc.path.stem + "-copia.md"))
        filename, _ = QFileDialog.getSaveFileName(
            self, "Salva con nome", suggestion, "Markdown (*.md)",
            options=QFileDialog.Option.DontConfirmOverwrite,
        )
        if not filename:
            return False
        path = Path(filename)
        if not path.suffix:
            path = path.with_suffix(".md")
        try:
            path = path.resolve()
            other = self.matching_view(path)
            if other is not None and other is not view:
                QMessageBox.warning(self, "File già aperto", "Scegli un file diverso dalla board già aperta.")
                return False
            expected = read(path)
            if expected is not None and path != doc.path:
                answer = QMessageBox.question(self, "Sostituisci file", f"Sostituire «{path.name}»?")
                if answer != QMessageBox.StandardButton.Yes:
                    return False
            doc.save_as(path, expected)
        except (OSError, RuntimeError) as error:
            QMessageBox.warning(self, "Salvataggio non riuscito", str(error))
            view.update_status()
            return False
        view.update_status()
        return True

    def check_files(self):
        for view in self.views():
            if not view.document.conflict and view.document.check_external():
                view.update_status()

    def can_close(self, view):
        if not view.document.dirty:
            return True
        answer = QMessageBox.question(
            self, "Modifiche da salvare", f"Salvare le modifiche a «{view.document.board.title}»?",
            QMessageBox.StandardButton.Save | QMessageBox.StandardButton.Discard | QMessageBox.StandardButton.Cancel,
            QMessageBox.StandardButton.Cancel,
        )
        if answer == QMessageBox.StandardButton.Save:
            return self.save_as(view)
        return answer == QMessageBox.StandardButton.Discard

    def close_tab(self, index):
        view = self.tabs.widget(index)
        if view is not None and self.can_close(view):
            self.tabs.removeTab(index)
            view.deleteLater()

    def closeEvent(self, event):
        self.check_files()
        if all(self.can_close(view) for view in self.views()):
            event.accept()
        else:
            event.ignore()

    def help(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Guida — GPO Kanban")
        dialog.resize(640, 450)
        layout = QVBoxLayout(dialog)
        text = QTextBrowser()
        text.setHtml(GUIDE)
        layout.addWidget(text)
        close = QPushButton("Chiudi")
        close.clicked.connect(dialog.accept)
        layout.addWidget(close)
        dialog.exec()
