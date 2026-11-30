
import json
import hashlib
import os

import psycopg2
from dotenv import load_dotenv
from datetime import datetime, timezone

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}

DATA_FILE = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "shipments.json"
)


def create_hash(record):
    record_text = json.dumps(
        record,
        sort_keys=True
    )

    return hashlib.sha256(
        record_text.encode("utf-8")
    ).hexdigest()


def sync_shipments():

    inserted = 0
    updated = 0
    unchanged = 0
    failed = 0

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        records = json.load(file)

    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    for record in records:

        external_id = record.get("external_id")

        try:
            if not external_id:
                raise ValueError("Missing external_id")

            record_hash = create_hash(record)

            updated_at = datetime.now(timezone.utc)

            cur.execute("SAVEPOINT shipment_record")

            cur.execute("""
                INSERT INTO shipments
                (
                    external_id,
                    customer,
                    status,
                    delay_hours,
                    updated_at,
                    record_hash
                )
                VALUES (%s, %s, %s, %s, %s, %s)

                ON CONFLICT (external_id)
                DO UPDATE SET
                    customer = EXCLUDED.customer,
                    status = EXCLUDED.status,
                    delay_hours = EXCLUDED.delay_hours,
                    updated_at = EXCLUDED.updated_at,
                    record_hash = EXCLUDED.record_hash

                WHERE shipments.record_hash
                      IS DISTINCT FROM EXCLUDED.record_hash

                RETURNING (xmax = 0) AS is_inserted
            """, (
                external_id,
                record.get("customer"),
                record.get("status"),
                record.get("delay_hours"),
                updated_at,
                record_hash
            ))

            result = cur.fetchone()

            if result is None:
                unchanged += 1

            elif result[0]:
                inserted += 1

            else:
                updated += 1

            cur.execute("RELEASE SAVEPOINT shipment_record")

        except Exception as error:

            cur.execute("ROLLBACK TO SAVEPOINT shipment_record")

            cur.execute("""
                INSERT INTO dead_letter
                (external_id, record_data, error_message)
                VALUES (%s, %s, %s)
            """, (
                external_id,
                json.dumps(record),
                str(error)
            ))

            cur.execute("RELEASE SAVEPOINT shipment_record")

            failed += 1

    cur.execute("""
        INSERT INTO audit_log (action, details)
        VALUES (%s, %s)
    """, (
        "SHIPMENT_SYNC",
        f"Inserted: {inserted}, Updated: {updated}, "
        f"Unchanged: {unchanged}, Failed: {failed}"
    ))

    conn.commit()

    cur.close()
    conn.close()

    print("\nSHIPMENT SYNC RESULT")
    print("--------------------")
    print("Inserted :", inserted)
    print("Updated  :", updated)
    print("Unchanged:", unchanged)
    print("Failed   :", failed)


if __name__ == "__main__":
    sync_shipments()

	
