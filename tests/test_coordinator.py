import base64
import json
import shutil
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4

from gpo_kanban.coordinator import Proposal, digest, poll, setup
from gpo_kanban.document import Document

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "preparazione-prove.md"


class CoordinatorTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.boards = self.root / "boards"
        self.exchange = self.root / "exchange"
        self.boards.mkdir()
        self.exchange.mkdir()
        self.workspace = setup(self.boards, self.exchange)
        self.board = self.boards / "Prova.md"
        self.base = EXAMPLE.read_bytes()
        self.draft = self.base.replace(b"# ", b"# Android - ", 1)
        self.board.write_bytes(self.base)

    def test_restart_with_queued_draft_and_missing_result(self):
        from gpo_kanban.coordinator import existing_workspace
        proposal = self.stage(self.draft)
        poll(existing_workspace(self.boards, self.exchange), self.exchange)
        self.assertEqual(self.status(proposal), "applied")
        self.assertEqual(self.board.read_bytes(), self.draft)
        result = self.exchange / f"result-{proposal.identifier}.json"
        receipt = result.read_bytes()
        result.unlink()
        self.board.write_bytes(self.base)
        poll(existing_workspace(self.boards, self.exchange), self.exchange)
        self.assertEqual(result.read_bytes(), receipt)
        self.assertEqual(self.board.read_bytes(), self.base)

    def stage(self, draft, base=None):
        identifier = uuid4().hex
        request = self.exchange / f"draft-{identifier}.json"
        data = {
            "workspace": self.workspace.identifier,
            "id": identifier,
            "board": self.board.name,
            "base": digest(self.base if base is None else base),
            "draft": base64.b64encode(draft).decode("ascii"),
        }
        request.write_text(json.dumps(data), encoding="utf-8")
        return Proposal.parse(request.read_bytes(), self.workspace.identifier)

    def status(self, proposal):
        receipt = self.exchange / f"result-{proposal.identifier}.json"
        data = json.loads(receipt.read_bytes())
        self.assertEqual(data["request"], digest(proposal.raw))
        return data["status"]

    def test_apply_and_replay_write_the_original_path_once(self):
        proposal = self.stage(self.draft)
        poll(self.workspace, self.exchange)
        self.assertEqual(self.board.read_bytes(), self.draft)
        self.assertEqual(self.status(proposal), "applied")
        inode = self.board.stat().st_ino
        poll(self.workspace, self.exchange)
        self.assertEqual(self.board.stat().st_ino, inode)

    def test_desktop_save_after_interruption_recovers_receipt_first(self):
        proposal = self.stage(self.draft)
        from gpo_kanban import coordinator

        def interrupt_receipt(path, data):
            if path.name.startswith("result-"):
                raise InterruptedError("interruzione simulata")
            coordinator_write_once(path, data)

        coordinator_write_once = coordinator.write_once
        with self.assertRaises(InterruptedError), patch.object(coordinator, "write_once", interrupt_receipt):
            with self.workspace.transaction():
                self.workspace.apply(proposal)
        self.assertEqual(self.board.read_bytes(), self.draft)

        desktop = Document(self.board)
        desktop.apply(desktop.board.rename("Modifica Fedora dopo il ripristino"))
        desktop.save()
        poll(self.workspace, self.exchange)
        self.assertEqual(self.status(proposal), "applied")
        self.assertEqual(Document(self.board).board.title, "Modifica Fedora dopo il ripristino")

    def test_two_coordinators_preserve_the_divergent_draft(self):
        proposals = [self.stage(self.draft), self.stage(self.base.replace(b"# ", b"# Alternativa - ", 1))]
        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(lambda _: poll(self.workspace, self.exchange), range(2)))
        self.assertEqual(sorted(self.status(proposal) for proposal in proposals), ["applied", "conflict"])
        for proposal in proposals:
            path = self.exchange / f"draft-{proposal.identifier}.json"
            self.assertEqual(path.read_bytes(), proposal.raw)

    def test_paths_and_partially_published_drafts_are_ineligible(self):
        proposal = self.stage(self.draft)
        request = self.exchange / f"draft-{proposal.identifier}.json"
        request.rename(self.exchange / f"draft-{proposal.identifier}-pending.json")
        poll(self.workspace, self.exchange)
        self.assertEqual(self.board.read_bytes(), self.base)
        payload = json.loads(proposal.raw)
        payload["board"] = "../Prova.md"
        request.write_text(json.dumps(payload), encoding="utf-8")
        with self.assertRaises(ValueError):
            Proposal.parse(request.read_bytes(), self.workspace.identifier)

    def test_a_replica_under_the_same_parent_cannot_write(self):
        replica = self.root / "replica"
        shutil.copytree(self.boards, replica)
        desktop = Document(replica / self.board.name)
        desktop.apply(desktop.board.rename("Modifica fuori dal coordinatore"))
        with self.assertRaises(OSError):
            desktop.save()
        self.assertEqual((replica / self.board.name).read_bytes(), self.base)
