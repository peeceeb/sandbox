
import csv
import json

def convert_csv_to_json():

    with open("employee.csv", "r", newline="") as file:
        reader = csv.DictReader(file)
        records = []

        for rec in reader:
            try:
                if rec["salary"] == "":
                    rec["salary"] = None
                else:
                    rec["salary"] = int(rec["salary"])

            except (ValueError, TypeError):
                rec["salary"] = None

            records.append(rec)

    with open("employees.json", "w") as file:
        json.dump(records, file, indent=4)

    print("Records processed successfully")


convert_csv_to_json()
