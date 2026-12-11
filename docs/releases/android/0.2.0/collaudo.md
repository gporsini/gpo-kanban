# Collaudo Android 0.2.0

Base `main` al commit `eb3503401ddfeea3a898d6aea4dc71c890fbd9e0`. Candidata sul ramo locale `release/0.6`, commit `45882be2ba1614d2b59a10bd340057b5ef832d80`. APK debug 0.2.0, codice versione 5, SHA-256 `5def4a2493d30bb52d0535a0b94916b4c63970012a68aeacc6460d464f45869e`.

- **L1**. Compilati tutti i sorgenti Kotlin con il plugin Compose. Superati 13 test JUnit, inclusi modifica di colore e checklist con conservazione di scadenza, archivio, terminatori e assenza di terminatore finale.
- **Assemblaggio**. Gradle 8.13 è bloccato all’avvio sul servizio dei lock perché la sessione non consente di ottenere un indirizzo IP utilizzabile. L’APK di collaudo è stato assemblato con Kotlin, D8 e AAPT2. Usate le dipendenze invariate della build precedente e preservati i relativi ID delle risorse. Verificate presenza e registrazione dell’icona, versione, pacchetto, allineamento e corrispondenza del certificato debug con l’APK 0.1.0 accettato.
- **L2**. Applicata in cartelle locali dal coordinatore Fedora una bozza generata dal parser Kotlin. La board riaperta con il parser Fedora conserva colore e voci di checklist con le spunte attese. La stessa bozza è stata trasferita con due istanze locali Syncthing fino al coordinatore Fedora 0.6.0. Verificati ritorno della board byte per byte, esito di applicazione e conservazione della bozza in conflitto. Sul telefono fisico il Product Owner ha confermato attesa a coordinatore fermo, applicazione al riavvio e ritorno dell’esito. [Prova integrata](../../0.6.0/collaudo.md#prova-integrata-gnomewayland-e-syncthing)
- **L3**. Superato sul telefono fisico secondo le conferme del Product Owner. Verificati installazione, icona, menu, **Guida**, **Info**, cartelle in configurazione, modifica delle attività, rotazione nell’editor ed esportazione di recupero.
- **L4**. Il Product Owner ha accettato l’APK debug 0.2.0 con codice versione 5. APK associato al commit `45882be2ba1614d2b59a10bd340057b5ef832d80`. [DEC-049](../../../registro-decisioni.md#dec-049--accettazione-l4-di-fedora-060-e-android-020)

Per la prova sul telefono usare inizialmente una board di test. Controllare **Info**, poi **Strumenti → Configurazione…** e **File → Apri…**. Modificare colore e checklist, mettere la bozza in coda, rileggere il risultato in Fedora e verificare **Aggiorna esito** sul telefono.

## Prova sul telefono fisico

L’11 dicembre 2026 il Product Owner ha riferito di avere installato l’APK di collaudo, aggiunto sottoattività, cambiato i colori e spostato un’attività in **Done**. La prima verifica con Fedora ha applicato la bozza mentre era ancora attivo un coordinatore da una precedente sessione di terminale. Dopo averlo chiuso, il Product Owner ha aperto Fedora 0.6.0 e ha ripetuto la prova. Con il coordinatore fermo ha confermato l’attesa sul telefono e l’assenza della nuova sottoattività sulla board Fedora. Dopo l’avvio da **Strumenti**, ha confermato la comparsa di **Prova coordinatore fermo** su Fedora e l’esito positivo sul telefono.

Il Product Owner ha verificato l’icona del launcher, la versione 0.2.0 in **Info**, l’apertura di **Guida** e le cartelle Board e Scambio in **Configurazione**. Ha confermato che l’editor mantiene testo della sottoattività e colore scelto dopo la rotazione in entrambe le direzioni. Nella prova di conflitto ha modificato la board originale su Fedora mentre la bozza Android era in coda. Al riavvio del coordinatore, Android ha proposto **Salva bozza con nome…**. Dopo l’esportazione il Product Owner ha confermato entrambe le versioni, con la modifica Fedora nell’originale e **Prova rotazione** nella copia in Scambio. Il Product Owner ha infine riaperto la board originale sul telefono e confermato la presenza di `Modifica Fedora per prova conflitto`. La prova sul telefono copre quindi entrambi i versi della sincronizzazione.

## Verifica al consolidamento

Ricompilati i sorgenti Kotlin con Compose e ripetuti i 13 test JUnit. Tutti i file del pacchetto APK ricostruito senza firma coincidono byte per byte con i file corrispondenti nell’APK di collaudo, inclusi DEX e risorse. Verificate separatamente la firma debug e l’impronta SHA-256 dell’APK accettato.
