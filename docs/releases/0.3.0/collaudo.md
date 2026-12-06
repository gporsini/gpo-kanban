# Rapporto di collaudo 0.3.0 — GPO Kanban

Prove del 6 dicembre 2026, eseguite da Codex sul ramo locale `release/0.3`. Candidata `289d7a34d9a3a1c9b019bc5693a3dd6d72131f16`, base `0e48f9deb5ae9bcecfeb8b6b6ed4b449c2e080a4`. L’applicazione dichiara la versione 0.3.0.

Ambiente Fedora Workstation 45, Python 3.15.2, PySide6 6.11.2, GNOME Shell 51.1 e Wayland. Le prove hanno usato copie delle board e preferenze temporanee.

## Risultati

| Livello | Criterio | Esito | Evidenza |
|---|---|---|---|
| L1 | CR-008, persistenza e operazioni sulla scheda | OK | Inserimento, modifica e rimozione della data. Apertura delle board senza scadenze. Verificati colore, compressione, date trascorse, odierne e future, archiviazione, ripristino e cronologia. |
| L1 | CR-002, tastiera | OK | Eventi Qt su due board. Verificati Invio, spostamento in entrambe le direzioni, bordi, trasferimento del focus, conteggi, cronologia e assenza di spostamenti con il focus in un campo di testo o su una voce della checklist. |
| L1 | CR-009, menu Recenti | OK | Verificati ordine, deduplicazione tramite alias, apertura, attivazione di una scheda esistente e avviso per un file spostato. |
| L1 | Regressioni | OK | 28 test passati con `python3 -m unittest discover -s tests -q`. Stessa suite superata su Wayland con `QT_QPA_PLATFORM=wayland`. |
| L2 | Compatibilità e salvataggio Fedora | OK | Due copie della board del tag 0.2.0, una con archivio, conservano tutti i byte originari al di fuori della riga `gpo-due` inserita. Una scrittura esterna sospende l’autosalvataggio e conserva i byte esterni. |
| L2 | Recenti dopo riavvio | OK | Due processi consecutivi con lo stesso profilo XDG temporaneo. Il secondo processo ritrova ordine e unicità delle board e riapre dal menu la board con scadenza e archivio. |
| L3 | Sessione GNOME/Wayland | OK per le prove automatizzate | La suite Qt ha aperto il calendario e verificato le interazioni su finestre Wayland. Nessuna corrispondenza per le due scorciatoie tra le assegnazioni esaminate di GNOME Shell, gestore finestre e tasti multimediali. |
| L3 | Prova grafica interattiva | Non eseguito | Resta da provare il percorso completo con input da tastiera e mouse nella sessione GNOME/Wayland. |
| L4 | Accettazione funzionale | Non eseguito | Esito esplicito del Product Owner da acquisire sullo SHA della candidata. |

## Definition of Done

- [x] Requisiti del piano implementati
- [ ] Criteri di accettazione completati. Restano le prove interattive L3 e l’esito L4.
- [x] Test automatici superati
- [x] Regressioni superate
- [x] Riesame del diff effettuato da Codex nella sessione di sviluppo. Revisione indipendente completata con i rilievi riportati sotto.
- [x] README, guida utente, formato Markdown e architettura aggiornati
- [x] Dipendenze verificate nell’ambiente Fedora
- [x] Backlog e stato aggiornati
- [x] Perimetro del commit verificato
- [x] Limiti del collaudo registrati. Nessun difetto bloccante emerso nelle prove eseguite.

## Revisione indipendente del 6 dicembre 2026

Esito KO per CR-008 su `289d7a34d9a3a1c9b019bc5693a3dd6d72131f16`. La suite di regressione rieseguita offscreen supera tutti i 28 test.

- Con una scheda valida che contiene prima la scadenza e poi il colore, il cambio di colore produce «Riga 3: colore malformato o fuori posizione». La rimozione lascia il colore precedente. Riprodotti entrambi gli esiti con la sequenza di chiamate usata dall’editor, `Card.edit` e `Card.with_due`. Il test sui metadati in ordine inverso mantiene invariato il colore.
- Dal riesame del codice, una board lasciata aperta a mezzanotte mantiene «Scade il» per le attività appena scadute fino alla ricostruzione delle schede. Il timer della finestra verifica solo le modifiche esterne ai file.

Riprendere lo sviluppo della CR-008. Verificare sulla candidata corretta il cambio e la rimozione del colore con entrambi gli ordini dei metadati e il passaggio al giorno successivo con la board aperta. Ripetere le regressioni e completare L3 prima di L4.

## Verifica delle correzioni

Nuova candidata `5b534e5d202b16fc29b81c4744ed1e5ba287f751` sul ramo locale `release/0.3`. Prove ripetute da Codex il 6 dicembre 2026 nello stesso ambiente Fedora.

