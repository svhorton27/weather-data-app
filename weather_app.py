import requests


def get_lat_lon(location, is_zip):
    api_key = 'YOUR_API_KEY'  # Replace with your API Key
    try:
        if is_zip:
            url = f'http://api.openweathermap.org/geo/1.0/zip?zip={location},US&appid={api_key}'
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            city = data['name']
            state = data.get('state', 'Unknown State')
            if state == 'Unknown State':
                state = get_state_from_city(city)
            return data['lat'], data['lon'], city, state
        else:
            if ',' in location:
                city, state = location.split(',')
                url = f'http://api.openweathermap.org/geo/1.0/direct?q={city.strip()},{state.strip()},US&limit=1&appid={api_key}'
            else:
                url = f'http://api.openweathermap.org/geo/1.0/direct?q={location},US&limit=5&appid={api_key}'
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            if len(data) == 0:
                raise ValueError("No matching cities found.")
            return data
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError as conn_err:
        print(f"Connection error occurred: {conn_err}")
    except requests.exceptions.Timeout as timeout_err:
        print(f"Timeout error occurred: {timeout_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"An error occurred: {req_err}")
    except (KeyError, IndexError, ValueError) as json_err:
        print(f"Error parsing JSON response: {json_err}")


def get_state_from_city(city):
    geonames_username = 'YOUR_USERNAME'  # Replace with your Geonames username
    try:
        url = f'http://api.geonames.org/searchJSON?q={city}&maxRows=1&username={geonames_username}'
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        if data['totalResultsCount'] > 0:
            return data['geonames'][0]['adminName1']
        else:
            return 'Unknown State'
    except requests.exceptions.RequestException as e:
        print(f"Error fetching state information: {e}")
        return 'Unknown State'


def get_weather(lat, lon, units='imperial'):
    api_key = 'YOUR_API_KEY'  # Replace with your API Key
    try:
        url = f'http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&units={units}&appid={api_key}'

        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError as conn_err:
        print(f"Connection error occurred: {conn_err}")
    except requests.exceptions.Timeout as timeout_err:
        print(f"Timeout error occurred: {timeout_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"An error occurred: {req_err}")
    except (KeyError, IndexError) as json_err:
        print(f"Error parsing JSON response: {json_err}")


def display_weather(data, city, state):
    try:
        temp = data['main']['temp']
        temp_min = data['main']['temp_min']
        temp_max = data['main']['temp_max']
        pressure = data['main']['pressure']
        humidity = data['main']['humidity']
        clouds = data['clouds']['all']

        print(f"\nWeather for {city}, {state}:")
        print(f"Current Temperature: {temp}°F")
        print(f"High: {temp_max}°F, Low: {temp_min}°F")
        print(f"Pressure: {pressure} hPa")
        print(f"Humidity: {humidity}%")
        print(f"Cloud Coverage: {clouds}%\n")
    except KeyError as e:
        print(f"Error displaying weather data: Missing key {e}")


def is_valid_zip(zip_code):
    return zip_code.isdigit() and len(zip_code) == 5


def handle_zip_code_lookup():
    while True:
        zip_code = input("Enter zip code: ")
        if is_valid_zip(zip_code):
            try:
                lat, lon, city, state = get_lat_lon(zip_code, is_zip=True)
                if lat and lon:
                    weather_data = get_weather(lat, lon)
                    if weather_data:
                        display_weather(weather_data, city, state)
                break
            except Exception as e:
                print(f"Error: {e}")
        else:
            print("Invalid zip code. Please enter a 5-digit zip code.")


def handle_city_name_lookup():
    while True:
        city_name = input("Enter city name (or city,state): ")
        try:
            cities = get_lat_lon(city_name, is_zip=False)
            if isinstance(cities, list):
                if len(cities) == 1:
                    lat, lon = cities[0]['lat'], cities[0]['lon']
                    city, state = cities[0]['name'], cities[0].get('state', 'Unknown State')
                    weather_data = get_weather(lat, lon)
                    if weather_data:
                        display_weather(weather_data, city, state)
                else:
                    print("Multiple matches found. Please select one:")
                    for i, city in enumerate(cities):
                        print(f"{i + 1}. {city['name']}, {city.get('state', 'Unknown State')}")
                    while True:
                        selection = input("Enter the number of the city you want to select: ")
                        if selection.isdigit() and 1 <= int(selection) <= len(cities):
                            selected_city = cities[int(selection) - 1]
                            lat, lon = selected_city['lat'], selected_city['lon']
                            city, state = selected_city['name'], selected_city.get('state', 'Unknown State')
                            weather_data = get_weather(lat, lon)
                            if weather_data:
                                display_weather(weather_data, city, state)
                            break
                        else:
                            print("Invalid selection. Please enter a valid number.")
                break
            else:
                lat, lon = cities['lat'], cities['lon']
...                 city, state = cities['name'], cities.get('state', 'Unknown State')
...                 weather_data = get_weather(lat, lon)
...                 if weather_data:
...                     display_weather(weather_data, city, state)
...                 break
...         except Exception as e:
...             print(f"Error: {e}")
... 
... 
... def main():
...     while True:
...         while True:
...             choice = input("Enter 1 to look up weather by zip code or 2 to look up weather by city name: ")
...             if choice in ['1', '2']:
...                 break
...             else:
...                 print("Invalid choice. Please enter 1 or 2.")
... 
...         if choice == '1':
...             handle_zip_code_lookup()
...         elif choice == '2':
...             handle_city_name_lookup()
... 
...         while True:
...             another = input("Do you want to look up another location? (yes/no): ")
...             if another.lower() == 'yes':
...                 break
...             elif another.lower() == 'no':
...                 print("Thank you for using the weather lookup program. Goodbye!")
...                 return
...             else:
...                 print("Invalid input. Please enter 'yes' or 'no'.")
... 
... 
... if __name__ == "__main__":
