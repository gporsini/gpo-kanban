# Istruzioni del progetto GPO Kanban

## Metodologia
Questo progetto adotta GPO Development. Prima di operare leggere l'AGENTS.md centrale, il README e le procedure pertinenti nel clone adiacente `../gpo-development` oppure nel repository [gporsini/gpo-development](https://github.com/gporsini/gpo-development) tramite accesso autorizzato. Se indisponibili, segnalare il blocco prima delle operazioni modificative. Non duplicare qui le procedure centrali.

Riferimenti centrali: `docs/processo-di-sviluppo.md`, `docs/gestione-cr.md`, `docs/collaudo.md`, `docs/gestione-release.md` e `docs/ruoli-e-responsabilita.md`. Adozione documentata in [registro decisioni](docs/registro-decisioni.md).

## Progetto
- Repository: [gporsini/gpo-kanban](https://github.com/gporsini/gpo-kanban).
- Prodotto: applicazione semplice e leggera per board Kanban salvate come file Markdown.
- Requisiti espliciti: [docs/requisiti.md](docs/requisiti.md).
- Architettura e vincoli: [docs/architettura.md](docs/architettura.md).
- Backlog: [docs/backlog.md](docs/backlog.md).
- Stato e autorizzazioni: [docs/stato-progetto.md](docs/stato-progetto.md).
- Piano: [0.1.0 approvato](docs/releases/0.1.0/piano.md), avvio da autorizzare. I piani sono registrati in `docs/releases/x.y.z/piano.md`.
- Avvio, test, build e installazione: comandi non ancora definiti; nessuna implementazione presente.
- Dipendenze: GPO Development per il processo, Python e PySide6 per l'applicazione; versioni da definire.

## Specificità
Per «Situazione» verificare ramo, SHA, stato Git e allineamento effettivamente osservabile; indicare prossima attività e autorizzazioni pendenti. Distinguere remoto, clone di lavoro dell'agente e clone dell'utente: l'accesso a uno non prova l'accesso agli altri.

Per il collaudo applicare L1–L4 del processo centrale e registrare gli esiti sulla candidata identificata dallo SHA. Non attribuire un esito alle prove non eseguite.

L'incarico del 26 novembre 2026 autorizza l'inizializzazione documentale del remoto. Non costituisce approvazione di un piano di sviluppo, autorizzazione all'implementazione, a una release o a un'installazione. Rispettare le decisioni esplicite disponibili; non ricostruire dettagli di approvazioni privi del relativo contenuto.