| Livello | Criterio | Esito | Evidenza |
|---|---|---|---|
| L1 | CR-008, modifica e rimozione del colore | OK | Provati entrambi gli ordini di `gpo-color` e `gpo-due`, con terminatori misti. Il cambio sostituisce la sola riga del colore e la rimozione lascia intatti data e resto della scheda. |
| L1 | CR-008, passaggio di giorno | OK | Simulato il passaggio dal 31 dicembre al 1º gennaio con due board aperte, una compressa. Il timer aggiorna le etichette anche sulla board in secondo piano. Focus e selezione restano attivi e i file rimangono identici. In **Done** si continua a mostrare la data. |
| L1 | Regressioni | OK | Tutti i 30 test passano offscreen e su Wayland. |
| L2 | Integrazione Fedora | OK | Ripetute le prove di salvataggio su copie della board 0.2.0 con e senza archivio, protezione da modifiche esterne e persistenza dei recenti tra due processi. |
| L3 | Sessione GNOME/Wayland | OK per le prove automatizzate | La suite Qt supera anche le nuove prove sulla sessione Wayland. |
| L3 | Prova grafica interattiva | Non eseguito | Resta da provare il percorso completo con tastiera e mouse. |
| L4 | Accettazione funzionale | Non eseguito | Esito esplicito del Product Owner da acquisire sulla candidata corretta. |

## Seconda revisione indipendente del 6 dicembre 2026

Esito OK sui due rilievi della CR-008 per la candidata locale `5b534e5d202b16fc29b81c4744ed1e5ba287f751`. Verificati il diff rispetto a `289d7a3` e i casi di regressione. Il cambio e la rimozione del colore conservano la scadenza con entrambi gli ordini dei metadati e con terminatori misti. Al cambio di giorno simulato, il timer aggiorna le scadenze su entrambe le board, anche a schede compresse, preservando focus, selezione e contenuto dei file.

Rieseguiti tutti i 30 test con esito positivo sia offscreen sia su Wayland. I due rilievi sono chiusi. Restano da eseguire il percorso interattivo L3 e l’accettazione L4.

## Collaudo grafico L3 della candidata corretta

6 dicembre 2026, Fedora Workstation 45, GNOME Shell 51.1 e Qt Wayland. Candidata locale `5b534e5d202b16fc29b81c4744ed1e5ba287f751` su `release/0.3`. Usate finestre, dialoghi e menu della sessione Wayland, copie temporanee delle board e preferenze isolate.

| Criterio L3 | Esito | Evidenza |
|---|---|---|
| CR-008, calendario, scadenze e compressione | OK | Apertura del calendario dal campo Scadenza, impostazione di una data trascorsa e verifica del salvataggio. La data resta visibile sotto il titolo sulla scheda colorata compressa. La suite Qt copre anche scadenza odierna, futura e assenza di scadenza. |
| CR-008, archivio | OK | Attività spostata in **Done**, archiviata e ripristinata dal dialogo **Archivio**. Data conservata e mostrata senza indicazione di ritardo. |
| CR-002, tastiera | OK | La suite Qt su Wayland ha verificato Invio, entrambe le direzioni, bordi, conteggi, cronologia e isolamento fra due board e dai controlli di testo e checklist. |
| CR-009, menu File → Recenti | OK | Selezione dal menu e dal sottomenu visibili. Riapertura di una board chiusa, attivazione di una già aperta e avviso per un file spostato con la board corrente ancora utilizzabile. |

Esito L3 positivo per il percorso grafico automatizzato. Tastiera e mouse sono stati simulati con Qt sulla sessione Wayland. Il tentativo separato di inviare input attraverso un compositor GNOME isolato non ha consegnato gli eventi all’applicazione. Il percorso con dispositivi fisici non è stato eseguito.

## Accettazione funzionale L4

Il 6 dicembre 2026 il Product Owner ha accettato esplicitamente la candidata 0.3.0 `5b534e5d202b16fc29b81c4744ed1e5ba287f751` del ramo locale `release/0.3`. Esito **OK** per le CR-002, CR-008 e CR-009. [DEC-021](../../registro-decisioni.md#dec-021--accettazione-funzionale-della-030)

Gli esiti L3 si riferiscono alle prove automatizzate Qt su Wayland. La prova con dispositivi fisici risulta non eseguita. La pubblicazione è autorizzata in [DEC-022](../../registro-decisioni.md#dec-022--consolidamento-e-pubblicazione-della-030).

## Verifica della pubblicazione

La [GitHub Release 0.3.0](https://github.com/gporsini/gpo-kanban/releases/tag/v0.3.0) è pubblica dal 6 dicembre 2026. Il tag remoto `v0.3.0` risolve a `b9aa3bcc66273e994f5141070d3fe55375d65cfb`, con codice e test identici alla candidata accettata. L’archivio sorgente scaricato da GitHub corrisponde al contenuto del tag. Nell’archivio, l’applicazione dichiara la versione 0.3.0 e passano tutti i 30 test offscreen.

## Verifica dell’installazione su Fedora

Installazione autorizzata ed eseguita il 6 dicembre 2026 su Fedora Workstation 45 dal tag `v0.3.0` (`b9aa3bcc66273e994f5141070d3fe55375d65cfb`). L’installatore per utente ha aggiornato il lanciatore GNOME, conservando la copia 0.2.0 e il lanciatore precedente.

- I sorgenti installati, il lanciatore Python e l’icona corrispondono ai file del tag. La copia installata dichiara GPO Kanban 0.3.0.
- Il file desktop passa `desktop-file-validate`. GIO rileva una sola voce visibile **GPO Kanban**. Avviata da questa voce, la copia installata apre una finestra sulla sessione Wayland con l’identificativo `io.github.gporsini.GpoKanban`.
- Verificata anche l’apertura di una board Markdown temporanea dalla copia installata. La prova ha usato preferenze temporanee.
