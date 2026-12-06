# Rapporto di collaudo 0.3.1 — GPO Kanban

Prove del 6 dicembre 2026 sul ramo locale `hotfix/0.3.1`, candidata `ddbd1b5d778416625a45e1225952949cfc3e3ba2`, base `29d9f0dc82226cf1e01fc2d18f840584696b8c2f`.

Ambiente Fedora Workstation 45, Python 3.15.2, PySide6 6.11.2, GNOME Shell 51.1 e Qt Wayland. Confrontate le versioni pubblicate 0.2.0 (`755b8f3`) e 0.3.0 (`b9aa3bc`) prima della modifica. Per ciascuna prova sono state usate copie identiche di una board da 4 o 60 schede per colonna, con schede espanse, colore personalizzato, descrizione e checklist. Board e preferenze di prova erano temporanee.

## Confronto del trascinamento

Tempi mediani in millisecondi, misurati con eventi Qt inviati ai gestori in finestre Wayland. Il tempo al rilascio include aggiornamento della vista e autosalvataggio. Sei misure per caso dopo una prova iniziale esclusa dal calcolo.

| Schede per colonna | Operazione | Movimento 0.2.0 / 0.3.0 / 0.3.1 | Rilascio 0.2.0 / 0.3.0 / 0.3.1 |
|---:|---|---:|---:|
| 4 | Riordino | 0,022 / 0,028 / 0,022 | 40,85 / 53,54 / 15,96 |
| 4 | Fra colonne | 0,034 / 0,026 / 0,027 | 40,68 / 49,84 / 28,18 |
| 60 | Riordino | 0,021 / 0,042 / 0,021 | 422,53 / 583,27 / 145,78 |
| 60 | Fra colonne | 0,023 / 0,030 / 0,025 | 452,47 / 645,01 / 309,87 |

Il rallentamento si riproduce al rilascio. La 0.3.0 ricostruiva tutte le colonne, anche quelle estranee allo spostamento. La 0.3.1 aggiorna solo quelle modificate. I tempi durante il movimento restano inferiori a 0,1 ms nei casi misurati.

## Esiti

| Livello | Criterio | Esito | Evidenza |
|---|---|---|---|
| L1 | Regressioni | OK | 31 test passati offscreen e su Wayland. La prova di rilascio verifica anche che la colonna estranea allo spostamento conservi i suoi widget. |
| L2 | Salvataggio, ordine e cronologia | OK | Le prove di riordino e di spostamento verificano il punto di inserimento e il Markdown scritto. La suite riapre la board e verifica colori, colonne e ripristino esatto dei file con Annulla/Ripristina. |
| L3 | CR-011, puntatore e indicatore | OK | Trascinamento dalla scheda e rilascio tramite puntatore virtuale gestito da GNOME/Wayland. Nelle tre versioni e con entrambe le board sono riusciti il riordino e lo spostamento fra colonne. L’indicatore blu compare durante il movimento e il rilascio inserisce la scheda nella posizione attesa. |
| L3 | CR-010, sfondo, testo e colori | OK | Controllati i pixel dello sfondo delle tre colonne su board vuota e popolata. Verificati testo scuro sulle schede senza colore e riempimento personalizzato su schede espanse e compresse. |
| L4 | Accettazione funzionale | Non eseguito | In attesa dell’esito del Product Owner sulla candidata sopra indicata. |

## Definition of Done

Perimetro implementato e diff riesaminato nella sessione di sviluppo. Dipendenze invariate e verificate nell’ambiente Fedora. Aggiornati backlog, piano, note di rilascio e stato. Le procedure di avvio e i comandi della guida si applicano anche alla 0.3.1. Nessun difetto bloccante emerso nelle prove eseguite. La revisione indipendente successiva ha rilevato il difetto descritto di seguito.

## Revisione indipendente del 6 dicembre 2026

Candidata `ddbd1b5`. Ripetuta la suite offscreen, con 31 test superati. Nessun rilievo sul cambiamento che limita il ridisegno alle colonne modificate (CR-011).

