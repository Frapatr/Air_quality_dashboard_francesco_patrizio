import os
import json
from flask import Flask, jsonify, abort
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

# --- Logica di Business
def calculate_weighted_average(data_points):
    """
    Calcola la media ponderata degli ultimi 7 giorni disponibili.
    Esclude giorni con sample_size = 0.
    """
    total_sum = 0
    total_weight = 0
    
    # Filtro i giorni che hanno sample_size > 0
    valid_days_data = [d for d in data_points if d.get('sample_size', 0) > 0]
    
    # Prendo al massimo i primi 7 giorni validi
    data_to_process = valid_days_data[:7]

    if not data_to_process:
        # Edge case: non ci sono dati validi
        return None

    for day in data_to_process:
        average = day.get('average', 0)
        sample_size = day.get('sample_size', 0)
        
        total_sum += average * sample_size
        total_weight += sample_size

    if total_weight == 0:
        return None

    # Arrotondo a 2 cifre decimali per un output pulito
    return round(total_sum / total_weight, 2)

# --- Endpoint API (Versione MOCK ) ---

@app.route('/api/stations')
def get_stations():
    """
    Serve la lista di stazioni dal file JSON locale.
    """
    try:
        file_path = os.path.join(DATA_DIR, 'stations.json')
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return jsonify(data)
    except FileNotFoundError:
        print("!!! ERRORE: 'stations.json' non trovato nella cartella 'data' !!!")
        abort(500, description="Dati mock 'stations.json' non trovati.")
    except Exception as e:
        abort(500, description=f"Errore nel caricare 'stations.json': {e}")


@app.route('/api/stations/<string:station_id>')
def get_station_detail(station_id):
    """
    Serve i dettagli di una stazione specifica leggendo il file
    corrispondente all'ID e applicando la logica della media.
    """
    try:
        # Costruisce il nome del file in modo dinamico!
        # Esempio: "data/0fbd1040-ccc7-....json"
        
        # Pulizia di sicurezza
        if '..' in station_id or '/' in station_id or '\\' in station_id:
             abort(400, description="ID stazione non valido.")
             
        file_path = os.path.join(DATA_DIR, f"{station_id}.json")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # --- INIEZIONE LOGICA DI BUSINESS ---
        # Applico la logica ai dati REALI
        
        if 'metrics' in data and isinstance(data['metrics'], list):
            for metric_object in data['metrics']:
                if 'data_points' in metric_object and isinstance(metric_object['data_points'], list):
                    daily_data = metric_object['data_points']
                    weighted_avg = calculate_weighted_average(daily_data)
                    metric_object['weighted_average_last_7d'] = weighted_avg
        
        return jsonify(data)
        
    except FileNotFoundError:
        print(f"!!! ERRORE: File '{station_id}.json' non trovato nella cartella 'data' !!!")
        abort(404, description=f"Dati mock per la stazione ID '{station_id}' non trovati. Assicurati di aver salvato il file '{station_id}.json' nella cartella 'data'.")
    except Exception as e:
        abort(500, description=f"Errore nel processare '{station_id}.json': {e}")


if __name__ == '__main__':
    app.run(debug=True, port=5000)