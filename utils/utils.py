import os
from dotenv import load_dotenv
import pandas as pd
from typing import Tuple

load_dotenv()

def get_db_url():
    return f"mysql+mysqlconnector://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"

def get_clean_data() -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    flights_path = os.path.join(os.path.dirname(__file__), "..", "flights.csv")
    airports_path = os.path.join(os.path.dirname(__file__), "..", "airports.csv")
    airlines_path = os.path.join(os.path.dirname(__file__), "..", "airlines.csv")

    if not os.path.exists(flights_path):
        raise FileNotFoundError(f"Please provide a valid flights CSV file at folder data")
    
    if not os.path.exists(airports_path):
        raise FileNotFoundError(f"Please provide a valid airports CSV file at folder data")
    
    if not os.path.exists(airlines_path):
        raise FileNotFoundError(f"Please provide a valid airlines CSV file at folder data")

    flights = pd.read_csv(flights_path, low_memory=False, dtype={'SCHEDULED_DEPARTURE': str, 'DEPARTURE_TIME': str, 'SCHEDULED_ARRIVAL': str, 'ARRIVAL_TIME': str})
    airports = pd.read_csv(airports_path)
    airlines = pd.read_csv(airlines_path)

    # TODO: clean the data

    return flights, airports, airlines
