import pandas as pd
import sys
from pathlib import Path

# Add src folder to Python path
sys.path.append(str(Path(__file__).resolve().parents[1]))

from main import engine

# Read CSV
df = pd.read_csv("src/raw_data/cinema_hall_ticket_sales.csv")

# Clean columns
df.columns = df.columns.str.strip().str.lower()

print(df.head())

# Upload to Supabase
df.to_sql(
    name="cinema_tickets",
    con=engine,
    if_exists="replace",   # first time
    index=False
)

print("Data uploaded successfully!")