"""Read and edit Markdown boards while preserving untouched source lines."""

import re
from dataclasses import dataclass, field, replace
from datetime import date
from difflib import SequenceMatcher
from uuid import uuid4

COLUMNS = ("To Do", "In Progress", "Done")
TITLE = re.compile(r"# (.+)")
COLUMN = re.compile(r"## (.*)")
CARD = re.compile(r"### (.+)")
COLOR = re.compile(r"<!-- gpo-color: (#[0-9a-fA-F]{6}) -->")
DUE = re.compile(r"<!-- gpo-due: ([0-9]{4}-[0-9]{2}-[0-9]{2}) -->")
ITEM = re.compile(r"- \[([ xX])\] (.*)")
FENCE = re.compile(r"(`{3,}|~{3,})(.*)")
RESERVED = re.compile(r"(?:#{1,3}(?: |$)|<!--\s*gpo-color\b|- \[[ xX]\](?: |$))")


class MarkdownError(ValueError):
    pass


def fail(line, message):
    raise MarkdownError(f"Riga {line}: {message}")


def line_text(line):
    return line.removesuffix("\n").removesuffix("\r")


def lines(source):
    return re.findall(r"[^\n]*\n|[^\n]+$", source)


def escape_title(title):
    title = title.strip()
    if not title or "\n" in title or "\r" in title:
        raise MarkdownError("Il titolo deve occupare una sola riga e contenere del testo.")
    return title.replace("\\", "\\\\").replace("#", "\\#")


def unescape_title(title):
    return re.sub(r"\\([#\\])", r"\1", title)


def fence_state(line, fence):
    match = FENCE.fullmatch(line)
    if fence:
        if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
            return ""
        return fence
    return match[1] if match else ""


def escaped_description(source):
    fence = ""
    result = []
    for line in source.split("\n"):
        if not fence and RESERVED.match(line.lstrip("\\")):
            line = "\\" + line
        fence = fence_state(line, fence)
        result.append(line)
    if fence:
        raise MarkdownError("Chiudere il blocco di codice nella descrizione.")
    return result


