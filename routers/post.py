from fastapi import APIRouter, status, HTTPException
from schemas.post import CreatePost, ResponsePost, UpdatePost
from services import post_service
router = APIRouter(prefix="/posts", tags=["Posts"])

##Criando o post
@router.post("/", response_model=ResponsePost, status_code=status.HTTP_201_CREATED)
async def createPost(post: CreatePost):
    result = post_service.createPost(post)
    if not result:
        raise HTTPException(status_code=404, detail="Usuário não existe")
    return result

@router.get("/", response_model=list[ResponsePost], status_code=status.HTTP_200_OK)
async def listPosts():
    posts = post_service.listPosts()
    return posts

@router.get("/{id}", response_model=ResponsePost, status_code=status.HTTP_200_OK)
async def getPost(id: int):
    post = post_service.getPost(id)
    if not post:
        raise HTTPException(status_code=404, detail="Postagem não existe")
    return post

@router.patch("/{id}", response_model=ResponsePost, status_code=status.HTTP_200_OK)
async def updatePost(id: int, updatePost: UpdatePost):
    post = post_service.updatePost(id, updatePost)
    return post