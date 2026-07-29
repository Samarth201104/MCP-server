import json
from pathlib import Path

DATA_FILE = Path("backend/data.json")

def load_data():
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def get_all_employees():
    return load_data()


def get_employee_by_id(employee_id):
    employees = load_data()

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    return None


def create_employee(name, email, department, salary, city):
   
    employees = load_data()

    if employees:
        new_id = max(employee["id"] for employee in employees) + 1
    else:
        new_id = 1

    new_employee = {
        "id": new_id,
        "name": name,
        "email": email,
        "department": department,
        "salary": salary,
        "city": city
    }

    employees.append(new_employee)
    save_data(employees)

    return new_employee


def update_employee(employee_id, name, email, department, salary, city):
    employees = load_data()

    for employee in employees:
        if employee["id"] == employee_id:
            employee["name"] = name
            employee["email"] = email
            employee["department"] = department
            employee["salary"] = salary
            employee["city"] = city

            save_data(employees)
            return employee

    return None


def delete_employee(employee_id):
    employees = load_data()

    for employee in employees:
        if employee["id"] == employee_id:
            employees.remove(employee)
            save_data(employees)
            return employee

    return None