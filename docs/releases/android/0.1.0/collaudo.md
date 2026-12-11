# Rapporto di collaudo Android 0.1.0

## Candidata della tappa 2

- Ramo locale `feature/cr-007`, commit `1fefb212adf9b88d77eec1873ed4872d56c8e6d8`.
- APK debug `gpo-kanban-android-0.1.0-debug.apk`, versione `0.1.0`, codice versione `3`, SHA-256 `42eed815f8426f7f9d6f8b9b576b00b85d156b24dbc8fe8dffd92f8191e67a04`.
- Compilazione su Fedora l’11 dicembre 2026 con JDK 17, Gradle 8.13, Android SDK Platform 36 e Build Tools 35.0.0. Sorgenti e configurazione di build confrontati con quelli del clone. Verificati versione, pacchetto e firma debug.

| Livello | Esito | Evidenza |
|---|---|---|
| L1 | OK | 9 test Kotlin, inclusi creazione, modifica e spostamento con conservazione di CRLF, scadenze, colori, checklist e archivio. 40 test Fedora offscreen, inclusi regressione, recupero di una scrittura interrotta e conflitti del coordinatore. |
| L2, simulazione locale | OK | Una bozza generata dai sorgenti Kotlin della candidata ha creato, modificato e spostato un’attività e aggiornato una spunta. Due istanze locali di Syncthing hanno trasferito la bozza generata offline, il file aggiornato e l’esito. Una modifica Fedora è tornata alla replica e la bozza divergente è stata conservata con esito di conflitto. |
| L2, integrazione Android–NAS–Fedora | Non eseguito | La simulazione locale esercita il formato e il coordinatore. Sul telefono reale restano da verificare riapertura della bozza, gestione della replica esterna ed esportazione di conflitto lungo la configurazione reale. |
| L3 | Non eseguito | Manca una prova sul telefono della candidata 0.1.0. Seguire la [procedura di collaudo](../../../../android/README.md#collaudo-su-telefono). |
| L4 | In attesa | Accettazione del Product Owner sulla candidata sopra, dopo il collaudo. |

## Limiti

L’app conserva una bozza locale modificabile e una richiesta immutabile dopo la messa in coda. Quando una richiesta è in coda, l’editor riprende dopo l’esito e l’arrivo della replica oppure dopo l’esportazione del conflitto. Il limite per board è 4 MiB.

## Revisione indipendente della tappa 2

Revisione statica dell’11 dicembre 2026 sulla candidata `1fefb212adf9b88d77eec1873ed4872d56c8e6d8`. Esito con rilievi aperti.

- **P1, recupero della bozza locale.** In `PrototypeModel.saveLocal` e `queue`, la versione viene marcata come tentata prima della scrittura. Se il salvataggio fallisce, il ciclo successivo controlla soltanto le modifiche esterne. Verificare che dopo un errore temporaneo la bozza venga ritentata e recuperata al riavvio anche senza ulteriori modifiche.
- **P1, attesa della replica.** Se dopo l’applicazione della bozza Fedora ripristina i byte della base prima della sincronizzazione, Android riceve l’esito ma attende indefinitamente una replica diversa dalla base. La richiesta pendente blocca anche le altre board. Verificare una via di uscita esplicita che preservi la bozza.
- **P2, descrizioni Markdown.** Il controllo letterale di `## Archive` rifiuta anche la riga dentro un blocco di codice delimitato. Verificare creazione e modifica di una descrizione contenente quel testo letterale.

### Verifica della revisione

Confermati entrambi i P1 dalla lettura dei percorsi applicativi. In `saveLocal` e `queue` il tentativo viene registrato prima di una scrittura che può fallire. Il controllo periodico esclude quella versione dai tentativi successivi. In `checkResult`, con esito `APPLIED`, una replica che resta identica alla base mantiene la richiesta pendente. L’esportazione è disponibile per i conflitti e le modifiche esterne, quindi manca una via di uscita in questo caso. I due percorsi non sono stati riprodotti su telefono.

Riprodotto il P2 sulla candidata con il compilatore Kotlin 2.2.21. Il parser legge una descrizione con la riga `## Archive` dentro un blocco di codice, ma rifiuta la stessa descrizione in creazione e modifica. Superati i 9 test Kotlin esistenti e i 40 test Fedora offscreen. Lo SHA-256 dell’APK locale coincide con quello riportato sopra.

Esito della revisione con rilievi aperti. Correggere i rilievi e ripetere le verifiche sulla nuova candidata. L2 sulla configurazione reale, L3 e L4 restano da eseguire.

### Seconda revisione indipendente

Riesaminata la candidata `1fefb212adf9b88d77eec1873ed4872d56c8e6d8`. Nel clone sono cambiati solo documenti. I due P1 e il P2 della prima revisione restano aperti.

- **Nuovo P2, modifica oltre il limite di 4 MiB.** Su JVM, partendo da una board valida di 4.194.304 byte, il cambio del titolo da A ad AB ha prodotto una versione di 4.194.305 byte. Nel percorso Android, `edit` accetta la versione e chiude il dialogo. Sia `saveWorkingCopy` sia `saveDraft` rifiutano quella dimensione. La modifica resta in memoria e si perde se termina il processo. Verificare che il limite venga controllato sui byte risultanti prima di confermare la modifica e che il testo rimanga correggibile nel dialogo.

Ricompilati il parser e i relativi test con Kotlin 2.2.21. Superati tutti i 9 test JUnit. La prova al limite ha esercitato il modello Kotlin su JVM. Il comportamento del dialogo e della persistenza è stato verificato leggendo il codice.

Il Product Owner ha comunicato «Revisione superata» e ha precisato che la conferma riguarda la seconda revisione della tappa 2. Il verbale della seconda revisione identifica la candidata `1fefb212adf9b88d77eec1873ed4872d56c8e6d8`. Per i due P1 e i due P2 sopra riportati resta da documentare l’esito delle correzioni. L2 sulla configurazione reale, L3 e L4 restano da eseguire.

### Correzioni dopo la seconda revisione

Sorgenti nel working tree di `feature/cr-007`, con HEAD `34dae15b942205e88450c30bcd9aebf9cc07716e`. Le correzioni sono successive alla candidata `1fefb21`.

| Rilievo | Correzione | Verifica |
|---|---|---|
| P1, recupero della bozza locale | La bozza viene considerata salvata dopo la rilettura dei byte. Se la scrittura fallisce, il ciclo successivo può ritentare la stessa versione. La messa in coda conserva prima una copia locale. | Percorso verificato nel codice. Prova di errore temporaneo e riapertura su Android da eseguire. |
| P1, attesa della replica | Dopo l’esito di applicazione, **Salva bozza con nome** esporta la bozza. La richiesta locale viene rimossa solo dopo la rilettura della copia esportata. | Percorso verificato nel codice. Prova sul telefono con replica sospesa da eseguire. |
| P2, descrizioni Markdown | Il parser ammette `## Archive` dentro un blocco di codice in creazione e modifica. | Due regressioni Kotlin coprono il marcatore dentro e fuori dal blocco. |
| P2, limite di 4 MiB | L’editor controlla la dimensione UTF-8 prima di accettare la modifica. Il dialogo conserva il testo se la modifica supera il limite. | Percorso verificato nel codice. Prova dal dialogo Android da eseguire. |

Compilazione debug riuscita con JDK 17, Gradle 8.13 e SDK 36. Superati 11 test Kotlin e 40 test Fedora offscreen. L’APK Android 0.1.0 (codice versione 3) ha SHA-256 `bd681f8eaca5c5bf88aaf9191428a06319c6bd8f989d2c60e5a97b2bd30ad85a` e la stessa firma debug dell’APK precedente. I sorgenti compilati coincidono con quelli del working tree. L2 sulla configurazione reale, L3 e L4 restano da eseguire sulla candidata corretta.

### Preparazione del collaudo sul telefono

Ripetuta con esito positivo la simulazione L2 su due istanze temporanee di Syncthing. La bozza generata con il parser corretto includeva una descrizione con `## Archive` dentro un blocco di codice. La board replicata dopo l’applicazione coincideva byte per byte con la bozza. La seconda prova ha confermato la replica di una modifica Fedora e la conservazione separata della bozza in conflitto.

Verificati su Fedora l’associazione delle sottocartelle `Kanban/Prova-Android/Board` e `Kanban/Prova-Android/Scambio` e la leggibilità di `prototipo-kanban.md`. Verificati nuovamente lo SHA-256 dell’APK e la corrispondenza dei sorgenti Android con quelli compilati. Il telefono non era accessibile dalla sessione di lavoro. L2 sulla configurazione reale, L3 e L4 restano da eseguire.

### Prima prova sul telefono

Sull’APK con codice versione 3 e SHA-256 `bd681f8eaca5c5bf88aaf9191428a06319c6bd8f989d2c60e5a97b2bd30ad85a`, il Product Owner ha confermato la creazione e lo spostamento di un’attività e il recupero della bozza con la descrizione dopo la riapertura offline. L3 parziale. Ha segnalato un aggiornamento visivo frequente durante la prova offline, prima della messa in coda.

Il controllo dei file ogni due secondi disabilitava temporaneamente i comandi visibili. Nel working tree, con base `34dae15b942205e88450c30bcd9aebf9cc07716e`, i controlli in background sono serializzati con le operazioni manuali e lasciano i comandi disponibili. Il controllo dell’esito evita lo stato intermedio a ogni passaggio. La correzione va verificata sul telefono con la bozza aperta prima della messa in coda e mentre si attende Fedora. L’invio e il ritorno della replica sulla configurazione reale restano da provare.

Compilazione diretta dei sorgenti Android riuscita con Kotlin 2.2.21 e plugin Compose. Superati 11 test JUnit. Gradle si è fermato all’avvio perché non ha potuto determinare un indirizzo locale per il servizio di gestione dei lock. L’APK con codice versione 4 resta da assemblare.

Sull’APK con codice versione 3, il Product Owner ha confermato che l’attività `Collaudo Android tappa 2` è comparsa in **In Progress** su Fedora e che il telefono ha mostrato l’esito di bozza applicata. L2 sulla configurazione reale parziale. Resta da provare una modifica avviata direttamente su Fedora e riletta sul telefono.

Il Product Owner ha confermato anche il ritorno Fedora → Android. La riga `Modifica da Fedora`, aggiunta alla descrizione su Fedora, era visibile sul telefono dopo la sincronizzazione e la riapertura di `prototipo-kanban.md`. Restano da verificare i percorsi di conflitto e di attesa della replica.

Il Product Owner ha confermato il conflitto con una bozza accodata offline. Android ha proposto **Salva bozza con nome**. La board originale ha conservato la modifica Fedora e il file esportato in **Scambio** conteneva la modifica Android. Prova svolta con l’APK di codice versione 3.

Con lo stesso APK, il Product Owner ha confermato il rilevamento della modifica esterna mentre una bozza locale non inviata era aperta sul telefono. La copia esportata in **Scambio** ha conservato la modifica Android e la board originale la modifica Fedora.

Nel dialogo Android, la prova con `## Archive` ha restituito «Modifica interrotta. Colonna inattesa». Sul modello Kotlin, usando la board effettiva di prova e la descrizione dell’ultima attività, il blocco delimitato da tre accenti gravi o tre tilde a inizio riga è stato accettato. Il messaggio è stato riprodotto senza delimitatori e con uno spazio iniziale prima del delimitatore di apertura. Il testo effettivo nel dialogo resta da verificare.

Il Product Owner ha confermato il salvataggio dal dialogo Android dopo aver sostituito il blocco con tre tilde a inizio riga prima e dopo `## Archive`. Prova riuscita con le tilde. La causa esatta dell’errore al primo tentativo resta da accertare.

Il Product Owner ha confermato che la bozza con il blocco Markdown è rimasta in attesa con il coordinatore fermo ed è stata applicata dopo il riavvio. Il blocco è arrivato nella board Fedora.

Sulla board di prova di 4 MiB, il tentativo di cambiare il titolo da `A` ad `AB` ha mostrato l’avviso di superamento del limite. Il Product Owner ha confermato che il dialogo è rimasto aperto e che `AB` era ancora modificabile. Prova superata sull’APK con codice versione 3.

Con la sola replica di `prototipo-kanban.md` sospesa sul telefono, il Product Owner ha confermato di aver esportato la bozza già applicata da Fedora e di aver potuto aprire un’altra board prima di riattivare la replica. Prova superata sull’APK con codice versione 3.

### APK per verificare la correzione del lampeggio

APK debug 0.1.0, codice versione 4, SHA-256 `3119218a59d718d1516b1a1b8306d2d4916109688059a3ba349284495595536c`. Ramo locale `feature/cr-007`, HEAD `34dae15b942205e88450c30bcd9aebf9cc07716e`, con le correzioni nel working tree. Gradle si è fermato ancora all’avvio sul servizio dei lock. Per questa prova, assemblaggio diretto con Kotlin 2.2.21 e Compose, D8 8.13.19 da AGP 8.13.2, AAPT2, zipalign e apksigner. Risorse binarie, dipendenze e librerie native corrispondono byte per byte a quelle dell’APK di codice versione 3. Aggiornati il DEX dell’app e il codice versione nel manifesto. Verificati integrità, allineamento, identificativo e certificato di firma uguale al precedente. Superati 11 test JUnit e 40 test Fedora offscreen.

Il Product Owner ha confermato sul telefono che i comandi restano stabili sia con una bozza locale aperta sia dopo la messa in coda offline. Prova del difetto visivo superata sull’APK con codice versione 4. Restano da verificare l’applicazione della bozza accodata e il recupero dopo un errore temporaneo del salvataggio locale. L4 ancora da acquisire.

Al ritorno online, il coordinatore ha risposto `conflict`. La base delle richieste corrispondeva alla versione precedente alla prova con replica sospesa, mentre Fedora aveva già applicato quella bozza. La prova del trasferimento senza conflitto sull’APK con codice versione 4 resta da ripetere partendo da una replica aggiornata.

Il Product Owner ha rimosso l’esclusione Syncthing e ha confermato il successo della ripetizione. Verificata su Fedora la ricevuta `71fc52ae6d484058ae041ec38545026f` con esito `applied`. Trasferimento Android → Fedora verificato sull’APK con codice versione 4. Resta la prova di recupero dopo un errore temporaneo del salvataggio locale prima di L4.

Il Product Owner ha scelto di saltare la simulazione via USB di un errore temporaneo del salvataggio locale. Esito sul telefono **non eseguito**. Il recupero ordinario della bozza è stato verificato sull’APK con codice versione 3. L’accettazione L4 dell’APK con codice versione 4 resta da acquisire.

### Accettazione funzionale L4

L’11 dicembre 2026 il Product Owner ha accettato esplicitamente l’APK debug 0.1.0 con codice versione 4, SHA-256 `3119218a59d718d1516b1a1b8306d2d4916109688059a3ba349284495595536c`. La simulazione di un errore temporaneo del salvataggio locale sul telefono resta non eseguita. [DEC-040](../../../registro-decisioni.md#dec-040--accettazione-funzionale-della-tappa-2-android)

### Consolidamento della candidata

I sorgenti accettati sono registrati sul ramo `feature/cr-007`, commit `46cb25ebdd2cfa9814a1ecd9c1e9afa836abc2bd`. Sorgenti e configurazione di build corrispondono alla copia usata per l’APK di codice versione 4. In preparazione della pubblicazione sono stati verificati di nuovo SHA-256, firma debug, pacchetto e versione dell’APK. Ripetuti con esito positivo 11 test Kotlin con JUnit e 40 test Fedora offscreen. Gli esiti sul telefono restano attribuiti agli APK usati nelle rispettive prove.
