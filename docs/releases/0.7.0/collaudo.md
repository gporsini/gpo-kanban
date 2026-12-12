# Fedora 0.7.0 — verifiche preliminari del 12 dicembre 2026

Working tree 0.7.0 sul ramo locale `release/0.7`, base `7036f3ecb0f92294227a0156e989dae128e42a42`, verificata anche su GitHub. Le prove preliminari precedono il commit della candidata. Android 0.2.0. Ambiente di prova su deeporange: Fedora 45, Python 3.15.2, PySide6 6.11.2.

| Livello | Prova | Esito ed evidenza |
|---|---|---|
| L1 | Regressione automatica | OK preliminare. 53 test offscreen e 53 su Wayland prima della CR-026. Coperti salvataggio locale, due repliche simulate, alternanza, conflitto e recupero copia, riapertura con bozza offline, ricevuta incoerente e richiesta di associazione scaduta. |
| L2 · CR-023 | Avvio automatico dopo spegnimento del NAS e replica sul telefono | Fattibilità OK sul prototipo, riferita dal Product Owner e corroborata verificando board e ricevute sulla replica. Prova sul pacchetto aggiornato non eseguita per decisione del Product Owner (DEC-060). [Prova su deepviolet](prova-nas.md#ripetizione-dopo-la-modifica-di-syncthing) |
| L2 · CR-024 | Salvataggio da deeporange su `Prova-NAS` con Syncthing e coordinatore prototipo su deepviolet | OK preliminare. Il salvataggio ha accodato la bozza lasciando il Markdown locale invariato fino alla replica. La riapertura ha recuperato la bozza. Due esiti applicati con replica verificata via SMB e su Fedora dopo 23,6 e 25,6 secondi. La seconda bozza ha ripristinato il contenuto iniziale byte per byte. |
| L2 · CR-024 | Replica da deeporange ad Android e ripresa dopo indisponibilità di deepviolet | Da eseguire. Alternanza e conflitto tra PC coperti in L1 con due repliche simulate (DEC-058). |
| L2 · CR-025 | Associazione e riavvio del pacchetto a coppia singola | OK in locale. Avviato `gpo_kanban.nas` dal pacchetto minimo con Python senza `site-packages`, rete isolata e tre volumi montati. Nessun marcatore prima della richiesta. Verificati conferma, applicazione di una bozza, arresto con SIGTERM, riavvio con stesso identificativo e ricevuta conservata, nuova conferma. Trasferimento tra servizio e replica simulato con copia di file. |
| L2 · CR-025 | Container Manager con nuova coppia dedicata e servizio indisponibile | Da eseguire su DSM. Serve accesso amministrativo al progetto di prova. Il browser è indisponibile nella sessione di lavoro. |
| L3 | Collaudo grafico interattivo su GNOME/Wayland | Da eseguire. Le prove automatizzate Qt su Wayland hanno verificato voci del menu, stato della bozza e flussi della finestra. |
| L4 | Accettazione funzionale | Pendente. Richiede esito esplicito del Product Owner sulla candidata identificata dal commit. |

Le ricevute della prova reale su deepviolet corrispondono alle bozze `9f08722b39ec42bc9cf8fb534cd00185` e `caebcce0ba9340b78fafd6a92829d38e`.

Il precedente pacchetto a coppia singola `gpo-kanban-070-nas.tar.gz` ha SHA-256 `823fd6a8971d5156e9c853510b6b2ce2915c43c177f65eb07d898f7f66746ff3`. L’impronta identifica l’archivio di prova. Il collaudo formale va ripetuto sulla candidata consolidata.

## Revisione e prove con la CR-026

Revisione locale delle CR-023–026. Controllati il salvataggio diretto delle board locali, la coda Fedora, il confronto fra bozza e ricevuta, la richiesta dalle due cartelle, il recupero dei marcatori dopo interruzione e l’esclusione di un secondo servizio. Il controllo dei percorsi avviene sul NAS. La registrazione privata distingue la coppia originale dalle copie dei suoi marcatori. Il pacchetto usa due volumi dati e un volume di codice in sola lettura.

- L1 preliminare. 59 test offscreen superati. Su Wayland superata la suite di 58 test. Dopo l’aggiunta di una prova senza interfaccia sui link esterni, superati separatamente gli 8 test NAS. Con il blocco schermo GNOME attivo, il tentativo di ripetizione integrale su Wayland ha riportato sei fallimenti nei test delle finestre prima dell’interruzione. Alla ripetizione con GNOME sbloccato, tutti i 59 test Wayland sono passati. Inclusi due PC simulati per alternanza e conflitto, cartelle incrociate, link esterni, richieste incomplete, marcatori copiati, registrazione interrotta, conflitto su una sola coppia, errore su un marcatore e blocco del secondo servizio.
- L2 locale superato sul pacchetto estratto. Eseguito il modulo NAS con Python 3.15.2 senza site-packages, con Bubblewrap, rete isolata, filesystem di sistema in sola lettura e volumi sulla copia di lavoro. Copiati dalla replica Fedora i marcatori, la board, le bozze e sette ricevute di Prova-NAS. Ricostruita la registrazione privata con i percorsi interni del prototipo e le ricevute sincronizzate. Simulata una bozza privata pendente. Verificati recupero della bozza, conservazione dell’identificativo, della registrazione e delle sette ricevute, inizializzazione a caldo di due nuove coppie con file omonimi, conferma ripetuta, salvataggi distinti, arresto SIGTERM e recapito di un’altra bozza dopo il riavvio.
- L2 su deepviolet in corso, con esiti registrati sotto. Seguire la [procedura NAS](prova-nas.md). L3 interattivo e L4 pendenti. Per DEC-058 deepbrown è escluso dalle prove reali.

Pacchetto multi-coppia `build/nas/gpo-kanban-070-multi.tar.gz` riprodotto identico con `bash packaging/nas/prepara.sh --archivio`. SHA-256 `b58711d5438dacf573f7f559583bc041a264599ec64948a4d4a8cb830500a2b6`. Verificata la lettura del modello Compose come YAML.

### Controllo prima della migrazione

I volumi del prototipo comunicati dal Product Owner confermano la coppia Prova-NAS sotto Kanban e lo stato relativo al progetto (`./stato:/data`). Verificati via SMB e su deeporange i due marcatori concordi, sette bozze con sette ricevute corrispondenti e Markdown identico. Nessuna bozza senza ricevuta in Scambio. Nella schermata di File Station fornita dal Product Owner sono visibili binding.json, due file di lock e le sette ricevute attese nella cartella privata del progetto. Nessun pending.json visibile. Il Product Owner ha confermato il completamento del backup. Verificata nuovamente l’impronta dell’archivio locale prima del caricamento.

### Prova sul NAS aggiornato del 12 dicembre

- La schermata DSM del Product Owner mostra il servizio in esecuzione alle 16:04. Il Compose comunicato usa il codice di gpo-kanban-070, lo stato originale e Kanban montata su /kanban.
- CR-023 e CR-025, conferma su Prova-NAS OK. Da deeporange azionato il menu del clone in Qt offscreen con selezione automatizzata delle directory e Syncthing reale. Conferma in 24 s. Stesso identificativo, sette ricevute e Markdown identici sulla replica e via SMB prima e dopo la prova.
- CR-026, associazione a caldo OK. Create Test-A e Test-B, entrambe con Board/Prova.md. Conferme entro 35 s e tre identificativi distinti. Richiesta ripetuta su Test-A confermata in 22 s con identico identificativo.
- CR-024 e CR-026, salvataggi distinti OK. Bozze `2f77ab1d415940d0bf7646c83fae7660` e `aabd8b96ba134cc88984de10fb63608e` applicate dal NAS. Verificati i titoli Collaudo Test-A e Collaudo Test-B confrontando i byte delle board attese con la replica e il NAS.
- CR-024 e CR-026, ritorno da Android OK. Il Product Owner ha confermato sul telefono l’applicazione della bozza. Verificata la ricevuta applied per `c955c35d8193414aa850d406e3e72deb` su Test-A, con base corrispondente alla bozza Fedora precedente e unica differenza nella spunta «Preparare la copia per gli attori». Markdown, marcatori, bozze e ricevute coincidono su deeporange e deepviolet per tutte e tre le coppie. Test-B conserva la sola bozza Fedora e Prova-NAS le sette ricevute precedenti.
- CR-024, servizio arrestato dal Product Owner e Syncthing attivo. Dal clone con Qt offscreen e profilo temporaneo isolato salvato il titolo «Collaudo Test-B offline». Un secondo processo ha recuperato la bozza `522dee9ded2644798caf455a2d95f28f` in attesa. Verificato il trasferimento della richiesta su deepviolet senza ricevuta. I tre Markdown coincidono con le versioni precedenti sia sul NAS sia su deeporange.
- CR-025, richiesta ripetuta su Test-A `e64921c9e2d04783bb2eca05ab17d6e4` replicata nelle due directory. Dopo 180,4 secondi il menu ha segnalato «Inizializzazione non confermata» e riabilitato il comando. Marcatori conservati. Verificata sul NAS l’assenza di conferma alla scadenza.
- CR-024–026, riavvio del servizio confermato dal Product Owner. Verificata una sola ricevuta applied per la bozza offline di Test-B. Il Markdown corrisponde alla bozza su deepviolet e deeporange. Alla prima riapertura con il profilo temporaneo Fedora ha mostrato «Bozza applicata dal NAS.» e rimosso la copia in attesa. Alla seconda riapertura nessun nuovo invio o conflitto. Test-A conserva la modifica Android, la richiesta scaduta è rimasta senza conferma e Prova-NAS conserva la versione iniziale. Verificate le 11 ricevute con le rispettive impronte e i tre identificativi distinti su entrambi i dispositivi.
- CR-023 e CR-026, prova a freddo saltata (DEC-060). Sul nuovo pacchetto restano senza verifica l’avvio automatico dopo la riaccensione del NAS e il recapito della bozza Android accodata durante lo spegnimento. Il collaudo è preliminare sul working tree.

## Candidata Fedora 0.7.0 del 12 dicembre 2026

Ramo locale `release/0.7`, commit `f00a6e89c3f83ded767d3800282875076ea02290` (DEC-061). Verifiche da estrazione pulita con `git archive` su deeporange.

- L1 OK. Superati 59 test offscreen e 59 su Wayland, incluse le due repliche simulate.
- Pacchetto NAS ricostruito dal commit con SHA-256 `b58711d5438dacf573f7f559583bc041a264599ec64948a4d4a8cb830500a2b6`, coincidente con l’archivio preparato per deepviolet. Le prove L2 sul NAS descritte sopra precedono il commit. Prova a freddo esclusa per DEC-060.
- L3 interattivo e L4 da eseguire su questo SHA.

### L3 — Segnalazione sulla selezione delle cartelle

Su f00a6e8 il messaggio sulle cartelle sorelle è fuorviante. Riprodotto con `Kanban/board` e `Kanban/scambio`, già associate su Fedora. CR-025 riaperta. Correzione locale nel menu per distinguere associazione locale, nomi, percorsi e collegamenti. Verificata la selezione di Test-A. Superati 60 test offscreen e 60 Wayland sul working tree. Da consolidare e ripetere L3 sulla nuova candidata.

Il Product Owner ha confermato l’associazione interattiva di Test-A dal menu corretto su Wayland. Verificata la risposta alla richiesta `1132fd0d67524b518c58df2cc1c6550b` sia su deeporange sia su deepviolet. Identificativo originale e impronta del Markdown conservati, richiesta scaduta ancora priva di risposta. Esito positivo per questa prova sul working tree. Restano da verificare la modifica e la riapertura di una board locale sulla candidata corretta.

## Candidata aggiornata dopo la correzione CR-025

Ramo locale `release/0.7`, commit `9a23b21be06270b152b58bcd4e626aca9ab55071` (DEC-062). Su estrazione pulita del commit superati 60 test offscreen e 60 su Wayland. Il pacchetto NAS ricostruito ha la stessa impronta del precedente.

- L3 superato su deeporange. Il Product Owner ha confermato la prova interattiva su GNOME/Wayland con modifica e riapertura di `Collaudo-9a23b21.md`. Verificata sul file locale la spunta salvata «Preparare la copia per gli attori».
- L4 approvato dal Product Owner il 12 dicembre 2026 sulla stessa candidata (DEC-063). Accettate le CR-023–026. Prova a freddo esclusa per DEC-060.
