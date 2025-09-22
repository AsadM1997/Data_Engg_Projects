import os, sys, requests, pandas as pd, datetime as dt
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()
API_KEY=os.getenv("OWN_KEY")
LAT, LON = 28.6139, 77.2090
OUT_FILE= Path("weather_daily.csv")
UNITS="metric"

def extract(api_key:str,lat:float,lon:float,units:str="metric"):
    url=(
        "https://api.openweathermap.org/data/2.5/weather"
        f"?lat={lat}&lon={lon}&units={units}&appid={api_key}"
    )
    resp=requests.get(url,timeout=10)
    resp.raise_for_status()
    return resp.json()

def transfrom(raw:dict) ->pd.DataFrame:
   ts = dt.datetime.utcfromtimestamp(raw["dt"])
   row={
        "date_utc":  ts.strftime("%y-%m-%d"),
        "city":         raw["name"],
        "lat":           raw["crood"]["lat"],
        "lon":          raw["crood"]["lon"],
        "temp_c":    raw["main"]["temp"],
        "humidity_%": raw["main"]["humidity"],
        "pressure_hpa": raw["main"]["pressure"],
        "weather" :  raw["weather"][0]["main"],
        "wind_mps": raw["wind"]["speed"], 
    }
   return pd.DataFrame([row])