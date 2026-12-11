# Piano GPO Kanban Android 0.1.0

**Approvazione** 10 dicembre 2026, [DEC-034](../../../registro-decisioni.md#dec-034--approvazione-del-piano-android-010).

**Avvio** Tappa 1 autorizzata l'11 dicembre 2026 in [DEC-035](../../../registro-decisioni.md#dec-035--avvio-del-prototipo-android).

## Obiettivo

Realizzare la [CR-007](../../../backlog.md#cr-007--app-android-per-gpo-kanban). Consultare e aggiornare offline su Android le stesse board Markdown usate su Fedora. Syncthing trasferisce i file attraverso la cartella Kanban già sincronizzata con il NAS.

## Tappa 1 — Prototipo di fattibilità

1. Predisporre su Fedora la compilazione di un APK di prova in Kotlin e Jetpack Compose, con il progetto applicativo in `android/`.
2. Selezionare `Documents/Kanban` con il selettore di sistema Android. Conservare il permesso di accesso e verificare la riapertura dopo il riavvio dell’app.
3. Su una copia di prova, aprire una board creata su Fedora, spostare un’attività e spuntare una voce offline. Riaprire il file su Android e poi su Fedora dopo la sincronizzazione. Ripetere il passaggio da Fedora ad Android.
4. Verificare su telefono reale modifica esterna, scrittura interrotta e conflitto di sincronizzazione. Se il file cambia mentre l’app ha modifiche in corso, preservare la versione esterna e proporre **Salva con nome** per le modifiche locali. Verificare che un errore di scrittura lasci l’originale integro o recuperabile e che le modifiche locali si possano recuperare. In caso di conflitto Syncthing, rendere riconoscibili entrambe le versioni e preservarle.

Registrare gli esiti prima di passare alla seconda tappa. L’integrità del file e il recupero delle modifiche sono criteri di passaggio. In caso di esito negativo, riportare il limite riscontrato e rivedere la strategia di salvataggio prima di usare board reali.

**Strategia approvata.** La bozza si salva offline sul telefono. Syncthing trasferisce bozza ed esito attraverso una cartella separata. Il coordinatore su Fedora aggiorna lo stesso file se la base coincide. In caso di divergenza conserva entrambe le versioni. Il collaudo usa due cartelle dedicate e un solo punto di scrittura per la board condivisa. [DEC-036](../../../registro-decisioni.md#dec-036--salvataggio-coordinato-per-il-prototipo-android)

## Tappa 2 — APK 0.1.0 per uso personale

- Aprire una board alla volta dalla cartella scelta. In verticale, mostrare una colonna alla volta con selezione **To Do**, **In Progress** e **Done**.
- Creare e modificare attività, spuntare voci della checklist e spostare attività con **Sposta in…**.
- Rispettare il [formato Markdown](../../../formato-markdown.md). Preservare ordine, descrizioni, colori, scadenze, checklist, terminatori e archivio nelle parti estranee alla modifica. Usare gli stessi file di prova su Android e Fedora. Rimandare trascinamento, schede multiple e gestione dell’archivio.
- Salvare nello stesso file con la strategia verificata nel prototipo. Sospendere l’autosalvataggio all’arrivo di una modifica esterna in presenza di modifiche locali e offrire **Salva con nome**. Mostrare le copie di conflitto come tali.

## Collaudo e consegna

| Livello | Prove previste |
|---|---|
| L1 | Verifiche automatiche sul formato condiviso e sui casi di regressione. Usare almeno una board con descrizioni, colori, scadenze, checklist e archivio. Controllare che il diff di uno spostamento riguardi solo i blocchi e i delimitatori necessari. |
| L2 | Integrazione Android–NAS–Fedora nei due versi. Provare riapertura offline, modifica esterna, scrittura interrotta e copie di conflitto. |
| L3 | Collaudo sul telefono reale di selettore, navigazione tra colonne, creazione, modifica, spostamento e checklist, compresa la verifica in modalità aereo. |
| L4 | Accettazione esplicita del Product Owner sulla candidata identificata da ramo, SHA e versione dell’APK. |

Documentare compilazione, uso dell’APK e limiti osservati. Registrare ramo e SHA di base all’avvio e gli esiti sullo SHA della candidata. Pubblicazione e installazione seguono le autorizzazioni previste dal processo GPO Development.

## Stato della tappa 1

Sorgenti e istruzioni in [android](../../../../android/README.md). Base `main` al commit `c8649a9a861c3f60fa083db92e2c338e95390acf`. Candidata consolidata sul ramo locale `feature/cr-007` al commit `886da32d7dcf9f841142f62bf154a1c0d542c991`.

| Verifica | Esito |
|---|---|
| L1, regressione desktop e coordinatore | 40 test superati, inclusi 5 casi del coordinatore. |
| L1, test Kotlin e compilazione APK | 7 test superati e APK debug `0.1.0-prototype-coordinato` compilato con JDK 17, Gradle 8.13 e SDK 36 in una copia temporanea dei sorgenti locali. |
| L2, file condivisi e recupero | Due istanze temporanee di Syncthing 2.1.7 su Fedora hanno trasferito una bozza offline, la board aggiornata e l'esito. Riprodotto il conflitto preservando entrambe le versioni. Sulla configurazione reale il Product Owner ha confermato il trasferimento di una spunta da Android a deeporange con l'app desktop chiusa. Confermato anche il ritorno della board aggiornata e dell'esito sul telefono. Confermata anche una modifica avviata direttamente da Fedora e riletta su Android. Sulla stessa configurazione il Product Owner ha confermato il conflitto e la conservazione separata della board Fedora e della bozza Android. Ha confermato anche l'attesa della bozza con il coordinatore fermo e l'applicazione dopo il riavvio. |
| L3, prova sul telefono | Parziale. Il Product Owner ha confermato la modifica di una spunta, lo spostamento di un'attività e il recupero della bozza dopo chiusura e riapertura dell'app in modalità aereo. Confermata anche la conservazione di una modifica da salvare durante la rotazione. |
| L4, accettazione | Accettazione funzionale espressa l'11 dicembre per l'APK di prova identificato dal suo SHA-256. APK associato alla candidata indicata sopra. [DEC-037](../../../registro-decisioni.md#dec-037--accettazione-funzionale-del-prototipo-android) |

La revisione ha rilevato che una scrittura esterna tra l'ultimo confronto e la riscrittura può andare persa. Il selettore Android espone lettura e scrittura del documento senza una sostituzione condizionata alla versione letta. Il prototipo coordinato delega la scrittura alla stessa autorità usata dal desktop. [API DocumentsContract](https://developer.android.com/reference/android/provider/DocumentsContract)

Il parser ora conserva le voci di checklist con `U+2029` e i commenti descrittivi simili a una scadenza. La bozza resta nel `ViewModel` quando Android ricrea l'Activity. La prova sul telefono ha confermato che la spunta modificata e il pulsante **Salva bozza per Fedora** restano visibili dopo la rotazione.

### Prova esplorativa del salvataggio coordinato

In una cartella temporanea, un solo processo su Fedora ha applicato allo stesso `.md` la bozza generata dal parser Kotlin con uno spostamento e una spunta. Le prove locali hanno conservato entrambe le versioni quando la base non coincideva. Due richieste divergenti partite dalla stessa base hanno prodotto un'applicazione e un conflitto. Dopo un'interruzione simulata tra scrittura e conferma, il ripristino ha recuperato l'esito prima di accettare un'altra modifica, senza ripetere la scrittura.

La prova esplorativa precede l'integrazione nel prototipo approvata in DEC-036. Le verifiche successive hanno esercitato il coordinatore effettivo, la condivisione locale e il recupero prima di un salvataggio dal normale punto di ingresso desktop.

L'11 dicembre 2026 il Product Owner ha provato l'APK `0.1.0-prototype-coordinato` usando due sottocartelle della condivisione Kanban esistente. Ha modificato una spunta sul telefono e l'ha ritrovata su Fedora con GPO Kanban desktop chiuso al momento della scrittura. Dopo l'aggiornamento dell'elenco Android, ha confermato il ritorno della spunta e l'esito di bozza applicata. Nella prova di conflitto ha confermato che Android ha proposto **Salva bozza con nome**, che `prototipo-kanban.md` ha conservato la modifica Fedora e che il file esportato nella cartella Scambio conteneva la modifica Android. In una prova successiva in modalità aereo ha spostato un'attività e salvato la bozza per Fedora. Dopo la chiusura e riapertura dell'app Android, ancora offline, ha ritrovato l'attività nella nuova colonna e la bozza in attesa. Dopo aver riconnesso il telefono e ricevuto l'esito di bozza applicata, ha modificato una spunta senza salvare e ha confermato che la modifica e il pulsante di salvataggio sono rimasti visibili dopo la rotazione. In una prova con la board aperta sul desktop, ha confermato che GPO Kanban ha segnalato la modifica esterna dopo il salvataggio da Android. Con **Ricarica dal disco…** ha visualizzato la nuova spunta nella stessa board, senza chiuderla. Infine ha modificato una spunta direttamente su Fedora e ha confermato di ritrovarla sul telefono dopo la sincronizzazione e la riapertura di `prototipo-kanban.md`. A coordinatore fermo ha salvato una nuova spunta da Android e ha confermato che la bozza è rimasta in attesa. Dopo il riavvio ha verificato l'esito di bozza applicata e la spunta su Fedora.

## Stato della tappa 2

Avvio autorizzato l’11 dicembre in [DEC-039](../../../registro-decisioni.md#dec-039--avvio-della-tappa-2-android). Il Product Owner ha comunicato il superamento della seconda revisione della candidata `1fefb212adf9b88d77eec1873ed4872d56c8e6d8`. I quattro rilievi sono stati corretti nell’APK di collaudo con codice versione 3. Gli esiti delle prove sul telefono sono registrati nel [rapporto di collaudo](collaudo.md#prima-prova-sul-telefono).

### Ripresa del collaudo

1. Assemblato l’APK debug 0.1.0 con codice versione 4 sul ramo `feature/cr-007`, HEAD `34dae15b942205e88450c30bcd9aebf9cc07716e`, con le correzioni nel working tree. Verificati identificativo, firma e SHA-256. Gradle si è fermato all’avvio sul servizio dei lock, quindi l’APK di prova è stato assemblato con gli strumenti dell’SDK Android. [Rapporto di assemblaggio e collaudo](collaudo.md#apk-per-verificare-la-correzione-del-lampeggio)
2. Sul telefono, verificare che i comandi restino stabili con una bozza locale aperta e durante l’attesa dell’esito di Fedora. La stabilità è stata confermata. La simulazione di un errore temporaneo del salvataggio locale è stata saltata su indicazione del Product Owner.
3. Esiti registrati e accettazione L4 acquisita per l’APK con codice versione 4 in [DEC-040](../../../registro-decisioni.md#dec-040--accettazione-funzionale-della-tappa-2-android). Le prove svolte con l’APK di codice versione 3 restano attribuite a quell’APK.

## Consolidamento e pubblicazione

La candidata accettata in L4 è consolidata nel commit `46cb25ebdd2cfa9814a1ecd9c1e9afa836abc2bd` di `feature/cr-007`. La pubblicazione su GitHub è autorizzata in [DEC-041](../../../registro-decisioni.md#dec-041--consolidamento-e-pubblicazione-di-android-010). La consegna comprende l’APK debug accettato, il tag `android-v0.1.0` e i sorgenti del coordinatore Fedora. [Note di rilascio](note-di-rilascio.md)

Pubblicazione verificata l’11 dicembre 2026. Il tag `android-v0.1.0` punta a `a59ee30303914017388196b85f6c729fd9d591d2`. Verificati l’APK scaricato e l’archivio sorgente. [GitHub Release](https://github.com/gporsini/gpo-kanban/releases/tag/android-v0.1.0)
