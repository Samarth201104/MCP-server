import json

from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastmcp import Client
from pydantic import BaseModel

# MCP Server URL
MCP_SERVER_URL = "http://127.0.0.1:8000/mcp"

client = Client(MCP_SERVER_URL)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await client.__aenter__()
    yield
    await client.__aexit__(None, None, None)


app = FastAPI(
    title="Employee API",
    lifespan=lifespan
)


class Employee(BaseModel):
    name: str
    email: str
    department: str
    salary: int
    city: str


@app.get("/")
async def home():
    return {"message": "FastAPI is connected to MCP Server"}


@app.get("/employees")
async def get_all_employees():
    result = await client.call_tool("get_all")
    return json.loads(result.content[0].text)


@app.get("/employees/{employee_id}")
async def get_employee(employee_id: int):

    result = await client.call_tool(
        "get_by_id",
        {"employee_id": employee_id}
    )
    return json.loads(result.content[0].text)


@app.post("/employees")
async def create_employee(employee: Employee):

    result = await client.call_tool(
        "create",
        employee.model_dump()
    )
    return json.loads(result.content[0].text)

@app.put("/employees/{employee_id}")
async def update_employee(
    employee_id: int,
    employee: Employee
):

    payload = employee.model_dump()
    payload["employee_id"] = employee_id

    result = await client.call_tool(
        "update",
        payload
    )
    return json.loads(result.content[0].text)


@app.delete("/employees/{employee_id}")
async def delete_employee(employee_id: int):

    result = await client.call_tool(
        "delete",
        {"employee_id": employee_id}
    )

    return json.loads(result.content[0].text)