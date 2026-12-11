# Collaudo Fedora 0.5.0 — CR-013

Verifiche dell’11 dicembre 2026 sulla candidata consolidata nel ramo locale `release/0.5`, commit `612f3ace33c0bd425bb91d7bf29fb25bdc089fa8`, dalla base `5451e8594160d3c217f62a88363ad7912e8b236e` di `main`.

Ambiente di prova Fedora Workstation 45, Python 3.15.2, GNOME Shell 51.1, PySide6 e Qt 6.11.2, Syncthing 2.1.7. Copia di prova prodotta dall’installatore nel profilo temporaneo con identificativo `0.5.0-f382bce8e8776c95`. Al consolidamento, i file dell’applicazione e del lanciatore sono stati confrontati byte per byte con quelli del pacchetto installato nel profilo personale.

| Livello | Prova | Esito |
|---|---|---|
| L1 | Suite automatizzata offscreen, inclusi avvio e arresto dal menu, cartella non associata, doppio avvio con processo da terminale, riavvio e chiusura dell’app. | OK, 42 test offscreen e 42 sul backend Qt Wayland. |
| L2 | Installazione temporanea, verifica della versione tramite il lanciatore Python e prova sul pacchetto installato da una directory esterna al clone. Con coordinatore fermo, una richiesta nel formato Android è rimasta in attesa. Al riavvio, board aggiornata ed esito `applied`. | OK, con Qt offscreen e cartelle locali di prova. |
| L2 | Prova integrata dalla copia installata su Wayland con due istanze Syncthing su loopback e cartelle isolate. | OK. La replica ha accodato una bozza offline nel formato Android. Dopo la riconnessione, Fedora ha ricevuto la bozza mentre il coordinatore era fermo. Board ed esito sono rimasti in attesa. Al riavvio dal menu, la replica ha ricevuto la board aggiornata byte per byte e l’esito `applied`. Con una base divergente, la modifica fatta da Fedora e la bozza sono state conservate, ed è tornato l’esito `conflict`. |
| L3 | Sessione GNOME/Wayland con selettore cartelle, comandi di menu e barra di stato. | OK con interazioni automatizzate QtTest sulla finestra esposta e sul selettore Qt. Verificati la cartella ricordata, i messaggi «Coordinatore in esecuzione.» e «Coordinatore fermato.», lo stato dei comandi e l’arresto alla chiusura dell’app. |
| L4 | Accettazione funzionale del Product Owner con Fedora e telefono, sulla candidata identificata dallo SHA. | Accettazione esplicita registrata in [DEC-043](../../registro-decisioni.md#dec-043--accettazione-funzionale-della-050). Prova sul telefono superata secondo il Product Owner. Codice consolidato in `612f3ace33c0bd425bb91d7bf29fb25bdc089fa8`. |

Il riesame della modifica ha verificato la distinzione tra il lock del processo per cartelle e il blocco delle singole transazioni, il riuso dell’associazione Board–Scambio e la conservazione del flusso di salvataggio preesistente. Documentazione operativa e note di rilascio aggiornate. La prova tecnica è stata svolta con una replica locale.

## Accettazione funzionale L4

Il Product Owner ha dichiarato «Accetto l4» l’11 dicembre 2026 per la candidata `0.5.0-f382bce8e8776c95`. Dopo l’accettazione, i file del working tree sono stati confrontati byte per byte con quelli della copia collaudata. Impronta completa calcolata dall’installatore `f382bce8e8776c95695973bb46c8f8a06d9dd9202e48204e96b74397f2b9f3a1`. Il pacchetto accettato è associato al commit `612f3ace33c0bd425bb91d7bf29fb25bdc089fa8` di `release/0.5`. [DEC-043](../../registro-decisioni.md#dec-043--accettazione-funzionale-della-050)

## Installazione di prova nel profilo Fedora

L’11 dicembre 2026 il pacchetto `0.5.0-f382bce8e8776c95` è stato installato con `install-fedora.py` nel profilo personale su autorizzazione del Product Owner. Verificati la corrispondenza dei file installati con la candidata accettata, la versione 0.5.0 e il lanciatore GNOME. Verificate su Wayland l’apertura della finestra della copia installata e la disponibilità di **Avvia Coordinatore**. Conservati la 0.4.0 e il backup del lanciatore precedente. La prova sul telefono è stata eseguita dal Product Owner. [DEC-044](../../registro-decisioni.md#dec-044--installazione-di-prova-della-candidata-fedora-050)

## Esito della prova sul telefono

L’11 dicembre 2026 il Product Owner ha comunicato «Test superato» per la prova Fedora–Android sulla candidata installata `0.5.0-f382bce8e8776c95`. La prova riguarda la bozza salvata dal telefono a coordinatore fermo, l’applicazione sulla board Fedora dopo il riavvio dal menu e il ritorno dell’esito al telefono. Esito riferito dal Product Owner.

## Installazione della release pubblicata

L’11 dicembre 2026 è stato eseguito `install-fedora.py` dall’archivio GitHub del tag `v0.5.0` (`44f6381711d5d737f9fde77650cf3ef0966fe327`), verificato rispetto all’albero Git. I file della release coincidono con quelli della candidata installata. L’installatore ha riutilizzato il pacchetto `0.5.0-f382bce8e8776c95`. Verificati la versione tramite il lanciatore installato, l’unica voce GNOME, l’apertura della finestra su Wayland e la disponibilità di **Avvia Coordinatore**. Conservati la copia 0.4.0 e il backup del lanciatore. [DEC-046](../../registro-decisioni.md#dec-046--installazione-personale-della-release-fedora-050)
