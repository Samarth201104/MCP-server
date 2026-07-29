# Employee Management System using MCP

A CRUD-based Employee Management System built using:

- Streamlit (Frontend)
- FastAPI (Backend)
- FastMCP (MCP Server)
- JSON Database

## Architecture

```
Streamlit
    ↓
FastAPI
    ↓
FastMCP Client
    ↓
FastMCP Server
    ↓
crud.py
    ↓
data.json
```

## Features

- View Employees
- Add Employee
- Update Employee
- Delete Employee
- MCP-based communication between FastAPI and backend

## Run

### 1. Start MCP Server

```bash
fastmcp run backend/server.py --transport http
```

### 2. Start FastAPI

```bash
uvicorn api.main:app --reload --port 8001
```

### 3. Start Streamlit

```bash
streamlit run frontend/app.py
```