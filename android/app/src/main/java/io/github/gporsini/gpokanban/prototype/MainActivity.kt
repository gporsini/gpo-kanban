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
import kotlinx.coroutines.launch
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
        LazyColumn(
            modifier = Modifier.fillMaxSize().padding(horizontal = 16.dp, vertical = 8.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            item {
                Text("GPO Kanban · Prototipo", style = MaterialTheme.typography.headlineSmall)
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
                if (conflict) {
                    Button(onClick = { exportConflict() }, enabled = !busy) {
                        Text("Salva bozza con nome")
                    }
                }
                if (appliedAwaitingReplica) {
                    TextButton(onClick = { reopenReplica() }, enabled = !busy) {
                        Text("Riapri il file presente sul telefono")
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
                            enabled = !busy && pending == null && exchangeTree != null && !current.file.isSyncConflict,
                        ) { Text("Salva bozza per Fedora") }
                        TextButton(onClick = { open(current.file) }, enabled = !busy && pending == null) {
                            Text("Abbandona modifiche e rileggi")
                        }
                    }
                }
                for (column in BoardColumn.entries) {
                    item { Text(column.heading, style = MaterialTheme.typography.titleMedium) }
                    items(current.board.cards.filter { it.column == column }, key = { "card:${it.line}" }) { card ->
                        Card(Modifier.fillMaxWidth()) {
                            Column(Modifier.padding(12.dp)) {
                                Text(card.title)
                                for (entry in card.checklist) {
                                    Row(verticalAlignment = Alignment.CenterVertically) {
                                        Checkbox(
                                            checked = entry.checked,
                                            onCheckedChange = { edit(current) { current.board.toggle(card, entry) } },
                                            enabled = !busy && pending == null && !current.file.isSyncConflict,
                                        )
                                        Text(entry.title)
                                    }
                                }
                                for (destination in BoardColumn.entries.filter { it != column }) {
                                    TextButton(
                                        onClick = { edit(current) { current.board.move(card, destination) } },
                                        enabled = !busy && pending == null && !current.file.isSyncConflict,
                                    ) { Text("Sposta in ${destination.heading}") }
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
    var status by mutableStateOf("Scegli le due cartelle di prova.")
        private set
    var busy by mutableStateOf(false)
        private set
    var conflict by mutableStateOf(false)
        private set
    var appliedAwaitingReplica by mutableStateOf(false)
        private set
    var previousRecovery by mutableStateOf(false)
        private set

    init {
        perform {
            tree = preferences.getString("tree", null)?.let(Uri::parse)
            exchangeTree = preferences.getString("exchange", null)?.let(Uri::parse)
            previousRecovery = withContext(Dispatchers.IO) { storage.hasPreviousRecovery() }
            update()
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
            showDraft(draft)
            checkResult(draft)
        } else if (editor == null) {
            val last = preferences.getString("file", null)
            val file = files.firstOrNull { it.uri.toString() == last }
            if (file != null) load(file)
            else if (boards != null && exchangeTree != null) status = "Apri una board di prova."
        }
    }

    private suspend fun showDraft(draft: PendingDraft) {
        val file = files.firstOrNull { it.name == draft.name } ?: return
        val board = withContext(Dispatchers.IO) { MarkdownBoard.parse(draft.bytes) }
        editor = OpenBoard(file, draft.bytes, board)
    }

    fun queue(current: OpenBoard) = perform {
        val draft = withContext(Dispatchers.IO) {
            val workspace = pairedWorkspace()
            storage.saveDraft(workspace, current.file, current.original, current.board.bytes())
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
        status = "Bozza di ${draft.name} salvata sul telefono."
        if (exchange == null) return
        val result = withContext(Dispatchers.IO) {
            require(pairedWorkspace() == draft.workspace) { "La bozza appartiene a un'altra prova." }
            val receipt = storage.result(exchange, draft)
            if (receipt == null) storage.publish(exchange, draft)
            receipt
        }
        conflict = result == DraftResult.CONFLICT
        appliedAwaitingReplica = result == DraftResult.APPLIED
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
                    status = "Fedora ha applicato la bozza. In attesa che Syncthing aggiorni la board sul telefono."
                }
            }
        }
    }

    fun reopenReplica() = perform {
        check(appliedAwaitingReplica)
        val draft = checkNotNull(pending)
        val file = files.firstOrNull { it.name == draft.name }
            ?: throw IllegalStateException("La board non è ancora visibile sul telefono.")
        val bytes = withContext(Dispatchers.IO) { storage.read(file) }
        acceptReplica(file, bytes)
        if (fingerprint(bytes) == draft.base) status =
            "Fedora ha applicato la bozza. Hai riaperto la versione attualmente presente sul telefono."
    }

    private suspend fun acceptReplica(file: BoardFile, bytes: ByteArray) {
        load(file, bytes)
        withContext(Dispatchers.IO) { storage.clearPending() }
        pending = null
        appliedAwaitingReplica = false
        status = "Fedora ha applicato la bozza di ${file.name}."
    }

    fun exportConflict() = perform {
        check(conflict)
        val draft = checkNotNull(pending)
        val exchange = checkNotNull(exchangeTree)
        val name = withContext(Dispatchers.IO) {
            require(pairedWorkspace() == draft.workspace)
            storage.saveCopy(exchange, draft.name, draft.bytes).also { storage.clearPending() }
        }
        pending = null
        conflict = false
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
        status = "Aperta ${file.name}."
    }

    fun edit(current: OpenBoard, operation: () -> MarkdownBoard) {
        if (pending != null) return
        try {
            val board = operation()
            editor = current.copy(board = board, dirty = !board.bytes().contentEquals(current.original))
            status = "Modifiche in memoria."
        } catch (error: Exception) {
            status = "Modifica interrotta. ${error.message.orEmpty()}"
        }
    }

    private fun perform(action: suspend () -> Unit) {
        if (busy) return
        busy = true
        viewModelScope.launch {
            try {
                action()
            } catch (cancelled: CancellationException) {
                throw cancelled
            } catch (error: Exception) {
                status = "Operazione interrotta. ${error.message.orEmpty()}"
            } finally {
                busy = false
            }
        }
    }
}
