# Rapporto di collaudo 0.1.0

- Data: 3 dicembre 2026.
- Ramo locale: `release/0.1`.
- Prima candidata applicativa: `2c11d179c4d95daa2fe03520617737a02d40ed8d`.
- Ambiente: Fedora Workstation 45 x86_64, GNOME Shell 51.1, sessione Wayland, Python 3.15.2, PySide6 e Qt Wayland 6.11.2.

## Risultati della prima candidata

| Livello | Criterio | Esito | Evidenza |
|---|---|---|---|
| L1 | Formato, accenti, descrizioni multilinea e blocchi di codice, ordine, archivio e validazione | OK | Test di andata e ritorno, riordino, spostamento tra colonne, preservazione di righe e terminatori e rifiuto di strutture ambigue. |
| L1 | Primo salvataggio, atomicità, errori, conflitti e cronologia | OK | Conferma del percorso nella GUI con selettore simulato. Errore di sostituzione iniettato con conservazione dell'originale e nuovo tentativo riuscito. Verifiche di salvataggio in copia con e senza modifiche e cronologia isolata per board. |
| L1 | Flussi Qt | OK | Totale suite 14 test. Nelle tre prove Qt, scorciatoie, due board, apertura duplicata, inserimento consecutivo, doppio clic, checklist, compressione, eliminazione, guida, linea di inserimento ed evento di rilascio simulato, oltre all'avviso e al recupero con copia. |
| L2 | Avvio su Fedora e uso offline | OK | Avvio con `python3 -m gpo_kanban` su Wayland e prova con la board di esempio mentre la creazione di socket IPv4 e IPv6 era disabilitata per il processo. |
| L2 | Lettura, scrittura e diff Git | OK | Repository temporaneo in una cartella scrivibile del clone. Il confronto byte per byte ha confermato il solo trasferimento della scheda e dei suoi separatori. Il diff predefinito rappresentava lo spostamento come cambio di posizione dell'intestazione. Con `git diff --anchored='## In Progress'` è visibile il trasferimento del blocco completo. |
| L2 | Misura iniziale di avvio e memoria | OK | Una misura su Wayland con la board di esempio: 325 ms dall'inizio del caricamento Python/Qt alla prima esposizione della finestra, RSS di 140 164 KiB dopo un secondo. Valori di riferimento per questo ambiente. |
| L3 | Collaudo grafico interattivo su due board | Non eseguito | La suite Qt ha dato esito positivo sul backend Wayland. Da provare manualmente selettori, scelta colore, trascinamento reale con il puntatore in una colonna vuota e riordino con linea blu, oltre agli altri flussi L3 del piano. |
| L4 | Accettazione funzionale | Non eseguito | Attende il completamento del collaudo tecnico e l'esito esplicito del Product Owner riferito allo SHA della candidata. |

## Revisione indipendente del 3 dicembre 2026

Verificato il diff dalla base `3da7d96` al ramo locale `release/0.1`, HEAD documentale `22e7dc9`, sulla candidata applicativa indicata sopra. Sul remoto è presente il solo ramo `main` alla base indicata. I 14 test della suite sono passati anche in revisione. Prove aggiuntive su file temporanei e backend Qt offscreen hanno riprodotto questi difetti.

| Priorità | Criterio | Prova ed esito |
|---|---|---|
| Alta | REQ-003, REQ-007 | Aprire una scheda con uno spazio non separabile (U+00A0) nella descrizione e in una voce della checklist. Modificare solo il titolo e confermare. Il file salvato contiene spazi ordinari in entrambi i campi. La lettura con `toPlainText()` nel dialogo altera il testo. |
| Media | REQ-003 | Creare un secondo hard link alla board, aprire il primo percorso e scegliere il secondo in **Salva con nome**. Il comando segnala successo e mantiene il primo percorso. Dopo una rinomina della board, il primo file contiene il nuovo titolo e il percorso scelto contiene quello precedente. |
| Media | CR-001 | Incollare nel campo rapido un titolo con un a capo interno e premere Invio. Il campo conserva il testo, la scheda non viene creata e compare un traceback sul terminale. Occorre segnalare nel campo o con un dialogo che il titolo deve stare su una riga. |

## Verifica delle correzioni

Candidata aggiornata sul ramo locale `release/0.1`, SHA `e4223184177e55ce68e5c742c7e13859c8697c75`.

| Prova | Esito | Evidenza |
|---|---|---|
| Modifica del solo titolo | OK | Il confronto byte per byte conserva spazi non separabili nella descrizione e nella checklist, il separatore di paragrafo Unicode e i terminatori CRLF. |
| Salva con nome verso un hard link | OK | Annullare la conferma conserva il collegamento. Confermare rende i due percorsi indipendenti e le modifiche successive finiscono nel file scelto. |
| Titolo rapido su più righe | OK | Compare un avviso, il testo rimane disponibile per la correzione e la board sul disco resta integra. Un titolo valido si salva al tentativo successivo. |
| L1, regressione | OK | Tutti i 17 test passano sia offscreen sia su GNOME/Wayland. Le tre nuove prove fallivano sulla prima candidata. |
| L2, regressione | OK | Ripetuti l'avvio offline su Wayland e il trasferimento di una scheda con confronto byte per byte e diff Git. Prima esposizione a 259 ms e RSS di 119 604 KiB dopo un secondo con la board di esempio. |
| Nuova revisione indipendente, L3 e L4 | Non eseguiti | Da svolgere sulla candidata aggiornata. |

## Definition of Done della candidata aggiornata

| Voce | Esito |
|---|---|
| Requisiti integralmente implementati | Verificate le tre correzioni richieste dalla revisione. |
| Criteri di accettazione soddisfatti | Risolti i tre difetti riprodotti. Restano L3 e L4. |
| Test automatici superati | OK, 17 test. |
| Regressioni superate | OK sulle prove automatiche eseguite. |
| Revisione effettuata | Esito negativo sulla prima candidata. Nuova revisione indipendente da eseguire sullo SHA aggiornato. |
| README aggiornato | OK, avvio, ambiente e test. |
| Guida utente aggiornata | OK, guida in-app e nel repository. |
| Documentazione tecnica aggiornata | OK, architettura, esempio Markdown e note di rilascio. |
| Dipendenze verificate | OK nell'ambiente Fedora riportato sopra. |
| Backlog aggiornato | CR-001 rientrata in collaudo dopo la verifica della validazione del titolo. |
| Modifiche estranee escluse | OK, controllo del diff rispetto alla base `3da7d96b6b8d93ce878ed0f0384e97d6e11a74ce`. |
| Difetti residui documentati | Nessuno dei tre difetti segnalati è stato riprodotto dopo le correzioni. |

## Esito e passaggi pendenti

Le correzioni e le regressioni L1 e L2 hanno esito positivo sul nuovo SHA. Restano la nuova revisione indipendente, il collaudo interattivo L3 e l’accettazione L4. La pubblicazione richiede autorizzazione.
