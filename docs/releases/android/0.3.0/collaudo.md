# Collaudo — Android 0.3.0

12 dicembre 2026. Candidata applicativa `7e1acf0520086a9a792b8b4accc4f104ff490fde` sul ramo locale `release/android-0.3` nel clone isolato. Base `3ae3720f77bdf31020cc5281a544449ab173afdd`, verificata anche su GitHub. Verifiche eseguite su Fedora con JDK 17, Gradle 8.13, Android SDK 36, Build Tools 35.0.0 e Kotlin 2.2.21 con Compose.

| Livello | Criterio | Esito ed evidenza |
|---|---|---|
| L1 | Regressioni Kotlin e CR-022 | OK. 16 test JUnit. Il riordino conserva i byte dei record con titoli uguali, colore, scadenza, descrizione con blocco Markdown, checklist, spunte e archivio. Verificati entrambi i versi, i limiti e il caso del file senza terminatore finale. |
| L1 | APK e CR-020 | OK. Pacchetto `io.github.gporsini.gpokanban.prototype`, versione `0.3.0`, codice `6`. Verificati allineamento e firma con Build Tools e confronto del certificato con l’APK 0.2.0 accettato. Verificata nell’APK la corrispondenza byte per byte della licenza GPL v3, della Apache 2.0 e degli avvisi per i 58 artefatti risolti. |
| L1 | Regressioni Fedora | OK. 60 test offscreen, inclusi coordinatore e conflitti. |
| L2 locale | Applicazione, replica e conflitto della bozza riordinata | OK in cartelle temporanee. Riordino eseguito dal sorgente Kotlin e inviato con una richiesta del protocollo in uso. Il coordinatore ha applicato la richiesta e il parser Fedora ha riletto la board. La copia di ritorno simulata coincide byte per byte. Dopo la modifica divergente risultano conservate la board Fedora e la bozza. Sincronizzazione delle cartelle simulata tramite copia locale. |
| L2 | Integrazione con deepviolet e Syncthing sul telefono | Da eseguire sulla coppia di prova con l’APK identificato. Include la replica di ritorno e il conflitto dopo accodamento offline. Prima di riconnettere Android, verificare che la modifica Fedora sia stata applicata sul NAS. |
| L3 | CR-019 e CR-020 | Da eseguire sul telefono fisico, compresi i diversi stati della bozza, il recupero dopo una modifica esterna ricevuta prima dell’accodamento, annullamento e conferma della rilettura, recupero precedente, rotazione e apertura della licenza in modalità aereo. |
| L3 | CR-021 e CR-022 | Da eseguire sul telefono fisico. Controllare contrasto su sfondo chiaro e scuro, comandi disabilitati, ritorno al colore predefinito, etichette delle frecce e riapertura della board riordinata. |
| L3 | Aggiornamento dalla 0.2.0 | Da eseguire su configurazione di prova. ADB non rileva telefoni connessi. Controllare cartelle, permessi, bozza persistente e versione in **Info**. |
| L4 | Accettazione del Product Owner | Da eseguire dopo l’identificazione della candidata e il collaudo. |

## Revisione indipendente del piano

Revisione del 12 dicembre 2026 favorevole con tre rilievi documentali, tutti recepiti. Il piano distingue il recupero dopo una modifica esterna prima dell’accodamento dal conflitto successivo all’invio. La prova L2 richiede l’applicazione della modifica Fedora su deepviolet prima di riconnettere Android. Nello stato del progetto i collegamenti a DEC-064 e DEC-065 sono separati e puntano alle rispettive decisioni. La revisione indipendente riguardava i documenti del piano.

## Revisione locale del codice

Controllato il diff delle quattro CR. Il menu cambia il comando di salvataggio secondo lo stato già calcolato dall’app. L’esportazione del recupero precedente resta disponibile accanto allo stato. Il riordino scambia due blocchi Markdown adiacenti e passa dallo stesso flusso di modifica e salvataggio delle altre operazioni. Verificati perimetro, guida, note e dipendenze di esecuzione. Resta la prova interattiva sulle schermate della candidata.

## Identificazione dell’APK di prova

Ricompilato dall’archivio del commit applicativo con Gradle 8.13 e `:app:testDebugUnitTest :app:assembleDebug`. Ripetuti sull’archivio i 16 test Kotlin, i 60 test Fedora e la prova locale con replica simulata. APK per il collaudo `gpo-kanban-android-0.3.0-7e1acf0.apk`, SHA-256 `ee0a9bd7003bff7412a1da33ab9ffeaad65b70f674554b31dd575c9d0f594bdc`. I contenuti delle 115 voci ZIP coincidono con l’APK preliminare. L’ordine delle voci nell’archivio è cambiato e l’impronta dell’APK è diversa. Certificato debug SHA-256 `07340cf85d766e3ae57d0d290ae63b52caa587acbef574dbee1a6609ba779e0e`, identico alla 0.2.0. Commit applicativo registrato in [DEC-068](../../../registro-decisioni.md#dec-068--consolidamento-locale-della-candidata-android-030).
