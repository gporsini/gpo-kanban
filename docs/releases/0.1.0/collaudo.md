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
| L3 e L4 | Non eseguiti | Da svolgere dopo la verifica del difetto residuo. |

## Seconda revisione indipendente

Sul ramo locale `release/0.1`, HEAD documentale `8bd540a`, il codice e i test corrispondono alla candidata applicativa `e4223184177e55ce68e5c742c7e13859c8697c75`. Tutti i 17 test sono passati con Qt offscreen. Tre prove aggiuntive su file temporanei hanno confermato le correzioni.

- Cambiare solo il titolo nel dialogo conserva gli altri byte del file, inclusi U+00A0, U+2029 e CRLF.
- In presenza di un conflitto esterno, confermare **Salva con nome** sul secondo hard link conserva i byte dell’originale. La rinomina successiva viene salvata nel percorso scelto.
- Incollare due righe dagli appunti e premere Invio mostra un avviso e conserva il testo nel campo. Il file rimane integro e il successivo titolo valido viene salvato.

**Difetto residuo (REQ-003 e REQ-006).** Aprire una scheda con due voci, la prima spuntata con un separatore Unicode U+2029 tra A e B, la seconda con testo D. Cambiare soltanto D in Due nel dialogo di modifica e riaprire il file. La checklist contiene ora tre voci: A spuntata, B non spuntata e Due non spuntata. Quando cambia il contenuto del campo, `MarkdownField.markdown_text()` converte anche il separatore letterale della prima voce in un a capo. La verifica della correzione deve confrontare il blocco della prima voce prima e dopo l’autosalvataggio e confermare che il contatore resti a 1 su 2.

## Definition of Done dopo la seconda revisione

| Voce | Esito |
|---|---|
| Requisiti integralmente implementati | Aperto un difetto di integrità nella modifica della checklist. |
| Criteri di accettazione soddisfatti | Risolti i tre casi originari. Restano la correzione del difetto residuo, L3 e L4. |
| Test automatici superati | OK, 17 test. |
| Regressioni superate | OK sulle prove automatiche eseguite. |
| Revisione effettuata | Completata su entrambe le candidate. Il difetto residuo è riprodotto sullo SHA aggiornato. |
| README aggiornato | OK, avvio, ambiente e test. |
| Guida utente aggiornata | OK, guida in-app e nel repository. |
| Documentazione tecnica aggiornata | OK, architettura, esempio Markdown e note di rilascio. |
| Dipendenze verificate | OK nell'ambiente Fedora riportato sopra. |
| Backlog aggiornato | CR-001 rientrata in collaudo dopo la verifica della validazione del titolo. |
| Modifiche estranee escluse | OK, controllo del diff rispetto alla base `3da7d96b6b8d93ce878ed0f0384e97d6e11a74ce`. |
| Difetti residui documentati | Separatore U+2029 in una voce della checklist durante la modifica di un’altra voce. |

## Verifica del difetto residuo

Candidata locale sul ramo `release/0.1`, SHA `acb9e61673f90f1866c73835a1060c16023214af`.

| Prova | Esito | Evidenza |
|---|---|---|
| Modifica isolata di una voce della checklist | OK | Cambiare D in Due lascia intatta byte per byte la voce spuntata con U+2029, inclusi il marcatore e il terminatore CRLF. Rileggendo il file si trovano due voci e il riquadro continua a mostrare 1 su 2. La stessa prova falliva su `e422318`. |
| Testo Unicode nel dialogo | OK | Il separatore letterale è rappresentato come escape nel dialogo. La regressione verifica anche la conservazione di barre inverse, sequenze letterali e altri separatori quando il campo viene modificato. |
| L1, regressione | OK | 19 test passati sia offscreen sia su GNOME/Wayland. |
| L2, avvio offline | OK | Ripetuto su Fedora con la board di esempio e socket IP disabilitati per il processo. Prima esposizione a 249 ms, RSS di 133 732 KiB dopo un secondo. |
| Revisione indipendente della correzione | OK | Prova ripetuta nel dialogo e verificata alla riapertura, come riportato sotto. |
| L3 e L4 | Non eseguiti | Restano il collaudo interattivo su GNOME/Wayland e l’accettazione funzionale. |

## Terza revisione indipendente

