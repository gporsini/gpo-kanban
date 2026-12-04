# Collaudo — GPO Kanban 0.2.0

- Prima candidata applicativa: `d5a9cda7fe63994058c30a7875a277b0695e22ab`, ramo locale `release/0.2`, versione 0.2.0.
- Base: `dcc6e3f0ad0937302a9a1f7e035f27557a2be5e4`.
- Ambiente del 4 dicembre 2026: Fedora Workstation 45, GNOME Shell 51.1, Wayland, Python 3.15.2 e PySide6 6.11.2. Installazioni di prova in directory XDG temporanee.

Le righe L1–L3 della tabella documentano le prove sulla prima candidata. Il completamento di L3 sulla candidata corretta è riportato più avanti.

| Livello | Prova | Esito ed evidenza |
|---|---|---|
| L1 | Regressione automatica | **OK**, 23 test con `python3 -m unittest discover -s tests -v` sia offscreen sia con `QT_QPA_PLATFORM=wayland`. |
| L1 | Archivio, cronologia e persistenza | **OK**. Archiviazione singola e collettiva, ripristino in Done, rilettura di archivi 0.1.0, conservazione del blocco con colore, descrizione e checklist, Annulla/Ripristina e sospensione dell'autosalvataggio dopo una modifica esterna. Un archivio preesistente non conforme viene conservato integralmente. |
| L2 | Board 0.1.0 e diff Markdown | **OK**. Una board basata sull'esempio del tag 0.1.0 si apre con entrambe le versioni. Archiviazione, salvataggio, ripristino e riapertura verificati su Fedora. `git diff --no-index` e confronto esatto del risultato confermano che l'operazione inserisce l'intestazione Archive e ricolloca il blocco senza riscrivere il resto. |
| L2 | Prima installazione e aggiornamento dalla 0.1.0 | **OK** in profili temporanei. Il codice della 0.1.0 installata corrisponde al tag ed è avviato da `~/.local/opt/gpo-kanban/0.1.0/gnome-launch.py`. Provati il caso pulito e l'aggiornamento da copie del pacchetto e del lanciatore esistenti. In entrambi i casi due esecuzioni del comando lasciano una copia 0.2.0 e un solo lanciatore. Verificati backup del vecchio lanciatore, integrità della copia 0.1.0, di una preferenza di prova e della board, apertura della board dalla posizione originale da parte della copia installata e avvio fuori dal clone. |
| L3 | Interfaccia e guida su Wayland | **OK** per le prove automatizzate Qt. Verificati ricerca nei tre campi su due board con riquadri compressi, conteggi, archivio, ripristino, menu Info, guida e regressioni. |
| L3 | Lanciatore su Wayland | **OK** per validazione del file desktop e avvio tramite GIO della copia installata in entrambi i profili. **Non eseguita** la prova interattiva di individuazione, avvio e apertura della board dal menu GNOME. |
| L4 | Accettazione funzionale | **OK** sulla candidata `d34734b1f28379a8b145171dcdf820c0a823041e`. [Esito del Product Owner](#accettazione-funzionale-l4). |

## Revisione indipendente del 4 dicembre 2026

Revisionato il diff da `dcc6e3f` alla candidata applicativa `d5a9cda`. Il successivo commit locale `7c472c0` aggiunge il rapporto di collaudo. Tutti i 23 test sono passati su Fedora 45 con Qt offscreen. In directory XDG temporanee, GIO ha avviato il lanciatore con l'argomento di prova `--version` da nove percorsi, inclusi nomi con spazi, virgolette e segni di percentuale. In tutti i casi la copia installata ha restituito la versione 0.2.0.

**Difetto di priorità media (REQ-001, REQ-011 e REQ-015).** Sulla stessa board, aprire e chiudere dieci volte la ricerca e dieci volte l'archivio. Dopo aver elaborato gli eventi Qt, incluse le cancellazioni differite, e richiesto la raccolta degli oggetti Python, `BoardView.findChildren(CardBrowser)` restituisce ancora 20 finestre nascoste. Ogni apertura trattiene una nuova finestra con i suoi widget e gli eventuali risultati. Correggere il ciclo di vita dei dialoghi e ripetere la prova verificando che il numero di finestre residenti rimanga limitato.

## Verifica della correzione

Nuova candidata applicativa: `d34734b1f28379a8b145171dcdf820c0a823041e`, ramo `release/0.2`. Qt distrugge le finestre di ricerca e archivio alla chiusura. La nuova prova automatica ha rilevato 20 finestre residue prima della correzione e nessuna dopo, ripetendo dieci aperture e chiusure per ciascuna finestra.

Su Fedora 45 sono passati tutti i 24 test sia in modalità offscreen sia su Wayland. Le prove d’installazione riportate sopra si riferiscono alla candidata precedente. La prova interattiva del menu GNOME sulla nuova candidata è riportata nella sezione di completamento L3.

## Seconda revisione indipendente del 4 dicembre 2026

Esaminata la correzione in `d34734b1f28379a8b145171dcdf820c0a823041e` sul ramo locale `release/0.2`. Tutti i 24 test sono passati sia offscreen sia su Wayland.

In una prova offscreen su una board temporanea sono state alternate 30 aperture della ricerca e 30 dell’archivio. I dettagli della scheda attesa sono comparsi in tutti i 60 casi. Le finestre sono state chiuse a turno con **Chiudi**, con **Esc** e con il comando di chiusura della finestra. Dopo la gestione delle cancellazioni differite Qt e la raccolta degli oggetti Python, la board conteneva zero dialoghi `CardBrowser` e tutti i 60 riferimenti deboli Python risultavano scaduti. Nell’ultima apertura, **Ripristina in Done** ha spostato la scheda nella colonna corretta anche nel file Markdown. La correzione supera la revisione indipendente.

## Completamento L3 del 4 dicembre 2026

**Esito L3: OK** sulla candidata `d34734b1f28379a8b145171dcdf820c0a823041e`, ramo `release/0.2`, su Fedora 45 con GNOME Shell e Mutter 51.1.

- **Interfaccia su Wayland: OK.** Ripetuti i 24 test Qt sul backend Wayland, inclusi ricerca su due board, conteggi, archivio, ripristino, ciclo di vita delle finestre, menu Info e guida.
- **Menu GNOME e apertura della board: OK.** In un GNOME Shell Wayland con schermo virtuale e profilo XDG temporaneo, la griglia delle applicazioni mostrava una sola voce **GPO Kanban**. L’attivazione da tastiera dell’icona ha aperto una finestra Wayland. Il comando del processo puntava alla copia della 0.2.0 installata nel profilo temporaneo, fuori dal clone. Con `Ctrl+O` è stato aperto il Markdown dalla posizione in cui era stato creato. La schermata mostra la scheda **Board originale L3** e le attività attese. La prova ha usato input da tastiera automatizzato.

## Accettazione funzionale L4

**Esito L4: OK.** Il 4 dicembre 2026, dopo il completamento di L3, il Product Owner ha accettato esplicitamente la candidata `d34734b1f28379a8b145171dcdf820c0a823041e` del ramo locale `release/0.2` con «Accetto la candidata, consolida». L’accettazione è registrata in [DEC-016](../../registro-decisioni.md#dec-016--accettazione-funzionale-della-020).
