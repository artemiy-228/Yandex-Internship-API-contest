from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import JSONResponse

from database import *
from service import *

router = APIRouter()


@router.get("/ping")
def ping():
    return {"status": "ok"}


@router.post("/book")
async def book(
    place_id: int = Query(...),
    user_id: int = Query(...),
    start: str = Query(..., alias="from"),
    end: str = Query(..., alias="to"),
):
    try:
        await add_booking(user_id, place_id, start, end)
        return JSONResponse(content={"message": "Booking successful"}, status_code=200)
    except DBException as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.get("/booklist")
async def get_books(user_id: int = None, place_id: int = None):
    try:
        bookings = await get_bookings(user_id, place_id)
        return JSONResponse(content={"bookings": bookings}, status_code=200)
    except DBException as e:
        raise HTTPException(status_code=409, detail=str(e))
