"""Exercise the window with Qt events and controlled file-dialog responses."""

import base64
import json
import os
import select
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QCoreApplication, QEvent, QMimeData, QPoint, QPointF, QRect, QSettings, Qt, QTimer
from PySide6.QtGui import QColor, QDragMoveEvent, QDropEvent, QPalette, QTextCursor
from PySide6.QtTest import QTest
from PySide6.QtWidgets import (
    QApplication, QCheckBox, QFileDialog, QLabel, QLineEdit, QMessageBox, QProgressBar,
    QTextBrowser, QToolButton,
)

from gpo_kanban import __version__
from gpo_kanban.cards import CARD_MIME, DragTitle, DueLabel, Editor, MarkdownField
from gpo_kanban.coordinator import READY, digest, setup
from gpo_kanban.document import Document
from gpo_kanban.window import CardBrowser, Window

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "preparazione-prove.md"


class WindowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "esempio.md"
        self.path.write_bytes(EXAMPLE.read_bytes())
        settings = self.path.with_suffix(".ini")
        factory = patch("gpo_kanban.window.QSettings",
                        side_effect=lambda *_: QSettings(str(settings), QSettings.Format.IniFormat))
        factory.start()
        self.addCleanup(factory.stop)
        self.window = Window()
        self.window.show()
        self.window.activateWindow()
        self.assertTrue(QTest.qWaitForWindowExposed(self.window))
        self.assertTrue(QTest.qWaitForWindowActive(self.window))
        self.addCleanup(self.window.deleteLater)
        self.addCleanup(self.window.hide)

    def shortcut(self, key, modifiers=Qt.KeyboardModifier.ControlModifier):
        QTest.keyClick(self.window.focusWidget() or self.window, key, modifiers)
        QApplication.processEvents()

    def wait_until(self, predicate):
        for _ in range(250):
            if predicate():
                return
            QTest.qWait(20)
        self.assertTrue(predicate())

    def test_open_dialog_remembers_only_successful_openings(self):
        boards = self.path.parent / "Board"
        boards.mkdir()
        board = boards / "valida.md"
        board.write_bytes(self.path.read_bytes())
        key = "lastOpenDirectory"
        with patch.object(QFileDialog, "getOpenFileName", return_value=(str(board), "")) as choose, \
                patch.object(QMessageBox, "warning") as warn:
            self.window.open_dialog()
            self.assertEqual(self.window.settings.value(key), str(boards))
            self.window.settings.sync()
            reopened = Window()
            self.addCleanup(reopened.deleteLater)
            choose.return_value = ("", "")
            reopened.open_dialog()
            self.assertEqual(choose.call_args.args[2], str(boards))
            choose.return_value = (str(self.path.parent / "mancante.md"), "")
            reopened.open_dialog()
            warn.assert_called_once()
            self.assertEqual(reopened.settings.value(key), str(boards))
            board.unlink()
            boards.rmdir()
            choose.return_value = ("", "")
            reopened.open_dialog()
            self.assertEqual(choose.call_args.args[2], "")

    def test_initialize_coordinator_from_menu(self):
        boards, exchange = (self.path.parent / name for name in ("Board", "Scambio"))
        boards.mkdir()
        exchange.mkdir()
        coordinator = self.window.coordinator
        marker = boards / "gpo-kanban-coordinator.json"
        with patch.object(QFileDialog, "getExistingDirectory") as choose, \
                patch.object(QMessageBox, "warning") as warn, \
                patch.object(QMessageBox, "information") as success:
            choose.side_effect = [str(boards), "", str(boards), str(boards), str(boards), str(exchange),
                                  str(boards), str(exchange)]
            coordinator.init_action.trigger()
            self.assertFalse(marker.exists())
            coordinator.init_action.trigger()
            warn.assert_called_once()
            self.assertFalse(marker.exists())
            coordinator.init_action.trigger()
            initial = marker.read_bytes()
            self.assertEqual(self.window.settings.value("coordinator/boards"), str(boards))
            coordinator.init_action.trigger()
            self.assertEqual(marker.read_bytes(), initial)
            self.assertEqual(success.call_count, 2)

    def test_coordinator_menu_applies_queued_draft_after_restart(self):
        boards, exchange = (self.path.parent / name for name in ("Board di prova", "Scambio di prova"))
        boards.mkdir()
        exchange.mkdir()
        workspace = setup(boards, exchange)
        board = boards / self.path.name
        base = self.path.read_bytes()
        board.write_bytes(base)
        draft = base.replace(b"# ", b"# Android - ", 1)
        coordinator = self.window.coordinator
        self.addCleanup(self.window.close)
        self.assertFalse(coordinator.stop_action.isEnabled())
        with patch.object(QFileDialog, "getExistingDirectory", return_value=str(boards)) as choose, \
                patch.object(QMessageBox, "warning") as warn:
            coordinator.start_action.trigger()
            self.wait_until(coordinator.stop_action.isEnabled)
            self.assertEqual(self.window.statusBar().currentMessage(), "Coordinatore in esecuzione.")
            self.assertFalse(coordinator.start_action.isEnabled())
            coordinator.stop_action.trigger()
            self.wait_until(coordinator.start_action.isEnabled)
            self.assertEqual(self.window.statusBar().currentMessage(), "Coordinatore fermato.")
            request_id = uuid4().hex
            request = {
                "workspace": workspace.identifier, "id": request_id, "board": board.name,
                "base": digest(base), "draft": base64.b64encode(draft).decode("ascii"),
            }
            (exchange / f"draft-{request_id}.json").write_text(json.dumps(request), encoding="utf-8")
            receipt = exchange / f"result-{request_id}.json"
            self.assertFalse(receipt.exists())
            self.assertEqual(board.read_bytes(), base)
            coordinator.start_action.trigger()
            self.assertEqual(choose.call_args.args[2], str(boards))
            self.wait_until(lambda: coordinator.stop_action.isEnabled() and receipt.exists())
        self.assertEqual(board.read_bytes(), draft)
        self.assertEqual(json.loads(receipt.read_bytes())["status"], "applied")
        self.assertTrue(self.window.close())
        self.assertEqual(self.window.statusBar().currentMessage(), "Coordinatore fermato.")
        warn.assert_not_called()

    def test_coordinator_menu_reports_invalid_folder_and_duplicate_process(self):
        boards, exchange = (self.path.parent / name for name in ("Board", "Scambio"))
        boards.mkdir()
        exchange.mkdir()
        coordinator = self.window.coordinator
        with patch.object(QFileDialog, "getExistingDirectory", return_value=str(boards)), \
                patch.object(QMessageBox, "warning") as warn:
            coordinator.start_action.trigger()
            self.assertIn("--init", warn.call_args.args[2])
            self.assertTrue(coordinator.start_action.isEnabled())
            setup(boards, exchange)
            with subprocess.Popen(
                [sys.executable, "-m", "gpo_kanban.coordinator",
                 "--boards", str(boards), "--exchange", str(exchange)],
                stdout=subprocess.PIPE,
                cwd=EXAMPLE.parents[1],
            ) as cli:
                try:
                    self.assertTrue(select.select([cli.stdout], [], [], 5)[0])
                    self.assertEqual(cli.stdout.readline().strip(), READY)
                    coordinator.start_action.trigger()
                    self.wait_until(lambda: warn.call_count == 2)
                    self.assertIn("già attivo", warn.call_args.args[2])
                    self.assertTrue(coordinator.start_action.isEnabled())
                    self.assertFalse(coordinator.stop_action.isEnabled())
                    self.assertIsNone(cli.poll())
                finally:
                    cli.terminate()
                    cli.wait(timeout=5)

    def test_due_editor_persistence_and_keyboard_scope(self):
        other = self.path.with_name("altra.md")
        other.write_bytes(self.path.read_bytes())
        self.window.open_path(other)
        self.window.open_path(self.path)
        view = self.window.active
        todo, ongoing, done = (column.cards for column in view.columns)
        todo.setFocus()
        self.shortcut(Qt.Key.Key_Home, Qt.KeyboardModifier.NoModifier)
        self.assertEqual(todo.currentRow(), 0)
        past = date.today() - timedelta(days=1)

        def date_card():
            dialog = self.app.activeModalWidget()
            if dialog is None:
                return
            dialog.add_due.click()
            QTest.mouseClick(dialog.due, Qt.MouseButton.LeftButton,
                             pos=QPoint(dialog.due.width() - 8, dialog.due.height() // 2))
            calendar = dialog.due.calendarWidget()
            self.calendar_popup = calendar.isVisible()
            calendar.window().hide()
            dialog.due.setDate(past)
            dialog.accept()

        self.calendar_popup = False
        QTimer.singleShot(0, date_card)
        self.shortcut(Qt.Key.Key_Return, Qt.KeyboardModifier.NoModifier)
        self.assertTrue(self.calendar_popup)
        self.window.activateWindow()
        self.assertTrue(QTest.qWaitForWindowActive(self.window))
        self.assertEqual(Document(self.path).board.columns[0][0].due, past)
        original = self.path.read_bytes()
        modifiers = Qt.KeyboardModifier.ControlModifier | Qt.KeyboardModifier.ShiftModifier
        check = todo.itemWidget(todo.item(0)).findChild(QCheckBox)
        check.setFocus()
        self.shortcut(Qt.Key.Key_Right, modifiers)
        self.assertEqual(self.path.read_bytes(), original)
        view.columns[0].begin()
        self.shortcut(Qt.Key.Key_Right, modifiers)
        self.assertEqual(self.path.read_bytes(), original)
        view.columns[0].end()
        todo.setFocus()
        self.shortcut(Qt.Key.Key_Left, modifiers)
        self.assertEqual(self.path.read_bytes(), original)
        self.shortcut(Qt.Key.Key_Right, modifiers)
        self.assertTrue(ongoing.hasFocus())
        self.assertEqual(view.columns[0].heading.text(), "To Do (0)")
        view.collapse_all(True)
        labels = ongoing.itemWidget(ongoing.currentItem()).findChildren(QLabel)
        self.assertEqual(len(labels), 2)
        self.assertTrue(labels[1].text().startswith("Scaduta il "))
        self.shortcut(Qt.Key.Key_Left, modifiers)
        self.assertTrue(todo.hasFocus())
        self.shortcut(Qt.Key.Key_Right, modifiers)
        self.shortcut(Qt.Key.Key_Right, modifiers)
        self.shortcut(Qt.Key.Key_Right, modifiers)
        self.assertTrue(done.hasFocus())
        self.assertEqual(Document(self.path).board.columns[2][-1].due, past)
        self.assertNotIn(b"gpo-due", other.read_bytes())
        self.window.undo.trigger()
        self.assertEqual(Document(self.path).board.columns[1][-1].due, past)
        self.window.redo.trigger()
        view.archive_done()

        def restore(dialog):
            self.assertIn("Scadenza:", dialog.details.toPlainText())
            self.assertNotIn("Scaduta", dialog.details.toPlainText())
            dialog.buttons.itemAt(0).widget().click()

        with patch.object(CardBrowser, "exec", restore):
            view.browse_archive()

        def change_date(dialog):
            dialog.due.setDate(date.today() + timedelta(days=1))
            dialog.accept()
            return dialog.result()

        with patch.object(Editor, "exec", change_date):
            view.edit_card(2, 0)
        self.assertEqual(Document(self.path).board.columns[2][0].due, date.today() + timedelta(days=1))

        def remove_date(dialog):
            dialog.clear_due.click()
            dialog.accept()
            return dialog.result()

        with patch.object(Editor, "exec", remove_date):
            view.edit_card(2, 0)
        self.assertNotIn(b"gpo-due", self.path.read_bytes())

    def test_due_labels_for_today_future_and_undated_cards(self):
        today = date.today()
        future = today + timedelta(days=1)
        self.path.write_text(
            f"# Prove\n## To Do\n### Oggi\n<!-- gpo-due: {today} -->\n"
            f"### Domani\n<!-- gpo-due: {future} -->\n### Nessuna\n## In Progress\n## Done\n"
        )
        self.window.open_path(self.path)
        view = self.window.active
        cards = view.columns[0].cards
        for collapsed in (False, True):
            view.collapse_all(collapsed)
            for index in range(3):
                labels = cards.itemWidget(cards.item(index)).findChildren(QLabel)
                self.assertEqual(len(labels), 2 if index < 2 else 1)
                if index < 2:
                    self.assertTrue(labels[1].text().startswith("Scade il "))

    def test_open_boards_update_due_labels_when_the_day_changes(self):
        today = date(2026, 12, 31)
        tomorrow = today + timedelta(days=1)
        content = (f"# Prove\n## To Do\n### Oggi\n<!-- gpo-due: {today} -->\n"
                   f"## In Progress\n### Domani\n<!-- gpo-due: {tomorrow} -->\n"
                   f"## Done\n### Finita\n<!-- gpo-due: {today} -->\n")
        other = self.path.with_name("altra.md")
        for path in (self.path, other):
            path.write_text(content)

        with patch("gpo_kanban.window.date") as window_date, patch("gpo_kanban.cards.date") as cards_date:
            window_date.today.return_value = cards_date.today.return_value = today
            self.window.monitor.timeout.emit()
            self.window.open_path(self.path)
            self.window.active.collapse_all(True)
            self.window.open_path(other)
            active_list = self.window.active.columns[0].cards
            active_list.setFocus()
            active_list.setCurrentRow(0)
            labels_by_view = [
                [column.cards.itemWidget(column.cards.item(0)).findChild(DueLabel) for column in view.columns]
                for view in self.window.views()
            ]
            for overdue, future, done in labels_by_view:
                self.assertEqual(overdue.text(), "Scade il 31 dicembre")
                self.assertEqual(future.text(), "Scade il 1 gennaio 2027")
                self.assertEqual(done.text(), "Scadenza: 31 dicembre")
            window_date.today.return_value = cards_date.today.return_value = tomorrow
            self.window.monitor.timeout.emit()

        for overdue, future, done in labels_by_view:
            self.assertEqual(overdue.text(), "Scaduta il 31 dicembre 2026")
            self.assertEqual(future.text(), "Scade il 1 gennaio")
            self.assertEqual(done.text(), "Scadenza: 31 dicembre 2026")
        self.assertTrue(active_list.hasFocus())
        self.assertEqual(active_list.currentRow(), 0)
        for path in (self.path, other):
            self.assertEqual(path.read_text(), content)

    def test_recent_menu_reopens_switches_tabs_and_reports_missing_files(self):
        other = self.path.with_name("altra & A.md")
        other.write_bytes(self.path.read_bytes())
        alias = self.path.with_name("alias.md")
        alias.symlink_to(self.path)
        for path in (self.path, other, alias):
            self.window.open_path(path)
        self.assertEqual(self.window.tabs.count(), 2)
        self.assertEqual(self.window.active.document.path, self.path)
        restarted = Window()
        self.addCleanup(restarted.deleteLater)
        restarted.populate_recent()
        first, second = restarted.recent_menu.actions()
        self.assertEqual(first.text(), str(self.path))
        self.assertEqual(second.text(), str(other).replace("&", "&&"))
        first.trigger()
        second.trigger()
        first.trigger()
        self.assertEqual(restarted.tabs.count(), 2)
        self.assertEqual(restarted.active.document.path, self.path)
        other.rename(other.with_suffix(".spostata"))
        with patch.object(QMessageBox, "warning") as warning:
            second.trigger()
        warning.assert_called_once()
        self.assertEqual(restarted.active.document.path, self.path)
        self.assertEqual(restarted.recent_paths(), [str(self.path), str(other)])

    def test_shortcuts_first_save_and_consecutive_input(self):
        first = self.path.with_name("prima.md")
        second = self.path.with_name("seconda.md")
        self.shortcut(Qt.Key.Key_N)
        column = self.window.active.columns[0]
        QTest.mouseClick(column.add, Qt.MouseButton.LeftButton)
        with patch.object(QFileDialog, "getSaveFileName", return_value=(str(first), "")) as dialog:
            for title in ("Alfa", "Beta"):
                QTest.keyClicks(column.input, title)
                QTest.keyClick(column.input, Qt.Key.Key_Return)
            dialog.assert_called_once()
        QTest.keyClick(column.input, Qt.Key.Key_Escape)
        self.assertTrue(column.input.isHidden())
        self.assertEqual([card.title for card in Document(first).board.columns[0]], ["Alfa", "Beta"])
        with patch.object(QFileDialog, "getOpenFileName", side_effect=[(str(self.path), ""), (str(first), "")]):
            self.shortcut(Qt.Key.Key_O)
            self.shortcut(Qt.Key.Key_O)
        self.assertEqual(self.window.tabs.count(), 2)
        self.assertEqual(self.window.active.document.path, first)
        with patch.object(QFileDialog, "getSaveFileName", return_value=(str(second), "")):
            self.shortcut(Qt.Key.Key_S, Qt.KeyboardModifier.ControlModifier | Qt.KeyboardModifier.ShiftModifier)
        self.assertEqual(second.read_bytes(), first.read_bytes())
        self.shortcut(Qt.Key.Key_W)
        self.assertEqual(self.window.tabs.count(), 1)
        self.assertEqual(self.window.active.document.path, self.path)

    def test_paste_list_saves_in_target_column_with_one_history_entry(self):
        other = self.path.with_name("altra.md")
        original = self.path.read_bytes()
        other.write_bytes(original)
        self.window.open_path(other)
        self.window.open_path(self.path)
        view = self.window.active
        column = view.columns[1]
        with patch.object(QApplication, "clipboard") as clipboard:
            clipboard.return_value.text.return_value = " \r\n\t"
            QTest.mouseClick(column.paste, Qt.MouseButton.LeftButton)
            self.assertEqual(self.path.read_bytes(), original)
            self.assertFalse(view.document.past)

            clipboard.return_value.text.return_value = "  Alfa\r\n\r\n# Bé ta\r\nGamma  "
            QTest.mouseClick(column.paste, Qt.MouseButton.LeftButton)

        updated = self.path.read_bytes()
        board = Document(self.path).board
        before = Document(other).board
        self.assertEqual([card.title for card in board.columns[1]],
                         [before.columns[1][0].title, "Alfa", "# Bé ta", "Gamma"])
        self.assertEqual(board.columns[0], before.columns[0])
        self.assertEqual(board.columns[2], before.columns[2])
        self.assertEqual(other.read_bytes(), original)
        self.assertEqual(len(view.document.past), 1)
        self.window.undo.trigger()
        self.assertEqual(self.path.read_bytes(), original)
        self.window.redo.trigger()
        self.assertEqual(self.path.read_bytes(), updated)

    def test_paste_list_asks_once_for_new_board(self):
        self.window.new()
        column = self.window.active.columns[2]
        target = self.path.with_name("nuova.md")
        with (patch.object(QApplication, "clipboard") as clipboard,
              patch.object(QFileDialog, "getSaveFileName", return_value=(str(target), "")) as dialog):
            clipboard.return_value.text.return_value = "\n "
            QTest.mouseClick(column.paste, Qt.MouseButton.LeftButton)
            dialog.assert_not_called()
            clipboard.return_value.text.return_value = "Primo\nSecondo"
            QTest.mouseClick(column.paste, Qt.MouseButton.LeftButton)
            dialog.assert_called_once()
        self.assertEqual([card.title for card in Document(target).board.columns[2]], ["Primo", "Secondo"])

    def test_duplicate_from_card_menu_preserves_data_and_independence(self):
        other = self.path.with_name("altra.md")
        other.write_bytes(self.path.read_bytes())
        self.path.write_bytes(self.path.read_bytes().replace(
            b"<!-- gpo-color: #4A90E2 -->", b"<!-- gpo-color: #4A90E2 -->\n<!-- gpo-due: 2027-01-03 -->"
        ).replace(b"## In Progress", b"### Scheda successiva\n\n## In Progress"))
        self.window.open_path(other)
        self.window.open_path(self.path)
        view = self.window.active
        cards = view.columns[0].cards
        original, following = view.document.board.columns[0]
        before = self.path.read_bytes()
        other_before = other.read_bytes()
        menu_button = next(button for button in cards.itemWidget(cards.item(0)).findChildren(QToolButton)
                           if button.menu() is not None)
        next(action for action in menu_button.menu().actions() if action.text() == "Duplica").trigger()
        duplicated = self.path.read_bytes()
        self.assertEqual(Document(self.path).board.columns[0], (original, original, following))
        copy = view.document.board.columns[0][1]
        self.assertNotEqual(copy.key, original.key)
        self.assertEqual(other.read_bytes(), other_before)
        self.window.undo.trigger()
        self.assertEqual(self.path.read_bytes(), before)
        self.window.redo.trigger()
        self.assertEqual(self.path.read_bytes(), duplicated)

        copy_widget = cards.itemWidget(cards.item(1))
        copy_widget.findChildren(QCheckBox)[0].click()
        first, second, last = Document(self.path).board.columns[0]
        self.assertEqual(first, original)
        self.assertEqual(second.checklist, ((False, original.checklist[0][1]), original.checklist[1]))
        self.assertEqual(second.due, original.due)
        self.assertEqual(last, following)

    def test_edit_checklist_collapse_delete_and_help(self):
        self.window.open_path(self.path)
        view = self.window.active
        cards = view.columns[0].cards

        def card_widget():
            return cards.itemWidget(cards.item(0))

        def edit(dialog):
            dialog.title.setText("Titolo modificato")
            dialog.description.setPlainText("Descrizione modificata")
            dialog.accept()
            return dialog.result()

        with patch.object(Editor, "exec", edit):
            QTest.mouseDClick(card_widget().findChild(DragTitle), Qt.MouseButton.LeftButton)
        self.assertEqual(Document(self.path).board.columns[0][0].title, "Titolo modificato")
        self.assertEqual(card_widget().findChild(QProgressBar).text(), "1 su 2")
        checkbox = card_widget().findChildren(QCheckBox)[1]
        QTest.mouseClick(checkbox, Qt.MouseButton.LeftButton, pos=QPoint(6, checkbox.height() // 2))
        self.assertEqual(card_widget().findChild(QProgressBar).text(), "2 su 2")
        view.toggle_collapsed(view.document.board.columns[0][0].key)
        self.assertIsNone(card_widget().findChild(QProgressBar))
        self.window.expand.trigger()
        self.assertEqual(card_widget().findChild(QProgressBar).text(), "2 su 2")
        self.window.collapse.trigger()
        self.assertIsNone(card_widget().findChild(QProgressBar))
        with patch.object(QMessageBox, "question", return_value=QMessageBox.StandardButton.Yes):
            view.delete_card(0, 0)
        self.assertFalse(Document(self.path).board.columns[0])
        self.window.undo.trigger()
        self.assertEqual(len(Document(self.path).board.columns[0]), 1)

        def inspect_guide():
            dialog = self.app.activeModalWidget()
            self.guide_text = dialog.findChild(QTextBrowser).toPlainText()
            dialog.accept()

        QTimer.singleShot(0, inspect_guide)
        self.window.help()
        self.assertIn("Ricarica dal disco", self.guide_text)

    def test_closed_search_and_archive_dialogs_are_destroyed(self):
        self.window.open_path(self.path)
        view = self.window.active
        opened = []

        def dismiss():
            dialog = self.app.activeModalWidget()
            opened.append(dialog.windowTitle())
            dialog.reject()

        for action in (self.window.search_action, self.window.open_archive):
            for _ in range(10):
                QTimer.singleShot(0, dismiss)
                action.trigger()
                QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

        self.assertEqual(opened, ["Cerca nella board"] * 10 + ["Archivio"] * 10)
        self.assertEqual(view.findChildren(CardBrowser), [])

    def test_column_background_is_white_with_or_without_cards(self):
        dark = self.window.palette()
        dark.setColor(QPalette.ColorRole.Base, QColor("#242424"))
        dark.setColor(QPalette.ColorRole.WindowText, QColor("white"))
        self.window.setPalette(dark)
        self.window.new()
        self.window.open_path(self.path)
        for view in self.window.views():
            self.window.tabs.setCurrentWidget(view)
            QApplication.processEvents()
            for column in view.columns:
                image = column.cards.viewport().grab().toImage()
                self.assertEqual(image.pixelColor(image.width() // 2, image.height() - 3), QColor("white"))
        cards = self.window.active.columns[1].cards
        title = cards.itemWidget(cards.item(0)).findChild(DragTitle)
        self.assertEqual(title.palette().color(QPalette.ColorRole.WindowText), QColor("black"))

    def test_card_color_fills_the_card_interior(self):
        self.window.open_path(self.path)
        view = self.window.active
        cards = view.columns[0].cards
        for collapsed in (False, True):
            with self.subTest(collapsed=collapsed):
                view.collapse_all(collapsed)
                QApplication.processEvents()
                card = cards.itemWidget(cards.item(0))
                image = card.grab().toImage()
                margin = round(5 * image.devicePixelRatio())
                for x in (margin, image.width() - margin - 1):
                    self.assertEqual(image.pixelColor(x, image.height() // 2), QColor("#4A90E2"))

    def test_card_titles_have_contrast_in_dark_palette(self):
        palette = self.app.palette()
        self.addCleanup(self.app.setPalette, palette)
        dark = QPalette(palette)
        for role, color in ((QPalette.ColorRole.Base, "#242424"), (QPalette.ColorRole.Window, "#242424"),
                            (QPalette.ColorRole.Text, "white"), (QPalette.ColorRole.WindowText, "white")):
            dark.setColor(role, QColor(color))
        self.app.setPalette(dark)
        original = self.path.read_text()
        self.path.write_text(original + "\n### Tema scuro\n<!-- gpo-color: #17324d -->\n")
        self.window.open_path(self.path)
        for index, background, foreground in ((0, "#4a90e2", "#000000"), (1, "#ffffff", "#000000"),
                                              (2, "#17324d", "#ffffff")):
            cards = self.window.active.columns[index].cards
            item = cards.item(0)
            title = cards.itemWidget(item).findChild(DragTitle)
            area = QRect(title.mapTo(cards.viewport(), QPoint(0, 0)), title.size())
            for selected in (False, True):
                with self.subTest(background=background, selected=selected):
                    if selected:
                        cards.setFocus()
                        cards.setCurrentItem(item)
                    else:
                        self.window.tabs.tabBar().setFocus()
                        cards.clearSelection()
                    QApplication.processEvents()
                    self.assertEqual(item.isSelected(), selected)
                    image = cards.viewport().grab(area).toImage()
                    colors = {image.pixelColor(x, y).name()
                              for y in range(image.height()) for x in range(image.width())}
                    self.assertIn(background, colors)
                    self.assertIn(foreground, colors)

    def test_search_archive_counts_and_about(self):
        other = self.path.with_name("altra.md")
        other.write_text("# Altra\n## To Do\n### Ago altrove\n## In Progress\n## Done\n")
        self.path.write_text(
            "# Prove\n## To Do\n### Ago nel titolo\n## In Progress\n"
            "### Seconda\nL’ago è qui.\n## Done\n### Terza\n"
            "<!-- gpo-color: #4A90E2 -->\n- [x] Cercare l’ago\n### Quarta"
        )
        self.window.open_path(other)
        self.window.open_path(self.path)
        view = self.window.active
        view.collapse_all(True)

        found = []

        def find(dialog):
            dialog.findChild(QLineEdit).setText("AGO")
            found.extend(dialog.results.item(i).text() for i in range(dialog.results.count()))

        with patch.object(CardBrowser, "exec", find):
            self.shortcut(Qt.Key.Key_F)
        self.assertEqual(found, ["To Do — Ago nel titolo", "In Progress — Seconda", "Done — Terza"])

        view.archive_done(0)
        self.assertEqual(view.columns[-1].heading.text(), "Done (1)")
        self.window.archive_all.trigger()
        self.assertEqual(view.columns[-1].heading.text(), "Done (0)")

        def restore(dialog):
            details = dialog.details.toPlainText()
            self.assertIn("#4A90E2", details)
            self.assertIn("☑ Cercare l’ago", details)
            dialog.buttons.itemAt(0).widget().click()

        with patch.object(CardBrowser, "exec", restore):
            self.window.open_archive.trigger()
        self.assertEqual(view.columns[-1].heading.text(), "Done (1)")
        self.assertEqual(Document(self.path).board.columns[-1][0].title, "Terza")
        with patch.object(QMessageBox, "about") as about:
            menus = self.window.menuBar().actions()
            self.assertEqual([menu.text() for menu in menus[-2:]], ["&Aiuto", "&Info"])
            menus[-1].menu().actions()[0].trigger()
            self.assertEqual(f"GPO Kanban\nVersione {__version__}", about.call_args.args[2])

    def test_drop_indicator_and_conflict_recovery(self):
        self.window.open_path(self.path)
        view = self.window.active
        original = view.columns[0].cards
        target = view.columns[2].cards
        untouched = view.columns[1].cards
        untouched_widget = untouched.itemWidget(untouched.item(0))
        title = original.itemWidget(original.item(0)).findChild(DragTitle)
        mime = QMimeData()
        mime.setData(CARD_MIME, b"card")

        class Move(QDragMoveEvent):
            def source(self):
                return title

        class Drop(QDropEvent):
            def source(self):
                return title

        args = (Qt.DropAction.MoveAction, mime, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier)
        target.dragMoveEvent(Move(QPoint(10, 12), *args))
        self.assertTrue(target.line.isVisible())
        target.dropEvent(Drop(QPointF(10, 12), *args))
        QApplication.processEvents()
        self.assertFalse(target.line.isVisible())
        self.assertEqual(target.count(), 1)
        self.assertIs(untouched.itemWidget(untouched.item(0)), untouched_widget)
        self.assertFalse(Document(self.path).board.columns[0])
        external = EXAMPLE.read_bytes()
        moved = self.path.read_bytes()
        self.window.undo.trigger()
        self.assertEqual(self.path.read_bytes(), external)
        self.window.redo.trigger()
        self.assertEqual(self.path.read_bytes(), moved)
        self.path.write_bytes(external)
        self.window.check_files()
        self.assertTrue(view.notice.isVisible())
        self.assertTrue(view.document.conflict)

        with patch.object(QFileDialog, "getSaveFileName", return_value=("", "")):
            QTest.mouseClick(view.save_copy, Qt.MouseButton.LeftButton)
        self.assertTrue(view.document.conflict)
        copy = self.path.with_name("recupero.md")
        with patch.object(QFileDialog, "getSaveFileName", return_value=(str(copy), "")):
            QTest.mouseClick(view.save_copy, Qt.MouseButton.LeftButton)
        self.assertEqual(self.path.read_bytes(), external)
        self.assertFalse(view.document.conflict)
        self.assertEqual(len(Document(copy).board.columns[2]), 1)

    def test_title_edit_preserves_unicode_and_original_line_endings(self):
        original = EXAMPLE.read_text().replace(
            "Usare il copione", "Usare il\u00a0copione\u2029aggiornato"
        ).replace("Raccogliere le correzioni", "Raccogliere le\u00a0correzioni")
        original = original.replace("\n", "\r\n").encode()
        self.path.write_bytes(original)
        self.window.open_path(self.path)

        def edit(dialog):
            dialog.title.setText("Titolo aggiornato")
            dialog.accept()
            return dialog.result()

        with patch.object(Editor, "exec", edit):
            self.window.active.edit_card(0, 0)
        expected = original.replace(b"Preparare il materiale per gli attori", b"Titolo aggiornato")
        self.assertEqual(self.path.read_bytes(), expected)

    def test_save_as_rebinds_autosave_to_selected_hard_link(self):
        original = self.path.read_bytes()
        destination = self.path.with_name("destinazione.md")
        os.link(self.path, destination)
        self.window.open_path(self.path)
        view = self.window.active
        with patch.object(QFileDialog, "getSaveFileName", return_value=(str(destination), "")):
            with patch.object(QMessageBox, "question", return_value=QMessageBox.StandardButton.No):
                self.assertFalse(self.window.save_as(view))
                self.assertTrue(self.path.samefile(destination))
            with patch.object(QMessageBox, "question", return_value=QMessageBox.StandardButton.Yes):
                self.assertTrue(self.window.save_as(view))
        self.assertEqual(view.document.path, destination)
        view.apply(view.document.board.rename("Titolo nella destinazione"))
        self.assertEqual(self.path.read_bytes(), original)
        self.assertEqual(Document(destination).board.title, "Titolo nella destinazione")

    def test_quick_input_reports_multiline_paste_and_can_retry(self):
        self.window.open_path(self.path)
        column = self.window.active.columns[0]
        original = self.path.read_bytes()
        column.begin()
        column.input.insert("Prima\nSeconda")
        with patch.object(QMessageBox, "warning") as warning:
            QTest.keyClick(column.input, Qt.Key.Key_Return)
        warning.assert_called_once()
        self.assertIn("una sola riga", warning.call_args.args[2])
        self.assertEqual(column.input.text(), "Prima\nSeconda")
        self.assertEqual(self.path.read_bytes(), original)
        column.input.setText("Titolo valido")
        QTest.keyClick(column.input, Qt.Key.Key_Return)
        self.assertEqual(Document(self.path).board.columns[0][-1].title, "Titolo valido")
        self.assertEqual(column.input.text(), "")

    def test_checklist_edit_preserves_paragraph_separator_in_other_item(self):
        original = EXAMPLE.read_text().replace(
            "- [x] Raccogliere le correzioni", "- [X] A\u2029B"
        ).replace("- [ ] Preparare la copia per gli attori", "- [ ] D")
        original = original.replace("\n", "\r\n").encode()
        self.path.write_bytes(original)
        self.window.open_path(self.path)
        view = self.window.active

        def edit(dialog):
            dialog.checklist.moveCursor(QTextCursor.MoveOperation.End)
            dialog.checklist.moveCursor(QTextCursor.MoveOperation.Left, QTextCursor.MoveMode.KeepAnchor)
            dialog.checklist.insertPlainText("Due")
            dialog.accept()
            return dialog.result()

        with patch.object(Editor, "exec", edit):
            view.edit_card(0, 0)
        self.assertEqual(self.path.read_bytes(), original.replace(b"- [ ] D\r\n", b"- [ ] Due\r\n"))
        card = Document(self.path).board.columns[0][0]
        self.assertEqual(card.checklist, ((True, "A\u2029B"), (False, "Due")))
        cards = view.columns[0].cards
        widget = cards.itemWidget(cards.item(0))
        self.assertEqual(widget.findChild(QProgressBar).text(), "1 su 2")

    def test_markdown_field_distinguishes_literal_escape_from_paragraph_separator(self):
        source = r"\u2029 \\u2029 C:\tmp " + "\\\u2029\u2028\u00a0\nD"
        field = MarkdownField(source)
        field.moveCursor(QTextCursor.MoveOperation.End)
        field.insertPlainText("ue")
        self.assertEqual(field.markdown_text(), source + "ue")
