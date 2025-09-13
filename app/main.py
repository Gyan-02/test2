from fastapi import FastAPI
from app.routers import employees,auth
from fastapi.responses import FileResponse
import os

app = FastAPI()

# include the employee router
app.include_router(employees.router)
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "FastAPI is working!"}

@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return FileResponse(os.path.join("app", "static", "favicon.ico"))