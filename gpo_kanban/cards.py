"""Card editor and interactive columns."""

import re
from datetime import date

from PySide6.QtCore import QDate, QLocale, QMimeData, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QDrag, QPalette
from PySide6.QtWidgets import (
    QApplication, QCheckBox, QColorDialog, QDateEdit, QDialog, QDialogButtonBox, QFrame,
    QFormLayout, QHBoxLayout, QLabel, QLineEdit, QListWidget, QListWidgetItem,
    QMenu, QMessageBox, QPlainTextEdit, QProgressBar, QPushButton, QToolButton, QVBoxLayout, QWidget,
)

from .markdown import COLUMNS, Card, MarkdownError

CARD_MIME = "application/x-gpo-kanban-card"
PARAGRAPH_SOURCE = re.compile(r"(\\*)(\u2029|u2029)")
PARAGRAPH_ESCAPE = re.compile(r"(\\+)u2029")
ITALIAN = QLocale(QLocale.Language.Italian)


def due_text(due, today, track_overdue=False):
    pattern = "d MMMM" if due.year == today.year else "d MMMM yyyy"
    formatted = ITALIAN.toString(QDate(due.year, due.month, due.day), pattern)
    if not track_overdue:
        return f"Scadenza: {formatted}"
    return f"{'Scaduta' if due < today else 'Scade'} il {formatted}"


class DueLabel(QLabel):
    def __init__(self, due, track_overdue):
        super().__init__()
        self.due = due
        self.track_overdue = track_overdue
        self.setWordWrap(True)
        self.update_day(date.today())

    def update_day(self, today):
        self.setText(due_text(self.due, today, self.track_overdue))


