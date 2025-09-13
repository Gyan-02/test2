from fastapi import APIRouter, HTTPException
from app.db import employees_col
from app.schemas import EmployeeIn, EmployeeUpdate

router = APIRouter()

@router.post("/employees", status_code=201)
async def create_employee(emp: EmployeeIn):
    exists = await employees_col.find_one({"employee_id": emp.employee_id})
    if exists:
        raise HTTPException(status_code=400, detail="employee_id must be unique")
    doc = emp.dict()
    await employees_col.insert_one(doc)
    return {"message": "created", "employee": doc}

@router.get("/employees/{employee_id}")
async def get_employee(employee_id: str):
    doc = await employees_col.find_one({"employee_id": employee_id})
    if not doc:
        raise HTTPException(status_code=404, detail="Not found")
    doc["_id"] = str(doc["_id"])
    return doc

@router.put("/employees/{employee_id}")
async def update_employee(employee_id: str, updates: EmployeeUpdate):
    data = updates.dict(exclude_unset=True)
    if not data:
        raise HTTPException(400, "No fields provided to update")
    result = await employees_col.update_one({"employee_id": employee_id}, {"$set": data})
    if result.matched_count == 0:
        raise HTTPException(404, "Not found")
    updated = await employees_col.find_one({"employee_id": employee_id})
    updated["_id"] = str(updated["_id"])
    return updated

@router.delete("/employees/{employee_id}")
async def delete_employee(employee_id: str):
    res = await employees_col.delete_one({"employee_id": employee_id})
    if res.deleted_count == 0:
        raise HTTPException(404, "Not found")
    return {"message": "deleted"}
