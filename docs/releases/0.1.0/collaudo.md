# Rapporto di collaudo 0.1.0

- Data: 3 dicembre 2026.
- Ramo locale: `release/0.1`.
- Candidata applicativa: `2c11d179c4d95daa2fe03520617737a02d40ed8d`.
- Ambiente: Fedora Workstation 45 x86_64, GNOME Shell 51.1, sessione Wayland, Python 3.15.2, PySide6 e Qt Wayland 6.11.2.

## Risultati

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

## Definition of Done

| Voce | Esito |
|---|---|
| Requisiti integralmente implementati | OK per il perimetro del piano 0.1.0. |
| Criteri di accettazione soddisfatti | Verifica incompleta. Restano L3 e L4. |
| Test automatici superati | OK, 14 test. |
| Regressioni superate | OK sulle prove automatiche eseguite. |
| Revisione effettuata | Controllo del diff e revisione del codice nella sessione di sviluppo. Revisione indipendente da eseguire. |
| README aggiornato | OK, avvio, ambiente e test. |
| Guida utente aggiornata | OK, guida in-app e nel repository. |
| Documentazione tecnica aggiornata | OK, architettura, esempio Markdown e note di rilascio. |
| Dipendenze verificate | OK nell'ambiente Fedora riportato sopra. |
| Backlog aggiornato | OK, CR-001 in collaudo. |
| Modifiche estranee escluse | OK, controllo del diff rispetto alla base `3da7d96b6b8d93ce878ed0f0384e97d6e11a74ce`. |
| Difetti residui documentati | La prova interattiva resta aperta. Nessun difetto bloccante emerso nelle verifiche eseguite. |

## Esito e passaggi pendenti

L1 e L2 positive. Concludere la prova interattiva prevista dal [piano](piano.md#revisione-e-collaudo), poi acquisire l'accettazione L4 del Product Owner sullo SHA sopra indicato. L'autorizzazione alla pubblicazione resta da acquisire.
