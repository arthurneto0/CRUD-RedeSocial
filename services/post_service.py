from services import user_service
posts = []
_next_id = 1
def createPost(post):
    global _next_id
    user = user_service.get_user(post.user_id)
    if not user:
        return None
    postInfo = post.model_dump()
    postInfo["id"] = _next_id
    postInfo["user_email"] = user["email"]
    _next_id += 1
    posts.append(postInfo)
    return postInfo

def listPosts():
    return posts

def getPost(id: int):
    for post in posts:
        if post["id"] == id:
            return post
    return None

def updatePost(id: int, postUpdate):
    post = getPost(id)
    if not post:
        return None
    updates = postUpdate.model_dump(exclude_unset=True)
    post.update(updates)
    return post

def deletePost(id: int):
    for i, post in enumerate(posts):
        if post["id"] == id:
            posts.pop(i)
            return True
    return False

def delete_posts_by_user(id: int):
    global posts
    posts = [post for post in posts if post["user_id"] != id]
    
    