"""
Script per generare dataset fake di utenti e accessi
- 1000 utenti con dati anagrafici e geografici
- 10 file hits con accessi casuali (almeno 100 righe ciascuno)
"""

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

# Installa Faker se necessario: pip install faker
try:
    from faker import Faker
except ImportError:
    print("Installazione Faker in corso...")
    import subprocess
    subprocess.check_call(['pip', 'install', 'faker'])
    from faker import Faker

# Configurazione
NUM_UTENTI = 1000
NUM_FILE_HITS = 10
MIN_RIGHE_PER_FILE = 100
MAX_RIGHE_PER_FILE = 500  # Per variabilità

# Configurazione dati mancanti (per esercizi di data cleaning)
PROB_MISSING_EMAIL = 0.03      # 3% email mancanti
PROB_MISSING_CITY = 0.05       # 5% città mancanti
PROB_MISSING_COORDS = 0.04     # 4% coordinate mancanti
PROB_MISSING_IP = 0.02         # 2% IP mancanti
PROB_MISSING_GENDER = 0.03     # 3% gender mancanti
PROB_MISSING_HIT_DATE = 0.02   # 2% date accesso mancanti
PROB_MISSING_HIT_ID = 0.01     # 1% id utente mancanti negli hits

# Configurazione dati errati/inconsistenti
PROB_BAD_EMAIL = 0.02          # 2% email malformate
PROB_BAD_COORDS = 0.02         # 2% coordinate fuori Italia
PROB_INCONSISTENT_GENDER = 0.02 # 2% gender con valori inconsistenti

# Directory di output
OUTPUT_DIR = Path(__file__).parent

# Inizializzazione Faker con locale italiano
fake = Faker('it_IT')

# Città italiane con coordinate approssimative per varietà realistica
CITTA_ITALIANE = [
    ("Roma", 41.9028, 12.4964),
    ("Milano", 45.4642, 9.1900),
    ("Napoli", 40.8518, 14.2681),
    ("Torino", 45.0703, 7.6869),
    ("Palermo", 38.1157, 13.3615),
    ("Genova", 44.4056, 8.9463),
    ("Bologna", 44.4949, 11.3426),
    ("Firenze", 43.7696, 11.2558),
    ("Bari", 41.1171, 16.8719),
    ("Catania", 37.5079, 15.0830),
    ("Venezia", 45.4408, 12.3155),
    ("Verona", 45.4384, 10.9916),
    ("Messina", 38.1938, 15.5540),
    ("Padova", 45.4064, 11.8768),
    ("Trieste", 45.6495, 13.7768),
    ("Taranto", 40.4644, 17.2470),
    ("Brescia", 45.5416, 10.2118),
    ("Parma", 44.8015, 10.3279),
    ("Reggio Calabria", 38.1113, 15.6473),
    ("Modena", 44.6471, 10.9252),
    ("Reggio Emilia", 44.6989, 10.6297),
    ("Perugia", 43.1107, 12.3908),
    ("Ravenna", 44.4184, 12.2035),
    ("Livorno", 43.5485, 10.3106),
    ("Cagliari", 39.2238, 9.1217),
    ("Foggia", 41.4621, 15.5444),
    ("Rimini", 44.0678, 12.5695),
    ("Salerno", 40.6824, 14.7681),
    ("Ferrara", 44.8381, 11.6198),
    ("Sassari", 40.7259, 8.5556),
    ("Latina", 41.4676, 12.9037),
    ("Monza", 45.5845, 9.2744),
    ("Siracusa", 37.0755, 15.2866),
    ("Pescara", 42.4618, 14.2161),
    ("Bergamo", 45.6983, 9.6773),
    ("Forlì", 44.2227, 12.0407),
    ("Trento", 46.0748, 11.1217),
    ("Vicenza", 45.5455, 11.5354),
    ("Terni", 42.5636, 12.6426),
    ("Bolzano", 46.4983, 11.3548),
    ("Novara", 45.4469, 8.6221),
    ("Piacenza", 45.0526, 9.6930),
    ("Ancona", 43.6158, 13.5189),
    ("Andria", 41.2316, 16.2948),
    ("Arezzo", 43.4633, 11.8796),
    ("Udine", 46.0711, 13.2346),
    ("Cesena", 44.1391, 12.2464),
    ("Lecce", 40.3516, 18.1750),
    ("Pesaro", 43.9096, 12.9131),
    ("Cosenza", 39.3088, 16.2513),
    ("Catanzaro", 38.9098, 16.5877),
    ("Rende", 39.3316, 16.1800),
]


def maybe_missing(value, probability):
    """Restituisce il valore o stringa vuota con una certa probabilità"""
    return '' if random.random() < probability else value


