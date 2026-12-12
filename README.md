# GPO Kanban

Applicazione desktop per gestire board Kanban salvate come file Markdown. La [versione 0.6.0](https://github.com/gporsini/gpo-kanban/releases/tag/v0.6.0) gestisce più board in schede, ciascuna con le colonne **To Do**, **In Progress** e **Done**.

## Avvio dal clone

Ambiente verificato: Fedora Workstation 45, Python 3.15.2, PySide6 6.11.2 e Qt Wayland 6.11.2. Se mancano le dipendenze nell'ambiente Fedora, i pacchetti sono `python3`, `python3-pyside6` e `qt6-qtwayland`.

Eseguire dalla radice del clone:

```bash
python3 -m gpo_kanban
```

Per aprire una board direttamente, passare il percorso come argomento. Per provare le modifiche, lavorare su una copia di [preparazione-prove.md](examples/preparazione-prove.md). L'applicazione funziona offline.

Nel clone 0.7.0 un unico coordinatore NAS gestisce più coppie sotto Kanban. Dal menu **Strumenti** puoi richiedere l’associazione delle cartelle Board e Scambio. La [guida utente](docs/guida-utente.md#ricevere-le-bozze-android) descrive la configurazione e i comandi.

## Installazione per utente su Fedora GNOME

Con i pacchetti Fedora indicati sopra, eseguire dalla cartella dei sorgenti della 0.6.0:

```bash
/usr/bin/python3 install-fedora.py
```

Il comando copia l'applicazione in `${XDG_DATA_HOME:-$HOME/.local/share}/gpo-software/gpo-kanban/releases/` e registra **GPO Kanban** nel menu GNOME con il file `io.github.gporsini.GpoKanban.desktop` in `${XDG_DATA_HOME:-$HOME/.local/share}/applications/`. Dopo l'installazione il lanciatore usa la copia installata. La versione si verifica da **Info → Informazioni su GPO Kanban…**. Le board si aprono dalla loro posizione con **File → Apri**.

Per aggiornare la 0.1.0, verificare prima il campo `Exec` del lanciatore esistente. L'installazione 0.1.0 verificata usa lo stesso identificativo e avvia `~/.local/opt/gpo-kanban/0.1.0/gnome-launch.py`. Eseguire lo stesso comando di installazione dalla cartella dei sorgenti della nuova versione. Il programma conserva il lanciatore precedente nella sottocartella `launchers/` dell'installazione e mantiene la copia della 0.1.0 nella posizione originale. Board e preferenze restano nelle loro cartelle. Se l'installazione precedente usa un altro identificativo, individuare il relativo lanciatore e archiviarlo fuori dalla cartella `applications/` per mantenere una sola voce.

## Test

```bash
python3 -m unittest discover -s tests -v
```

I test Qt usano il backend offscreen per impostazione predefinita. In una sessione Wayland, eseguire le stesse prove con `QT_QPA_PLATFORM=wayland` per usare il backend grafico reale. Le prove Qt automatizzate simulano alcune interazioni.

## Documentazione

- [Guida utente](docs/guida-utente.md)
- [Formato Markdown](docs/formato-markdown.md)
- [GPO Kanban Android](android/README.md)
- [Piano 0.1.0](docs/releases/0.1.0/piano.md)
- [Piano 0.2.0](docs/releases/0.2.0/piano.md)
- [Piano 0.3.0](docs/releases/0.3.0/piano.md)
- [Piano 0.4.0](docs/releases/0.4.0/piano.md)
- [Piano 0.5.0](docs/releases/0.5.0/piano.md)
- [Piano 0.6.0](docs/releases/0.6.0/piano.md)
- [Note di rilascio 0.6.0](docs/releases/0.6.0/note-di-rilascio.md)
- [Note di rilascio 0.5.0](docs/releases/0.5.0/note-di-rilascio.md)
- [Note di rilascio 0.4.0](docs/releases/0.4.0/note-di-rilascio.md)
- [Note di rilascio 0.3.1](docs/releases/0.3.1/note-di-rilascio.md)
- [Note di rilascio 0.3.0](docs/releases/0.3.0/note-di-rilascio.md)
- [Note di rilascio 0.1.0](docs/releases/0.1.0/note-di-rilascio.md)
- [Architettura](docs/architettura.md)
- [Stato del progetto](docs/stato-progetto.md)
- [Istruzioni operative](AGENTS.md)

## Sviluppo Fedora 0.7.0

[Prova isolata del coordinatore su NAS](docs/releases/0.7.0/prova-nas.md) e [verifiche per Fedora 0.7.0](docs/releases/0.7.0/collaudo.md).
