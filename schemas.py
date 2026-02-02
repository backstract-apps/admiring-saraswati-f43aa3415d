from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Operators(BaseModel):
    name: Optional[str]=None
    contact_email: Optional[str]=None
    rating: Optional[float]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadOperators(BaseModel):
    name: Optional[str]=None
    contact_email: Optional[str]=None
    rating: Optional[float]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Trips(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    departure_city: Optional[str]=None
    arrival_city: Optional[str]=None
    departure_time_dt: Optional[Any]=None
    base_price: Optional[float]=None


class ReadTrips(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    departure_city: Optional[str]=None
    arrival_city: Optional[str]=None
    departure_time_dt: Optional[Any]=None
    base_price: Optional[float]=None
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    trip_id: Optional[Union[int, float]]=None
    booking_reference: Optional[str]=None
    status: Optional[str]=None
    total_fare: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadBookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    trip_id: Optional[Union[int, float]]=None
    booking_reference: Optional[str]=None
    status: Optional[str]=None
    total_fare: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Passengers(BaseModel):
    booking_id: Optional[Union[int, float]]=None
    seat_number: Optional[str]=None
    name: Optional[str]=None
    age: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadPassengers(BaseModel):
    booking_id: Optional[Union[int, float]]=None
    seat_number: Optional[str]=None
    name: Optional[str]=None
    age: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTrips(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    departure_city: Optional[str]=None
    arrival_city: Optional[str]=None
    departure_time_dt: Optional[str]=None
    base_price: Optional[Any]=None

    class Config:
        from_attributes = True



class PostPassengers(BaseModel):
    booking_id: Optional[Union[int, float]]=None
    seat_number: Optional[str]=None
    name: Optional[str]=None
    age: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPassengersId(BaseModel):
    id: Union[int, float] = Field(...)
    booking_id: Optional[Union[int, float]]=None
    seat_number: Optional[str]=None
    name: Optional[str]=None
    age: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    trip_id: Optional[Union[int, float]]=None
    booking_reference: Optional[str]=None
    status: Optional[str]=None
    total_fare: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    trip_id: Optional[Union[int, float]]=None
    booking_reference: Optional[str]=None
    status: Optional[str]=None
    total_fare: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOperators(BaseModel):
    name: Optional[str]=None
    contact_email: Optional[str]=None
    rating: Optional[Any]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOperatorsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    contact_email: Optional[str]=None
    rating: Optional[Any]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTripsId(BaseModel):
    id: Union[int, float] = Field(...)
    operator_id: Optional[Union[int, float]]=None
    departure_city: Optional[str]=None
    arrival_city: Optional[str]=None
    departure_time_dt: Optional[str]=None
    base_price: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteTripsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPassengersIdQueryParams(BaseModel):
    """Query parameter validation for get_passengers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePassengersIdQueryParams(BaseModel):
    """Query parameter validation for delete_passengers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOperatorsIdQueryParams(BaseModel):
    """Query parameter validation for get_operators_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOperatorsIdQueryParams(BaseModel):
    """Query parameter validation for delete_operators_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTripsIdQueryParams(BaseModel):
    """Query parameter validation for get_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
