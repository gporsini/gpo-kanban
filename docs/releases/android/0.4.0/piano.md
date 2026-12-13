# Piano release Android 0.4.0

Approvato il 13 dicembre 2026 in [DEC-073](../../../registro-decisioni.md#dec-073--piano-android-040). Avvio autorizzato in [DEC-074](../../../registro-decisioni.md#dec-074--avvio-di-android-040). Base `main` a `28997b01b0936f78e375ee32cb12354214da809c`. Ramo locale `release/android-0.4`.

## Interventi in ordine di esecuzione

Si applicano tutti i criteri e le dipendenze del [backlog](../../../backlog.md) per le cinque CR.

1. **CR-028 e CR-030 · alta**. Rendere evidenti e di pari spessore le frecce verticali della CR-022 e quelle orizzontali. Sostituire «Sposta in…» con destra in To Do, entrambe in In Progress e sinistra in Done. Verificare limiti, ordine e conservazione dei dati dopo la replica.
2. **CR-031 · media**. Comprimere ed espandere la checklist per singola scheda con indicatore ed etichetta accessibile. Verificare checklist vuote, singole e multiple senza alterare dati, spunte o altre schede.
3. **CR-029 · alta**. Chiedere conferma indicando il titolo prima di eliminare. Verificare annullamento, salvataggio tramite bozza, riapertura su entrambi i dispositivi e conflitto con modifica esterna. Proteggere le altre attività.
4. **CR-027 · media**. Usare NAS per il destinatario delle bozze in guida, comandi, messaggi e diagnostica del coordinatore. Conservare Fedora per sistema operativo e PC di inizializzazione. Mantenere «Salva bozza» e «Salva bozza con nome…» nel menu. Verificare attesa, errore, conflitto, replica in corso e conferma finale.

Formato Markdown, protocollo di sincronizzazione e funzionamento del coordinatore invariati.

## Collaudo e consegna

- L1 — Test automatici e regressioni su spostamenti, checklist, eliminazione, bozze e messaggi.
- L2 — Percorso Android → NAS → Fedora, replica di ritorno, conflitti e integrità del Markdown verificati in isolamento. Prove su deepviolet saltate per [DEC-076](../../../registro-decisioni.md#dec-076--prove-sul-nas-reale-per-android-040).
- L3 — Prova interattiva sul Galaxy S23 Ultra e riscontro su Fedora GNOME/Wayland. Controllare leggibilità, comandi ai bordi e corrispondenza con la guida.
- L4 — Accettazione esplicita del Product Owner sulla candidata identificata da SHA e impronta APK.

Registrare ambiente, esiti ed evidenze per criterio nel rapporto di collaudo. Rieseguire le prove interessate dopo ogni correzione. Prevedere revisione, aggiornamento della guida e del README pertinente, note di release e APK verificato. Distinguere le modifiche testuali lato NAS dall’APK. Pubblicazione e installazione richiedono autorizzazioni separate.

## Stato dell’esecuzione

Interventi implementati sul ramo locale. Commit applicativo e installazione di prova sul Galaxy S23 Ultra autorizzati in [DEC-075](../../../registro-decisioni.md#dec-075--commit-locale-e-installazione-di-prova-di-android-040). [Verifiche e impronta APK](collaudo.md) · [Note di rilascio](note-di-rilascio.md)

Candidata `7d94fad8bcce5fe230c4a480c991a263a8a57212` installata sul Galaxy S23 Ultra con preferenze conservate e accettata in L4 dal Product Owner. La prova interattiva L3 non ha un esito completo registrato. [Android 0.4.0](https://github.com/gporsini/gpo-kanban/releases/tag/android-v0.4.0) pubblicata e verificata in [DEC-078](../../../registro-decisioni.md#dec-078--pubblicazione-di-android-040). [Accettazione L4](collaudo.md#accettazione-funzionale-l4) · [Verifica della pubblicazione](collaudo.md#verifica-della-pubblicazione)

La [seconda revisione indipendente](collaudo.md#seconda-revisione-indipendente-del-13-dicembre-2026) ha chiuso i tre rilievi sulle CR-031, CR-027 e CR-029. Il [rapporto di collaudo](collaudo.md#correzioni-dopo-la-revisione) registra le verifiche ripetute e la nuova impronta dell’APK preliminare.
