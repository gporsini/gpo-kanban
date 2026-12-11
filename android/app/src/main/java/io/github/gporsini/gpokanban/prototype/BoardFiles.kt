package io.github.gporsini.gpokanban.prototype

import android.content.Context
import android.net.Uri
import android.util.AtomicFile
import android.util.Base64
import androidx.documentfile.provider.DocumentFile
import org.json.JSONObject
import java.io.DataInputStream
import java.io.DataOutputStream
import java.io.File
import java.io.IOException
import java.io.InputStream
import java.security.MessageDigest
import java.util.UUID

internal const val MAX_BOARD_BYTES = 4 * 1024 * 1024
private const val MAX_REQUEST_BYTES = ((MAX_BOARD_BYTES + 2) / 3) * 4 + 4096
private const val MARKER_NAME = "gpo-kanban-coordinator.json"
private val identifier = Regex("[0-9a-f]{32}")

internal data class BoardFile(val uri: Uri, val name: String) {
    val isSyncConflict: Boolean get() = ".sync-conflict-" in name
}

internal data class PendingDraft(val payload: ByteArray) {
    private val request = JSONObject(payload.decodeToString())
    val id: String = request.getString("id")
    val workspace: String = request.getString("workspace")
    val name: String = request.getString("board")
    val base: String = request.getString("base")
    val bytes: ByteArray = Base64.decode(request.getString("draft"), Base64.NO_WRAP)
}

internal data class WorkingCopy(val name: String, val original: ByteArray, val draft: ByteArray)

internal enum class DraftResult { APPLIED, CONFLICT }

internal class BoardFiles(context: Context) {
    private val appContext = context.applicationContext
    private val resolver = appContext.contentResolver
    private val workingFile = AtomicFile(File(appContext.filesDir, "working-copy"))
    private val pendingFile = AtomicFile(File(appContext.filesDir, "coordinator-draft"))
    private val previousJournal = AtomicFile(File(appContext.filesDir, "board-write"))

    fun list(tree: Uri): List<BoardFile> =
        directory(tree).listFiles()
            .mapNotNull { document ->
                val name = document.name
                if (document.isFile && name != null && !name.startsWith(".") && name.endsWith(".md", true)) {
                    BoardFile(document.uri, name)
                } else null
            }
            .sortedBy { it.name.lowercase() }

    fun read(file: BoardFile): ByteArray = read(file.uri, MAX_BOARD_BYTES)

    fun workspace(tree: Uri, role: String): String {
        val marker = directory(tree).findFile(MARKER_NAME)
            ?: throw IOException("Attendi che Syncthing trasferisca la configurazione della cartella di prova.")
        val decoded = JSONObject(read(marker.uri, 1024).decodeToString())
        val workspace = decoded.getString("workspace")
        require(decoded.getInt("protocol") == 1 && decoded.getString("role") == role && identifier.matches(workspace)) {
            "Cartella di prova di tipo diverso da quello richiesto."
        }
        return workspace
    }

    fun workingCopy(): WorkingCopy? = workingFile.readIfPresent()?.use { input ->
        DataInputStream(input).let {
            WorkingCopy(it.readUTF(), it.readBoardVersion(), it.readBoardVersion())
        }
    }

    fun saveWorkingCopy(copy: WorkingCopy) {
        require(copy.draft.size <= MAX_BOARD_BYTES) { "La board modificata supera 4 MiB." }
        val stream = workingFile.startWrite()
        try {
            val data = DataOutputStream(stream)
            data.writeUTF(copy.name)
            data.writeInt(copy.original.size)
            data.write(copy.original)
            data.writeInt(copy.draft.size)
            data.write(copy.draft)
            workingFile.finishWrite(stream)
        } catch (error: Exception) {
            workingFile.failWrite(stream)
            throw error
        }
        val saved = workingCopy()
        check(saved != null && saved.name == copy.name && saved.original.contentEquals(copy.original) &&
            saved.draft.contentEquals(copy.draft)) { "Impossibile verificare la bozza locale." }
    }

    fun clearWorkingCopy() = workingFile.delete()

    fun pending(): PendingDraft? = pendingFile.readIfPresent()?.use {
        PendingDraft(it.readBounded(MAX_REQUEST_BYTES))
    }

    fun saveDraft(workspace: String, file: BoardFile, original: ByteArray, draft: ByteArray): PendingDraft {
        check(pending() == null) { "Attendi l'esito della bozza in coda." }
        require(draft.size <= MAX_BOARD_BYTES) { "La board modificata supera 4 MiB." }
        val payload = JSONObject()
            .put("id", UUID.randomUUID().toString().replace("-", ""))
            .put("workspace", workspace)
            .put("board", file.name)
            .put("base", fingerprint(original))
            .put("draft", Base64.encodeToString(draft, Base64.NO_WRAP))
            .toString().encodeToByteArray()
        require(payload.size <= MAX_REQUEST_BYTES) { "La richiesta supera il limite del prototipo." }
        val output = pendingFile.startWrite()
        try {
            output.write(payload)
            pendingFile.finishWrite(output)
        } catch (error: Exception) {
            pendingFile.failWrite(output)
            throw error
        }
        val saved = pending()
        check(saved != null && saved.payload.contentEquals(payload)) { "Impossibile verificare la bozza locale." }
        return saved
    }

