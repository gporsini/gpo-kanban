# Registro decisioni — GPO Kanban

| ID | Data | Oggetto | Stato | Riferimento approvazione |
|---|---|---|---|---|
| DEC-001 | 2026-11-26 | Adozione di GPO Development e inizializzazione del remoto | Approvata | Richiesta: «Inizializza il repo remoto con le regole di gpo-development» |
| DEC-002 | 2026-11-26 | Sottoattività come checklist interne | Approvata | Brainstorming: «Scelgo A: sottoattività come checklist interne.» |
| DEC-003 | 2026-11-26 | Perimetro funzionale e stack di GPO Kanban | Approvata | Approvazioni nel brainstorming, come riportate nell'estratto fornito dal Product Owner |
| DEC-004 | 2026-11-26 | Richiesta del percorso di una board nuova alla prima modifica | Approvata | Chiarimento del Product Owner: «Alla prima modifica» |
| DEC-005 | 2026-11-26 | Ripristino dall'archivio nella colonna Done | Approvata | Chiarimento del Product Owner: «L'attività torna in Done» |
| DEC-006 | 2026-11-26 | Esiti dello scouting Linux | Approvata | «Approvo tutto. Aggiorna i documenti di progetto di conseguenza.» |
| DEC-007 | 2026-11-26 | Formato Markdown delle board | Approvata | «Approvo il formato.» |
| DEC-008 | 2026-11-26 | Sospensione dell'autosalvataggio in caso di modifiche esterne | Approvata | Accordo esplicito sulla sospensione e sulla proposta di salvataggio con altro nome |
| DEC-009 | 2026-11-26 | Approvazione del piano 0.1.0 | Approvata | «Approvo il piano. Ci lavoreremo la prossima settimana.» |
| DEC-010 | 2026-12-03 | Avvio della 0.1.0 | Autorizzato | «Verifica ed esegui il piano per la release 0.1» |
| DEC-011 | 2026-12-03 | Accettazione funzionale della 0.1.0 | Approvata | «Accetto la 0.1.0 allo SHA 5c6caed» |
| DEC-012 | 2026-12-03 | Pubblicazione della 0.1.0 | Autorizzata | «Autorizzo la pubblicazione» |
| DEC-013 | 2026-12-03 | Approvazione del piano 0.2.0 | Approvata | «Approvo il piano, ma non avviarlo» |
| DEC-014 | 2026-12-04 | Inclusione della CR-006 nella 0.2.0 | Approvata | «Includi la CR-006 nel piano.» |
| DEC-015 | 2026-12-04 | Avvio della 0.2.0 | Autorizzata | «Esegui il piano» |
| DEC-016 | 2026-12-04 | Accettazione funzionale della 0.2.0 | Approvata | «Accetto la candidata, consolida» |
| DEC-017 | 2026-12-04 | Pubblicazione della 0.2.0 | Autorizzata | «Autorizzo la pubblicazione» |
| DEC-018 | 2026-12-04 | Approvazione del piano 0.3.0 | Approvata | «Approvo il piano» |

## DEC-001 — Adozione di GPO Development
- Contesto: repository remoto con il solo README iniziale.
- Decisione: adottare istruzioni e procedure del repository centrale, con AGENTS.md specifico e documenti iniziali del progetto.
- Origine: `gporsini/gpo-development`, ramo `main`, commit `0b068315a87583f173fc9a01f6c1c4627c89c1cd`; modello `templates/AGENTS.md` e guida `docs/adozione.md`.
- Perimetro autorizzato: registrazione e commit dei documenti nel remoto. Nessuna implementazione applicativa, release o installazione.
- Conseguenze: consultare le regole centrali prima di operare; mantenere backlog, piano, stato e autorizzazioni coerenti.
- Verifica locale: clone dell'utente non accessibile; lettura delle istruzioni da CLI e VS Code non verificata in questa sessione.
- Documenti interessati: AGENTS.md, README, changelog e documentazione in docs/.
- Deroghe: nessuna introdotta.

## DEC-002 — Checklist interne
Le sottoattività appartengono alla scheda come checklist interne. La decisione non definisce ulteriori dettagli sul completamento delle attività o sul formato di persistenza.

## DEC-003 — Perimetro funzionale e stack

Il [documento dei requisiti](requisiti.md) raccoglie le decisioni funzionali del brainstorming. Lo stack approvato è Python con PySide6 e la persistenza è affidata a file Markdown autosufficienti. I principi progettuali sono descritti in [architettura.md](architettura.md). La roadmap è riportata come proposta nello [stato del progetto](stato-progetto.md).

## DEC-004 — Percorso di una board nuova

L'applicazione chiede dove salvare una board nuova alla prima modifica.

## DEC-005 — Ripristino dall'archivio

L'attività ripristinata dall'archivio torna nella colonna Done.

## DEC-006 — Esiti dello scouting Linux

