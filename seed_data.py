import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.models.user import User, Role, Status
from app.models.financial_record import FinancialRecord, RecordType
from datetime import datetime

async def seed_data():
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    await init_beanie(database=client.finance_db, document_models=[User, FinancialRecord])

    # Create users
    users = [
        User(username="viewer1", email="viewer@example.com", role=Role.VIEWER),
        User(username="analyst1", email="analyst@example.com", role=Role.ANALYST),
        User(username="admin1", email="admin@example.com", role=Role.ADMIN),
    ]
    for user in users:
        await user.insert()

    # Create records
    records = [
        FinancialRecord(amount=1000, type=RecordType.INCOME, category="Salary", date=datetime(2023, 1, 1), notes="Monthly salary", created_by=str(users[2].id)),
        FinancialRecord(amount=200, type=RecordType.EXPENSE, category="Food", date=datetime(2023, 1, 2), notes="Groceries", created_by=str(users[2].id)),
        FinancialRecord(amount=500, type=RecordType.INCOME, category="Freelance", date=datetime(2023, 1, 3), notes="Project payment", created_by=str(users[2].id)),
    ]
    for record in records:
        await record.insert()

    print("Data seeded successfully")

if __name__ == "__main__":
    asyncio.run(seed_data())