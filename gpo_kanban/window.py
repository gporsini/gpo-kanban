"""Tabbed application window and document recovery workflow."""

from datetime import date
from pathlib import Path

from PySide6.QtCore import QSettings, Qt, QTimer
from PySide6.QtGui import QKeySequence
from PySide6.QtWidgets import (
    QDialog, QFileDialog, QHBoxLayout, QInputDialog, QLabel, QLineEdit, QListWidget,
    QMainWindow, QMessageBox, QPushButton, QTabWidget, QTextBrowser, QVBoxLayout, QWidget,
)

from .cards import Column, DueLabel, Editor, due_text
from .coordinator_menu import CoordinatorMenu
from .document import Document, ExternalChange, read
from . import __version__
from .markdown import COLUMNS, MarkdownError


GUIDE = """
<h2>Usare una board</h2>
<ol>
<li>Scegli <b>File → Nuova board</b> (Ctrl+N). Usa <b>Rinomina board</b> per cambiare il
titolo. Alla prima modifica scegli il percorso del file Markdown.</li>
<li>Premi <b>+ Aggiungi attività</b> nella colonna. Scrivi il titolo e premi Invio.
Ripeti per le attività successive e premi Esc per chiudere il campo.</li>
<li>Copia un elenco di testo e premi <b>Incolla elenco</b> nella colonna desiderata.
Ogni riga non vuota aggiunge un’attività. <b>Annulla</b> rimuove l’intero elenco
in un passaggio. Per copiare una singola scheda, scegli <b>Duplica</b> dal menu
con i tre puntini. La copia compare subito sotto l’originale.</li>
<li>Fai doppio clic sul titolo o seleziona la scheda nella lista e premi Invio.
In <b>Modifica attività</b> puoi impostare o cancellare la scadenza, visibile
anche a scheda compressa. Per spostare la scheda trascina il titolo sulla linea
blu oppure premi <b>Ctrl+Maiusc+←</b> o <b>Ctrl+Maiusc+→</b> dalla lista.</li>
<li>Le modifiche vengono salvate automaticamente. Con <b>Salva con nome</b>
(Ctrl+Shift+S) puoi scegliere un altro file. Chiudi la scheda (Ctrl+W) e riaprila
da <b>File → Apri</b> (Ctrl+O) o <b>File → Recenti</b>.</li>
<li>Se il file cambia sul disco, il salvataggio automatico si sospende.
Scegli <b>Salva con nome</b> per conservare la board corrente in un altro file.
Con <b>Ricarica dal disco</b> puoi aprire la versione esterna. Ti verrà chiesta
conferma se ci sono modifiche da scartare.</li>
</ol>
<p><b>Annulla</b> e <b>Ripristina</b> agiscono sulla board attiva. Le frecce sui
riquadri e i comandi del menu <b>Visualizza</b> mostrano o nascondono i dettagli.</p>
<p>Premi <b>Ctrl+F</b> per cercare in titoli, descrizioni e checklist della board
attiva. In <b>Done</b>, il menu della scheda permette di archiviare l’attività.
Il menu <b>Archivio</b> permette di archiviare tutte le attività in Done o
consultare e ripristinare quelle archiviate.</p>
<p>Per una nuova coppia già predisposta sul NAS usa <b>Strumenti → Inizializza
cartelle del coordinatore…</b>. Seleziona Board e Scambio e attendi la conferma.
Le modifiche sono salvate localmente e inviate al NAS. Riapri la stessa board
per riprendere le bozze in attesa. In caso di conflitto scegli <b>Salva con nome…</b>
fuori da Board per conservare la tua versione.</p>
"""


