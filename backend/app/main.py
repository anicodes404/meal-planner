from fastapi import FastAPI

app = FastAPI(
    title="Meal Planner API",
    description="Family recipe library and meal planning application",
    version="0.1.0"
)

@app.get("/")
def root():
    return {
        "message": "The app is running. Let's eat."
    }

@app.get("/health")
def health_check():
    return{
        "status": "healthy"
    }

