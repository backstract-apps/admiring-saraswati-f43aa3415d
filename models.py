from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Operators(Base):
    __tablename__ = 'operators'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    contact_email = Column(String, primary_key=False )
    rating = Column(Float, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Trips(Base):
    __tablename__ = 'trips'
    id = Column(Integer, primary_key=True, autoincrement=True )
    operator_id = Column(Integer, primary_key=False )
    departure_city = Column(String, primary_key=False )
    arrival_city = Column(String, primary_key=False )
    departure_time_dt = Column(DateTime, primary_key=False )
    base_price = Column(Float, primary_key=False )


class Bookings(Base):
    __tablename__ = 'bookings'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    trip_id = Column(Integer, primary_key=False )
    booking_reference = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    total_fare = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Passengers(Base):
    __tablename__ = 'passengers'
    id = Column(Integer, primary_key=True, autoincrement=True )
    booking_id = Column(Integer, primary_key=False )
    seat_number = Column(String, primary_key=False )
    name = Column(String, primary_key=False )
    age = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