**CR-010 — KO sulla leggibilità.** Con Qt Fusion offscreen, palette applicativa scura (ruoli Text e WindowText bianchi) e board di esempio aperta, il titolo «Verificare la disponibilità della sala» in In Progress scompare sullo sfondo bianco quando la scheda è deselezionata. Tutti i 5.280 pixel nell’area del titolo risultano bianchi. Il titolo eredita il ruolo effettivo Text dalla lista. Il riquadro imposta WindowText e il test controlla solo quel ruolo. Correggere il colore effettivamente usato dalle etichette e verificare la resa con la scheda selezionata e deselezionata, anche con riempimento personalizzato. Ripetere le prove sulla nuova candidata prima di L4.

## Verifica della correzione di leggibilità

Nuova candidata `b2fafd4fafbfe4901cd3d024f2caeb4959a25415` sul ramo locale `hotfix/0.3.1`, verificata il 6 dicembre 2026 nello stesso ambiente Fedora. Le schede senza colore mantengono il proprio sfondo bianco anche quando selezionate. Il testo usa il colore di contrasto effettivo anche sulle schede con riempimento personalizzato.

| Livello | Prova ripetuta | Esito | Evidenza |
|---|---|---|---|
| L1 | Regressioni | OK | 32 test superati sia offscreen sia su Wayland con Qt Fusion. Il test aggiunto falliva sulla candidata precedente. |
| L2 | Salvataggio e cronologia | OK | La suite verifica persistenza di ordine e colonne e ripristino esatto del Markdown con Annulla/Ripristina. |
| L3 | CR-010, leggibilità con palette scura | OK | Verificati i pixel di sfondo e testo nell’area dei titoli su schede bianche, azzurre e blu scure, sia selezionate sia deselezionate. Confermati lo sfondo bianco delle colonne e i colori personalizzati. |
| L3 | CR-011, trascinamento | OK | Ripetuti riordino e spostamento tra colonne tramite il puntatore gestito da GNOME/Wayland, con 4 e 60 schede per colonna. Verificati indicatore e punto di inserimento. |
| L4 | Accettazione funzionale | OK | Il Product Owner ha accettato esplicitamente la candidata `b2fafd4fafbfe4901cd3d024f2caeb4959a25415` il 6 dicembre 2026. |

Sulla board da 180 schede il rilascio richiede in mediana 157,07 ms nel riordino e 294,09 ms nello spostamento tra colonne, rispetto a 583,27 e 645,01 ms nella 0.3.0. I tempi di movimento restano sotto 0,1 ms nei casi misurati. Resta da confermare in revisione indipendente la chiusura del rilievo.

## Seconda revisione indipendente del 6 dicembre 2026

**Rilievo CR-010 chiuso** sulla candidata `b2fafd4fafbfe4901cd3d024f2caeb4959a25415`. Ripetuta la prova originale con Qt Fusion offscreen e palette scura sulla board di esempio. Sia con la scheda selezionata sia con la scheda deselezionata, nell’area del titolo «Verificare la disponibilità della sala» si osservano testo nero e sfondo bianco. Dei 5.280 pixel, 4.292 sono bianchi e 988 disegnano il testo.

Tutti i 32 test sono passati sia offscreen sia su Wayland. La regressione grafica verifica anche i titoli su riempimento azzurro e blu scuro nei due stati di selezione. Nessun nuovo rilievo nel diff della correzione. Resta l’accettazione funzionale L4 del Product Owner sulla stessa candidata.

## Accettazione funzionale L4

Il 6 dicembre 2026 il Product Owner ha accettato esplicitamente in L4 la candidata `b2fafd4fafbfe4901cd3d024f2caeb4959a25415` sul ramo locale `hotfix/0.3.1`, per le CR-010 e CR-011. [DEC-026](../../registro-decisioni.md#dec-026--accettazione-funzionale-della-031)
## Verifica della pubblicazione

La [GitHub Release 0.3.1](https://github.com/gporsini/gpo-kanban/releases/tag/v0.3.1) è pubblica dal 6 dicembre 2026. Il tag remoto `v0.3.1` risolve a `e8cd4a00e227bd5016d04b737155f3acd8429ca6`, che contiene il codice della candidata accettata in DEC-026. L’archivio sorgente scaricato da GitHub corrisponde al tag. Dall’archivio l’app dichiara la versione 0.3.1 e passano tutti i 32 test offscreen.
