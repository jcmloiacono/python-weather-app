# Python Weather App

[English](#english) | [Italiano](#italiano)

## English

A desktop weather application built with Python and Tkinter, developed from an earlier learning exercise. It searches for a city using the [OpenWeather geocoding API](https://openweathermap.org/api/geocoding-api) and displays its current temperature and weather description using the [current weather API](https://openweathermap.org/api/current). The interface is in Spanish.

The first matching location is shown along with its state and country when available. To make a search more precise, enter a city and country code, for example `Rome,IT`.

### Getting started

You need Python 3, Tkinter, internet access and an OpenWeatherMap API key with access to the relevant endpoints. Never commit your API key to a repository.

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export OPENWEATHER_API_KEY="your_api_key"
python app_tiempo.py
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1` and set the key with `$env:OPENWEATHER_API_KEY = "your_api_key"` before running the application. The program reads the environment variable directly; it does not automatically load a `.env` file.

The application performs requests in a background thread to keep the interface responsive and shows a message if the location is not found or the request fails.

### Project structure

- `app_tiempo.py`: Tkinter interface and background request handling.
- `weather_api.py`: geocoding, weather requests and error handling.
- `requirements.txt`: Python dependency.

This project was separated from [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas). API responses and the interface were checked using simulated data; a live request with a personal API key has not been verified.

## Italiano

Un'applicazione desktop meteo realizzata con Python e Tkinter, sviluppata a partire da un precedente esercizio. Cerca una città tramite l'[API di geocodifica di OpenWeather](https://openweathermap.org/api/geocoding-api) e mostra temperatura e condizioni attuali tramite l'[API meteo corrente](https://openweathermap.org/api/current). L'interfaccia è in spagnolo.

Viene mostrato il primo risultato trovato, con regione e paese quando disponibili. Per una ricerca più precisa, inserire città e codice del paese, ad esempio `Rome,IT`.

### Avvio

Sono necessari Python 3, Tkinter, una connessione internet e una chiave API OpenWeatherMap abilitata per gli endpoint utilizzati. Non pubblicare mai la chiave API in un repository.

Su macOS o Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export OPENWEATHER_API_KEY="your_api_key"
python app_tiempo.py
```

Su Windows PowerShell, attivare l'ambiente con `.venv\Scripts\Activate.ps1` e impostare la chiave con `$env:OPENWEATHER_API_KEY = "your_api_key"` prima di avviare l'applicazione. Il programma legge direttamente la variabile d'ambiente e non carica automaticamente un file `.env`.

Le richieste vengono eseguite in un thread separato per mantenere l'interfaccia reattiva. In caso di città non trovata o errore della richiesta viene visualizzato un messaggio.

### Struttura del progetto

- `app_tiempo.py`: interfaccia Tkinter e gestione delle richieste in background.
- `weather_api.py`: geocodifica, richieste meteo e gestione degli errori.
- `requirements.txt`: dipendenza Python.

Questo progetto è stato separato da [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas). Le risposte API e l'interfaccia sono state verificate con dati simulati; non è stata verificata una richiesta reale con una chiave API personale.
