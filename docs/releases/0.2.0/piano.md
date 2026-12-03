# Piano release 0.2.0 — GPO Kanban

**Approvazione del piano** 3 dicembre 2026, [DEC-013](../../registro-decisioni.md#dec-013--approvazione-del-piano-020).

**Autorizzazione all’avvio** In attesa. Sviluppo da avviare su richiesta esplicita del Product Owner.

## Obiettivo

Ritrovare le attività in una board e liberare la colonna **Done** conservando lo storico nello stesso file Markdown.

## Perimetro e criteri di accettazione

| Riferimento | Intervento | Criteri di accettazione | Dipendenze |
|---|---|---|---|
| REQ-011, REQ-010 | Archivio nel file della board con comando contestuale in **Done**, comando per archiviare tutte le attività in **Done** e finestra per consultare l’archivio e ripristinare le attività. | Archiviare una scheda e poi tutte quelle rimaste in **Done**. Verificare che ricompaiano nell’archivio con titolo, descrizione, colore e checklist. Ripristinare una scheda in **Done**. Provare Annulla e Ripristina per ciascuna operazione e riaprire la board per verificare lo stato salvato. | Formato Markdown, persistenza e cronologia per board. |
| REQ-015 | Ricerca con `Ctrl+F` in titoli, descrizioni e voci delle checklist delle tre colonne della board attiva. | Con due board aperte, trovare nella board attiva una corrispondenza per ciascuno dei tre campi. Verificare che i risultati riguardino le tre colonne della scheda attiva e che includano le attività compresse. | Modello delle attività e scheda attiva. |
| REQ-018, CR-003 | Conteggio delle attività nelle intestazioni di **To Do**, **In Progress** e **Done**. | Controllare i totali dopo lo spostamento tra colonne, l’archiviazione e il ripristino, anche con i riquadri compressi. | Modello della board e archivio. |
| CR-005 | Menu **Info**, separato e dopo **Aiuto**, con la voce **Informazioni su GPO Kanban…**. | La finestra mostra nome e versione dell’app avviata. La guida si apre da **Aiuto**. | Versione applicativa. |

Duplicazione, ulteriori comandi contestuali, file recenti, ripristino della sessione, CR-002 e CR-004 sono rinviati. La ricerca riguarda le attività delle tre colonne.

## Ordine di lavoro

1. Integrare l’archivio nel modello Markdown, nella cronologia per board e nella persistenza. Conservare la leggibilità dei diff e la gestione già approvata delle modifiche esterne.
2. Aggiungere i comandi e la finestra dell’archivio, la ricerca nella board attiva e i conteggi delle tre colonne.
3. Aggiungere il menu **Info**, aggiornare la guida e completare revisione e collaudo.

Ramo previsto `release/0.2`. Registrare lo SHA di base all’avvio autorizzato e quello della candidata alla consegna.

## Collaudo

| Livello | Prove previste |
|---|---|
| L1 | Regressione sul modello e sulla persistenza. Verificare archiviazione singola e collettiva, ripristino in **Done**, contenuto delle schede, Annulla/Ripristina e riapertura di file della 0.1.0, inclusi quelli con `## Archive` già presente. Verificare che un conflitto da modifica esterna sospenda l’autosalvataggio come previsto. |
| L2 | Su Fedora, aprire una board della 0.1.0 e verificare archiviazione, ripristino e riapertura. Controllare con Git che il diff Markdown mostri i blocchi spostati e conservi intatte le parti estranee all’operazione. |
| L3 | Su Fedora GNOME/Wayland, provare i comandi e la finestra dell’archivio, la ricerca su due board, i conteggi, il menu **Info** e la guida. |
| L4 | Accettazione funzionale del Product Owner sulla candidata identificata dallo SHA, dopo il collaudo tecnico. |

Aggiornare guida, specifica Markdown e note di rilascio durante lo sviluppo. Registrare ramo, SHA, ambiente ed esiti nel rapporto di collaudo.
