# Air Quality Dashboard (Flask + Nuxt)

Questa è una mini-app full-stack realizzata per un'esercitazione tecnica. L'applicazione elenca le stazioni di rilevamento della qualità dell'aria e permette di visualizzarne i dati di dettaglio, inclusa una media ponderata calcolata degli ultimi 7 giorni.

Il progetto è composto da:
* **Backend:** Un server API in Python (Flask) che serve i dati.
* **Frontend:** Un'applicazione client in Nuxt 3 (Vue 3) e Tailwind CSS.

---

## Tecnologie Utilizzate

* **Backend:** Python 3, Flask, Flask-CORS
* **Frontend:** Nuxt 3 (Vue 3), Tailwind CSS, Node.js

---

## Struttura del Progetto

Il progetto è organizzato in un "monorepo" con due cartelle principali:

air_quality_francesco_patrizio/ ├── .gitignore ├── README.md │ ├── backend/ │ ├── data/ │ │ ├── stations.json <-- Dati REALI scaricati │ │ └── <id_stazione>.json <-- Dati REALI scaricati │ ├── venv/ │ ├── app.py <-- Server "Smart Mock" │ └── requirements.txt │ └── frontend/ ├── pages/ │ ├── index.vue <-- Homepage │ └── [id].vue <-- Pagina Dettaglio Dinamica ├── app.vue <-- Layout principale ├── nuxt.config.ts <-- Configurazione Nuxt └── tailwind.config.js <-- Configurazione Tailwind


---

## Requisiti

* Python 3.10+
* Node.js 18+

---

##  Istruzioni per l'Avvio

Per eseguire l'applicazione, è necessario avviare **due** server (backend e frontend) in due terminali separati.

### 1. Avvio del Backend (Terminale 1)

Il backend è un server Flask che serve i dati e calcola la media.

```powershell
# 1. Naviga nella cartella del backend
cd backend

# 2. Attiva l'ambiente virtuale (venv)
.\venv\Scripts\activate

# 3. Installa le dipendenze
pip install -r requirements.txt

# 4. Avvia il server Flask
python app.py
Il server sarà in esecuzione su http://localhost:5000.

2. Avvio del Frontend (Terminale 2)
Il frontend è un'applicazione Nuxt che si connette al backend.

PowerShell

# 1. Naviga nella cartella del frontend
cd frontend

# 2. Installa le dipendenze (da fare solo la prima volta)
npm install

# 3. Avvia il server di sviluppo
npm run dev
Apri il tuo browser e visita http://localhost:3000 per vedere l'applicazione.

!! Nota Importante sull'Architettura: L'Uso di un "Smart Mock Server"
Durante lo sviluppo, è emerso un blocco di rete a livello di sistema operativo, probabilmente dovuto a un client di sicurezza aziendale (come Zscaler, Netskope, ecc.). Questo software intercetta e blocca le richieste di rete https:// provenienti da processi non-browser come python.exe, pur consentendo il normale traffico del browser.

Dopo un'analisi di rete approfondita (che ha escluso problemi di Firewall, Antivirus, venv o DNS), ho confermato che il blocco è a livello di client e non aggirabile con il codice.

La Soluzione Adottata
Per non rimanere bloccato e per potermi concentrare sul cuore del test (la logica di business e l'integrazione full-stack), ho adottato una strategia di "mocking intelligente":

Dati Reali: Ho usato il browser (che funzionava) per scaricare i payload JSON reali dall'API di api.zeroc.green e li ho salvati nella cartella backend/data/.

Server Smart Mock: Ho costruito il server Flask (app.py) in modo che legga questi file JSON locali in modo dinamico, in base all'ID richiesto dall'URL.

Questo approccio mi ha permesso di completare al 100% tutti i requisiti funzionali: l'app full-stack è funzionante, l'integrazione è corretta, e la logica della media ponderata è implementata e testata su un set di dati reali, dimostrando al contempo capacità di problem-solving di fronte a un blocco infrastrutturale.

Punti Chiave del Test
Calcolo Media Ponderata: La logica si trova nella funzione calculate_weighted_average in app.py. La funzione filtra correttamente i giorni con sample_size = 0 e calcola la media solo sui primi 7 giorni validi, usando la formula: somma(average * sample_size) / somma(sample_size).

Gestione Edge Case: La funzione gestisce il caso in cui i sample_size siano 0 (escludendoli) e il caso in cui non ci siano dati validi per il calcolo (restituendo None).

UI/UX: Il frontend è stato stilizzato con Tailwind CSS per un'interfaccia pulita, reattiva e moderna, con un tema di colori verde/azzurro (teal/cyan) per richiamare il tema "aria pulita".
