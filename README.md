# GenCodFis 🧾🐍

GenCodFis è un applicativo sviluppato in Python che consente di generare il Codice Fiscale italiano a partire dai dati anagrafici inseriti dall’utente, seguendo le regole ufficiali di composizione previste dalla normativa italiana.

Il progetto ha scopo didattico ed è pensato per esercitarsi con funzioni, manipolazione di stringhe, strutture dati, input/output da terminale e lettura di file JSON.

## 🚀 Funzionalità

- Generazione del codice fiscale a partire da:
  - Nome
  - Cognome
  - Data di nascita
  - Sesso
  - Comune di nascita
- Gestione corretta di vocali, consonanti e caratteri di riempimento (`X`)
- Calcolo del giorno di nascita in base al sesso (+40 per il sesso femminile)
- Calcolo del carattere di controllo finale
- Lettura dei codici catastali dei comuni da file `comuni.json`

## 🛠️ Tecnologie utilizzate

- Python 3
- Modulo standard `json`

Non sono richieste librerie esterne.

## 📂 Struttura del progetto

GenCodFis/
│
├── GenCodFis.py
├── comuni.json
└── README.md


## ▶️ Esecuzione del programma

Clonare il repository:
```bash
git clone https://github.com/xPepp3z/GenCodFis.git
cd GenCodFis
python GenCodFis.py
