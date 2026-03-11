from pydantic import BaseModel, EmailStr

class CreatePost(BaseModel):
    title: str
    content: str
    user_id: int

class ResponsePost(CreatePost):
    id: int
    user_email: EmailStr

class UpdatePost(BaseModel):
    title: str | None = None
    content: str | None = None