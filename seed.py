from datetime import date

from database import SessionLocal
from models import Room, Booking

session = SessionLocal()

rooms = [
    Room(name="Room A"),
    Room(name="Room B"),
    Room(name="Room C"),
    Room(name="Room D"),
    Room(name="Room E"),
]

session.add_all(rooms)
session.commit()

bookings = [
    Booking(
        person_name="John",
        room_id=1,
        start_date=date(2026, 12, 22),
        end_date=date(2026, 12, 24)
    ),

    Booking(
        person_name="Maria",
        room_id=2,
        start_date=date(2026, 12, 23),
        end_date=date(2026, 12, 25)
    ),

    Booking(
        person_name="David",
        room_id=3,
        start_date=date(2026, 12, 22),
        end_date=date(2026, 12, 26)
    )
]

session.add_all(bookings)
session.commit()

session.close()

print("Initial data inserted successfully!")