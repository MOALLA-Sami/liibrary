from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import book_router
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI!"}
app.include_router(book_router.router) 