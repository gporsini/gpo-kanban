# Piano release Android 0.3.0

**Stato** — Approvato il 12 dicembre 2026 in [DEC-066](../../../registro-decisioni.md#dec-066--approvazione-del-piano-android-030). Avvio autorizzato in [DEC-067](../../../registro-decisioni.md#dec-067--avvio-di-android-030). Candidata applicativa `7e1acf0520086a9a792b8b4accc4f104ff490fde` su `release/android-0.3` accettata in L4 il 12 dicembre 2026 in [DEC-070](../../../registro-decisioni.md#dec-070--accettazione-funzionale-di-android-030). Pubblicazione autorizzata in [DEC-071](../../../registro-decisioni.md#dec-071--autorizzazione-alla-pubblicazione-di-android-030).

**Obiettivo** — Semplificare l’uso della board sul telefono: comandi più facili da trovare, schede leggibili e riordinabili nella stessa colonna, informazioni e licenza disponibili offline. Le quattro CR, registrate in [DEC-052](../../../registro-decisioni.md#dec-052--registrazione-delle-cr-019022-per-android) e destinate al ciclo Android 0.3.0 in [DEC-055](../../../registro-decisioni.md#dec-055--approvazione-e-avvio-fedora-070), sono implementate sul ramo di sviluppo. Le [verifiche preliminari](collaudo.md) registrano l’APK di prova e gli esiti prima del collaudo sul telefono.

## Perimetro e criteri di accettazione

| CR | Intervento | Criteri di accettazione | Dipendenze |
|---|---|---|---|
| [CR-019](../../../backlog.md#cr-019--android--semplificare-il-menu) | Un solo menu con **Apri…**, **Salva bozza** oppure **Salva bozza con nome…**, **Abbandona modifiche e rileggi…** quando pertinente, **Configurazione…**, **Guida**, **Info**, in quest’ordine. **Aggiorna esito** resta nella schermata della board. | Verificare le voci a board chiusa, a board appena aperta, con modifiche locali, con una bozza in coda, in attesa di replica e in conflitto. Con modifiche Android ancora locali, salvare una modifica da Fedora e far arrivare la nuova replica prima di accodare. Usare **Aggiorna esito** per rilevare la modifica. Verificare che **Salva bozza con nome…** esporti la versione Android e che la board condivisa conservi la modifica Fedora. Conferma e annullamento della rilettura hanno l’esito atteso. I recuperi esistenti, compresa l’esportazione della bozza precedente, restano raggiungibili nel contesto pertinente. | Menu e stati della bozza della CR-017. |
| [CR-020](../../../backlog.md#cr-020--android--informazioni-e-licenza-gpl-v3) | Completare **Info** con GPO Kanban, versione in esecuzione, GPO Software, credito pubblico **GPO**, Kotlin e Jetpack Compose, e licenza GPL-3.0-only. | Dal telefono in modalità aereo aprire **Info** e il testo integrale della licenza. Confrontare la versione con quella dichiarata dall’APK e verificare licenza e avvisi delle dipendenze nell’APK distribuito. | Schermata Info della CR-017 e metadati della build. |
| [CR-021](../../../backlog.md#cr-021--android--colore-su-tutta-la-scheda) | Estendere il colore scelto a tutta la scheda, comprese descrizione, checklist e comandi. Adattare testi, icone e controlli allo sfondo. | Usare una scheda con sfondo chiaro e una con sfondo scuro, entrambe con descrizione e checklist. Controllare copertura e leggibilità anche con i comandi disabilitati. Rimuovere il colore e verificare il ritorno allo sfondo predefinito. | Colore delle attività della CR-018. |
| [CR-022](../../../backlog.md#cr-022--android--riordinare-le-schede-nella-stessa-colonna) | Aggiungere **↑** e **↓** prima di **Sposta in…**. Ogni pressione sposta la scheda di un posto nella colonna. I pulsanti hanno etichette accessibili e rispettano i limiti della colonna e lo stato modificabile della board. | Provare entrambi i versi, la prima e l’ultima scheda e una colonna con una sola attività. Dopo il salvataggio e la riapertura su Android e Fedora, controllare ordine, descrizioni, colori, scadenze, checklist e spunte. | Spostamento attività della CR-007 e formato Markdown condiviso. |

Il coordinatore NAS di Fedora 0.7.0 serve alla prova di integrazione. Il lavoro applicativo riguarda Android e usa il formato Markdown e il protocollo delle bozze già in uso. La [CR-027](../../../backlog.md#cr-027--indicare-il-nas-come-destinatario-delle-bozze), che riguarda anche la diagnostica del coordinatore, resta aperta per una pianificazione separata. La guida Android recepisce i nomi delle voci modificati dalla CR-019.

## Sequenza di lavoro

1. Verificare la base all’avvio. Il `main` del clone di lavoro, il riferimento locale `origin/main` e il `main` su GitHub coincidono, alla stesura, su `3ae3720f77bdf31020cc5281a544449ab173afdd`. Usare un ramo dedicato `release/android-0.3` dopo l’autorizzazione, distinto dal ramo della precedente Fedora 0.3.0.
2. Verificare l’ambiente di build indicato nel [README Android](../../../../android/README.md) e la disponibilità della firma compatibile con l’APK 0.2.0. Nella precedente release Gradle si bloccava sul servizio dei lock nella sessione di lavoro. Se il problema si ripresenta, usare un ambiente in cui Gradle funziona oppure documentare e verificare il percorso di assemblaggio alternativo già usato. [Collaudo Android 0.2.0](../0.2.0/collaudo.md#verifica-al-consolidamento)
3. Eseguire CR-019 e CR-020, con particolare attenzione all’accesso al recupero delle bozze dal menu semplificato, alla lettura offline della licenza e agli avvisi da includere per le dipendenze effettivamente distribuite.
4. Eseguire CR-021 e CR-022. Riutilizzare il salvataggio delle bozze e verificare che lo spostamento preservi il contenuto Markdown delle attività anche quando i titoli coincidono.
5. Aggiornare la guida nell’app e il README Android. Preparare note di rilascio, rapporto di collaudo e APK `0.3.0`, con codice versione proposto `6` e lo stesso identificativo dell’app. Verificare che l’APK aggiorni la 0.2.0 conservando cartelle configurate, permessi e bozze già presenti.

## Collaudo

| Livello | Prova ed evidenza attesa |
|---|---|
| **L1 — Automatico** | Compilare i sorgenti, eseguire le regressioni Kotlin e verificare riordino, limiti della colonna, titoli uguali e conservazione dei dati Markdown. Controllare pacchetto, versione, firma, licenza e avvisi nell’APK. |
| **L2 — Integrazione** | Su una coppia Board/Scambio dedicata, accodare offline una bozza con riordino, farla applicare dal coordinatore su deepviolet e verificare il risultato su Fedora e la replica di ritorno sul telefono. Per il conflitto, partire dalla stessa versione su entrambi i dispositivi. Scollegare il telefono, riordinare e accodare da Android. Modificare la stessa board su Fedora, salvare e attendere la conferma che il coordinatore ha applicato la modifica sul NAS. Solo allora riconnettere Android, attendere l’esito di conflitto ed esportare la bozza. Verificare che la board condivisa contenga la modifica Fedora e che la copia esportata conservi il riordino Android. |
| **L3 — Telefono fisico** | Aggiornare dalla 0.2.0 sulla configurazione di prova e controllare i criteri delle quattro CR. Includere il recupero della bozza dopo chiusura o rotazione, le voci del menu nei diversi stati e l’accesso offline alla licenza. |
| **L4 — Accettazione** | Il Product Owner prova e accetta esplicitamente la candidata identificata da ramo, SHA del commit, versione, codice versione e SHA-256 dell’APK. |

Registrare gli esiti per singolo criterio, l’ambiente, le eventuali prove omesse e le verifiche ripetute dopo le correzioni. Completare revisione e Definition of Done prima della richiesta di accettazione. La pubblicazione, se autorizzata dopo L4, usa il tag `android-v0.3.0` e allega l’APK della candidata accettata.

## Avvio

Avvio autorizzato dal Product Owner in [DEC-067](../../../registro-decisioni.md#dec-067--avvio-di-android-030). Ramo `release/android-0.3` nel clone isolato, base `3ae3720f77bdf31020cc5281a544449ab173afdd`, verificata anche su GitHub.
