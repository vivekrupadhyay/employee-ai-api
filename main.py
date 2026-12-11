from fastapi import FastAPI
from routers.employee import router as employee_router

app = FastAPI(
    title="Employee AI API"
)

app.include_router(employee_router)