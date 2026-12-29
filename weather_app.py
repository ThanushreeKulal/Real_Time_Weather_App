import requests

# The API address (endpoint). The numbers are Mysuru's location.
url = "https://api.open-meteo.com/v1/forecast?latitude=12.2958&longitude=76.6394&current=temperature_2m,relative_humidity_2m,wind_speed_10m"

try:
    # Ask the API for data
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    # Turn the reply (JSON) into a Python dictionary
    data = response.json()
    current = data["current"]

    # Show it in the terminal
    print("Live Weather in Mysuru")
    print("Time (GMT):", current["time"])
    print("Temperature:", current["temperature_2m"], "°C")
    print("Humidity:", current["relative_humidity_2m"], "%")
    print("Wind speed:", current["wind_speed_10m"], "km/h")

except requests.exceptions.RequestException as error:
    print("Could not get the weather:", error)