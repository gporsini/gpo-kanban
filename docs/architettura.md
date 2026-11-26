# Architettura — GPO Kanban

## Stato
Applicazione desktop in Python con PySide6. La struttura interna e le versioni delle dipendenze restano da definire. La [specifica del formato Markdown](formato-markdown.md) è approvata per la 0.1.0.

## Vincoli disponibili
- Semplicità: ogni funzionalità deve giustificare la complessità che introduce.
- Portabilità: ogni board è conservata in un file Markdown autosufficiente, archivio compreso.
- Indipendenza: l'applicazione funziona senza database, server o servizi esterni.
- Integrità: salvataggio atomico e rilevamento delle modifiche esterne per evitare perdite silenziose di dati.
- Coerenza: interfaccia e convenzioni uniformi alle altre applicazioni GPO.
- Requisiti e punti aperti in [requisiti.md](requisiti.md).

## Verifica del formato Markdown

Il piano della prima release deve prevedere una prova di leggibilità delle modifiche con Git. Su una board di esempio, spostare una scheda tra due colonne e verificare che il diff mostri lo spostamento della scheda senza riformattare le parti estranee all'operazione. Git serve per la verifica durante lo sviluppo.

## Dipendenze
- Processo: [gporsini/gpo-development](https://github.com/gporsini/gpo-development), riferimento consultato per l'adozione: `0b068315a87583f173fc9a01f6c1c4627c89c1cd`.
- Applicazione: Python e PySide6, con versioni da definire.
- Nessuna dipendenza da altri programmi GPO introdotta.

Consultare le procedure centrali aggiornate prima di ogni attività; lo SHA documenta l'origine dell'adozione, senza creare una copia locale delle regole. Valutare e registrare eventuali cambiamenti di processo prima di applicarli.

## Documentazione da completare con il piano
Definire struttura del programma, piattaforme supportate, versioni delle dipendenze e comandi di avvio, test, build e installazione. Aggiungere la guida utente e i test insieme alle prime funzionalità. I documenti di release seguiranno `docs/releases/x.y.z/`.
