import os
from dotenv import load_dotenv

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

app = FastAPI()

# Development origins — cho cả localhost và 127.0.0.1
origins = [
    "http://127.0.0.1:3000",
    "http://localhost:3000",
    # thêm các origin dev khác nếu cần, ví dụ "http://localhost:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- DEBUG: optional logging middleware to help find 400 cause ---
@app.middleware("http")
async def log_requests(request: Request, call_next):
    # in method + path để debug
    print(f"--> Incoming: {request.method} {request.url.path} Origin={request.headers.get('origin')}")
    response = await call_next(request)
    print(f"<-- Response: {request.method} {request.url.path} status_code={response.status_code}")
    return response

# Optional: temporary explicit OPTIONS route for debugging
@app.options("/api/user/register")
async def options_register():
    # trả header CORS nếu muốn; CORSMiddleware thường xử lý tự động
    return Response(status_code=200)

# import routers AFTER middleware
from routers.User_routes import router as user_router
from routers.Job_Routes import router as job_router
from routers.Skills_routers import router as skill_router
from routers.Company_routes import router as company_router
from routers.Profile_route import router as profile_router
from routers.Application_routes import router as Application_router
from routers.Location_route import router as Location_router

app.include_router(user_router, prefix="/api")
app.include_router(job_router, prefix="/api")
app.include_router(skill_router, prefix="/api")
app.include_router(company_router, prefix="/api")
app.include_router(profile_router, prefix="/api")
app.include_router(Application_router, prefix="/api")
app.include_router(Location_router, prefix="/api")

@app.get("/")
def home():
    return {"message": "Welcome to the Book Library API"}
