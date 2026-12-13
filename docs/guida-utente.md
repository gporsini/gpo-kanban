# Guida utente

## Aprire e salvare una board

Usa **File → Nuova board** (`Ctrl+N`) oppure **Apri** (`Ctrl+O`). Alla prima modifica di una nuova board scegli un percorso. Se chiudi il selettore, puoi continuare a lavorare e scegliere il percorso con **Salva con nome** (`Ctrl+Shift+S`). Una board già associata a un file salva automaticamente ogni modifica.

**Rinomina board** modifica il titolo nel Markdown. Per cambiare file, usa **Salva con nome**. Puoi tenere aperte più board e passare dall'una all'altra con le schede. Riaprendo un file già aperto si attiva la scheda corrispondente. **Chiudi scheda** (`Ctrl+W`) chiude quella corrente.

**File → Recenti** conserva tra gli avvii le board che hai aperto, a partire dalla più recente. Se un file è già aperto, selezionarlo attiva la sua scheda. Se lo hai spostato, aprilo dalla nuova posizione con **Apri**.

Su Fedora 0.6.0, **File → Apri…** riparte dalla cartella dell’ultima board aperta da quel comando.

## Gestire le attività

Premi **+ Aggiungi attività** nella colonna, digita il titolo e premi `Invio`. Il campo è pronto per il titolo successivo. Premi `Esc` per chiuderlo.

Copia un elenco di testo e premi **Incolla elenco** nella colonna desiderata. Ogni riga non vuota diventa una nuova attività in fondo alla colonna, nell’ordine dell’elenco. Un solo **Annulla** rimuove tutte le attività appena incollate e un solo **Ripristina** le reinserisce.

Fai doppio clic sul titolo per aprire la finestra di modifica. Puoi aggiungere una descrizione, scegliere un colore e inserire una voce di checklist per riga. Il prefisso `[x]` indica una voce completata. Puoi anche spuntare le voci direttamente dalla board. Il menu con i tre puntini apre i comandi **Modifica**, **Duplica** ed **Elimina**.

**Duplica** inserisce subito sotto l’originale una copia che conserva titolo, descrizione, colore, checklist con le spunte e scadenza. Puoi modificare la copia indipendentemente dall’originale.

In **Modifica attività**, usa **Imposta scadenza…** e scegli la data dal calendario. Puoi cambiarla oppure rimuoverla con **Cancella scadenza**. La data resta visibile sotto il titolo anche a riquadro compresso. In **To Do** e **In Progress**, le scadenze trascorse mostrano **Scaduta il**. In **Done** e in **Archivio** compare la data.

Il dialogo mostra il separatore Unicode U+2029 come `\u2029` all'interno di una riga. Per scrivere la sequenza letterale, usa `\\u2029`.

Trascina il titolo per cambiare l'ordine o la colonna. Rilascia quando la linea blu indica il punto di inserimento. Usa la freccia per comprimere il riquadro di una singola attività e il menu **Visualizza** per comprimere o espandere tutti i riquadri. **Annulla** e **Ripristina** agiscono sulla board attiva.

Da tastiera, usa `Tab` per raggiungere la lista delle schede, `↑` e `↓` per selezionare un’attività e `Invio` per aprirla. Con il focus sulla lista, `Ctrl+Maiusc+←` e `Ctrl+Maiusc+→` spostano l’attività in fondo alla colonna adiacente.

L'intestazione di ogni colonna mostra quante attività contiene, anche quando i riquadri sono compressi.

## Cercare e archiviare

Premi `Ctrl+F` per cercare nei titoli, nelle descrizioni e nelle checklist delle tre colonne della scheda attiva. I risultati indicano la colonna e mostrano i dettagli dell'attività selezionata. Puoi trovare anche le attività compresse.

In **Done**, apri il menu con i tre puntini e scegli **Archivia attività**. Dal menu **Archivio** puoi anche archiviare tutte le attività in **Done** insieme. Per consultarne una, scegli **Archivio → Apri archivio…**. Selezionala e premi **Ripristina in Done** per riportarla in fondo alla colonna. La cronologia della board registra ciascuna archiviazione e ciascun ripristino.

