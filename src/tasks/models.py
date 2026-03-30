from sqlalchemy import Column,Integer,String, Boolean, ForeignKey
from src.utils.db import Base

class TaskManager(Base):
    __tablename__ ="tasks"
    id = Column(Integer, primary_key=True,autoincrement=True)
    title = Column(String(255))
    description = Column(String(500))
    is_completed = Column(Boolean,default=False)

    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))