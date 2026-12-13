# Changelog

## Android 0.4.0 — 2026-12-13

- Usa frecce più leggibili per riordinare le attività e spostarle tra colonne adiacenti.
- Comprimi o espandi la checklist di ogni scheda, anche se vuota.
- Elimina un’attività dopo aver confermato il titolo e salva l’eliminazione tramite bozza.
- I messaggi identificano il NAS come destinatario e indicano come recuperare una bozza prima e dopo l’accodamento.

## Android 0.3.0 — 2026-12-12

- Riunisce i comandi in un solo menu e mantiene accessibili i recuperi delle bozze.
- Mostra versione e licenza GPL v3 in Info, anche offline.
- Estende il colore a tutta la scheda e permette di riordinare le attività nella stessa colonna con le frecce.

## Fedora 0.7.0 — 2026-12-12

- Unico coordinatore NAS per più coppie Board/Scambio, bozze locali recuperabili e richiesta di associazione dal menu Strumenti.

## Fedora 0.6.0 — 2026-12-11

- Ricorda l’ultima cartella di apertura e inizializza Board e Scambio dal menu Strumenti.

## Android 0.2.0 — 2026-12-11

- Aggiunge il menu mobile, l’icona Fedora e la modifica di colori e checklist.

## 0.5.0 — 2026-12-11

- Avvio e arresto del coordinatore Android–Fedora dal menu Strumenti, con indicazione dell’esito e memoria dell’ultima cartella Board selezionata.

## Android 0.1.0 — 2026-12-11

- Consulta e modifica offline una board Markdown alla volta. Crea e modifica attività, aggiorna le checklist e sposta le attività tra colonne.
- Invia le bozze via Syncthing al coordinatore Fedora, che aggiorna la board condivisa e conserva le versioni in caso di conflitto.

## 0.4.0 — 2026-12-07
- Incolla un elenco di titoli nella colonna scelta con un solo passaggio di Annulla/Ripristina.
- Duplica una scheda con descrizione, colore, checklist e scadenza dal menu con i tre puntini.

## 0.3.1 — 2026-12-06
- Migliorato il trascinamento aggiornando solo le colonne coinvolte.
- Ripristinato lo sfondo bianco delle colonne e il contrasto dei titoli anche con palette scura.


## 0.3.0 — 2026-12-06
- Scadenze facoltative nelle attività, visibili anche a scheda compressa e conservate nel Markdown.
- Apertura della scheda con Invio e spostamento tra colonne con Ctrl+Maiusc+←/→.
- File → Recenti conserva l’elenco delle board tra gli avvii.

## 0.2.0 — 2026-12-04
- Archivio nello stesso Markdown, con archiviazione da Done, ripristino e cronologia.
- Ricerca nella board attiva, conteggi per colonna e menu Info.
- Installazione per utente e lanciatore GNOME su Fedora.

## 0.1.0 — 2026-12-03
- Board Markdown in schede, inserimento rapido, modifica delle attività, colori e checklist, trascinamento e compressione.
- Salvataggio automatico atomico, recupero dopo modifiche esterne, Annulla/Ripristina e guida in-app.

## Inizializzazione — 2026-11-26
- Inizializzazione documentale del repository e adozione del processo GPO Development.
- Registrazione dei requisiti espliciti disponibili e delle decisioni ancora aperte.
- Nessuna versione applicativa o release pubblicata con questa inizializzazione.
- Consolidamento dei requisiti approvati nel brainstorming, dello stack Python/PySide6 e delle decisioni sul primo salvataggio e sul ripristino dall'archivio.
- Registrazione delle quattro CR approvate dopo lo scouting Linux e del criterio di leggibilità del diff Markdown.
- Registrazione dell'approvazione del formato Markdown e della sospensione dell'autosalvataggio in caso di modifiche esterne.
