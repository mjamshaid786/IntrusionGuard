import pandas as pd
import os

# Let's look inside the data folder
data_folder = 'data/'
files = os.listdir(data_folder)

print(f"I found {len(files)} files in your data folder!")

# Let's try to open one (Pick one of your file names here)
# For example: 'Monday-WorkingHours.pcap_ISCX.csv'
sample_file = os.path.join(data_folder, files[0]) 

print(f"Opening {sample_file}...")
df = pd.read_csv(sample_file)

print("--- DATA SUMMARY ---")
print(f"Total Rows: {len(df)}")
print(f"Total Columns: {len(df.columns)}")
print("\nFirst 5 rows of data:")
print(df.head())