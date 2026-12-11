package io.github.gporsini.gpokanban.prototype

import java.nio.ByteBuffer
import java.time.LocalDate

internal enum class BoardColumn(val heading: String) {
    TODO("To Do"),
    DOING("In Progress"),
    DONE("Done"),
}

internal data class ChecklistEntry(val line: Int, val title: String, val checked: Boolean)

internal data class BoardCard(
    val line: Int,
    val title: String,
    val column: BoardColumn,
    val checklist: List<ChecklistEntry>,
)

internal class MarkdownBoard private constructor(
    private val lines: List<String>,
    private val sectionEnds: Map<BoardColumn, Int>,
    val title: String,
    val cards: List<BoardCard>,
) {
    fun bytes(): ByteArray = lines.joinToString("").encodeToByteArray()

    fun toggle(card: BoardCard, entry: ChecklistEntry): MarkdownBoard {
        require(card in cards && entry in card.checklist)
        val edited = lines.toMutableList()
        edited[entry.line] = edited[entry.line].replaceRange(3, 4, if (entry.checked) " " else "x")
        return parse(edited.joinToString(""))
    }

    fun move(card: BoardCard, destination: BoardColumn): MarkdownBoard {
        require(card in cards)
        if (card.column == destination) return this

        val nextCard = cards.firstOrNull { it.line > card.line && it.column == card.column }
        var end = nextCard?.line ?: sectionEnds.getValue(card.column)
        while (end > card.line + 1 && lines[end - 1].isBlank()) end--

        val eol = lines.firstOrNull { it.endsWith("\n") }?.let {
            if (it.endsWith("\r\n")) "\r\n" else "\n"
        } ?: "\n"
        val block = lines.subList(card.line, end).toMutableList()
        val edited = lines.toMutableList().apply { subList(card.line, end).clear() }
        val destinationEnd = sectionEnds.getValue(destination)
        val position = if (destinationEnd > card.line) destinationEnd - (end - card.line) else destinationEnd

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
        return parse(edited.joinToString(""))
    }

    companion object {
        private val linePattern = Regex("[^\\n]*\\n|[^\\n]+$")
        private val checklistPattern = Regex("""- \[([ xX])\] (.*)""", RegexOption.DOT_MATCHES_ALL)
        private val fencePattern = Regex("""(`{3,}|~{3,})(.*)""", RegexOption.DOT_MATCHES_ALL)
        private val colorPattern = Regex("""<!-- gpo-color: #[0-9a-fA-F]{6} -->""")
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
            val checklist = mutableListOf<ChecklistEntry>()
            var fence: String? = null
            var metadata = mutableSetOf<String>()

            fun finishCard() {
                if (cardLine >= 0) cards.add(BoardCard(cardLine, cardTitle, checkNotNull(column), checklist.toList()))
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
                    finishCard()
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
                    finishCard()
                    cardLine = index
                    cardTitle = displayTitle(line.drop(4))
                    metadata = mutableSetOf()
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
                        require("fine" !in metadata && colorPattern.matches(line) && metadata.add("colore")) {
                            "Colore non valido alla riga ${index + 1}"
                        }
                    }
                    due != null -> {
                        require(metadata.add("scadenza") && LocalDate.parse(due.groupValues[1]).year > 0) {
                            "Scadenza non valida alla riga ${index + 1}"
                        }
                    }
                    else -> {
                        require(reserved.find(line)?.range?.first != 0) { "Marcatore riservato alla riga ${index + 1}" }
                        metadata.add("fine")
                    }
                }
            }

            require(fence == null) { "Blocco di codice senza chiusura" }
            finishCard()
            column?.let { ends[it] = lines.size }
            require(ends.size == BoardColumn.entries.size) { "Manca una delle tre colonne obbligatorie" }
            return MarkdownBoard(lines, ends, displayTitle(title.drop(2)), cards)
        }

        private fun displayTitle(title: String): String =
            Regex("""\\([#\\])""").replace(title) { it.groupValues[1] }
    }
}
