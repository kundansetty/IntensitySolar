'''
    This scripts connects to the NOAA FTP server to search for and download weather data files
    based on a user-provided search term (radar station code). The files are saved into a specified directory. 
'''

import csv
from pathlib import Path
import re
import pandas as pd
import numpy as np
from station import get_station as gs
from weather_data import download_weather_data as dwd
from weather_csv import take_path, create_csv

data_path = Path.cwd() / "Data"

file_name = r"^Actual[a-zA-Z.0-9_-]+4MW[a-zA-Z0-9_-]{6}\.csv$"

def get_data_pw_output():
    all_files = [f for f in data_path.iterdir() if re.match(file_name, f.name)]
    for i, file in enumerate(all_files):
        print(f"[{i}] Processing file: {file.name}")
    
    sel_file_index = int(input(f"\nEnter the index number of the file to process: ").strip())
    df = pd.read_csv(data_path / all_files[sel_file_index])

    [lat, long] = all_files[sel_file_index].name.split("_")[1:3]
    minute = all_files[sel_file_index].name.split("_")[-2]
    station_name = gs(lat, long) # Get station name using latitude and longitude
    if not station_name:
        print("Failed to retrieve station name.")
        return None
    
    weather_data_path = dwd(search_term=station_name, download_dir="Station_data\dat_files") # Download weather data files for the station in the specified directory
    weather_csv_path = take_path(weather_data_path)
    for file in Path(weather_data_path).iterdir():
        if station_name in file.name:
            print(f"Reading weather data file: {file.name}")
            with open(file, 'r') as f:
                reader = csv.reader(f)
                for row in reader:
                    create_csv(row)
    
    df["LocalTime"] = pd.to_datetime(df["LocalTime"], format = "%m/%d/%y %H:%M")
    df['Date'] = df['LocalTime'].dt.date
    df['pw_time'] = df['LocalTime'].dt.time

    weather_df = pd.read_csv(weather_csv_path)
    weather_df['Date'] = pd.to_datetime(weather_df['Date'], format="%m/%d/%y").dt.date

    pw_df = df.groupby(['Date']).agg(
        total_pw = ('Power(MW)', 'sum'),
        total_sunlight_hrs = ('Power(MW)', lambda x: (x > 0).sum())
    )    

    weather_df[['Temperature', 'Humidity']] = weather_df[['Temperature', 'Humidity']].replace(999, np.nan)

    weather_df['Temperature'] = (weather_df['Temperature'] - 32) * 5 / 9 + 273.15 # Convert Fahrenheit to Kelvin

    weather_df = weather_df.groupby('Date').agg(
        avg_temperature_kelvin = ('Temperature', 'mean'),
        avg_humidity = ('Humidity', 'mean')
    )

    full_data = pd.merge(pw_df, weather_df, on='Date')

    full_data['total_sunlight_hrs'] = round(full_data['total_sunlight_hrs'] * int(minute) / 60, 2)

    return full_data

if __name__ == "__main__":
    get_data_pw_output().to_csv("final_weather_power_data.csv")