In **Info → Informazioni su GPO Kanban…** trovi la versione in esecuzione. La guida si apre da **Aiuto → Guida**.

## Recuperare una board

Quando il file associato viene modificato o eliminato all'esterno, compare un avviso e l'autosalvataggio si sospende. Scegli **Salva con nome** e indica un altro percorso per conservare la board corrente e riprendere l'autosalvataggio. Se vuoi usare la copia su disco, premi **Ricarica dal disco** e conferma l'eventuale scarto delle modifiche locali.

In caso di errore di scrittura, puoi riprovare o scegliere un altro percorso. Se una scheda contiene modifiche non salvate, alla chiusura puoi salvarle, scartarle o annullare la chiusura.

## Ricevere le bozze Android

### Fedora 0.7.0 in prova

Per la coppia già associata su deepviolet apri direttamente `Prova-NAS/Board/Prova.md`. Attendi la sincronizzazione dei due marcatori prima di aprire la board. Lascia attivi sul NAS Syncthing e il coordinatore. I PC possono essere spenti quando lavori da Android.

Dopo [l’adeguamento del servizio sul NAS](releases/0.7.0/prova-nas.md) crea per ogni nuova coppia una cartella sotto Kanban con due sottocartelle chiamate esattamente `Board` e `Scambio`. Lascia Scambio vuota e attendi la sincronizzazione. Lo stesso coordinatore rileva le nuove coppie mentre è in esecuzione. In **Strumenti → Inizializza cartelle del coordinatore…** scegli prima **Board** e poi **Scambio** nella stessa cartella. Tieni aperta l’app fino alla conferma. Se entro tre minuti manca l’esito, controlla il servizio, le due repliche e gli orologi. Ripeti la richiesta dopo la sincronizzazione. Non cancellare i marcatori.

Su una replica le modifiche sono salvate sul PC e inviate come bozze. Attendi **Bozza applicata dal NAS**. Se chiudi la scheda prima della conferma, riapri lo stesso file per riprendere la verifica e inoltrare eventuali modifiche successive. In conflitto conserva la versione locale con **Salva con nome…** fuori dalla cartella Board. **Ricarica dal disco** rinuncia alla versione locale dopo conferma. Una richiesta già inoltrata può ancora essere elaborata. Le board locali mantengono il salvataggio diretto.

Su Android, **Menu → Salva bozza** mette in coda per il NAS le modifiche, comprese le eliminazioni confermate. **Aggiorna esito** verifica la risposta. Quando il file aggiornato è arrivato sul telefono, l’app mostra **Il NAS ha applicato la bozza di Prova.md.** con il nome della board. Vedi la [guida Android](../android/README.md) per i comandi e il recupero delle bozze.

### Versioni precedenti

Su Fedora 0.5.0, apri **Strumenti → Avvia Coordinatore** e scegli la cartella **Board** già associata a **Scambio**. GPO Kanban ritrova la cartella **Scambio** dall’associazione locale e ricorda l’ultima cartella **Board** selezionata. Su Fedora 0.6.0 puoi associare nuove cartelle da **Strumenti → Inizializza cartelle del coordinatore…**. Scegli prima **Board** e poi **Scambio**. Per impostare Syncthing segui la [configurazione per il coordinatore locale](../android/README.md#cartelle-per-la-prova-con-il-coordinatore-locale).

La barra in basso mostra l’esito di avvio e arresto. **Strumenti → Ferma Coordinatore** e la chiusura dell’app arrestano il coordinatore avviato da quella finestra. Per continuare a ricevere bozze da Android, tieni Fedora acceso, Syncthing in esecuzione e GPO Kanban aperto. Puoi minimizzare la finestra o chiudere la singola scheda della board.

Se hai già avviato il coordinatore dal terminale, fermalo dal terminale prima di passare al menu. Le bozze in attesa vengono elaborate quando il coordinatore riparte e può accedere alle cartelle.
