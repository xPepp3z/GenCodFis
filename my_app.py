import json
print("Ciao Calcola il tuo codice fiscale")

def surname(surname_input):
    surname_letter = list(surname_input.upper())
    vocal = ["A", "E", "I", "O", "U"]
    consonant = [elem for elem in surname_letter if elem not in vocal]
    vocal_words = [elem for elem in surname_letter if elem in vocal]
    surname = consonant + vocal_words
    while len(surname) < 3:
        surname.append("X")
    return "".join(surname)[:3]
    

def name(name_input):
    name_letter = list(name_input.upper())
    vocal = ["A", "E", "I", "O", "U"]
    consonant = [elem for elem in name_letter if elem not in vocal]
    vocal_words = [elem for elem in name_letter if elem in vocal]
    if len(consonant) >= 4:
        return consonant[0] + consonant[2] + consonant[3]
    else:
        name = consonant + vocal_words
        while len(name) < 3:
            name.append("X")
        return "".join(name)[:3]

def year(year_input):
    if len(year_input) != 4 or not year_input.isdigit():
        return None
    return year_input[-2:]
        

def month(month_input):
    month_list = {
        "01": "A", "02": "B", "03": "C", "04": "D", "05": "E", "06": "H",
        "07": "L", "08": "M", "09": "P", "10": "R", "11": "S", "12": "T"
    }
    return month_list.get(month_input, None)
    

def dayAndSex(input_sex, day_input):
    if not day_input.isdigit():
        return None
    day = int(day_input)
    if input_sex.strip().lower() == "maschio":
        return f"{day:02d}"
    elif input_sex.strip().lower() == "femmina":
        return f"{day + 40:02d}"
    else:
        return None

   
def cityCode(comune_input):
    comune_input = comune_input.strip().lower()
    with open("comuni.json", encoding="utf-8") as f:
        comuni = json.load(f)
        COMUNI = {}
        for c in comuni:
            nome_comune = c["nome"].strip().lower()
            codice_catastale = c["codiceCatastale"]
            COMUNI[nome_comune] = codice_catastale
    return COMUNI.get(comune_input, None)


def lastKey(cf15):
    # Valori per le posizioni DISPARI
    dispari = {
    '0': 1,  '1': 0,  '2': 5,  '3': 7,  '4': 9,
    '5': 13, '6': 15, '7': 17, '8': 19, '9': 21,
    'A': 1,  'B': 0,  'C': 5,  'D': 7,  'E': 9,
    'F': 13, 'G': 15, 'H': 17, 'I': 19, 'J': 21,
    'K': 2,  'L': 4,  'M': 18, 'N': 20, 'O': 11,
    'P': 3,  'Q': 6,  'R': 8,  'S': 12, 'T': 14,
    'U': 16, 'V': 10, 'W': 22, 'X': 25, 'Y': 24,
    'Z': 23
    }

# Valori per le posizioni PARI
    pari = {
    '0': 0,  '1': 1,  '2': 2,  '3': 3,  '4': 4,
    '5': 5,  '6': 6,  '7': 7,  '8': 8,  '9': 9,
    'A': 0,  'B': 1,  'C': 2,  'D': 3,  'E': 4,
    'F': 5,  'G': 6,  'H': 7,  'I': 8,  'J': 9,
    'K': 10, 'L': 11, 'M': 12, 'N': 13, 'O': 14,
    'P': 15, 'Q': 16, 'R': 17, 'S': 18, 'T': 19,
    'U': 20, 'V': 21, 'W': 22, 'X': 23, 'Y': 24,
    'Z': 25
    }

# Lettere finali (indice = modulo 26)
    lettere_finale = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    

    cf15 = cf15.upper()
    somma = 0

    for i, c in enumerate(cf15):
        if (i + 1) % 2 == 0:  # posizione PARI (attenzione: enumerate parte da 0)
            somma += pari[c]
        else:                  # posizione DISPARI
            somma += dispari[c]

    resto = somma % 26
    return lettere_finale[resto]



def CV():
    cognome = input("Inserisci il tuo cognome: ")
    nome_ = input("Inserisci il tuo nome: ")
    anno = input("Inserisci il tuo anno di nascita (per intero): ")
    mese = input("Inserisci il tuo mese di nascita (es. 06): ")
    giorno = input("Inserisci il giorno di nascita: ")
    sesso = input("Sei maschio o femmina? ")
    comune = input("Inserisci il comune di nascita: ")

    s = surname(cognome)
    n = name(nome_)
    y = year(anno)
    m = month(mese)
    ds = dayAndSex(sesso, giorno)
    cc = cityCode(comune)

    if None in (s, n, y, m, ds, cc):
        return

    cf = s + n + y + m + ds + cc
    cf += lastKey(cf)
    print(cf)



CV()

