import os

class Config:
    SECRET_KEY = "aceest-secret-key"
    DATABASE = os.getenv("DATABASE_URL", "aceest_fitness.db")

class TestConfig(Config):
    DATABASE = "test_aceest.db"
    TESTING = True