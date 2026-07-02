import requests

API_KEY = "plane_api_d32ace30b712435d80cf2ee5e4e24fe8"

WORKSPACE = "pace_project"

PROJECT_ID = "556ad285-69ce-4079-ac42-c83b25e51ba7"

url = f"https://api.plane.so/api/v1/workspaces/{WORKSPACE}/projects/{PROJECT_ID}/issues/"

headers = {
    "x-api-key": API_KEY,
    "Content-Type": "application/json"
}

payload = {
    "name": "PACE API Integration Test",
    "description_html": "<p>This issue was created automatically by PACE.</p>",
    "priority": "high"
}

response = requests.post(
    url,
    headers=headers,
    json=payload
)

print("Status Code:", response.status_code)
print(response.text)