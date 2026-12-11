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

L’app conserva una bozza locale modificabile e una richiesta immutabile dopo la messa in coda. Quando una richiesta è in coda, l’editor riprende dopo l’esito e l’arrivo della replica oppure dopo l’esportazione del conflitto. Il limite per board è 4 MiB. La revisione indipendente è in attesa.
