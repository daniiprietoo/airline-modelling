import pandas as pd
from sqlalchemy import Engine
from sqlalchemy.orm import sessionmaker

from db.model import Airline, Airport, Date, FactFlight
from utils.utils import get_clean_data

def load_data(engine: Engine, batch_size=1000):
    flights, airports, airlines = get_clean_data()

    load_airports(engine, airports, batch_size)
    print("Airports loaded")
    load_airlines(engine, airlines, batch_size)
    print("Airlines loaded")
    load_flights(engine, flights, batch_size)


def load_flights(engine: Engine, flights: pd.DataFrame, batch_size=1000):
    Session = sessionmaker(bind=engine)
    session = Session()

    inserted = 0
    for _, row in flights.iterrows():
        if pd.isna(row.get("FLIGHT_NUMBER")) or pd.isna(row.get("AIRLINE_ID")):
            continue

        flight_number = row["FLIGHT_NUMBER"]
        airline_id = (
            session.query(Airline).filter_by(iata_code=row["AIRLINE_ID"]).first()
        )
        scheduled_departure = row["SCHEDULED_DEPARTURE"]
        date_id = int(scheduled_departure[:8])  # Assuming YYYYMMDD format

        flight = (
            session.query(FactFlight)
            .filter_by(
                flight_number=flight_number,
                airline_id=airline_id,
                scheduled_departure=date_id,
            )
            .first()
        )

        if flight is None:
            flight = FactFlight(
                flight_number=flight_number,
                airline_id=airline_id,
                airport_origin=row["ORIGIN_AIRPORT"],
                airport_destination=row["DESTINATION_AIRPORT"],
                scheduled_departure=date_id,
                departure_time=row["DEPARTURE_TIME"],
                arrival_time=row["ARRIVAL_TIME"],
                delay_minutes=row["DEPARTURE_DELAY"],
            )
            session.add(flight)
            inserted += 1

        if inserted >= batch_size:
            session.commit()
            inserted = 0

    session.commit()
    session.close()


def load_airlines(engine: Engine, airlines: pd.DataFrame, batch_size=1000):
    Session = sessionmaker(bind=engine)
    session = Session()

    inserted = 0
    for _, row in airlines.iterrows():
        if pd.isna(row.get("AIRLINE_ID")):
            continue

        iata_code = row["IATA_CODE"]
        airline = session.get(Airline, iata_code)
        if airline is None:
            airline = Airline(iata_code=iata_code, name=row["AIRLINE"])
            session.add(airline)
            inserted += 1

        if inserted >= batch_size:
            session.commit()
            inserted = 0

    session.commit()
    session.close()


def load_airports(engine: Engine, airports: pd.DataFrame, batch_size=1000):
    Session = sessionmaker(bind=engine)
    session = Session()

    inserted = 0
    for _, row in airports.iterrows():
        if pd.isna(row.get("IATA_CODE")):
            continue

        iata_code = row["IATA_CODE"]
        airport = session.get(Airport, iata_code)
        if airport is None:
            airport = Airport(
                iata_code=iata_code,
                name=row["AIRPORT"],
                city=row["CITY"],
                state=row["STATE"],
                country=row["COUNTRY"],
                latitude=row["LATITUDE"] if "LATITUDE" in row else None,
                longitude=row["LONGITUDE"] if "LONGITUDE" in row else None,
            )
            session.add(airport)
            inserted += 1

        if inserted >= batch_size:
            session.commit()
            inserted = 0

    session.commit()
    session.close()