class CardBrowser(QDialog):
    def __init__(self, parent, title):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.setWindowTitle(title)
        self.resize(600, 450)
        self.layout = QVBoxLayout(self)
        self.status = QLabel()
        self.status.setTextFormat(Qt.TextFormat.PlainText)
        self.status.setWordWrap(True)
        self.results = QListWidget()
        self.details = QTextBrowser()
        self.results.currentRowChanged.connect(self.show_card)
        self.buttons = QHBoxLayout()
        close = QPushButton("Chiudi")
        close.setAutoDefault(False)
        close.clicked.connect(self.accept)
        self.buttons.addStretch()
        self.buttons.addWidget(close)
        self.layout.addWidget(self.status)
        self.layout.addWidget(self.results)
        self.layout.addWidget(self.details)
        self.layout.addLayout(self.buttons)
        self.entries = []

    def populate(self, entries, message, row=0):
        self.results.clear()
        self.entries = list(entries)
        self.results.addItems([label for label, _ in self.entries])
        self.status.setText(message)
        if self.entries:
            self.results.setCurrentRow(min(row, len(self.entries) - 1))

    def show_card(self, row):
        if row < 0:
            self.details.clear()
            return
        card = self.entries[row][1]
        parts = [card.title]
        if card.due is not None:
            parts.append(due_text(card.due, date.today()))
        parts.append(card.description)
        if card.color:
            parts.append(f"Colore: {card.color}")
        parts.extend(f"{'☑' if checked else '☐'} {label}" for checked, label in card.checklist)
        self.details.setPlainText("\n".join(part for part in parts if part))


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
        self.message.setTextFormat(Qt.TextFormat.PlainText)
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

    def refresh(self, previous=None):
        self.title.setText(self.document.board.title)
        for column, cards in zip(self.columns, self.document.board.columns):
            if previous is None or cards != previous.columns[column.index]:
                column.populate(cards)
        self.update_status()

    def update_status(self):
        doc = self.document
        if doc.conflict and doc.outbox and doc.outbox.request:
            self.message.setText(doc.outbox.status)
        elif doc.conflict:
            self.message.setText("Il file è cambiato sul disco o non è accessibile. Autosalvataggio sospeso.")
        elif doc.save_error:
            self.message.setText("Salvataggio non riuscito. Le modifiche sono ancora nella scheda.")
        elif doc.outbox:
            self.message.setText(doc.outbox.status)
        else:
            self.message.setText("La board ha modifiche in memoria. Scegli un file per salvarle.")
        self.notice.setVisible(bool(doc.outbox) or doc.conflict or doc.save_error or (doc.path is None and doc.dirty))
        self.reload.setVisible(doc.conflict)
        self.retry.setVisible(doc.save_error and not doc.conflict and doc.path is not None)
        self.window.update_tab(self)

    def apply(self, board):
        previous = self.document.board
        if self.document.apply(board):
            self.refresh(previous)
            self.window.autosave(self)

    def history(self, redo=False):
        if redo:
            self.document.redo()
        else:
            self.document.undo()
        self.refresh()
        self.window.autosave(self)

    def move_card_from_keyboard(self, source, index, target):
        if not 0 <= target < len(self.columns):
            return
        board = self.document.board
        insertion = len(board.columns[target])
        self.apply(board.move(source, index, target, insertion))
        cards = self.columns[target].cards
        cards.setCurrentRow(insertion)
        cards.setFocus()
        cards.scrollToItem(cards.currentItem())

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

    def duplicate_card(self, column, index):
        self.apply(self.document.board.duplicate_card(column, index))

    def delete_card(self, column, index):
        board = self.document.board
        title = board.columns[column][index].title
        if QMessageBox.question(self, "Elimina attività", f"Eliminare «{title}»?") == QMessageBox.StandardButton.Yes:
            self.apply(board.set_card(column, index, None))

    def check_item(self, column, index, item, state):
        board = self.document.board
        card = board.columns[column][index].toggle(item, state)
        self.apply(board.set_card(column, index, card))

    def archive_done(self, index=None):
        try:
            self.apply(self.document.board.archive_done(index))
        except MarkdownError as error:
            QMessageBox.warning(self, "Archivio non modificabile", str(error))

    def browse_archive(self):
        dialog = CardBrowser(self, "Archivio")
        restore = QPushButton("Ripristina in Done")
        restore.setAutoDefault(False)
        dialog.buttons.insertWidget(0, restore)
        dialog.results.currentRowChanged.connect(lambda row: restore.setEnabled(row >= 0))

        def populate(row=0):
            archive = self.document.board.archive
            message = (f"Archivio non modificabile. {archive.error}" if archive.error else
                       f"Attività archiviate: {len(archive.cards)}")
            dialog.populate(((card.title, card) for card in archive.cards), message, row)
            restore.setEnabled(dialog.results.currentRow() >= 0)
            if archive.error:
                dialog.details.setPlainText("".join(archive.header))

        def restore_selected():
            row = dialog.results.currentRow()
            if row >= 0:
                self.apply(self.document.board.restore_archived(row))
                populate(row)

        restore.clicked.connect(restore_selected)
        populate()
        dialog.exec()

    def find_cards(self):
        dialog = CardBrowser(self, "Cerca nella board")
        search = QLineEdit()
        search.setPlaceholderText("Titolo, descrizione o voce della checklist")
        search.setAccessibleName("Cerca nella board")
        dialog.layout.insertWidget(0, search)

        def find(query):
            query = query.strip().casefold()
            matches = []
            if query:
                for column, cards in zip(COLUMNS, self.document.board.columns):
                    for card in cards:
                        fields = (card.title, card.description, *(label for _, label in card.checklist))
                        if any(query in field.casefold() for field in fields):
                            matches.append((f"{column} — {card.title}", card))
            dialog.populate(matches, f"Risultati: {len(matches)}" if query else "Scrivi il testo da cercare.")

        search.textChanged.connect(find)
        find("")
        search.setFocus()
        dialog.exec()

    def toggle_collapsed(self, key):
        self.collapsed.symmetric_difference_update({key})
        self.refresh()

    def collapse_all(self, collapse):
        self.collapsed = ({card.key for column in self.document.board.columns for card in column}
                          if collapse else set())
        self.refresh()

    def reload_file(self):
        if self.document.dirty or (self.document.outbox and self.document.outbox.request):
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
        self.settings = QSettings("GPO", "GPO Kanban")
        self.recent_menu = file.addMenu("Recenti")
        self.recent_menu.aboutToShow.connect(self.populate_recent)
        self.save_action = self.action(file, "Salva con nome…", lambda: self.save_as(self.active), "Ctrl+Shift+S")
        self.close_action = self.action(file, "Chiudi scheda", lambda: self.close_tab(self.tabs.currentIndex()), "Ctrl+W")
        file.addSeparator()
        self.action(file, "Esci", self.close, "Ctrl+Q")

        edit = self.menuBar().addMenu("&Modifica")
        self.undo = self.action(edit, "Annulla", lambda: self.active.history(), QKeySequence.StandardKey.Undo)
        self.redo = self.action(edit, "Ripristina", lambda: self.active.history(True), QKeySequence.StandardKey.Redo)
        self.search_action = self.action(edit, "Cerca nella board…", lambda: self.active.find_cards(), "Ctrl+F")
        view = self.menuBar().addMenu("&Visualizza")
        self.expand = self.action(view, "Espandi tutte", lambda: self.active.collapse_all(False))
        self.collapse = self.action(view, "Comprimi tutte", lambda: self.active.collapse_all(True))
        archive = self.menuBar().addMenu("A&rchivio")
        self.archive_all = self.action(archive, "Archivia tutte le attività in Done", lambda: self.active.archive_done())
        self.open_archive = self.action(archive, "Apri archivio…", lambda: self.active.browse_archive())
        self.coordinator = CoordinatorMenu(self, self.menuBar().addMenu("&Strumenti"))
        help_menu = self.menuBar().addMenu("&Aiuto")
        self.action(help_menu, "Guida", self.help, "F1")
        info = self.menuBar().addMenu("&Info")
        self.action(info, "Informazioni su GPO Kanban…", self.about)
        self.tabs.currentChanged.connect(self.update_actions)
        self.update_actions()
        self.display_day = date.today()
        self.monitor = QTimer(self)
        self.monitor.timeout.connect(self.check_files)
        self.monitor.timeout.connect(self.check_day)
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
        for action in (self.save_action, self.close_action, self.expand, self.collapse,
                       self.search_action, self.open_archive):
            action.setEnabled(view is not None)
        self.archive_all.setEnabled(view is not None and bool(view.document.board.columns[-1]))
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
        previous = self.settings.value("lastOpenDirectory", "", type=str)
        directory = previous if previous and Path(previous).is_dir() else ""
        path, _ = QFileDialog.getOpenFileName(self, "Apri board", directory, "Markdown (*.md);;Tutti i file (*)")
        if path:
            opened = self.open_path(path)
            if opened is not None:
                self.settings.setValue("lastOpenDirectory", str(Path(path).absolute().parent))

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

    def recent_paths(self):
        return self.settings.value("recentBoards", [], type=list)

    def populate_recent(self):
        self.recent_menu.clear()
        for path in self.recent_paths():
            action = self.recent_menu.addAction(path.replace("&", "&&"))
            action.triggered.connect(lambda checked=False, path=path: self.open_path(path))
        if not self.recent_menu.actions():
            self.recent_menu.addAction("Nessuna board recente").setEnabled(False)

    def remember_path(self, path):
        recent = [str(path)]
        for previous in self.recent_paths():
            if previous == str(path):
                continue
            try:
                if path.samefile(previous):
                    continue
            except OSError:
                pass
            recent.append(previous)
        self.settings.setValue("recentBoards", recent)
        self.settings.sync()

    def open_path(self, path):
        try:
            path = Path(path).resolve()
            path.stat()
            existing = self.matching_view(path)
            if existing is not None:
                self.tabs.setCurrentWidget(existing)
            else:
                self.attach(Document(path))
        except (OSError, MarkdownError, RuntimeError) as error:
            QMessageBox.warning(self, "Impossibile aprire la board", str(error))
        else:
            self.remember_path(path)
            return path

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
        if doc.outbox:
            suggestion = str(Path.home() / (doc.path.stem + "-copia.md"))
        elif doc.conflict and doc.path:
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
            if not view.document.conflict and (view.document.check_external() or view.document.outbox):
                view.update_status()

    def check_day(self):
        today = date.today()
        if today == self.display_day:
            return
        self.display_day = today
        for view in self.views():
            for column in view.columns:
                cards = column.cards
                labels = cards.findChildren(DueLabel)
                for label in labels:
                    label.update_day(today)
                if labels:
                    cards.resize_cards()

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

    def about(self):
        QMessageBox.about(self, "Informazioni su GPO Kanban", f"GPO Kanban\nVersione {__version__}")
