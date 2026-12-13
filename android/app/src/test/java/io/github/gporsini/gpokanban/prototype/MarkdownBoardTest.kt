package io.github.gporsini.gpokanban.prototype

import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertSame
import org.junit.Assert.assertTrue
import org.junit.Test

class MarkdownBoardTest {
    private val source = listOf(
        "# Preparazione",
        "",
        "## To Do",
        "",
        "### Attività",
        "<!-- gpo-color: #4A90E2 -->",
        "<!-- gpo-due: 2026-12-12 -->",
        "",
        "Descrizione con spazi  ",
        "~~~md",
        "## Archive",
        "### Non è una scheda",
        "- [ ] Non è una spunta",
        "~~~",
        "",
        "- [X] Prima",
        "- [ ] Seconda",
        "",
        "### Attività",
        "",
        "## In Progress",
        "",
        "### In corso",
        "",
        "## Done",
        "",
        "## Archive",
        "Archivio preesistente: testo da conservare senza interpretarlo.",
    ).joinToString("\r\n", postfix = "\r\n")

    @Test
    fun roundTripAndTogglePreserveEveryOtherByte() {
        val board = MarkdownBoard.parse(source.encodeToByteArray())
        assertArrayEquals(source.encodeToByteArray(), board.bytes())

        val card = board.cards.first()
        assertEquals(2, card.checklist.size)
        assertTrue(card.checklist.first().checked)
        val edited = board.toggle(card, card.checklist.last())
        val expected = source.replace("- [ ] Seconda", "- [x] Seconda")
        assertArrayEquals(expected.encodeToByteArray(), edited.bytes())
    }

    @Test
    fun editsColorAndChecklistKeepingArchiveDueAndTerminators() {
        val board = MarkdownBoard.parse(source.encodeToByteArray())
        val card = board.cards.first()
        assertEquals("#4A90E2", card.color)
        val edited = board.edit(card, card.title, card.description, "#FFD43B",
            listOf(ChecklistItem("Prima", true), ChecklistItem("Nuova", false)))
        val expected = source.replace("#4A90E2", "#FFD43B").replace("- [ ] Seconda", "- [ ] Nuova")
        assertArrayEquals(expected.encodeToByteArray(), edited.bytes())
        val editedCard = edited.cards.first()
        val reset = edited.edit(editedCard, editedCard.title, editedCard.description, null, emptyList())
        assertEquals(null, reset.cards.first().color)
        assertTrue(reset.cards.first().checklist.isEmpty())
        assertTrue("<!-- gpo-due: 2026-12-12 -->" in reset.bytes().decodeToString())
    }

    @Test
    fun createsDetailsAndEditsTheLastCardWithoutFinalNewline() {
        val original = "# Board\n\n## To Do\n\n## In Progress\n\n## Done"
        val initial = MarkdownBoard.parse(original.encodeToByteArray())
        val created = initial.create(BoardColumn.DONE, "Ultima", color = "#FFD43B",
            checklist = listOf(ChecklistItem("Da fare", false)))
        val first = created.cards.single()
        val edited = created.edit(first, first.title, "Nuova descrizione", null,
            listOf(ChecklistItem("Fatto", true)))
        assertEquals("Nuova descrizione", edited.cards.single().description)
        assertTrue(edited.bytes().decodeToString().endsWith("- [x] Fatto"))
        assertEquals(null, edited.cards.single().color)
    }

    @Test
    fun preservesUnicodeChecklistAndDueLikeDescriptionFromDesktop() {
        val source = source.replace("<!-- gpo-due: 2026-12-12 -->", "<!-- gpo-due: scadenza da definire -->")
            .replace("- [X] Prima", "- [X] A\u2029B")
        val board = MarkdownBoard.parse(source.encodeToByteArray())
        val card = board.cards.first()
        val entry = card.checklist.first()

        assertEquals("A\u2029B", entry.title)
        assertArrayEquals(source.encodeToByteArray(), board.bytes())
        val expected = source.replace("- [X] A\u2029B", "- [ ] A\u2029B")
        assertArrayEquals(expected.encodeToByteArray(), board.toggle(card, entry).bytes())
    }

    @Test
    fun movePreservesTheCardAndAllOtherSections() {
        val board = MarkdownBoard.parse(source.encodeToByteArray())
        val moved = board.move(board.cards.first(), BoardColumn.DOING)
        val rendered = moved.bytes().decodeToString()
        val block = source.substringAfter("## To Do\r\n\r\n").substringBefore("\r\n\r\n### Attività")
        assertTrue(rendered.contains("### In corso\r\n\r\n$block\r\n\r\n## Done"))
        assertTrue(rendered.endsWith(source.substring(source.lastIndexOf("## Archive"))))
        assertEquals(listOf(BoardColumn.TODO, BoardColumn.DOING, BoardColumn.DOING), moved.cards.map { it.column })
        assertEquals(listOf("Attività", "In corso", "Attività"), moved.cards.map { it.title })
        assertFalse(rendered.replace("\r\n", "").contains("\n"))
    }

