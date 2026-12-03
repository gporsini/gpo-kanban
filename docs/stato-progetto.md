# Stato progetto — GPO Kanban

Aggiornato il 3 dicembre 2026.

## Situazione

- Versione in collaudo dopo le correzioni: 0.1.0, ramo locale `release/0.1`. SHA applicativo `acb9e61673f90f1866c73835a1060c16023214af`. Versione stabile: nessuna.
- Base di sviluppo: `3da7d96b6b8d93ce878ed0f0384e97d6e11a74ce`. Il riferimento locale `origin/main` e `main` remoto risultavano allo stesso SHA alla verifica del 3 dicembre. `release/0.1` era presente nel solo clone di lavoro.
- Applicazione desktop avviabile dal clone Fedora con la procedura del [README](../README.md).

## Piano e autorizzazioni

- [Piano 0.1.0](releases/0.1.0/piano.md) approvato il 26 novembre e avviato il 3 dicembre su richiesta del Product Owner. Riferimenti in [DEC-009 e DEC-010](registro-decisioni.md#dec-009--approvazione-del-piano-010).
- Il mandato del 26 novembre riguardava l'inizializzazione documentale del remoto. L'esecuzione di dicembre riguarda la candidata locale.
- Accettazione funzionale, pubblicazione e installazione attendono le relative decisioni del Product Owner.

## Roadmap

| Versione | Contenuto |
|---|---|
| 0.1.0 | Modello dati e formato Markdown, tre colonne e schede multiple, creazione, modifica ed eliminazione delle attività, inserimento rapido in colonna (CR-001), colori e checklist, trascinamento con indicatore, compressione ed espansione, autosalvataggio sicuro, Annulla/Ripristina e guida operativa. |
| 0.2.0 | Archivio, ricerca, duplicazione, completamento dei menu contestuali, file recenti e ripristino della sessione. |
| 1.0.0 | Requisiti residui, rifinitura dell'interfaccia, correzioni emerse dall'uso, collaudo complessivo, installazione e integrazione con Fedora GNOME. |

Il piano 0.1.0 è approvato e include una verifica della leggibilità del diff Markdown. I contenuti delle versioni 0.2.0 e 1.0.0 restano proposte. Le CR-002, CR-003 e CR-004 restano da assegnare a una release.

## Verifiche e prossimo passo

- 19 test automatici passati e avvio offline verificato sulla nuova candidata. Le verifiche Fedora di lettura, scrittura e diff Markdown sono documentate nelle prove precedenti. Evidenze nel [rapporto di collaudo](releases/0.1.0/collaudo.md).
- La seconda revisione indipendente ha confermato le tre correzioni su `e422318`. Il difetto residuo con U+2029 è stato corretto e la regressione passa sul nuovo SHA. Restano la verifica indipendente della correzione, il collaudo interattivo e l’accettazione funzionale.