@dataclass(frozen=True)
class Card:
    raw: tuple[str, ...]
    title: str
    description: str
    color: str
    checklist: tuple[tuple[bool, str], ...]
    item_lines: tuple[int, ...]
    due: date | None = None
    key: str = field(default_factory=lambda: uuid4().hex, compare=False)

    @classmethod
    def parse(cls, raw, start):
        title = CARD.fullmatch(line_text(raw[0]))
        if not title or not title[1].strip():
            fail(start, "titolo dell’attività mancante.")
        color = ""
        due = None
        description = []
        checklist = []
        item_lines = []
        fence = ""
        for index, source in enumerate(raw[1:], 1):
            line = line_text(source)
            if not fence and re.match(r"<!--\s*gpo-color\b", line):
                match = COLOR.fullmatch(line)
                if index != 1 + (due is not None) or color or not match:
                    fail(start + index, "colore malformato o fuori posizione.")
                color = match[1]
                continue
            if not fence and index == 1 + bool(color) + (due is not None) and (match := DUE.fullmatch(line)):
                if due is not None:
                    fail(start + index, "scadenza ripetuta.")
                try:
                    due = date.fromisoformat(match[1])
                except ValueError:
                    fail(start + index, "data di scadenza non valida.")
                continue
            item = ITEM.fullmatch(line) if not fence else None
            if item:
                if not item[2].strip():
                    fail(start + index, "voce della checklist vuota.")
                checklist.append((item[1] != " ", item[2]))
                item_lines.append(index)
                continue
            if checklist:
                if line.strip():
                    fail(start + index, "testo dopo l’inizio della checklist.")
                continue
            if not fence:
                if RESERVED.match(line):
                    fail(start + index, "marcatore riservato nella descrizione.")
                if line.startswith("\\") and RESERVED.match(line.lstrip("\\")):
                    line = line[1:]
            fence = fence_state(line, fence)
            description.append(line)
        if fence:
            fail(start + len(raw) - 1, "blocco di codice aperto.")
        while description and not description[0].strip():
            description.pop(0)
        while description and not description[-1].strip():
            description.pop()
        return cls(tuple(raw), unescape_title(title[1]), "\n".join(description), color,
                   tuple(checklist), tuple(item_lines), due)

    @classmethod
    def create(cls, title, ending, description="", color="", checklist=()):
        source = ["### " + escape_title(title)]
        if color:
            source.append(f"<!-- gpo-color: {color} -->")
        if description.strip():
            source.extend(["", *escaped_description(description)])
        if checklist:
            source.append("")
            source.extend(f"- [{'x' if checked else ' '}] {label}" for checked, label in checklist)
        return cls.parse([line + ending for line in [*source, ""]], 1)

    def toggle(self, index, checked):
        raw = list(self.raw)
        line = self.item_lines[index]
        raw[line] = raw[line][:3] + ("x" if checked else " ") + raw[line][4:]
        return replace(self.parse(raw, 1), key=self.key)

    def edit(self, title, ending, description, color, checklist):
        raw = list(self.raw)
        if checklist != self.checklist:
            if self.item_lines:
                first, last = self.item_lines[0], self.item_lines[-1]
                updated = []
                for action, old_start, old_end, new_start, new_end in SequenceMatcher(
                    a=self.checklist, b=checklist, autojunk=False
                ).get_opcodes():
                    if action == "equal":
                        for index in range(old_start, old_end):
                            line = self.item_lines[index]
                            end = self.item_lines[index + 1] if index + 1 < len(self.item_lines) else line + 1
                            updated.extend(raw[line:end])
                    else:
                        updated.extend(self.item_source(item, ending) for item in checklist[new_start:new_end])
                raw[first:last + 1] = updated
            elif checklist:
                if raw[-1].strip():
                    raw[-1] = raw[-1] if raw[-1].endswith("\n") else raw[-1] + ending
                    raw.append(ending)
                raw.extend(self.item_source(item, ending) for item in checklist)
                raw.append(ending)
        if description != self.description:
            start = 1 + bool(self.color) + (self.due is not None)
            end = len(raw)
            if self.item_lines:
                end = self.item_lines[0]
            elif checklist:
                end = len(raw) - len(checklist) - 1
            raw[start:end] = ([ending, *(line + ending for line in escaped_description(description)), ending]
                              if description.strip() else [ending])
        if title != self.title:
            raw[0] = "### " + escape_title(title) + raw[0][len(line_text(raw[0])):]
        if color != self.color:
            index = 1
            color_ending = ending
            if self.color:
                index = 2 if DUE.fullmatch(line_text(raw[1])) else 1
                old = raw.pop(index)
                color_ending = old[len(line_text(old)):]
            if color:
                raw.insert(index, f"<!-- gpo-color: {color} -->{color_ending}")
        for index in range(len(raw) - 1):
            if not raw[index].endswith("\n"):
                raw[index] += ending
        return replace(self.parse(raw, 1), key=self.key)

    def with_due(self, due, ending):
        if due == self.due:
            return self
        raw = list(self.raw)
        if self.due is not None:
            index = 1 if DUE.fullmatch(line_text(raw[1])) else 2
            old = raw.pop(index)
            ending = old[len(line_text(old)):]
        else:
            index = 1 + bool(self.color)
            if not raw[index - 1].endswith("\n"):
                raw[index - 1] += ending
        if due is not None:
            raw.insert(index, f"<!-- gpo-due: {due.isoformat()} -->{ending}")
        return replace(self.parse(raw, 1), key=self.key)

    @staticmethod
    def item_source(item, ending):
        checked, label = item
        return f"- [{'x' if checked else ' '}] {label}{ending}"


@dataclass(frozen=True)
class Archive:
    header: tuple[str, ...] = ()
    cards: tuple[Card, ...] = ()
    error: str = ""

    @classmethod
    def parse(cls, raw, start):
        header_end = 1
        while header_end < len(raw) and not raw[header_end].strip():
            header_end += 1
        card_start = header_end
        cards = []
        fence = ""
        try:
            for index in range(header_end, len(raw)):
                line = line_text(raw[index])
                if not fence and CARD.fullmatch(line):
                    if index > card_start:
                        cards.append(Card.parse(raw[card_start:index], start + card_start))
                    card_start = index
                else:
                    fence = fence_state(line, fence)
            if card_start < len(raw):
                cards.append(Card.parse(raw[card_start:], start + card_start))
        except MarkdownError as error:
            # Version 0.1 preserved arbitrary archive text. Keep it intact.
            return cls(tuple(raw), error=str(error))
        return cls(tuple(raw[:header_end]), tuple(cards))


