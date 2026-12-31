import urllib.request
import json

url = "https://api.open-meteo.com/v1/forecast?latitude=13.08&longitude=80.27&current=temperature_2m,relative_humidity_2m"

try:
    response = urllib.request.urlopen(url, timeout=10)
    data = json.loads(response.read())

    weather = data["current"]

    print("===== WEATHER APP =====")
    print("Temperature:", weather["temperature_2m"], "C")
    print("Humidity:", weather["relative_humidity_2m"], "%")

except Exception:
    print("Weather service not reachable")