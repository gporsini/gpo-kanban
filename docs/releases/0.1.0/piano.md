# Piano release 0.1.0 — GPO Kanban

**Stato** Approvato dal Product Owner il 26 novembre 2026. Avvio autorizzato il 3 dicembre 2026 con la richiesta «Verifica ed esegui il piano per la release 0.1». Base di sviluppo `3da7d96b6b8d93ce878ed0f0384e97d6e11a74ce`, ramo `release/0.1`.

Il collaudo L3 è concluso e il Product Owner ha accettato in L4 la candidata il 3 dicembre 2026. SHA ed esito sono nel [rapporto di collaudo](collaudo.md#accettazione-funzionale-l4).

## Obiettivo

Usare su Fedora una board Kanban personale, dalla creazione di una scheda alla riapertura del file, con tre colonne fisse, salvataggio affidabile e operazioni principali accessibili dalla board. L'applicazione desktop usa Python e PySide6 e funziona offline.

## Perimetro e criteri di accettazione

| Riferimento | Intervento | Criterio di accettazione | Dipendenza |
|---|---|---|---|
| REQ-001, REQ-002, REQ-009 | Board in schede con To Do, In Progress e Done. Nuova, Apri, Salva con nome, Chiudi scheda ed Esci. Titolo indipendente dal nome del file. | Aprire due file, passare da una scheda all'altra e riaprire un file già aperto. Si attiva la scheda esistente. Rinominare il titolo e verificare che il nome del file resti lo stesso. Provare `Ctrl+N`, `Ctrl+O`, `Ctrl+Shift+S` e `Ctrl+W`. | Modello dati e gestione documenti. |
| REQ-007, REQ-016, CR-001 | Creazione rapida in colonna, modifica con doppio clic e finestra di dialogo, eliminazione. | Aggiungere due attività nella stessa colonna premendo `Invio` dopo ogni titolo e chiudere il campo con `Esc`. Modificare titolo e descrizione facoltativa con doppio clic. Eliminare una singola scheda e verificare le altre. | Modello delle attività. |
| REQ-005, REQ-006 | Colore individuale e checklist a un livello, con contatore e barra di avanzamento. | Scegliere un colore, aggiungere due voci e spuntarne una. La scheda mostra 1 su 2 e la barra a metà. Alla riapertura del file colore e spunta sono conservati. | Modello delle attività e formato Markdown. |
| REQ-004 | Trascinamento tra colonne e riordino nella stessa colonna, con linea blu orizzontale. | Spostare una scheda in un'altra colonna, anche vuota, e riordinare una colonna con più schede. La linea anticipa la posizione effettiva. L'ordine rimane dopo la riapertura del file. | Modello delle attività e interfaccia delle colonne. |
| REQ-008 | Compressione ed espansione per scheda e per l'intera board. | Comprimere e riespandere una scheda, poi usare entrambi i comandi del menu Visualizza. Il titolo resta leggibile e il contenuto riappare integro. | Riquadri delle attività. |
| REQ-003 | Markdown autosufficiente, salvataggio automatico atomico e protezione del file originale in caso di modifiche esterne. | La board nuova chiede il percorso alla prima modifica. Salvare in una cartella scelta dall'utente, riaprire e confrontare dati e ordine. Simulare un errore di scrittura e verificare l'integrità del file precedente. Dopo una modifica esterna, verificare l'avviso, la sospensione dell'autosalvataggio sul file originale e **Salva con nome** in un file distinto, con e senza modifiche locali. Uno spostamento produce un diff che conserva le parti del file estranee all'operazione. | Formato Markdown e gestione delle modifiche esterne. |
| REQ-010 | Annulla e Ripristina per la board attiva. | Annullare e ripristinare creazione, modifica, eliminazione, spostamento, cambio di colore e spunta. Verificare che un'operazione su una scheda della board A non incida sulla board B e che lo stato risultante venga salvato. | Modifiche al modello e persistenza. |
| REQ-014 | Guida operativa nel menu Aiuto. | Aprire la guida e seguire i passaggi per creare una board, aggiungere e spostare una scheda, salvare e riaprire il file e gestire una modifica esterna. | Funzioni e scorciatoie della candidata. |

Il menu contestuale completo, la duplicazione, la ricerca, l'archivio, i file recenti e il ripristino della sessione restano nella proposta per la 0.2.0. La 0.1.0 usa l'aspetto predefinito del sistema. La scelta manuale dei temi e le CR-002, CR-003 e CR-004 restano da assegnare. Limiti configurabili, metriche, viste alternative e importatori dedicati sono fuori dal perimetro iniziale.

## Decisioni sulla persistenza

1. **Formato Markdown.** La [specifica approvata](../../formato-markdown.md) comprende un esempio completo, le regole di lettura e riscrittura e la conservazione della futura sezione `## Archive`.
2. **Modifiche esterne.** Quando rileva un cambiamento su disco, l'app avvisa l'utente, sospende l'autosalvataggio sul file originale e propone **Salva con nome** in un file distinto. La board corrente, incluse eventuali modifiche locali, resta disponibile mentre l'utente decide. Dopo un salvataggio riuscito l'autosalvataggio riprende sul nuovo file. Se il dialogo viene annullato o il salvataggio fallisce, l'autosalvataggio sul file originale resta sospeso. Se l'utente sceglie di ricaricare dal disco, l'app chiede conferma prima di scartare modifiche locali. Una cancellazione o un errore di scrittura devono lasciare un percorso di recupero.

## Ordine di lavoro

1. Modello dati e test di lettura e riscrittura secondo le decisioni approvate sul formato e sul comportamento dei file.
2. Gestione documenti e schede, atomicità del salvataggio, rilevamento delle modifiche esterne e Annulla/Ripristina.
3. Riquadri, inserimento rapido, modifica delle attività, colori, checklist, trascinamento e compressione.
4. Guida, verifica su Fedora GNOME/Wayland, revisione e consegna della candidata.

Il ramo previsto per la candidata è `release/0.1`. Annotare lo SHA di base al momento dell'avvio autorizzato e lo SHA della candidata alla consegna.

## Revisione e collaudo

| Livello | Ambiente e prove previste |
|---|---|
| L1 | Test automatici su modello e persistenza, file con accenti e descrizioni multilinea, ordine e riscrittura, errori di salvataggio, modifiche esterne e Annulla/Ripristina. |
| L2 | Fedora. Verificare avvio con la procedura documentata, uso offline, lettura e scrittura in una cartella utente e diff Markdown in un repository Git di prova. |
| L3 | Fedora GNOME/Wayland, prova interattiva su due board. Verificare schede, scorciatoie, dialoghi, inserimento consecutivo, indicatore di trascinamento, compressione, checklist, modifica esterna e guida. |
| L4 | Il Product Owner prova la candidata dopo il collaudo tecnico e comunica un esito esplicito sulla base dello SHA. |

Ambiente, ramo, SHA ed esiti della candidata sono registrati nel [rapporto di collaudo](collaudo.md). Le tre correzioni richieste dalla revisione indipendente del 3 dicembre sono state verificate sulla [candidata aggiornata](collaudo.md#verifica-delle-correzioni). Durante L2 rilevare tempo di avvio e memoria a riposo con una board di prova per avere una base di confronto. Applicare la Definition of Done di GPO Development.

## Documentazione e consegna

La [seconda revisione indipendente](collaudo.md#seconda-revisione-indipendente) ha rilevato un difetto su REQ-003 e REQ-006. Il [rapporto](collaudo.md#verifica-del-difetto-residuo) documenta la correzione e la verifica che modificare una voce conservi il testo e lo stato delle altre anche in presenza di U+2029.

- Documentare dipendenze, avvio e test nel README. Consegnare specifica Markdown, board d'esempio, guida in-app e note di rilascio.
- Rendere la candidata avviabile dal clone su Fedora per il collaudo. L'integrazione con il menu di GNOME e il pacchetto di installazione restano nella roadmap.
- L'approvazione del piano e il rinvio dell'avvio sono registrati in [DEC-009](../../registro-decisioni.md#dec-009--approvazione-del-piano-010). La CR-001 è pianificata nel [backlog](../../backlog.md). Registrare eventuali variazioni approvate nello [stato del progetto](../../stato-progetto.md) e nel registro delle decisioni.
