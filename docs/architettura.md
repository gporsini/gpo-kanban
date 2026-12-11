# Architettura — GPO Kanban

## Stato
L'applicazione si avvia con `python3 -m gpo_kanban`. L'ambiente di riferimento è documentato nel [README](../README.md).

- `gpo_kanban/markdown.py` rappresenta la board immutabile e conserva le righe originali dei blocchi. Le chiavi usate dall'interfaccia durano per la sessione e non entrano nel Markdown.
- `gpo_kanban/document.py` mantiene la cronologia per board e confronta i byte sul disco con l'ultima versione letta o salvata. Verifica di nuovo il contenuto prima della sostituzione atomica attraverso un file temporaneo nella stessa directory. Il controllo rileva le modifiche osservabili prima della sostituzione. Processi esterni possono comunque scrivere contemporaneamente perché Markdown non richiede un protocollo di blocco condiviso.
- `gpo_kanban/window.py` e `gpo_kanban/cards.py` gestiscono schede, dialoghi, riquadri e monitoraggio periodico dei file. L’elenco **Recenti** usa le preferenze Qt dell’applicazione (`QSettings`). La scadenza appartiene al blocco Markdown dell’attività e segue la cronologia della board.
- `gpo_kanban/coordinator_menu.py` avvia il coordinatore come processo figlio della finestra con `QProcess`. Legge l’associazione locale della cartella Board per individuare Scambio, ricorda l’ultima scelta in `QSettings` e attende la conferma del processo prima di indicarlo come attivo. Il coordinatore usa un lock di processo per spazio di lavoro, distinto dal lock delle transazioni sulle board. All’arresto conclude il ciclo di lavoro in corso.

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
