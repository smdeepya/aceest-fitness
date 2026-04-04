import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = "aceest-secret-key"
    DATABASE = os.getenv("DATABASE_URL", "aceest_fitness.db")

class TestConfig(Config):
    DATABASE = "test_aceest.db"
    TESTING = True