def genera_utenti(num_utenti: int) -> list[dict]:
    """Genera una lista di utenti fake con dati italiani, dati mancanti e dati errati"""
    utenti = []
    stats_missing = {'email': 0, 'city': 0, 'coords': 0, 'ip': 0, 'gender': 0}
    stats_errors = {'bad_email': 0, 'bad_coords': 0, 'bad_gender': 0}

    # Valori gender inconsistenti per simulare dati sporchi
    gender_inconsistenti = ['m', 'f', 'Male', 'Female', 'MASCHIO', 'FEMMINA', 'Ma', 'Fe', '1', '0', 'male', 'female']

    for i in range(1, num_utenti + 1):
        # Scegliamo una città italiana casuale
        citta, lat_base, lng_base = random.choice(CITTA_ITALIANE)

        # Aggiungiamo una piccola variazione alle coordinate per realismo
        lat = round(lat_base + random.uniform(-0.05, 0.05), 6)
        lng = round(lng_base + random.uniform(-0.05, 0.05), 6)

        # Generiamo nome e cognome italiani
        first_name = fake.first_name()
        last_name = fake.last_name()

        # Email con possibili errori/variazioni
        email = f"{first_name.lower()}.{last_name.lower()}{random.randint(1,99)}@{fake.free_email_domain()}"

        # Introduciamo email malformate
        if random.random() < PROB_BAD_EMAIL:
            bad_email_types = [
                email.replace('@', ''),           # senza @
                email.replace('.', ''),           # senza punto nel dominio
                f"@{fake.free_email_domain()}",   # senza nome utente
                first_name.lower(),               # solo nome
                f"{first_name}@",                 # senza dominio
            ]
            email = random.choice(bad_email_types)
            stats_errors['bad_email'] += 1

        # Gender con possibili valori inconsistenti
        gender = random.choice(['M', 'F'])
        if random.random() < PROB_INCONSISTENT_GENDER:
            gender = random.choice(gender_inconsistenti)
            stats_errors['bad_gender'] += 1

        # Coordinate fuori dall'Italia (errate)
        if random.random() < PROB_BAD_COORDS:
            # Coordinate completamente sbagliate
            lat = round(random.uniform(-90, 90), 6)
            lng = round(random.uniform(-180, 180), 6)
            stats_errors['bad_coords'] += 1

        # Introduciamo dati mancanti casualmente
        email_final = maybe_missing(email, PROB_MISSING_EMAIL)
        city_final = maybe_missing(citta, PROB_MISSING_CITY)
        gender_final = maybe_missing(gender, PROB_MISSING_GENDER)
        ip_final = maybe_missing(fake.ipv4(), PROB_MISSING_IP)

        # Coordinate mancanti insieme (se manca una, mancano entrambe)
        if random.random() < PROB_MISSING_COORDS:
            lat_final = ''
            lng_final = ''
            stats_missing['coords'] += 1
        else:
            lat_final = lat
            lng_final = lng

        # Tracciamo statistiche
        if email_final == '': stats_missing['email'] += 1
        if city_final == '': stats_missing['city'] += 1
        if gender_final == '': stats_missing['gender'] += 1
        if ip_final == '': stats_missing['ip'] += 1

        utente = {
            'id': i,
            'first_name': first_name,
            'last_name': last_name,
            'email': email_final,
            'gender': gender_final,
            'ip_address': ip_final,
            'city': city_final,
            'lat': lat_final,
            'lng': lng_final,
            'country': 'IT'
        }
        utenti.append(utente)

        if i % 100 == 0:
            print(f"  Generati {i}/{num_utenti} utenti...")

    # Stampa statistiche
    print(f"\n  Dati MANCANTI introdotti:")
    for campo, count in stats_missing.items():
        print(f"    - {campo}: {count} ({count/num_utenti*100:.1f}%)")

    print(f"\n  Dati ERRATI introdotti:")
    for campo, count in stats_errors.items():
        print(f"    - {campo}: {count} ({count/num_utenti*100:.1f}%)")

    return utenti


