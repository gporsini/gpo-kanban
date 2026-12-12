# Fedora 0.7.0 — Prova del coordinatore su deepviolet

## Passaggio dal prototipo alla CR-026

Usare solo board di prova. Il progetto usa un unico servizio, la radice sincronizzata Kanban e lo stato privato originale. L’archivio di prova contiene anche una cartella `stato` vuota per i nuovi ambienti. Sul NAS usare la cartella già in uso.

1. In **Container Manager → Progetto** aprire il progetto esistente e annotare i percorsi host dei volumi `/data`, `/data/Board`, `/data/Scambio` e del codice. Verificare che gli ultimi due volumi dati puntino a `Kanban/Prova-NAS/Board` e `Kanban/Prova-NAS/Scambio`. Controllare UID e GID del servizio (nel prototipo `1026:100`). Verificare che i due marcatori contengano lo stesso identificativo e che in `stato/.gpo-kanban-<identificativo>/` esistano `binding.json` e le ricevute. Se i percorsi o l’identificativo differiscono, fermarsi prima di modificare il progetto.
2. Estrarre `gpo-kanban-070-multi.tar.gz` in una cartella nuova fuori da Kanban e dal progetto in uso. Conservare il Compose originale. Sospendere le modifiche di prova sui dispositivi, attendere la sincronizzazione e arrestare il progetto. Fare una copia di sicurezza dello stato privato completo, compresi file nascosti e `pending.json` se presente, e della coppia Prova-NAS fuori da Syncthing. Conservare le bozze anche se ancora prive di ricevuta.
3. Preparare il Compose aggiornato partendo da quello dell’archivio. Usare il percorso assoluto DSM della nuova cartella `gpo_kanban` per `/app/gpo_kanban:ro`. Per `/data` riutilizzare esattamente il percorso host dello stato originale. Sostituire i due vecchi montaggi Board e Scambio con un solo montaggio della cartella **Kanban** su `/kanban`. Questo estende la visibilità del servizio a tutta Kanban. Lo stato privato deve trovarsi fuori da quella radice. Mantenere utente, immagine, rete disabilitata e riavvio automatico. Se si usa il modello con `.env`, impostare `GPO_UID`, `GPO_GID` e `GPO_KANBAN` accanto al Compose. Nel Compose personalizzato DSM si possono usare direttamente i valori verificati.
4. Controllare i volumi nella configurazione prima di ricreare il servizio del progetto. Avviare solo il nuovo coordinatore. Cercare «Coordinatore in esecuzione.» nel registro e controllare eventuali errori di permessi, marcatori e associazioni. Verificare da deeporange la conferma sulla coppia Prova-NAS con **Strumenti → Inizializza cartelle del coordinatore…**. Controllare che identificativo, ricevute precedenti e versione attesa della board siano conservati. Una bozza pendente può produrre una nuova ricevuta.
5. Con il servizio sempre attivo creare due directory dedicate sotto Kanban, per esempio `Test-A` e `Test-B`, ciascuna con `Board/Prova.md` copiato dall’esempio e `Scambio` vuota. Attendere la replica. Dal clone 0.7.0 su deeporange usare il menu Strumenti, selezionando prima Board e poi Scambio della stessa coppia. Attendere la conferma e ripetere sull’altra. Verificare identificativi distinti, conferma ripetuta senza duplicazione e modifiche indipendenti sui file omonimi.
6. Arrestare il servizio per la prova offline. Richiedere di nuovo l’associazione su una coppia già attiva e verificare dopo tre minuti l’avviso di mancata conferma. Salvare una modifica sull’altra, chiudere e riaprire l’app e verificare la bozza locale. Riavviare il servizio. Verificare una sola applicazione, la replica su Android e la conservazione dei marcatori. Per il collaudo corrente lasciare acceso il NAS. La prova a freddo descritta sotto è esclusa per DEC-060.

In caso di errore arrestare il nuovo servizio e conservare stato, log e cartelle. Se i dati di Prova-NAS sono coerenti, il prototipo può ripartire con il Compose e il codice originali usando lo stesso stato aggiornato. Le nuove coppie resteranno in attesa. Evitare di ripristinare copie obsolete sopra bozze, ricevute o board più recenti.

## Verifiche da registrare

