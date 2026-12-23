from datetime import date
from langchain_core.tools import tool 
from booking_functions import check_room_availability as check_room_availability_db

@tool
def check_room_availability_tool(
    room_name: str,
    start_date: str,
    end_date: str
):
    """
    Check whether a room is available between two dates. 

    Dates must use YYYY-MM-DD format. 

    """

    return check_room_availability_db(
        room_name,
        date.fromisoformat(start_date),
        date.fromisoformat(end_date)
    )

if __name__ == "__main__":
    print("Tool name:", check_room_availability_tool.name)
    print("Tool description:", check_room_availability_tool.description)
    print("Tool arguments:", check_room_availability_tool.args)