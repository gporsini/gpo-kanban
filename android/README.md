# GPO Kanban Android · Prototipo di fattibilità

La [tappa 1](../docs/releases/android/0.1.0/piano.md#tappa-1--prototipo-di-fattibilità) prova la modifica offline di board Markdown su Android e il salvataggio coordinato su Fedora. Il telefono conserva la bozza e Syncthing la trasferisce quando torna disponibile la connessione. Fedora aggiorna lo stesso file quando la versione di partenza coincide.

## Compilazione su Fedora

Servono JDK 17, Gradle 8.13, Android SDK Platform 36 e Build Tools 35.0.0. Configurare il percorso dell'SDK tramite `ANDROID_HOME` o `sdk.dir` in `android/local.properties`, ignorato da Git. La prima compilazione scarica i plugin e le dipendenze dai repository Gradle, Google e Maven Central.

Dalla radice del repository, con JDK 17 selezionato:

```bash
gradle -p android :app:testDebugUnitTest :app:assembleDebug
```

L'APK di prova è in `android/app/build/outputs/apk/debug/app-debug.apk` e richiede Android 8 o successivo. Il pacchetto del prototipo è `io.github.gporsini.gpokanban.prototype`.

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

## Prove su telefono

1. Attendere la sincronizzazione iniziale. Nell'app selezionare **Cartella board** e **Cartella di scambio**. Aprire `prototipo-kanban.md` e attivare la modalità aereo.
2. Spostare un'attività e cambiare una spunta. Ruotare il telefono e verificare che la bozza resti visibile. Premere **Salva bozza per Fedora**, chiudere l'app e riaprirla ancora offline. La bozza deve ricomparire in attesa dell'esito.
3. Riattivare la connessione, attendere Syncthing e premere **Aggiorna elenco ed esito**. Verificare che Fedora abbia aggiornato lo stesso file e che la replica Android mostri spostamento e spunta. Modificare la stessa board dal clone Fedora e verificare che la modifica ritorni al telefono.
4. Ripetere la modifica offline e, prima di riconnettere il telefono, cambiare la stessa board su Fedora. Al ritorno online attendere l'esito di conflitto. Verificare che la board Fedora resti intatta e che **Salva bozza con nome** esporti la versione Android nella cartella di scambio.

## Recupero

Il prototipo conserva una bozza in coda alla volta. Se l'app viene chiusa durante la pubblicazione, **Aggiorna elenco ed esito** riprende la stessa richiesta. Su Fedora, un registro locale permette di recuperare una scrittura interrotta prima del salvataggio successivo. Il limite è 4 MiB per board.

Syncthing trasferisce separatamente la board e l'esito. Se l'esito arriva prima, l'app mostra l'attesa della replica. **Riapri il file presente sul telefono** apre i byte già disponibili, che possono ancora corrispondere alla versione precedente.
