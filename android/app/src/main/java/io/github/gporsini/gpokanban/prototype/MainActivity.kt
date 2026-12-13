package io.github.gporsini.gpokanban.prototype

import android.app.Application
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.provider.DocumentsContract
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawingPadding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.selection.SelectionContainer
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.FilterChip
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.Checkbox
import androidx.compose.material3.CheckboxDefaults
import androidx.compose.material3.IconButton
import androidx.compose.material3.IconButtonColors
import androidx.compose.material3.IconButtonDefaults
import androidx.compose.material3.LocalContentColor
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.lerp
import androidx.compose.ui.graphics.luminance
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.stateDescription
import androidx.compose.ui.unit.dp
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import kotlinx.coroutines.withContext

internal data class OpenBoard(
    val file: BoardFile,
    val original: ByteArray,
    val board: MarkdownBoard,
    val dirty: Boolean = false,
)

class MainActivity : ComponentActivity() {
    private lateinit var model: PrototypeModel
    private val selectFolder = registerForActivityResult(ActivityResultContracts.OpenDocumentTree()) { uri ->
        if (uri != null) model.selectBoards(uri)
    }

    private val selectExchange = registerForActivityResult(ActivityResultContracts.OpenDocumentTree()) { uri ->
        if (uri != null) model.selectExchange(uri)
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        model = ViewModelProvider(this)[PrototypeModel::class.java]
        enableEdgeToEdge()
        setContent {
            MaterialTheme {
                Surface(Modifier.fillMaxSize().safeDrawingPadding()) {
                    KanbanScreen()
                }
            }
        }
    }

