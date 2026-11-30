

import sys
import os

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from agent.shipment_tool import get_shipment_status
from rag.rag import search_policy


def is_critical(shipment):
    return (
        shipment.get("success") is True
        and shipment.get("status") == "Delayed"
        and shipment.get("delay_hours", 0) > 48
    )


passed = 0
total = 5


def check(name, condition):
    global passed

    if condition:
        print(f"PASS: {name}")
        passed += 1
    else:
        print(f"FAIL: {name}")


# Scenario 1: Shipment delayed 72 hours
shipment = get_shipment_status("SHIP001")
check(
    "Delayed 72 hours requires Jira approval",
    is_critical(shipment)
)


# Scenario 2: Shipment delayed exactly 48 hours
shipment = get_shipment_status("SHIP034")
check(
    "Exactly 48 hours does not require Jira",
    shipment["success"]
    and not is_critical(shipment)
)


# Scenario 3: Delivered shipment
shipment = get_shipment_status("SHIP002")
check(
    "Delivered shipment does not require Jira",
    shipment["success"]
    and not is_critical(shipment)
)


# Scenario 4: RAG policy question
result = search_policy("What is a critical delay?")
check(
    "RAG returns critical delay policy",
    "48 hours" in result["answer"].lower()
)


# Scenario 5: Unknown shipment
shipment = get_shipment_status("SHIP999")
check(
    "Unknown shipment returns not found",
    shipment["success"] is False
)


print("\n-----------------------------")
print(f"Golden Scenarios: {passed}/{total} passed")
print("-----------------------------")

	
