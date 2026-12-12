import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from gpo_kanban.association import confirmed, request_pair, respond
from gpo_kanban.coordinator import MARKER, poll
from gpo_kanban.document import Document
from gpo_kanban.nas import prepare


class ReplicaTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        env = patch.dict(os.environ, XDG_STATE_HOME=str(self.root / "private"))
        env.start()
        self.addCleanup(env.stop)
        self.boards = self.root / "Board"
        self.exchange = self.root / "Scambio"
        self.boards.mkdir()
        self.exchange.mkdir()
        self.board = self.boards / "Prova.md"
        self.board.write_bytes((Path(__file__).parents[1] / "examples/preparazione-prove.md").read_bytes())
        token, _ = request_pair(self.boards, self.exchange)
        self.workspace = prepare(self.root)
        self.assertTrue(confirmed(self.boards, self.exchange, token))
        self.a, self.b = self.root / "a", self.root / "b"
        self.receive(self.a)
        self.receive(self.b)

    def receive(self, pc):
        for folder in (self.boards, self.exchange):
            shutil.copytree(folder, pc / folder.name, dirs_exist_ok=True)

    def send(self, pc):
        shutil.copytree(pc / "Scambio", self.exchange, dirs_exist_ok=True)
        poll(self.workspace, self.exchange)

    def edit(self, pc, title):
        doc = Document(pc / "Board/Prova.md")
        doc.apply(doc.board.rename(title))
        doc.save()
        return doc

    def test_alternate(self):
        for pc, title in ((self.a, "A"), (self.b, "B"), (self.a, "C")):
            self.receive(pc)
            doc = self.edit(pc, title)
            self.assertNotEqual(doc.data, self.board.read_bytes())
            self.send(pc)
            self.receive(pc)
            self.assertFalse(doc.check_external())
            self.assertIsNone(doc.outbox.request)
            self.assertEqual(doc.data, self.board.read_bytes())

    def test_divergent_recover_copy(self):
        first = self.edit(self.a, "Prima")
        second = self.edit(self.b, "Seconda")
        self.send(self.a)
        self.send(self.b)
        self.receive(self.b)
        recovered = Document(second.path)
        self.assertTrue(recovered.check_external())
        with self.assertRaises(OSError):
            recovered.save_as(second.path.with_name("Copia.md"), None)
        copy = self.root / "copia.md"
        recovered.save_as(copy, None)
        self.assertEqual(copy.read_bytes(), second.data)
        self.assertEqual(self.board.read_bytes(), first.data)
        self.assertEqual(Document(second.path).data, first.data)

    def test_offline_restart_and_followup(self):
        exchange = self.a / "Scambio"
        exchange.rename(self.a / "offline")
        doc = self.edit(self.a, "Uno")
        doc.apply(doc.board.rename("Due"))
        doc.save()
        (self.a / "offline").rename(exchange)
        recovered = Document(doc.path)
        self.assertEqual(recovered.board.title, "Due")
        for _ in range(2):
            self.assertFalse(recovered.check_external())
            self.send(self.a)
            self.receive(self.a)
        self.assertFalse(recovered.check_external())
        self.assertIsNone(recovered.outbox.request)
        self.assertEqual(self.board.read_bytes(), doc.data)

    def test_bad_receipt_keeps_pending(self):
        doc = self.edit(self.a, "Uno")
        result = self.a / "Scambio" / f"result-{doc.outbox.request.identifier}.json"
        result.write_text('{"status":"applied"}')
        doc.check_external()
        self.assertTrue(doc.outbox.file.exists())
        self.assertIn("incoerente", doc.outbox.status)

    def test_repeat_pair_and_expiry(self):
        token, _ = request_pair(self.boards, self.exchange)
        respond(self.boards, self.exchange, self.workspace)
        self.assertTrue(confirmed(self.boards, self.exchange, token))
        late, expires = request_pair(self.boards, self.exchange)
        with patch("gpo_kanban.association.time.time", return_value=expires+1):
            respond(self.boards, self.exchange, self.workspace)
        self.assertFalse(confirmed(self.boards, self.exchange, late))
        self.assertEqual(prepare(self.root), self.workspace)

    def test_board_before_receipt_and_missing_marker(self):
        doc = self.edit(self.a, "Ricevuta in ritardo")
        self.send(self.a)
        doc.path.write_bytes(self.board.read_bytes())
        self.assertFalse(doc.check_external())
        self.assertTrue(doc.outbox.file.exists())
        (doc.path.parent / MARKER).unlink()
        with self.assertRaises(OSError):
            Document(doc.path)
        self.receive(self.a)
        recovered = Document(doc.path)
        self.assertFalse(recovered.check_external())
        self.assertIsNone(recovered.outbox.request)

    def test_missing_proof_cannot_initialize_new_pair(self):
        root = self.root / "new"
        boards, exchange = root / "Board", root / "Scambio"
        boards.mkdir(parents=True)
        exchange.mkdir()
        token, _ = request_pair(boards, exchange)
        (boards / f"init-{token}.json").unlink()
        self.assertIsNone(prepare(root))
        self.assertFalse((boards / MARKER).exists())
        self.assertFalse((exchange / MARKER).exists())
