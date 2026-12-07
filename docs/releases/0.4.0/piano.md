# Piano release 0.4.0 — GPO Kanban

**Approvazione del piano** 6 dicembre 2026, [DEC-028](../../registro-decisioni.md#dec-028--approvazione-del-piano-040).

**Autorizzazione all’avvio** 7 dicembre 2026, [DEC-029](../../registro-decisioni.md#dec-029--avvio-della-040).

## Obiettivo

Creare più attività da un elenco di testo e riutilizzare una scheda già compilata come base per una nuova attività.

## Perimetro e criteri di accettazione

| CR | Intervento | Criteri di accettazione | Dipendenze |
|---|---|---|---|
| [CR-004](../../backlog.md#cr-004--incolla-elenco-come-attività) | Con un comando esplicito, incollare il testo nella colonna scelta. Ogni riga non vuota diventa il titolo di una scheda, nell’ordine di origine. | Incollare tre titoli e una riga vuota. Verificare che compaiano tre schede nella colonna scelta, in ordine. Un solo **Annulla** le rimuove tutte e un solo **Ripristina** le reinserisce. Con un elenco vuoto la board resta intatta. | Inserimento rapido (CR-001), Annulla/Ripristina (REQ-010). |
| [CR-012](../../backlog.md#cr-012--duplicare-una-scheda) | Aggiungere **Duplica** al menu contestuale delle schede. Inserire una copia indipendente subito sotto l’originale, nella stessa colonna. | Duplicare una scheda con titolo, descrizione, colore, checklist con spunte e scadenza. Verificare che la copia conservi questi dati e che modificarla lasci intatto l’originale. Verificare **Annulla** e **Ripristina** della duplicazione. | Menu contestuale (REQ-007), Annulla/Ripristina (REQ-010), scadenze (CR-008). |

## Ordine di lavoro

1. Integrare l’incolla da elenco nel flusso di creazione delle attività, con un’unica operazione per Annulla/Ripristina.
2. Integrare la duplicazione nel menu contestuale. Riutilizzare i flussi di salvataggio e aggiornamento della board.
3. Eseguire revisione e collaudo. Aggiornare la guida e le note di rilascio.

Ramo locale `release/0.4`, base `c9dd908fc7257d328445356ce4d86c1ab9a4190f`. Candidata `c984c28c507c69ab705b9f4bf11cd3ac4c3eee91`, con revisione confermata in [DEC-030](../../registro-decisioni.md#dec-030--revisione-e-commit-della-candidata-040).

## Collaudo

| Livello | Prove previste |
|---|---|
| L1 | Verificare ordine delle righe, righe vuote, copia indipendente, Annulla/Ripristina ed eseguire la suite di regressione. |
| L2 | Su Fedora, aprire board della 0.3.1, usare entrambi i comandi e riaprire i file. Verificare ordine, colonne e dati salvati, inclusi checklist e scadenza. Verificare la richiesta del percorso alla prima modifica di una board nuova. |
| L3 | Su Fedora GNOME/Wayland, provare entrambi i comandi con due board aperte. Verificare che agiscano nella board e colonna attese e che il normale incolla nei campi di testo continui a funzionare. |
| L4 | Accettazione funzionale del Product Owner sulla candidata identificata dallo SHA, dopo il collaudo tecnico. |

Le verifiche tecniche e la prova con appunti Wayland sono documentate nel [rapporto di collaudo](collaudo.md). Il Product Owner ha accettato la candidata in [L4](collaudo.md#accettazione-funzionale-l4) il 7 dicembre 2026. La release 0.4.0 è stata pubblicata il 7 dicembre 2026 con tag `v0.4.0` su `60cbeaf73ab01f1dc15e81d67790fd294e91ad5f`.
