from fastapi import FastAPI
from data_manager import DataManager
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()
data_manager = DataManager()

@app.on_event("startup")
async def startup_event():
    data_manager.seed_data()

@app.get("/dailyaffirmation/{user_id}")
def get_daily_affirmation(user_id: str):
    affirmation = data_manager.get_random_affirmation()
    return {"user_id": user_id, "affirmation": affirmation}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

