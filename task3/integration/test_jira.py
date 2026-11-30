
import os
import requests
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth

load_dotenv()

JIRA_URL = os.getenv("JIRA_URL")
JIRA_EMAIL = os.getenv("JIRA_EMAIL")
JIRA_TOKEN = os.getenv("JIRA_API_TOKEN")

url = f"{JIRA_URL}/rest/api/3/project/search"

response = requests.get(
    url,
    auth=HTTPBasicAuth(JIRA_EMAIL, JIRA_TOKEN),
    headers={"Accept": "application/json"}
)

print("Status Code:", response.status_code)

if response.status_code == 200:
    projects = response.json()["values"]

    print("\nJira connection successful!")

    for project in projects:
        print(
            "Project Name:",
            project["name"],
            "| Project Key:",
            project["key"]
        )
else:
    print("Connection failed!")
    print(response.text)

	
