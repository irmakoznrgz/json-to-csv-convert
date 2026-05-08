# JSON to CSV Converter (CLI Tool)

A lightweight and robust Command Line Interface (CLI) tool that safely converts JSON data into CSV format using Python and Pydantic.

## Features
- Reads raw JSON files.
- Strictly validates data types and structures using **Pydantic (v2)**.
- Handles missing or incorrect data fields gracefully.
- Converts validated data into a clean, flat CSV file.

## Requirements
- Python 3.10+
- Pydantic

## Installation

1. Clone the repository:
   git clone [https://github.com/irmakoznrgz/json-to-csv-convert.git](https://github.com/irmakoznrgz/json-to-csv-convert.git)

2. Navigate to the project directory:
   cd json-to-csv-convert

3. Create a virtual environment and activate it:
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`

4. Install dependencies:
   pip install -r requirements.txt

## Usage

Run the script from the terminal by providing the input JSON file and the desired output CSV file name:
   python main.py data/input.json data/output.csv

Use the -h flag for help:
   python main.py -h
