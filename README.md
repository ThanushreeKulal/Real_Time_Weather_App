# Real-Time Weather and News App

Two terminal programs in Python that fetch live data from public APIs.
- Main task: live weather in Mysuru
- Bonus task: top technology headlines from the US

## APIs and endpoints

**Open-Meteo (no API key)**
https://api.open-meteo.com/v1/forecast?latitude=12.2958&longitude=76.6394&current=temperature_2m,relative_humidity_2m,wind_speed_10m

**NewsAPI (API key required)**
https://newsapi.org/v2/top-headlines?country=us&category=technology&pageSize=5

## How to run

1. Install the libraries:
   ```
   python -m pip install requests python-dotenv
   ```
2. For the news app, copy `.env.example`, rename the copy to `.env`, and add your own NewsAPI key.
3. Run:
   ```
   python weather_app.py
   python news_app.py
   ```

## Files

- `weather_app.py`: weather API integration
- `news_app.py`: news API integration (bonus)
- `.env`: stores the API key (not uploaded to GitHub)
- `.env.example`: placeholder showing the format