@dataclass(frozen=True)
class Board:
    prefix: tuple[str, ...]
    headers: tuple[tuple[str, ...], ...]
    columns: tuple[tuple[Card, ...], ...]
    archive: Archive
    ending: str

    @property
    def title(self):
        return unescape_title(line_text(self.prefix[-1])[2:])

    def rename(self, title):
        return replace(self, prefix=(*self.prefix[:-1], "# " + escape_title(title) +
                                    self.prefix[-1][len(line_text(self.prefix[-1])):]))

    @classmethod
    def new(cls):
        return cls.parse("# Nuova board\n\n## To Do\n\n## In Progress\n\n## Done\n")

    @classmethod
    def parse(cls, source):
        raw = lines(source)
        first = next((i for i, line in enumerate(raw) if line.strip()), 0)
        title = TITLE.fullmatch(line_text(raw[first])) if raw else None
        if not title or not title[1].strip():
            fail(first + 1, "titolo della board mancante.")
        prefix = raw[:first + 1]
        separator = []
        headers = []
        columns = []
        archive = Archive()
        card_start = None
        fence = ""

        def finish_card(end):
            if card_start is not None:
                columns[-1].append(Card.parse(raw[card_start:end], card_start + 1))

        for index in range(first + 1, len(raw)):
            line = line_text(raw[index])
            if not fence and (column := COLUMN.fullmatch(line)):
                finish_card(index)
                card_start = None
                if column[1] == "Archive" and len(columns) == len(COLUMNS):
                    archive = Archive.parse(raw[index:], index + 1)
                    break
                if len(columns) == len(COLUMNS) or column[1] != COLUMNS[len(columns)]:
                    fail(index + 1, "colonna sconosciuta, ripetuta o fuori ordine.")
                headers.append([raw[index]])
                columns.append([])
            elif not fence and CARD.fullmatch(line):
                if not columns:
                    fail(index + 1, "attività fuori da una colonna.")
                finish_card(index)
                card_start = index
            elif card_start is None:
                if line.strip():
                    fail(index + 1, "testo fuori da un’attività.")
                if columns:
                    headers[-1].append(raw[index])
                else:
                    separator.append(raw[index])
            else:
                fence = fence_state(line, fence)
        else:
            finish_card(len(raw))
        if len(columns) != len(COLUMNS):
            fail(len(raw) + 1, "mancano una o più colonne obbligatorie.")
        headers[0][:0] = separator
        ending = "\r\n" if re.search(r"\r?\n", source).group() == "\r\n" else "\n"
        return cls(tuple(prefix), tuple(map(tuple, headers)), tuple(map(tuple, columns)), archive, ending)

    def render(self):
        blocks = [self.prefix]
        for header, column in zip(self.headers, self.columns):
            blocks.append(header)
            blocks.extend(card.raw for card in column)
        if self.archive.header:
            blocks.append(self.archive.header)
            blocks.extend(card.raw for card in self.archive.cards)
        # A block from EOF may need a terminator at its new position.
        result = []
        for index, block in enumerate(blocks):
            result.extend(block)
            if index < len(blocks) - 1 and not result[-1].endswith("\n"):
                result[-1] += self.ending
        return "".join(result)

    def archive_done(self, index=None):
        done = self.columns[-1]
        if (error := self.archive.error):
            raise MarkdownError(error)
        if not done:
            return self
        archived = done if index is None else (done[index],)
        remaining = () if index is None else done[:index] + done[index + 1:]
        header = self.archive.header or ("## Archive" + self.ending, self.ending)
        return replace(self, columns=(*self.columns[:-1], remaining),
                       archive=Archive(header, self.archive.cards + archived))

    def restore_archived(self, index):
        cards = self.archive.cards
        return replace(self, columns=(*self.columns[:-1], (*self.columns[-1], cards[index])),
                       archive=replace(self.archive, cards=cards[:index] + cards[index + 1:]))

    def set_card(self, column, index, card):
        columns = [list(cards) for cards in self.columns]
        if card is None:
            del columns[column][index]
        elif index == len(columns[column]):
            columns[column].append(card)
        else:
            columns[column][index] = card
        return replace(self, columns=tuple(map(tuple, columns)))

    def insert_cards(self, column, index, cards):
        current = self.columns[column]
        updated = current[:index] + tuple(cards) + current[index:]
        return replace(self, columns=self.columns[:column] + (updated,) + self.columns[column + 1:])

    def duplicate_card(self, column, index):
        original = self.columns[column][index]
        copy = replace(original, key=uuid4().hex)
        return self.insert_cards(column, index + 1, (copy,))

    def move(self, source, index, target, insertion):
        if source == target and insertion in (index, index + 1):
            return self
        columns = [list(cards) for cards in self.columns]
        card = columns[source].pop(index)
        if source == target and insertion > index:
            insertion -= 1
        columns[target].insert(insertion, card)
        return replace(self, columns=tuple(map(tuple, columns)))
