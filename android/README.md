# GPO Kanban Android

L'app per uso personale apre una board Markdown alla volta. Seleziona **To Do**, **In Progress** o **Done** per cambiare colonna. Puoi assegnare un colore a tutta la scheda e modificare le voci della checklist nel dialogo dell’attività. Usa **↑** e **↓** per riordinare le attività nella colonna, oppure **Sposta in…** per cambiare colonna.

Android salva la bozza sul telefono dopo una breve pausa dalle modifiche. **Menu → Salva bozza** mette la bozza in coda per il coordinatore quando hai finito di modificarla. Syncthing trasferisce la bozza e il coordinatore aggiorna la board originale quando la versione di partenza coincide.

## Compilazione su Fedora

Servono JDK 17, Gradle 8.13, Android SDK Platform 36, Build Tools 35.0.0 e Platform Tools. Configurare il percorso dell'SDK tramite `ANDROID_HOME` o `sdk.dir` in `android/local.properties`, ignorato da Git. La prima compilazione scarica i plugin e le dipendenze dai repository Gradle, Google e Maven Central.

Dalla radice del repository, con JDK 17 selezionato:

```bash
gradle -p android :app:testDebugUnitTest :app:assembleDebug
```

L'APK debug per il collaudo è in `android/app/build/outputs/apk/debug/app-debug.apk` e richiede Android 8 o successivo. L'APK conserva l'identificativo del prototipo `io.github.gporsini.gpokanban.prototype`.

Da **Menu → Info → Leggi la licenza** puoi consultare offline la GNU General Public License, versione 3 (GPL-3.0-only), di GPO Kanban Android. L’APK include la licenza dell’app e gli avvisi di licenza delle librerie distribuite in `assets/licenses/`. Aggiornare gli avvisi se cambiano le dipendenze in `:app:dependencies --configuration debugRuntimeClasspath`.

## Cartelle per la prova

Creare due cartelle dedicate su Fedora. Nel comando seguente, i nomi si riferiscono a cartelle nuove nella directory corrente. Usare [la board d'esempio](../examples/preparazione-prove.md).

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

1. Attendere la sincronizzazione iniziale. Nell’app selezionare **Board** e **Scambio** da **Menu → Configurazione…**. Da **Menu → Apri…**, aprire `prototipo-kanban.md` e attivare la modalità aereo.
2. Creare un’attività, modificarne titolo e descrizione e spostarla con **Sposta in…**. Cambiare anche una spunta. Attendere lo stato di bozza salvata, chiudere l’app e riaprirla ancora offline. Verificare che la bozza sia recuperata e ancora modificabile. Premere **Menu → Salva bozza** per metterla in coda.
3. Riattivare la connessione e attendere che Syncthing replichi board ed esito. **Aggiorna esito** controlla subito entrambi. Verificare su Fedora le modifiche allo stesso file. Modificare la stessa board da Fedora e verificare che la modifica ritorni al telefono alla riapertura del file.
4. Ripetere una modifica offline e cambiare la stessa board su Fedora prima di riconnettere il telefono. Verificare che **Salva bozza con nome…** esporti la versione Android nella cartella di scambio e che la board Fedora resti intatta.
5. Sospendere la replica delle board sul telefono lasciando attiva la cartella di scambio. Inviare una bozza e attendere l’esito di Fedora. Con la replica ancora sospesa, usare **Salva bozza con nome…**, confrontare la copia esportata con la bozza e verificare che si possa aprire un’altra board. Riattivare la replica al termine.
6. Su una copia di prova al limite di 4 MiB, aumentare la lunghezza di un titolo. Verificare che il dialogo mostri il limite e conservi il testo inserito, così da poterlo accorciare e salvare.

## Recupero

Per scartare modifiche locali e rileggere il file, usa **Menu → Abbandona modifiche e rileggi…** e conferma. Se l’app ha conservato copie di recupero precedenti, **Esporta recupero precedente** compare accanto allo stato della board.

L’app conserva una bozza in coda alla volta. Attendere l’esito di Fedora e la replica prima di riprendere la modifica. Se l'app viene chiusa durante la pubblicazione, **Aggiorna esito** riprende la stessa richiesta. Su Fedora, un registro locale permette di recuperare una scrittura interrotta prima del salvataggio successivo. Il limite è 4 MiB per board.

Syncthing trasferisce separatamente la board e l’esito. Dopo la conferma di Fedora, puoi attendere la replica oppure usare **Salva bozza con nome…** per conservare una copia e tornare alle board. Se la replica cambia prima dell’invio di una bozza in modifica, l’app sospende il salvataggio e propone lo stesso comando. Se la scrittura locale fallisce, l’app la ritenta mentre resta aperta.
