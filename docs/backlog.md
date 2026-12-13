# Backlog — GPO Kanban

Le CR-015 e CR-016 sono incluse in [Fedora 0.6.0](https://github.com/gporsini/gpo-kanban/releases/tag/v0.6.0). Le CR-014, CR-017 e CR-018 sono incluse in [Android 0.2.0](https://github.com/gporsini/gpo-kanban/releases/tag/android-v0.2.0).

Aggiornato il 13 dicembre 2026. CR-027–031 rilasciate in [Android 0.4.0](https://github.com/gporsini/gpo-kanban/releases/tag/android-v0.4.0) in DEC-078. Accettate in L4 in DEC-077 sulla candidata `7d94fad8bcce5fe230c4a480c991a263a8a57212`. Prove sul NAS reale saltate in DEC-076. [Rapporto di collaudo](releases/android/0.4.0/collaudo.md)

La [seconda revisione indipendente di Android 0.4.0](releases/android/0.4.0/collaudo.md#seconda-revisione-indipendente-del-13-dicembre-2026) ha chiuso i tre rilievi sulla checklist vuota (CR-031), sul recupero prima dell’accodamento (CR-027) e sulla prova del conflitto (CR-029).

Le CR-019–022 sono incluse nella release [Android 0.3.0](https://github.com/gporsini/gpo-kanban/releases/tag/android-v0.3.0), con piano approvato in [DEC-066](registro-decisioni.md#dec-066--approvazione-del-piano-android-030) e avvio autorizzato in [DEC-067](registro-decisioni.md#dec-067--avvio-di-android-030). Candidata `7e1acf0520086a9a792b8b4accc4f104ff490fde` sul ramo `release/android-0.3`. [Accettazione L4, DEC-070](registro-decisioni.md#dec-070--accettazione-funzionale-di-android-030).

Le CR da CR-001 a CR-004 derivano dallo scouting di applicazioni Kanban per Linux. L'approvazione è registrata in [DEC-006](registro-decisioni.md#dec-006--esiti-dello-scouting-linux). Il perimetro iniziale del prodotto è descritto nei [requisiti](requisiti.md). Le CR-003, CR-005 e CR-006 sono incluse nella 0.2.0 pubblicata e sono state accettate in L4 sulla candidata `d34734b1f28379a8b145171dcdf820c0a823041e`. [Rapporto di collaudo](releases/0.2.0/collaudo.md#accettazione-funzionale-l4)

Le CR-010 e CR-011 sono incluse nella [0.3.1 pubblicata](https://github.com/gporsini/gpo-kanban/releases/tag/v0.3.1). [Collaudo e accettazione L4](releases/0.3.1/collaudo.md#accettazione-funzionale-l4)

Le CR-002, CR-008 e CR-009 sono incluse nella [0.3.0 pubblicata](https://github.com/gporsini/gpo-kanban/releases/tag/v0.3.0). [Accettazione L4](releases/0.3.0/collaudo.md#accettazione-funzionale-l4)

Le CR-004 e CR-012 sono state accettate in L4 sulla candidata 0.4.0 il 7 dicembre 2026. [Accettazione L4](releases/0.4.0/collaudo.md#accettazione-funzionale-l4)

| CR | Titolo | Priorità | Stato | Release | Dipendenze |
|---|---|---|---|---|---|
| CR-001 | Inserimento rapido nella colonna | Prima release | RILASCIATA | 0.1.0 | Creazione di un'attività, REQ-007 |
| CR-002 | Apertura e spostamento da tastiera | Piano approvato | RILASCIATA | [0.3.0](releases/0.3.0/piano.md) | Spostamento tra colonne, REQ-004 |
| CR-003 | Conteggio delle attività per colonna | Piano approvato | RILASCIATA | [0.2.0](releases/0.2.0/piano.md) | Colonne fisse, REQ-002 |
| CR-004 | Incolla elenco come attività | Piano approvato | RILASCIATA | [0.4.0](releases/0.4.0/piano.md) | CR-001 e Annulla, REQ-010 |
| CR-005 | Menu Info | Piano approvato | RILASCIATA | [0.2.0](releases/0.2.0/piano.md) | Versione applicativa |
| CR-006 | Uniformare l’installazione utente su Fedora | Piano approvato | RILASCIATA | [0.2.0](releases/0.2.0/piano.md) | Nessuna |
| CR-007 | App Android per GPO Kanban | Piano approvato | RILASCIATA | [Android 0.1.0](releases/android/0.1.0/piano.md) | [Formato Markdown delle board](formato-markdown.md) |
| CR-008 | Data di scadenza per attività | Piano approvato | RILASCIATA | [0.3.0](releases/0.3.0/piano.md) | Modifica attività (REQ-007), compressione (REQ-008), archivio (REQ-011) e [formato Markdown delle board](formato-markdown.md) |
| CR-009 | Recenti nel menu File | Piano approvato | RILASCIATA | [0.3.0](releases/0.3.0/piano.md) | Apertura delle board (REQ-009), elenco dei file recenti (REQ-013) |
| CR-010 | Ripristinare lo sfondo bianco della board | Piano approvato | RILASCIATA | [0.3.1](releases/0.3.1/piano.md) | Vista della board (REQ-002) |
| CR-011 | Verificare la fluidità del trascinamento | Prima verifica della 0.3.1 | RILASCIATA | [0.3.1](releases/0.3.1/piano.md), correzione se riproducibile | Trascinamento e indicatore di inserimento (REQ-004) |
| CR-012 | Duplicare una scheda | Piano approvato | RILASCIATA | [0.4.0](releases/0.4.0/piano.md) | Menu contestuale (REQ-007), Annulla/Ripristina (REQ-010), scadenze (CR-008) |
| CR-013 | Controllo del coordinatore da Fedora | Piano approvato | RILASCIATA | [0.5.0](releases/0.5.0/piano.md) | Coordinatore di salvataggio Android–Fedora (CR-007) |
| CR-014 | Icona Android uguale a Fedora | Piano approvato | RILASCIATA | [Android 0.2.0](releases/android/0.2.0/piano.md) | App Android (CR-007), icona Fedora |
| CR-015 | Fedora — Ricordare l’ultima cartella di apertura | Piano approvato | RILASCIATA | [0.6.0](releases/0.6.0/piano.md) | Apertura delle board (REQ-009) |
| CR-016 | Fedora — Inizializzare le cartelle del coordinatore | Piano approvato | RILASCIATA | [0.6.0](releases/0.6.0/piano.md) | Coordinatore (CR-007), menu Strumenti (CR-013) |
| CR-017 | Android — Menu e stato della sincronizzazione | Piano approvato | RILASCIATA | [Android 0.2.0](releases/android/0.2.0/piano.md) | App Android (CR-007) |
| CR-018 | Android — Colore delle attività e gestione delle sottoattività | Piano approvato | RILASCIATA | [Android 0.2.0](releases/android/0.2.0/piano.md) | App Android (CR-007), [formato Markdown](formato-markdown.md) |
| CR-019 | Android — Semplificare il menu | Piano approvato | RILASCIATA | [Android 0.3.0](releases/android/0.3.0/piano.md) | Menu Android (CR-017) |
| CR-020 | Android — Informazioni e licenza GPL v3 | Piano approvato | RILASCIATA | [Android 0.3.0](releases/android/0.3.0/piano.md) | Menu Android (CR-017) |
| CR-021 | Android — Colore su tutta la scheda | Piano approvato | RILASCIATA | [Android 0.3.0](releases/android/0.3.0/piano.md) | Colore delle attività Android (CR-018) |
| CR-022 | Android — Riordinare le schede nella stessa colonna | Piano approvato | RILASCIATA | [Android 0.3.0](releases/android/0.3.0/piano.md) | Spostamento attività Android (CR-007), [formato Markdown](formato-markdown.md) |
| CR-023 | NAS — Eseguire il coordinatore automaticamente su deepviolet | Prima della CR-024 | RILASCIATA | 0.7.0 | Coordinatore (CR-007), Syncthing e Container Manager |
| CR-024 | Fedora — Salvare da più PC tramite il coordinatore sul NAS | Dopo la CR-023 | RILASCIATA | 0.7.0 | CR-023, salvataggio delle board Fedora e protocollo delle bozze |
| CR-025 | Fedora — Adeguare il menu Strumenti al coordinatore sul NAS | Dopo la CR-023 | RILASCIATA | 0.7.0 | CR-023 e inizializzazione delle cartelle (CR-016) |
| CR-026 | NAS — Gestire più coppie Board e Scambio con un solo coordinatore | Dopo CR-025 | RILASCIATA | 0.7.0 | CR-023, CR-024, CR-025 e Syncthing |
| CR-027 | Android e coordinatore — Indicare il NAS come destinatario delle bozze | Media | RILASCIATA | [Android 0.4.0](releases/android/0.4.0/piano.md) | CR-019 e CR-023 |
| CR-028 | Android — Rendere più evidenti le frecce di spostamento | Alta | RILASCIATA | [Android 0.4.0](releases/android/0.4.0/piano.md) | Riordino nella colonna (CR-022) e spostamento tra colonne (CR-030) |
| CR-029 | Android — Eliminare un’attività | Alta | RILASCIATA | [Android 0.4.0](releases/android/0.4.0/piano.md) | Gestione delle attività Android (CR-007) |
| CR-030 | Android — Spostare le attività con frecce tra colonne | Alta | RILASCIATA | [Android 0.4.0](releases/android/0.4.0/piano.md) | Spostamento tra colonne Android (CR-007); distinto dal riordino nella stessa colonna (CR-022) |
| CR-031 | Android — Comprimere ed espandere le sottoattività | Media | RILASCIATA | [Android 0.4.0](releases/android/0.4.0/piano.md) | Checklist Android (CR-018) |

## CR-001 — Inserimento rapido nella colonna

Inclusa nella [release pubblicata 0.1.0](https://github.com/gporsini/gpo-kanban/releases/tag/v0.1.0).

Accettata con la 0.1.0 in L4 sullo SHA `5c6caedf74776a77610d21b066c73fae3f4c7dc8`. [Rapporto di collaudo](releases/0.1.0/collaudo.md#accettazione-funzionale-l4)

Pianificazione approvata con il [piano 0.1.0](releases/0.1.0/piano.md). Implementata sulla candidata locale `release/0.1`. Le verifiche di inserimento consecutivo sono passate. La [revisione indipendente](releases/0.1.0/collaudo.md#revisione-indipendente-del-3-dicembre-2026) ha rilevato un errore con il titolo incollato su più righe. La correzione è verificata sulla [candidata aggiornata](releases/0.1.0/collaudo.md#verifica-delle-correzioni).

Per annotare più attività di seguito, ogni colonna offre `+ Aggiungi attività`. Il comando apre un campo per il titolo nella colonna. `Invio` crea l'attività e lascia il campo pronto per la successiva. `Esc` chiude il campo. La finestra di modifica consente di aggiungere descrizione, colore e checklist.

Verifica prevista: inserire due titoli consecutivi nella stessa colonna usando `Invio`, poi chiudere il campo con `Esc`. Nella colonna devono comparire le due attività create.

## CR-002 — Apertura e spostamento da tastiera

Con una scheda selezionata e il focus visibile, `Invio` apre la finestra di modifica. `Ctrl+Maiusc+←` e `Ctrl+Maiusc+→` spostano l'attività in fondo alla colonna adiacente, usando la stessa operazione dello spostamento grafico.

Verifica prevista: selezionare una scheda con la tastiera, aprirla e spostarla in entrambe le direzioni. Ai bordi della board, la scorciatoia verso l'esterno lascia l'attività nella colonna corrente.

## CR-003 — Conteggio delle attività per colonna

L'intestazione di ogni colonna mostra il numero delle attività che contiene, per esempio `In Progress (4)`. Il valore è ricavato dalle attività presenti.

Verifica prevista: spostare un'attività e controllare che si aggiornino i conteggi delle due colonne interessate. Comprimere tutti i riquadri e verificare che i conteggi restino visibili.

## CR-004 — Incolla elenco come attività

Un comando esplicito incolla un elenco di testo nella colonna scelta. Ogni riga non vuota diventa il titolo di un'attività, nell'ordine di origine. L'operazione si annulla in un solo passaggio.

Verifica prevista: incollare un elenco con tre titoli e una riga vuota. Devono comparire tre attività nella colonna scelta. Un solo Annulla deve rimuoverle tutte.

## CR-005 — Menu Info

Aggiungere il menu **Info** alla barra dei menu, dopo **Aiuto**, come in GPO MD Editor e GPO Web Editor. La voce **Informazioni su GPO Kanban…** apre una finestra con il nome dell’applicazione e la versione in esecuzione, ricavata dalla versione dichiarata dall’app. La guida rimane accessibile dal menu **Aiuto**.

Verifica prevista. Aprire **Info → Informazioni su GPO Kanban…** e controllare che il nome e la versione visualizzati corrispondano all’app avviata. Aprire la guida da **Aiuto**.

## CR-006 — Uniformare l’installazione utente su Fedora

**Stato** — Rilasciata nella [0.2.0](releases/0.2.0/piano.md) con [DEC-014](registro-decisioni.md#dec-014--inclusione-della-cr-006-nella-020).

Documentare e rendere ripetibile l’installazione per utente in `${XDG_DATA_HOME:-$HOME/.local/share}/gpo-software/gpo-kanban/`, con lanciatore GNOME in `${XDG_DATA_HOME:-$HOME/.local/share}/applications/`. Prima di migrare installazioni esistenti, verificare come sono state effettuate. Conservare le board, le preferenze e le copie precedenti.

**Criteri di accettazione** — Verificare su Fedora GNOME una prima installazione e un aggiornamento. Il menu presenta una sola voce ordinaria e avvia la versione installata. Verificare l’avvio dal menu GNOME indipendentemente dal clone e l’apertura di una board dalla posizione originale.

## CR-007 — App Android per GPO Kanban

Pianificata per [Android 0.1.0](releases/android/0.1.0/piano.md), con un prototipo di fattibilità come prima tappa. Il piano è approvato in [DEC-034](registro-decisioni.md#dec-034--approvazione-del-piano-android-010). L'avvio della tappa 1 è autorizzato in [DEC-035](registro-decisioni.md#dec-035--avvio-del-prototipo-android). Il salvataggio coordinato via Fedora è approvato in [DEC-036](registro-decisioni.md#dec-036--salvataggio-coordinato-per-il-prototipo-android). Prototipo accettato in [DEC-037](registro-decisioni.md#dec-037--accettazione-funzionale-del-prototipo-android). La tappa 2 è stata avviata in [DEC-039](registro-decisioni.md#dec-039--avvio-della-tappa-2-android) e accettata in L4 per l’APK con codice versione 4 in [DEC-040](registro-decisioni.md#dec-040--accettazione-funzionale-della-tappa-2-android). Pubblicazione verificata l’11 dicembre 2026. [GitHub Release](https://github.com/gporsini/gpo-kanban/releases/tag/android-v0.1.0)

Sviluppare un’app Android per consultare e aggiornare le board in mobilità, anche offline. L’utente apre il file `.md` dalla cartella scelta sul telefono e salva le modifiche direttamente nello stesso file. Android e Fedora condividono il [formato Markdown delle board](formato-markdown.md). La sincronizzazione della cartella tra dispositivi è gestita separatamente nel progetto GPO Sync.

**Criteri di accettazione**

- Aprire su Android, in modalità aereo, una board creata su Fedora. Creare un’attività, spostarla da **To Do** a **In Progress** e spuntare una voce della checklist. Chiudere e riaprire il file sul telefono e ritrovare le modifiche.
- Riaprire su Fedora il file salvato da Android. Verificare colonna, ordine delle attività e spunte, oltre alla conservazione di descrizioni, colori ed eventuale archivio.
- Con modifiche locali in corso, modificare esternamente il file aperto sul telefono. Verificare che l’app sospenda l’autosalvataggio e proponga **Salva con nome**, permettendo di conservare entrambe le versioni.

## CR-008 — Data di scadenza per attività

Aggiungere in **Modifica attività**, subito dopo **Titolo**, un campo facoltativo **Scadenza** con calendario e un comando per cancellare la data. Mostrare la scadenza su una riga subito sotto il titolo e prima della descrizione, anche quando il riquadro è compresso. Le attività senza scadenza mantengono l’aspetto attuale.

In **To Do** e **In Progress**, mostrare **Scade il 12 dicembre** per una scadenza odierna o futura e **Scaduta il 12 dicembre** per una data già trascorsa. In **Done** e nella finestra **Archivio**, mostrare la data senza indicazione di ritardo. Il testo rende lo stato leggibile con i colori personalizzati delle schede.

Salvare la data nel file della board in formato `AAAA-MM-GG`, con il commento `<!-- gpo-due: 2026-12-12 -->` nel blocco dei metadati subito sotto il titolo, accanto all’eventuale colore. Le board esistenti si aprono con le scadenze vuote per le attività prive del metadato.

**Criteri di accettazione**

- Aprire una board esistente. Impostare, modificare e cancellare una scadenza. Dopo il salvataggio e la riapertura, verificare sia la persistenza della data sia l’assenza del metadato quando la scadenza è stata rimossa.
- Verificare scadenze passate, odierne e future in **To Do** e **In Progress**, con riquadri espansi e compressi e almeno un colore personalizzato. Una scheda senza scadenza non aggiunge una riga vuota.
- Spostare una scheda scaduta in **Done**, archiviarla e ripristinarla. Verificare che la data si conservi in tutti i passaggi e che in **Done** e in **Archivio** compaia senza indicazione di ritardo.

## CR-009 — Recenti nel menu File

Aggiungere **File → Recenti** subito dopo **Apri** per riaprire rapidamente le board già usate. Elencare le board aperte con successo, dalla più recente alla meno recente, senza duplicati. Conservare l’elenco tra gli avvii dell’applicazione. Se la board selezionata è già aperta, attivare la scheda esistente. Se il file non è più disponibile, avvisare l’utente.

**Criteri di accettazione**

- Aprire due board, riaprire la prima e riavviare l’applicazione. Verificare che entrambe compaiano una sola volta in **File → Recenti** e che la prima sia in cima.
- Selezionare una board dall’elenco e verificarne l’apertura. Selezionarla di nuovo e verificare che si attivi la scheda già aperta.
- Spostare un file presente nell’elenco e selezionarlo. Verificare che l’app segnali il file mancante e resti utilizzabile.

## CR-010 — Ripristinare lo sfondo bianco della board

Ripristinare il bianco nell’area delle tre colonne dietro le schede. Verificare su Fedora GNOME che lo sfondo sia bianco sia in una board vuota sia in una popolata, che i testi restino leggibili e che le schede mantengano il colore scelto dall’utente.

## CR-011 — Verificare la fluidità del trascinamento

Il Product Owner segnala un rallentamento del trascinamento nella 0.3.0. Riprodurre il comportamento con il mouse su Fedora GNOME/Wayland, confrontando 0.2.0 e 0.3.0 con la stessa board e lo stesso ambiente. Verificare separatamente il trascinamento e il rilascio, sia per il riordino nella stessa colonna sia per lo spostamento tra colonne. Documentare le condizioni di riproduzione e correggere il rallentamento se confermato.

**Criteri di accettazione**

- Ripetere le prove su una board con poche attività e su una popolata. Se il rallentamento è riprodotto, verificare sulla candidata che l’indicatore blu segua il puntatore durante il trascinamento senza il ritardo osservato e che il rilascio posizioni la scheda nel punto indicato.
- Registrare versioni, ambiente ed esito del confronto, anche se il rallentamento non si riproduce.

## CR-012 — Duplicare una scheda

Il comando **Duplica** nel menu contestuale crea una copia indipendente subito sotto l’originale, nella stessa colonna. La copia conserva titolo, descrizione, colore, checklist con le spunte e scadenza. L’operazione si annulla in un solo passaggio.

Verificare che la copia conservi tutti i campi, che si possa modificare senza alterare l’originale e che Annulla/Ripristina e la riapertura della board conservino il risultato atteso. [Piano 0.4.0](releases/0.4.0/piano.md)

## CR-013 — Controllo del coordinatore da Fedora

Aggiungere all’app Fedora il menu **Strumenti** con le voci **Avvia Coordinatore** e **Ferma Coordinatore** per controllare il coordinatore di salvataggio Android–Fedora dall’app. [DEC-038](registro-decisioni.md#dec-038--approvazione-delle-cr-013-e-cr-014)

Approvata per Fedora 0.5.0 e avviata l’11 dicembre 2026. [Piano](releases/0.5.0/piano.md) · [DEC-042](registro-decisioni.md#dec-042--approvazione-e-avvio-della-050)

Il Product Owner ha espresso l’accettazione L4 per il pacchetto `0.5.0-f382bce8e8776c95` e ha confermato il superamento della prova con il telefono. Candidata consolidata nel ramo locale `release/0.5`, commit `612f3ace33c0bd425bb91d7bf29fb25bdc089fa8`. [DEC-043](registro-decisioni.md#dec-043--accettazione-funzionale-della-050)

Inclusa nella [release Fedora 0.5.0](https://github.com/gporsini/gpo-kanban/releases/tag/v0.5.0), verificata l’11 dicembre 2026.

Verificare che **Avvia Coordinatore** metta in esecuzione il coordinatore e che **Ferma Coordinatore** lo arresti. L’app segnala l’esito di entrambe le operazioni, anche quando il comando fallisce.

## CR-014 — Icona Android uguale a Fedora

Usare nel launcher Android la stessa icona di GPO Kanban per Fedora, adattandola ai formati richiesti da Android per mantenere l’identità visiva dell’app. [DEC-038](registro-decisioni.md#dec-038--approvazione-delle-cr-013-e-cr-014)

Verificare sul telefono che il launcher mostri l’icona di GPO Kanban con lo stesso disegno e gli stessi colori dell’icona Fedora.

## CR-015 — Fedora — Ricordare l’ultima cartella di apertura

**File → Apri…** riparte dalla cartella dell’ultima board aperta con successo tramite il comando, anche dopo aver riavviato GPO Kanban. Al primo uso o se la cartella è divenuta indisponibile, il selettore usa la posizione predefinita. L’annullamento del dialogo e un’apertura fallita conservano la preferenza precedente.

Verificare aprendo board da due cartelle diverse, riavviando l’app e riaprendo il dialogo. Ripetere dopo avere annullato una selezione in una terza cartella e dopo avere reso indisponibile l’ultima cartella memorizzata.

## CR-016 — Fedora — Inizializzare le cartelle del coordinatore

Aggiungere **Strumenti → Inizializza cartelle del coordinatore…**. Il comando fa scegliere due cartelle esistenti, **Board** e **Scambio**, e riusa i controlli dell’attuale `--init`. Mostra le due cartelle e l’esito dell’associazione. Completata l’inizializzazione, **Avvia Coordinatore** propone la cartella Board appena associata. In caso di avvio su cartella non associata, il messaggio indica la voce di menu da usare.

Verificare inizializzazione e successivo avvio dal menu senza terminale. Ripetere con la stessa coppia e verificare che mantenga l’associazione. Provare due cartelle coincidenti, annidate o già associate a spazi diversi e verificare che l’app segnali il problema preservando le associazioni esistenti. Annullare la scelta e verificare che l’operazione termini senza scritture.

## CR-017 — Android — Menu e stato della sincronizzazione

Organizzare i comandi in una barra superiore con menu mobile. In **File** inserire **Apri…**, per scegliere una board dalla cartella configurata, e **Salva bozza per Fedora**, che mette in coda la bozza. Aggiungere **Salva bozza con nome…** nei casi in cui è disponibile l’esportazione di recupero. In **Strumenti → Configurazione…** raccogliere le scelte delle cartelle **Board** e **Scambio**, con indicazione delle cartelle correnti e dei permessi mancanti. Rendere **Guida** e **Info** raggiungibili dal menu. La guida descrive configurazione, uso offline e recupero dei conflitti. Info mostra la versione installata.

Collocare **Aggiorna esito** in un pulsante nella schermata principale, con il messaggio di stato subito sotto. Distinguere bozza in attesa, applicata, in conflitto ed errore. Nell’elenco **File → Apri…** aggiornare la lista delle board disponibili. Usare componenti mobile coerenti per menu, schede e selezione delle colonne. Mantenere visibili il titolo della board e la colonna attiva durante l’uso.

Verificare su telefono apertura, configurazione, accodamento offline, aggiornamento dello stato e accesso al recupero in caso di conflitto. Verificare che Guida e Info si aprano senza una board caricata e che navigazione e rotazione preservino la bozza.

## CR-018 — Android — Colore delle attività e gestione delle sottoattività

In creazione e modifica dell’attività, consentire di scegliere o rimuovere il colore già previsto dal formato Markdown. Mostrare il colore sulla scheda e mantenere leggibili titolo e controlli. Nello stesso editor, consentire di aggiungere, rinominare e rimuovere le sottoattività della checklist a un livello. Conservare le spunte delle voci esistenti e la possibilità di spuntarle direttamente dalla board.

Verificare la creazione, modifica e rimozione di colori e voci di checklist su una board aperta da Android. Salvare la bozza, riaprire la board sincronizzata su Fedora e controllare colore, testi e spunte. Ripetere partendo da una board Fedora con un colore personalizzato e voci già spuntate, verificando che le modifiche a un campo preservino gli altri.

## CR-019 — Android — Semplificare il menu

Mostrare un elenco piatto nell’ordine **Apri…**, **Salva bozza**, **Abbandona modifiche e rileggi…**, **Configurazione…**, **Guida**, **Info**. Nei flussi di recupero, **Salva bozza con nome…** prende il posto di **Salva bozza**. Mostrare **Abbandona modifiche e rileggi…** quando sono presenti modifiche locali che si possono scartare. Mantenere i percorsi di recupero esistenti accessibili nel contesto pertinente. **Aggiorna esito** resta un pulsante nella schermata della board.

Verificare il menu con una board appena aperta, con modifiche locali e con una bozza in conflitto. Controllare che salvataggio, recupero e rilettura restino utilizzabili e che il menu mostri soltanto le voci previste per lo stato corrente.

## CR-020 — Android — Informazioni e licenza GPL v3

Completare **Info** nello stile delle applicazioni GPO Software. Mostrare il nome **GPO Kanban**, la versione in esecuzione, il riferimento a **GPO Software**, il credito **GPO**, le tecnologie **Kotlin e Jetpack Compose** e la **GNU General Public License, versione 3 (GPL-3.0-only)**. Rendere consultabile il testo della licenza anche offline e includerlo nella distribuzione Android con gli avvisi applicabili alle dipendenze distribuite. Usare **GPO** come credito pubblico nella schermata.

Verificare in modalità aereo il contenuto di **Info**, la corrispondenza della versione all’APK installato e l’accesso al testo di licenza. Controllare che il credito nella schermata sia **GPO** e che il pacchetto includa la licenza e gli avvisi previsti.

## CR-021 — Android — Colore su tutta la scheda

Usare il colore scelto come sfondo di tutta la scheda, compresa l’area di descrizione, checklist e comandi. Adattare il colore di testi, icone e controlli perché restino leggibili su sfondi chiari e scuri. In assenza di un colore personalizzato, usare lo sfondo predefinito.

Verificare una scheda con uno sfondo chiaro e una con uno scuro, entrambe con descrizione e checklist. Controllare l’estensione dello sfondo, la leggibilità dei comandi e il ritorno allo sfondo predefinito dopo la rimozione del colore.

## CR-022 — Android — Riordinare le schede nella stessa colonna

Prima di **Sposta in…** mostrare due pulsanti con freccia **↑** e **↓**. Ogni pressione sposta la scheda di una posizione nella colonna corrente. Disabilitare la freccia verso l’alto sulla prima scheda e quella verso il basso sull’ultima. Dare ai due pulsanti etichette accessibili e salvare l’ordine nella bozza Markdown attraverso il flusso esistente.

Verificare lo spostamento nei due versi, i limiti della colonna e il caso con una sola scheda. Salvare e riaprire la board su Android e su Fedora. Controllare l’ordine e la conservazione di descrizioni, colori, scadenze, checklist e spunte.

## CR-023 — NAS — Eseguire il coordinatore automaticamente su deepviolet

Provare su **deepviolet** (Synology DS220+) l’esecuzione del coordinatore in Container Manager con una board di prova e cartelle **Board** e **Scambio** dedicate. Configurare l’avvio automatico dopo l’accensione o il riavvio del NAS. Conservare associazione, stato del coordinatore e ricevute su storage persistente. Il NAS è l’unico dispositivo autorizzato ad aggiornare la board ufficiale della prova. Syncthing trasferisce bozze, esiti e repliche secondo il flusso esistente.

Verificare che, con **deeporange** spento e il NAS acceso, una bozza del telefono venga applicata e che Android riceva l’esito e la board aggiornata. Ripetere dopo un riavvio del NAS per confermare l’avvio senza intervento manuale e la conservazione dello stato. Verificare anche la consegna di una bozza accodata mentre il NAS era indisponibile. Documentare la configurazione e gli esiti prima del passaggio alle board di uso quotidiano.

## CR-024 — Fedora — Salvare da più PC tramite il coordinatore sul NAS

Permettere a **deeporange** e **deepbrown** di modificare la stessa board gestita da **deepviolet**. Sulle board coordinate, il flusso di salvataggio di GPO Kanban Fedora conserva le modifiche localmente e le accoda al NAS come bozze basate sulla versione letta. Il NAS applica le bozze e restituisce l’esito. Fedora mostra lo stato in attesa, applicato o in conflitto e consente di conservare separatamente una bozza divergente. Le board locali fuori dal coordinamento mantengono il proprio flusso di salvataggio.

Verificare con due repliche Fedora simulate il salvataggio alternato (DEC-058). Su deeporange verificare il ritorno delle modifiche sul telefono. Ripetere con il NAS indisponibile e controllare il recupero della bozza dopo il riavvio dell’app e il successivo recapito. Partendo dalla stessa versione, produrre due modifiche divergenti sulle repliche simulate. Verificare che il coordinatore applichi la prima bozza elaborata e che la seconda resti recuperabile senza sovrascrivere la board già aggiornata.

## CR-025 — Fedora — Adeguare il menu Strumenti al coordinatore sul NAS

Dopo il collaudo del coordinatore automatico su **deepviolet**, rimuovere **Avvia Coordinatore** e **Ferma Coordinatore** dal menu **Strumenti** di Fedora. Mantenere **Inizializza cartelle del coordinatore…** e adattare il comando affinché Fedora avvii la richiesta e **deepviolet** verifichi e registri la coppia **Board** e **Scambio** con i percorsi e lo stato del NAS. Mostrare su Fedora l’esito dell’operazione.

Verificare che dal menu Fedora si possa inizializzare una coppia di cartelle di prova gestita da deepviolet, che il coordinatore sul NAS usi l’associazione e che le voci di avvio e arresto siano assenti. Ripetere la richiesta con il NAS indisponibile e verificare che Fedora segnali la mancata inizializzazione e che le associazioni esistenti siano preservate.

## CR-026 — NAS — Gestire più coppie Board e Scambio con un solo coordinatore

Dopo un unico adeguamento del servizio su deepviolet, consentire a Fedora di inizializzare più coppie di cartelle sorelle Board e Scambio sotto Kanban tramite **Strumenti → Inizializza cartelle del coordinatore…**. Nessun nuovo container, montaggio o riavvio per ciascuna coppia. Associare solo su richiesta esplicita, lasciando intatte le altre cartelle e le board locali. Mantenere stato privato e ricevute separati per associazione, preservando Prova-NAS, gli identificativi e le bozze pendenti. Evitare due coordinatori attivi sulla stessa coppia.

Verificare due coppie con board omonime, inizializzate da deeporange mentre il servizio resta attivo. Controllare isolamento di modifiche, conflitti ed esiti e recupero dopo il riavvio del NAS. Ripetere una richiesta senza duplicare l’associazione. Rifiutare coppie incrociate, percorsi esterni alla radice e collegamenti simbolici che la oltrepassano. Con una coppia indisponibile, l’altra deve continuare a funzionare. Verificare su copia la transizione dal prototipo prima di intervenire sul NAS.


## CR-028 — Android — Rendere più evidenti le frecce di spostamento

Rendere più evidenti e facilmente azionabili sul telefono sia le frecce verticali ↑/↓ per riordinare le schede nella stessa colonna, già previste dalla CR-022, sia le frecce orizzontali per spostarle tra colonne, previste dalla CR-030. Usare per entrambi i gruppi lo stesso spessore visivo e un’evidenza coerente, con dimensione, contrasto e area di tocco adeguati. Mantenere etichette accessibili e indicare chiaramente i comandi disabilitati ai limiti della board.

Verificare su schermo di telefono che frecce verticali e orizzontali abbiano lo stesso spessore percepito e risultino chiaramente riconoscibili e azionabili, con tema chiaro e scuro se supportati. Controllare che i comandi non disponibili ai limiti della board restino chiaramente disabilitati e che le funzioni di riordino nella colonna e di spostamento tra colonne continuino a operare correttamente.

## CR-029 — Android — Eliminare un’attività

Aggiungere all’app Android un comando per eliminare l’attività selezionata. Prima dell’eliminazione chiedere conferma, indicando l’attività interessata; annullando la conferma la scheda e i suoi dati devono rimanere invariati. L’eliminazione confermata deve essere registrata tramite il flusso di bozza Android già esistente.

Verificare eliminazione e annullamento della conferma su una scheda con descrizione, colore, scadenza e checklist. Controllare che l’attività eliminata non ricompaia dopo salvataggio e riapertura della board su Android e Fedora e che le altre schede restino intatte. Verificare anche la gestione di una modifica esterna o di un conflitto secondo il flusso esistente.

## CR-030 — Android — Spostare le attività con frecce tra colonne

Sostituire il comando testuale **Sposta in…** con comandi a freccia orizzontali tra le colonne. Nella colonna **To Do** mostrare solo la freccia verso destra; in **In Progress** mostrare frecce verso sinistra e verso destra; in **Done** mostrare solo la freccia verso sinistra. Le frecce spostano la scheda alla colonna adiacente. Questa funzione riguarda il passaggio tra colonne e resta distinta dal riordino ↑/↓ nella stessa colonna previsto dalla CR-022.

Verificare i comandi e i risultati in tutte e tre le colonne, inclusi i limiti della board e una board con una sola attività. Dopo ogni spostamento controllare colonna e posizione secondo il comportamento previsto, quindi salvare la bozza e verificare su Fedora l’ordine e la conservazione di descrizione, colore, scadenza, checklist e spunte. Controllare che **Sposta in…** non sia più presente.

## CR-031 — Android — Comprimere ed espandere le sottoattività

Consentire di comprimere ed espandere la checklist di una singola attività direttamente dalla board. Lo stato compresso deve nascondere le righe della checklist senza modificare testi o spunte; lo stato espanso deve renderle nuovamente accessibili. Il comando deve avere un indicatore visivo e un’etichetta accessibile che comunichino lo stato e l’azione disponibile.

Verificare compressione ed espansione di checklist vuote, con una voce e con più voci, incluse voci spuntate. Controllare che la visualizzazione di una scheda non modifichi quella delle altre e che testi, spunte e formato Markdown restino invariati dopo salvataggio, chiusura e riapertura della board.

## CR-027 — Indicare il NAS come destinatario delle bozze

Sostituire «Fedora» con «NAS» nelle voci, nella guida e nei messaggi che attribuiscono al PC il ruolo del coordinatore su deepviolet. Verificare anche la diagnostica del coordinatore. Conservare i riferimenti a Fedora quando identificano il sistema operativo o il PC dal quale si richiede l’inizializzazione.

Su Android usare «Salva bozza per il NAS» dove la voce indica la destinazione. Nel menu semplificato della CR-019 mantenere «Salva bozza» e «Salva bozza con nome…». Verificare invio, attesa («Bozza salvata. In attesa dell’esito del NAS.»), conflitto, esito positivo con replica ancora in arrivo e conferma finale («Il NAS ha applicato la bozza di Prova.md.» con il nome effettivo del file). Controllare che guida e comandi coincidano e che restino invariati il protocollo e il comportamento delle bozze.
