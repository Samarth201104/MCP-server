from fastmcp import FastMCP
from crud import (
    get_all_employees,
    get_employee_by_id,
    create_employee,
    update_employee,
    delete_employee,
)   
mcp = FastMCP("Employee CRUD Server")


@mcp.tool
def get_all():
    return get_all_employees()


@mcp.tool
def get_by_id(employee_id: int):
    employee = get_employee_by_id(employee_id)

    if employee:
        return employee

    return {"message": f"Employee with ID {employee_id} not found."}


@mcp.tool
def create(
    name: str,
    email: str,
    department: str,
    salary: int,
    city: str,
):

    return create_employee(
        name,
        email,
        department,
        salary,
        city,
    )


@mcp.tool
def update(
    employee_id: int,
    name: str,
    email: str,
    department: str,
    salary: int,
    city: str,
):

    employee = update_employee(
        employee_id,
        name,
        email,
        department,
        salary,
        city,
    )

    if employee:
        return employee

    return {"message": f"Employee with ID {employee_id} not found."}


@mcp.tool
def delete(employee_id: int):

    employee = delete_employee(employee_id)

    if employee:
        return {
            "message": "Employee deleted successfully.",
            "employee": employee,
        }

    return {"message": f"Employee with ID {employee_id} not found."}


if __name__ == "__main__":
    mcp.run()