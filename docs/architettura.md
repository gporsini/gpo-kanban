# Architettura — GPO Kanban

## Stato
L'applicazione si avvia con `python3 -m gpo_kanban`. L'ambiente di riferimento è documentato nel [README](../README.md).

- `gpo_kanban/markdown.py` rappresenta la board immutabile e conserva le righe originali dei blocchi. Le chiavi usate dall'interfaccia durano per la sessione e non entrano nel Markdown.
- `gpo_kanban/document.py` mantiene la cronologia per board e confronta i byte sul disco con l'ultima versione letta o salvata. Verifica di nuovo il contenuto prima della sostituzione atomica attraverso un file temporaneo nella stessa directory. Il controllo rileva le modifiche osservabili prima della sostituzione. Processi esterni possono comunque scrivere contemporaneamente perché Markdown non richiede un protocollo di blocco condiviso.
- `gpo_kanban/window.py` e `gpo_kanban/cards.py` gestiscono schede, dialoghi, riquadri e monitoraggio periodico dei file. L’elenco **Recenti** usa le preferenze Qt dell’applicazione (`QSettings`). La scadenza appartiene al blocco Markdown dell’attività e segue la cronologia della board.
- Nella 0.7.0 `outbox.py` accoda una richiesta immutabile e conserva lo stato più recente in `$XDG_STATE_HOME/gpo-kanban/pending` (default `~/.local/state/gpo-kanban/pending`), indicizzato per percorso assoluto. Dopo la conferma la versione in transito diventa la base della successiva. Le ricevute devono corrispondere a spazio di lavoro, board, ID e impronta della richiesta. La conferma finale attende anche il Markdown replicato.
- `coordinator_menu.py` chiede l’associazione tramite `association.py`. Una richiesta con ID casuale e scadenza a 180 secondi deve arrivare identica in Board e Scambio. Il servizio monta Kanban in `/kanban` e conserva per ogni identificativo la registrazione, il giornale e le ricevute in `/data/.gpo-kanban-<id>` fuori da Syncthing. Ogni due secondi cerca directory sorelle Board e Scambio sotto la radice, escludendo link simbolici, cartelle nascoste e contenuti delle coppie. I percorsi derivano dal filesystem del NAS. I vecchi riferimenti `/data/Board` e `/data/Scambio` sono riconosciuti per Prova-NAS con lo stesso identificativo. Il servizio acquisisce un blocco sullo stato e sulla radice e verifica il blocco del prototipo prima di elaborare ogni coppia. Fedora verifica conferma e marcatori. Un timeout può indicare ritardo di replica. I dispositivi Syncthing della prova devono essere fidati e con orologi allineati.
- `nas.py` gestisce una coppia per container. Il protocollo bozze resta compatibile con Android 0.2.0. Il modello storico con binding locale resta disponibile per le vecchie prove, senza comandi di avvio e arresto nel menu.
- Android 0.4.0 conserva le chiavi delle schede durante gli interventi sulla board aperta, così lo stato visivo della checklist segue la scheda durante il riordino e il passaggio tra colonne. Le chiavi e la compressione restano in memoria. L’eliminazione rimuove il blocco Markdown della scheda attraverso lo stesso flusso di bozza delle altre modifiche.

La [specifica del formato Markdown](formato-markdown.md) è approvata per la 0.1.0.

## Vincoli disponibili
- Semplicità: ogni funzionalità deve giustificare la complessità che introduce.
- Portabilità: ogni board è conservata in un file Markdown autosufficiente, archivio compreso.
- Indipendenza: l'applicazione funziona senza database, server o servizi esterni.
- Integrità: salvataggio atomico e rilevamento delle modifiche esterne per evitare perdite silenziose di dati.
- Coerenza: interfaccia e convenzioni uniformi alle altre applicazioni GPO.
- Requisiti e punti aperti in [requisiti.md](requisiti.md).

## Verifica del formato Markdown

Il piano della prima release deve prevedere una prova di leggibilità delle modifiche con Git. Su una board di esempio, spostare una scheda tra due colonne e verificare che il diff mostri lo spostamento della scheda senza riformattare le parti estranee all'operazione. Git serve per la verifica durante lo sviluppo.

## Dipendenze
- Processo: [gporsini/gpo-development](https://github.com/gporsini/gpo-development), riferimento consultato per l'adozione: `0b068315a87583f173fc9a01f6c1c4627c89c1cd`.
- Applicazione: Python 3.15.2, PySide6 6.11.2 e Qt Wayland 6.11.2 nell'ambiente verificato.
- Nessuna dipendenza da altri programmi GPO introdotta.

Consultare le procedure centrali aggiornate prima di ogni attività; lo SHA documenta l'origine dell'adozione, senza creare una copia locale delle regole. Valutare e registrare eventuali cambiamenti di processo prima di applicarli.
