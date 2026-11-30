
import os
import requests
import psycopg2

from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}

JIRA_URL = os.getenv("JIRA_URL")
JIRA_EMAIL = os.getenv("JIRA_EMAIL")
JIRA_TOKEN = os.getenv("JIRA_API_TOKEN")
PROJECT_KEY = os.getenv("JIRA_PROJECT_KEY")


def get_delayed_shipments():

    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    cur.execute("""
        SELECT external_id, customer, status, delay_hours
        FROM shipments
        WHERE status = 'Delayed'
        AND delay_hours > 48
    """)

    records = cur.fetchall()

    cur.close()
    conn.close()

    return records


def create_jira_issue(shipment):

    external_id, customer, status, delay_hours = shipment

    url = f"{JIRA_URL}/rest/api/3/issue"

    payload = {
        "fields": {
            "project": {
                "key": PROJECT_KEY
            },
            "summary": f"Critical shipment delay - {external_id}",
            "description": {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {
                                "type": "text",
                                "text": (
                                    f"Shipment: {external_id}. "
                                    f"Customer: {customer}. "
                                    f"Status: {status}. "
                                    f"Delay: {delay_hours} hours."
                                )
                            }
                        ]
                    }
                ]
            },
            "issuetype": {
                "name": "Task"
            }
        }
    }

    response = requests.post(
        url,
        json=payload,
        auth=HTTPBasicAuth(JIRA_EMAIL, JIRA_TOKEN),
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json"
        },
        timeout=30
    )

    if response.status_code == 201:
        return response.json()["key"]

    raise Exception(
        f"Jira error {response.status_code}: {response.text}"
    )


def write_audit(action, details):

    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO audit_log (action, details)
        VALUES (%s, %s)
    """, (action, details))

    conn.commit()
    cur.close()
    conn.close()


def main():

    shipments = get_delayed_shipments()

    print("\nCritical Delayed Shipments")
    print("-------------------------")

    for shipment in shipments:

        external_id, customer, status, delay_hours = shipment

        print("\nShipment:", external_id)
        print("Customer:", customer)
        print("Delay:", delay_hours, "hours")

        approval = input(
            "\nReviewer approval? Type APPROVE or REJECT: "
        ).strip().upper()

        if approval != "APPROVE":

            write_audit(
                "JIRA_REJECTED",
                f"{external_id} rejected by reviewer"
            )

            print("Issue creation rejected.")
            continue

        try:

            issue_key = create_jira_issue(shipment)

            write_audit(
                "JIRA_CREATED",
                f"{issue_key} created for {external_id}; "
                "approved by reviewer"
            )

            print("\nJira issue created:", issue_key)

        except Exception as error:

            write_audit(
                "JIRA_FAILED",
                f"{external_id}: {error}"
            )

            print("Jira creation failed:", error)


if __name__ == "__main__":
    main()

