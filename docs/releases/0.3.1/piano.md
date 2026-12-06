# Piano release 0.3.1 — GPO Kanban

**Approvazione del piano** 6 dicembre 2026, [DEC-024](../../registro-decisioni.md#dec-024--approvazione-del-piano-031).

**Autorizzazione all’avvio** 6 dicembre 2026, [DEC-025](../../registro-decisioni.md#dec-025--avvio-della-031).

## Obiettivo

Verificare il rallentamento del trascinamento segnalato nella 0.3.0, correggerlo se riproducibile e ripristinare lo sfondo bianco della board.

## Perimetro e criteri di accettazione

| CR | Intervento e dipendenze | Criteri di accettazione |
|---|---|---|
| [CR-011](../../backlog.md#cr-011--verificare-la-fluidità-del-trascinamento) | Confrontare 0.2.0 e 0.3.0 su Fedora GNOME/Wayland con mouse e board identiche per ciascun confronto. Individuare se il ritardo compare durante il movimento o al rilascio. Correggerlo se riproducibile. Dipende da trascinamento e indicatore di inserimento (REQ-004). | Ripetere riordino nella stessa colonna e spostamento tra colonne usando una board con poche attività e una popolata. Se c’è una correzione, confermare che l’indicatore blu si aggiorni senza il ritardo osservato e che il rilascio posizioni la scheda nel punto indicato. Registrare versioni, ambiente, condizioni ed esito del confronto. |
| [CR-010](../../backlog.md#cr-010--ripristinare-lo-sfondo-bianco-della-board) | Ripristinare il bianco nell’area delle tre colonne dietro le schede (REQ-002). | Su Fedora GNOME verificare lo sfondo bianco su una board vuota e una popolata, con testi leggibili e colori personalizzati delle schede conservati. |

Se il rallentamento non si riproduce, la 0.3.1 può uscire con il ripristino dello sfondo. Registrare le prove nel rapporto di collaudo e riportare la CR-011 ad **APERTA** nel backlog. Una correzione del trascinamento entra in release dopo verifica sulla candidata.

## Ordine di lavoro

1. Riprodurre il rallentamento con le versioni pubblicate, prima di modificare la vista della board.
2. Se riproducibile, individuare e correggere la causa. Ripetere le prove mirate.
3. Ripristinare lo sfondo bianco e ripetere le verifiche di trascinamento sulla candidata complessiva.
4. Completare revisione e collaudo. Aggiornare le note di rilascio con gli interventi effettivamente verificati.

Ramo locale `hotfix/0.3.1`, base `29d9f0dc82226cf1e01fc2d18f840584696b8c2f`. Candidata `b2fafd4fafbfe4901cd3d024f2caeb4959a25415`. Il rallentamento al rilascio è stato riprodotto e la correzione rientra nella candidata insieme allo sfondo bianco. [Rapporto di collaudo](collaudo.md)

La seconda revisione indipendente ha confermato il ripristino del contrasto con palette scura, sia a scheda selezionata sia deselezionata. [Accettazione L4](collaudo.md#accettazione-funzionale-l4) acquisita il 6 dicembre sulla candidata `b2fafd4fafbfe4901cd3d024f2caeb4959a25415`. Pubblicazione in attesa di autorizzazione.

## Collaudo

| Livello | Prove previste |
|---|---|
| L1 | Eseguire la suite di regressione e le verifiche mirate sulle parti modificate. |
| L2 | Su Fedora, aprire board esistenti, riordinare e spostare attività, salvare e riaprire. Verificare ordine, colonne e colori, oltre al funzionamento di Annulla/Ripristina. |
| L3 | Su Fedora GNOME/Wayland, provare con il mouse il trascinamento e il rilascio secondo la CR-011. Verificare lo sfondo, la leggibilità e i colori secondo la CR-010. |
| L4 | Accettazione funzionale del Product Owner sulla candidata identificata dallo SHA, dopo il collaudo tecnico. |

Registrare ramo, SHA, ambiente ed esiti nel rapporto di collaudo. [Consolidamento e pubblicazione](../../registro-decisioni.md#dec-027--consolidamento-e-pubblicazione-della-031) autorizzati il 6 dicembre.

[Release 0.3.1](https://github.com/gporsini/gpo-kanban/releases/tag/v0.3.1) pubblicata il 6 dicembre 2026. Tag `v0.3.1` su `e8cd4a00e227bd5016d04b737155f3acd8429ca6`. L’archivio sorgente scaricato corrisponde al tag; i 32 test passano dall’archivio.