    @Test
    fun reordersCardsWithTheSameTitleWithoutRewritingTheirContent() {
        val board = MarkdownBoard.parse(source.encodeToByteArray())
        val firstBlock = source.substringAfter("## To Do\r\n\r\n")
            .substringBefore("\r\n\r\n### Attività\r\n\r\n## In Progress")
        val reordered = board.reorder(board.cards.first(), 1)
        val expected = source.replace("$firstBlock\r\n\r\n### Attività", "### Attività\r\n\r\n$firstBlock")
        assertArrayEquals(expected.encodeToByteArray(), reordered.bytes())
        assertEquals(listOf("Attività", "Attività"), reordered.cards.take(2).map { it.title })
        assertEquals("#4A90E2", reordered.cards[1].color)
        assertEquals(listOf(true, false), reordered.cards[1].checklist.map { it.checked })
        assertArrayEquals(source.encodeToByteArray(), reordered.reorder(reordered.cards[1], -1).bytes())
    }

    @Test
    fun neverReordersAcrossColumns() {
        val board = MarkdownBoard.parse(source.encodeToByteArray())
        assertSame(board, board.reorder(board.cards[0], -1))
        assertSame(board, board.reorder(board.cards[1], 1))
        assertSame(board, board.reorder(board.cards[2], -1))
        assertSame(board, board.reorder(board.cards[2], 1))
    }

    @Test
    fun reordersAtEndOfFileWithoutAddingAFinalNewline() {
        val header = "# Board\r\n\r\n## To Do\r\n\r\n## In Progress\r\n\r\n## Done\r\n\r\n"
        val source = header + "### Prima\r\nDescrizione\r\n\r\n### Ultima\r\n- [X] Fatto"
        val board = MarkdownBoard.parse(source.encodeToByteArray())
        val reordered = board.reorder(board.cards.last(), -1)
        val expected = header + "### Ultima\r\n- [X] Fatto\r\n\r\n### Prima\r\nDescrizione"
        assertArrayEquals(expected.encodeToByteArray(), reordered.bytes())
        assertArrayEquals(source.encodeToByteArray(), reordered.reorder(reordered.cards.first(), 1).bytes())
    }

    @Test
    fun moveLastCardWithoutFinalNewlineToAnEarlierColumn() {
        val source = "# Board\n\n## To Do\n\n## In Progress\n\n## Done\n\n### Ultima"
        val board = MarkdownBoard.parse(source.encodeToByteArray())
        val moved = board.move(board.cards.single(), BoardColumn.TODO)
        assertEquals(BoardColumn.TODO, moved.cards.single().column)
        assertTrue(moved.bytes().decodeToString().contains("### Ultima\n\n## In Progress"))
    }

    @Test
    fun singleCardCanMoveThroughAdjacentColumnsAndBack() {
        var board = MarkdownBoard.parse(("# Board\n\n## To Do\n\n" +
            "### Prova\n<!-- gpo-color: #4A90E2 -->\n<!-- gpo-due: 2026-12-13 -->\n\n" +
            "Descrizione\n\n- [x] Fatto\n\n## In Progress\n\n## Done").encodeToByteArray())
        val originalId = board.cards.single().id
        assertEquals(null, BoardColumn.TODO.adjacent(-1))
        assertEquals(null, BoardColumn.DONE.adjacent(1))

        for ((offset, expected) in listOf(
            1 to BoardColumn.DOING, 1 to BoardColumn.DONE, -1 to BoardColumn.DOING, -1 to BoardColumn.TODO,
        )) {
            val card = board.cards.single()
            board = board.move(card, checkNotNull(card.column.adjacent(offset)))
            val moved = board.cards.single()
            assertEquals(expected, moved.column)
            assertEquals(originalId, moved.id)
            assertEquals("#4A90E2", moved.color)
            assertEquals("Descrizione", moved.description)
            assertEquals(listOf(ChecklistItem("Fatto", true)), moved.checklistItems())
            assertTrue("<!-- gpo-due: 2026-12-13 -->" in board.bytes().decodeToString())
        }
    }

    @Test
    fun deletingOneOfTwoIdenticalCardsLeavesTheOtherAndTheArchiveIntact() {
        val block = "### Attività\r\n<!-- gpo-color: #4A90E2 -->\r\n<!-- gpo-due: 2026-12-13 -->\r\n" +
            "\r\nDescrizione\r\n\r\n- [X] Fatto\r\n"
        val before = "# Board\r\n\r\n## To Do\r\n\r\n"
        val after = "\r\n## In Progress\r\n\r\n## Done\r\n\r\n## Archive\r\nTesto da conservare"
        val original = before + block + "\r\n" + block + after
        val board = MarkdownBoard.parse(original.encodeToByteArray())
        val deleted = board.delete(board.cards.first())

        assertArrayEquals((before + "\r\n" + block + after).encodeToByteArray(), deleted.bytes())
        assertEquals(board.cards.last().id, deleted.cards.single().id)
        assertEquals("Attività", MarkdownBoard.parse(deleted.bytes()).cards.single().title)
    }