    fun publish(tree: Uri, draft: PendingDraft) {
        val folder = directory(tree)
        val name = "draft-${draft.id}.json"
        val existing = folder.findFile(name)
        if (existing != null) {
            verify(existing.uri, draft.payload)
            return
        }
        val stageName = "draft-${draft.id}-pending.json"
        val stage = folder.findFile(stageName) ?: create(folder, "application/json", stageName)
        write(stage.uri, draft.payload)
        if (!stage.renameTo(name)) throw IOException("Il provider non ha pubblicato la bozza.")
        val published = folder.findFile(name) ?: throw IOException("Bozza pubblicata con un nome inatteso.")
        verify(published.uri, draft.payload)
    }

    fun result(tree: Uri, draft: PendingDraft): DraftResult? {
        val document = directory(tree).findFile("result-${draft.id}.json") ?: return null
        val decoded = JSONObject(read(document.uri, 4096).decodeToString())
        require(decoded.getString("workspace") == draft.workspace && decoded.getString("id") == draft.id &&
            decoded.getString("board") == draft.name && decoded.getString("request") == fingerprint(draft.payload)
        ) { "L'esito non corrisponde alla bozza locale." }
        return when (decoded.getString("status")) {
            "applied" -> DraftResult.APPLIED
            "conflict" -> DraftResult.CONFLICT
            else -> throw IOException("Esito non riconosciuto.")
        }
    }

    fun clearPending() = pendingFile.delete()

    fun saveCopy(tree: Uri, sourceName: String, bytes: ByteArray): String {
        require(bytes.size <= MAX_BOARD_BYTES) { "La copia supera 4 MiB." }
        val stem = sourceName.dropLast(3).take(60)
        val name = "$stem-bozza-${UUID.randomUUID().toString().take(8)}.md"
        val document = create(directory(tree), "text/markdown", name)
        write(document.uri, bytes)
        return name
    }

    fun hasPreviousRecovery(): Boolean = previousJournal.readIfPresent()?.use { true } ?: false

    fun exportPreviousRecovery(tree: Uri) {
        val previous = previousJournal.readIfPresent() ?: throw IOException("Nessuna bozza precedente.")
        DataInputStream(previous).use {
            val name = it.readUTF()
            val original = it.readBoardVersion()
            val draft = it.readBoardVersion()
            saveCopy(tree, "${name.dropLast(3)}-originale.md", original)
            saveCopy(tree, name, draft)
        }
        previousJournal.delete()
    }

    private fun directory(tree: Uri): DocumentFile =
        requireNotNull(DocumentFile.fromTreeUri(appContext, tree)) { "Cartella non disponibile." }

    private fun create(folder: DocumentFile, mime: String, name: String): DocumentFile {
        val document = folder.createFile(mime, name) ?: throw IOException("Impossibile creare $name.")
        if (document.name != name) throw IOException("Il provider ha assegnato un nome inatteso a $name.")
        return document
    }

    private fun read(uri: Uri, limit: Int): ByteArray =
        resolver.openInputStream(uri)?.use { it.readBounded(limit) }
            ?: throw IOException("Il file non è disponibile.")

    private fun write(uri: Uri, bytes: ByteArray) {
        val output = resolver.openOutputStream(uri, "rwt") ?: throw IOException("Il file non è scrivibile.")
        output.use { it.write(bytes) }
        verify(uri, bytes)
    }

    private fun verify(uri: Uri, bytes: ByteArray) {
        if (!read(uri, bytes.size).contentEquals(bytes)) throw IOException("I dati riletti non coincidono.")
    }
}

internal fun fingerprint(bytes: ByteArray): String = MessageDigest.getInstance("SHA-256")
    .digest(bytes).joinToString("") { "%02x".format(it.toInt() and 0xff) }

private fun AtomicFile.readIfPresent(): InputStream? = try {
    openRead()
} catch (error: java.io.FileNotFoundException) {
    if (baseFile.exists()) throw error
    null
}

private fun DataInputStream.readBoardVersion(): ByteArray {
    val size = readInt()
    require(size in 0..MAX_BOARD_BYTES) { "Copia di recupero non valida." }
    return ByteArray(size).also { readFully(it) }
}

private fun InputStream.readBounded(limit: Int): ByteArray {
    val output = java.io.ByteArrayOutputStream()
    val buffer = ByteArray(8192)
    while (true) {
        val count = read(buffer)
        if (count < 0) return output.toByteArray()
        if (output.size() + count > limit) throw IOException("Il file supera il limite previsto.")
        output.write(buffer, 0, count)
    }
}
