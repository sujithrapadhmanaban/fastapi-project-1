from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional


class ItemBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=50)
    description: Optional[str] = Field(None, max_length=200)


class ItemCreate(ItemBase):
    pass


class ItemResponse(ItemBase):
    id: str
    created_at: datetime
    updated_at: datetime

    # ✅ NEW WAY (Pydantic v2)
    model_config = ConfigDict(from_attributes=True)