from fastapi import FastAPI
from app.controller.customerController import router as customer_router

app = FastAPI(
    title="Banking Customer Management API",
    version="v-1.0.0",
)

app.include_router(customer_router)
