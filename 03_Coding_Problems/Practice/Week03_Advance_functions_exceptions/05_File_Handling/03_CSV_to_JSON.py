"""
Write a function called convert_csv_to_json() that:
1. Reads employees.csv using csv.DictReader().
2. Stores all employee records in a Python list.
3. Converts salary from string to integer.
4. Saves all employee records into employees.json using json.dump() with indent=4.
"""


import csv
import json

def convert_csv_to_json():

    with open("employee.csv", "r", newline="") as file:
        reader = csv.DictReader(file)
        records = []

        for rec in reader:
            try:
                if rec["salary"]!="":
                    rec["salary"] = int(rec["salary"])
                else:
                    rec["salary"]=None
            except ValueError:
                rec["salary"]=None

            records.append(rec)

    with open("employees.json", "w") as file:
        json.dump(records, file, indent=4)


convert_csv_to_json()
