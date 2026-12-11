# Backlog — GPO Kanban

Aggiornato l'11 dicembre 2026.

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
| CR-014 | Icona Android uguale a Fedora | Da definire | APERTA | Da assegnare | App Android (CR-007), icona Fedora |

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
