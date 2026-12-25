from fastapi import FastAPI

app = FastAPI(
    title="MURORA",
    description="Every Rupee Has a Story",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to MURORA!",
        "status": "Running"
    }
