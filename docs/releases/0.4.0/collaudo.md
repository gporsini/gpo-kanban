# Rapporto di collaudo 0.4.0 — GPO Kanban

Candidata 0.4.0 del 7 dicembre 2026 sul ramo locale `release/0.4`, SHA `c984c28c507c69ab705b9f4bf11cd3ac4c3eee91`. Base `c9dd908fc7257d328445356ce4d86c1ab9a4190f`. Suite e prova degli appunti Wayland eseguite dal commit della candidata.

Ambiente Fedora Workstation 45, Python 3.15.2, PySide6 e Qt Wayland 6.11.2, GNOME Shell 51.1. Le prove hanno usato file e preferenze temporanei.

| Livello | Prova | Esito | Evidenza |
|---|---|---|---|
| L1 | CR-004, CR-012 e regressioni | OK | 35 test offscreen e 35 su Wayland. Verificati ordine, righe vuote, scadenza, dati e identità della copia, modifica indipendente, Annulla/Ripristina e persistenza. |
| L2 | Compatibilità con la 0.3.1 | OK | Aperta su Fedora una copia della board di esempio estratta dal tag `v0.3.1`. Usati entrambi i comandi e riaperta la board. Verificati ordine, colonne, scheda duplicata e diff Markdown con sole aggiunte. Scadenza e checklist verificate anche nel test di persistenza con una board preesistente. |
| L2 | Primo salvataggio | OK | Su una nuova board la prova con elenco vuoto lascia intatto lo stato. Il primo elenco con titoli chiede il percorso una sola volta e viene salvato nella colonna scelta. |
| L3 | Comandi con due board aperte | OK | Automazione Qt su GNOME/Wayland con pulsante della colonna e azione del menu della scheda. Entrambi i comandi agiscono nella board e colonna attese. Il test fornisce il testo per l’incolla dagli appunti tramite mock. |
| L3 | Appunti Wayland e incolla nei campi di testo | OK | Con due board aperte in una sessione Mutter isolata, trasferito testo da `wl-copy` all’applicazione. `Ctrl+V` ha incollato nel campo di inserimento rapido. **Incolla elenco** ha salvato tre schede nell’ordine atteso e **Duplica** ha agito nella board attiva. Prova con eventi Qt simulati. |
| L3 | Prova manuale con tastiera e mouse fisici | Non eseguito | Il collaudo grafico tecnico è stato eseguito con automazione Qt su GNOME/Wayland e in una sessione Wayland isolata. |
| L4 | Accettazione del Product Owner | OK | Esito esplicito del 7 dicembre 2026 sulla candidata sopra indicata. [DEC-031](../../registro-decisioni.md#dec-031--accettazione-funzionale-della-040) |

Comandi usati per la suite

```bash
QT_QPA_PLATFORM=offscreen python3 -m unittest discover -s tests -q
QT_QPA_PLATFORM=wayland python3 -m unittest discover -s tests -q
```

## Definition of Done

- [x] Requisiti implementati nel clone di lavoro.
- [x] Criteri di accettazione soddisfatti sulla candidata identificata, con esito L4 positivo.
- [x] Test automatici e regressioni superati.
- [x] Revisione indipendente eseguita sulle modifiche locali.
- [x] README, guida utente, guida in-app e note di rilascio aggiornati.
- [x] Formato Markdown verificato con i test di persistenza. La specifica esistente resta applicabile.
- [x] Dipendenze previste verificate nell’ambiente di prova.
- [x] Backlog e stato progetto aggiornati.
- [x] Perimetro verificato nel diff, con `git diff --check` superato.
- [x] Nessun difetto rilevato nelle prove eseguite. Modalità ed esiti delle prove riportati nella tabella.

## Revisione indipendente del 7 dicembre 2026

Esaminato il diff di CR-004 e CR-012 sulla base indicata sopra. Nessun difetto rilevato. Rieseguiti i 35 test offscreen. Una prova aggiuntiva di serializzazione e rilettura ha verificato la duplicazione dell’ultima scheda con checklist in un file senza terminatore finale e il successivo inserimento di titoli con cancelletto e barra inversa, sia con LF sia con CRLF.

Il Product Owner ha confermato l’esito positivo della revisione e autorizzato il commit locale in [DEC-030](../../registro-decisioni.md#dec-030--revisione-e-commit-della-candidata-040).

## Accettazione funzionale L4

Il 7 dicembre 2026 il Product Owner ha risposto «Confermo tutto OK» alla consegna per l’L4 delle CR-004 e CR-012 sulla candidata `c984c28c507c69ab705b9f4bf11cd3ac4c3eee91` del ramo locale `release/0.4`. La conferma si riferisce all’esito funzionale complessivo. [DEC-031](../../registro-decisioni.md#dec-031--accettazione-funzionale-della-040)

## Verifica della pubblicazione

Il 7 dicembre 2026 la GitHub Release e il tag `v0.4.0` sono stati verificati. L’archivio sorgente scaricato corrisponde al tag `60cbeaf73ab01f1dc15e81d67790fd294e91ad5f` e i 35 test passano offscreen dall’archivio.

## Verifica dell’installazione su Fedora

Il 7 dicembre 2026 installata la 0.4.0 dal tag `v0.4.0` nel profilo personale, in `~/.local/share/gpo-software/gpo-kanban/releases/0.4.0-78fecdbd8a0ed771`. Gli otto file installati corrispondono al tag e la versione dichiarata è 0.4.0. Il lanciatore utente passa `desktop-file-validate`, punta alla nuova copia ed è l’unica voce con nome GPO Kanban individuata nelle cartelle delle applicazioni utente e di sistema. Avvio della copia indicata dal lanciatore verificato su Wayland, con processo attivo per tre secondi. Conservati la copia 0.3.1 e il lanciatore precedente nella cartella di riserva.
