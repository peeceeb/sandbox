employees = [
    {"id": 101, "name": "Rahul", "salary": 50000},
    {"id": 102, "name": "Amit", "salary": 60000},
    {"id": 103, "name": "Priya", "salary": "ABC"},  # Invalid salary
    {"id": 104, "name": "Sneha", "salary": 70000},
    {"id": 105, "name": "Raj", "salary": 45000},
    {"id": 106, "name": "Neha", "salary": 55000},
    {"id": 107, "name": "Karan", "salary": 65000},
    {"id": 108, "name": "Anjali", "salary": 0},     # Invalid salary
    {"id": 109, "name": "Vikram", "salary": 80000},
    {"id": 110, "name": "Pooja", "salary": 75000},

    {"id": 111, "name": "Arjun", "salary": 52000},
    {"id": 112, "name": "Meera", "salary": 62000},
    {"id": 113, "name": "", "salary": 58000},       # Invalid name
    {"id": 114, "name": "Rohan", "salary": 90000},
    {"id": 115, "name": "Kavya", "salary": 48000},
    {"id": 116, "name": "Dev", "salary": 67000},
    {"id": 117, "name": "Isha", "salary": 72000},
    {"id": 118, "name": "Manish", "salary": "55000"},
    {"id": 119, "name": "Divya", "salary": 85000},
    {"id": 120, "name": "Suresh", "salary": 40000},

    {"id": 121, "name": "Nisha", "salary": 63000},
    {"id": 122, "name": "Ajay", "salary": 59000},
    {"id": 123, "name": "Varun", "salary": 71000}
]

def batch_generator(records, batch_size):
    start = 0

    while start < len(records):
        end = start + batch_size
        yield records[start:end]
        start = end

def validate_records(batch):

    valid_records = []
    invalid_records = []

    for employee in batch:

        try:
            employee_id = employee.get("id")
            name = employee.get("name")
            salary = float(employee.get("salary"))

            if not employee_id:
                raise ValueError("Missing employee ID")

            if not isinstance(name, str) or not name.strip():
                raise ValueError("Invalid employee name")

            if salary <= 0:
                raise ValueError("Salary must be positive")

            # Normalize salary into a numeric value
            employee["salary"] = salary

            valid_records.append(employee)

        except (TypeError, ValueError) as error:
            invalid_records.append({
                "employee": employee,
                "reason": str(error)
            })

    return valid_records, invalid_records

def process_records(valid_records):

    for employee in valid_records:

        bonus = employee["salary"] * 0.10

        print(
            f"ID: {employee['id']}, "
            f"Name: {employee['name']}, "
            f"Salary: {employee['salary']:.2f}, "
            f"Bonus: {bonus:.2f}"
        )


def main():

    batch_size = 10

    total_valid = 0
    total_invalid = 0

    batches = batch_generator(employees, batch_size)

    for batch_number, batch in enumerate(batches, start=1):

        print(f"\n{'='*50}")
        print(f"Processing Batch {batch_number}")
        print(f"Records received: {len(batch)}")
        print(f"{'='*50}")

        valid_records, invalid_records = validate_records(batch)

        print(f"Valid records: {len(valid_records)}")
        print(f"Invalid records: {len(invalid_records)}")

        # Process valid records
        process_records(valid_records)

        # Log invalid records
        for record in invalid_records:
            print(
                f"Rejected: {record['employee']} "
                f"| Reason: {record['reason']}"
            )

        total_valid += len(valid_records)
        total_invalid += len(invalid_records)

    print("\n========== FINAL SUMMARY ==========")
    print(f"Total records: {len(employees)}")
    print(f"Valid records: {total_valid}")
    print(f"Invalid records: {total_invalid}")


main()
