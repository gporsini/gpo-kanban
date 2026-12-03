# Stato progetto — GPO Kanban

Aggiornato il 3 dicembre 2026.

## Situazione

- Versione stabile: [0.1.0](https://github.com/gporsini/gpo-kanban/releases/tag/v0.1.0), pubblicata il 3 dicembre 2026 sul ramo `main`. Il tag `v0.1.0` punta a `717ac56dc01b28a735ee00333bbfef28e7da2abc`. SHA applicativo accettato in L4: `5c6caedf74776a77610d21b066c73fae3f4c7dc8`.
- Base di sviluppo: `3da7d96b6b8d93ce878ed0f0384e97d6e11a74ce`. Il ramo locale `release/0.1` è stato integrato in `main` con fast-forward. La pubblicazione è stata verificata sul remoto.
- Applicazione desktop avviabile dal clone Fedora con la procedura del [README](../README.md).
- Installazione personale su Fedora confermata dal Product Owner il `2026-12-03`. Verificati versione 0.1.0, corrispondenza del codice installato al tag `v0.1.0` e validità del file del lanciatore. Il Product Owner ha confermato il funzionamento del lanciatore GNOME con l'icona gialla e la K.

## Piano e autorizzazioni

- [Piano 0.2.0](releases/0.2.0/piano.md) approvato il 3 dicembre in [DEC-013](registro-decisioni.md#dec-013--approvazione-del-piano-020). Avvio in attesa di autorizzazione.
- [Piano 0.1.0](releases/0.1.0/piano.md) approvato il 26 novembre e avviato il 3 dicembre su richiesta del Product Owner. Riferimenti in [DEC-009 e DEC-010](registro-decisioni.md#dec-009--approvazione-del-piano-010).
- Il mandato del 26 novembre riguardava l'inizializzazione documentale del remoto. Lo sviluppo e il collaudo di dicembre si sono svolti nel clone di lavoro.
- Accettazione funzionale confermata dal Product Owner il 3 dicembre in [DEC-011](registro-decisioni.md#dec-011--accettazione-funzionale-della-010). Pubblicazione autorizzata in [DEC-012](registro-decisioni.md#dec-012--pubblicazione-della-010). L'installazione richiede autorizzazione separata.

## Roadmap

| Versione | Contenuto |
|---|---|
| 0.1.0 | Modello dati e formato Markdown, tre colonne e schede multiple, creazione, modifica ed eliminazione delle attività, inserimento rapido in colonna (CR-001), colori e checklist, trascinamento con indicatore, compressione ed espansione, autosalvataggio sicuro, Annulla/Ripristina e guida operativa. |
| 0.2.0 | Archivio, ricerca nella board attiva, conteggi per colonna (CR-003) e menu Info (CR-005). |
| 1.0.0 | Requisiti residui, rifinitura dell'interfaccia, correzioni emerse dall'uso, collaudo complessivo, installazione e integrazione con Fedora GNOME. |

Duplicazione, ulteriori comandi contestuali, file recenti, ripristino della sessione, CR-002 e CR-004 restano da assegnare. I contenuti della 1.0.0 restano una proposta.

## Verifiche e prossimo passo

- 20 test automatici passati sulla candidata con la correzione del colore. Avvio offline verificato sulla stessa candidata. Le verifiche Fedora di lettura, scrittura e diff Markdown sono documentate nelle prove precedenti. Evidenze nel [rapporto di collaudo](releases/0.1.0/collaudo.md).
- La terza revisione indipendente ha confermato la correzione del difetto residuo con U+2029 su `acb9e61`, anche dopo Annulla, Ripristina e riapertura della board. L3 concluso con esito positivo su GNOME/Wayland dopo la correzione del riempimento dei riquadri. Il Product Owner ha accettato in L4 la candidata `5c6caedf74776a77610d21b066c73fae3f4c7dc8`. La release è disponibile su GitHub e l'archivio sorgente è stato scaricato e verificato.
