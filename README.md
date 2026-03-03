**README.md — Project 3: Employee Management API (FastAPI)**

```markdown
# Employee Management API

A high-performance REST API built with FastAPI and Pydantic for managing employee records with automatic validation and interactive documentation.

## Tech Stack
- Python 3.x
- FastAPI
- Pydantic
- Uvicorn
- Postman (for testing)

## Features
- Get all employees with optional department filter
- Get employee by ID
- Create employee with automatic validation
- Update employee details
- Delete employee
- Get salary statistics and department summary

## Project Structure
employee-management-fastapi/
├── venv/
├── app.py
├── requirements.txt
└── README.md
## Setup & Run

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/employee-management-fastapi.git
cd employee-management-fastapi

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the server
uvicorn app:app --reload --port 8000
Server runs at: http://127.0.0.1:8000
Interactive API Docs: http://127.0.0.1:8000/docs
API Endpoints
Method
Endpoint
Description
GET
/employees
Get all employees
GET
/employees?department=HR
Filter by department
GET
/employees/
Get employee by ID
POST
/employees
Create new employee
PUT
/employees/
Update employee
DELETE
/employees/
Delete employee
GET
/employees/stats/summary
Get salary statistics
Sample Request (POST)
{
  "name": "Sara Connor",
  "department": "Finance",
  "salary": 90000,
  "email": "sara@company.com"
}
Sample Response
{
  "id": 4,
  "name": "Sara Connor",
  "department": "Finance",
  "salary": 90000,
  "email": "sara@company.com"
}