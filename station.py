'''
    Making use of the National Weather Service API to get the nearest radar station
    for given latitude and longitude coordinates.
    API: get_station(latitude, longitude)
'''

import requests as re

def get_station(lat, lon):
    url = f"https://api.weather.gov/points/{lat},{lon}"
    response = re.get(url)
    if response.status_code == 200:
        data = response.json()
        return data["properties"]["radarStation"]
    else:
        print(f"Error: Unable to fetch data for coordinates ({lat}, {lon})")
        return None

if __name__ == "__main__":
    latitude = 44.15
    longitude = -104.65
    get_station(latitude, longitude)