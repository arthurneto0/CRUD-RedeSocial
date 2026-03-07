from pydantic import BaseModel

class CreatePost(BaseModel):
    title: str
    content: str
    user_id: int

class ResponsePost(CreatePost):
    id: int

class UpdatePost(BaseModel):
    title: str | None = None
    content: str | None = None