- Con deeporange spento selezionare la coppia di prova su Android 0.2.0. Cambiare una spunta, salvare la bozza e verificare esito applicato e board aggiornata sul telefono.
- Arrestare il progetto, salvare una seconda modifica dal telefono, verificare l'attesa e riavviare il progetto. Controllare applicazione unica e ricevuta.
- Con progetto in esecuzione, in una finestra concordata di indisponibilità del NAS, spegnere deepviolet. Accodare una terza modifica sul telefono. Riaccendere il NAS senza avviare manualmente il progetto. Verificare avvio automatico, stesso identificativo, ricevute precedenti, recapito della bozza e board aggiornata. Ripetere una modifica a NAS acceso.
- Annotare versione DSM, immagine effettiva, SHA della candidata, esiti e anomalie. In caso di problemi fermare il progetto, conservare le cartelle e ripristinare sul telefono la selezione precedente. Non migrare board reali in questa fase.


## Avanzamento del 12 dicembre 2026

- Base Git `7036f3ecb0f92294227a0156e989dae128e42a42`, verificata anche su `main` remoto. Le modifiche CR-023 sono nel working tree e la candidata non ha ancora un commit.
- Prove preliminari su deeporange, Fedora 45: 47 test automatici superati con Qt offscreen e 47 con Qt Wayland. In precedenza verificati il pacchetto senza `site-packages`, l’arresto con SIGTERM e l’elaborazione al riavvio di una bozza accodata. Il collaudo L1–L4 sulla candidata resta pendente.
- Creata via SMB su deepviolet la coppia `Kanban/Prova-NAS/Board` e `Kanban/Prova-NAS/Scambio`. Verificati `Prova.md` identico all’originale e `Scambio` vuota al momento della creazione. Replica sul telefono da verificare.
- Archivio di prova `gpo-kanban-cr023.tar.gz`, SHA-256 `8f59f74cccdb5f2ab146907962d1e9e79b3969d9d8709334b55f50071c52c9c9`. L’impronta identifica il pacchetto preliminare.
- DSM risponde sulla rete locale. Avvio in Container Manager, applicazione delle bozze con i PC spenti, ripresa dopo arresto del servizio e dopo riaccensione del NAS sono ancora da verificare.

L’accesso SMB consente la preparazione della board. Per gestire Container Manager serve una sessione DSM autenticata: il browser non è disponibile in questa sessione, il certificato non corrisponde a `deepviolet.local` e la chiave del server SSH non risulta già registrata.

## Prove successive su deepviolet del 12 dicembre 2026

Esiti riferiti dal Product Owner sul prototipo, senza SHA di candidata. Compose personalizzato in DSM con UID 1026 e GID 100. Risolto il diniego di scrittura su /data concedendo a ford lettura e scrittura sulla sola cartella stato del progetto e sui suoi contenuti.

- OK con entrambi i PC spenti. Android ha ricevuto conferma e conservato la modifica alla riapertura.
- OK dopo arresto del solo coordinatore. Bozza in attesa, poi applicata al riavvio del servizio.
- Parziale dopo spegnimento del NAS. Bozza in attesa, coordinatore ripartito autonomamente alle 13:31, applicazione alle 13:32 e ricevuta presente sul NAS. Né telefono né deeporange mostravano la nuova ricevuta benché Syncthing risultasse allineato. Ricevuta arrivata dopo riesame manuale sul NAS. Causa non accertata.
- OK nuova modifica a NAS acceso senza riesame manuale.
- Verifica diretta sulla replica Fedora dopo le prove. Identificativo comune ai due marcatori, quattro ricevute applied con identificativo corretto e SHA-256 corrispondente alle rispettive bozze. Prova.md coincide con il contenuto dell'ultima bozza.

Prima di CR-024 verificare rilevamento modifiche e intervallo di scansione di Kanban su deepviolet, poi ripetere la prova a freddo senza interventi e misurare il tempo di ritorno della ricevuta. L4 della release ancora da eseguire.

## Ripetizione dopo la modifica di Syncthing

Il 12 dicembre il Product Owner ha confermato il monitoraggio attivo e ridotto da 3600 a 60 secondi la scansione completa della sola cartella Kanban su deepviolet. Ripetuta la prova a NAS spento, la notifica è arrivata automaticamente alle 13:58, circa cinque minuti dopo la pressione del pulsante di avvio. Il tempo include l’avvio del NAS. Non è stato misurato il solo ritardo di Syncthing e la causa del primo episodio resta incerta.

Verifica diretta sulla replica Fedora: cinque esiti applied con impronta e identificativo dello spazio corretti. Il Markdown coincide con l’ultima bozza. Prova di fattibilità CR-023 superata sul prototipo. Restano da verificare il pacchetto aggiornato, la persistenza dello stato privato sul NAS e la candidata formale.
