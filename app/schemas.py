
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import date

# Schema for creating a new employee
class EmployeeIn(BaseModel):
    employee_id: str = Field(..., example="E123")
    name: str
    department: str
    salary: float
    joining_date: date
    skills: List[str] = []

# Schema for updating an employee (all fields optional)
class EmployeeUpdate(BaseModel):
    name: Optional[str]
    department: Optional[str]
    salary: Optional[float]
    joining_date: Optional[date]
    skills: Optional[List[str]]

# Schema for returning employee data (with _id as string)
class EmployeeOut(EmployeeIn):
    id: Optional[str]
