import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from gpo_kanban.association import confirmed, request_pair
from gpo_kanban.coordinator import MARKER, encode, existing_workspace, setup
from gpo_kanban.document import Document
from gpo_kanban.markdown import Board
from gpo_kanban.nas import prepare, root_lock, scan


class NasTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.boards = self.root / "Board"
        self.exchange = self.root / "Scambio"
        self.boards.mkdir()
        self.exchange.mkdir()
        (self.boards / "Prova.md").write_text("# Prova\n")

    def test_restart_requires_original_identity(self):
        request_pair(self.boards, self.exchange)
        original = prepare(self.root)
        self.assertEqual(prepare(self.root), original)
        (self.boards / MARKER).unlink()
        with self.assertRaises(ValueError):
            prepare(self.root)
        (self.exchange / MARKER).unlink()
        with self.assertRaises(ValueError):
            prepare(self.root)

    def test_no_adoption_of_unbound_drafts(self):
        (self.exchange / "draft-test.json").touch()
        with self.assertRaises(ValueError):
            prepare(self.root)
        self.assertFalse((self.boards / MARKER).exists())


class MultiPairTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        base = Path(temporary.name)
        self.root = base / "Kanban"
        self.state = base / "private"
        self.state.mkdir()
        self.first = self.create_pair(self.root / "Prova-NAS")
        self.second = self.create_pair(self.root / "Gruppo" / "Seconda")
        env = patch.dict(os.environ, XDG_STATE_HOME=str(base / "local"))
        env.start()
        self.addCleanup(env.stop)

    def create_pair(self, pair):
        (pair / "Board").mkdir(parents=True)
        (pair / "Scambio").mkdir()
        (pair / "Board/Prova.md").write_bytes(Board.new().render().encode())
        return pair

    def associate(self, pair):
        boards, exchange = pair / "Board", pair / "Scambio"
        token, _ = request_pair(boards, exchange)
        scan(self.root, self.state)
        self.assertTrue(confirmed(boards, exchange, token))
        return existing_workspace(boards, exchange, self.state)

    def edit(self, pair, title):
        doc = Document(pair / "Board/Prova.md")
        doc.apply(doc.board.rename(title))
        doc.save()
        return doc

    def test_isolation_conflict_and_unavailable_pair(self):
        first = self.associate(self.first)
        self.assertFalse((self.second / "Board" / MARKER).exists())
        second = self.associate(self.second)
        self.assertNotEqual(first.identifier, second.identifier)
        self.assertEqual(self.associate(self.first), first)
        self.assertEqual(len(list(self.state.glob(".gpo-kanban-*"))), 2)
        doc = self.edit(self.first, "Uno")
        other = self.edit(self.second, "Due")
        first_board = self.first / "Board/Prova.md"
        first_board.write_bytes(Board.new().rename("Modifica esterna").render().encode())
        scan(self.root, self.state)
        self.assertTrue(doc.check_external())
        self.assertFalse(other.check_external())
        self.assertEqual(other.path.read_bytes(), other.data)
        self.assertIsNone(other.outbox.request)
        self.assertFalse((second.state / f"result-{doc.outbox.request.identifier}.json").exists())
        (self.first / "Board" / MARKER).write_text("{}")
        next_doc = self.edit(self.second, "Tre")
        scan(self.root, self.state)
        self.assertEqual(next_doc.path.read_bytes(), next_doc.data)
        self.assertEqual(len(list(first.state.glob("result-*.json"))), 1)

    def test_legacy_binding_and_pending_recovery(self):
        boards, exchange = self.first / "Board", self.first / "Scambio"
        workspace = setup(boards, exchange, self.state)
        legacy = encode(dict(boards="/data/Board", exchange="/data/Scambio"))
        binding = workspace.state / "binding.json"
        binding.write_bytes(legacy)
        doc = self.edit(self.first, "In coda")
        proposal = doc.outbox.request
        (workspace.state / "pending.json").write_bytes(proposal.raw)
        scan(self.root, self.state)
        self.assertEqual(binding.read_bytes(), legacy)
        self.assertEqual(doc.path.read_bytes(), doc.data)
        self.assertFalse(doc.check_external())
        self.assertIsNone(doc.outbox.request)
        receipt = exchange / f"result-{proposal.identifier}.json"
        data = receipt.read_bytes()
        receipt.unlink()
        scan(self.root, self.state)
        self.assertEqual(receipt.read_bytes(), data)
        self.assertEqual(self.associate(self.first), workspace)

    def test_external_links_crossed_folders_and_copied_markers(self):
        outside = self.create_pair(self.root.parent / "outside")
        request_pair(outside / "Board", outside / "Scambio")
        (self.root / "Alias").symlink_to(outside, target_is_directory=True)
        with self.assertRaises(ValueError):
            request_pair(self.first / "Board", self.second / "Scambio")
        scan(self.root, self.state)
        self.assertFalse((outside / "Board" / MARKER).exists())
        self.associate(self.first)
        for directory in ("Board", "Scambio"):
            shutil.copyfile(self.first / directory / MARKER, self.second / directory / MARKER)
        token, _ = request_pair(self.second / "Board", self.second / "Scambio")
        scan(self.root, self.state)
        self.assertFalse(confirmed(self.second / "Board", self.second / "Scambio", token))
        self.assertEqual(len(list(self.state.glob(".gpo-kanban-*"))), 1)

    def test_interrupted_pairing_reuses_identity(self):
        token, _ = request_pair(self.first / "Board", self.first / "Scambio")
        with patch("gpo_kanban.coordinator.publish_markers", side_effect=InterruptedError):
            scan(self.root, self.state)
        private = next(self.state.glob(".gpo-kanban-*"))
        scan(self.root, self.state)
        self.assertTrue(confirmed(self.first / "Board", self.first / "Scambio", token))
        self.assertEqual(self.associate(self.first).state, private)
        self.assertFalse((private / "initializing.json").exists())

    def test_duplicate_service_is_excluded(self):
        with root_lock(self.root), self.assertRaises(BlockingIOError):
            with root_lock(self.root):
                self.fail("Secondo coordinatore attivo")

    def test_external_board_and_split_request_do_not_pair(self):
        outside = self.create_pair(self.root.parent / "outside")
        token, _ = request_pair(outside / "Board", outside / "Scambio")
        name = f"init-{token}.json"
        shutil.copyfile(outside / "Scambio" / name, self.first / "Scambio" / name)
        (self.first / "Board").rename(self.first / "Original")
        (self.first / "Board").symlink_to(outside / "Board", target_is_directory=True)
        shutil.copyfile(outside / "Board" / name, self.second / "Board" / name)
        scan(self.root, self.state)
        self.assertFalse((outside / "Board" / MARKER).exists())
        self.assertFalse((self.first / "Scambio" / MARKER).exists())
        self.assertFalse((self.second / "Board" / MARKER).exists())
        self.assertEqual(list(self.state.iterdir()), [])
