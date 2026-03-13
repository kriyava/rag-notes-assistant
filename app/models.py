from pydantic import BaseModel, Field


class NoteIn(BaseModel):
    title: str = Field(min_length=2, max_length=120)
    content: str = Field(min_length=20)


class AskIn(BaseModel):
    question: str = Field(min_length=5, max_length=300)

