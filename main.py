import json
import csv
import argparse 
from pydantic import ValidationError
from models import Customer 

def read_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        raw_data = json.load(file)
    return raw_data

def validate_data(raw_data_list):
    verified_data = []
    for row in raw_data_list:
        try:
            verified_user = Customer(**row)
            verified_data.append(verified_user)
        except ValidationError as e:
            print(f"\nERROR: Issue with the record ID {row.get('id')}!")
            print(e) 
    return verified_data

def write_csv(data_list, output_path):
    if not data_list:
        print("No valid data to write!")
        return
    headers = data_list[0].model_dump().keys()
    with open(output_path, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        for record in data_list:
            writer.writerow(record.model_dump())
    print(f"\nThe conversion process was successfully completed! File saved to: {output_path}")

if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Convert JSON data to CSV with Pydantic validation.")
    parser.add_argument("input_file", help="Path to the source JSON file (data/input.json)")
    parser.add_argument("output_file", help="Path for the output CSV file (data/output.csv)")

    args = parser.parse_args()

    input_file_path = args.input_file
    output_file_path = args.output_file 
    
    print(f"Starting conversion from {input_file_path} to {output_file_path}\n")
    
    try:
        read_raw_data = read_json(input_file_path)
        print(f"Read {len(read_raw_data)} raw data from the file.")
        
        clean_data_list = validate_data(read_raw_data)
        print(f"Number of records successfully validated by Pydantic: {len(clean_data_list)}")
        
        write_csv(clean_data_list, output_file_path)
        
    except FileNotFoundError:
        print(f"ERROR: The file '{input_file_path}' was not found. Please check the path and try again.")
    except json.JSONDecodeError:
        print(f"ERROR: The file '{input_file_path}' is not a valid JSON file.")