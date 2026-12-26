import asyncio
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.infrastructure.db.connection import engine, Base, SessionLocal
from app.infrastructure.db.models import RoleDB

@pytest.fixture(scope="session", autouse=True)
def clean_database():
    """Purges and rebuilds database schemas and role seeds to guarantee test isolation."""
    async def reset():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
            await conn.run_sync(Base.metadata.create_all)

        # Seed default roles required by student/faculty validation rules
        async with SessionLocal() as db:
            roles = [
                RoleDB(name="ADMIN", description="System Administrator controls"),
                RoleDB(name="FACULTY", description="Faculty instructors evaluation access"),
                RoleDB(name="STUDENT", description="Students code upload portal access")
            ]
            db.add_all(roles)
            await db.commit()

    # Execute async database clean lifecycle in main loop
    asyncio.run(reset())
    yield

@pytest.fixture(scope="module")
def client():
    """Provides a synchronous TestClient wrapper for API routing testing."""
    with TestClient(app) as c:
        yield c
