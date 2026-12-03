# Stato progetto — GPO Kanban

Aggiornato il 3 dicembre 2026.

## Situazione

- Candidata accettata: 0.1.0, ramo locale `release/0.1`. SHA applicativo `5c6caedf74776a77610d21b066c73fae3f4c7dc8`. Versione stabile: nessuna.
- Base di sviluppo: `3da7d96b6b8d93ce878ed0f0384e97d6e11a74ce`. Il riferimento locale `origin/main` e `main` remoto risultavano allo stesso SHA alla verifica del 3 dicembre. `release/0.1` era presente nel solo clone di lavoro.
- Applicazione desktop avviabile dal clone Fedora con la procedura del [README](../README.md).

## Piano e autorizzazioni

- [Piano 0.1.0](releases/0.1.0/piano.md) approvato il 26 novembre e avviato il 3 dicembre su richiesta del Product Owner. Riferimenti in [DEC-009 e DEC-010](registro-decisioni.md#dec-009--approvazione-del-piano-010).
- Il mandato del 26 novembre riguardava l'inizializzazione documentale del remoto. L'esecuzione di dicembre riguarda la candidata locale.
- Accettazione funzionale confermata dal Product Owner il 3 dicembre in [DEC-011](registro-decisioni.md#dec-011--accettazione-funzionale-della-010). Pubblicazione autorizzata in [DEC-012](registro-decisioni.md#dec-012--pubblicazione-della-010). L'installazione richiede autorizzazione separata.

## Roadmap

| Versione | Contenuto |
|---|---|
| 0.1.0 | Modello dati e formato Markdown, tre colonne e schede multiple, creazione, modifica ed eliminazione delle attività, inserimento rapido in colonna (CR-001), colori e checklist, trascinamento con indicatore, compressione ed espansione, autosalvataggio sicuro, Annulla/Ripristina e guida operativa. |
| 0.2.0 | Archivio, ricerca, duplicazione, completamento dei menu contestuali, file recenti e ripristino della sessione. |
| 1.0.0 | Requisiti residui, rifinitura dell'interfaccia, correzioni emerse dall'uso, collaudo complessivo, installazione e integrazione con Fedora GNOME. |

Il piano 0.1.0 è approvato e include una verifica della leggibilità del diff Markdown. I contenuti delle versioni 0.2.0 e 1.0.0 restano proposte. Le CR-002, CR-003 e CR-004 restano da assegnare a una release.

## Verifiche e prossimo passo

- 20 test automatici passati sulla candidata con la correzione del colore. Avvio offline verificato sulla stessa candidata. Le verifiche Fedora di lettura, scrittura e diff Markdown sono documentate nelle prove precedenti. Evidenze nel [rapporto di collaudo](releases/0.1.0/collaudo.md).
- La terza revisione indipendente ha confermato la correzione del difetto residuo con U+2029 su `acb9e61`, anche dopo Annulla, Ripristina e riapertura della board. L3 concluso con esito positivo su GNOME/Wayland dopo la correzione del riempimento dei riquadri. Il Product Owner ha accettato in L4 la candidata `5c6caedf74776a77610d21b066c73fae3f4c7dc8`. La pubblicazione è autorizzata.
