from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def get_trips(request: Request, db: Session):

    query = db.query(models.Trips)

    trips_all = query.all()
    trips_all = (
        [new_data.to_dict() for new_data in trips_all] if trips_all else trips_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_all": trips_all},
    }
    return res


async def get_bookings(request: Request, db: Session):

    query = db.query(models.Bookings)

    bookings_all = query.all()
    bookings_all = (
        [new_data.to_dict() for new_data in bookings_all]
        if bookings_all
        else bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_all": bookings_all},
    }
    return res


async def post_trips(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrips,
):
    operator_id: Union[int, float] = raw_data.operator_id
    departure_city: str = raw_data.departure_city
    arrival_city: str = raw_data.arrival_city
    departure_time_dt: str = convert_to_datetime(raw_data.departure_time_dt)
    base_price: float = raw_data.base_price

    record_to_be_added = {
        "base_price": base_price,
        "operator_id": operator_id,
        "arrival_city": arrival_city,
        "departure_city": departure_city,
        "departure_time_dt": departure_time_dt,
    }
    new_trips = models.Trips(**record_to_be_added)
    db.add(new_trips)
    db.commit()
    # db.refresh(new_trips)
    trips_inserted_record = new_trips.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_inserted_record": trips_inserted_record},
    }
    return res


async def delete_trips_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trips_deleted = record_to_delete.to_dict()
    else:
        trips_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_deleted": trips_deleted},
    }
    return res


async def get_passengers_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Passengers)
    query = query.filter(and_(models.Passengers.id == id))

    passengers_one = query.first()

    passengers_one = (
        (
            passengers_one.to_dict()
            if hasattr(passengers_one, "to_dict")
            else vars(passengers_one)
        )
        if passengers_one
        else passengers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"passengers_one": passengers_one},
    }
    return res


async def post_passengers(
    request: Request,
    db: Session,
    raw_data: schemas.PostPassengers,
):
    booking_id: Union[int, float] = raw_data.booking_id
    seat_number: str = raw_data.seat_number
    name: str = raw_data.name
    age: Union[int, float] = raw_data.age
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "age": age,
        "name": name,
        "booking_id": booking_id,
        "seat_number": seat_number,
        "created_at_dt": created_at_dt,
    }
    new_passengers = models.Passengers(**record_to_be_added)
    db.add(new_passengers)
    db.commit()
    # db.refresh(new_passengers)
    passengers_inserted_record = new_passengers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"passengers_inserted_record": passengers_inserted_record},
    }
    return res


async def put_passengers_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPassengersId,
):
    id: Union[int, float] = raw_data.id
    booking_id: Union[int, float] = raw_data.booking_id
    seat_number: str = raw_data.seat_number
    name: str = raw_data.name
    age: Union[int, float] = raw_data.age
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Passengers)
    query = query.filter(and_(models.Passengers.id == id))
    passengers_edited_record = query.first()

    if passengers_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "name": name,
            "booking_id": booking_id,
            "seat_number": seat_number,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(passengers_edited_record, key, value)

        db.commit()

        # db.refresh(passengers_edited_record)

        passengers_edited_record = (
            passengers_edited_record.to_dict()
            if hasattr(passengers_edited_record, "to_dict")
            else vars(passengers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"passengers_edited_record": passengers_edited_record},
    }
    return res


async def delete_passengers_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Passengers)
    query = query.filter(and_(models.Passengers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        passengers_deleted = record_to_delete.to_dict()
    else:
        passengers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"passengers_deleted": passengers_deleted},
    }
    return res


async def get_bookings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    bookings_one = query.first()

    bookings_one = (
        (
            bookings_one.to_dict()
            if hasattr(bookings_one, "to_dict")
            else vars(bookings_one)
        )
        if bookings_one
        else bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_one": bookings_one},
    }
    return res


async def post_bookings(
    request: Request,
    db: Session,
    raw_data: schemas.PostBookings,
):
    user_id: Union[int, float] = raw_data.user_id
    trip_id: Union[int, float] = raw_data.trip_id
    booking_reference: str = raw_data.booking_reference
    status: str = raw_data.status
    total_fare: float = raw_data.total_fare
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "trip_id": trip_id,
        "user_id": user_id,
        "total_fare": total_fare,
        "created_at_dt": created_at_dt,
        "booking_reference": booking_reference,
    }
    new_bookings = models.Bookings(**record_to_be_added)
    db.add(new_bookings)
    db.commit()
    # db.refresh(new_bookings)
    bookings_inserted_record = new_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_inserted_record": bookings_inserted_record},
    }
    return res


