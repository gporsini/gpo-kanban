# Requisiti — GPO Kanban

Aggiornato: 26 novembre 2026.

## Requisiti approvati

Fonte: brainstorming GPO Kanban del 26 novembre 2026, estratto fornito dal Product Owner e chiarimenti sul primo salvataggio e sul ripristino dall'archivio. Le approvazioni sono riportate nel [registro decisioni](registro-decisioni.md).

| ID | Requisito |
|---|---|
| REQ-001 | Applicazione desktop semplice, leggera e con interfaccia grafica, sviluppata in Python con PySide6, senza database, server o servizi esterni. |
| REQ-002 | Tre colonne fisse: To Do, In Progress e Done. Si possono aprire più board in schede, con una sola board visibile alla volta. |
| REQ-003 | Salvataggio e caricamento delle board come file Markdown (`.md`) autosufficienti, leggibili e modificabili esternamente. Il salvataggio è automatico e atomico. Alla prima modifica di una board nuova l'applicazione chiede dove salvarla. L'applicazione rileva le modifiche esterne del file. |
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

## Menu e scorciatoie

| Menu | Voci |
|---|---|
| File | Nuova board (`Ctrl+N`), Apri (`Ctrl+O`), Recenti, Salva con nome (`Ctrl+Shift+S`), Chiudi scheda (`Ctrl+W`), Esci |
| Modifica | Annulla, Ripristina, Cerca |
| Visualizza | Espandi tutte, Comprimi tutte, Tema chiaro, Tema scuro, Tema di sistema |
| Aiuto | Guida |
| Info | Informazioni |

## Perimetro iniziale

Il perimetro iniziale esclude assegnatari, scadenze, notifiche, diagrammi di Gantt, dipendenze tra attività, statistiche, colonne personalizzabili e collaborazione multiutente.

## Punti da definire

- Sintassi completa del formato Markdown, inclusa la rappresentazione del colore delle attività.
- Gestione dei conflitti quando il file cambia su disco in presenza di modifiche locali.
- Perimetro definitivo e criteri di accettazione della prima release.