- Il Product Owner approva inserimento rapido delle attività, apertura e spostamento da tastiera, conteggi nelle intestazioni e incolla elenco. Il [backlog](backlog.md) registra perimetro, dipendenze e verifiche previste delle quattro CR.
- L'inserimento rapido è proposto per la 0.1.0. Le altre CR attendono assegnazione a una release, secondo le precedenze riportate nel backlog.
- La leggibilità del diff Git dopo uno spostamento entra tra le verifiche da includere nel primo piano. Limiti configurabili alle attività in corso, metriche, viste alternative e importatori dedicati restano fuori dal perimetro iniziale.
- Riferimenti consultati per lo scouting: [Planify](https://useplanify.com/), [Taskell](https://github.com/smallhadroncollider/taskell), [Kando](https://github.com/krfl/kando).

## DEC-007 — Formato Markdown delle board

Approvata la [specifica Markdown](formato-markdown.md) per la 0.1.0, inclusi la gerarchia delle intestazioni, il colore facoltativo, le checklist e la conservazione della sezione `## Archive` se presente.

## DEC-008 — Modifiche esterne e autosalvataggio

Quando rileva una modifica esterna, l'app avvisa l'utente, sospende l'autosalvataggio sul file originale e propone **Salva con nome** in un file distinto. Il [piano 0.1.0](releases/0.1.0/piano.md#decisioni-sulla-persistenza) descrive il comportamento e le verifiche previste.

## DEC-009 — Approvazione del piano 0.1.0

Il Product Owner ha approvato il [piano 0.1.0](releases/0.1.0/piano.md). La CR-001 è pianificata per la prima release. La ripresa è prevista nella settimana successiva. L'avvio è registrato in DEC-010.

## DEC-010 — Avvio della 0.1.0

Il Product Owner ha richiesto la verifica e l'esecuzione del piano approvato. Lo sviluppo è partito sul ramo locale `release/0.1` dalla base `3da7d96b6b8d93ce878ed0f0384e97d6e11a74ce`.

## DEC-011 — Accettazione funzionale della 0.1.0

Il Product Owner ha accettato la candidata `5c6caedf74776a77610d21b066c73fae3f4c7dc8` con esito L4 positivo. Le prove sono riportate nel [rapporto di collaudo](releases/0.1.0/collaudo.md#accettazione-funzionale-l4).

## DEC-012 — Pubblicazione della 0.1.0

Il Product Owner ha autorizzato la pubblicazione della candidata accettata in DEC-011, con integrazione su `main`, tag `v0.1.0` e GitHub Release.

Il 3 dicembre sono stati verificati il [tag e la pagina Release](https://github.com/gporsini/gpo-kanban/releases/tag/v0.1.0). Il tag `v0.1.0` punta a `717ac56dc01b28a735ee00333bbfef28e7da2abc` e contiene il codice applicativo accettato in DEC-011.

## DEC-013 — Approvazione del piano 0.2.0

Il Product Owner ha approvato il [piano 0.2.0](releases/0.2.0/piano.md) con archivio, ricerca nella board attiva, conteggio per colonna (CR-003) e menu Info (CR-005). L’avvio dello sviluppo attende un’autorizzazione esplicita.

## DEC-014 — Inclusione della CR-006 nella 0.2.0

Il Product Owner ha incluso nel [piano 0.2.0](releases/0.2.0/piano.md) l’installazione per utente su Fedora e il lanciatore GNOME previsti dalla [CR-006](backlog.md#cr-006--uniformare-linstallazione-utente-su-fedora). L’avvio dello sviluppo attende un’autorizzazione esplicita.

## DEC-015 — Avvio della 0.2.0

Il Product Owner ha richiesto l’esecuzione del piano approvato. Lo sviluppo è partito sul ramo locale `release/0.2` dalla base `dcc6e3f0ad0937302a9a1f7e035f27557a2be5e4`, con il perimetro di DEC-013 e DEC-014.

## DEC-016 — Accettazione funzionale della 0.2.0

Il Product Owner ha accettato in L4 la candidata `d34734b1f28379a8b145171dcdf820c0a823041e` del ramo `release/0.2`. La pubblicazione richiede un’autorizzazione separata. [Rapporto di collaudo](releases/0.2.0/collaudo.md#accettazione-funzionale-l4)

## DEC-017 — Pubblicazione della 0.2.0

Il Product Owner ha autorizzato la pubblicazione della candidata accettata in DEC-016, con integrazione su `main`, tag `v0.2.0` e GitHub Release.

Il 4 dicembre 2026 sono stati verificati il [tag e la pagina GitHub Release](https://github.com/gporsini/gpo-kanban/releases/tag/v0.2.0). Il tag `v0.2.0` punta a `755b8f325fc455259498dfd5e3b909d35a6eb516` e contiene il codice della candidata accettata in L4. L’archivio sorgente scaricato da GitHub corrisponde al tag.

## DEC-018 — Approvazione del piano 0.3.0

Il Product Owner ha approvato il perimetro del [piano 0.3.0](releases/0.3.0/piano.md) con le scadenze per attività (CR-008) e l’apertura e lo spostamento da tastiera (CR-002). L’avvio dello sviluppo attende un’autorizzazione esplicita.

## DEC-019 — Inclusione della CR-009 nella 0.3.0

Il 5 dicembre 2026 il Product Owner ha approvato l’inclusione di [File → Recenti (CR-009)](backlog.md#cr-009--recenti-nel-menu-file) nel [piano 0.3.0](releases/0.3.0/piano.md), insieme alle CR-008 e CR-002. Il ripristino automatico della sessione resta da pianificare. L’avvio dello sviluppo attende un’autorizzazione esplicita.

## DEC-020 — Avvio della 0.3.0

Il 6 dicembre 2026 il Product Owner ha richiesto «Esegui il piano». L’avvio riguarda le CR-002, CR-008 e CR-009 approvate in DEC-018 e DEC-019. Lo sviluppo è partito sul ramo locale `release/0.3` dalla base `0e48f9deb5ae9bcecfeb8b6b6ed4b449c2e080a4`, coincidente con il `main` verificato su GitHub.

## DEC-021 — Accettazione funzionale della 0.3.0

Il 6 dicembre 2026 il Product Owner ha accettato in L4 la candidata `5b534e5d202b16fc29b81c4744ed1e5ba287f751` del ramo locale `release/0.3` per le CR-002, CR-008 e CR-009. La pubblicazione richiede un’autorizzazione separata. [Rapporto di collaudo](releases/0.3.0/collaudo.md#accettazione-funzionale-l4)

## DEC-022 — Consolidamento e pubblicazione della 0.3.0

Il 6 dicembre 2026 il Product Owner ha autorizzato il consolidamento e la pubblicazione della candidata accettata in DEC-021. Il mandato comprende l’integrazione su `main`, il tag `v0.3.0` e la GitHub Release.

Pubblicazione verificata il 6 dicembre 2026 alle 14:14 CET. Il tag remoto `v0.3.0` punta a `b9aa3bcc66273e994f5141070d3fe55375d65cfb` e contiene il codice accettato in DEC-021. Verificate la [GitHub Release](https://github.com/gporsini/gpo-kanban/releases/tag/v0.3.0) e la corrispondenza dell’archivio sorgente al tag.

## DEC-023 — Installazione personale della 0.3.0 su Fedora

Il 6 dicembre 2026 il Product Owner ha autorizzato l’installazione della 0.3.0. Il profilo personale Fedora è stato aggiornato dal tag `v0.3.0` (`b9aa3bcc66273e994f5141070d3fe55375d65cfb`). [Verifica dell’installazione](releases/0.3.0/collaudo.md#verifica-dellinstallazione-su-fedora)

## DEC-024 — Approvazione del piano 0.3.1

Il 6 dicembre 2026 il Product Owner ha approvato il [piano 0.3.1](releases/0.3.1/piano.md). La verifica del trascinamento (CR-011) ha precedenza sul ripristino dello sfondo bianco (CR-010). Se il rallentamento non si riproduce, la 0.3.1 può uscire con la CR-010 e la CR-011 resta aperta con le prove documentate. L’avvio dello sviluppo attende autorizzazione.

## DEC-025 — Avvio della 0.3.1

Il 6 dicembre 2026 il Product Owner ha richiesto «Esegui il piano». L’avvio riguarda le CR-011 e CR-010 approvate in DEC-024. Lo sviluppo è partito sul ramo locale `hotfix/0.3.1` dalla base `29d9f0dc82226cf1e01fc2d18f840584696b8c2f`, coincidente con il `main` verificato su GitHub.


## DEC-026 — Accettazione funzionale della 0.3.1

Il 6 dicembre 2026 il Product Owner ha accettato in L4 la candidata `b2fafd4fafbfe4901cd3d024f2caeb4959a25415` del ramo locale `hotfix/0.3.1` per le CR-010 e CR-011. La pubblicazione richiede un’autorizzazione separata. [Rapporto di collaudo](releases/0.3.1/collaudo.md#accettazione-funzionale-l4)

## DEC-027 — Consolidamento e pubblicazione della 0.3.1

Il 6 dicembre 2026 il Product Owner ha autorizzato il consolidamento e la pubblicazione della candidata accettata in DEC-026. Il mandato comprende l’integrazione su `main`, il tag `v0.3.1` e la GitHub Release.

Pubblicazione verificata il 6 dicembre 2026. Il tag remoto `v0.3.1` punta a `e8cd4a00e227bd5016d04b737155f3acd8429ca6` e contiene il codice accettato in DEC-026. Verificate la [GitHub Release](https://github.com/gporsini/gpo-kanban/releases/tag/v0.3.1) e la corrispondenza dell’archivio sorgente al tag.

## DEC-028 — Approvazione del piano 0.4.0

Il 6 dicembre 2026 il Product Owner ha approvato il perimetro del [piano 0.4.0](releases/0.4.0/piano.md) con l’incolla elenco come attività (CR-004) e la duplicazione delle schede (CR-012). Il ripristino della sessione resta da pianificare. L’avvio dello sviluppo attende autorizzazione.

## DEC-029 — Avvio della 0.4.0

Il 7 dicembre 2026 il Product Owner ha richiesto «Esegui il piano». L’avvio riguarda le CR-004 e CR-012 approvate in DEC-028. Lo sviluppo è partito sul ramo locale `release/0.4` dalla base `c9dd908fc7257d328445356ce4d86c1ab9a4190f`, verificata anche su `main` via GitHub.

## DEC-030 — Revisione e commit della candidata 0.4.0

Il 7 dicembre 2026 il Product Owner ha confermato «Revisione OK, procedi» in risposta alla richiesta di mandato per il commit locale della candidata. Il [rapporto di collaudo](releases/0.4.0/collaudo.md#revisione-indipendente-del-7-dicembre-2026) documenta la revisione indipendente.

## DEC-031 — Accettazione funzionale della 0.4.0

Il 7 dicembre 2026 il Product Owner ha accettato in L4 la candidata `c984c28c507c69ab705b9f4bf11cd3ac4c3eee91` del ramo locale `release/0.4` per le CR-004 e CR-012. La pubblicazione richiede un’autorizzazione separata. [Rapporto di collaudo](releases/0.4.0/collaudo.md#accettazione-funzionale-l4)

## DEC-032 — Pubblicazione della 0.4.0

Il 7 dicembre 2026 il Product Owner ha autorizzato la pubblicazione della candidata accettata in DEC-031, inclusi integrazione su `main`, tag e GitHub Release.

Pubblicazione verificata il 7 dicembre 2026. Il tag remoto `v0.4.0` punta a `60cbeaf73ab01f1dc15e81d67790fd294e91ad5f`. Verificate la GitHub Release e la corrispondenza dell’archivio sorgente al tag.

## DEC-033 — Installazione personale della 0.4.0 su Fedora

Il 7 dicembre 2026 il Product Owner ha richiesto «Installa». La versione 0.4.0 è stata installata dal tag pubblicato `v0.4.0` nel profilo Fedora personale. Verificati i file installati, il lanciatore e l’avvio su Wayland. [Verifica dell’installazione](releases/0.4.0/collaudo.md#verifica-dellinstallazione-su-fedora)

## DEC-034 — Approvazione del piano Android 0.1.0

Il 10 dicembre 2026 il Product Owner ha approvato il [piano Android 0.1.0](releases/android/0.1.0/piano.md) per la CR-007. Il piano prevede un prototipo di fattibilità sul telefono con board di prova sincronizzata, seguito dalla prima versione per uso personale dopo esito positivo. L’approvazione del 10 dicembre riguarda il piano.

## DEC-035 — Avvio del prototipo Android

L'11 dicembre 2026 il Product Owner ha risposto «Avvia» alla richiesta di autorizzazione per la tappa 1 del prototipo Android. Base del clone di lavoro: `main`, SHA `c8649a9a861c3f60fa083db92e2c338e95390acf`, verificato anche su GitHub prima dell'avvio. La creazione di `feature/cr-007` è impedita dal vincolo di sola lettura su `.git`. Sorgenti e registrazione dell'avvio sono nel working tree locale, senza commit.

## DEC-036 — Salvataggio coordinato per il prototipo Android

L'11 dicembre 2026 il Product Owner ha risposto «Approvo» alla proposta di salvare offline la bozza su Android e applicarla alla board condivisa quando Fedora è disponibile. Se la base coincide, Fedora aggiorna lo stesso file. In caso di modifica concorrente, preserva la board e la bozza. L’approvazione riguarda l’integrazione nel prototipo e le verifiche in cartelle Syncthing dedicate. [Piano Android 0.1.0](releases/android/0.1.0/piano.md)

## DEC-037 — Accettazione funzionale del prototipo Android

L'11 dicembre 2026 il Product Owner ha risposto «Accetto L4» per il prototipo di fattibilità Android della CR-007 dopo le prove riportate nel [piano di collaudo](releases/android/0.1.0/piano.md#stato-della-tappa-1). L'accettazione riguarda il salvataggio coordinato provato con la board di test. Le bozze possono essere salvate offline e vengono applicate alla board condivisa quando il coordinatore è in esecuzione su deeporange.

APK provato: `gpo-kanban-0.1.0-prototype-coordinato.apk`, versione `0.1.0-prototype-coordinato`, codice versione `2`, SHA-256 `592cea4112a174e454fa0f24b3be298eefccccc93fb87b8e402442897958935a`. I sorgenti Android e la configurazione del modulo app nel clone di lavoro coincidono con quelli della copia usata per compilare l'APK. La base Git è `main` al commit `c8649a9a861c3f60fa083db92e2c338e95390acf`. I sorgenti del prototipo accettato sono consolidati sul ramo locale `feature/cr-007`, commit `886da32d7dcf9f841142f62bf154a1c0d542c991`.

## DEC-038 — Approvazione delle CR-013 e CR-014

L’11 dicembre 2026 il Product Owner ha approvato la registrazione nel backlog del [controllo del coordinatore da Fedora](backlog.md#cr-013--controllo-del-coordinatore-da-fedora) e dell’[icona Android uguale a Fedora](backlog.md#cr-014--icona-android-uguale-a-fedora). Le priorità e le release di destinazione sono da definire.

## DEC-039 — Avvio della tappa 2 Android

L’11 dicembre 2026 il Product Owner ha autorizzato l’avvio della tappa 2 con «Procedi con la tappa 2», secondo il [piano Android 0.1.0](releases/android/0.1.0/piano.md#tappa-2--apk-010-per-uso-personale). Base locale `feature/cr-007`, commit `3f1b32a13d26540f1c797318b52c251df232f49c`. Le CR-013 e CR-014 attendono l’assegnazione a una release.

## DEC-040 — Accettazione funzionale della tappa 2 Android

L’11 dicembre 2026 il Product Owner ha dichiarato «Accetto L4 per l’APK v4» per GPO Kanban Android 0.1.0, CR-007. APK debug con codice versione 4 e SHA-256 `3119218a59d718d1516b1a1b8306d2d4916109688059a3ba349284495595536c`. Ramo locale `feature/cr-007`, base `34dae15b942205e88450c30bcd9aebf9cc07716e`, con i sorgenti della candidata nel working tree. La simulazione di un errore temporaneo del salvataggio locale sul telefono è stata saltata su indicazione del Product Owner. [Esiti del collaudo](releases/android/0.1.0/collaudo.md#accettazione-funzionale-l4)

## DEC-041 — Consolidamento e pubblicazione di Android 0.1.0

L’11 dicembre 2026 il Product Owner ha richiesto «Consolida e pubblica» per la CR-007 accettata in DEC-040. La consegna comprende l’integrazione su `main`, il tag `android-v0.1.0` e la GitHub Release con l’APK debug di codice versione 4. Sorgenti consolidati in `46cb25ebdd2cfa9814a1ecd9c1e9afa836abc2bd`. La release Android usa un tag distinto dal tag desktop `v0.1.0`. La 0.4.0 resta la release più recente di GPO Kanban su GitHub.

Pubblicazione verificata l’11 dicembre 2026. Il tag remoto `android-v0.1.0` punta a `a59ee30303914017388196b85f6c729fd9d591d2`, integrato su `main` con fast-forward. L’APK scaricato dalla [GitHub Release](https://github.com/gporsini/gpo-kanban/releases/tag/android-v0.1.0) coincide per SHA-256 con quello accettato in DEC-040. L’archivio sorgente scaricato coincide con l’albero del tag. GitHub indica ancora `v0.4.0` come release più recente.

## DEC-042 — Approvazione e avvio della 0.5.0

L’11 dicembre 2026 il Product Owner ha risposto «Approvo il piano e avvialo» alla proposta di realizzare la CR-013 in Fedora 0.5.0. La CR-014 è rinviata a una successiva patch Android. Base del clone di lavoro `main` su `5451e8594160d3c217f62a88363ad7912e8b236e`, allineata al `main` GitHub e pulita all’avvio. [Piano 0.5.0](releases/0.5.0/piano.md)

## DEC-043 — Accettazione funzionale della 0.5.0

L’11 dicembre 2026 il Product Owner ha dichiarato «Accetto l4» per Fedora 0.5.0 (CR-013), dopo il collaudo con GNOME/Wayland e Syncthing. Candidata `0.5.0-f382bce8e8776c95`, impronta completa del pacchetto `f382bce8e8776c95695973bb46c8f8a06d9dd9202e48204e96b74397f2b9f3a1`, sul ramo locale `main` con base `5451e8594160d3c217f62a88363ad7912e8b236e`. Il codice consolidato nel commit `612f3ace33c0bd425bb91d7bf29fb25bdc089fa8` del ramo locale `release/0.5` coincide con quello del pacchetto accettato. Dopo l’installazione di prova autorizzata in DEC-044, il Product Owner ha comunicato «Test superato» per la prova sul telefono. [Esito della prova](releases/0.5.0/collaudo.md#esito-della-prova-sul-telefono) [Rapporto di collaudo](releases/0.5.0/collaudo.md#accettazione-funzionale-l4)

## DEC-044 — Installazione di prova della candidata Fedora 0.5.0

L’11 dicembre 2026 il Product Owner ha richiesto «Installa la candidata per effettuare la prova». Installato nel profilo personale il pacchetto `0.5.0-f382bce8e8776c95`, con l’impronta approvata in DEC-043. Verificati versione 0.5.0, corrispondenza dei file, lanciatore GNOME e apertura della finestra su Wayland. Conservati la copia 0.4.0 e il backup del lanciatore precedente. La candidata è disponibile per la prova con il telefono. [Verifica dell’installazione](releases/0.5.0/collaudo.md#installazione-di-prova-nel-profilo-fedora)

## DEC-045 — Pubblicazione di Fedora 0.5.0

L’11 dicembre 2026 il Product Owner ha dichiarato «Autorizzo la pubblicazione» per la CR-013 accettata in DEC-043. La pubblicazione comprende l’integrazione su `main`, il tag `v0.5.0` e la GitHub Release con gli archivi sorgente. Candidata applicativa `612f3ace33c0bd425bb91d7bf29fb25bdc089fa8` sul ramo locale `release/0.5`.

Pubblicazione verificata l’11 dicembre 2026. Il tag remoto `v0.5.0` punta a `44f6381711d5d737f9fde77650cf3ef0966fe327`, integrato in `main` con fast-forward. La [GitHub Release](https://github.com/gporsini/gpo-kanban/releases/tag/v0.5.0) è la più recente del repository. Gli archivi sorgente ZIP e tar.gz scaricati coincidono con l’albero del tag. Nell’archivio tar.gz sono state verificate la versione e la suite offscreen di 42 test.

## DEC-046 — Installazione personale della release Fedora 0.5.0

L’11 dicembre 2026 il Product Owner ha richiesto «Installa la release». L’installatore è stato eseguito dall’archivio GitHub del tag `v0.5.0` (`44f6381711d5d737f9fde77650cf3ef0966fe327`), confrontato con l’albero Git. Il pacchetto pubblicato coincide byte per byte con quello già installato per il collaudo, quindi l’installatore ha riutilizzato `0.5.0-f382bce8e8776c95`. Verificati versione 0.5.0, unica voce GPO Kanban nel menu GNOME e apertura della finestra su Wayland. Conservati la 0.4.0 e il backup del lanciatore. [Verifica dell’installazione](releases/0.5.0/collaudo.md#installazione-della-release-pubblicata)

## DEC-047 — Registrazione delle CR-015–018 per Fedora e Android

L’11 dicembre 2026 il Product Owner ha chiesto di registrare due CR Fedora, per ricordare l’ultima cartella in **File → Apri…** e inizializzare le cartelle del coordinatore da **Strumenti**, e due CR Android, per il menu mobile con stato della sincronizzazione e per la modifica di colori e sottoattività. Priorità e release da definire. [Backlog](backlog.md#cr-015--fedora--ricordare-lultima-cartella-di-apertura)

## DEC-048 — Approvazione e avvio di Fedora 0.6.0 e Android 0.2.0

Il Product Owner ha risposto «Approvo il piano e avvialo» alla proposta di includere le CR-015 e CR-016 in Fedora 0.6.0 e le CR-014, CR-017 e CR-018 in Android 0.2.0. Base del clone di lavoro e del remoto verificata su `eb3503401ddfeea3a898d6aea4dc71c890fbd9e0`. [Piano Fedora](releases/0.6.0/piano.md) · [Piano Android](releases/android/0.2.0/piano.md)

## DEC-049 — Accettazione L4 di Fedora 0.6.0 e Android 0.2.0

Il Product Owner ha dichiarato «Accetto L4 per Fedora 0.6.0 e Android 0.2.0» al termine delle verifiche di sincronizzazione nei due versi e di conservazione delle versioni in conflitto.

- **Fedora 0.6.0**, CR-015 e CR-016. Pacchetto di prova `0.6.0-b374fa13de851e3f`, impronta SHA-256 dei file applicativi `b374fa13de851e3f3968cc4f6d0e99ef02e5e5dccfc156db7367413c8fe10eb7`. Candidata `c26794009f5e2f53fae0c7e6cb28903e649721d3`. [Rapporto Fedora](releases/0.6.0/collaudo.md)
- **Android 0.2.0**, CR-014, CR-017 e CR-018. APK debug, codice versione 5, SHA-256 `5def4a2493d30bb52d0535a0b94916b4c63970012a68aeacc6460d464f45869e`. Candidata `45882be2ba1614d2b59a10bd340057b5ef832d80`. [Rapporto Android](releases/android/0.2.0/collaudo.md)

Base del clone di lavoro `main` al commit `eb3503401ddfeea3a898d6aea4dc71c890fbd9e0`. L’accettazione è associata alle impronte degli artefatti collaudati. Entrambi i commit delle candidate sono nel ramo locale `release/0.6`. La pubblicazione richiede autorizzazione separata.

## DEC-050 — Pubblicazione di Fedora 0.6.0 e Android 0.2.0

L’11 dicembre 2026 il Product Owner ha richiesto «Pubblica» per entrambe le candidate accettate in DEC-049. La consegna comprende l’integrazione su `main`, la GitHub Release Fedora con tag `v0.6.0` e la GitHub Release Android con tag `android-v0.2.0` e APK debug di codice versione 5. I tag identificano lo stesso albero di distribuzione. Gli SHA applicativi e le impronte delle candidate sono registrati in DEC-049.

Pubblicazione verificata l’11 dicembre 2026. I tag remoti `v0.6.0` e `android-v0.2.0` puntano a `6406875593c286e968153bf02380c22b268697ce`, integrato in `main` con fast-forward. Verificati gli archivi ZIP e tar.gz di entrambe le release rispetto al tag e lo SHA-256 dell’APK Android scaricato rispetto a DEC-049. Tutti i 44 test Fedora offscreen sono passati dall’archivio pubblicato. GitHub indica Fedora 0.6.0 come release più recente. [Release Fedora](https://github.com/gporsini/gpo-kanban/releases/tag/v0.6.0) · [Release Android](https://github.com/gporsini/gpo-kanban/releases/tag/android-v0.2.0)

## DEC-051 — Installazione personale di Fedora 0.6.0

L’11 dicembre 2026 il Product Owner ha richiesto «Installa in fedora». Installata nel profilo personale la release `v0.6.0` (`6406875593c286e968153bf02380c22b268697ce`) dall’archivio GitHub verificato rispetto al tag. Verificati la versione, l’unica voce GPO Kanban nel menu GNOME e l’apertura della copia installata su Wayland. Conservati la 0.5.0 e il backup del lanciatore precedente. [Verbale di installazione](releases/0.6.0/collaudo.md#installazione-della-release-pubblicata)

## DEC-052 — Registrazione delle CR-019–022 per Android

Il Product Owner ha chiesto di registrare la semplificazione del menu, il completamento di **Info** con credito **GPO** e licenza GPL v3, il colore esteso a tutta la scheda e il riordino delle schede nella colonna tramite frecce. Le quattro CR sono aperte, con priorità e release da definire. [Backlog](backlog.md#cr-019--android--semplificare-il-menu)

## DEC-053 — Registrazione del coordinatore su NAS e del salvataggio da più PC

Il Product Owner ha approvato la registrazione di due CR collegate. La CR-023 riguarda la prova del coordinatore con avvio automatico su deepviolet e usa una board dedicata. La CR-024 riguarda il salvataggio della stessa board da deeporange e deepbrown attraverso il coordinatore sul NAS. La CR-024 segue la verifica della CR-023. Release e avvio da definire. [Backlog](backlog.md#cr-023--nas--eseguire-il-coordinatore-automaticamente-su-deepviolet)

## DEC-054 — Registrazione della CR-025 per il menu Strumenti Fedora

Il Product Owner ha chiesto di registrare la rimozione dei comandi di avvio e arresto dal menu Fedora dopo la verifica della CR-023. Il comando di inizializzazione resta nel menu e delega l’associazione della coppia Board e Scambio a deepviolet. Release e avvio da definire. [CR-025](backlog.md#cr-025--fedora--adeguare-il-menu-strumenti-al-coordinatore-sul-nas)

## DEC-055 — Approvazione e avvio Fedora 0.7.0

Il 12 dicembre 2026 il Product Owner ha approvato il [piano](releases/0.7.0/piano.md) e autorizzato l'avvio. Prima verificare la CR-023 su deepviolet. Solo dopo esito positivo procedere con CR-024 e CR-025. Android 0.2.0 partecipa alla prova, con eventuali soli adeguamenti indispensabili alla compatibilità. CR-019–022 rinviate al ciclo Android 0.3.0.

## DEC-056 — Più coppie gestite da un unico coordinatore

Il 12 dicembre 2026 il Product Owner ha approvato la gestione di più coppie sotto Kanban senza riconfigurare il NAS per ogni inizializzazione. Registrata CR-026. Inclusione nella 0.7.0 e avvio dell’estensione proposti, distinti dal mandato DEC-055.

## DEC-057 — Inclusione della CR-026 in Fedora 0.7.0

Il 12 dicembre 2026 il Product Owner ha approvato l’inclusione della CR-026 nel [piano 0.7.0](releases/0.7.0/piano.md). La gestione di più coppie con un unico servizio entra nel perimetro della candidata. Avvio della sola estensione da autorizzare. Restano valide le evidenze preliminari per le versioni già provate.

## DEC-058 — Perimetro del collaudo Fedora 0.7.0

Il 12 dicembre 2026 il Product Owner ha escluso deepbrown dalle prove della 0.7.0. Restano deeporange, deepviolet e Android. Il requisito di salvataggio da più PC resta valido. Le prove automatiche con due repliche simulate coprono alternanza e conflitto. Nessun esito attribuito a deepbrown.

## DEC-059 — Avvio della CR-026

Il 12 dicembre 2026 il Product Owner ha autorizzato l’implementazione della CR-026 nella 0.7.0, la revisione e il collaudo delle CR-023–026 e la preparazione del pacchetto per deepviolet. Confermato il perimetro di DEC-058. Le operazioni sul NAS saranno guidate passo per passo. Installazione e pubblicazione della release richiedono autorizzazione esplicita.

## DEC-060 — Prova di riaccensione di deepviolet

Il 12 dicembre 2026 il Product Owner ha chiesto di saltare la prova di spegnimento e riaccensione di deepviolet perché il NAS deve restare disponibile. Per il pacchetto con più coppie la prova è registrata come non eseguita. Il [rapporto](releases/0.7.0/collaudo.md) distingue il riavvio del solo servizio dalla precedente prova a freddo sul prototipo.

## DEC-061 — Commit locale della candidata Fedora 0.7.0

Il 12 dicembre 2026 il Product Owner ha autorizzato il commit locale delle CR-023–026 su `release/0.7` per identificare la candidata da collaudare. Pubblicazione e installazione richiedono autorizzazioni distinte.

## DEC-062 — Commit locale della correzione CR-025

Il 12 dicembre 2026 il Product Owner ha autorizzato il commit locale della correzione dei messaggi di selezione delle cartelle su `release/0.7` per completare il collaudo sulla candidata aggiornata.

## DEC-063 — Accettazione funzionale di Fedora 0.7.0

Il 12 dicembre 2026 il Product Owner ha dichiarato «L3 superato, approvo L4» per la candidata `9a23b21be06270b152b58bcd4e626aca9ab55071` sul ramo locale `release/0.7`. Accettate le CR-023–026 nel perimetro di DEC-058 e DEC-060. Pubblicazione e installazione richiedono autorizzazioni distinte. [Rapporto di collaudo](releases/0.7.0/collaudo.md)

## DEC-064 — Pubblicazione Fedora 0.7.0

Il 12 dicembre 2026 il Product Owner ha autorizzato consolidamento, commit documentale, integrazione in main, push, tag v0.7.0 e GitHub Release. L’installazione personale richiede autorizzazione distinta.

## DEC-065 — Installazione personale Fedora 0.7.0

Il 12 dicembre 2026 il Product Owner ha autorizzato l’installazione della Fedora 0.7.0 pubblicata nel profilo personale. Verificare versione, file e lanciatore GNOME.

## DEC-066 — Approvazione del piano Android 0.3.0

Il 12 dicembre 2026 il Product Owner ha approvato il [piano Android 0.3.0](releases/android/0.3.0/piano.md) per le CR-019–022. Le quattro CR sono pianificate e la CR-027 resta aperta per una pianificazione separata. L’autorizzazione all’avvio è da acquisire.

## DEC-067 — Avvio di Android 0.3.0

Il 12 dicembre 2026 il Product Owner ha richiesto «Avvia lo sviluppo del piano» per le CR-019–022 del [piano Android 0.3.0](releases/android/0.3.0/piano.md). Ramo `release/android-0.3` in un clone isolato creato dalla base `3ae3720f77bdf31020cc5281a544449ab173afdd`, verificata anche su GitHub. Il clone originale ha `.git` in sola lettura e contiene i documenti locali dell’approvazione, riportati nella copia di lavoro.

## DEC-068 — Consolidamento locale della candidata Android 0.3.0

Il 12 dicembre 2026 il Product Owner ha richiesto «Esamina la revisione che è sostanzialmente favorevole e procedi». Recepiti i tre rilievi documentali della revisione indipendente del piano e registrata la candidata applicativa `7e1acf0520086a9a792b8b4accc4f104ff490fde` sul ramo locale `release/android-0.3` per il collaudo. [Rapporto di collaudo](releases/android/0.3.0/collaudo.md)

## DEC-069 — Installazione di prova di Android 0.3.0

Il 12 dicembre 2026 il Product Owner ha risposto «Autorizzo» alla richiesta esplicita di aggiornare sul telefono collegato GPO Kanban Android dalla 0.2.0 alla candidata 0.3.0 `7e1acf0520086a9a792b8b4accc4f104ff490fde`, conservando i dati dell’app. L’installazione tramite ADB è riuscita. [Esito e verifiche residue](releases/android/0.3.0/collaudo.md#installazione-di-prova-sul-telefono)

## DEC-070 — Accettazione funzionale di Android 0.3.0

Il 12 dicembre 2026 il Product Owner ha dichiarato «Accetto l4» per le CR-019–022 sul ramo locale `release/android-0.3`, candidata `7e1acf0520086a9a792b8b4accc4f104ff490fde`. Accettato l’APK Android 0.3.0 installato per il collaudo, codice versione `6`, SHA-256 `ee0a9bd7003bff7412a1da33ab9ffeaad65b70f674554b31dd575c9d0f594bdc`. Il rapporto conserva l’indicazione della prova di aggiornamento con una bozza già presente come non eseguita. La pubblicazione richiede autorizzazione esplicita. [Rapporto di collaudo](releases/android/0.3.0/collaudo.md#accettazione-funzionale-l4)

## DEC-071 — Autorizzazione alla pubblicazione di Android 0.3.0

Il 12 dicembre 2026 il Product Owner ha dichiarato «Autorizzo pubblicazione» per la candidata Android 0.3.0 `7e1acf0520086a9a792b8b4accc4f104ff490fde`, accettata in DEC-070. Il mandato comprende il consolidamento documentale, l’integrazione su `main`, il tag `android-v0.3.0` e la GitHub Release con l’APK di codice versione `6` e SHA-256 `ee0a9bd7003bff7412a1da33ab9ffeaad65b70f674554b31dd575c9d0f594bdc`. [Piano Android 0.3.0](releases/android/0.3.0/piano.md)

Pubblicazione verificata il 12 dicembre 2026. Il tag remoto `android-v0.3.0` punta a `53880f8b12f85756f24b9326ba7e6829f6d6ecf7`, integrato in `main` con fast-forward. La GitHub Release [Android 0.3.0](https://github.com/gporsini/gpo-kanban/releases/tag/android-v0.3.0) include l’APK di codice versione `6` accettato in DEC-070. Lo SHA-256 dell’APK scaricato coincide con quello accettato. Verificati anche gli archivi ZIP e tar.gz rispetto all’albero del tag. Fedora `v0.7.0` resta la release più recente del repository.


## DEC-072 — Registrazione di quattro CR Android

Il 12 dicembre 2026 il Product Owner ha richiesto la registrazione nel backlog delle CR-028–031 per GPO Kanban Android: rendere più evidenti, con lo stesso spessore visivo, le frecce verticali di riordino nella colonna (CR-022) e quelle orizzontali di spostamento tra colonne (CR-030); aggiungere l’eliminazione di un’attività; sostituire **Sposta in…** con frecce verso le colonne adiacenti (**To Do**: destra; **In Progress**: sinistra e destra; **Done**: sinistra); rendere comprimibili ed espandibili le sottoattività. Le CR sono aperte e non assegnate a una release. La CR-030 riguarda il passaggio tra colonne e resta distinta dalla CR-022, che riordina le schede nella stessa colonna. Questa registrazione non approva un piano di release né autorizza l’avvio dello sviluppo. [Backlog](backlog.md#cr-028--android--rendere-più-evidenti-le-frecce-di-spostamento)

## DEC-073 — Piano Android 0.4.0

Il 13 dicembre 2026 il Product Owner ha approvato il [piano Android 0.4.0](releases/android/0.4.0/piano.md) con «Approvo il piano». Incluse CR-028, CR-030 e CR-029 a priorità alta, CR-031 e CR-027 a priorità media. La CR-027 comprende guida, messaggi e diagnostica dove il destinatario è il NAS. Avvio dello sviluppo ancora da autorizzare.

## DEC-074 — Avvio di Android 0.4.0

Il 13 dicembre 2026 il Product Owner ha dichiarato «Autorizzo lo sviluppo del piano» per le CR-027–031 del [piano Android 0.4.0](releases/android/0.4.0/piano.md), approvato in DEC-073. Sviluppo sul ramo locale `release/android-0.4`, dalla base `28997b01b0936f78e375ee32cb12354214da809c` verificata anche su GitHub.

## DEC-075 — Commit locale e installazione di prova di Android 0.4.0

Il 13 dicembre 2026 il Product Owner ha confermato il commit locale della candidata su `release/android-0.4` e autorizzato l’aggiornamento in-place sul Galaxy S23 Ultra, con conservazione dei dati dell’app. L’APK autorizzato è Android 0.4.0, codice versione 7, con SHA-256 `de83b4ac5a4a7e9f8e5af815349b94f0e1b4a7e811dda98023bd08a525b88234`. La seconda revisione ha chiuso i tre rilievi. [Rapporto di collaudo](releases/android/0.4.0/collaudo.md#seconda-revisione-indipendente-del-13-dicembre-2026)

## DEC-076 — Prove sul NAS reale per Android 0.4.0

Il 13 dicembre 2026 il Product Owner ha indicato «Saltiamo le prove NAS» per Android 0.4.0. Il collaudo di integrazione su deepviolet con Syncthing è registrato come non eseguito. Le prove con replica simulata conservano il loro esito e il relativo perimetro. [Rapporto di collaudo](releases/android/0.4.0/collaudo.md)

## DEC-077 — Accettazione funzionale di Android 0.4.0

Il 13 dicembre 2026 il Product Owner ha dichiarato «Esprimo l'accettazione funzionale» per la candidata Android 0.4.0 `7d94fad8bcce5fe230c4a480c991a263a8a57212`, ramo locale `release/android-0.4`, installata sul Galaxy S23 Ultra. Accettate in L4 le CR-027–031 nel perimetro di DEC-076. APK codice versione 7, SHA-256 `de83b4ac5a4a7e9f8e5af815349b94f0e1b4a7e811dda98023bd08a525b88234`. Il rapporto riporta separatamente l’esito di ciascun livello di collaudo. [Accettazione L4](releases/android/0.4.0/collaudo.md#accettazione-funzionale-l4)

## DEC-078 — Pubblicazione di Android 0.4.0

Il 13 dicembre 2026 il Product Owner ha richiesto «Consolida e pubblica» per la candidata accettata in DEC-077. Il mandato comprende consolidamento documentale, integrazione su `main`, tag `android-v0.4.0` e GitHub Release con lo stesso APK debug di codice versione 7 verificato sul Galaxy. Le prove sul NAS reale sono state saltate in DEC-076. Nel rapporto resta indicato che il collaudo interattivo L3 non ha un esito completo. [Rapporto di collaudo](releases/android/0.4.0/collaudo.md)

Pubblicazione verificata il 13 dicembre 2026. Il tag remoto `android-v0.4.0` punta a `c5aee963a4a06900bb0a0a7f75eb468c71be041b`, integrato in `main` con fast-forward. La [GitHub Release Android 0.4.0](https://github.com/gporsini/gpo-kanban/releases/tag/android-v0.4.0) contiene l’APK accettato in DEC-077, con SHA-256 verificato dopo il download. I due archivi sorgente corrispondono al tag. Fedora 0.7.0 resta la release più recente del repository.