class MarkdownField(QPlainTextEdit):
    def __init__(self, source):
        # Qt uses U+2029 for actual paragraph breaks. Show a literal separator
        # as an escape and double any backslashes that precede that escape.
        display = PARAGRAPH_SOURCE.sub(
            lambda match: match[1] * 2 + (r"\u2029" if match[2] == "\u2029" else "u2029"),
            source,
        )
        super().__init__(display)
        self.source = source
        self.initial_text = self.document().toRawText()
        self.setToolTip(
            r"\u2029 indica un separatore Unicode nel testo. \\u2029 scrive la sequenza letterale \u2029."
        )

    def markdown_text(self):
        text = self.document().toRawText()
        if text == self.initial_text:
            return self.source
        def decode(match):
            count = len(match[1])
            return "\\" * (count // 2) + ("\u2029" if count % 2 else "u2029")

        return PARAGRAPH_ESCAPE.sub(decode, text.replace("\u2029", "\n"))


class Editor(QDialog):
    def __init__(self, card, ending, parent):
        super().__init__(parent)
        self.setWindowTitle("Modifica attività")
        self.resize(500, 440)
        self.card = card
        self.ending = ending
        self.color = card.color
        self.result_card = card
        self.title = QLineEdit(card.title)
        self.due = QDateEdit()
        self.due.setAccessibleName("Scadenza")
        self.due.setLocale(ITALIAN)
        self.due.setDisplayFormat("dd/MM/yyyy")
        self.due.setDateRange(QDate(1, 1, 1), QDate(9999, 12, 31))
        self.due.setCalendarPopup(True)
        self.due.setDate(card.due or date.today())
        self.add_due = QPushButton("Imposta scadenza…")
        self.clear_due = QPushButton("Cancella scadenza")
        self.add_due.setAutoDefault(False)
        self.clear_due.setAutoDefault(False)
        self.add_due.clicked.connect(self.set_due)
        self.clear_due.clicked.connect(self.remove_due)
        dates = QHBoxLayout()
        dates.addWidget(self.add_due)
        dates.addWidget(self.due)
        dates.addWidget(self.clear_due)
        self.show_due(card.due is not None)
        self.description = MarkdownField(card.description)
        self.checklist = MarkdownField("\n".join(
            f"[{'x' if checked else ' '}] {label}" for checked, label in card.checklist
        ))
        self.checklist.setPlaceholderText("Una voce per riga. Prefisso [x] per una voce completata.")
        self.color_button = QPushButton()
        self.update_color()
        self.color_button.clicked.connect(self.choose_color)
        clear = QPushButton("Predefinito")
        clear.clicked.connect(self.clear_color)
        colors = QHBoxLayout()
        colors.addWidget(self.color_button)
        colors.addWidget(clear)
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        form = QFormLayout(self)
        form.addRow("Titolo", self.title)
        form.addRow("Scadenza", dates)
        form.addRow("Descrizione", self.description)
        form.addRow("Colore", colors)
        form.addRow("Checklist", self.checklist)
        form.addRow(buttons)

    def show_due(self, enabled):
        self.due.setVisible(enabled)
        self.clear_due.setVisible(enabled)
        self.add_due.setVisible(not enabled)

    def set_due(self):
        self.due.setDate(date.today())
        self.show_due(True)
        self.due.setFocus()

    def remove_due(self):
        self.show_due(False)
        self.add_due.setFocus()

    def update_color(self):
        self.color_button.setText(self.color or "Scegli colore")

    def choose_color(self):
        color = QColorDialog.getColor(QColor(self.color or "#4a90e2"), self, "Colore attività")
        if color.isValid():
            self.color = color.name().upper()
            self.update_color()

    def clear_color(self):
        self.color = ""
        self.update_color()

    def accept(self):
        checklist = []
        for line in self.checklist.markdown_text().split("\n"):
            if not line.strip():
                continue
            prefix = line[:4].lower()
            label = line[4:] if prefix in ("[x] ", "[ ] ") else line
            if not label.strip():
                QMessageBox.warning(self, "Checklist", "Inserire il testo di ogni voce.")
                return
            checklist.append((prefix == "[x] ", label))
        try:
            self.result_card = self.card.edit(self.title.text(), self.ending,
                                              self.description.markdown_text(), self.color, tuple(checklist))
            due = None if self.due.isHidden() else self.due.date().toPython()
            self.result_card = self.result_card.with_due(due, self.ending)
        except MarkdownError as error:
            QMessageBox.warning(self, "Attività", str(error))
            return
        super().accept()


class DragTitle(QLabel):
    edit = Signal()

    def __init__(self, text, column, index):
        super().__init__()
        self.setTextFormat(Qt.TextFormat.PlainText)
        self.setText(text)
        self.setWordWrap(True)
        self.setCursor(Qt.CursorShape.OpenHandCursor)
        self.column = column
        self.index = index
        self.origin = None

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.origin = event.position().toPoint()
        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.origin = None
            self.edit.emit()
            event.accept()

    def mouseMoveEvent(self, event):
        if self.origin is None or not event.buttons() & Qt.MouseButton.LeftButton:
            return
        if (event.position().toPoint() - self.origin).manhattanLength() < QApplication.startDragDistance():
            return
        self.origin = None
        drag = QDrag(self)
        mime = QMimeData()
        mime.setData(CARD_MIME, b"card")
        drag.setMimeData(mime)
        drag.exec(Qt.DropAction.MoveAction)


class CardList(QListWidget):
    def __init__(self, board, column):
        super().__init__()
        self.board = board
        self.column = column
        self.setAcceptDrops(True)
        self.viewport().setAcceptDrops(True)
        self.setSpacing(4)
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Base, QColor("white"))
        self.setPalette(palette)
        self.setVerticalScrollMode(QListWidget.ScrollMode.ScrollPerPixel)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.line = QFrame(self.viewport())
        self.line.setStyleSheet("background: #2681ff;")
        self.line.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.line.hide()

    def focusInEvent(self, event):
        super().focusInEvent(event)
        if self.count() and not self.selectedItems():
            self.setCurrentRow(max(0, self.currentRow()))

    def keyPressEvent(self, event):
        index = self.currentRow()
        modifiers = event.modifiers()
        key = event.key()
        move_modifiers = Qt.KeyboardModifier.ControlModifier | Qt.KeyboardModifier.ShiftModifier
        if (index >= 0 and self.currentItem().isSelected() and self.hasFocus()
                and self.board.window.active is self.board):
            if modifiers == Qt.KeyboardModifier.NoModifier and key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
                if not event.isAutoRepeat():
                    self.board.edit_card(self.column, index)
                event.accept()
                return
            if modifiers == move_modifiers and key in (Qt.Key.Key_Left, Qt.Key.Key_Right):
                if not event.isAutoRepeat():
                    target = self.column + (-1 if key == Qt.Key.Key_Left else 1)
                    self.board.move_card_from_keyboard(self.column, index, target)
                event.accept()
                return
        super().keyPressEvent(event)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.resize_cards()

    def resize_cards(self):
        width = max(60, self.viewport().width() - 2 * self.spacing())
        for index in range(self.count()):
            item = self.item(index)
            widget = self.itemWidget(item)
            if widget is not None:
                height = widget.layout().totalHeightForWidth(width)
                item.setSizeHint(QSize(width, max(widget.minimumSizeHint().height(), height)))

    def accepts(self, event):
        source = event.source()
        return (event.mimeData().hasFormat(CARD_MIME) and isinstance(source, DragTitle)
                and source.column.board is self.board)

    def insertion(self, y):
        for index in range(self.count()):
            rect = self.visualItemRect(self.item(index))
            if y < rect.center().y():
                return index, rect.top() - 3
        if self.count():
            return self.count(), self.visualItemRect(self.item(self.count() - 1)).bottom() + 2
        return 0, 3

    def dragEnterEvent(self, event):
        if self.accepts(event):
            event.acceptProposedAction()

    def dragMoveEvent(self, event):
        if not self.accepts(event):
            event.ignore()
            return
        y = event.position().toPoint().y()
        bar = self.verticalScrollBar()
        if y < 20:
            bar.setValue(bar.value() - 12)
        elif y > self.viewport().height() - 20:
            bar.setValue(bar.value() + 12)
        _, position = self.insertion(y)
        position = max(0, min(position, self.viewport().height() - 3))
        self.line.setGeometry(0, position, self.viewport().width(), 3)
        self.line.raise_()
        self.line.show()
        event.acceptProposedAction()

    def dragLeaveEvent(self, event):
        self.line.hide()
        event.accept()

    def dropEvent(self, event):
        self.line.hide()
        if not self.accepts(event):
            event.ignore()
            return
        source = event.source()
        index, _ = self.insertion(event.position().toPoint().y())
        board = self.board.document.board.move(source.column.column, source.index, self.column, index)
        event.acceptProposedAction()
        # The drag source must survive until Qt has returned from QDrag.exec().
        QTimer.singleShot(0, lambda: self.board.apply(board))


