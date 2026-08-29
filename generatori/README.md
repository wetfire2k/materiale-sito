# generatori

## `genera_dataset.py`

Produce due insiemi di file per esercizi di data cleaning:

- `users.csv` — 1.000 utenti con anagrafica e coordinate
- `hits.01.csv` … `hits.10.csv` — da 100 a 500 accessi ciascuno

I difetti sono introdotti con probabilità configurabili in testa allo script:
email 3%, città 5%, coordinate 4%, IP 2%, genere 3%, data accesso 2%, id utente
negli hits 1%. Le date sono scritte in formati diversi e alcuni hits puntano a
utenti inesistenti.

```
pip install faker
python genera_dataset.py
```

Requisiti: `faker`. Output nella directory corrente.

**Licenza:** MIT. I dati prodotti sono sintetici e non hanno vincoli di terzi.