def genera_hits(utenti: list[dict], num_file: int, min_righe: int, max_righe: int) -> list[list[dict]]:
    """Genera liste di accessi per ogni file hits con dati mancanti, errati e duplicati"""

    # Range di date: ultimi 5 anni
    data_fine = datetime.now()
    data_inizio = data_fine - timedelta(days=5*365)

    tutti_hits = []
    ids_utenti = [u['id'] for u in utenti]
    max_id = max(ids_utenti)

    # Statistiche
    stats = {
        'missing_date': 0,
        'missing_id': 0,
        'invalid_id': 0,
        'bad_date': 0,
        'duplicati': 0
    }

    # Formati data errati per simulare dati sporchi
    bad_date_formats = [
        '%d/%m/%Y',           # 27/02/2026
        '%d-%m-%Y',           # 27-02-2026
        '%Y/%m/%d',           # 2026/02/27
        '%d %b %Y',           # 27 Feb 2026
        '%B %d, %Y',          # February 27, 2026
    ]

    for file_num in range(1, num_file + 1):
        num_righe = random.randint(min_righe, max_righe)
        hits_file = []

        for _ in range(num_righe):
            # Data casuale nel range
            giorni_random = random.randint(0, (data_fine - data_inizio).days)
            ore_random = random.randint(0, 23)
            minuti_random = random.randint(0, 59)
            secondi_random = random.randint(0, 59)

            data_accesso = data_inizio + timedelta(
                days=giorni_random,
                hours=ore_random,
                minutes=minuti_random,
                seconds=secondi_random
            )

            # ID utente
            user_id = random.choice(ids_utenti)

            # 3% ID che non esistono nella tabella utenti
            if random.random() < 0.03:
                user_id = random.randint(max_id + 1, max_id + 500)  # ID inesistenti
                stats['invalid_id'] += 1
            # 1% ID mancanti
            elif random.random() < PROB_MISSING_HIT_ID:
                user_id = ''
                stats['missing_id'] += 1

            # Data accesso
            data_str = data_accesso.strftime('%Y-%m-%d %H:%M:%S')  # Formato MySQL corretto

            # 4% date in formato sbagliato
            if random.random() < 0.04:
                formato_sbagliato = random.choice(bad_date_formats)
                data_str = data_accesso.strftime(formato_sbagliato)
                stats['bad_date'] += 1
            # 2% date mancanti
            elif random.random() < PROB_MISSING_HIT_DATE:
                data_str = ''
                stats['missing_date'] += 1

            hit = {
                'id': user_id,
                'accesso': data_str
            }
            hits_file.append(hit)

        # Aggiungiamo alcuni duplicati (3-8% delle righe)
        num_duplicati = random.randint(int(num_righe * 0.03), int(num_righe * 0.08))
        for _ in range(num_duplicati):
            riga_da_duplicare = random.choice(hits_file)
            hits_file.append(riga_da_duplicare.copy())
        stats['duplicati'] += num_duplicati

        # NON ordiniamo per mantenere il disordine (più realistico per dati sporchi)
        # Mescoliamo casualmente
        random.shuffle(hits_file)
        tutti_hits.append(hits_file)

        print(f"  Generato file hits.{file_num:02d}.csv con {len(hits_file)} righe ({num_duplicati} duplicati)")

    print(f"\n  Problemi introdotti negli hits:")
    print(f"    - ID mancanti: {stats['missing_id']}")
    print(f"    - ID inesistenti: {stats['invalid_id']}")
    print(f"    - Date mancanti: {stats['missing_date']}")
    print(f"    - Date formato errato: {stats['bad_date']}")
    print(f"    - Righe duplicate: {stats['duplicati']}")

    return tutti_hits


def salva_utenti(utenti: list[dict], filepath: Path):
    """Salva gli utenti su file CSV"""
    fieldnames = ['id', 'first_name', 'last_name', 'email', 'gender',
                  'ip_address', 'city', 'lat', 'lng', 'country']

    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(utenti)

    print(f"Salvato: {filepath}")


def salva_hits(hits_list: list[list[dict]], output_dir: Path):
    """Salva i file hits su CSV"""
    fieldnames = ['id', 'accesso']

    for i, hits in enumerate(hits_list, start=1):
        filepath = output_dir / f"hits.{i:02d}.csv"

        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(hits)

        print(f"Salvato: {filepath}")


def main():
    print("=" * 50)
    print("GENERATORE DATASET FAKE - Utenti e Accessi")
    print("=" * 50)

    # Genera utenti
    print(f"\n[1/3] Generazione {NUM_UTENTI} utenti...")
    utenti = genera_utenti(NUM_UTENTI)

    # Genera hits
    print(f"\n[2/3] Generazione {NUM_FILE_HITS} file hits...")
    hits = genera_hits(utenti, NUM_FILE_HITS, MIN_RIGHE_PER_FILE, MAX_RIGHE_PER_FILE)

    # Salva tutto
    print(f"\n[3/3] Salvataggio file...")
    salva_utenti(utenti, OUTPUT_DIR / "users.csv")
    salva_hits(hits, OUTPUT_DIR)

    # Riepilogo
    totale_hits = sum(len(h) for h in hits)
    print("\n" + "=" * 50)
    print("RIEPILOGO")
    print("=" * 50)
    print(f"Utenti generati: {len(utenti)}")
    print(f"File hits generati: {NUM_FILE_HITS}")
    print(f"Totale accessi: {totale_hits}")
    print(f"Directory output: {OUTPUT_DIR}")
    print("=" * 50)


if __name__ == "__main__":
    main()
