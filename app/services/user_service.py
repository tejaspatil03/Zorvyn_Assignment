from app.models.user import User
from motor.motor_asyncio import AsyncIOMotorClient
from typing import List, Optional

class UserService:
    def __init__(self, db_client: AsyncIOMotorClient):
        self.db = db_client

    async def get_user_by_id(self, user_id: str) -> Optional[User]:
        return await User.get(user_id)

    async def get_all_users(self) -> List[User]:
        return await User.find().to_list()