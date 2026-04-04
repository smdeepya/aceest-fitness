import pytest
from app import create_app
from config import TestConfig
from database.db import init_db
import os

@pytest.fixture
def client():
    app = create_app()
    app.config.from_object(TestConfig)

    # Use test DB
    if os.path.exists(TestConfig.DATABASE):
        os.remove(TestConfig.DATABASE)

    init_db()

    with app.test_client() as client:
        yield client

    # Cleanup
    if os.path.exists(TestConfig.DATABASE):
        os.remove(TestConfig.DATABASE)