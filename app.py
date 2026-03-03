from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, List

app = FastAPI(
    title='Employee Management API',
    description='A REST API built with FastAPI to manage employee',
    version='1.0.0'
)

#Pydantic Models(schemas)
class EmployeeCreate(BaseModel):
    name:str = Field(...,min_length=2, description='Employee full name')
    department:str = Field(...,description='Department name')
    salary:float = Field(...,gt=0, description='Must be postive')
    email:str = Field(...,description='Work email')

class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    department: Optional[str] = None
    salary: Optional[float] = Field(None, gt=0)
    email: Optional[str] = None

class Employee(EmployeeCreate):
    id:int

# In-memory store
employees:dict = {
    1:Employee(id=1, name='John Doe', department='Engineering', salary=85000, email='john@company.com'),
    2:Employee(id=2, name='jane Smith', department='Marketing', salary=75000, email='jane@company.com'),
    3:Employee(id=3, name='Bob Lee', department='HR', salary=65000, email='bob@company.com')
}
next_id = 4

#Routes
@app.get('/employees', response_model = List[Employee], tags = ['Employees'])
def get_all_employees(department:Optional[str] = None):
    '''Get all employees.Optionally filter by department.'''
    result = list(employees.values())
    if department:
        result = [e for e in result if e.department.lower() == department.lower()]
    return result

@app.get('/employees/{employee_id}', response_model = Employee, tags = ['Employees'])
def get_eomployee(employee_id:int):
    '''Get a single employee by ID.'''
    employee = employees.get(employee_id)
    if not employee:
        raise HHTPException(status_code = 404, detail = 'Employee not found')
    return employee

@app.post('/employees', response_model = Employee, status_code = 201, tags = ['Employees'])
def create_employee(emp:EmployeeCreate):
    '''Create a new employee. All field required.'''
    global next_id
    new_emp = Employee(id = next_id, **emp.dict())
    employees[next_id] = new_emp
    next_id
    return new_emp

@app.put('/employees/{employee_id}', response_model = Employee, tags = ['Employees'])
def update_employee(employee_id: int, emp:EmployeeUpdate):
    '''Update an employee. Only send fields you want to change.'''
    existing = employees.get(employee_id)
    if not existing:
        raise HHTPException(status_code = 404, detail = 'Employee not found')
    update_data = emp.dict(exclude_unset = True)
    updated = existing.copy(update = update_data)
    employees[employee_id] = updated
    return updated

@app.delete('/employees/{employee_id}', tags = ['Employees'])
def delete_employee(employee_id:int):
    '''Delete an employee by ID.'''
    if employee_id not in employees:
        raise HHTPException(status_code = 404, detail = 'Employee not found')
    del employees[employee_id]
    return {'message':f'Employee{employee_id} deleted successfully'}

@app.get('/employee/stats/summary', tags = ['Stats'])
def get_stats():
    '''Get summary statistics of all employees.'''
    if not employees:
        return {'count':0}
    salaries = [e.salary for e in employees.values()]
    by_dept = {}
    for e in employees.values():
        by_dept[e.department] = by_dept.get(e.department, 0) + 1
    return{
        'total_employees':len(employees),
        'avg_salary':sum(salaries)/len(salaries),
        'max_salary':max(salaries),
        'min_salary':min(salaries),
        'by_department':by_dept
    }