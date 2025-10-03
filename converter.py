# converter.py

import csv
import json
import argparse

def convert_csv_to_json(csv_path, json_path):
    """
    Reads data from a CSV file and converts it to a JSON file.

    Each row in the CSV is treated as a separate JSON object.
    """
    # This list will hold all the dictionary objects from our CSV rows.
    data = []

    try:
        # 'with open' ensures the file is properly closed even if errors occur.
        # 'r' stands for read mode.
        with open(csv_path, mode='r', encoding='utf-8') as csv_file:
            # csv.DictReader is a great choice because it reads rows as dictionaries,
            # automatically using the first row (header) as keys. This is much
            # more intuitive than working with lists of lists.
            csv_reader = csv.DictReader(csv_file)

            # We can simply iterate over the reader and append each row's dictionary to our list.
            for row in csv_reader:
                data.append(row)

        # 'w' stands for write mode. If the file exists, it will be overwritten.
        with open(json_path, mode='w', encoding='utf-8') as json_file:
            # json.dump() writes the Python object (our list of dictionaries) to the file.
            # 'indent=4' is the key to making the JSON output readable. It adds
            # formatting with 4-space indentation.
            json.dump(data, json_file, indent=4)
        
        print(f"✅ Successfully converted '{csv_path}' to '{json_path}'")

    except FileNotFoundError:
        print(f"❌ Error: The file '{csv_path}' was not found.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    # argparse is the standard way to create command-line interfaces in Python.
    # It's robust and handles help messages automatically.
    parser = argparse.ArgumentParser(description="Convert a CSV file to a JSON file.")
    
    # We add two 'positional arguments': the input file and the output file.
    # The script won't run without them.
    parser.add_argument("csv_file_path", help="The path to the input CSV file.")
    parser.add_argument("json_file_path", help="The path for the output JSON file.")
    
    args = parser.parse_args()
    
    # Call our main function with the parsed arguments.
    convert_csv_to_json(args.csv_file_path, args.json_file_path)