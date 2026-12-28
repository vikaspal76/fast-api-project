import os
from dotenv import load_dotenv
load_dotenv()

class Settings:
    PROJECT_NAME="CAR PRICE PREDICTION"
    API_KEY=os.getenv("API_KEY","DEMO_KEY")
    JWT_SECERET_KEY=os.getenv("JWT_SECRET_KEY")
    JWT_ALGO="HS256"
    REDIS_URL=os.getenv("REDIS_URL")
    MODEL_PATH="app/model/model.pkl"

setting=Settings()
