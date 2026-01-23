import pandas as pd
import glob
import os

# --- PATH FINDER ---
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
data_folder = os.path.join(project_root, 'data')

def merge_all_csvs():
    # 1. Find all files ending in .csv in the data folder
    all_files = glob.glob(os.path.join(data_folder, "*.csv"))
    
    if not all_files:
        print("❌ No CSV files found in the data folder!")
        return

    print(f"Found {len(all_files)} files. Merging now...")

    # 2. Read each file and put them in a list
    # ignore_index=True resets the row numbers so they go from 0 to the end correctly
    df_list = []
    for filename in all_files:
        print(f"Reading: {os.path.basename(filename)}...")
        # We use low_memory=False because these files are very large
        df = pd.read_csv(filename, low_memory=False)
        df_list.append(df)

    # 3. Concatenate (Stack) them all together
    merged_df = pd.concat(df_list, axis=0, ignore_index=True)

    # 4. Save the final "Master File"
    output_path = os.path.join(data_folder, "cicids2017_merged.csv")
    print(f"Saving merged file to: {output_path}")
    merged_df.to_csv(output_path, index=False)
    print("✅ Done! You now have one big dataset.")

if __name__ == "__main__":
    merge_all_csvs()