    @Composable
    private fun KanbanScreen() = with(model) {
        val current = editor
        val dirty = current?.dirty == true
        val editable = !busy && pending == null && current?.file?.isSyncConflict == false && !externalChange
        val canOpen = !busy && !dirty && pending == null
        val canExport = conflict || externalChange || awaitingReplica
        val canDiscard = current != null && current.dirty && pending == null && files.any { it.uri == current.file.uri }
        var selected by rememberSaveable { mutableStateOf(BoardColumn.TODO) }
        var editingLine by rememberSaveable { mutableStateOf<Int?>(null) }
        var deleteTarget by remember(current) { mutableStateOf<BoardCard?>(null) }
        var title by rememberSaveable { mutableStateOf("") }
        var description by rememberSaveable { mutableStateOf("") }
        var color by rememberSaveable { mutableStateOf("") }
        var checklist by rememberSaveable { mutableStateOf(arrayListOf<String>()) }
        var menu by remember { mutableStateOf(false) }
        var dialog by rememberSaveable { mutableStateOf<String?>(null) }

        if (current != null && editingLine != null) {
            val card = current.board.cards.firstOrNull { it.line == editingLine }
            val creating = editingLine == -1
            AlertDialog(
                onDismissRequest = { editingLine = null },
                title = { Text(if (creating) "Nuova attività" else "Modifica attività") },
                text = {
                    Column(
                        Modifier.heightIn(max = 440.dp).verticalScroll(rememberScrollState()),
                        verticalArrangement = Arrangement.spacedBy(8.dp),
                    ) {
                        OutlinedTextField(title, { title = it }, singleLine = true, label = { Text("Titolo") })
                        OutlinedTextField(description, { description = it }, maxLines = 5, label = { Text("Descrizione Markdown") })
                        OutlinedTextField(
                            color, { color = it }, singleLine = true,
                            label = { Text("Colore (#RRGGBB)") },
                            isError = color.isNotEmpty() && !MarkdownBoard.hexColor.matches(color),
                        )
                        Row(horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                            FilterChip(color.isEmpty(), { color = "" }, { Text("Predefinito") })
                            FilterChip(color == "#FFD43B", { color = "#FFD43B" }, { Text("Giallo") })
                        }
                        Row(horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                            FilterChip(color == "#4A90E2", { color = "#4A90E2" }, { Text("Blu") })
                            FilterChip(color == "#81C784", { color = "#81C784" }, { Text("Verde") })
                            FilterChip(color == "#EF9A9A", { color = "#EF9A9A" }, { Text("Rosa") })
                        }
                        Text("Sottoattività", style = MaterialTheme.typography.titleSmall)
                        checklist.forEachIndexed { index, item ->
                            OutlinedTextField(
                                value = item.drop(1),
                                onValueChange = { value ->
                                    checklist = ArrayList(checklist).apply { set(index, item.take(1) + value) }
                                },
                                label = { Text("Sottoattività ${index + 1}") },
                                singleLine = true,
                                modifier = Modifier.fillMaxWidth(),
                            )
                            TextButton(onClick = { checklist = ArrayList(checklist).apply { removeAt(index) } }) {
                                Text("Rimuovi sottoattività ${index + 1}")
                            }
                        }
                        TextButton(onClick = { checklist = ArrayList(checklist).apply { add(" ") } }) {
                            Text("Aggiungi sottoattività")
                        }
                        if (status.startsWith("Modifica interrotta.")) Text(status, color = MaterialTheme.colorScheme.error)
                    }
                },
                confirmButton = {
                    TextButton(
                        enabled = editable && title.isNotBlank() && '\n' !in title && '\r' !in title &&
                            (creating || card != null) && (color.isEmpty() || MarkdownBoard.hexColor.matches(color)) &&
                            checklist.all { it.drop(1).isNotBlank() },
                        onClick = {
                            val chosenColor = color.ifEmpty { null }
                            val entries = checklist.map { ChecklistItem(it.drop(1), it.first() == 'x') }
                            val saved = edit(current) {
                                if (creating) current.board.create(selected, title, description, chosenColor, entries)
                                else current.board.edit(checkNotNull(card), title, description, chosenColor, entries)
                            }
                            if (saved) editingLine = null
                        },
                    ) { Text("Salva") }
                },
                dismissButton = { TextButton(onClick = { editingLine = null }) { Text("Annulla") } },
            )
        }

        deleteTarget?.let { card ->
            if (current != null) AlertDialog(
                onDismissRequest = { deleteTarget = null },
                title = { Text("Eliminare l’attività?") },
                text = { Text(card.title) },
                confirmButton = {
                    TextButton(
                        enabled = editable,
                        onClick = {
                            if (deleteCard(current, card)) deleteTarget = null
                        },
                    ) { Text("Elimina", color = if (editable) MaterialTheme.colorScheme.error else Color.Unspecified) }
                },
                dismissButton = { TextButton(onClick = { deleteTarget = null }) { Text("Annulla") } },
            )
        }

        val closeDialog = { dialog = null }
        when (dialog) {
            "open" -> AlertDialog(
                onDismissRequest = closeDialog,
                title = { Text("Apri board") },
                text = {
                    Column(Modifier.heightIn(max = 360.dp).verticalScroll(rememberScrollState())) {
                        if (files.isEmpty()) Text(if (busy) "Aggiornamento elenco…" else "Nessuna board disponibile.")
                        files.forEach { file ->
                            TextButton(onClick = {
                                open(file)
                                closeDialog()
                            }, enabled = canOpen) {
                                Text(if (file.isSyncConflict) "Conflitto Syncthing · ${file.name}" else file.name)
                            }
                        }
                    }
                },
                confirmButton = { TextButton(onClick = closeDialog) { Text("Chiudi") } },
            )
            "configuration" -> AlertDialog(
                onDismissRequest = closeDialog,
                title = { Text("Configurazione") },
                text = {
                    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        Text(folderStatus("Board", tree))
                        OutlinedButton(onClick = { selectFolder.launch(tree) }, enabled = canOpen) { Text("Scegli Board") }
                        Text(folderStatus("Scambio", exchangeTree, needsWrite = true))
                        OutlinedButton(onClick = { selectExchange.launch(exchangeTree) }, enabled = !busy) {
                            Text("Scegli Scambio")
                        }
                        Text(status, style = MaterialTheme.typography.bodySmall)
                    }
                },
                confirmButton = { TextButton(onClick = closeDialog) { Text("Chiudi") } },
            )
            "help" -> AlertDialog(
                onDismissRequest = closeDialog,
                title = { Text("Guida") },
                text = { Text(
                    "In Fedora inizializza le cartelle Board e Scambio dal menu Strumenti, poi seleziona le " +
                    "repliche sul telefono da Menu → Configurazione…. Apri una board con Apri…. " +
                    "Usa ↑ e ↓ per riordinare le attività e ← e → per cambiare colonna. " +
                    "Tocca Sottoattività per mostrare o nascondere la checklist. Elimina chiede conferma. " +
                    "Menu → Salva bozza mette la bozza in coda per il NAS. Aggiorna esito verifica la risposta. " +
                    "Quando è disponibile, Salva bozza con nome… conserva una copia nella cartella Scambio."
                ) },
                confirmButton = { TextButton(onClick = closeDialog) { Text("Chiudi") } },
            )
            "info" -> AlertDialog(
                onDismissRequest = closeDialog,
                title = { Text("GPO Kanban") },
                text = {
                    Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
                        val version = remember { packageManager.getPackageInfo(packageName, 0).versionName.orEmpty() }
                        Text("Versione $version")
                        Text("GPO Software")
                        Text("Autore: GPO")
                        Text("Kotlin e Jetpack Compose")
                        Text("GNU General Public License, versione 3 (GPL-3.0-only)")
                    }
                },
                confirmButton = { TextButton(onClick = { dialog = "license" }) { Text("Leggi la licenza") } },
                dismissButton = { TextButton(onClick = closeDialog) { Text("Chiudi") } },
            )
            "license" -> {
                val goBack = { dialog = "info" }
                val license = remember { assets.open("licenses/GPL-3.0-only.txt").bufferedReader().use { it.readText() } }
                AlertDialog(
                    onDismissRequest = goBack,
                    title = { Text("Licenza GPL v3") },
                    text = {
                        SelectionContainer(Modifier.heightIn(max = 440.dp).verticalScroll(rememberScrollState())) {
                            Text(license)
                        }
                    },
                    confirmButton = { TextButton(onClick = goBack) { Text("Indietro") } },
                )
            }
            "discard" -> AlertDialog(
                onDismissRequest = closeDialog,
                title = { Text("Abbandonare le modifiche locali?") },
                text = { Text("La board verrà riletta dalla cartella Board.") },
                confirmButton = { TextButton(onClick = {
                    if (canDiscard && !busy) open(current.file)
                    closeDialog()
                }) { Text("Abbandona e rileggi") } },
                dismissButton = { TextButton(onClick = closeDialog) { Text("Annulla") } },
            )
        }

        Column(Modifier.fillMaxSize()) {
            Row(
                Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 4.dp),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Text("GPO Kanban", style = MaterialTheme.typography.titleLarge)
                Box {
                    TextButton(onClick = { menu = true }) { Text("Menu") }
                    DropdownMenu(expanded = menu, onDismissRequest = { menu = false }) {
                        DropdownMenuItem(text = { Text("Apri…") }, enabled = canOpen && tree != null, onClick = {
                            menu = false; dialog = "open"; refresh()
                        })
                        if (canExport) {
                            DropdownMenuItem(
                                text = { Text("Salva bozza con nome…") },
                                enabled = !busy && exchangeTree != null,
                                onClick = { menu = false; exportDraft() },
                            )
                        } else {
                            DropdownMenuItem(
                                text = { Text("Salva bozza", Modifier.clearAndSetSemantics {
                                    contentDescription = "Salva bozza per il NAS"
                                }) },
                                enabled = dirty && editable && exchangeTree != null,
                                onClick = { menu = false; current?.let { queue(it) } },
                            )
                        }
                        if (canDiscard) DropdownMenuItem(
                            text = { Text("Abbandona modifiche e rileggi…") },
                            enabled = !busy,
                            onClick = { menu = false; dialog = "discard" },
                        )
                        DropdownMenuItem(text = { Text("Configurazione…") }, onClick = {
                            menu = false; dialog = "configuration"
                        })
                        DropdownMenuItem(text = { Text("Guida") }, onClick = { menu = false; dialog = "help" })
                        DropdownMenuItem(text = { Text("Info") }, onClick = { menu = false; dialog = "info" })
                    }
                }
            }
            HorizontalDivider()
            Column(Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 6.dp)) {
                if (current != null) Text(current.board.title, style = MaterialTheme.typography.titleMedium)
                OutlinedButton(onClick = { refresh() }, enabled = !busy && tree != null) { Text("Aggiorna esito") }
                Text(status, style = MaterialTheme.typography.bodySmall)
                if (previousRecovery) {
                    TextButton(onClick = { exportPrevious() }, enabled = !busy && exchangeTree != null) {
                        Text("Esporta recupero precedente")
                    }
                }
                if (current != null) {
                    Row(horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                        for (column in BoardColumn.entries) {
                            FilterChip(selected == column, { selected = column }, { Text(column.heading) })
                        }
                    }
                }
            }
            LazyColumn(
                modifier = Modifier.weight(1f).fillMaxWidth().padding(horizontal = 16.dp),
                verticalArrangement = Arrangement.spacedBy(8.dp),
            ) {
                if (current != null) {
                    item {
                        TextButton(enabled = editable, onClick = {
                            title = ""
                            description = ""
                            color = ""
                            checklist = arrayListOf()
                            editingLine = -1
                        }) { Text("Nuova attività") }
                    }
                    val columnCards = current.board.cards.filter { it.column == selected }
                    itemsIndexed(columnCards, key = { _, card -> "card:${card.id}" }) { index, card ->
                        val expanded = card.id !in collapsedChecklists
                        val background = card.color?.let { Color(0xFF000000L or it.drop(1).toLong(16)) }
                        val foreground = background?.let { if (it.luminance() >= 0.179f) Color.Black else Color.White }
                        val disabled = if (background != null && foreground != null) {
                            val muted = lerp(foreground, background, 0.30f)
                            val lighter = maxOf(muted.luminance(), background.luminance())
                            val darker = minOf(muted.luminance(), background.luminance())
                            if ((lighter + 0.05f) / (darker + 0.05f) >= 4.5f) muted else foreground
                        } else null
                        val cardColors = if (background != null && foreground != null) {
                            CardDefaults.cardColors(containerColor = background, contentColor = foreground)
                        } else CardDefaults.cardColors()
                        val buttonColors = if (foreground != null && disabled != null) {
                            ButtonDefaults.textButtonColors(contentColor = foreground, disabledContentColor = disabled)
                        } else ButtonDefaults.textButtonColors()
                        val arrowColors = if (background != null && foreground != null) {
                            IconButtonDefaults.iconButtonColors(
                                contentColor = foreground,
                                disabledContentColor = lerp(foreground, background, 0.60f),
                            )
                        } else IconButtonDefaults.iconButtonColors()
                        val checkboxColors = if (background != null && foreground != null && disabled != null) {
                            CheckboxDefaults.colors(
                                checkedColor = foreground,
                                uncheckedColor = foreground,
                                checkmarkColor = background,
                                disabledCheckedColor = disabled,
                                disabledUncheckedColor = disabled,
                            )
                        } else CheckboxDefaults.colors()
                        Card(Modifier.fillMaxWidth(), colors = cardColors) {
                            Column(Modifier.padding(12.dp)) {
                                Text(card.title)
                                if (card.description.isNotBlank()) Text(card.description)
                                TextButton(
                                    onClick = { toggleChecklist(current, card) },
                                    modifier = Modifier.semantics {
                                        stateDescription = if (expanded) "Espansa" else "Compressa"
                                    },
                                    colors = buttonColors,
                                ) {
                                    val label = if (expanded) "Comprimi sottoattività" else "Espandi sottoattività"
                                    Text(
                                        "${if (expanded) "▾" else "▸"}  Sottoattività (${card.checklist.size})",
                                        Modifier.clearAndSetSemantics { contentDescription = label },
                                    )
                                }
                                if (expanded) {
                                    for (entry in card.checklist) {
                                        Row(verticalAlignment = Alignment.CenterVertically) {
                                            Checkbox(
                                                checked = entry.checked,
                                                onCheckedChange = { edit(current) { current.board.toggle(card, entry) } },
                                                enabled = editable,
                                                colors = checkboxColors,
                                            )
                                            Text(entry.title)
                                        }
                                    }
                                }
                                FlowRow {
                                    TextButton(enabled = editable, colors = buttonColors, onClick = {
                                        title = card.title
                                        description = card.description
                                        color = card.color.orEmpty()
                                        checklist = ArrayList(card.checklist.map { (if (it.checked) "x" else " ") + it.title })
                                        editingLine = card.line
                                    }) { Text("Modifica") }
                                    TextButton(enabled = editable, colors = buttonColors, onClick = {
                                        deleteTarget = card
                                    }) { Text("Elimina…") }
                                    Row {
                                        MoveArrow("Sposta in alto", -90f, editable && index > 0, arrowColors) {
                                            edit(current) { current.board.reorder(card, -1) }
                                        }
                                        MoveArrow("Sposta in basso", 90f, editable && index < columnCards.lastIndex, arrowColors) {
                                            edit(current) { current.board.reorder(card, 1) }
                                        }
                                        for (offset in listOf(-1, 1)) {
                                            val destination = card.column.adjacent(offset) ?: continue
                                            MoveArrow("Sposta in ${destination.heading}",
                                                if (offset < 0) 180f else 0f, editable, arrowColors) {
                                                if (edit(current) { current.board.move(card, destination) }) {
                                                    selected = destination
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }

    @Composable
    private fun MoveArrow(
        label: String,
        rotation: Float,
        enabled: Boolean,
        colors: IconButtonColors,
        onClick: () -> Unit,
    ) {
        IconButton(onClick, modifier = Modifier.size(48.dp), enabled = enabled, colors = colors) {
            val color = LocalContentColor.current
            Canvas(Modifier.size(24.dp).rotate(rotation)
                .clearAndSetSemantics { contentDescription = label }) {
                val tip = Offset(size.width * 0.83f, center.y)
                val stroke = 3.dp.toPx()
                drawLine(color, Offset(size.width * 0.17f, center.y), tip, stroke, StrokeCap.Round)
                drawLine(color, Offset(center.x, size.height * 0.17f), tip, stroke, StrokeCap.Round)
                drawLine(color, Offset(center.x, size.height * 0.83f), tip, stroke, StrokeCap.Round)
            }
        }
    }

    private fun folderStatus(label: String, uri: Uri?, needsWrite: Boolean = false): String {
        if (uri == null) return "$label · cartella da scegliere"
        val name = runCatching { DocumentsContract.getTreeDocumentId(uri).substringAfter(':') }
            .getOrDefault(uri.toString()).ifBlank { uri.toString() }
        val allowed = contentResolver.persistedUriPermissions.any {
            it.uri == uri && it.isReadPermission && (!needsWrite || it.isWritePermission)
        }
        val permission = if (allowed) "" else " · autorizzazione mancante"
        return "$label · $name$permission"
    }
}

internal class PrototypeModel(application: Application) : AndroidViewModel(application) {
    private val storage = BoardFiles(application)
    private val preferences = application.getSharedPreferences("board", Context.MODE_PRIVATE)

    var tree by mutableStateOf<Uri?>(null)
        private set
    var exchangeTree by mutableStateOf<Uri?>(null)
        private set
    var files by mutableStateOf(emptyList<BoardFile>())
        private set
    var editor by mutableStateOf<OpenBoard?>(null)
        private set
    var pending by mutableStateOf<PendingDraft?>(null)
        private set
    var status by mutableStateOf("Scegli la cartella delle board e quella di scambio.")
        private set
    var busy by mutableStateOf(false)
        private set
    var conflict by mutableStateOf(false)
        private set
    var externalChange by mutableStateOf(false)
        private set
    var awaitingReplica by mutableStateOf(false)
        private set
    var collapsedChecklists by mutableStateOf(emptySet<Int>())
        private set
    private var lastEdit = 0L
    private var persistedEdit: OpenBoard? = null
    private val storageOperation = Mutex()
    var previousRecovery by mutableStateOf(false)
        private set

    init {
        perform {
            tree = preferences.getString("tree", null)?.let(Uri::parse)
            exchangeTree = preferences.getString("exchange", null)?.let(Uri::parse)
            previousRecovery = withContext(Dispatchers.IO) { storage.hasPreviousRecovery() }
            update()
        }
        viewModelScope.launch {
            while (true) {
                delay(2000)
                val current = editor
                when {
                    busy || storageOperation.isLocked || conflict -> Unit
                    pending != null -> perform(showBusy = false) { update() }
                    current?.dirty == true && persistedEdit !== current &&
                        android.os.SystemClock.elapsedRealtime() - lastEdit >= 750 -> saveLocal(current)
                    current?.dirty == true && persistedEdit === current && !externalChange ->
                        perform(showBusy = false) { detectExternalChange(current) }
                }
            }
        }
    }

    fun selectBoards(uri: Uri) = selectFolder(uri, boards = true)

    fun selectExchange(uri: Uri) = selectFolder(uri, boards = false)

    private fun selectFolder(uri: Uri, boards: Boolean) = perform {
        val role = if (boards) "boards" else "exchange"
        val key = if (boards) "tree" else "exchange"
        val other = if (boards) exchangeTree else tree
        val draft = pending
        withContext(Dispatchers.IO) {
            val workspace = storage.workspace(uri, role)
            if (draft != null) require(draft.workspace == workspace) { "La bozza appartiene a un'altra prova." }
            if (other != null && !boards) {
                require(storage.workspace(other, "boards") == workspace) {
                    "Scegli la cartella di scambio associata alle board."
                }
            }
            val flags = Intent.FLAG_GRANT_READ_URI_PERMISSION or
                (if (boards) 0 else Intent.FLAG_GRANT_WRITE_URI_PERMISSION)
            getApplication<Application>().contentResolver.takePersistableUriPermission(uri, flags)
            val change = preferences.edit().putString(key, uri.toString())
            if (boards) change.remove("file")
            check(change.commit()) { "Impossibile memorizzare la cartella." }
        }
        if (boards) {
            tree = uri
            editor = null
            collapsedChecklists = emptySet()
        } else {
            exchangeTree = uri
        }
        update()
    }

    fun open(file: BoardFile) = perform {
        check(pending == null) { "Attendi l'esito della bozza in coda." }
        load(file)
        withContext(Dispatchers.IO) { storage.clearWorkingCopy() }
    }

    fun refresh() = perform { update() }

    private suspend fun update() {
        val draft = withContext(Dispatchers.IO) { storage.pending() }
        pending = draft
        val boards = tree
        if (boards != null) files = withContext(Dispatchers.IO) {
            storage.workspace(boards, "boards")
            storage.list(boards)
        }
        if (draft != null) {
            withContext(Dispatchers.IO) { storage.clearWorkingCopy() }
            showDraft(draft)
            checkResult(draft)
        } else if (editor?.dirty == true) {
            detectExternalChange(checkNotNull(editor))
        } else if (editor == null) {
            val last = preferences.getString("file", null)
            val file = files.firstOrNull { it.uri.toString() == last }
            val copy = withContext(Dispatchers.IO) { storage.workingCopy() }
            if (copy != null && boards != null) {
                val source = files.firstOrNull { it.name == copy.name }
                    ?: BoardFile(boards, copy.name)
                val restored = withContext(Dispatchers.IO) { MarkdownBoard.parse(copy.draft) }
                val current = OpenBoard(source, copy.original, restored, dirty = true)
                editor = current
                persistedEdit = current
                if (!detectExternalChange(current)) status = "Bozza locale recuperata."
            } else if (file != null) load(file)
            else if (boards != null && exchangeTree != null) status = "Apri una board."
        }
    }

    private suspend fun showDraft(draft: PendingDraft) {
        val file = files.firstOrNull { it.name == draft.name } ?: return
        val current = editor
        if (current != null && current.file == file && !current.dirty &&
            current.original.contentEquals(draft.bytes)
        ) return
        val board = withContext(Dispatchers.IO) { MarkdownBoard.parse(draft.bytes) }
        editor = OpenBoard(file, draft.bytes, board)
        collapsedChecklists = emptySet()
    }

    private fun saveLocal(current: OpenBoard) = perform(showBusy = false) {
        persistWorkingCopy(current)
        if (editor !== current) return@perform
        if (externalChange || detectExternalChange(current)) {
            status = "La board è cambiata. Puoi salvare la bozza con un altro nome."
        } else if (editor === current) {
            status = "Bozza salvata sul telefono."
        }
    }

    private suspend fun persistWorkingCopy(current: OpenBoard) {
        if (persistedEdit === current) return
        withContext(Dispatchers.IO) {
            storage.saveWorkingCopy(WorkingCopy(current.file.name, current.original, current.board.bytes()))
        }
        persistedEdit = current
    }

    private suspend fun detectExternalChange(current: OpenBoard): Boolean {
        val changed = withContext(Dispatchers.IO) {
            val file = files.firstOrNull { it.name == current.file.name }
            file == null || !storage.read(file).contentEquals(current.original)
        }
        if (editor !== current) return false
        externalChange = changed
        if (externalChange) {
            persistWorkingCopy(current)
            status = "La board è cambiata. Puoi salvare la bozza con un altro nome."
        }
        return externalChange
    }

    fun queue(current: OpenBoard) = perform {
        if (editor !== current || pending != null || !current.dirty || externalChange) return@perform
        persistWorkingCopy(current)
        if (detectExternalChange(current)) return@perform
        val workspace = try {
            withContext(Dispatchers.IO) { pairedWorkspace() }
        } catch (cancelled: CancellationException) {
            throw cancelled
        } catch (error: Exception) {
            status = "Bozza salvata sul telefono. Controlla Scambio e la sua associazione con Board, " +
                "poi riprova con Salva bozza. ${error.message.orEmpty()}"
            return@perform
        }
        val draft = withContext(Dispatchers.IO) {
            storage.saveDraft(workspace, current.file, current.original, current.board.bytes()).also {
                storage.clearWorkingCopy()
            }
        }
        pending = draft
        editor = current.copy(dirty = false)
        checkResult(draft)
    }

    private fun pairedWorkspace(): String {
        val boards = checkNotNull(tree) { "Scegli la cartella delle board." }
        val exchange = checkNotNull(exchangeTree) { "Scegli la cartella di scambio." }
        val workspace = storage.workspace(boards, "boards")
        require(storage.workspace(exchange, "exchange") == workspace) {
            "Le cartelle appartengono a prove diverse."
        }
        return workspace
    }

    private suspend fun checkResult(draft: PendingDraft) {
        val exchange = exchangeTree
        if (exchange == null) {
            status = "Bozza di ${draft.name} in coda. Scegli la cartella Scambio e usa Aggiorna esito."
            return
        }
        val result = try {
            withContext(Dispatchers.IO) {
                require(pairedWorkspace() == draft.workspace) { "La bozza appartiene a un'altra prova." }
                val receipt = storage.result(exchange, draft)
                if (receipt == null) storage.publish(exchange, draft)
                receipt
            }
        } catch (cancelled: CancellationException) {
            throw cancelled
        } catch (error: Exception) {
            status = "Bozza in coda. Controlla la cartella Scambio, poi usa Aggiorna esito. ${error.message.orEmpty()}"
            return
        }
        conflict = result == DraftResult.CONFLICT
        awaitingReplica = result == DraftResult.APPLIED
        when (result) {
            null -> status = "Bozza salvata. In attesa dell’esito del NAS."
            DraftResult.CONFLICT -> status =
                "La board ${draft.name} è cambiata sul NAS. Puoi salvare la bozza con un altro nome."
            DraftResult.APPLIED -> {
                val file = files.firstOrNull { it.name == draft.name }
                val data = file?.let { withContext(Dispatchers.IO) { storage.read(it) } }
                if (file != null && data != null && fingerprint(data) != draft.base) {
                    acceptReplica(file, data)
                } else {
                    status = "Il NAS ha applicato la bozza. Attendi Syncthing o salva una copia della bozza."
                }
            }
        }
    }

    private suspend fun acceptReplica(file: BoardFile, bytes: ByteArray) {
        load(file, bytes)
        withContext(Dispatchers.IO) { storage.clearPending() }
        pending = null
        awaitingReplica = false
        status = "Il NAS ha applicato la bozza di ${file.name}."
    }

    fun exportDraft() = perform {
        if (externalChange) {
            val current = checkNotNull(editor)
            val exchange = checkNotNull(exchangeTree)
            val name = withContext(Dispatchers.IO) {
                pairedWorkspace()
                storage.saveCopy(exchange, current.file.name, current.board.bytes()).also { storage.clearWorkingCopy() }
            }
            externalChange = false
            editor = null
            status = "Bozza esportata nella cartella di scambio come $name."
            return@perform
        }
        check(conflict || awaitingReplica)
        val draft = checkNotNull(pending)
        val exchange = checkNotNull(exchangeTree)
        val name = withContext(Dispatchers.IO) {
            require(pairedWorkspace() == draft.workspace)
            storage.saveCopy(exchange, draft.name, draft.bytes).also { storage.clearPending() }
        }
        pending = null
        conflict = false
        awaitingReplica = false
        editor = null
        status = "Bozza esportata nella cartella di scambio come $name."
    }

    fun exportPrevious() = perform {
        val exchange = checkNotNull(exchangeTree)
        withContext(Dispatchers.IO) {
            pairedWorkspace()
            storage.exportPreviousRecovery(exchange)
        }
        previousRecovery = false
        status = "Copie di recupero esportate nella cartella di scambio."
    }

    private suspend fun load(file: BoardFile, replica: ByteArray? = null) {
        editor = withContext(Dispatchers.IO) {
            val bytes = replica ?: storage.read(file)
            val board = MarkdownBoard.parse(bytes)
            preferences.edit().putString("file", file.uri.toString()).apply()
            OpenBoard(file, bytes, board)
        }
        collapsedChecklists = emptySet()
        externalChange = false
        status = "Aperta ${file.name}."
    }

    fun toggleChecklist(current: OpenBoard, card: BoardCard) {
        if (editor !== current) return
        collapsedChecklists = if (card.id in collapsedChecklists) {
            collapsedChecklists - card.id
        } else {
            collapsedChecklists + card.id
        }
    }

    fun deleteCard(current: OpenBoard, card: BoardCard): Boolean {
        val deleted = edit(current) { current.board.delete(card) }
        if (deleted) collapsedChecklists = collapsedChecklists - card.id
        return deleted
    }

    fun edit(current: OpenBoard, operation: () -> MarkdownBoard): Boolean {
        if (busy || pending != null || externalChange || editor !== current || current.file.isSyncConflict) return false
        return try {
            val board = operation()
            val bytes = board.bytes()
            require(bytes.size <= MAX_BOARD_BYTES) { "La board modificata supera 4 MiB." }
            editor = current.copy(board = board, dirty = !bytes.contentEquals(current.original))
            lastEdit = android.os.SystemClock.elapsedRealtime()
            if (editor?.dirty == false) perform {
                withContext(Dispatchers.IO) { storage.clearWorkingCopy() }
            }
            status = "Modifiche in memoria."
            true
        } catch (error: Exception) {
            status = "Modifica interrotta. ${error.message.orEmpty()}"
            false
        }
    }

    private fun perform(showBusy: Boolean = true, action: suspend () -> Unit) {
        if (busy) return
        if (showBusy) busy = true
        viewModelScope.launch {
            try {
                storageOperation.withLock { action() }
            } catch (cancelled: CancellationException) {
                throw cancelled
            } catch (error: Exception) {
                status = "Operazione interrotta. ${error.message.orEmpty()}"
            } finally {
                if (showBusy) busy = false
            }
        }
    }
}
