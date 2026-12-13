# GPO Kanban Android

L’app apre una board Markdown alla volta. Seleziona **To Do**, **In Progress** o **Done** per vedere la relativa colonna. Usa **↑** e **↓** per riordinare le attività nella colonna e **←** o **→** per spostarle in fondo alla colonna adiacente.

Tocca **Sottoattività** per comprimere o espandere la checklist di una scheda. Il comando mostra il numero di voci, anche quando la checklist è vuota. Da **Modifica** puoi cambiare il colore della scheda e le voci della checklist. Da **Elimina…**, controlla il titolo dell’attività e conferma con **Elimina**, oppure scegli **Annulla**.

Android salva la bozza sul telefono dopo una breve pausa dalle modifiche. Al termine, **Menu → Salva bozza** mette la bozza in coda per il NAS, comprese le eliminazioni confermate. Syncthing trasferisce la bozza e il coordinatore sul NAS aggiorna la board originale quando la versione di partenza coincide. **Aggiorna esito** controlla la risposta e la replica. Per associare cartelle su deepviolet, segui la [guida utente](../docs/guida-utente.md#ricevere-le-bozze-android).

## Compilazione su Fedora

Servono JDK 17, Gradle 8.13, Android SDK Platform 36, Build Tools 35.0.0 e Platform Tools. Configurare il percorso dell'SDK tramite `ANDROID_HOME` o `sdk.dir` in `android/local.properties`, ignorato da Git. La prima compilazione scarica i plugin e le dipendenze dai repository Gradle, Google e Maven Central.

Dalla radice del repository, con JDK 17 selezionato:

```bash
gradle -p android :app:testDebugUnitTest :app:assembleDebug
```

L'APK debug per il collaudo è in `android/app/build/outputs/apk/debug/app-debug.apk` e richiede Android 8 o successivo. L'APK conserva l'identificativo del prototipo `io.github.gporsini.gpokanban.prototype`.

Da **Menu → Info → Leggi la licenza** puoi consultare offline la GNU General Public License, versione 3 (GPL-3.0-only), di GPO Kanban Android. L’APK include la licenza dell’app e gli avvisi di licenza delle librerie distribuite in `assets/licenses/`. Aggiornare gli avvisi se cambiano le dipendenze in `:app:dependencies --configuration debugRuntimeClasspath`.

## Cartelle per la prova con il coordinatore locale

Per una prova isolata del coordinatore su Fedora, creare due cartelle dedicate. Nel comando seguente, i nomi si riferiscono a cartelle nuove nella directory corrente. Usare [la board d'esempio](../examples/preparazione-prove.md).

```bash
mkdir kanban-prova-board kanban-prova-scambio
cp examples/preparazione-prove.md kanban-prova-board/prototipo-kanban.md
python3 -m gpo_kanban.coordinator --boards kanban-prova-board --exchange kanban-prova-scambio --init
```

Associare le due cartelle a condivisioni Syncthing nuove. Per le board usare **Solo invio** su Fedora e **Solo ricezione** sulle repliche. Per lo scambio usare **Invio e ricezione**. In entrambe le condivisioni escludere `.gpo-kanban-*` e `draft-*-pending.json` tramite le regole locali di Syncthing su ciascun dispositivo. La cartella privata del coordinatore viene creata accanto alla cartella delle board. Scegliere una posizione esterna alle condivisioni esistenti.

Avviare il coordinatore dal clone e lasciarlo in esecuzione durante la prova.

```bash
python3 -m gpo_kanban.coordinator --boards kanban-prova-board --exchange kanban-prova-scambio
```

Usare GPO Kanban dal medesimo clone per modificare direttamente le board su Fedora. L'app desktop e il coordinatore serializzano i salvataggi delle cartelle associate. Usare gli altri dispositivi come repliche della board ufficiale e tenere gli editor esterni fuori dal percorso di scrittura durante il collaudo.

## Collaudo su telefono

Usare una board dedicata in una coppia [associata sul NAS](../docs/guida-utente.md#ricevere-le-bozze-android) e replicata sul telefono e su Fedora. Le cartelle di prova del coordinatore locale descritte sopra servono per un collaudo separato.

1. Attendere la sincronizzazione iniziale. Nell’app selezionare **Board** e **Scambio** da **Menu → Configurazione…**. Da **Menu → Apri…**, aprire la board di prova e attivare la modalità aereo.
2. Creare un’attività con descrizione, colore e checklist. Riordinarla con **↑** e **↓** e spostarla con **←** e **→**. Su due schede, una con checklist vuota e una con voci, comprimere e riespandere ogni checklist e controllare che l’altra scheda conservi il proprio stato. Verificare che testi e spunte siano integri, poi cambiare una spunta per la prova di salvataggio.
3. Aprire **Elimina…** su un’attività, verificare il titolo e annullare. Ripetere e confermare l’eliminazione. Attendere il salvataggio locale e riaprire l’app offline. Verificare la bozza recuperata e usare **Menu → Salva bozza** per metterla in coda.
4. Riattivare la connessione e attendere che Syncthing replichi la board e l’esito del NAS. **Aggiorna esito** controlla entrambi. Riaprire la board su Android e Fedora e verificare che l’attività eliminata sia assente e che le altre siano integre. Modificare la stessa board da Fedora e verificare che la modifica ritorni al telefono alla riapertura del file.
5. Attendere che Android e Fedora abbiano la stessa versione della board. Mettere Android offline, eliminare una scheda e usare **Menu → Salva bozza**. Attendere **Bozza salvata. In attesa dell’esito del NAS.** Su Fedora modificare la stessa board e attendere **Bozza applicata dal NAS**. Solo allora riconnettere Android e usare **Aggiorna esito**. Verificare il messaggio di conflitto riferito al NAS. Usare **Salva bozza con nome…** e controllare che la copia in Scambio contenga l’eliminazione, mentre la board sul NAS conservi la modifica Fedora.
6. Sospendere la replica delle board sul telefono lasciando attiva la cartella Scambio. Inviare una bozza e attendere l’esito del NAS. Con la replica ancora sospesa, usare **Salva bozza con nome…**, confrontare la copia esportata con la bozza e verificare che si possa aprire un’altra board. Riattivare la replica al termine.
7. Su una copia di prova al limite di 4 MiB, aumentare la lunghezza di un titolo. Verificare che il dialogo mostri il limite e conservi il testo inserito, così da poterlo accorciare e salvare.

## Recupero

Per scartare modifiche locali e rileggere il file, usa **Menu → Abbandona modifiche e rileggi…** e conferma. Se l’app ha conservato copie di recupero precedenti, **Esporta recupero precedente** compare accanto allo stato della board.

L’app conserva una bozza in coda alla volta. Il limite è 4 MiB per board.

- Se la bozza è salvata solo sul telefono, controlla che Scambio sia disponibile e associata a Board. Riprova con **Menu → Salva bozza**.
- Se la bozza è già in coda, controlla Scambio e usa **Aggiorna esito**. Il comando riprende la stessa richiesta anche dopo la riapertura dell’app.

Syncthing trasferisce separatamente la board e l’esito. Se arriva prima l’esito, puoi attendere la replica oppure usare **Salva bozza con nome…** per conservare una copia e tornare alle board. Quando arriva anche la replica, l’app mostra **Il NAS ha applicato la bozza di Prova.md.** con il nome effettivo della board. Se la board cambia prima o dopo l’invio, usa **Salva bozza con nome…** per conservare la tua versione. Se la scrittura locale fallisce, l’app la ritenta mentre resta aperta.
