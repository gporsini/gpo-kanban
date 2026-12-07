# Rapporto di collaudo 0.4.0 — GPO Kanban

Prove del 7 dicembre 2026 sul ramo locale `release/0.4`, con le modifiche nel clone di lavoro. Lo SHA `c9dd908fc7257d328445356ce4d86c1ab9a4190f` identifica la base. Lo SHA della candidata sarà registrato dopo il commit autorizzato.

Ambiente Fedora Workstation 45, Python 3.15.2, PySide6 e Qt Wayland 6.11.2, GNOME Shell 51.1. Le prove hanno usato file e preferenze temporanei.

| Livello | Prova | Esito | Evidenza |
|---|---|---|---|
| L1 | CR-004, CR-012 e regressioni | OK | 35 test offscreen e 35 su Wayland. Verificati ordine, righe vuote, scadenza, dati e identità della copia, modifica indipendente, Annulla/Ripristina e persistenza. |
| L2 | Compatibilità con la 0.3.1 | OK | Aperta su Fedora una copia della board di esempio estratta dal tag `v0.3.1`. Usati entrambi i comandi e riaperta la board. Verificati ordine, colonne, scheda duplicata e diff Markdown con sole aggiunte. Scadenza e checklist verificate anche nel test di persistenza con una board preesistente. |
| L2 | Primo salvataggio | OK | Su una nuova board la prova con elenco vuoto lascia intatto lo stato. Il primo elenco con titoli chiede il percorso una sola volta e viene salvato nella colonna scelta. |
| L3 | Comandi con due board aperte | OK | Automazione Qt su GNOME/Wayland con pulsante della colonna e azione del menu della scheda. Entrambi i comandi agiscono nella board e colonna attese. Il test fornisce il testo per l’incolla dagli appunti tramite mock. |
| L3 | Incolla nei campi di testo e prova interattiva | Non eseguito | `Ctrl+V` nel campo di inserimento rapido e **Incolla elenco** con il backend offscreen e gli appunti Qt verificati. Resta la prova interattiva su GNOME/Wayland con appunti di sistema. |
| L4 | Accettazione del Product Owner | Non eseguito | In attesa della candidata identificata dallo SHA e del completamento delle prove tecniche. |

Comandi usati per la suite

```bash
QT_QPA_PLATFORM=offscreen python3 -m unittest discover -s tests -q
QT_QPA_PLATFORM=wayland python3 -m unittest discover -s tests -q
```

## Definition of Done

- [x] Requisiti implementati nel clone di lavoro.
- [ ] Criteri di accettazione completati sulla candidata identificata.
- [x] Test automatici e regressioni superati.
- [x] Revisione indipendente eseguita sulle modifiche locali.
- [x] README, guida utente, guida in-app e note di rilascio aggiornati.
- [x] Formato Markdown verificato con i test di persistenza. La specifica esistente resta applicabile.
- [x] Dipendenze previste verificate nell’ambiente di prova.
- [x] Backlog e stato progetto aggiornati.
- [x] Perimetro verificato nel diff, con `git diff --check` superato.
- [x] Nessun difetto rilevato nelle prove eseguite. Prove residue riportate nella tabella.

## Revisione indipendente del 7 dicembre 2026

Esaminato il diff di CR-004 e CR-012 sulla base indicata sopra. Nessun difetto rilevato. Rieseguiti i 35 test offscreen. Una prova aggiuntiva di serializzazione e rilettura ha verificato la duplicazione dell’ultima scheda con checklist in un file senza terminatore finale e il successivo inserimento di titoli con cancelletto e barra inversa, sia con LF sia con CRLF.