async def put_bookings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBookingsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    trip_id: Union[int, float] = raw_data.trip_id
    booking_reference: str = raw_data.booking_reference
    status: str = raw_data.status
    total_fare: float = raw_data.total_fare
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))
    bookings_edited_record = query.first()

    if bookings_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "trip_id": trip_id,
            "user_id": user_id,
            "total_fare": total_fare,
            "created_at_dt": created_at_dt,
            "booking_reference": booking_reference,
        }.items():
            setattr(bookings_edited_record, key, value)

        db.commit()

        # db.refresh(bookings_edited_record)

        bookings_edited_record = (
            bookings_edited_record.to_dict()
            if hasattr(bookings_edited_record, "to_dict")
            else vars(bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_edited_record": bookings_edited_record},
    }
    return res


async def delete_bookings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bookings_deleted = record_to_delete.to_dict()
    else:
        bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_deleted": bookings_deleted},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    phone_number: str = raw_data.phone_number
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "phone_number": phone_number,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    phone_number: str = raw_data.phone_number
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "phone_number": phone_number,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_operators_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Operators)
    query = query.filter(and_(models.Operators.id == id))

    operators_one = query.first()

    operators_one = (
        (
            operators_one.to_dict()
            if hasattr(operators_one, "to_dict")
            else vars(operators_one)
        )
        if operators_one
        else operators_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operators_one": operators_one},
    }
    return res


async def post_operators(
    request: Request,
    db: Session,
    raw_data: schemas.PostOperators,
):
    name: str = raw_data.name
    contact_email: str = raw_data.contact_email
    rating: float = raw_data.rating
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "rating": rating,
        "is_active": is_active,
        "contact_email": contact_email,
        "created_at_dt": created_at_dt,
    }
    new_operators = models.Operators(**record_to_be_added)
    db.add(new_operators)
    db.commit()
    # db.refresh(new_operators)
    operators_inserted_record = new_operators.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operators_inserted_record": operators_inserted_record},
    }
    return res


async def put_operators_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOperatorsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    contact_email: str = raw_data.contact_email
    rating: float = raw_data.rating
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Operators)
    query = query.filter(and_(models.Operators.id == id))
    operators_edited_record = query.first()

    if operators_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "rating": rating,
            "is_active": is_active,
            "contact_email": contact_email,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(operators_edited_record, key, value)

        db.commit()

        # db.refresh(operators_edited_record)

        operators_edited_record = (
            operators_edited_record.to_dict()
            if hasattr(operators_edited_record, "to_dict")
            else vars(operators_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operators_edited_record": operators_edited_record},
    }
    return res


async def delete_operators_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Operators)
    query = query.filter(and_(models.Operators.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        operators_deleted = record_to_delete.to_dict()
    else:
        operators_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operators_deleted": operators_deleted},
    }
    return res


async def get_operators(request: Request, db: Session):

    query = db.query(models.Operators)

    operators_all = query.all()
    operators_all = (
        [new_data.to_dict() for new_data in operators_all]
        if operators_all
        else operators_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operators_all": operators_all},
    }
    return res


async def get_passengers(request: Request, db: Session):

    query = db.query(models.Passengers)

    passengers_all = query.all()
    passengers_all = (
        [new_data.to_dict() for new_data in passengers_all]
        if passengers_all
        else passengers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"passengers_all": passengers_all},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_trips_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    trips_one = query.first()

    trips_one = (
        (trips_one.to_dict() if hasattr(trips_one, "to_dict") else vars(trips_one))
        if trips_one
        else trips_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_one": trips_one},
    }
    return res


async def put_trips_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTripsId,
):
    id: Union[int, float] = raw_data.id
    operator_id: Union[int, float] = raw_data.operator_id
    departure_city: str = raw_data.departure_city
    arrival_city: str = raw_data.arrival_city
    departure_time_dt: str = convert_to_datetime(raw_data.departure_time_dt)
    base_price: float = raw_data.base_price

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))
    trips_edited_record = query.first()

    if trips_edited_record:
        for key, value in {
            "id": id,
            "base_price": base_price,
            "operator_id": operator_id,
            "arrival_city": arrival_city,
            "departure_city": departure_city,
            "departure_time_dt": departure_time_dt,
        }.items():
            setattr(trips_edited_record, key, value)

        db.commit()

        # db.refresh(trips_edited_record)

        trips_edited_record = (
            trips_edited_record.to_dict()
            if hasattr(trips_edited_record, "to_dict")
            else vars(trips_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_edited_record": trips_edited_record},
    }
    return res
