# GPO Kanban

Applicazione desktop per gestire board Kanban salvate come file Markdown. La [versione 0.1.0](https://github.com/gporsini/gpo-kanban/releases/tag/v0.1.0) gestisce più board in schede, ciascuna con le colonne **To Do**, **In Progress** e **Done**.

## Avvio dal clone

Ambiente verificato: Fedora Workstation 45, Python 3.15.2, PySide6 6.11.2 e Qt Wayland 6.11.2. Se mancano le dipendenze nell'ambiente Fedora, i pacchetti sono `python3`, `python3-pyside6` e `qt6-qtwayland`.

Eseguire dalla radice del clone:

```bash
python3 -m gpo_kanban
```

Per aprire una board direttamente, passare il percorso come argomento. Per provare le modifiche, lavorare su una copia di [preparazione-prove.md](examples/preparazione-prove.md). L'applicazione funziona offline.

## Test

```bash
python3 -m unittest discover -s tests -v
```

I test Qt usano il backend offscreen per impostazione predefinita. In una sessione Wayland, eseguire le stesse prove con `QT_QPA_PLATFORM=wayland` per usare il backend grafico reale. Le prove Qt automatizzate simulano alcune interazioni.

## Documentazione

- [Guida utente](docs/guida-utente.md)
- [Formato Markdown](docs/formato-markdown.md)
- [Piano 0.1.0](docs/releases/0.1.0/piano.md)
- [Note di rilascio 0.1.0](docs/releases/0.1.0/note-di-rilascio.md)
- [Architettura](docs/architettura.md)
- [Stato del progetto](docs/stato-progetto.md)
- [Istruzioni operative](AGENTS.md)
