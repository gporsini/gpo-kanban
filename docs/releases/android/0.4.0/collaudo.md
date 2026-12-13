# Collaudo Android 0.4.0

13 dicembre 2026. Candidata applicativa `7d94fad8bcce5fe230c4a480c991a263a8a57212` sul ramo locale `release/android-0.4`, dalla base `28997b01b0936f78e375ee32cb12354214da809c`. Sviluppo autorizzato in [DEC-074](../../../registro-decisioni.md#dec-074--avvio-di-android-040). Le verifiche preliminari sono state svolte sul working tree. Il diff applicativo del commit ha la stessa impronta del diff verificato nella seconda revisione.

Ambiente di prova Fedora Workstation 45, Python 3.15.2, PySide6 6.12.1, JDK 17, Gradle 8.13, Android SDK 36, Build Tools 35.0.0, Kotlin 2.2.21 con Compose. Dipendenze Android risolte dalle configurazioni del progetto.

| Livello | Esito | Evidenza |
|---|---|---|
| L1 | OK, verifiche preliminari | `:app:testDebugUnitTest` e `:app:assembleDebug` completati. Superati 19 test Kotlin, 60 test Fedora offscreen e 60 con Mutter/Wayland su monitor virtuale isolato. |
| L2 | OK in isolamento. Non eseguito su deepviolet per DEC-076 | Il modello Kotlin compilato ha prodotto una bozza su una board CRLF. Il coordinatore eseguito in una directory temporanea ha elaborato la richiesta secondo il protocollo esistente. La replica è stata simulata copiando i file in sequenza. |
| L3 | Non eseguito come prova completa | L’avvio sul Galaxy S23 Ultra è stato verificato al termine dell’installazione. Manca un esito per la prova interattiva pianificata e il riscontro Fedora GNOME/Wayland. |
| L4 | Accettata dal Product Owner | [DEC-077](../../../registro-decisioni.md#dec-077--accettazione-funzionale-di-android-040), con le prove su NAS reale saltate in DEC-076. |

La sessione GNOME corrente non ha attivato le finestre richieste da 24 test Qt. Gli stessi test sono stati ripetuti con successo in un compositore Wayland isolato. La prova automatica resta distinta dal riscontro interattivo L3.

| CR | Verifiche eseguite | Verifiche prive di esito |
|---|---|---|
| CR-027 | Revisione dei testi in guida, menu, messaggi e coordinatore. Ricevuta alterata riconosciuta dal coordinatore con diagnostica riferita al NAS. Eseguiti in isolamento i casi di attesa, esito prima della replica, ritorno della board e conflitto. | Riscontro interattivo di guida e messaggi. Saltate le prove dipendenti dal NAS reale. |
| CR-028 | Verificati nel codice disegno comune e area di tocco di 48 dp, con comandi verticali disabilitati ai limiti del riordino. Test Kotlin di riordino, comprese schede omonime. | Leggibilità, contrasto e azionabilità sul telefono. |
| CR-029 | Test di eliminazione di una scheda con dati e titolo condiviso da un’altra scheda. Sul coordinatore in isolamento la bozza ha eliminato solo la scheda richiesta. In conflitto sono rimaste entrambe le versioni. | Conferma, annullamento e recupero locale sul telefono. Saltati salvataggio e conflitto con replica reale. |
| CR-030 | Test di transito di una sola attività tra tre colonne. In isolamento Fedora ha riaperto la board con la scheda in coda alla colonna di destinazione e con colore, scadenza, descrizione, checklist e spunte integri. | Comandi visibili e comportamento ai bordi sul telefono. Saltata la riapertura dopo la replica reale. |
| CR-031 | Test di identità delle schede durante riordino, modifica, spostamento, eliminazione e creazione, anche con titoli duplicati. Stato visivo gestito separatamente dai dati della bozza. | Prova interattiva con checklist vuote, singole e multiple su più schede e riapertura della board. |

APK preliminare prima della revisione, versione 0.4.0, codice versione 7, identificativo `io.github.gporsini.gpokanban.prototype`. SHA-256 `709531fb4a0c27b85b7ab4a36298a2fda0be1697c0341d820ba5cc00ab04a002`. Firma verificata con `apksigner`. Certificato debug SHA-256 `07340cf85d766e3ae57d0d290ae63b52caa587acbef574dbee1a6609ba779e0e`, coincidente con quello della 0.3.0.

Revisione del diff svolta nella sessione di sviluppo. Guida, README Android, architettura, note di rilascio e backlog aggiornati. Definition of Done aperta per verifica dei criteri sul telefono, integrazione reale e accettazione.

## Revisione indipendente del 13 dicembre 2026

Esito con tre rilievi aperti. Esaminato il working tree di `release/android-0.4` sulla base indicata sopra, coincidente con `main` su GitHub. SHA-256 di `git diff HEAD -- android/app gpo_kanban/coordinator.py` pari a `5eb59641d97d03f2f3abb23bdb8856fba600fc59ce67ee083a4442608e240915`. Manca ancora lo SHA della candidata.

1. **P2 · CR-031 · Checklist vuota.** In `MainActivity.kt` alle righe 413 e 800 la vista omette il pulsante e il modello rifiuta il cambio di stato a zero voci. Il criterio del backlog richiede di comprimere ed espandere anche la checklist vuota. Rendere disponibile il comando con stato e azione accessibili. Verificare su due schede che entrambe le transizioni lascino invariati il Markdown e lo stato dell’altra scheda.
2. **P2 · CR-027 · Recupero prima dell’accodamento.** Il [README Android](../../../../android/README.md#recupero) suggerisce sempre **Aggiorna esito**. Se Scambio è indisponibile durante `pairedWorkspace()` in `queue` (righe 680–692), la richiesta non viene creata. `update` (righe 606–620) controlla soltanto le modifiche esterne per una bozza locale. Distinguere nella guida e nel messaggio il caso in cui occorre ripristinare Scambio e ripetere **Salva bozza** da quello in cui la richiesta è già in coda e si può usare **Aggiorna esito**.
3. **P3 · CR-029 · Prova di conflitto.** Il [passo 5 sul telefono](../../../../android/README.md#collaudo-su-telefono) può verificare solo una modifica esterna prima dell’invio. Per garantire il conflitto partire dalla stessa base, accodare l’eliminazione offline con **Salva bozza**, modificare la board da Fedora e attendere la conferma del NAS prima di riconnettere Android. Verificare l’esito di conflitto, la copia esportata e la versione sul NAS. Tenere separata la procedura con coordinatore locale.

Ripetuti in copia temporanea 19 test Kotlin e 60 test Fedora offscreen, tutti superati. Una prova aggiuntiva su JVM ha prodotto 384 varianti con titoli uguali, riordino, spostamenti adiacenti ed eliminazioni fino alla board vuota, con LF o CRLF, con e senza archivio e a capo finale. Verificate identità e descrizioni nel modello Kotlin e rilettura con il parser Fedora di colori, scadenze e spunte. Verificati versione, firma e impronta dell’APK preliminare già presente. I rilievi derivano dalla lettura del codice e della guida. Nessuna prova su telefono o NAS reale in questa revisione. Ripetere le verifiche interessate dopo le correzioni.

## Correzioni dopo la revisione

Correzioni del 13 dicembre 2026 verificate nel working tree di `release/android-0.4`. SHA-256 di `git diff HEAD -- android/app gpo_kanban/coordinator.py` pari a `1defb44ce26434ee46be19e8e4f0dd570a2a14167152f3569d21cc81eea1e0d0`.

- **CR-031.** Il comando **Sottoattività** è disponibile anche quando il conteggio è zero. Stato e azione accessibile seguono la singola scheda. Sul modello Android sono state compresse ed espanse una checklist vuota e una con una voce spuntata. Lo stato dell’altra scheda e i byte del Markdown sono rimasti intatti.
- **CR-027.** Se la verifica delle cartelle fallisce prima di creare la richiesta, la bozza resta sul telefono e il messaggio indica **Salva bozza**. Dopo l’accodamento, il messaggio indica **Aggiorna esito** per riprendere la stessa richiesta. In Android simulato sono stati verificati bozza locale intatta, assenza della richiesta prima del nuovo salvataggio, riuso dello stesso identificativo e contenuto dopo l’accodamento, e lettura della ricevuta di conflitto.
- **CR-029.** Il passo 5 della prova sul telefono richiede di accodare l’eliminazione offline sulla base condivisa e aspettare la conferma della modifica Fedora dal NAS prima di riconnettere Android. In isolamento il coordinatore ha confermato prima la modifica Fedora e poi rifiutato la bozza Android per conflitto. Verificati conservazione della board sul NAS e contenuto della bozza in coda.

Ripetuti con successo i 19 test Kotlin e i 60 test Fedora offscreen. Entrambe le prove mirate sul modello Android sono passate in una copia temporanea con Robolectric 4.15.1, Android API 34 e fornitore di file simulato. APK aggiornato in `android/app/build/outputs/apk/debug/app-debug.apk`, versione 0.4.0, codice versione 7. SHA-256 `de83b4ac5a4a7e9f8e5af815349b94f0e1b4a7e811dda98023bd08a525b88234`, con firma verificata e certificato debug identico alla 0.3.0. Restano il collaudo L2 e L3 sui dispositivi reali e l’accettazione L4.

## Seconda revisione indipendente del 13 dicembre 2026

**Esito favorevole. Chiusi i tre rilievi.** Sul ramo locale `release/android-0.4` la base `28997b01b0936f78e375ee32cb12354214da809c` coincide con `main` su GitHub. Verificate le impronte del diff e dell’APK indicate nella sezione precedente, la versione e la firma. Le modifiche sono ancora nel working tree.

| Rilievo | Verifica della correzione |
|---|---|
| P2 · CR-031 | Il pulsante compare anche a zero voci e il codice espone stato e azione accessibili. Nel modello Android la compressione e l’espansione agiscono su una scheda alla volta e lasciano invariato il Markdown. La checklist vuota resta compressa dopo il riordino e il passaggio alla colonna adiacente. |
| P2 · CR-027 | Messaggi e [guida al recupero](../../../../android/README.md#recupero) distinguono **Salva bozza** da **Aggiorna esito**. Con Scambio indisponibile prima dell’accodamento, la copia locale si recupera ricreando il modello e manca una richiesta pendente. Dopo l’accodamento, ricreando il modello e ripetendo il controllo, identificativo e contenuto della richiesta rimangono invariati. |
| P3 · CR-029 | Il [passo 5](../../../../android/README.md#collaudo-su-telefono) separa la prova NAS da quella locale. Partendo dalla stessa base, il coordinatore isolato ha confermato la modifica Fedora prima di ricevere la richiesta di eliminazione generata da Android simulato. Ricevuta di conflitto associata alla richiesta corretta, versione Fedora e bozza Android integre. |

Superati 19 test Kotlin del progetto, 60 test Fedora offscreen e 4 prove sul modello con Robolectric 4.15.1 e API 34. Le quattro prove sono state eseguite nella copia temporanea. La replica è stata simulata. Al momento della revisione restavano da verificare sui dispositivi reali la sincronizzazione, l’esportazione da Android e l’interfaccia, inclusa l’accessibilità.

## Installazione di prova sul telefono

Ricompilati i sorgenti estratti dal commit `7d94fad8bcce5fe230c4a480c991a263a8a57212`. Superati 19 test Kotlin e 60 test Fedora offscreen. Le 115 voci dell’APK ricompilato hanno lo stesso contenuto dell’APK autorizzato.

Aggiornamento autorizzato in [DEC-075](../../../registro-decisioni.md#dec-075--commit-locale-e-installazione-di-prova-di-android-040). Sul Galaxy S23 Ultra (SM-S918B, Android 17) è stata verificata la firma dell’APK 0.3.0 già installato, codice versione 6. ADB ha aggiornato in-place alla 0.4.0, codice versione 7, con esito positivo. L’APK installato coincide con quello autorizzato, SHA-256 `de83b4ac5a4a7e9f8e5af815349b94f0e1b4a7e811dda98023bd08a525b88234`.

L’identità dell’app per Android e l’impronta delle preferenze coincidono prima e dopo l’aggiornamento. I file di bozza e di recupero erano assenti in entrambe le verifiche. La schermata principale si è avviata con esito positivo in ADB. Il collaudo dell’aggiornamento con bozze preesistenti non è stato eseguito.

## Accettazione funzionale L4

Il Product Owner ha espresso l’accettazione funzionale il 13 dicembre 2026 in [DEC-077](../../../registro-decisioni.md#dec-077--accettazione-funzionale-di-android-040) per le CR-027–031. Candidata `7d94fad8bcce5fe230c4a480c991a263a8a57212` su `release/android-0.4`, APK 0.4.0 installato sul Galaxy S23 Ultra, codice versione 7, SHA-256 `de83b4ac5a4a7e9f8e5af815349b94f0e1b4a7e811dda98023bd08a525b88234`. Il collaudo su deepviolet è stato saltato in [DEC-076](../../../registro-decisioni.md#dec-076--prove-sul-nas-reale-per-android-040). Pubblicazione autorizzata in [DEC-078](../../../registro-decisioni.md#dec-078--pubblicazione-di-android-040).

## Verifica della pubblicazione

Pubblicata il 13 dicembre 2026 la [GitHub Release Android 0.4.0](https://github.com/gporsini/gpo-kanban/releases/tag/android-v0.4.0). Il tag remoto `android-v0.4.0` punta a `c5aee963a4a06900bb0a0a7f75eb468c71be041b` ed è integrato in `main`. Il commit di distribuzione aggiunge soltanto documentazione alla candidata accettata.

Lo SHA-256 dell’APK scaricato dalla release coincide con quello di DEC-077. Gli archivi sorgente ZIP e tar.gz contengono gli stessi 88 file del tag. I 60 test Fedora offscreen sono passati dall’albero del tag. Su GitHub Fedora 0.7.0 resta la release più recente.
