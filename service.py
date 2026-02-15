from datetime import datetime

from sqlalchemy import select

from database import SessionLocal
from models import Booking


class DBException(Exception):
    pass


async def add_booking(user_id: int, place_id: int, time_from: str, time_to: str):
    async with SessionLocal() as db:
        start_dt = datetime.fromisoformat(time_from)
        end_dt = datetime.fromisoformat(time_to)
        query = (
            select(Booking)
            .filter(
                Booking.place_id == place_id,
                Booking.time_from < end_dt,
                Booking.time_to > start_dt,
            )
            .limit(1)
        )

        result = await db.execute(query)
        if result.scalars().first():
            raise DBException(
                "конфликт: запрашиваемый интервал пересекается с существующим"
            )

        booking = Booking(
            user_id=user_id, place_id=place_id, time_from=start_dt, time_to=end_dt
        )
        db.add(booking)
        await db.commit()


async def get_bookings(user_id: int = None, place_id: int = None):
    async with SessionLocal() as db:
        query = select(Booking)

        if user_id is not None:
            query = query.filter(Booking.user_id == user_id)
        if place_id is not None:
            query = query.filter(Booking.place_id == place_id)

        query = query.order_by(Booking.time_from.asc(), Booking.id.asc())

        result = await db.execute(query)
        bookings = result.scalars().all()

        return [
            {
                "id": b.id,
                "user_id": b.user_id,
                "place_id": b.place_id,
                "from": b.time_from.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "to": b.time_to.strftime("%Y-%m-%dT%H:%M:%SZ"),
            }
            for b in bookings
        ]
