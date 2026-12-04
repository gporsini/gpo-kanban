# Collaudo — GPO Kanban 0.2.0

- Candidata applicativa: `d5a9cda7fe63994058c30a7875a277b0695e22ab`, ramo locale `release/0.2`, versione 0.2.0.
- Base: `dcc6e3f0ad0937302a9a1f7e035f27557a2be5e4`.
- Ambiente del 4 dicembre 2026: Fedora Workstation 45, GNOME Shell 51.1, Wayland, Python 3.15.2 e PySide6 6.11.2. Installazioni di prova in directory XDG temporanee.

| Livello | Prova | Esito ed evidenza |
|---|---|---|
| L1 | Regressione automatica | **OK**, 23 test con `python3 -m unittest discover -s tests -v` sia offscreen sia con `QT_QPA_PLATFORM=wayland`. |
| L1 | Archivio, cronologia e persistenza | **OK**. Archiviazione singola e collettiva, ripristino in Done, rilettura di archivi 0.1.0, conservazione del blocco con colore, descrizione e checklist, Annulla/Ripristina e sospensione dell'autosalvataggio dopo una modifica esterna. Un archivio preesistente non conforme viene conservato integralmente. |
| L2 | Board 0.1.0 e diff Markdown | **OK**. Una board basata sull'esempio del tag 0.1.0 si apre con entrambe le versioni. Archiviazione, salvataggio, ripristino e riapertura verificati su Fedora. `git diff --no-index` e confronto esatto del risultato confermano che l'operazione inserisce l'intestazione Archive e ricolloca il blocco senza riscrivere il resto. |
| L2 | Prima installazione e aggiornamento dalla 0.1.0 | **OK** in profili temporanei. Il codice della 0.1.0 installata corrisponde al tag ed è avviato da `~/.local/opt/gpo-kanban/0.1.0/gnome-launch.py`. Provati il caso pulito e l'aggiornamento da copie del pacchetto e del lanciatore esistenti. In entrambi i casi due esecuzioni del comando lasciano una copia 0.2.0 e un solo lanciatore. Verificati backup del vecchio lanciatore, integrità della copia 0.1.0, di una preferenza di prova e della board, apertura della board dalla posizione originale da parte della copia installata e avvio fuori dal clone. |
| L3 | Interfaccia e guida su Wayland | **OK** per le prove automatizzate Qt. Verificati ricerca nei tre campi su due board con riquadri compressi, conteggi, archivio, ripristino, menu Info, guida e regressioni. |
| L3 | Lanciatore su Wayland | **OK** per validazione del file desktop e avvio tramite GIO della copia installata in entrambi i profili. **Non eseguita** la prova interattiva di individuazione, avvio e apertura della board dal menu GNOME. |
| L4 | Accettazione funzionale | **Non eseguita**. Serve l'esito esplicito del Product Owner dopo il completamento del collaudo tecnico. |

L'autore ha verificato il diff. La revisione indipendente e il completamento di L3 precedono l'accettazione. La pubblicazione e l'installazione nel profilo personale richiedono autorizzazioni distinte.
