# Turisticità dei comuni e delle province italiane, 2025

Due tabelle: **4.531 comuni** e **107 province**, con arrivi, presenze,
popolazione, superficie e tre indicatori derivati.

## File

| File | Righe |
|---|---|
| `turisticita-comuni-2025.csv` | 4.531 |
| `pressione-turistica-province-2025.csv` | 107 |

## Colonne

`cod_istat`, `comune`, `provincia`, `regione`, `flag`, `arrivi_2025`,
`presenze_2025`, `presenze_2024`, `popolazione_1gen2025`, `area_km2`,
`permanenza_media`, `presenze_per_abitante`, `presenze_per_km2`.

Il file provinciale ha in più `sigla` e usa il codice territoriale in formato
NUTS al posto di `cod_istat`.

Le ultime tre colonne sono calcolate: `presenze/arrivi`,
`presenze/popolazione`, `presenze/area_km2`.

## Fonti e licenze

| Colonne | Fonte | Licenza |
|---|---|---|
| arrivi, presenze, flag | Istat, *Movimento dei clienti negli esercizi ricettivi* (`DCSC_OCCUPCOLLE`, `122_54`) | CC-BY |
| popolazione | Istat, flusso SDMX `22_289`, popolazione al 1° gennaio 2025 | CC-BY |
| area_km2 | Istat, confini amministrativi 2024 generalizzati, riproiettati in EPSG:32633 | CC-BY |

Estratti e incrociati il 28 agosto 2026. **Attribuzione richiesta: Istat.**

## Note d'uso

**`presenze_2024` non è confrontabile con `presenze_2025`.** Dal 2025 la
rilevazione include gli alloggi privati in affitto non imprenditoriale: il
flag `(f)` sulle righe lo segnala. Il confronto fra i due anni produce una
crescita apparente nell'81% dei comuni.

**Mancano 3.368 comuni** sui 7.899 italiani. L'assenza indica un dato non
diffuso per riservatezza statistica, non zero presenze.

**Le superfici vengono da confini generalizzati**, semplificati: la somma delle
province dà 298.621 km² contro i circa 302.000 reali, l'1,1% in meno. L'errore
è uniforme e non altera le classifiche; incide sui valori assoluti di densità.

**La permanenza media è instabile sui comuni con pochi arrivi.** Alcuni comuni
hanno poche decine di arrivi e valori oltre le 40 notti.
