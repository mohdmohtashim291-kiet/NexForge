import json


class EmployeeLoader:

    def __init__(self, filename="employees.json"):
        self.filename = filename

    def load_employees(self):

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                employees = json.load(file)

            print(f"\nTotal Employees Loaded: {len(employees)}")

            return employees

        except FileNotFoundError:
            print(f"Error: '{self.filename}' not found.")
            return []

        except json.JSONDecodeError:
            print(f"Error: '{self.filename}' contains invalid JSON.")
            return []