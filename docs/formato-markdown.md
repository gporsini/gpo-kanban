# Formato Markdown delle board — GPO Kanban

**Stato** Formato della 0.1.0, esteso nella 0.2.0 per l'archivio e nella candidata 0.3.0 per la scadenza.

Una board occupa un file `.md` in UTF-8. Il titolo nel file è indipendente dal nome del file. Questo è un esempio completo:

```markdown
# Orario di visita — Preparazione prove

## To Do

### Preparare il materiale per gli attori
<!-- gpo-color: #4A90E2 -->
<!-- gpo-due: 2026-12-12 -->

Usare il copione aggiornato e allegare le note di regia.

- [x] Raccogliere le correzioni
- [ ] Preparare la copia per gli attori

## In Progress

### Verificare la disponibilità della sala

## Done
```

## Struttura

| Sintassi | Significato |
|---|---|
| `# Titolo` | Titolo della board. È la prima riga non vuota. |
| `## To Do`, `## In Progress`, `## Done` | Le tre colonne obbligatorie, una volta ciascuna e in quest'ordine. Una colonna vuota contiene solo l'intestazione. |
| `### Titolo` | Inizio di un'attività nella colonna corrente. L'ordine dei blocchi è l'ordine delle schede. Titoli uguali sono ammessi. |
| `<!-- gpo-color: #RRGGBB -->` | Colore facoltativo in sei cifre esadecimali. In assenza del commento si usa il colore predefinito. |
| `<!-- gpo-due: AAAA-MM-GG -->` | Scadenza facoltativa come data di calendario. In assenza del commento la scadenza è vuota. |
| Testo su una o più righe | Descrizione facoltativa, dopo il titolo e gli eventuali metadati. Può contenere paragrafi, collegamenti, elenchi normali e titoli dal livello `####` in poi. |
| `- [ ] Voce`, `- [x] Voce` | Checklist facoltativa, in coda all'attività. Una voce per riga, con testo non vuoto e un solo livello. |

Colore e scadenza formano un blocco facoltativo subito sotto il titolo, senza righe vuote tra i metadati. I due commenti possono comparire in entrambi gli ordini. La stessa sintassi vale per le attività archiviate.

Le righe strutturali partono dal margine sinistro. I titoli di board e attività sono testi non vuoti su una sola riga. Nel titolo l'app scrive `\#` per un cancelletto letterale e `\\` per una barra inversa. Una riga della descrizione che deve mostrare letteralmente un marcatore riservato si può precedere con una barra inversa, per esempio `\### Nota` o `\- [ ] Esempio`.

Le righe dentro blocchi di codice delimitati da tre o più backtick o tilde al margine sinistro appartengono alla descrizione. Un blocco di codice va chiuso prima della fine dell'attività. Fuori dai blocchi di codice, il primo elemento di checklist al margine sinistro apre la checklist. Da lì alla fine dell'attività sono ammesse voci della checklist e righe vuote. In lettura si accetta anche `- [X]` per una voce spuntata. L'app scrive `- [x]` quando genera o aggiorna la voce.

Lo stato dell'attività deriva dalla colonna. Le spunte descrivono soltanto le sottoattività. Percentuale, barra di avanzamento e compressione dei riquadri non entrano nel file.

## Archivio

`## Archive` è una sezione facoltativa dopo `## Done`. Usa gli stessi blocchi `### Titolo` delle colonne. La prima archiviazione crea la sezione se manca. La 0.2.0 sposta i blocchi in fondo all'archivio e li ripristina in fondo a `## Done`. La sezione può restare vuota dopo un ripristino.

La 0.1.0 conservava qualsiasi contenuto dopo `## Archive`. Se la 0.2.0 trova un archivio che non segue la sintassi delle attività, lo conserva integralmente, mostra il testo e la diagnosi nella finestra **Archivio** e sospende le modifiche alla sezione. Le tre colonne restano modificabili.

## Riscrittura e file non conformi

- L'app apre file con terminatori LF o CRLF. Per i file nuovi scrive LF e termina con un a capo.
- Una modifica conserva il testo e i terminatori nelle parti non interessate. Uno spostamento trasferisce il blocco della scheda con titolo, colore, descrizione e checklist. Può adattare le righe vuote ai confini del blocco.
- La 0.1.0 segnala le ambiguità strutturali prima di consentire il salvataggio. Per esempio, una colonna ripetuta, un'intestazione di colonna sconosciuta, un colore malformato o testo libero dopo l'inizio della checklist. La segnalazione indica la riga quando identificabile e il file originale resta intatto.
- I file delle board non richiedono front matter, identificatori delle attività o file ausiliari. La gestione delle modifiche esterne è descritta nel [piano 0.1.0](releases/0.1.0/piano.md#decisioni-sulla-persistenza).

## Verifiche previste

- Riaprire l'esempio e ritrovare titolo, colonne, schede, colore e spunte. Verificare anche attività con lo stesso titolo e descrizioni con blocchi di codice.
- Spostare soltanto la prima attività in `In Progress`. Il diff Git mostra lo spostamento del blocco e conserva il testo delle altre attività.
- Aprire una board con `## Archive`, modificare una scheda attiva e confrontare il testo dell'archivio prima e dopo il salvataggio. Archiviare e ripristinare un blocco con colore, descrizione e checklist.
- Provare un file con una colonna duplicata e uno con un colore malformato. Verificare la segnalazione e l'assenza di scrittura sul file originale.
