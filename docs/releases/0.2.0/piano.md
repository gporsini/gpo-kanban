# Piano release 0.2.0 — GPO Kanban

**Approvazione del piano** 3 dicembre 2026, [DEC-013](../../registro-decisioni.md#dec-013--approvazione-del-piano-020). Perimetro esteso alla CR-006 il 4 dicembre 2026, [DEC-014](../../registro-decisioni.md#dec-014--inclusione-della-cr-006-nella-020).

**Autorizzazione all’avvio** 4 dicembre 2026, [DEC-015](../../registro-decisioni.md#dec-015--avvio-della-020). Base locale del ramo `release/0.2`: `dcc6e3f0ad0937302a9a1f7e035f27557a2be5e4`.

## Obiettivo

Ritrovare le attività in una board e liberare la colonna **Done** conservando lo storico nello stesso file Markdown.

Uniformare l’installazione per utente su Fedora e consentire l’avvio dal menu GNOME indipendentemente dal clone.

## Perimetro e criteri di accettazione

| Riferimento | Intervento | Criteri di accettazione | Dipendenze |
|---|---|---|---|
| REQ-011, REQ-010 | Archivio nel file della board con comando contestuale in **Done**, comando per archiviare tutte le attività in **Done** e finestra per consultare l’archivio e ripristinare le attività. | Archiviare una scheda e poi tutte quelle rimaste in **Done**. Verificare che ricompaiano nell’archivio con titolo, descrizione, colore e checklist. Ripristinare una scheda in **Done**. Provare Annulla e Ripristina per ciascuna operazione e riaprire la board per verificare lo stato salvato. | Formato Markdown, persistenza e cronologia per board. |
| REQ-015 | Ricerca con `Ctrl+F` in titoli, descrizioni e voci delle checklist delle tre colonne della board attiva. | Con due board aperte, trovare nella board attiva una corrispondenza per ciascuno dei tre campi. Verificare che i risultati riguardino le tre colonne della scheda attiva e che includano le attività compresse. | Modello delle attività e scheda attiva. |
| REQ-018, CR-003 | Conteggio delle attività nelle intestazioni di **To Do**, **In Progress** e **Done**. | Controllare i totali dopo lo spostamento tra colonne, l’archiviazione e il ripristino, anche con i riquadri compressi. | Modello della board e archivio. |
| CR-005 | Menu **Info**, separato e dopo **Aiuto**, con la voce **Informazioni su GPO Kanban…**. | La finestra mostra nome e versione dell’app avviata. La guida si apre da **Aiuto**. | Versione applicativa. |
| CR-006 | Rendere ripetibile e documentare l’installazione per utente in `${XDG_DATA_HOME:-$HOME/.local/share}/gpo-software/gpo-kanban/`, con lanciatore in `${XDG_DATA_HOME:-$HOME/.local/share}/applications/`. Verificare come è stata effettuata l’installazione esistente prima di migrarla. | Verificare una prima installazione e un aggiornamento dalla 0.1.0 su Fedora. GNOME mostra una sola voce ordinaria e avvia la versione installata indipendentemente dal clone. Board, preferenze e copie precedenti restano disponibili. Una board si apre dalla posizione originale. | Installazione utente e lanciatore GNOME. |

Duplicazione, ulteriori comandi contestuali, file recenti, ripristino della sessione, CR-002 e CR-004 sono rinviati. La ricerca riguarda le attività delle tre colonne.

## Ordine di lavoro

1. Integrare l’archivio nel modello Markdown, nella cronologia per board e nella persistenza. Conservare la leggibilità dei diff e la gestione già approvata delle modifiche esterne.
2. Aggiungere i comandi e la finestra dell’archivio, la ricerca nella board attiva e i conteggi delle tre colonne.
3. Aggiungere il menu **Info** e aggiornare la guida.
4. Verificare l’installazione della 0.1.0, predisporre e documentare la procedura di installazione e aggiornamento, quindi completare revisione e collaudo.

Candidata accettata in L4 sul ramo `release/0.2`: `d34734b1f28379a8b145171dcdf820c0a823041e`. [Pubblicata il 4 dicembre 2026](https://github.com/gporsini/gpo-kanban/releases/tag/v0.2.0), come autorizzato in [DEC-017](../../registro-decisioni.md#dec-017--pubblicazione-della-020). [Rapporto di collaudo](collaudo.md#accettazione-funzionale-l4)

## Collaudo

| Livello | Prove previste |
|---|---|
| L1 | Regressione sul modello e sulla persistenza. Verificare archiviazione singola e collettiva, ripristino in **Done**, contenuto delle schede, Annulla/Ripristina e riapertura di file della 0.1.0, inclusi quelli con `## Archive` già presente. Verificare che un conflitto da modifica esterna sospenda l’autosalvataggio come previsto. |
| L2 | Su Fedora, aprire una board della 0.1.0 e verificare archiviazione, ripristino e riapertura. Controllare con Git che il diff Markdown mostri i blocchi spostati e conservi intatte le parti estranee all’operazione. Provare una prima installazione e un aggiornamento dalla 0.1.0. Verificare i percorsi e la conservazione di board, preferenze e copie precedenti. |
| L3 | Su Fedora GNOME/Wayland, provare i comandi e la finestra dell’archivio, la ricerca su due board, i conteggi, il menu **Info** e la guida. Verificare che il menu GNOME presenti una sola voce ordinaria, avvii la versione installata indipendentemente dal clone e permetta di aprire una board dalla posizione originale. |
| L4 | Accettazione funzionale del Product Owner sulla candidata identificata dallo SHA, dopo il collaudo tecnico. |

Aggiornare guida, specifica Markdown, istruzioni di installazione nel README e note di rilascio durante lo sviluppo. Registrare ramo, SHA, ambiente ed esiti nel rapporto di collaudo.
