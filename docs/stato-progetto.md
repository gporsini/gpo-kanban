# Stato progetto — GPO Kanban

Aggiornato: 26 novembre 2026, ChatGPT.

## Situazione
- Fase: requisiti del brainstorming consolidati nella documentazione.
- Repository: `gporsini/gpo-kanban`; ramo operativo remoto: `main`.
- Commit di partenza osservato: `c5053babba5b550cba43eb4e89fbb266710d89dd`.
- Commit di inizializzazione: il commit che introduce questo documento; ricavare lo SHA dalla cronologia Git, senza confonderlo con quello di partenza.
- Versione stabile: nessuna.
- Versione in sviluppo: non assegnata.
- Implementazione applicativa: assente nel repository verificato.
- Accesso remoto durante l'inizializzazione: verificato tramite GitHub.
- Clone di lavoro: accessibile in `~/Documenti/GitHub/gpo-kanban`. Prima del consolidamento, `main` e il riferimento locale `origin/main` coincidevano al commit `81ac70922f0971cee2204ae75e36095aa1aa41bf` con albero di lavoro pulito. La verifica diretta del remoto via Git non è riuscita per mancata risoluzione di `github.com`.
- Processo: adozione documentale di GPO Development, origine in [registro-decisioni.md](registro-decisioni.md).

## Piano e autorizzazioni
- Piano di sviluppo registrato: nessuno.
- Approvazione di un piano di sviluppo: non attestata da un documento disponibile.
- Autorizzazione all'avvio dello sviluppo: non concessa con questa inizializzazione.
- Mandato di inizializzazione: inizializzare il repository remoto con le regole GPO Development, inclusa la registrazione dei documenti. Il consolidamento successivo è documentale e locale.
- Pubblicazione di una release e installazione: non autorizzate con questo incarico.

## Roadmap proposta nel brainstorming

| Versione proposta | Contenuto indicativo |
|---|---|
| 0.1.0 | Modello dati e formato Markdown, tre colonne e schede multiple, creazione, modifica ed eliminazione delle attività, colori e checklist, trascinamento con indicatore, compressione ed espansione, autosalvataggio sicuro, Annulla/Ripristina e guida operativa. |
| 0.2.0 | Archivio, ricerca, duplicazione, completamento dei menu contestuali, file recenti e ripristino della sessione. |
| 1.0.0 | Requisiti residui, rifinitura dell'interfaccia, correzioni emerse dall'uso, collaudo complessivo, installazione e integrazione con Fedora GNOME. |

La roadmap è in attesa di approvazione. Il piano della prima release deve ancora essere preparato.

## Verifiche e limiti
- Verifica documentale: coerenza dei riferimenti interni e assenza di errori di spaziatura nei documenti preparati.
- Revisione indipendente: non eseguita.
- L1/L2/L3/L4 applicativi: non applicabili a questa inizializzazione, poiché non contiene codice eseguibile o una candidata applicativa.
- Adozione locale: lettura da CLI e VS Code e disponibilità del clone centrale da verificare sul computer dell'utente.
- Nessun collaudo funzionale, rilascio o installazione dichiarato.

## Attività residue e prossimo passo
1. Verificare lo stato attuale del remoto GitHub quando raggiungibile.
2. Verificare che CLI e VS Code leggano AGENTS.md e accedano alle procedure centrali.
3. Definire i dettagli ancora aperti in [requisiti.md](requisiti.md), organizzare le CR e preparare il piano della prima release.
4. Ottenere approvazione del piano e autorizzazione all'avvio prima di implementare.

Riferimenti: [backlog](backlog.md), [requisiti](requisiti.md), [architettura](architettura.md), [decisioni](registro-decisioni.md). I futuri documenti di release seguiranno `docs/releases/x.y.z/`.
