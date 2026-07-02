import requests

API_KEY = "plane_api_d32ace30b712435d80cf2ee5e4e24fe8"

headers = {
    "x-api-key": API_KEY,
    "Content-Type": "application/json"
}

url = "https://api.plane.so/api/v1/workspaces/pace_project/projects/"

response = requests.get(url, headers=headers)

print("Status:", response.status_code)
print(response.text)