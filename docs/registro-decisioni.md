# Registro decisioni — GPO Kanban

| ID | Data | Oggetto | Stato | Riferimento approvazione |
|---|---|---|---|---|
| DEC-001 | 2026-11-26 | Adozione di GPO Development e inizializzazione del remoto | Approvata | Richiesta: «Inizializza il repo remoto con le regole di gpo-development» |
| DEC-002 | 2026-11-26 | Sottoattività come checklist interne | Approvata | Brainstorming: «Scelgo A: sottoattività come checklist interne.» |
| DEC-003 | 2026-11-26 | Perimetro funzionale e stack di GPO Kanban | Approvata | Approvazioni nel brainstorming, come riportate nell'estratto fornito dal Product Owner |
| DEC-004 | 2026-11-26 | Richiesta del percorso di una board nuova alla prima modifica | Approvata | Chiarimento del Product Owner: «Alla prima modifica» |
| DEC-005 | 2026-11-26 | Ripristino dall'archivio nella colonna Done | Approvata | Chiarimento del Product Owner: «L'attività torna in Done» |

## DEC-001 — Adozione di GPO Development
- Contesto: repository remoto con il solo README iniziale.
- Decisione: adottare istruzioni e procedure del repository centrale, con AGENTS.md specifico e documenti iniziali del progetto.
- Origine: `gporsini/gpo-development`, ramo `main`, commit `0b068315a87583f173fc9a01f6c1c4627c89c1cd`; modello `templates/AGENTS.md` e guida `docs/adozione.md`.
- Perimetro autorizzato: registrazione e commit dei documenti nel remoto. Nessuna implementazione applicativa, release o installazione.
- Conseguenze: consultare le regole centrali prima di operare; mantenere backlog, piano, stato e autorizzazioni coerenti.
- Verifica locale: clone dell'utente non accessibile; lettura delle istruzioni da CLI e VS Code non verificata in questa sessione.
- Documenti interessati: AGENTS.md, README, changelog e documentazione in docs/.
- Deroghe: nessuna introdotta.

## DEC-002 — Checklist interne
Le sottoattività appartengono alla scheda come checklist interne. La decisione non definisce ulteriori dettagli sul completamento delle attività o sul formato di persistenza.

## DEC-003 — Perimetro funzionale e stack

Il [documento dei requisiti](requisiti.md) raccoglie le decisioni funzionali del brainstorming. Lo stack approvato è Python con PySide6 e la persistenza è affidata a file Markdown autosufficienti. I principi progettuali sono descritti in [architettura.md](architettura.md). La roadmap è riportata come proposta nello [stato del progetto](stato-progetto.md).

## DEC-004 — Percorso di una board nuova

L'applicazione chiede dove salvare una board nuova alla prima modifica.

## DEC-005 — Ripristino dall'archivio

L'attività ripristinata dall'archivio torna nella colonna Done.
