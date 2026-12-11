"""Document history, atomic writes and protection against external edits."""

from pathlib import Path

from .coordinator import board_transaction
from .markdown import Board, MarkdownError
from .storage import ExternalChange, atomic_write, read


def parse(data):
    try:
        return Board.parse(data.decode("utf-8"))
    except UnicodeDecodeError as error:
        raise MarkdownError("Il file deve essere in UTF-8.") from error


class Document:
    def __init__(self, path=None):
        self.path = Path(path).resolve() if path is not None else None
        self.saved = self.path.read_bytes() if self.path is not None else None
        self.board = parse(self.saved) if self.saved is not None else Board.new()
        self.pristine = self.board.render().encode("utf-8")
        self.past = []
        self.future = []
        self.conflict = False
        self.save_error = False
        self.asked_path = False

    @property
    def data(self):
        return self.board.render().encode("utf-8")

    @property
    def dirty(self):
        return self.data != (self.pristine if self.saved is None else self.saved)

    def apply(self, board):
        if board == self.board:
            return False
        self.past.append(self.board)
        self.board = board
        self.future.clear()
        return True

    def undo(self):
        if self.past:
            self.future.append(self.board)
            self.board = self.past.pop()

    def redo(self):
        if self.future:
            self.past.append(self.board)
            self.board = self.future.pop()

    def check_external(self):
        if self.path is not None and not self.conflict:
            try:
                self.conflict = read(self.path) != self.saved
            except OSError:
                self.conflict = True
        return self.conflict

    def save(self):
        if self.path is None:
            raise ValueError("Percorso di salvataggio mancante.")
        if self.check_external():
            raise ExternalChange("Il file originale è cambiato o non è accessibile.")
        if self.dirty:
            try:
                with board_transaction(self.path.parent) as coordinated:
                    atomic_write(self.path, self.data, self.saved, durable=coordinated)
            except ExternalChange:
                self.conflict = True
                raise
            self.saved = self.data
        self.save_error = False

    def save_as(self, path, expected):
        path = Path(path).resolve()
        if self.path == path:
            self.save()
            return
        with board_transaction(path.parent) as coordinated:
            atomic_write(path, self.data, expected, durable=coordinated)
        self.path = path
        self.saved = self.data
        self.conflict = self.save_error = False

    def reload(self):
        data = self.path.read_bytes()
        board = parse(data)
        self.board = board
        self.saved = data
        self.conflict = self.save_error = False
        self.past.clear()
        self.future.clear()
