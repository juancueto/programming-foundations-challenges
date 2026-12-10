"""
Live Weather Monitoring Application
-----------------------------------

This application continuously retrieves current weather information
for a number of cities using the Open-Meteo Weather API.

The application:

1. Stores a list of cities and their geographical coordinates
   (latitude and longitude).

2. Connects to an external weather API to retrieve current
   temperature, humidity and wind speed for each city.

3. Converts the JSON response returned by the API into a
   Python dictionary.

4. Stores the weather dictionaries in a list, which is passed
   to functions for displaying, logging and analysing the data.

5. Waits for a specified period before repeating the process.

6. Continues running until the user presses Ctrl+C.

The API connection, data retrieval, exception handling and
continuous monitoring loop have been implemented for you.

Your challenge is to complete the following three functions:

    display_weather()
        Display the current weather information for all cities
        in a clear and user-friendly format.

    save_to_log()
        Append the weather readings to a text file, creating
        a historical record of weather conditions.

    analyse_weather()
        Analyse the weather readings to identify interesting
        information, such as the warmest and coldest cities,
        average temperature, humidity and maximum wind speed.

Each of these functions receives a list of dictionaries
containing the latest successfully retrieved weather readings.

This exercise provides an opportunity to apply your existing
knowledge of functions, lists, dictionaries, iteration,
selection, string formatting and file handling to real-world
data retrieved from an external software system.
"""


import json
import time
from datetime import datetime
from urllib.request import urlopen


# Each tuple contains the city name, latitude and longitude
cities = [
    ("Belfast", 54.597, -5.930),
    ("Dublin", 53.349, -6.260),
    ("London", 51.507, -0.127),
    ("Boston", 42.360, -71.059),
    ("Delhi", 28.614, 77.209)
]

# Number of seconds to wait between weather updates
UPDATE_INTERVAL = 10


def get_weather(city, latitude, longitude):
    """Retrieve current weather information from Open-Meteo."""

    # Construct the URL using the latitude and longitude
    # of the city and the weather information required
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}&longitude={longitude}"
        "&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    )

    # Connect to the weather API and retrieve the JSON data
    # The with statement automatically closes the connection
    with urlopen(url, timeout=15) as response:

        # Convert the JSON response into a Python dictionary
        data = json.load(response)

    # Extract the nested dictionary containing
    # the current weather information
    current = data["current"]

    # Extract the individual weather values
    temperature = current["temperature_2m"]
    humidity = current["relative_humidity_2m"]
    wind = current["wind_speed_10m"]
    weather_time = current["time"]

    # Create a new dictionary containing only
    # the information required by our application
    weather = {
        "city": city,
        "temperature": temperature,
        "humidity": humidity,
        "wind": wind,
        "weather_time": weather_time
    }

    # Return the weather dictionary
    return weather


def display_weather(weather_readings, average):
    """Display the current weather information for all cities."""

    print(f"{'=' *14} LIVE WEATHER MONITORING SYSTEM {'=' *14}\n")
    
    # print(f"Weather update: {weather_readings[0]["weather_time"]}\n")
    print(f"Weather update: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}\n")
    
    print("City\tTemperature (C)\t\tHumidy (%)\tWind (Km/h)")
    print(f"{'-' *60}")
    for weather in weather_readings:
        print(f"{weather["city"]}\t\t{weather["temperature"]}\t\t\t{weather["humidity"]}\t\t{weather["wind"]}")
        
    print(f"{'-' *60}")
    print("Average temperature:", round(average, 2), "C")
    print(f"{'-' *60}")


def save_to_log(weather_readings, average):
    """Append the weather readings to weather_log.txt."""

    with open("weather_log.txt", "+a") as file:
        # Write a heading and timestamp to the file.
        file.write("\n===== WEATHER REPORT =====\n")
        file.write("Time: " + str(datetime.now()) + "\n")
           
        for weather in weather_readings:
            file.write(f"{ ','.join(str(item) for item in [weather["weather_time"], weather["city"], weather["temperature"], weather["humidity"], weather["wind"]])}\n")
        file.write("Average: " + str(round(average, 2)))

    print("Report saved to weather_log.text ...")
def analyse_weather(weather_readings):
    """Analyse the current weather information across all cities."""

    total = 0
    for weather in weather_readings:
        total += weather["temperature"]
    
    average = total / len(weather_readings)
    
    print(f"{'=' * 21} WEATHER ANALYSIS {'=' * 21}\n")

    print(f"Average temperature across all cities: {str(round(average, 2))} C\n")

    print(f"{'=' * 60}\n")

    return average


def main():
    """Continuously retrieve, analyse, display and save weather."""

    print("Weather monitoring started.")
    print("Press Ctrl+C to stop.")

    # Use exception handling to allow the user to stop
    # the application cleanly by pressing Ctrl+C.
    try:

        # An infinite loop that continuously monitors the weather.
        # The loop will continue until the program is interrupted.
        while True:

            # Create an empty list to store the weather readings.
            # A new list is created for each monitoring cycle.
            readings = []

            # Loop through each location in the cities list.
            # Each location is a tuple containing three values.
            for location in cities:

                # Extract the individual values from the tuple
                # using their index positions.
                city = location[0]
                latitude = location[1]
                longitude = location[2]

                # Call the get_weather function, passing in
                # the city name, latitude and longitude.
                # The function returns a dictionary.
                weather = get_weather(city, latitude, longitude)

                # Add the returned dictionary to our readings list.
                readings.append(weather)

            print(readings)

            # Check that we have at least one weather reading.
            # This prevents division by zero when calculating
            # the average temperature.
            if len(readings) > 0:

                # Calculate the average temperature.
                average = analyse_weather(readings)

                # Display the weather information on the console.
                display_weather(readings, average)

                # Save the weather information to a text file.
                save_to_log(readings, average)

            # Pause the program before requesting another update.
            print("\nWaiting for next update...\n")
            time.sleep(UPDATE_INTERVAL)

    # This exception occurs when the user presses Ctrl+C.
    # Rather than displaying an error, we exit gracefully.
    except KeyboardInterrupt:
        print("\nWeather monitoring stopped.")

main()