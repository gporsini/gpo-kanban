# Piano release 0.5.0 — GPO Kanban per Fedora

Approvazione e avvio l’11 dicembre 2026 in [DEC-042](../../registro-decisioni.md#dec-042--approvazione-e-avvio-della-050).

## Obiettivo e perimetro

[CR-013](../../backlog.md#cr-013--controllo-del-coordinatore-da-fedora). Avviare e fermare dall’app Fedora il coordinatore di salvataggio delle bozze Android. Usare l’associazione Board–Scambio introdotta con Android 0.1.0 e mostrare l’esito di entrambi i comandi.

Il menu **Strumenti** offre **Avvia Coordinatore** e **Ferma Coordinatore**. Alla partenza si sceglie una cartella Board già associata. L’app ritrova Scambio, ricorda l’ultima cartella scelta e segnala un avvio fallito. L’arresto si applica al processo avviato dalla finestra e conclude il ciclo in corso. La chiusura dell’app arresta il suo coordinatore. Per tenerlo attivo si può minimizzare la finestra o chiudere la singola scheda della board.

Per la CR-014 sull’icona Android è prevista una patch Android successiva.

## Sviluppo e collaudo

1. Integrare i comandi e collegarli al coordinatore esistente.
2. Verificare che un secondo avvio per le stesse cartelle venga segnalato e che il primo processo continui a funzionare.
3. Eseguire i test di regressione e aggiornare guida e note di rilascio.

| Livello | Criteri |
|---|---|
| L1 | Suite di regressione. Verificare esiti di avvio e arresto, errore per cartella non associata, doppio avvio e arresto alla chiusura. |
| L2 | Su Fedora, verificare il menu dalla copia installata in un profilo temporaneo. A coordinatore fermo, mettere in coda una bozza. Al riavvio verificare board aggiornata ed esito `applied`. |
| L3 | Da Fedora GNOME/Wayland, usare il menu e il selettore cartelle. Verificare i messaggi nella barra di stato e il ritorno dei comandi allo stato atteso. |
| L4 | Accettazione del Product Owner sulla candidata identificata dallo SHA. Fermare il coordinatore dal menu, salvare una modifica dal telefono, riavviarlo dal menu e verificare la modifica sulla board e l’esito sul telefono. |

Base verificata `main`, commit `5451e8594160d3c217f62a88363ad7912e8b236e`. Esiti e attività residue nel [rapporto di collaudo](collaudo.md).

Accettazione L4 espressa dal Product Owner per il pacchetto `0.5.0-f382bce8e8776c95`. Il Product Owner ha confermato il superamento della [prova con il telefono](collaudo.md#esito-della-prova-sul-telefono). Candidata consolidata nel ramo locale `release/0.5`, commit `612f3ace33c0bd425bb91d7bf29fb25bdc089fa8`. Pubblicazione autorizzata in [DEC-045](../../registro-decisioni.md#dec-045--pubblicazione-di-fedora-050). [DEC-043](../../registro-decisioni.md#dec-043--accettazione-funzionale-della-050)

Pubblicazione verificata l’11 dicembre 2026. Il tag `v0.5.0` punta a `44f6381711d5d737f9fde77650cf3ef0966fe327`. Verificati gli archivi sorgente e ripetuti 42 test offscreen dall’archivio pubblicato. [GitHub Release](https://github.com/gporsini/gpo-kanban/releases/tag/v0.5.0)
