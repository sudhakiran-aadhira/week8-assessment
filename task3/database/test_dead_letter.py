
import json
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cur = conn.cursor()

# Invalid shipment record
bad_record = {
    "external_id": "SHIP_ERROR_001",
    "customer": "Test Customer",
    "status": "Delayed",
    "delay_hours": "INVALID"
}

try:
    delay_hours = int(bad_record["delay_hours"])

    cur.execute("""
        INSERT INTO shipments
        (external_id, customer, status, delay_hours)
        VALUES (%s, %s, %s, %s)
    """, (
        bad_record["external_id"],
        bad_record["customer"],
        bad_record["status"],
        delay_hours
    ))

except Exception as error:

    conn.rollback()

    cur.execute("""
        INSERT INTO dead_letter
        (external_id, record_data, error_message)
        VALUES (%s, %s, %s)
    """, (
        bad_record["external_id"],
        json.dumps(bad_record),
        str(error)
    ))

    conn.commit()

    print("Failed record moved to Dead Letter Queue")
    print("Error:", error)

cur.close()
conn.close()

	
