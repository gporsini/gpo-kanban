# Stato progetto — GPO Kanban

Aggiornato l'11 dicembre 2026.

## Situazione

- Il 7 dicembre 2026 è stata installata la 0.4.0 nel profilo Fedora personale dal tag pubblicato. Verificati i file, la versione, il lanciatore e l’avvio su Wayland. Conservati la copia 0.3.1 e il suo lanciatore di riserva. [DEC-033](registro-decisioni.md#dec-033--installazione-personale-della-040-su-fedora)

- Versione stabile: [0.4.0](https://github.com/gporsini/gpo-kanban/releases/tag/v0.4.0), pubblicata il 7 dicembre 2026. Tag `v0.4.0` su `60cbeaf73ab01f1dc15e81d67790fd294e91ad5f`. Archivio sorgente verificato rispetto al tag, 35 test offscreen superati.

- Versione stabile: [0.3.1](https://github.com/gporsini/gpo-kanban/releases/tag/v0.3.1), pubblicata il 6 dicembre 2026 su `main`. Il tag `v0.3.1` punta a `e8cd4a00e227bd5016d04b737155f3acd8429ca6`. Verificati pagina Release, archivio sorgente e corrispondenza al codice accettato in L4.
- Versione precedente: [0.3.0](https://github.com/gporsini/gpo-kanban/releases/tag/v0.3.0), pubblicata il 6 dicembre 2026 su `main`. Il tag `v0.3.0` punta a `b9aa3bcc66273e994f5141070d3fe55375d65cfb`.
- Versione precedente: [0.2.0](https://github.com/gporsini/gpo-kanban/releases/tag/v0.2.0), pubblicata il 4 dicembre 2026 su `main`. Il tag `v0.2.0` punta a `755b8f325fc455259498dfd5e3b909d35a6eb516` e contiene il codice applicativo accettato in L4. L’archivio sorgente è stato scaricato e verificato.
- Versione precedente: [0.1.0](https://github.com/gporsini/gpo-kanban/releases/tag/v0.1.0), pubblicata il 3 dicembre 2026 sul ramo `main`. Il tag `v0.1.0` punta a `717ac56dc01b28a735ee00333bbfef28e7da2abc`. SHA applicativo accettato in L4: `5c6caedf74776a77610d21b066c73fae3f4c7dc8`.
- Base di sviluppo: `3da7d96b6b8d93ce878ed0f0384e97d6e11a74ce`. Il ramo locale `release/0.1` è stato integrato in `main` con fast-forward. La pubblicazione è stata verificata sul remoto.
- Applicazione desktop avviabile dal clone Fedora con la procedura del [README](../README.md).
- Installazione personale su Fedora confermata dal Product Owner il `2026-12-03`. Verificati versione 0.1.0, corrispondenza del codice installato al tag `v0.1.0` e validità del file del lanciatore. Il Product Owner ha confermato il funzionamento del lanciatore GNOME con l'icona gialla e la K.
- Il 4 dicembre 2026 il Product Owner ha autorizzato l’allineamento e l’installazione della 0.2.0. Il clone era già allineato al `main` remoto (`b68074341598396982920364c741f84c8b87a2e8`). Aggiornato il profilo Fedora personale dal tag `v0.2.0` (`755b8f325fc455259498dfd5e3b909d35a6eb516`). Verificati i file installati, la versione 0.2.0, l’unica voce GNOME e l’avvio su Wayland tramite il lanciatore. Conservati la copia della 0.1.0 e il suo lanciatore di riserva.

- Il 6 dicembre 2026 è stata installata la 0.3.0 nel profilo Fedora personale dal tag pubblicato. Verificati versione, corrispondenza dei file al tag, unica voce GNOME e avvio su Wayland. Conservati la copia 0.2.0 e il suo lanciatore di riserva. [DEC-023](registro-decisioni.md#dec-023--installazione-personale-della-030-su-fedora)

## Piano e autorizzazioni

- [CR-013 e CR-014](backlog.md#cr-013--controllo-del-coordinatore-da-fedora) approvate per la registrazione in [DEC-038](registro-decisioni.md#dec-038--approvazione-delle-cr-013-e-cr-014). Priorità e release da definire. La tappa 2 Android è stata avviata con [DEC-039](registro-decisioni.md#dec-039--avvio-della-tappa-2-android).

- [Piano Android 0.1.0](releases/android/0.1.0/piano.md) approvato il 10 dicembre in [DEC-034](registro-decisioni.md#dec-034--approvazione-del-piano-android-010). La tappa 2 della CR-007 è accettata in L4 in [DEC-040](registro-decisioni.md#dec-040--accettazione-funzionale-della-tappa-2-android). L'avvio della tappa 1 è autorizzato in [DEC-035](registro-decisioni.md#dec-035--avvio-del-prototipo-android).
- [Piano 0.4.0](releases/0.4.0/piano.md) approvato il 6 dicembre in [DEC-028](registro-decisioni.md#dec-028--approvazione-del-piano-040). Avvio autorizzato il 7 dicembre in [DEC-029](registro-decisioni.md#dec-029--avvio-della-040).
- [Piano 0.3.1](releases/0.3.1/piano.md) approvato il 6 dicembre in [DEC-024](registro-decisioni.md#dec-024--approvazione-del-piano-031). Avvio autorizzato in [DEC-025](registro-decisioni.md#dec-025--avvio-della-031).
- [Piano 0.3.0](releases/0.3.0/piano.md) approvato il 4 dicembre in [DEC-018](registro-decisioni.md#dec-018--approvazione-del-piano-030) ed esteso il 5 dicembre alla CR-009 in [DEC-019](registro-decisioni.md#dec-019--inclusione-della-cr-009-nella-030). Avvio autorizzato il 6 dicembre in [DEC-020](registro-decisioni.md#dec-020--avvio-della-030).
- [Piano 0.2.0](releases/0.2.0/piano.md) approvato il 3 dicembre in [DEC-013](registro-decisioni.md#dec-013--approvazione-del-piano-020) ed esteso il 4 dicembre alla CR-006 in [DEC-014](registro-decisioni.md#dec-014--inclusione-della-cr-006-nella-020). Avvio autorizzato il 4 dicembre in [DEC-015](registro-decisioni.md#dec-015--avvio-della-020).
- [Piano 0.1.0](releases/0.1.0/piano.md) approvato il 26 novembre e avviato il 3 dicembre su richiesta del Product Owner. Riferimenti in [DEC-009 e DEC-010](registro-decisioni.md#dec-009--approvazione-del-piano-010).
- Il mandato del 26 novembre riguardava l'inizializzazione documentale del remoto. Lo sviluppo e il collaudo di dicembre si sono svolti nel clone di lavoro.
- Accettazione funzionale confermata dal Product Owner il 3 dicembre in [DEC-011](registro-decisioni.md#dec-011--accettazione-funzionale-della-010). Pubblicazione autorizzata in [DEC-012](registro-decisioni.md#dec-012--pubblicazione-della-010). L'installazione richiede autorizzazione separata.

- Consolidamento e pubblicazione della 0.3.1 autorizzati e verificati il 6 dicembre in [DEC-027](registro-decisioni.md#dec-027--consolidamento-e-pubblicazione-della-031).
- Consolidamento e pubblicazione della 0.3.0 autorizzati e verificati il 6 dicembre in [DEC-022](registro-decisioni.md#dec-022--consolidamento-e-pubblicazione-della-030).

## Roadmap

| Versione | Contenuto |
|---|---|
| 0.1.0 | Modello dati e formato Markdown, tre colonne e schede multiple, creazione, modifica ed eliminazione delle attività, inserimento rapido in colonna (CR-001), colori e checklist, trascinamento con indicatore, compressione ed espansione, autosalvataggio sicuro, Annulla/Ripristina e guida operativa. |
| 0.2.0 | Archivio, ricerca nella board attiva, conteggi per colonna (CR-003), menu Info (CR-005) e installazione standard per utente su Fedora GNOME (CR-006). |
| 0.3.0 | Data di scadenza per attività (CR-008), apertura e spostamento da tastiera (CR-002) e **File → Recenti** (CR-009). |
| 0.3.1 | Verifica del trascinamento e correzione se il rallentamento si riproduce (CR-011). Ripristino dello sfondo bianco della board (CR-010). |
| 0.4.0 | Incolla elenco come attività (CR-004) e duplicazione delle schede (CR-012). |
| 1.0.0 | Requisiti residui, rifinitura dell'interfaccia, correzioni emerse dall'uso e collaudo complessivo. |

Ulteriori comandi contestuali e ripristino della sessione restano da assegnare. La CR-007 segue il [piano Android 0.1.0](releases/android/0.1.0/piano.md). I contenuti della 1.0.0 restano una proposta.

## Verifiche e prossimo passo

- **Android, prove sul telefono.** Sull’APK con codice versione 3 il Product Owner ha confermato il recupero offline, il trasferimento nei due versi, il conflitto, la modifica esterna, il riavvio del coordinatore, il limite di 4 MiB e il recupero in attesa della replica. La correzione dell’aggiornamento visivo frequente è nel working tree, compilata con Kotlin e Compose, con 11 test JUnit superati. Sull’APK con codice versione 4 il Product Owner ha confermato la stabilità dei comandi con una bozza aperta e durante l’attesa offline. Verificata l’applicazione della bozza accodata dopo il ripristino della replica. La simulazione su telefono di un errore temporaneo del salvataggio locale è stata saltata su indicazione del Product Owner. L4 acquisita per l’APK con codice versione 4. [Rapporto di collaudo](releases/android/0.1.0/collaudo.md#prima-prova-sul-telefono)

- **Android, tappa 2.** La CR-007 è stata pubblicata l’11 dicembre 2026 nella [release Android 0.1.0](https://github.com/gporsini/gpo-kanban/releases/tag/android-v0.1.0). Il tag `android-v0.1.0` punta a `a59ee30303914017388196b85f6c729fd9d591d2`, integrato su `main`. Verificati l’archivio sorgente e lo SHA-256 dell’APK debug con codice versione 4 accettato in L4. Ripetuti 11 test Kotlin e 40 test Fedora offscreen. Le CR-013 e CR-014 restano da assegnare. [DEC-041](registro-decisioni.md#dec-041--consolidamento-e-pubblicazione-di-android-010)

- **Android, tappa 1.** Il prototipo locale parte da `main` al commit `c8649a9a861c3f60fa083db92e2c338e95390acf`. Candidata consolidata sul ramo locale `feature/cr-007` al commit `886da32d7dcf9f841142f62bf154a1c0d542c991`. Salvataggio coordinato approvato in DEC-036 e integrato nel prototipo. Compilato l'APK debug `0.1.0-prototype-coordinato`, superati 7 test Kotlin e 40 test Fedora. Applicazione offline e conflitto verificati con due istanze locali di Syncthing. L'11 dicembre il Product Owner ha confermato l'arrivo su deeporange di una spunta modificata su Android, con GPO Kanban desktop chiuso. Confermato il ritorno della board aggiornata e dell'esito sul telefono. Il Product Owner ha confermato anche il conflitto sulla configurazione reale e la conservazione delle due versioni. Confermato anche il recupero di una bozza dopo la chiusura e riapertura dell'app in modalità aereo. Confermata la conservazione di una modifica ancora da salvare durante la rotazione. Confermate la segnalazione della modifica esterna con la board aperta su Fedora e la ricarica dal disco con la nuova spunta. Confermato anche il trasferimento di una modifica partita da Fedora e riletta su Android. Confermato anche il recapito della bozza dopo il riavvio del coordinatore, con la modifica visibile su Fedora. Le prove sul telefono riguardano il prototipo di fattibilità sulle sottocartelle della condivisione Kanban esistente. Accettazione L4 del prototipo espressa in [DEC-037](registro-decisioni.md#dec-037--accettazione-funzionale-del-prototipo-android). L'APK approvato è identificato dal suo SHA-256. Ripetuti con esito positivo i 40 test Fedora offscreen sul commit della candidata. [Stato della tappa 1](releases/android/0.1.0/piano.md#stato-della-tappa-1)

- Candidata 0.4.0 sul ramo locale `release/0.4`, SHA `c984c28c507c69ab705b9f4bf11cd3ac4c3eee91` (CR-004 e CR-012). Revisione indipendente confermata in DEC-030. Test automatici passati offscreen e su GNOME/Wayland. Verificati la riapertura di una board 0.3.1 su Fedora e l’incolla da appunti Wayland con due board aperte. Accettazione L4 acquisita il 7 dicembre in [DEC-031](registro-decisioni.md#dec-031--accettazione-funzionale-della-040). Pubblicazione verificata in DEC-032. [Rapporto di collaudo 0.4.0](releases/0.4.0/collaudo.md)

- La 0.3.1 è pubblicata su GitHub e il profilo Fedora personale richiede autorizzazione separata per l’installazione. Candidata accettata: `b2fafd4fafbfe4901cd3d024f2caeb4959a25415`. Il tag `v0.3.1` punta a `e8cd4a00e227bd5016d04b737155f3acd8429ca6`. [Rapporto di collaudo 0.3.1](releases/0.3.1/collaudo.md)

- Candidata 0.3.0 sul ramo locale `release/0.3`, SHA `5b534e5d202b16fc29b81c4744ed1e5ba287f751`. Base allineata al `main` verificato su GitHub all’avvio. La seconda revisione indipendente ha confermato la chiusura di entrambi i rilievi della CR-008. I 30 test passano offscreen e su Wayland. Integrazione Fedora verificata con board 0.2.0 e profilo temporaneo. [Rapporto di collaudo 0.3.0](releases/0.3.0/collaudo.md)
- Collaudo grafico L3 superato con automazione Qt su GNOME/Wayland. Prova con dispositivi fisici non eseguita. Il Product Owner ha accettato in L4 la stessa candidata il 6 dicembre 2026. [Accettazione L4](registro-decisioni.md#dec-021--accettazione-funzionale-della-030).

- 20 test automatici passati sulla candidata con la correzione del colore. Avvio offline verificato sulla stessa candidata. Le verifiche Fedora di lettura, scrittura e diff Markdown sono documentate nelle prove precedenti. Evidenze nel [rapporto di collaudo](releases/0.1.0/collaudo.md).
- La terza revisione indipendente ha confermato la correzione del difetto residuo con U+2029 su `acb9e61`, anche dopo Annulla, Ripristina e riapertura della board. L3 concluso con esito positivo su GNOME/Wayland dopo la correzione del riempimento dei riquadri. Il Product Owner ha accettato in L4 la candidata `5c6caedf74776a77610d21b066c73fae3f4c7dc8`. La release è disponibile su GitHub e l'archivio sorgente è stato scaricato e verificato.

- 0.2.0 implementata su `release/0.2`, dalla base locale `dcc6e3f0ad0937302a9a1f7e035f27557a2be5e4`. Il `main` remoto verificato il 4 dicembre è `d58f9d04b8b033753b3b5b1ff4ba1a939bf62cb2` e include la CR-007 Android, fuori dal piano 0.2.0.
- Su Fedora 45 sono passati 23 test sia offscreen sia su Wayland. Prima installazione e aggiornamento dalla 0.1.0 verificati in profili temporanei. Evidenze e identificazione della candidata nel [rapporto di collaudo](releases/0.2.0/collaudo.md).
- La seconda revisione indipendente ha confermato la correzione sulla candidata `d34734b1f28379a8b145171dcdf820c0a823041e`. Dopo 60 aperture di ricerca e archivio restano zero dialoghi. Tutti i 24 test passano offscreen e su Wayland. [Seconda revisione indipendente](releases/0.2.0/collaudo.md#seconda-revisione-indipendente-del-4-dicembre-2026)
- L3 completato con esito positivo sulla stessa candidata. Nel profilo temporaneo il menu GNOME mostrava una sola voce, che avviava la copia installata su Wayland. Apertura della board dalla posizione originale verificata. [Completamento L3](releases/0.2.0/collaudo.md#completamento-l3-del-4-dicembre-2026)
- L4 superato con l’accettazione del Product Owner sulla candidata `d34734b1f28379a8b145171dcdf820c0a823041e` ([DEC-016](registro-decisioni.md#dec-016--accettazione-funzionale-della-020)). Pubblicazione verificata e registrata in [DEC-017](registro-decisioni.md#dec-017--pubblicazione-della-020). L’installazione nel profilo personale richiede autorizzazione separata. [Rapporto di collaudo](releases/0.2.0/collaudo.md#accettazione-funzionale-l4)
