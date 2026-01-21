'''
Docstring for weather_data_handy_col
For every column in the data, the script extract only useful columns and saves them into a new CSV file.
By concatenating all the dat files that are generated from weather_data.py.

The columns that are extracted are:
1. Date 
2. Time
3. Temperature
4. Humidity

'''


def get_temperature(row):
    # Extract temperature from the row
    for item in row[0].split():
        if item.endswith('00') and item.isnumeric():
            return int(item)/100


def get_humidity(row):
    # Extract humidity from the row
    for item in row[0].split():
        if item.isdigit() and 0 <= int(item) <= 100:
            return int(item)

def get_time(row):
    # Extract time from the row
    return row[0].split()[2]


def get_date(row):
    # Extract date from the row
    return row[0].split()[1][-8:]


