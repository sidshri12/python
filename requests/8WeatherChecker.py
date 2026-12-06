import requests

def main():
    weatherInfoURL = "https://api.open-meteo.com/v1/forecast?"
    geocodingURL = "https://geocoding-api.open-meteo.com/v1/search"

    city = input("Enter city name to see its current weather: ").lower().strip() #e.g melbourne
    country = input("Enter the country name: ").lower().strip()

    #the weather API requries a longitude and latitude. Need to convert city name into longt and latitude,
    geocodeResponse = safe_get(
        url=geocodingURL,
        parameters={"name" : f"{city}, {country}"},
        to=3
    )

    if not geocodeResponse: 
        print("No geocode response returned")
        return

    location = geocodeResponse.json()["results"][0]
    longitude, latitude = location["longitude"], location["latitude"]
    
    weatherResponse = safe_get(
        weatherInfoURL,
        parameters={
            "latitude" : latitude,
            "longitude" : longitude,
            "current_weather": True,
        },
        to=2
    )

    if not weatherResponse:
        print("No weather response recieved")
        return
    
    currentWeatherValues = weatherResponse.json()["current_weather"]
    temperature = currentWeatherValues["temperature"]
    wind_speed = currentWeatherValues["windspeed"]

    print(f"{city}'s current temperature: {temperature}C\nWindspeed: {wind_speed} m/s")


def safe_get(url, parameters = {}, to=5):
    try:
        response = requests.get(
            url,
            params=parameters,
            timeout=to
        )
        response.raise_for_status()
        return response
    except requests.ConnectionError:
        print("Connection error occured!")
        return None
    except requests.Timeout:
        print("Time out occured!")
        return None
    except requests.HTTPError:
        print("HTTP Error occured!")
        return None

main()