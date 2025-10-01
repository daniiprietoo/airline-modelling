from sqlalchemy import (
    Column,
    Engine,
    Integer,
    String,
    Float,
    Boolean,
    ForeignKey,
    Index,
    DateTime as SQLDateTime,
    UniqueConstraint,
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()


class Airport(Base):
    """airports table."""

    __tablename__ = "airports"

    airport_id = Column(Integer, primary_key=True, autoincrement=True)
    iata_code = Column(String(3), nullable=False, unique=True)
    name = Column(String(255), nullable=False)
    city = Column(String(255), nullable=False)
    state = Column(String(255), nullable=False)
    country = Column(String(255), nullable=False)
    latitude = Column(Float, nullable=False)  # Changed to nullable for data loading
    longitude = Column(Float, nullable=False)  # Changed to nullable for data loading

    # Relationships
    flights_origin = relationship(
        "FactFlight",
        foreign_keys="FactFlight.airport_origin_id",
        back_populates="origin_airport",
    )
    flights_destination = relationship(
        "FactFlight",
        foreign_keys="FactFlight.airport_destination_id",
        back_populates="destination_airport",
    )


class Airline(Base):
    """airlines table."""

    __tablename__ = "airlines"

    airline_id = Column(Integer, primary_key=True, autoincrement=True)
    iata_code = Column(String(2), nullable=False, unique=True)
    name = Column(String(255), nullable=False)

    flights = relationship("FactFlight", back_populates="airline_ref")


class Date(Base):
    """date table."""

    __tablename__ = "date"

    date_id = Column(Integer, primary_key=True, autoincrement=True)
    full_date = Column(SQLDateTime, nullable=False)
    day = Column(Integer, nullable=False)
    month = Column(Integer, nullable=False)
    year = Column(Integer, nullable=False)
    day_of_week = Column(Integer, nullable=True)
    is_holiday = Column(Boolean, nullable=False, default=False)
    is_weekend = Column(Boolean, nullable=False, default=False)
    quarter = Column(Integer, nullable=True)

    # Relationships
    flights_departure_date = relationship(
        "FactFlight",
        foreign_keys="FactFlight.scheduled_departure_date_id",
        back_populates="scheduled_departure_date_ref",
    )
    flights_arrival_date = relationship(
        "FactFlight",
        foreign_keys="FactFlight.scheduled_arrival_date_id",
        back_populates="scheduled_arrival_date_ref",
    )


class Hour(Base):
    """hour table."""

    __tablename__ = "hour"

    hour_id = Column(Integer, primary_key=True, autoincrement=True)
    hour = Column(Integer, nullable=False)  # 24 hour format
    minute = Column(Integer, nullable=False)

    # Relationships
    flights_departure_hour = relationship(
        "FactFlight",
        foreign_keys="FactFlight.scheduled_departure_hour_id",
        back_populates="scheduled_departure_hour_ref",
    )
    flights_arrival_hour = relationship(
        "FactFlight",
        foreign_keys="FactFlight.scheduled_arrival_hour_id",
        back_populates="scheduled_arrival_hour_ref",
    )


class FactFlight(Base):
    """fact_flights table."""

    __tablename__ = "fact_flights"

    flight_id = Column(Integer, primary_key=True, autoincrement=True)
    flight_number = Column(Integer, nullable=False)

    # Foreign Keys - Updated to reference correct primary keys
    airline_id = Column(
        Integer,  # Changed to Integer to reference airlines.airline_id
        ForeignKey("airlines.airline_id", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    airport_origin_id = Column(
        Integer,
        ForeignKey("airports.airport_id", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    airport_destination_id = Column(
        Integer,
        ForeignKey("airports.airport_id", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    scheduled_departure_date_id = Column(
        Integer,
        ForeignKey("date.date_id", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    scheduled_departure_hour_id = Column(
        Integer,
        ForeignKey("hour.hour_id", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    scheduled_arrival_date_id = Column(
        Integer,
        ForeignKey("date.date_id", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=True,
    )
    scheduled_arrival_hour_id = Column(
        Integer,
        ForeignKey("hour.hour_id", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=True,
    )

    departure_delay = Column(Integer, nullable=True, default=0)
    arrival_delay = Column(Integer, nullable=True, default=0)

    # Different types of delays
    air_system_delay = Column(Integer, nullable=True, default=0)
    security_delay = Column(Integer, nullable=True, default=0)
    airline_delay = Column(Integer, nullable=True, default=0)
    late_aircraft_delay = Column(Integer, nullable=True, default=0)
    weather_delay = Column(Integer, nullable=True, default=0)

    # Additional flight details
    air_time = Column(Integer, nullable=True)
    distance = Column(Integer, nullable=True)

    # Boolean fields
    cancelled = Column(Boolean, nullable=False, default=False)
    diverted = Column(Boolean, nullable=False, default=False)
    cancellation_reason = Column(String(1), nullable=True)

    # Relationships - Updated to match foreign keys
    origin_airport = relationship(
        "Airport", foreign_keys=[airport_origin_id], back_populates="flights_origin"
    )
    destination_airport = relationship(
        "Airport",
        foreign_keys=[airport_destination_id],
        back_populates="flights_destination",
    )
    airline_ref = relationship(
        "Airline", foreign_keys=[airline_id], back_populates="flights"
    )
    scheduled_departure_date_ref = relationship(
        "Date",
        foreign_keys=[scheduled_departure_date_id],
        back_populates="flights_departure_date",
    )
    scheduled_departure_hour_ref = relationship(
        "Hour",
        foreign_keys=[scheduled_departure_hour_id],
        back_populates="flights_departure_hour",
    )
    scheduled_arrival_date_ref = relationship(
        "Date",
        foreign_keys=[scheduled_arrival_date_id],
        back_populates="flights_arrival_date",
    )
    scheduled_arrival_hour_ref = relationship(
        "Hour",
        foreign_keys=[scheduled_arrival_hour_id],
        back_populates="flights_arrival_hour",
    )

    # Indexes - Fixed column names
    __table_args__ = (
        Index("airport_origin_idx", "airport_origin_id"),
        Index("airport_dest_idx", "airport_destination_id"),
        Index("scheduled_dep_date_idx", "scheduled_departure_date_id"),
        Index("scheduled_dep_hour_idx", "scheduled_departure_hour_id"),
        Index("airline_idx", "airline_id"),
        Index("aircraft_idx", "aircraft_id"),
        Index("flight_date_idx", "scheduled_departure_date_id", "flight_number"),
        # Ensure uniqueness of flights
        UniqueConstraint(
            "airline_id",
            "flight_number",
            "scheduled_departure_date_id",
            "scheduled_departure_hour_id",
            name="uq_flight_instance",
        ),
    )


def create_tables(engine: Engine):
    # Drop the tables if they exist
    Base.metadata.drop_all(engine)
    # Create the tables
    Base.metadata.create_all(engine)
