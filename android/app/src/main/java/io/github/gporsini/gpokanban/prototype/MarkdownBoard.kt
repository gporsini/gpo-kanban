package io.github.gporsini.gpokanban.prototype

import java.nio.ByteBuffer
import java.time.LocalDate

internal enum class BoardColumn(val heading: String) {
    TODO("To Do"),
    DOING("In Progress"),
    DONE("Done"),
    ;

    fun adjacent(offset: Int): BoardColumn? = entries.getOrNull(ordinal + offset)
}

internal data class ChecklistEntry(val line: Int, val title: String, val checked: Boolean)

internal data class ChecklistItem(val title: String, val checked: Boolean) {
    fun markdown(): String {
        require(title.isNotBlank() && '\r' !in title && '\n' !in title) { "Inserisci una sottoattività su una riga." }
        val mark = if (checked) "x" else " "
        return "- [$mark] $title"
    }
}

internal data class BoardCard(
    val id: Int,
    val line: Int,
    val title: String,
    val column: BoardColumn,
    val checklist: List<ChecklistEntry>,
    val descriptionStart: Int,
    val descriptionEnd: Int,
    val description: String,
    val color: String?,
    val colorLine: Int?,
) {
    fun checklistItems(): List<ChecklistItem> = checklist.map { ChecklistItem(it.title, it.checked) }
}

