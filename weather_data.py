'''
    This script connects to the NOAA FTP server to search for and download weather data files
    based on a user-provided search term (radar station code). The files are saved into a specified directory. 

    This script can only get data for the year 2006 period. This data contains 5-minute ASOS weather observations.

    API: download_weather_data(search_term, download_dir)
'''

from ftplib import FTP
import os

def download_weather_data(search_term = None, download_dir = None):
    # Setup FTP connection parameters
    ftp_server = "ftp.ncdc.noaa.gov"
    ftp_directory = "/pub/data/asos-fivemin/6401-2006/"
    
    try:
        # Connecting to the FTP server
        print("Connecting to FTP server...")

        ftp = FTP(ftp_server)
        ftp.login()
        ftp.cwd(ftp_directory)

        # Get list of all files in the directory
        print("Fetching file list (this may take a moment)...")
        all_files = ftp.nlst()

        matches = [f for f in all_files if search_term.upper() in f.upper()]
        
        if not matches:
            print(f"No files found matching '{search_term}'.")
            return

        print(f"Found {len(matches)} matching file(s):")
        for i, f in enumerate(matches):
            print(f"[{i}] {f}")
        
        # 4. Download process
        choice = input("\nEnter the index number to download, or 'all' for all matches: ").strip().lower()
        
        files_to_download = []
        if choice == 'all':
            files_to_download = matches
        elif choice.isdigit() and int(choice) < len(matches):
            files_to_download = [matches[int(choice)]]
        else:
            print("Invalid selection.")
            return
        
        # Ensure target directory exists (use current working directory by default)
        if download_dir:
            save_dir = os.path.abspath(f"{download_dir}/{search_term}")
        else:
            save_dir = os.getcwd()
        os.makedirs(save_dir, exist_ok=True)

        

        for filename in files_to_download:
            print(f"Downloading {filename}...")
            local_path = os.path.join(save_dir, filename)
            with open(local_path, 'wb') as local_file:
                ftp.retrbinary(f'RETR {filename}', local_file.write)
            print(f"Successfully saved to {local_path}")

        ftp.quit()
        return save_dir
    except Exception as e:
        print(f"An error occurred: {e}")
        return None


if __name__ == "__main__":
    # Example: save downloaded files into the existing 'Station_data' folder
    download_weather_data('KDEN', download_dir='Station_data')  # Example search term for Denver International Airport