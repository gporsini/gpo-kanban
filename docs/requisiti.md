# Requisiti — GPO Kanban

Aggiornato: 26 novembre 2026.

## Requisiti approvati

Fonti: brainstorming GPO Kanban del 26 novembre 2026, chiarimenti sul primo salvataggio e sul ripristino dall'archivio, esiti approvati dello scouting Linux. Le approvazioni sono riportate nel [registro decisioni](registro-decisioni.md).

| ID | Requisito |
|---|---|
| REQ-001 | Applicazione desktop semplice, leggera e con interfaccia grafica, sviluppata in Python con PySide6, senza database, server o servizi esterni. |
| REQ-002 | Tre colonne fisse: To Do, In Progress e Done. Si possono aprire più board in schede, con una sola board visibile alla volta. |
| REQ-003 | Salvataggio e caricamento delle board secondo la [specifica Markdown](formato-markdown.md). Il salvataggio è automatico e atomico. Alla prima modifica di una board nuova l'applicazione chiede dove salvarla. Quando rileva una modifica esterna, avvisa l'utente, sospende l'autosalvataggio sul file originale e propone **Salva con nome** per conservare la board corrente in un file distinto. |
| REQ-004 | Trascinamento delle attività tra le colonne e riordino all'interno della stessa colonna. Una linea blu orizzontale indica il punto di inserimento. |
| REQ-005 | Scelta del colore del riquadro di ciascuna attività. |
| REQ-006 | Sottoattività come checklist interne a un solo livello, con contatore e barra di avanzamento. |
| REQ-007 | Ogni attività ha un titolo e una descrizione facoltativa. Si modifica con doppio clic, tramite una finestra di dialogo. Il menu contestuale permette di cambiare colore, duplicare, spostare ed eliminare l'attività. |
| REQ-008 | Compressione ed espansione dei riquadri, sia individuale sia globale. |
| REQ-009 | Titolo della board modificabile e indipendente dal nome del file. Il percorso del file è a scelta dell'utente e può trovarsi anche in una cartella sincronizzata o in un repository Git. Aprire una board già aperta attiva la scheda esistente. |
| REQ-010 | Annulla e Ripristina disponibili dalla prima release. |
| REQ-011 | Archivio interno allo stesso file Markdown, nella sezione `## Archive`. Le attività in Done si archiviano manualmente, una alla volta o tutte insieme. Una finestra dedicata permette di consultare l'archivio e ripristinare le attività in Done. L'archiviazione conserva descrizione, colore e checklist. La board mantiene le sue tre colonne. |
| REQ-012 | Temi chiaro, scuro e di sistema. |
| REQ-013 | Elenco dei file recenti e riapertura delle board dell'ultima sessione. |
| REQ-014 | Guida operativa accessibile dal menu Aiuto. |
| REQ-015 | Ricerca nella board. |
| REQ-016 | Inserimento rapido nella colonna con il solo titolo, conferma con `Invio` e inserimento consecutivo. `Esc` chiude il campo. Vedi CR-001. |
| REQ-017 | Apertura con `Invio` e spostamento da tastiera della scheda selezionata verso la colonna adiacente. Vedi CR-002. |
| REQ-018 | Conteggio delle attività nell'intestazione di ciascuna colonna, visibile anche con i riquadri compressi. Vedi CR-003. |
| REQ-019 | Incolla elenco nella colonna scelta, con un'attività per riga non vuota e un unico Annulla per tutta l'operazione. Vedi CR-004. |

I dettagli delle CR sono nel [backlog](backlog.md).

## Menu e scorciatoie

| Menu | Voci |
|---|---|
| File | Nuova board (`Ctrl+N`), Apri (`Ctrl+O`), Recenti, Salva con nome (`Ctrl+Shift+S`), Chiudi scheda (`Ctrl+W`), Esci |
| Modifica | Annulla, Ripristina, Cerca |
| Visualizza | Espandi tutte, Comprimi tutte, Tema chiaro, Tema scuro, Tema di sistema |
| Aiuto | Guida |
| Info | Informazioni |

## Perimetro iniziale

Il perimetro iniziale esclude assegnatari, scadenze, notifiche, diagrammi di Gantt, dipendenze tra attività, statistiche, colonne personalizzabili, collaborazione multiutente, limiti configurabili alle attività in corso, viste alternative e importatori dedicati.

## Prima release

Il [piano approvato della 0.1.0](releases/0.1.0/piano.md) definisce il perimetro della prima release e i criteri di accettazione.
