import csv
import os
from datetime import datetime

# The CSV file will be created in your root project folder
CSV_FILE_PATH = "results.csv"

def init_csv():
    """Creates the CSV file and writes the header if it doesn't exist."""
    if not os.path.exists(CSV_FILE_PATH):
        with open(CSV_FILE_PATH, mode='w', newline='') as file:
            writer = csv.writer(file)
            # These exact columns will make building your Pandas graphs super easy later
            writer.writerow(["Timestamp", "Algorithm", "Operation", "File_Size_MB", "Time_sec", "CPU_Percent", "Energy_Joules"])

def log_to_csv(algo_name, operation, file_size, exec_time, cpu_percent, energy):
    """Appends a single measurement record to the CSV."""
    init_csv() # Ensure the file and headers exist
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(CSV_FILE_PATH, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([timestamp, algo_name, operation, file_size, f"{exec_time:.6f}", cpu_percent, f"{energy:.6f}"])
