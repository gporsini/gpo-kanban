# Stato progetto — GPO Kanban

Aggiornato: 26 novembre 2026, ChatGPT.

## Situazione
- Fase: piano 0.1.0 approvato, in attesa di avvio.
- Repository: `gporsini/gpo-kanban`; ramo operativo remoto: `main`.
- Commit di partenza osservato: `c5053babba5b550cba43eb4e89fbb266710d89dd`.
- Commit di inizializzazione: il commit che introduce questo documento; ricavare lo SHA dalla cronologia Git, senza confonderlo con quello di partenza.
- Versione stabile: nessuna.
- Versione in sviluppo: non assegnata.
- Implementazione applicativa: assente nel repository verificato.
- Accesso remoto durante l'inizializzazione: verificato tramite GitHub.
- Clone di lavoro: accessibile in `~/Documenti/GitHub/gpo-kanban`. Prima dell'aggiornamento per lo scouting, `main` e il riferimento locale `origin/main` coincidevano al commit `9ffa57594387ff63f2508bf39c182bf7224434f4` con albero di lavoro pulito.
- Verifica diretta del remoto via Git: mancata risoluzione di `github.com` durante l'aggiornamento per lo scouting.
- Processo: adozione documentale di GPO Development, origine in [registro-decisioni.md](registro-decisioni.md).

## Piano e autorizzazioni
- Piano di sviluppo: [0.1.0 approvato](releases/0.1.0/piano.md) il 26 novembre 2026.
- Decisioni sulla persistenza approvate: [formato Markdown](formato-markdown.md) e [gestione delle modifiche esterne](registro-decisioni.md#dec-008--modifiche-esterne-e-autosalvataggio).
- Ripresa prevista nella settimana successiva. Autorizzazione all'avvio dello sviluppo in attesa.
- Mandato di inizializzazione: inizializzare il repository remoto con le regole GPO Development, inclusa la registrazione dei documenti. Il consolidamento successivo è documentale e locale.
- Pubblicazione di una release e installazione: non autorizzate con questo incarico.

## Roadmap

| Versione | Contenuto |
|---|---|
| 0.1.0 | Modello dati e formato Markdown, tre colonne e schede multiple, creazione, modifica ed eliminazione delle attività, inserimento rapido in colonna (CR-001), colori e checklist, trascinamento con indicatore, compressione ed espansione, autosalvataggio sicuro, Annulla/Ripristina e guida operativa. |
| 0.2.0 | Archivio, ricerca, duplicazione, completamento dei menu contestuali, file recenti e ripristino della sessione. |
| 1.0.0 | Requisiti residui, rifinitura dell'interfaccia, correzioni emerse dall'uso, collaudo complessivo, installazione e integrazione con Fedora GNOME. |

Il piano 0.1.0 è approvato e include una verifica della leggibilità del diff Markdown. I contenuti delle versioni 0.2.0 e 1.0.0 restano proposte. Le CR-002, CR-003 e CR-004 restano da assegnare a una release.

## Verifiche e limiti
- Verifica documentale: coerenza dei riferimenti interni e assenza di errori di spaziatura nei documenti preparati.
- Revisione indipendente: non eseguita.
- L1/L2/L3/L4 applicativi: non applicabili a questa inizializzazione, poiché non contiene codice eseguibile o una candidata applicativa.
- Adozione locale: lettura da CLI e VS Code e disponibilità del clone centrale da verificare sul computer dell'utente.
- Nessun collaudo funzionale, rilascio o installazione dichiarato.

## Attività residue e prossimo passo
1. Verificare lo stato attuale del remoto GitHub quando raggiungibile.
2. Verificare che CLI e VS Code leggano AGENTS.md e accedano alle procedure centrali.
3. Acquisire l'autorizzazione all'avvio e, dopo il via, registrare lo SHA di base prima dell'implementazione.

Riferimenti: [backlog](backlog.md), [requisiti](requisiti.md), [architettura](architettura.md), [decisioni](registro-decisioni.md). I futuri documenti di release seguiranno `docs/releases/x.y.z/`.
