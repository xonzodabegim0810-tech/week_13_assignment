#Where is the Space Station?
import requests
api_url = "http://api.open-notify.org/iss-now.json"
response = requests.get(api_url)
print("Connecting to ISS satellite..")
if response.status_code == 200:
    result = response.json()
    latitude = result["iss_position"]["latitude"]
    longitude = result["iss_position"]["longitude"]
    print("Connection Successful!")
    print("Current Location:")
    print(f"Latitude: {latitude}")
    print(f"Longitude: {longitude}")

