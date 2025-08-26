from fastapi import APIRouter, BackgroundTasks, HTTPException, status, Request, Response, Depends
from database.config import user_table, database

from utils.email_confirmation import send_confirmation_email
from models.user import UserIn, UserLogin
from utils.setting import (
                      create_confirmation_token, create_access_token, 
                      decode_confirmation_token, get_password_hash, 
                      get_user, verify_password, oauth2_scheme, get_current_user
                      )

router = APIRouter()

@router.get("/")
def homepage(request: Request, user: str = Depends(get_current_user)):
    return  {"request": request, "user": user}

@router.get("/users", status_code=200)
async def get_users():
    query = user_table.select()
    return await database.fetch_all(query)

@router.post("/register", status_code=201)
async def register_user(user: UserIn, request: Request, background_task: BackgroundTasks):
    cond = await get_user(user.email)
    if cond:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail= "User with the email already exists")
    hashed_password = get_password_hash(user.password)
    query = user_table.insert().values(first_name=user.first_name, middle_name=user.middle_name, last_name=user.last_name, email=user.email, password = hashed_password, confirmed=False)
    await database.execute(query)
    confirmation_url = request.url_for(
                "confirm_email", 
                token=create_confirmation_token(user.email))
    background_task.add_task(send_confirmation_email, user.email, confirmation_url)
    return {
        "Message": "User has been created successfully. Please confirm your email",
        "confirmation_url": confirmation_url
        }

@router.post("/login", status_code=200)
async def login_user(user: UserLogin):
    cond = await get_user(user.email)
    if not cond:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User with the email does not exist")
    hashed_password = cond["password"]
    # password=get_pwd(user.password)
    if not verify_password(user.password,hashed_password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect password")
    if not cond["confirmed"]:
        raise HTTPException(status_code=401, detail="User has not confirmed email")
    
    token = create_access_token(cond["id"])
    return {"Message": "User has been logged in successfully",
                    "token": "Bearer " + token}

@router.get("/confirm-email/{token}", name="confirm_email")
async def confirm_email(token: str):
    email = decode_confirmation_token(token)
    query = (
        user_table.update().where(user_table.c.email==email).values(confirmed=True)
    )
    await database.execute(query)
    return {"message": "User confirmed"}

@router.post("/logout", status_code=200)
async def logout(response: Response, token: str = Depends(oauth2_scheme)):
    response.delete_cookie("Authorization")  
    return {"Message": "User has been logged out successfully"}