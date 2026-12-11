package io.github.gporsini.gpokanban.prototype

import android.app.Application
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawingPadding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.FilterChip
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.Checkbox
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
                    PrototypeScreen()
                }
            }
        }
    }

    @Composable
    private fun PrototypeScreen() = with(model) {
        val current = editor
        val dirty = current?.dirty == true
        val editable = !busy && pending == null && current?.file?.isSyncConflict == false && !externalChange
        var selected by rememberSaveable { mutableStateOf(BoardColumn.TODO) }
        var editingLine by rememberSaveable { mutableStateOf<Int?>(null) }
        var title by rememberSaveable { mutableStateOf("") }
        var description by rememberSaveable { mutableStateOf("") }
        if (current != null && editingLine != null) {
            val card = current.board.cards.firstOrNull { it.line == editingLine }
            val creating = editingLine == -1
            AlertDialog(
                onDismissRequest = { editingLine = null },
                title = { Text(if (creating) "Nuova attività" else "Modifica attività") },
                text = {
                    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        OutlinedTextField(title, { title = it }, singleLine = true, label = { Text("Titolo") })
                        OutlinedTextField(description, { description = it }, maxLines = 5, label = { Text("Descrizione Markdown") })
                        if (status.startsWith("Modifica interrotta.")) Text(status, color = MaterialTheme.colorScheme.error)
                    }
                },
                confirmButton = {
                    TextButton(
                        enabled = editable && title.isNotBlank() && '\n' !in title && '\r' !in title &&
                            (creating || card != null),
                        onClick = {
                            val saved = edit(current) {
                                if (creating) current.board.create(selected, title, description)
                                else current.board.edit(checkNotNull(card), title, description)
                            }
                            if (saved) editingLine = null
                        },
                    ) { Text("Salva") }
                },
                dismissButton = { TextButton(onClick = { editingLine = null }) { Text("Annulla") } },
            )
        }
        LazyColumn(
            modifier = Modifier.fillMaxSize().padding(horizontal = 16.dp, vertical = 8.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            item {
                Text("GPO Kanban", style = MaterialTheme.typography.headlineSmall)
                OutlinedButton(
                    onClick = { selectFolder.launch(tree) },
                    enabled = !busy && !dirty,
                ) { Text("Cartella board") }
                OutlinedButton(
                    onClick = { selectExchange.launch(exchangeTree) },
                    enabled = !busy,
                ) { Text("Cartella di scambio") }
                OutlinedButton(onClick = { refresh() }, enabled = !busy && tree != null) {
                    Text("Aggiorna elenco ed esito")
                }
                Text(status)
                if (previousRecovery) {
                    TextButton(onClick = { exportPrevious() }, enabled = !busy && exchangeTree != null) {
                        Text("Esporta recupero del prototipo precedente")
                    }
                }
                if (conflict || externalChange || awaitingReplica) {
                    Button(onClick = { exportDraft() }, enabled = !busy) {
                        Text("Salva bozza con nome")
                    }
                }

            }
            items(files, key = { "file:${it.uri}" }) { file ->
                TextButton(
                    onClick = { open(file) },
                    enabled = !busy && !dirty && pending == null,
                    modifier = Modifier.fillMaxWidth(),
                ) { Text(if (file.isSyncConflict) "Conflitto Syncthing · ${file.name}" else file.name) }
            }
            if (current != null) {
                item {
                    Text(current.board.title, style = MaterialTheme.typography.titleLarge)
                    if (dirty) {
                        Button(
                            onClick = { queue(current) },
                            enabled = editable && exchangeTree != null,
                        ) { Text("Salva bozza per Fedora") }
                        TextButton(onClick = { open(current.file) }, enabled = !busy && pending == null && files.any { it.uri == current.file.uri }) {
                            Text("Abbandona modifiche e rileggi")
                        }
                    }
                }
                item {
                    Row(horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                        for (column in BoardColumn.entries) {
                            FilterChip(
                                selected = selected == column,
                                onClick = { selected = column },
                                label = { Text(column.heading) },
                            )
                        }
                    }
                    TextButton(enabled = editable, onClick = {
                        title = ""
                        description = ""
                        editingLine = -1
                    }) { Text("Nuova attività") }
                }
                items(current.board.cards.filter { it.column == selected }, key = { "card:${it.line}" }) { card ->
                    var moving by remember { mutableStateOf(false) }
                    Card(Modifier.fillMaxWidth()) {
                        Column(Modifier.padding(12.dp)) {
                            Text(card.title)
                            if (card.description.isNotBlank()) Text(card.description)
                            for (entry in card.checklist) {
                                Row(verticalAlignment = Alignment.CenterVertically) {
                                    Checkbox(
                                        checked = entry.checked,
                                        onCheckedChange = { edit(current) { current.board.toggle(card, entry) } },
                                        enabled = editable,
                                    )
                                    Text(entry.title)
                                }
                            }
                            Row {
                                TextButton(enabled = editable, onClick = {
                                    title = card.title
                                    description = card.description
                                    editingLine = card.line
                                }) { Text("Modifica") }
                                Column {
                                    TextButton(enabled = editable, onClick = { moving = true }) { Text("Sposta in…") }
                                    DropdownMenu(expanded = moving, onDismissRequest = { moving = false }) {
                                        for (destination in BoardColumn.entries.filter { it != selected }) {
                                            DropdownMenuItem(text = { Text(destination.heading) }, onClick = {
                                                moving = false
                                                edit(current) { current.board.move(card, destination) }
                                                selected = destination
                                            })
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
        val draft = withContext(Dispatchers.IO) {
            val workspace = pairedWorkspace()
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
            status = "Bozza di ${draft.name} salvata sul telefono."
            return
        }
        val result = withContext(Dispatchers.IO) {
            require(pairedWorkspace() == draft.workspace) { "La bozza appartiene a un'altra prova." }
            val receipt = storage.result(exchange, draft)
            if (receipt == null) storage.publish(exchange, draft)
            receipt
        }
        conflict = result == DraftResult.CONFLICT
        awaitingReplica = result == DraftResult.APPLIED
        when (result) {
            null -> status = "Bozza salvata. In attesa dell'esito di Fedora."
            DraftResult.CONFLICT -> status =
                "La board ${draft.name} è cambiata su Fedora. Puoi salvare la bozza con un altro nome."
            DraftResult.APPLIED -> {
                val file = files.firstOrNull { it.name == draft.name }
                val data = file?.let { withContext(Dispatchers.IO) { storage.read(it) } }
                if (file != null && data != null && fingerprint(data) != draft.base) {
                    acceptReplica(file, data)
                } else {
                    status = "Fedora ha applicato la bozza. Attendi Syncthing o salva una copia della bozza."
                }
            }
        }
    }

    private suspend fun acceptReplica(file: BoardFile, bytes: ByteArray) {
        load(file, bytes)
        withContext(Dispatchers.IO) { storage.clearPending() }
        pending = null
        awaitingReplica = false
        status = "Fedora ha applicato la bozza di ${file.name}."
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
        externalChange = false
        status = "Aperta ${file.name}."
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
