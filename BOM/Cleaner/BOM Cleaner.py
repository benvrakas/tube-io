import os
import time
import glob
import pandas as pd
from datetime import datetime
from tabulate import tabulate

# Function to process each file
def process_file(filename):
    # Check if input file and "partnames.txt" exist in the local directory
    if not os.path.isfile(filename) or not os.path.isfile('partnames.txt'):
        print(f"Files '{filename}' and 'partnames.txt' should exist in the local directory.")
        return

    print(f"Found required files! Starting processing {filename}...\n")
    time.sleep(1)

    # Ingest 'partnames.txt' as two dictionaries
    purchase_dict = {}
    print_dict = {}

    with open('partnames.txt', 'r') as file:
        lines = file.readlines()
        current_dict = None

        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if line.startswith('!'):
                if line == '!purchase':
                    current_dict = purchase_dict
                elif line == '!print':
                    current_dict = print_dict
            else:
                try:
                    key, value = line, lines[i+1].strip()
                    current_dict[key] = value
                    print(f"Read pair: {key} -> {value}")
                    i += 1
                    time.sleep(0.01)  # 10ms pause between each pair
                except IndexError:
                    print("The file ended unexpectedly while reading a key-value pair.")
                    break
            i += 1

        print("\nRead complete! Processed 'partnames.txt' into dictionaries.\n")

    # Give a one second pause between dictionaries
    time.sleep(1)

    # Load the Excel file
    df = pd.read_excel(filename)

    # Delete all columns except 'Part Number' and 'QTY'
    df = df[['Part Number', 'QTY']]

    # Delete rows where QTY is 0
    df = df[df['QTY'] != 0]

    # Replace Part Number with values from dictionaries, and delete rows where no match found
    df['Part Number'] = df['Part Number'].map(purchase_dict).fillna(df['Part Number'].map(print_dict))
    df = df.dropna(subset=['Part Number'])

    # Group by Part Number and sum the QTY
    df = df.groupby('Part Number').sum().reset_index()

    # Get current datetime
    now = datetime.now()
    dt_string = now.strftime("%d-%m-%Y_%H-%M-%S")

    # Create directory to save output files
    os.makedirs(f'{os.path.splitext(filename)[0]}_{dt_string}', exist_ok=True)

    # Save to Purchase and Print txt files
    purchase_df = df[df['Part Number'].isin(purchase_dict.values())]
    print_df = df[df['Part Number'].isin(print_dict.values())]
    with open(f'{os.path.splitext(filename)[0]}_{dt_string}/Purchase_{dt_string}.txt', 'w') as f:
        f.write(tabulate(purchase_df, headers='keys', tablefmt='psql', showindex=False))

    with open(f'{os.path.splitext(filename)[0]}_{dt_string}/Print_{dt_string}.txt', 'w') as f:
        f.write(tabulate(print_df, headers='keys', tablefmt='psql', showindex=False))

    # Save the processed dataframe as "BOM (DATE AND TIME).xlsx"
    df.to_excel(f'{os.path.splitext(filename)[0]}_{dt_string}/BOM_{dt_string}.xlsx', index=False)

    print(f"\nSuccessfully completed all tasks! Files have been written to the directory '{os.path.splitext(filename)[0]}_{dt_string}'")

    # Add a 5 second pause before closing
    time.sleep(5)

# Get all xlsx files in the root directory
xlsx_files = glob.glob('*.xlsx')

# Process each file
for filename in xlsx_files:
    process_file(filename)
