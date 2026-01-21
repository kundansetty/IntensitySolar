''' 
    This module creates a CSV file from weather data and provides functionality to read and display its contents.  
'''

import csv
from pathlib import Path
from weather_data_handy_col import get_date, get_time, get_temperature, get_humidity

def take_path(file_path):
    global path
    path = Path(file_path) / "weather_data.csv"
    return path

def create_csv(row):
    file_path = path
    
    file_path.parent.mkdir(parents=True, exist_ok=True)

    record = {
                "Date": get_date(row),
                "Time": get_time(row),
                "Temperature": get_temperature(row),
                "Humidity": get_humidity(row)
            }
    
    file_exists = file_path.exists()

    with open(file_path, mode = 'a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=record.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(record)