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

    iata_code = Column(String(3), primary_key=True)
    name = Column(String(255), nullable=False)
    city = Column(String(255), nullable=False)
    state = Column(String(255), nullable=False)
    country = Column(String(255), nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)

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

    iata_code = Column(String(2), primary_key=True)
    name = Column(String(255), nullable=False)

    flights = relationship("FactFlight", back_populates="airline_ref")


class Aircraft(Base):
    """aircraft table."""

    __tablename__ = "aircraft"

    aircraft_id = Column(Integer, primary_key=True, autoincrement=True)
    tail_number = Column(String(45), nullable=False, unique=True)

    # Relationships
    flights = relationship("FactFlight", back_populates="aircraft_ref")


class DateTime(Base):
    """datetime table."""

    __tablename__ = "datetime"

    date_id = Column(Integer, primary_key=True)
    full_datetime = Column(SQLDateTime, nullable=False)
    day = Column(Integer, nullable=False)
    month = Column(Integer, nullable=False)
    year = Column(Integer, nullable=False)
    day_of_week = Column(Integer, nullable=True)
    is_holiday = Column(Boolean, nullable=False, default=False)
    is_weekend = Column(Boolean, nullable=False, default=False)
    quarter = Column(Integer, nullable=True)

    # Relationships
    flights = relationship("FactFlight", back_populates="scheduled_departure_ref")


class FactFlight(Base):
    """fact_flights table."""

    __tablename__ = "fact_flights"

    flight_id = Column(Integer, primary_key=True, autoincrement=True)
    flight_number = Column(Integer, nullable=False)

    # Foreign Keys
    airline_id = Column(
        String(2),
        ForeignKey("airlines.iata_code", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    airport_origin_id = Column(
        String(3),
        ForeignKey("airports.iata_code", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    airport_destination_id = Column(
        String(3),
        ForeignKey("airports.iata_code", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    tail_number = Column(
        String(45),
        ForeignKey("aircraft.tail_number", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )
    scheduled_departure_id = Column(
        Integer,
        ForeignKey("datetime.date_id", ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
    )

    departure_delay = Column(Integer, nullable=True, default=0)
    arrival_delay = Column(Integer, nullable=True, default=0)

    # Different types of delays
    air_system_delay = Column(Integer, nullable=True, default=0)
    security_delay = Column(Integer, nullable=True, default=0)
    airline_delay = Column(Integer, nullable=True, default=0)
    late_aircraft_delay = Column(Integer, nullable=True, default=0)
    weather_delay = Column(Integer, nullable=True, default=0)

    distance = Column(Integer, nullable=True)
    air_time = Column(Integer, nullable=True)

    # Boolean fields
    cancelled = Column(Boolean, nullable=False, default=False)
    diverted = Column(Boolean, nullable=False, default=False)
    cancellation_reason = Column(String(1), nullable=True)

    # Relationships
    origin_airport = relationship(
        "Airport", foreign_keys=[airport_origin_id], back_populates="flights_origin"
    )
    destination_airport = relationship(
        "Airport",
        foreign_keys=[airport_destination_id],
        back_populates="flights_destination",
    )
    aircraft_ref = relationship("Aircraft", back_populates="flights")
    airline_ref = relationship("Airline", back_populates="flights")
    scheduled_departure_ref = relationship("DateTime", back_populates="flights")

    # Indexes
    __table_args__ = (
        Index("airport_origin_idx", "airport_origin_id"),
        Index("airport_dest_idx", "airport_destination_id"),
        Index("scheduled_dep_idx", "scheduled_departure_id"),
        Index("airline_idx", "airline_id"),
        Index("flight_date_idx", "scheduled_departure_id", "flight_number"),
        # Ensure uniqueness of flights
        UniqueConstraint(
            "airline_id",
            "flight_number",
            "scheduled_departure_id",
            name="uq_flight_instance",
        ),
    )


def create_tables(engine: Engine):
    # Drop the tables if they exist
    Base.metadata.drop_all(engine)
    # Create the tables
    Base.metadata.create_all(engine)
