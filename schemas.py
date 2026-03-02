from pydantic import BaseModel, ConfigDict
from typing import ClassVar

class TodoBase(BaseModel):
    title: str
    description: str | None = None
    completed: bool = False

class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    id: int
    # Pydantic v2 uses `model_config` with `from_attributes` instead of `orm_mode`.
    model_config: ClassVar[ConfigDict] = ConfigDict(from_attributes=True)

   