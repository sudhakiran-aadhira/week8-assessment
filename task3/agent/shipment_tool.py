
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


def get_shipment_status(external_id):

    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    cur = conn.cursor()

    cur.execute("""
        SELECT external_id, customer, status, delay_hours
        FROM shipments
        WHERE external_id = %s
    """, (external_id,))

    result = cur.fetchone()

    cur.close()
    conn.close()

    if result is None:
        return {
            "success": False,
            "message": "Shipment not found"
        }

    return {
        "success": True,
        "external_id": result[0],
        "customer": result[1],
        "status": result[2],
        "delay_hours": result[3]
    }


if __name__ == "__main__":

    shipment_id = input("Enter shipment ID: ")

    result = get_shipment_status(shipment_id)

    print("\nShipment Details:")
    print(result)

	
