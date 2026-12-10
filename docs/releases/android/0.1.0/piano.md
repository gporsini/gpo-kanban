# Piano GPO Kanban Android 0.1.0

**Approvazione** 10 dicembre 2026, [DEC-034](../../../registro-decisioni.md#dec-034--approvazione-del-piano-android-010).

**Avvio** In attesa di autorizzazione esplicita per il prototipo.

## Obiettivo

Realizzare la [CR-007](../../../backlog.md#cr-007--app-android-per-gpo-kanban). Consultare e aggiornare offline su Android le stesse board Markdown usate su Fedora. Syncthing trasferisce i file attraverso la cartella Kanban già sincronizzata con il NAS.

## Tappa 1 — Prototipo di fattibilità

1. Predisporre su Fedora la compilazione di un APK di prova in Kotlin e Jetpack Compose, con il progetto applicativo in `android/`.
2. Selezionare `Documents/Kanban` con il selettore di sistema Android. Conservare il permesso di accesso e verificare la riapertura dopo il riavvio dell’app.
3. Su una copia di prova, aprire una board creata su Fedora, spostare un’attività e spuntare una voce offline. Riaprire il file su Android e poi su Fedora dopo la sincronizzazione. Ripetere il passaggio da Fedora ad Android.
4. Verificare su telefono reale modifica esterna, scrittura interrotta e conflitto di sincronizzazione. Se il file cambia mentre l’app ha modifiche in corso, preservare la versione esterna e proporre **Salva con nome** per le modifiche locali. Verificare che un errore di scrittura lasci l’originale integro o recuperabile e che le modifiche locali si possano recuperare. In caso di conflitto Syncthing, rendere riconoscibili entrambe le versioni e preservarle.

Registrare gli esiti prima di passare alla seconda tappa. L’integrità del file e il recupero delle modifiche sono criteri di passaggio. In caso di esito negativo, riportare il limite riscontrato e rivedere la strategia di salvataggio prima di usare board reali.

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
