# Piano release Fedora 0.6.0

Approvazione e avvio in [DEC-048](../../registro-decisioni.md#dec-048--approvazione-e-avvio-di-fedora-060-e-android-020). Base `main`, commit `eb3503401ddfeea3a898d6aea4dc71c890fbd9e0`, verificato sul clone di lavoro e su GitHub.

- **CR-015**. Ricordare la cartella dell’ultima board aperta con successo tramite **File → Apri…**. Verificare apertura da due percorsi, persistenza al riavvio, annullamento, apertura fallita e cartella mancante.
- **CR-016**. Aggiungere **Strumenti → Inizializza cartelle del coordinatore…**, riusando la validazione di `--init`. Verificare inizializzazione, annullamento, ripetizione, rifiuto delle coppie non valide e avvio con la coppia appena preparata.

L1 copre la regressione automatizzata, inclusi dialoghi e associazione. L2 verifica il ciclo di salvataggio coordinato con cartelle dedicate. L3 verifica selettori e messaggi su Fedora GNOME/Wayland. L4 richiede l’accettazione del Product Owner sulla candidata identificata dallo SHA.

[Rapporto di collaudo](collaudo.md)

Candidata accettata in L4 e consolidata sul ramo locale `release/0.6`, commit `c26794009f5e2f53fae0c7e6cb28903e649721d3`. [DEC-049](../../registro-decisioni.md#dec-049--accettazione-l4-di-fedora-060-e-android-020)

Pubblicazione verificata l’11 dicembre 2026 con tag `v0.6.0` sul commit `6406875593c286e968153bf02380c22b268697ce`. [GitHub Release](https://github.com/gporsini/gpo-kanban/releases/tag/v0.6.0)
