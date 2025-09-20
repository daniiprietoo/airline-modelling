"""
SQLAlchemy models for the de_flights database schema.
This module defines the data models that replicate the MySQL database structure.
"""

from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, Index
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()


class Airport(Base):
    """airports table."""
    __tablename__ = 'airports'
    
    iata_code = Column(Integer, primary_key=True)
    name = Column(String(45), nullable=False)
    city = Column(String(45), nullable=False)
    state = Column(String(45), nullable=False)
    country = Column(String(45), nullable=False)
    lat = Column(String(45), nullable=False)
    long = Column(String(45), nullable=False)
    timezone = Column(String(45), nullable=True)
    
    # Relationships
    flights_origin = relationship("FactFlight", foreign_keys="FactFlight.airport_origin", back_populates="origin_airport")
    flights_destination = relationship("FactFlight", foreign_keys="FactFlight.airport_destination", back_populates="destination_airport")


class Airline(Base):
    """airlines table."""
    __tablename__ = 'airlines'
    
    airline_id = Column(Integer, primary_key=True)
    name = Column(String(45), nullable=False)
    
    flights = relationship("FactFlight", back_populates="airline_ref")


class DateTime(Base):
    """datetime table."""
    __tablename__ = 'datetime'
    
    date_id = Column(Integer, primary_key=True)
    full_datetime = Column(String(45), nullable=False)
    day = Column(String(45), nullable=False)
    month = Column(String(45), nullable=False)
    year = Column(String(45), nullable=False)
    hour = Column(String(45), nullable=False)
    minute = Column(String(45), nullable=False)
    day_of_week = Column(Integer, nullable=True)
    is_holiday = Column(Boolean, nullable=True)
    quarter = Column(Integer, nullable=True)
    
    # Relationships
    flights = relationship("FactFlight", back_populates="scheduled_departure_ref")


class DelayReason(Base):
    """delay_reason table."""
    __tablename__ = 'delay_reason'
    
    reason_id = Column(Integer, primary_key=True)
    reason = Column(String(45), nullable=False)
    
    # Relationships
    flights = relationship("FactFlight", back_populates="delay_reason_ref")


class FactFlight(Base):
    """fact_flights table."""
    __tablename__ = 'fact_flights'
    
    flight_id = Column(Integer, primary_key=True)
    airport_origin = Column(Integer, ForeignKey('airports.iata_code', ondelete='CASCADE', onupdate='CASCADE'), nullable=False)
    airport_destination = Column(Integer, ForeignKey('airports.iata_code', ondelete='CASCADE', onupdate='CASCADE'), nullable=False)
    scheduled_departure = Column(Integer, ForeignKey('datetime.date_id', ondelete='CASCADE', onupdate='CASCADE'), nullable=False)
    aircraft = Column(String(45), nullable=False)
    airline = Column(Integer, ForeignKey('airlines.airline_id', ondelete='CASCADE', onupdate='CASCADE'), nullable=False)
    delay_reason = Column(Integer, ForeignKey('delay_reason.reason_id', ondelete='CASCADE', onupdate='CASCADE'), nullable=True)
    departure_delay = Column(Float, nullable=True)
    arrival_delay = Column(Float, nullable=True)
    cancelled = Column(Boolean, nullable=False)
    
    # Relationships
    origin_airport = relationship("Airport", foreign_keys=[airport_origin], back_populates="flights_origin")
    destination_airport = relationship("Airport", foreign_keys=[airport_destination], back_populates="flights_destination")
    scheduled_departure_ref = relationship("DateTime", back_populates="flights")
    airline_ref = relationship("Airline", back_populates="flights")
    delay_reason_ref = relationship("DelayReason", back_populates="flights")
    
    # Indexes
    __table_args__ = (
        Index('airport_origin_idx', 'airport_origin'),
        Index('airport_dest_idx', 'airport_destination'),
        Index('schedules_dep_fk_idx', 'scheduled_departure'),
        Index('delay_reason_fk_idx', 'delay_reason'),
        Index('airline_fk_idx', 'airline'),
    )


# easy imports
__all__ = ['Base', 'Airport', 'Airline', 'DateTime', 'DelayReason', 'FactFlight']
