# materiale-sito

Notebook e dati degli articoli di [stefanovena.it](https://www.stefanovena.it).

```
notebook/     un notebook per articolo
dati/         i dataset ridistribuibili
generatori/   gli script che producono i dati sintetici
```

I notebook scaricano i dati alla fonte quando la fonte è un'API o un file
pubblico stabile. In `dati/` sta solo ciò che è ridistribuibile.

## Dati

| Cartella | Contenuto | Licenza |
|---|---|---|
| `dati/turisticita-comuni` | 4.531 comuni e 107 province: arrivi, presenze, popolazione, superficie, indicatori derivati | CC-BY, attribuzione Istat |
| `dati/meteoriti` | 45.716 meteoriti catalogati: classe, massa, anno, coordinate | pubblico dominio (NASA) |
| `generatori/genera_dataset.py` | produce 1.000 utenti e 10 file di accessi sintetici | MIT |

Scaricati dai notebook e non presenti qui: confini amministrativi Istat
(CC-BY), qualità dell'aria Open-Meteo, prezzi carburanti MIMIT (IODL),
popolazione residente da Istat SDMX (CC-BY).

Ogni cartella di `dati/` ha un `FONTE.md` con origine, licenza, colonne e note
d'uso.

## Licenza

MIT per codice, notebook e testi. I dati mantengono la licenza della propria
fonte.
