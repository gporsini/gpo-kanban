# Collaudo Fedora 0.6.0

Base `main` al commit `eb3503401ddfeea3a898d6aea4dc71c890fbd9e0`. Candidata sul ramo locale `release/0.6`, commit `c26794009f5e2f53fae0c7e6cb28903e649721d3`. Il pacchetto della prova temporanea è `0.6.0-b374fa13de851e3f`. Impronta SHA-256 dei file applicativi `b374fa13de851e3f3968cc4f6d0e99ef02e5e5dccfc156db7367413c8fe10eb7`, verificata anche sul working tree. Al consolidamento è stata confermata la corrispondenza byte per byte con i file applicativi della candidata.

- **L1**. Superati 44 test Fedora offscreen e 44 sul backend Qt Wayland. Coperti persistenza, annullamento, apertura fallita e cartella mancante per **Apri…**. Verificati annullamento, coppia coincidente, associazione valida e reinizializzazione della stessa coppia.
- **L2**. Installazione in profilo temporaneo, avvio del lanciatore Python con verifica della versione e tre prove offscreen sulla copia installata. Verificata anche l’applicazione dal coordinatore di una bozza generata in Kotlin con colore e checklist. Superata anche la prova con Syncthing descritta sotto.
- **L3**. Superato con interazioni automatizzate QtTest sulla sessione GNOME/Wayland, con finestra e selettori Qt reali.
- **L4**. Il Product Owner ha accettato il pacchetto `0.6.0-b374fa13de851e3f`. Pacchetto associato al commit `c26794009f5e2f53fae0c7e6cb28903e649721d3`. [DEC-049](../../registro-decisioni.md#dec-049--accettazione-l4-di-fedora-060-e-android-020)

## Prova integrata GNOME/Wayland e Syncthing

L’11 dicembre 2026 la copia installata in un profilo temporaneo è stata collaudata su Fedora Workstation 45, GNOME Shell 51.1 e Qt 6.11.2 con backend Wayland. Due istanze Syncthing 2.1.7 su loopback hanno sincronizzato esclusivamente cartelle di prova dedicate.

- **CR-015**. Da **File → Apri…** aperte due board in percorsi diversi. Verificati la cartella iniziale del selettore dopo una nuova apertura dell’app, la conservazione del percorso dopo annullamento e rifiuto di un file Markdown non valido, e l’apertura da un altro percorso dopo la rimozione dell’ultima cartella.
- **CR-016**. Dal menu **Strumenti** verificati annullamento, rifiuto della stessa cartella per Board e Scambio, inizializzazione valida, messaggi nella barra di stato e reinizializzazione della stessa coppia senza cambiare l’associazione. Verificati avvio e arresto con la coppia appena preparata e arresto alla chiusura dell’app.
- **Syncthing**. La replica ha accodato offline una bozza generata dai sorgenti Kotlin di Android 0.2.0 con colore e checklist. Dopo la riconnessione, Fedora ha ricevuto la bozza e ha mantenuto la board invariata fino al riavvio del coordinatore dal menu. La replica ha quindi ricevuto la board identica byte per byte alla bozza e l’esito `applied`. Una modifica Fedora è tornata alla replica. La bozza con base divergente è stata conservata separatamente e la replica ha ricevuto l’esito `conflict`.

La prova Syncthing descritta sopra ha usato una replica locale. Il Product Owner ha poi confermato sul telefono fisico che, con il coordinatore della 0.6.0 fermo, la bozza rimane in attesa e la board Fedora resta invariata. Riavviato il coordinatore da **Strumenti**, ha verificato la comparsa della nuova sottoattività su Fedora e l’esito positivo sul telefono. Ha inoltre confermato sul telefono il ritorno della modifica effettuata in Fedora e la conservazione separata della bozza Android in conflitto. [Prova sul telefono](../android/0.2.0/collaudo.md#prova-sul-telefono-fisico)

## Installazione della release pubblicata

L’11 dicembre 2026 è stata installata la release `v0.6.0` (`6406875593c286e968153bf02380c22b268697ce`) dall’archivio GitHub, verificato rispetto all’albero del tag. I file applicativi installati coincidono con quelli dell’archivio. Verificati versione 0.6.0, unica voce GPO Kanban nel menu GNOME, apertura della finestra su Wayland e disponibilità di **Inizializza cartelle del coordinatore…** e **Avvia Coordinatore**. Conservati la 0.5.0 e il backup del lanciatore precedente. [DEC-051](../../registro-decisioni.md#dec-051--installazione-personale-di-fedora-060)
