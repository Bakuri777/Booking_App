from database import SessionLocal
from models import Booking

# Create database session
session = SessionLocal()

# Search for bookings by person name
person = "Michael"

bookings = session.query(Booking).filter(
    Booking.person_name == person
).all()

# Display results
if bookings:
    for booking in bookings:
        print(
            f"Person: {booking.person_name} | "
            f"Room: {booking.room.name} | "
            f"Start: {booking.start_date} | "
            f"End: {booking.end_date}"
        )
else:
    print("No bookings found.")

# Close session
session.close()