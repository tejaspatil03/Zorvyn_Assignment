from app.models.financial_record import FinancialRecord, RecordType
from app.models.user import User
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from typing import List, Optional
from datetime import datetime
from bson import ObjectId

class RecordService:
    def __init__(self, db_client: AsyncIOMotorClient):
        self.db = db_client

    async def create_record(self, record_data: dict, user_id: str) -> FinancialRecord:
        record = FinancialRecord(**record_data, created_by=user_id)
        await record.insert()
        return record

    async def get_records(self, filters: dict) -> List[FinancialRecord]:
        query = {}
        if "date_from" in filters:
            query["date"] = {"$gte": filters["date_from"]}
        if "date_to" in filters:
            query.setdefault("date", {})["$lte"] = filters["date_to"]
        if "category" in filters:
            query["category"] = filters["category"]
        if "type" in filters:
            query["type"] = filters["type"]
        return await FinancialRecord.find(query).to_list()

    async def get_record_by_id(self, record_id: str) -> Optional[FinancialRecord]:
        return await FinancialRecord.get(ObjectId(record_id))

    async def update_record(self, record_id: str, update_data: dict) -> Optional[FinancialRecord]:
        record = await self.get_record_by_id(record_id)
        if record:
            for key, value in update_data.items():
                setattr(record, key, value)
            await record.save()
        return record

    async def delete_record(self, record_id: str) -> bool:
        record = await self.get_record_by_id(record_id)
        if record:
            await record.delete()
            return True
        return False

    async def get_summary(self) -> dict:
        pipeline = [
            {
                "$group": {
                    "_id": "$type",
                    "total": {"$sum": "$amount"},
                    "categories": {
                        "$push": {
                            "category": "$category",
                            "amount": "$amount"
                        }
                    }
                }
            }
        ]
        results = await FinancialRecord.aggregate(pipeline).to_list(length=None)
        summary = {"total_income": 0, "total_expenses": 0, "net_balance": 0, "category_breakdown": {}}
        for result in results:
            if result["_id"] == RecordType.INCOME:
                summary["total_income"] = result["total"]
            elif result["_id"] == RecordType.EXPENSE:
                summary["total_expenses"] = result["total"]
            # Category breakdown
            for cat in result["categories"]:
                cat_name = cat["category"]
                if cat_name not in summary["category_breakdown"]:
                    summary["category_breakdown"][cat_name] = {"income": 0, "expense": 0}
                if result["_id"] == RecordType.INCOME:
                    summary["category_breakdown"][cat_name]["income"] += cat["amount"]
                else:
                    summary["category_breakdown"][cat_name]["expense"] += cat["amount"]
        summary["net_balance"] = summary["total_income"] - summary["total_expenses"]
        return summary