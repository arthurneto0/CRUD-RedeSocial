from services import post_service

users = []
user_id = 1
def create_user(user):
    global user_id
    userInfo = user.model_dump()
    userInfo["id"] = user_id
    user_id += 1
    users.append(userInfo)
    return userInfo

def list_users():
    return users

def get_user(user_id: int):
        for user in users:
            if user["id"] == user_id:
                return user
        return None

def updateUser(user_id: int, name = str):
    user = get_user(user_id)
    if not user:
        return None
    if name:
        user["name"] = name
    return user

def deleteUser(user_id: int):
    for i, user in enumerate(users):
        if user["id"] == user_id:
            users.pop(i)
            post_service.delete_posts_by_user(user_id)
            return True
    return False