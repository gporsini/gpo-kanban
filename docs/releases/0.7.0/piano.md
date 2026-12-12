# Fedora 0.7.0 — Coordinatore centralizzato

Approvato e avviato il 12 dicembre 2026 (DEC-055). Base main 7036f3ecb0f92294227a0156e989dae128e42a42. Ramo previsto release/0.7.

1. CR-023 con fattibilità superata il 12 dicembre e collaudo formale pendente. [Prova isolata su deepviolet](prova-nas.md) con Android 0.2.0. Esito positivo obbligatorio per proseguire.
2. CR-024 implementata localmente, in [collaudo preliminare](collaudo.md). Accodare le modifiche Fedora solo per board coordinate. Verificare alternanza e conflitti tra due repliche Fedora simulate (DEC-058), replica da deeporange al telefono, stato visibile, ripresa offline dopo riavvio e recupero separato della seconda modifica divergente. Verificare il salvataggio locale invariato.
3. CR-025 implementata localmente, in [collaudo preliminare](collaudo.md). Rimuovere avvio e arresto dal menu, delegare l'inizializzazione al NAS e mostrarne l'esito. Verificare nuova coppia e indisponibilità senza alterare associazioni esistenti.
4. CR-026 approvata e avviata il 12 dicembre (DEC-057 e DEC-059), implementata e in [collaudo preliminare](collaudo.md). Estendere il coordinatore per gestire più coppie Board e Scambio sotto Kanban. Dopo un unico adeguamento del NAS, inizializzare da Fedora ogni nuova coppia senza riavviare o riconfigurare il container.

Prima della candidata verificare su copia la migrazione di Prova-NAS con identificativi, ricevute e bozze pendenti. Collaudare due coppie con board omonime inizializzate da deeporange, isolamento dei conflitti, richieste ripetute, percorsi non validi, indisponibilità di una coppia e ripartenza del servizio. Ripetere le prove di associazione e salvataggio delle CR-023–025 sul pacchetto aggiornato.

Per DEC-060 si salta la prova a freddo del NAS sul pacchetto aggiornato. Il riavvio del solo servizio è stato verificato.

Seguire i [criteri completi](../../backlog.md) e registrare L1–L4 sulla candidata identificata da SHA. Android resta alla 0.2.0 salvo necessità di compatibilità. Pubblicazione e installazione personale da autorizzare separatamente.
