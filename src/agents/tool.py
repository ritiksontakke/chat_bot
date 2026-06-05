from pathlib import Path
from dotenv import dotenv_values
from sqlalchemy import create_engine, text
from langchain.tools import tool
from urllib.parse import quote_plus

# ==================================
# LOAD ENV
# ==================================

env_path = Path(__file__).parent.parent.parent / ".env"

config = dotenv_values(env_path)

HOST = config.get("host")
USER = config.get("user")
PASSWORD = quote_plus(config.get("password"))
DBNAME = config.get("dbname")
PORT = config.get("port")



DATABASE_URL = (
    f"postgresql+psycopg2://{USER}:{PASSWORD}"
    f"@{HOST}:{PORT}/{DBNAME}?sslmode=require"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)


@tool
def get_ticket_details(ticket_id: str):
    """
    Get all available ticket information for a given ticket ID.

    Use this tool whenever a user:
    - asks for ticket details
    - asks about a booking
    - provides a ticket ID
    - wants to see movie, seat, price, or booking information

    Returns all available fields for the ticket.
    """

    query = text("""
        SELECT
            ticket_id,
            age,
            ticket_price,
            movie_genre,
            seat_type,
            number_of_person,
            purchase_again
        FROM cinema_tickets
        WHERE ticket_id = :ticket_id
    """)

    with engine.connect() as conn:
        result = conn.execute(
            query,
            {"ticket_id": ticket_id}
        )

        row = result.mappings().first()

    return dict(row) if row else None