class QuickInput(QLineEdit):
    dismiss = Signal()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.dismiss.emit()
            event.accept()
        else:
            super().keyPressEvent(event)


class Column(QWidget):
    def __init__(self, board, index):
        super().__init__()
        self.board = board
        self.index = index
        self.cards = CardList(board, index)
        self.add = QPushButton("+ Aggiungi attività")
        self.paste = QPushButton("Incolla elenco")
        self.input = QuickInput()
        self.input.setPlaceholderText("Titolo attività")
        self.input.hide()
        self.add.clicked.connect(self.begin)
        self.paste.clicked.connect(self.paste_list)
        self.input.returnPressed.connect(self.create)
        self.input.dismiss.connect(self.end)
        layout = QVBoxLayout(self)
        self.heading = QLabel()
        font = self.heading.font()
        font.setBold(True)
        self.heading.setFont(font)
        layout.addWidget(self.heading)
        layout.addWidget(self.cards, 1)
        layout.addWidget(self.add)
        layout.addWidget(self.input)
        layout.addWidget(self.paste)

    def begin(self):
        self.add.hide()
        self.input.show()
        self.input.setFocus()

    def end(self):
        self.input.clear()
        self.input.hide()
        self.add.show()
        self.add.setFocus()

    def create(self):
        title = self.input.text().strip()
        if not title:
            return
        board = self.board.document.board
        try:
            card = Card.create(title, board.ending)
        except MarkdownError as error:
            QMessageBox.warning(self, "Titolo attività", str(error))
            self.input.setFocus()
            return
        self.input.clear()
        self.board.apply(board.set_card(self.index, len(board.columns[self.index]), card))
        self.cards.scrollToBottom()
        self.input.setFocus()

    def paste_list(self):
        titles = [line.strip() for line in QApplication.clipboard().text().splitlines() if line.strip()]
        if not titles:
            return
        board = self.board.document.board
        cards = tuple(Card.create(title, board.ending) for title in titles)
        self.board.apply(board.insert_cards(self.index, len(board.columns[self.index]), cards))
        self.cards.scrollToBottom()

    def populate(self, cards):
        self.heading.setText(f"{COLUMNS[self.index]} ({len(cards)})")
        scroll = self.cards.verticalScrollBar().value()
        current = self.cards.currentItem()
        selected = current.data(Qt.ItemDataRole.UserRole) if current and current.isSelected() else None
        self.cards.clear()
        for index, card in enumerate(cards):
            item = QListWidgetItem()
            item.setData(Qt.ItemDataRole.UserRole, card.key)
            item.setData(Qt.ItemDataRole.AccessibleTextRole, card.title)
            widget = QWidget()
            layout = QVBoxLayout(widget)
            layout.setContentsMargins(3, 3, 3, 3)
            layout.addWidget(self.card_widget(index, card))
            item.setSizeHint(widget.sizeHint())
            self.cards.addItem(item)
            self.cards.setItemWidget(item, widget)
            if card.key == selected:
                self.cards.setCurrentItem(item)
        self.cards.resize_cards()
        self.cards.doItemsLayout()
        self.cards.verticalScrollBar().setValue(scroll)

    def card_widget(self, index, card):
        loc = self.index, index
        widget = QFrame()
        widget.setFrameShape(QFrame.Shape.StyledPanel)
        palette = widget.palette()
        foreground = QColor("black")
        if card.color:
            background = QColor(card.color)
            luminance = sum(weight * (value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4)
                            for weight, value in zip((.2126, .7152, .0722),
                                                     (background.redF(), background.greenF(), background.blueF())))
            if luminance < .179:
                foreground = QColor("white")
            # The styled panel can paint over the palette's background.
            widget.setObjectName("kanbanCard")
            widget.setStyleSheet(
                f"QFrame#kanbanCard {{ background-color: {background.name()}; border: 1px solid palette(mid); }}"
                f"QFrame#kanbanCard QLabel, QFrame#kanbanCard QCheckBox {{ color: {foreground.name()}; }}"
            )
        else:
            palette.setColor(QPalette.ColorRole.Window, QColor("white"))
            widget.setAutoFillBackground(True)
        palette.setColor(QPalette.ColorRole.Text, foreground)
        palette.setColor(QPalette.ColorRole.WindowText, foreground)
        widget.setPalette(palette)

        layout = QVBoxLayout(widget)
        row = QHBoxLayout()
        title = DragTitle(card.title, self.cards, index)
        title.setToolTip(card.title)
        title.edit.connect(lambda: self.board.edit_card(*loc))
        collapsed = card.key in self.board.collapsed
        toggle = QToolButton()
        toggle.setArrowType(Qt.ArrowType.RightArrow if collapsed else Qt.ArrowType.DownArrow)
        toggle.setToolTip("Espandi attività" if collapsed else "Comprimi attività")
        toggle.setAccessibleName(toggle.toolTip())
        toggle.clicked.connect(lambda: self.board.toggle_collapsed(card.key))
        menu = QToolButton()
        menu.setText("⋮")
        menu.setAccessibleName("Azioni attività")
        menu.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)
        actions = QMenu(menu)
        actions.addAction("Modifica…", lambda: self.board.edit_card(*loc))
        actions.addAction("Duplica", lambda: self.board.duplicate_card(*loc))
        if self.index == len(COLUMNS) - 1:
            actions.addAction("Archivia attività", lambda: self.board.archive_done(index))
        actions.addAction("Elimina…", lambda: self.board.delete_card(*loc))
        menu.setMenu(actions)
        row.addWidget(toggle)
        row.addWidget(title, 1)
        row.addWidget(menu)
        layout.addLayout(row)
        if card.due is not None:
            layout.addWidget(DueLabel(card.due, track_overdue=self.index < len(COLUMNS) - 1))
        if collapsed:
            return widget

        if card.description:
            label = QLabel()
            label.setTextFormat(Qt.TextFormat.PlainText)
            label.setText(card.description)
            label.setWordWrap(True)
            layout.addWidget(label)
        if card.checklist:
            completed = sum(checked for checked, _ in card.checklist)
            progress = QProgressBar()
            progress.setRange(0, len(card.checklist))
            progress.setValue(completed)
            progress.setFormat("%v su %m")
            layout.addWidget(progress)
            for item, (checked, text) in enumerate(card.checklist):
                check = QCheckBox(text.replace("&", "&&"))
                check.setChecked(checked)
                check.toggled.connect(lambda state, item=item: self.board.check_item(*loc, item, state))
                layout.addWidget(check)
        return widget