    @Test
    fun cardIdentityFollowsTheChecklistAcrossEditsAndDoesNotTransferToANewCard() {
        val initial = MarkdownBoard.parse(source.encodeToByteArray())
        val first = initial.cards.first()
        val second = initial.cards[1]
        val reordered = initial.reorder(first, 1)
        assertEquals(listOf(second.id, first.id), reordered.cards.take(2).map { it.id })

        val edited = reordered.edit(reordered.cards[0], second.title, "Descrizione\nSu due righe")
        val moved = edited.move(edited.cards[1], BoardColumn.DOING)
        val movedCard = moved.cards.last()
        assertEquals(first.id, movedCard.id)
        val toggled = moved.toggle(movedCard, movedCard.checklist.last())
        assertEquals(first.id, toggled.cards.last().id)
        assertTrue(toggled.cards.last().checklist.all { it.checked })

        val created = toggled.create(BoardColumn.TODO, "Nuova", checklist = listOf(ChecklistItem("Una voce", true)))
        val newCard = created.cards[1]
        val replaced = created.delete(newCard).create(BoardColumn.TODO, "Nuova")
        assertTrue(replaced.cards.none { it.id == newCard.id })
        assertEquals(second.id, replaced.cards.first().id)
    }

    @Test(expected = IllegalArgumentException::class)
    fun refuseRepeatedColumn() {
        MarkdownBoard.parse(source.replace("## In Progress", "## To Do").encodeToByteArray())
    }

    @Test(expected = IllegalArgumentException::class)
    fun refuseMalformedColorBeforeMakingChanges() {
        MarkdownBoard.parse(source.replace("#4A90E2", "blu").encodeToByteArray())
    }

    @Test(expected = java.nio.charset.CharacterCodingException::class)
    fun refuseInvalidUtf8() {
        MarkdownBoard.parse(byteArrayOf(0xc3.toByte(), 0x28))
    }

    @Test
    fun createsEditsAndMovesWithoutChangingOtherCardsOrArchive() {
        val existing = "### Esistente\r\n<!-- gpo-color: #ffcc00 -->\r\n" +
            "<!-- gpo-due: 2026-12-20 -->\r\n\r\nNote conservate\r\n- [X] Fatto\r\n"
        val archive = "## Archive\r\n\r\n### Archiviata\r\n\r\nTesto"
        val original = "# Board\r\n\r\n## To Do\r\n\r\n" + existing +
            "\r\n## In Progress\r\n\r\n## Done\r\n\r\n" + archive
        val initial = MarkdownBoard.parse(original.encodeToByteArray())
        val created = initial.create(BoardColumn.TODO, "Nuova #1", "Prima descrizione")
        val edited = created.edit(created.cards.last(), "Nuova #2", "Seconda descrizione")
        val moved = edited.move(edited.cards.last(), BoardColumn.DOING)
        val card = moved.cards.single { it.column == BoardColumn.DOING }
        assertEquals("Nuova #2", card.title)
        assertEquals("Seconda descrizione", card.description)
        val output = moved.bytes().decodeToString()
        assertTrue(existing in output)
        assertTrue(output.endsWith(archive))
        assertTrue('\n' !in output.replace("\r\n", ""))
    }

    @Test
    fun editsDescriptionWithoutChangingMetadataOrChecklist() {
        val initial = "# Board\n\n## To Do\n\n### Attività\n<!-- gpo-color: #ffcc00 -->\n" +
            "\nTesto originale\n\n- [X] Fatto\n\n## In Progress\n\n## Done"
        val board = MarkdownBoard.parse(initial.encodeToByteArray())
        val output = board.edit(board.cards.single(), "Attività", "Testo nuovo").bytes().decodeToString()
        assertEquals(initial.replace("Testo originale", "Testo nuovo"), output)
    }

    @Test
    fun createsAndEditsDescriptionsWithAnArchiveHeadingInsideAFence() {
        val initial = MarkdownBoard.parse(source.encodeToByteArray())
        val description = "```markdown\n## Archive\n```"
        val created = initial.create(BoardColumn.DONE, "Nuova", description)
        assertEquals(description, created.cards.last().description)

        val edited = created.edit(created.cards.first(), "Attività", "$description\n\nNota")
        val reopened = MarkdownBoard.parse(edited.bytes())
        assertEquals("$description\n\nNota", reopened.cards.first().description)
        assertEquals(description, reopened.cards.last().description)
        assertTrue(reopened.bytes().decodeToString().endsWith(source.substring(source.lastIndexOf("## Archive"))))
    }

    @Test(expected = IllegalArgumentException::class)
    fun refusesAnArchiveHeadingOutsideAFenceInADescription() {
        val board = MarkdownBoard.parse(source.encodeToByteArray())
        board.create(BoardColumn.DONE, "Nuova", "## Archive")
    }
}
