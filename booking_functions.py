from database import SessionLocal
from models import Booking, Room
from datetime import date, datetime
from sqlalchemy import func

def find_room_by_person(person_name: str):

    session = SessionLocal()

    try:
        bookings = session.query(Booking).filter(
            Booking.person_name == person_name.strip()
        ).all()

        results = []

        for booking in bookings:
            results.append({
                "person": booking.person_name,
                "room": booking.room.name,
                "start_date": booking.start_date.isoformat(),
                "end_date": booking.end_date.isoformat()
            })

        return results

    finally:
        session.close()



def check_room_availability(
    room_name: str,
    start_date: date,
    end_date: date
):
    if start_date >= end_date:
        return {"error": "End date must be after start date."}

    session = SessionLocal()

    try:
        room = session.query(Room).filter(
            func.lower(Room.name) == room_name.strip().lower()
        ).first()

        if not room:
            return {"error": "Room not found."}

        conflicting_bookings = session.query(Booking).filter(
            Booking.room_id == room.id,
            Booking.start_date < end_date,
            Booking.end_date > start_date,
            Booking.is_cancelled == False
        ).all()

        if conflicting_bookings:
            return {
                "available": False,
                "room": room.name,
                "message": "Room is already booked for these dates."
            }

        return {
            "available": True,
            "room": room.name,
            "message": "Room is available."
        }

    finally:
        session.close()



def create_booking(person_name, room_name, start_date, end_date):

    # 1. Validate dates
    if start_date >= end_date:
        return {
            "success": False,
            "message": "End date must be after start date."
        }

    session = SessionLocal()

    try:
        # 2. Find the requested room (case-insensitive)
        room = session.query(Room).filter(
            func.lower(Room.name) == room_name.strip().lower()
        ).first()

        if not room:
            return {
                "success": False,
                "message": "Room not found."
            }

        # 3. Check room availability
        availability = check_room_availability(
            room_name, start_date, end_date
        )

        if "error" in availability:
            return {
                "success": False,
                "message": availability["error"]
            }

        if not availability["available"]:
            return {
                "success": False,
                "message": availability["message"]
            }

        # 4. Create a new booking
        booking = Booking(
            person_name=person_name,
            room_id=room.id,
            start_date=start_date,
            end_date=end_date
        )

        # 5. Save booking to database
        session.add(booking)
        session.commit()

        return {
            "success": True,
            "message": f"Booking successfully created for {person_name}."
        }

    except Exception as e:
        session.rollback()
        return {
            "success": False,
            "message": str(e)
        }

    finally:
        session.close()


def cancel_booking(person_name, room_name):

    session = SessionLocal()

    try:
        booking = session.query(Booking).join(Room).filter(
            Booking.person_name == person_name,
            Room.name == room_name,
            Booking.is_cancelled == False
        ).first()

        if not booking:
            return {
                "success": False,
                "message": "Active booking not found."
            }

        booking.is_cancelled = True
        booking.cancelled_at = datetime.now()

        session.commit()

        return {
            "success": True,
            "message": f"Booking for {person_name} cancelled."
        }

    except Exception as e:
        session.rollback()
        return {"success": False, "message": str(e)}

    finally:
        session.close()

if __name__ == "__main__":

    # Create a new booking
    result = create_booking(
        "Michael",
        "room a",
    date(2026, 12, 30),
    date(2027, 1, 1)
    )
    print(result)

    # Cancel the booking
    result = cancel_booking("Michael", "Room A")
    print(result)