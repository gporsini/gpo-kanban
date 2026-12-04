# Piano release 0.3.0 — GPO Kanban

**Approvazione del piano** 4 dicembre 2026, [DEC-018](../../registro-decisioni.md#dec-018--approvazione-del-piano-030).

**Autorizzazione all’avvio** In attesa.

## Obiettivo

Rendere visibili le scadenze nella board e consentire di aprire e spostare le attività da tastiera.

## Perimetro e criteri di accettazione

| Riferimento | Intervento | Criteri di accettazione | Dipendenze |
|---|---|---|---|
| [CR-008](../../backlog.md#cr-008--data-di-scadenza-per-attività) | Campo **Scadenza** facoltativo con calendario in **Modifica attività**. Data sotto il titolo anche a scheda compressa. Metadato `gpo-due` in formato `AAAA-MM-GG` nel Markdown. | Impostare, modificare e rimuovere la data, salvare e riaprire una board. Verificare date passate, odierne e future, schede di colore personalizzato, schede compresse e schede senza data. Verificare che **Done** e **Archivio** mostrino la data senza indicazione di ritardo e che il ripristino la conservi. | Modello attività, formato Markdown, persistenza e archivio. |
| [CR-002](../../backlog.md#cr-002--apertura-e-spostamento-da-tastiera), REQ-017 | Con un’attività selezionata e il focus visibile sulla lista delle schede, `Invio` apre **Modifica attività**. Due scorciatoie spostano l’attività nella colonna adiacente con la stessa operazione del trascinamento. | Selezionare una scheda da tastiera, aprirla e spostarla in entrambe le direzioni. Ai bordi la scorciatoia verso l’esterno lascia la scheda nella colonna corrente. Verificare conteggi, Annulla/Ripristina e conservazione della scadenza. I comandi agiscono nella board attiva e lasciano disponibili i normali controlli da tastiera nei campi di testo e nelle checklist. | Selezione e focus delle schede, operazione di spostamento tra colonne (REQ-004). |

La CR-004 resta da assegnare. La CR-007 Android sarà oggetto di un piano dedicato basato sul formato Markdown con la scadenza collaudato su Fedora.

## Ordine di lavoro

1. Integrare la scadenza nel modello e nel formato Markdown. Verificare lettura delle board esistenti, conservazione delle parti non modificate e gestione delle modifiche esterne.
2. Aggiornare la finestra di modifica, le schede e la consultazione dell’archivio.
3. Riutilizzare lo spostamento esistente per i comandi da tastiera. Valutare `Ctrl+Shift+←` e `Ctrl+Shift+→` come combinazioni candidate, verificare eventuali conflitti in GNOME/Wayland e documentare le scorciatoie collaudate.
4. Aggiornare la guida, la specifica Markdown e le note di rilascio. Completare revisione e collaudo.

Ramo previsto `release/0.3`. Registrare lo SHA di base dopo l’autorizzazione all’avvio e lo SHA della candidata alla consegna.

## Collaudo

| Livello | Prove previste |
|---|---|
| L1 | Verificare lettura, scrittura e rimozione di `gpo-due`, compatibilità con board prive del metadato e conservazione della data durante spostamento, archiviazione, ripristino e Annulla/Ripristina. Eseguire la suite di regressione. |
| L2 | Su Fedora, aprire board della 0.2.0 con e senza archivio. Verificare persistenza, diff Markdown limitati ai blocchi interessati e sospensione dell’autosalvataggio in caso di modifica esterna. |
| L3 | Su Fedora GNOME/Wayland, provare calendario, scadenze e compressione, verificare l’archivio e collaudare la tastiera su due board aperte, ai bordi e con il focus nei campi di testo e nelle checklist. |
| L4 | Accettazione funzionale del Product Owner sulla candidata identificata dallo SHA, dopo il collaudo tecnico. |

Registrare ramo, SHA, ambiente ed esiti nel rapporto di collaudo.