internal class MarkdownBoard private constructor(
    private val lines: List<String>,
    private val sectionEnds: Map<BoardColumn, Int>,
    val title: String,
    val cards: List<BoardCard>,
    private val nextCardId: Int = cards.size,
) {
    fun bytes(): ByteArray = lines.joinToString("").encodeToByteArray()

    fun toggle(card: BoardCard, entry: ChecklistEntry): MarkdownBoard {
        require(card in cards && entry in card.checklist)
        val edited = lines.toMutableList()
        edited[entry.line] = edited[entry.line].replaceRange(3, 4, if (entry.checked) " " else "x")
        return reparse(edited)
    }

    fun move(card: BoardCard, destination: BoardColumn): MarkdownBoard {
        require(card in cards)
        if (card.column == destination) return this

        val nextCard = cards.firstOrNull { it.line > card.line && it.column == card.column }
        val end = cardEnd(card, nextCard?.line ?: sectionEnds.getValue(card.column))

        val block = lines.subList(card.line, end).toMutableList()
        val edited = lines.toMutableList().apply { subList(card.line, end).clear() }
        val destinationEnd = sectionEnds.getValue(destination)
        val position = if (destinationEnd > card.line) destinationEnd - (end - card.line) else destinationEnd
        val ordered = cards.filter { it != card }.toMutableList()
        val following = ordered.indexOfFirst { it.column > destination }
        ordered.add(if (following < 0) ordered.size else following, card)
        insertCard(edited, position, block, terminator())
        return reparse(edited, ordered.map { it.id })
    }

    fun reorder(card: BoardCard, offset: Int): MarkdownBoard {
        require(offset == -1 || offset == 1)
        val index = cards.indexOf(card)
        require(index >= 0)
        val neighbor = cards.getOrNull(index + offset)?.takeIf { it.column == card.column } ?: return this
        val (first, second) = if (offset > 0) card to neighbor else neighbor to card
        val firstEnd = cardEnd(first, second.line)
        val afterSecond = cards.getOrNull(maxOf(index, index + offset) + 1)
            ?.takeIf { it.column == card.column }?.line ?: sectionEnds.getValue(card.column)
        val secondEnd = cardEnd(second, afterSecond)
        val firstBlock = lines.subList(first.line, firstEnd).toMutableList()
        val secondBlock = lines.subList(second.line, secondEnd).toMutableList()

        // The last line can lose or gain its terminator when it changes position at EOF.
        if (secondEnd == lines.size && !secondBlock.last().endsWith('\n')) {
            val lastLine = firstBlock.last()
            val ending = if (lastLine.endsWith("\r\n")) "\r\n" else "\n"
            secondBlock[secondBlock.lastIndex] += ending
            firstBlock[firstBlock.lastIndex] = lastLine.removeSuffix(ending)
        }
        val reordered = lines.toMutableList()
        reordered.subList(first.line, secondEnd).clear()
        reordered.addAll(first.line, secondBlock + lines.subList(firstEnd, second.line) + firstBlock)
        val ids = cards.map { it.id }.toMutableList()
        ids[index] = neighbor.id
        ids[index + offset] = card.id
        return reparse(reordered, ids)
    }

    fun delete(card: BoardCard): MarkdownBoard {
        require(card in cards)
        val nextCard = cards.firstOrNull { it.line > card.line && it.column == card.column }
        val end = cardEnd(card, nextCard?.line ?: sectionEnds.getValue(card.column))
        val edited = lines.toMutableList().apply { subList(card.line, end).clear() }
        return reparse(edited, cards.filter { it != card }.map { it.id })
    }

    private fun cardEnd(card: BoardCard, boundary: Int): Int {
        var end = boundary
        while (end > card.line + 1 && lines[end - 1].isBlank()) end--
        return end
    }

    fun create(
        column: BoardColumn,
        title: String,
        description: String = "",
        color: String? = null,
        checklist: List<ChecklistItem> = emptyList(),
    ): MarkdownBoard {
        val eol = terminator()
        val block = mutableListOf(heading(title) + eol)
        if (color != null) block.add(colorComment(color) + eol)
        val body = descriptionLines(description)
        if (body.isNotEmpty()) {
            block.add(eol)
            block.addAll(body.map { it + eol })
        }
        if (checklist.isNotEmpty()) {
            block.add(eol)
            block.addAll(checklist.map { it.markdown() + eol })
        }
        val edited = lines.toMutableList()
        insertCard(edited, sectionEnds.getValue(column), block, eol)
        val ids = cards.map { it.id }.toMutableList()
        val following = cards.indexOfFirst { it.column > column }
        ids.add(if (following < 0) ids.size else following, nextCardId)
        return reparse(edited, ids, nextCardId + 1)
    }

    fun edit(
        card: BoardCard,
        title: String,
        description: String,
        color: String? = card.color,
        checklist: List<ChecklistItem> = card.checklistItems(),
    ): MarkdownBoard {
        require(card in cards)
        val originalChecklist = card.checklistItems()
        if (title == card.title && description == card.description &&
            color == card.color && checklist == originalChecklist) return this
        val edited = lines.toMutableList()
        val eol = terminator()
        if (checklist != originalChecklist) {
            val start = card.checklist.firstOrNull()?.line ?: card.descriptionEnd
            val end = card.checklist.lastOrNull()?.let { it.line + 1 } ?: start
            val originalLines = card.checklist.groupBy { ChecklistItem(it.title, it.checked) }
                .mapValues { ArrayDeque(it.value) }
            val replacements = checklist.map { item ->
                val match = originalLines[item]?.removeFirstOrNull()
                if (match == null) item.markdown() + eol
                else lines[match.line].let { if (it.endsWith("\n")) it else it + eol }
            }
            edited.subList(start, end).clear()
            if (start == end && !edited[start - 1].endsWith("\n")) edited[start - 1] += eol
            edited.addAll(start, replacements)
        }
        if (description != card.description) {
            val body = descriptionLines(description)
            edited.subList(card.descriptionStart, card.descriptionEnd).clear()
            if (body.isNotEmpty()) {
                val previous = card.descriptionStart - 1
                if (!edited[previous].endsWith("\n")) edited[previous] += eol
                edited.addAll(card.descriptionStart, listOf(eol) + body.map { it + eol })
            }
        }
        if (title != card.title) {
            val old = edited[card.line]
            val ending = old.substring(old.trimEnd('\r', '\n').length)
            edited[card.line] = heading(title) + ending
        }
        if (color != card.color) {
            val position = card.colorLine
            if (position != null) {
                if (color == null) edited.removeAt(position)
                else edited[position] = colorComment(color) + eol
            } else if (color != null) {
                if (!edited[card.line].endsWith("\n")) edited[card.line] += eol
                edited.add(card.line + 1, colorComment(color) + eol)
            }
        }
        if (!lines.last().endsWith("\n")) {
            edited[edited.lastIndex] = edited.last().trimEnd('\r', '\n')
        }
        return reparse(edited)
    }

    private fun descriptionLines(description: String): List<String> {
        val normalized = description.replace("\r\n", "\n").replace('\r', '\n').trim('\n')
        if (normalized.isBlank()) return emptyList()
        val sample = "# Board\n\n## To Do\n\n### Esempio\n\n" +
            normalized + "\n\n## In Progress\n\n## Done\n"
        val parsed = parse(sample)
        require(parsed.cards.size == 1 && parsed.cards.single().checklist.isEmpty()) {
            "Usa la barra inversa davanti ai marcatori riservati."
        }
        return normalized.split('\n')
    }

    private fun heading(title: String): String {
        require(title.isNotBlank() && '\r' !in title && '\n' !in title) { "Inserisci un titolo su una riga." }
        return "### " + title.replace("\\", "\\\\").replace("#", "\\#")
    }

    private fun colorComment(color: String): String {
        require(hexColor.matches(color)) { "Usa un colore nel formato #RRGGBB." }
        return "<!-- gpo-color: $color -->"
    }

    private fun terminator(): String =
        if (lines.firstOrNull { it.endsWith("\n") }?.endsWith("\r\n") == true) "\r\n" else "\n"

    private fun insertCard(
        edited: MutableList<String>,
        position: Int,
        block: MutableList<String>,
        eol: String,
    ) {
        if (!edited[position - 1].endsWith("\n")) edited[position - 1] += eol
        if (!edited[position - 1].isBlank()) block.add(0, eol)

        if (position < edited.size) {
            if (!block.last().endsWith("\n")) block[block.lastIndex] += eol
            block.add(eol)
        } else if (lines.last().endsWith("\n")) {
            if (!block.last().endsWith("\n")) block[block.lastIndex] += eol
        } else {
            block[block.lastIndex] = block.last().trimEnd('\r', '\n')
        }
        edited.addAll(position, block)
    }

    // Markdown stores no card IDs. Carry them across local edits so UI state follows each card.
    private fun reparse(
        edited: List<String>,
        ids: List<Int> = cards.map { it.id },
        nextId: Int = nextCardId,
    ): MarkdownBoard {
        val parsed = parse(edited.joinToString(""))
        check(parsed.cards.size == ids.size)
        return MarkdownBoard(parsed.lines, parsed.sectionEnds, parsed.title,
            parsed.cards.mapIndexed { index, card -> card.copy(id = ids[index]) }, nextId)
    }

    companion object {
        private val linePattern = Regex("[^\\n]*\\n|[^\\n]+$")
        private val checklistPattern = Regex("""- \[([ xX])\] (.*)""", RegexOption.DOT_MATCHES_ALL)
        private val fencePattern = Regex("""(`{3,}|~{3,})(.*)""", RegexOption.DOT_MATCHES_ALL)
        val hexColor = Regex("""#[0-9a-fA-F]{6}""")
        private val colorPattern = Regex("""<!-- gpo-color: (#[0-9a-fA-F]{6}) -->""")
        private val reservedColor = Regex("""<!--\s*gpo-color\b""")
        private val reserved = Regex("""(?:#{1,3}(?: |$)|- \[([ xX])\](?: |$))""")
        private val duePattern = Regex("""<!-- gpo-due: ([0-9]{4}-[0-9]{2}-[0-9]{2}) -->""")

        fun parse(bytes: ByteArray): MarkdownBoard =
            parse(Charsets.UTF_8.newDecoder().decode(ByteBuffer.wrap(bytes)).toString())

        private fun parse(text: String): MarkdownBoard {
            val lines = linePattern.findAll(text).map { it.value }.toList()
            val titleLine = lines.indexOfFirst { it.isNotBlank() }
            val title = lines.getOrNull(titleLine)?.removeSuffix("\n")?.removeSuffix("\r").orEmpty()
            require(title.startsWith("# ") && title.drop(2).isNotBlank()) { "Titolo della board mancante" }

            val ends = mutableMapOf<BoardColumn, Int>()
            val cards = mutableListOf<BoardCard>()
            var column: BoardColumn? = null
            var cardLine = -1
            var cardTitle = ""
            var descriptionStart = 0
            var color: String? = null
            var colorLine: Int? = null
            val checklist = mutableListOf<ChecklistEntry>()
            var fence: String? = null
            var metadata = mutableSetOf<String>()

            fun finishCard(at: Int) {
                if (cardLine >= 0) {
                    var end = checklist.firstOrNull()?.line ?: at
                    while (end > descriptionStart && lines[end - 1].isBlank()) end--
                    val description = lines.subList(descriptionStart, end).joinToString("")
                        .replace("\r\n", "\n").trim('\n')
                    cards.add(BoardCard(cards.size, cardLine, cardTitle, checkNotNull(column), checklist.toList(),
                        descriptionStart, end, description, color, colorLine))
                }
                cardLine = -1
                checklist.clear()
            }

            for (index in titleLine + 1 until lines.size) {
                val line = lines[index].removeSuffix("\n").removeSuffix("\r")
                val delimiter = fencePattern.matchEntire(line)
                val openFence = fence
                if (openFence != null) {
                    if (delimiter != null) {
                        val marker = delimiter.groupValues[1]
                        if (marker.first() == openFence.first() && marker.length >= openFence.length &&
                            delimiter.groupValues[2].isBlank()
                        ) fence = null
                    }
                    continue
                }

                if (line.startsWith("## ")) {
                    finishCard(index)
                    column?.let { ends[it] = index }
                    val nextSection = BoardColumn.entries.getOrNull(ends.size)
                    if (line == "## Archive" && ends.size == BoardColumn.entries.size) {
                        return MarkdownBoard(lines, ends, displayTitle(title.drop(2)), cards)
                    }
                    require(nextSection != null && line == "## ${nextSection.heading}") {
                        "Colonna inattesa alla riga ${index + 1}"
                    }
                    column = nextSection
                    continue
                }
                if (line.startsWith("### ")) {
                    require(column != null && line.drop(4).isNotBlank()) { "Attività non valida alla riga ${index + 1}" }
                    finishCard(index)
                    cardLine = index
                    descriptionStart = index + 1
                    cardTitle = displayTitle(line.drop(4))
                    metadata = mutableSetOf()
                    color = null
                    colorLine = null
                    continue
                }
                if (line.isBlank()) {
                    metadata.add("fine")
                    continue
                }
                require(cardLine >= 0) { "Testo fuori da un’attività alla riga ${index + 1}" }

                val entry = checklistPattern.matchEntire(line)
                val due = if ("fine" in metadata) null else duePattern.matchEntire(line)
                when {
                    entry != null -> {
                        require(entry.groupValues[2].isNotBlank()) { "Voce vuota alla riga ${index + 1}" }
                        checklist.add(ChecklistEntry(index, entry.groupValues[2], entry.groupValues[1] != " "))
                        metadata.add("fine")
                    }
                    checklist.isNotEmpty() -> error("Testo dopo la checklist alla riga ${index + 1}")
                    delimiter != null -> {
                        fence = delimiter.groupValues[1]
                        metadata.add("fine")
                    }
                    reservedColor.find(line)?.range?.first == 0 -> {
                        val parsedColor = colorPattern.matchEntire(line)
                        require("fine" !in metadata && parsedColor != null && metadata.add("colore")) {
                            "Colore non valido alla riga ${index + 1}"
                        }
                        color = parsedColor.groupValues[1]
                        colorLine = index
                        descriptionStart = index + 1
                    }
                    due != null -> {
                        require(metadata.add("scadenza") && LocalDate.parse(due.groupValues[1]).year > 0) {
                            "Scadenza non valida alla riga ${index + 1}"
                        }
                        descriptionStart = index + 1
                    }
                    else -> {
                        require(reserved.find(line)?.range?.first != 0) { "Marcatore riservato alla riga ${index + 1}" }
                        metadata.add("fine")
                    }
                }
            }

            require(fence == null) { "Blocco di codice senza chiusura" }
            finishCard(lines.size)
            column?.let { ends[it] = lines.size }
            require(ends.size == BoardColumn.entries.size) { "Manca una delle tre colonne obbligatorie" }
            return MarkdownBoard(lines, ends, displayTitle(title.drop(2)), cards)
        }

        private fun displayTitle(title: String): String =
            Regex("""\\([#\\])""").replace(title) { it.groupValues[1] }
    }
}
