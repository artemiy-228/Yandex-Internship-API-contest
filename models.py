from sqlalchemy import Column, Index, Integer
from sqlalchemy.dialects.postgresql import TSRANGE

from database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    place_id = Column(Integer, nullable=False)
    time_from = Column(DateTime, nullable=False)
    time_to = Column(DateTime, nullable=False)
    __table_args__ = (
        Index(
            "idx_bookings_place_timerange",
            "place_id",
            "time_from",
            "time_to"
        ),
    )
