import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

from gpo_kanban.document import Document, ExternalChange
from gpo_kanban.markdown import Board, Card, MarkdownError

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "preparazione-prove.md"
ARCHIVE = "## Archive\r\n\r\n### Storico\nTesto ancora intatto."
SAMPLE = (
    "\n# Prove \\#2\r\n\n## To Do\r\n\n"
    "### Attività\r\n<!-- gpo-color: #aabbcc -->\r\n\nUn paragrafo.\n\n"
    "```markdown\n## Non è una colonna\n### Altro\n- [ ] Esempio\n```\n"
    "\\- [ ] Letterale\n\n- [X] Fatto\r\n\n- [ ] Da fare\n\n"
    "### Attività\nSeconda.\n\n## In Progress\n\n## Done\n\n" + ARCHIVE
)


class MarkdownTests(unittest.TestCase):
    def test_change_and_remove_color_with_either_metadata_order(self):
        title = "### A\r\n"
        color = "<!-- gpo-color: #aabbcc -->\n"
        due = "<!-- gpo-due: 2028-02-29 -->\r\n"
        rest = ("\r\n", "Descrizione\n", "- [X] Fatto\r\n")
        for metadata in ((color, due), (due, color)):
            with self.subTest(metadata=metadata):
                raw = (title, *metadata, *rest)
                card = Card.parse(raw, 1)
                changed = card.edit(card.title, "\r\n", card.description, "#ffffff", card.checklist)
                self.assertEqual(changed.raw, tuple(line.replace("#aabbcc", "#ffffff") for line in raw))
                self.assertEqual(changed.color, "#ffffff")
                removed = changed.edit(card.title, "\r\n", card.description, "", card.checklist)
                self.assertEqual(removed.raw, (title, due, *rest))
                self.assertEqual(removed.color, "")
                self.assertEqual(removed.due, card.due)

    def test_due_metadata_changes_only_the_affected_line(self):
        board = Board.parse(SAMPLE)
        card = board.columns[0][0]
        due = date(2028, 2, 29)
        dated = card.with_due(due, board.ending)
        self.assertIsNone(card.due)
        self.assertEqual(dated.raw[:2], card.raw[:2])
        self.assertEqual(dated.raw[2], "<!-- gpo-due: 2028-02-29 -->" + board.ending)
        self.assertEqual(dated.raw[3:], card.raw[2:])
        self.assertEqual(dated.with_due(None, board.ending), card)
        reordered = Card.parse([dated.raw[0], dated.raw[2], dated.raw[1], *dated.raw[3:]], 1)
        edited = reordered.edit("Nuovo", board.ending, "Descrizione nuova", card.color, card.checklist)
        self.assertEqual(edited.raw[1:3], reordered.raw[1:3])
        self.assertEqual(edited.due, due)
        with self.assertRaisesRegex(MarkdownError, "scadenza"):
            Card.parse(["### A\n", "<!-- gpo-due: 2026-02-29 -->\n"], 1)

    def test_round_trip_and_move_preserve_raw_blocks(self):
        board = Board.parse(SAMPLE)
        first, second = board.columns[0]
        self.assertEqual(board.render(), SAMPLE)
        self.assertEqual(board.title, "Prove #2")
        self.assertEqual(first.title, second.title)
        self.assertIn("## Non è una colonna\n### Altro", first.description)
        self.assertTrue(first.description.endswith("- [ ] Letterale"))
        self.assertEqual(first.checklist, ((True, "Fatto"), (False, "Da fare")))
        moved = Board.parse(board.move(0, 0, 1, 0).render())
        self.assertEqual(moved.columns, ((second,), (first,), ()))
        self.assertEqual(moved.render().split("## Archive")[1], ARCHIVE.split("## Archive")[1])
        self.assertEqual(moved.archive.cards[0].title, "Storico")

    def test_legacy_unstructured_archive_is_preserved(self):
        source = SAMPLE.replace("### Storico", "Storico della board")
        board = Board.parse(source)
        self.assertTrue(board.archive.error)
        self.assertEqual(board.rename("Nuovo").render(), source.replace(r"Prove \#2", "Nuovo"))
        with self.assertRaises(MarkdownError):
            board.archive_done()

    def test_reorder_and_move_from_eof(self):
        board = Board.parse("# Board\n## To Do\n## In Progress\n### A\n### B\n## Done\n### C")
        moved = board.move(2, 0, 1, 0).move(1, 2, 1, 1)
        self.assertEqual([card.title for card in Board.parse(moved.render()).columns[1]], ["C", "B", "A"])

    def test_card_edit_preserves_unedited_source_lines(self):
        board = Board.parse(SAMPLE)
        card = board.columns[0][0]
        edited = card.edit("Nuovo # titolo", board.ending, card.description, "#ffffff", card.checklist)
        self.assertEqual(edited.raw[2:], card.raw[2:])
        spuntata = card.toggle(0, False)
        self.assertEqual("".join(spuntata.raw), "".join(card.raw).replace("- [X] Fatto", "- [ ] Fatto"))
        description = card.edit(card.title, board.ending, "Descrizione nuova", card.color, card.checklist)
        self.assertEqual(description.raw[-4:], card.raw[-4:])
        self.assertEqual(description.description, "Descrizione nuova")
        checklist = card.edit(card.title, board.ending, card.description, card.color, ((True, "Fatto"), (True, "Nuova")))
        self.assertEqual(checklist.raw[:card.item_lines[1]], card.raw[:card.item_lines[1]])
        self.assertEqual(checklist.checklist, ((True, "Fatto"), (True, "Nuova")))
        no_items = card.edit(card.title, board.ending, "", "", ())
        self.assertEqual((no_items.description, no_items.checklist, no_items.color), ("", (), ""))

    def test_generate_reserved_description_and_escaped_title(self):
        description = "### Titolo letterale\n\\- [ ] Voce letterale\n~~~~\n## Done\n~~~~"
        card = Card.create("A # \\ B", "\n", description, checklist=((True, "È fatto"),))
        self.assertEqual(card.title, "A # \\ B")
        self.assertEqual(card.description, description)
        with self.assertRaises(MarkdownError):
            Card.create("Titolo", "\n", "```python\nprint(0)")

    def test_invalid_structure(self):
        cases = (
            (SAMPLE.replace("## In Progress", "## To Do"), "colonna"),
            (SAMPLE.replace("#aabbcc", "#xyz123"), "colore"),
            (SAMPLE.replace("- [ ] Da fare", "testo libero"), "checklist"),
            (SAMPLE.replace("## Done", "## Imprevista"), "colonna"),
            (SAMPLE.replace("```\n\\-", "\\-"), "blocco di codice"),
        )
        for source, diagnostic in cases:
            with self.subTest(diagnostic=diagnostic), self.assertRaisesRegex(MarkdownError, f"Riga [0-9]+: .*{diagnostic}"):
                Board.parse(source)


class DocumentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "board.md"
        self.path.write_bytes(EXAMPLE.read_bytes())
        self.doc = Document(self.path)

    def test_save_rename_and_history_isolation(self):
        other = Document()
        board = self.doc.board
        card = board.columns[0][0]
        index = 0
        changes = [board.rename("Riunione #1")]
        changes.append(changes[-1].set_card(0, 1, Card.create("Altra attività", "\n")))
        changes.append(changes[-1].set_card(0, index, card.edit(card.title, "\n", "Descrizione", card.color, card.checklist)))
        changes.append(changes[-1].set_card(0, index, changes[-1].columns[0][index].edit(card.title, "\n", "Descrizione", "#ffffff", card.checklist)))
        changes.append(changes[-1].set_card(0, index, changes[-1].columns[0][index].toggle(0, False)))
        changes.append(changes[-1].move(0, index, 2, 0))
        changes.append(changes[-1].set_card(2, index, None))
        for change in changes:
            self.doc.apply(change)
            self.doc.save()
            self.assertEqual(Document(self.path).board, change)
        for previous in reversed([board, *changes[:-1]]):
            self.doc.undo()
            self.doc.save()
            self.assertEqual(Document(self.path).board, previous)
        for change in changes:
            self.doc.redo()
            self.doc.save()
            self.assertEqual(Document(self.path).board, change)
        self.assertEqual(other.board, Board.new())
        self.assertFalse(other.past)

    def test_archive_round_trip_history_and_external_change(self):
        original = Board.parse(SAMPLE).move(0, 0, 2, 0).move(0, 0, 2, 1)
        dated = original.columns[-1][0].with_due(date(2026, 12, 12), original.ending)
        original = original.set_card(2, 0, dated)
        self.path.write_bytes(original.render().encode())
        doc = Document(self.path)
        before = doc.data
        first, second = doc.board.columns[-1]
        for operation, done, archive in (
            (lambda board: board.archive_done(0), (second,), ("Storico", first.title)),
            (lambda board: board.archive_done(), (), ("Storico", first.title, second.title)),
            (lambda board: board.restore_archived(1), (first,), ("Storico", second.title)),
        ):
            doc.apply(operation(doc.board))
            doc.save()
            after = doc.data
            reopened = Document(self.path).board
            self.assertEqual(reopened.columns[-1], done)
            self.assertEqual(tuple(card.title for card in reopened.archive.cards), archive)
            saved_card = next(card for card in (*reopened.columns[-1], *reopened.archive.cards) if card.due)
            self.assertEqual(saved_card.due, dated.due)
            doc.undo()
            doc.save()
            self.assertEqual(self.path.read_bytes(), before)
            doc.redo()
            doc.save()
            self.assertEqual(self.path.read_bytes(), after)
            before = after
        self.assertEqual(doc.board.columns[-1][0].raw, first.raw)
        external = before + b"\n"
        self.path.write_bytes(external)
        doc.apply(doc.board.archive_done())
        with self.assertRaises(ExternalChange):
            doc.save()
        self.assertEqual(self.path.read_bytes(), external)

    def test_atomic_failure_retains_original_and_can_retry(self):
        original = self.path.read_bytes()
        self.path.chmod(0o640)
        self.doc.apply(self.doc.board.rename("Modificata"))
        with patch("gpo_kanban.document.os.replace", side_effect=PermissionError("scrittura negata")):
            with self.assertRaises(PermissionError):
                self.doc.save()
        self.assertEqual(self.path.read_bytes(), original)
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])
        self.assertTrue(self.doc.dirty)
        self.doc.save()
        self.assertEqual(Document(self.path).board.title, "Modificata")
        self.assertEqual(self.path.stat().st_mode & 0o777, 0o640)

    def test_external_change_save_as_with_and_without_local_changes(self):
        for dirty in (False, True):
            with self.subTest(dirty=dirty):
                self.path.write_bytes(EXAMPLE.read_bytes())
                doc = Document(self.path)
                if dirty:
                    doc.apply(doc.board.rename("Locale"))
                external = doc.saved.replace(b"## Done", b"## Done\n\n### Esterna")
                self.path.write_bytes(external)
                self.assertTrue(doc.check_external())
                with self.assertRaises(ExternalChange):
                    doc.save_as(self.path, external)
                copy = self.path.with_name(f"copy-{dirty}.md")
                with patch("gpo_kanban.document.os.replace", side_effect=PermissionError):
                    with self.assertRaises(PermissionError):
                        doc.save_as(copy, None)
                self.assertTrue(doc.conflict)
                doc.save_as(copy, None)
                self.assertEqual(copy.read_bytes(), doc.data)
                self.assertEqual(self.path.read_bytes(), external)
                self.assertFalse(doc.conflict)
                doc.apply(doc.board.rename("Salvata nella copia"))
                doc.save()
                self.assertEqual(Document(copy).board.title, "Salvata nella copia")
                self.assertEqual(self.path.read_bytes(), external)

    def test_file_disappears_or_reload_fails(self):
        self.path.unlink()
        self.assertTrue(self.doc.check_external())
        self.doc.apply(self.doc.board.rename("Locale"))
        with self.assertRaises(ExternalChange):
            self.doc.save()
        self.path.write_bytes(b"formato non valido")
        with self.assertRaises(MarkdownError):
            self.doc.reload()
        self.assertTrue(self.doc.conflict)
        self.assertEqual(self.doc.board.title, "Locale")
        self.path.write_bytes(EXAMPLE.read_bytes())
        self.doc.reload()
        self.assertFalse(self.doc.conflict)
        self.assertFalse(self.doc.past)

    def test_detect_new_destination_created_before_replace(self):
        target = self.path.with_name("nuovo.md")
        target.write_bytes(b"altro processo")
        with self.assertRaises(ExternalChange):
            self.doc.save_as(target, None)
        self.assertEqual(target.read_bytes(), b"altro processo")
        self.assertEqual(self.doc.path, self.path)

    def test_new_document_first_save(self):
        doc = Document()
        doc.apply(doc.board.rename("Nuovo documento"))
        self.assertTrue(doc.dirty)
        path = self.path.with_name("nuovo.md")
        doc.save_as(path, None)
        self.assertEqual(Document(path).board.title, "Nuovo documento")
        self.assertFalse(doc.dirty)


if __name__ == "__main__":
    unittest.main()