Ramo locale `release/0.1`, HEAD documentale `4b43a39`, candidata applicativa `acb9e61673f90f1866c73835a1060c16023214af`. Esaminato il diff della correzione rispetto a `e422318`. Tutti i 19 test sono passati con Qt offscreen.

Su una board temporanea con terminatori CRLF, la prima voce spuntata conteneva sia U+2029 sia la sequenza letterale `\u2029`. Nel dialogo di modifica è stato aggiunto «ue» alla seconda voce «D». Il confronto byte per byte ha rilevato soltanto la modifica attesa. Annulla ha ripristinato il file originale e Ripristina ha salvato di nuovo la modifica. Dopo la chiusura e la riapertura della scheda, entrambe le voci avevano il testo e la spunta attesi e il contatore mostrava **1 su 2**.

## Esito e passaggi pendenti

La revisione indipendente conferma la correzione del difetto residuo. Il prossimo passo è il collaudo interattivo L3 sulla candidata indicata, seguito dall’accettazione L4. La pubblicazione richiede autorizzazione.

## Collaudo interattivo L3 e correzione del colore

- Candidata `acb9e61673f90f1866c73835a1060c16023214af`: l'utente ha confermato il passaggio tra schede e la riapertura di una board già aperta. Ha confermato inserimento rapido, dialogo e checklist. La prova del colore ha esito KO: il colore arancione `#FF7800` era presente nel file ma visibile solo sui bordi del riquadro.
- Candidata corretta `5c6caedf74776a77610d21b066c73fae3f4c7dc8`: il test di regressione controlla il colore dei pixel interni a riquadro espanso e compresso. Passati 20 test offscreen e su Wayland. Sulla board di prova il controllo ha rilevato `#FF7800` nei punti interni che prima risultavano `#FAF9F8`.
- L2, avvio offline sulla candidata corretta: OK su Fedora GNOME/Wayland con socket IP disabilitati per il processo. Prima esposizione a 277 ms e RSS di 117 260 KiB dopo un secondo con la board di esempio.

L’utente ha eseguito le prove interattive su Fedora GNOME/Wayland e ha comunicato gli esiti in sessione. Le prove 3–6 e la riconferma visiva del colore si riferiscono alla candidata corretta.

| Prova | Esito | Evidenza |
|---|---|---|
| 1. Schede e apertura | OK | Passaggio tra due board e riattivazione della scheda già aperta con Ctrl+O sulla candidata precedente. Sulla candidata corretta, chiusura e riapertura di una scheda e uso di board distinte nelle prove 4 e 6. |
| 2. Inserimento, modifica, checklist e colore | OK dopo correzione | Inserimento consecutivo e chiusura del campo con Esc, modifica nel dialogo e avanzamento della checklist verificati prima della correzione. L’utente ha poi confermato il riempimento arancione e la compressione individuale sulla candidata corretta. |
| 3. Trascinamento | OK | Spostamento in Done inizialmente vuota e riordino in To Do con linea blu. |
| 4. Compressione globale e riapertura | OK | Comprimi tutte ed Espandi tutte. Ctrl+Maiusc+S, Ctrl+W e Ctrl+O conservano ordine, colonna, colore e contatore 2 su 2 nella copia. |
| 5. Modifica esterna | OK | Avviso, annullamento del selettore e sospensione dell’autosalvataggio durante la rinomina. Il confronto sul disco ha confermato la modifica esterna nell’originale e il nuovo titolo e lo stato locale nella copia. |
| 6. Guida e primo salvataggio | OK | Guida in-app, board nuova con Ctrl+N, selettore alla prima modifica, Annulla e Ripristina. Verificati sul disco il contenuto della board nuova e l’integrità della checklist dell’altra board. |

**Esito L3: OK** per la candidata corretta.

## Accettazione funzionale L4

**Esito L4: OK.** Il 3 dicembre 2026 il Product Owner ha accettato esplicitamente la 0.1.0 nel ramo locale `release/0.1`, SHA applicativo `5c6caedf74776a77610d21b066c73fae3f4c7dc8`, con la conferma «Accetto la 0.1.0 allo SHA 5c6caed». Decisione registrata in [DEC-011](../../registro-decisioni.md#dec-011--accettazione-funzionale-della-010).

La pubblicazione è autorizzata in [DEC-012](../../registro-decisioni.md#dec-012--pubblicazione-della-010).
