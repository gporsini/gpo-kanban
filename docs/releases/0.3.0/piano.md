# Piano release 0.3.0 — GPO Kanban

**Approvazione del piano** 4 dicembre 2026, [DEC-018](../../registro-decisioni.md#dec-018--approvazione-del-piano-030).

**Estensione approvata** 5 dicembre 2026, [DEC-019](../../registro-decisioni.md#dec-019--inclusione-della-cr-009-nella-030).

**Autorizzazione all’avvio** 6 dicembre 2026, [DEC-020](../../registro-decisioni.md#dec-020--avvio-della-030).

## Obiettivo

Rendere visibili le scadenze nella board, consentire di aprire e spostare le attività da tastiera e velocizzare la riapertura delle board usate di recente.

## Perimetro e criteri di accettazione

| Riferimento | Intervento | Criteri di accettazione | Dipendenze |
|---|---|---|---|
| [CR-008](../../backlog.md#cr-008--data-di-scadenza-per-attività) | Campo **Scadenza** facoltativo con calendario in **Modifica attività**. Data sotto il titolo anche a scheda compressa. Metadato `gpo-due` in formato `AAAA-MM-GG` nel Markdown. | Impostare, modificare e rimuovere la data, salvare e riaprire una board. Verificare date passate, odierne e future, schede di colore personalizzato, schede compresse e schede senza data. Verificare che **Done** e **Archivio** mostrino la data senza indicazione di ritardo e che il ripristino la conservi. | Modello attività, formato Markdown, persistenza e archivio. |
| [CR-002](../../backlog.md#cr-002--apertura-e-spostamento-da-tastiera), REQ-017 | Con un’attività selezionata e il focus visibile sulla lista delle schede, `Invio` apre **Modifica attività**. Due scorciatoie spostano l’attività nella colonna adiacente con la stessa operazione del trascinamento. | Selezionare una scheda da tastiera, aprirla e spostarla in entrambe le direzioni. Ai bordi la scorciatoia verso l’esterno lascia la scheda nella colonna corrente. Verificare conteggi, Annulla/Ripristina e conservazione della scadenza. I comandi agiscono nella board attiva e lasciano disponibili i normali controlli da tastiera nei campi di testo e nelle checklist. | Selezione e focus delle schede, operazione di spostamento tra colonne (REQ-004). |
| [CR-009](../../backlog.md#cr-009--recenti-nel-menu-file), REQ-009 e REQ-013 | Aggiungere **File → Recenti** subito dopo **Apri**. Elencare le board aperte con successo, dalla più recente alla meno recente, senza duplicati. Conservare l’elenco tra gli avvii. | Aprire due board, riaprire la prima e riavviare l’app. Controllare ordine e unicità. Aprire una board da **Recenti** e riselezionarla per verificare che si attivi la scheda esistente. Spostare un file in elenco e verificare che l’app segnali la sua assenza e resti utilizzabile. | Apertura delle board e preferenze locali dell’applicazione. |

La CR-004 e il ripristino automatico della sessione restano da assegnare. La CR-007 Android sarà oggetto di un piano dedicato basato sul formato Markdown con la scadenza collaudato su Fedora.

## Ordine di lavoro

1. Integrare la scadenza nel modello e nel formato Markdown. Verificare lettura delle board esistenti, conservazione delle parti non modificate e gestione delle modifiche esterne.
2. Aggiornare la finestra di modifica, le schede e la consultazione dell’archivio.
3. Riutilizzare lo spostamento esistente per i comandi da tastiera. Valutare `Ctrl+Shift+←` e `Ctrl+Shift+→` come combinazioni candidate, verificare eventuali conflitti in GNOME/Wayland e documentare le scorciatoie collaudate.
4. Collegare **File → Recenti** al flusso di apertura delle board e salvare l’elenco nelle preferenze locali.
5. Aggiornare la guida, la specifica Markdown e le note di rilascio. Completare revisione e collaudo.

Ramo locale `release/0.3`, base `0e48f9deb5ae9bcecfeb8b6b6ed4b449c2e080a4`. Candidata `5b534e5d202b16fc29b81c4744ed1e5ba287f751`. Corretti e verificati i due rilievi della revisione indipendente sulla CR-008. Esiti e prove residue nel [rapporto di collaudo](collaudo.md).

## Collaudo

| Livello | Prove previste |
|---|---|
| L1 | Verificare lettura, scrittura e rimozione di `gpo-due`, compatibilità con board prive del metadato e conservazione della data durante spostamento, archiviazione, ripristino e Annulla/Ripristina. Verificare l’ordine dei recenti e l’assenza di duplicati. Eseguire la suite di regressione. |
| L2 | Su Fedora, aprire board della 0.2.0 con e senza archivio. Verificare persistenza, diff Markdown limitati ai blocchi interessati e sospensione dell’autosalvataggio in caso di modifica esterna. Verificare la persistenza dei recenti dopo il riavvio. |
| L3 | Su Fedora GNOME/Wayland, provare calendario, scadenze e compressione, verificare l’archivio e collaudare la tastiera su due board aperte, ai bordi e con il focus nei campi di testo e nelle checklist. Provare **File → Recenti** con una board chiusa, una già aperta e un file spostato. |
| L4 | Accettazione funzionale del Product Owner sulla candidata identificata dallo SHA, dopo il collaudo tecnico. |

Registrare ramo, SHA, ambiente ed esiti nel rapporto di collaudo.

[Collaudo grafico L3](collaudo.md#collaudo-grafico-l3-della-candidata-corretta) superato con automazione Qt su GNOME/Wayland. [Accettazione funzionale L4](collaudo.md#accettazione-funzionale-l4) acquisita il 6 dicembre 2026 sulla candidata sopra indicata. Consolidamento e pubblicazione autorizzati in [DEC-022](../../registro-decisioni.md#dec-022--consolidamento-e-pubblicazione-della-030).

[Release 0.3.0](https://github.com/gporsini/gpo-kanban/releases/tag/v0.3.0) pubblicata il 6 dicembre 2026. Tag `v0.3.0` su `b9aa3bcc66273e994f5141070d3fe55375d65cfb`.
