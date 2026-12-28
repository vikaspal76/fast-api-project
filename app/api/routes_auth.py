from fastapi import APIRouter
from pydantic import BaseModel
from app.core.security import create_token

routers=APIRouter()

class AuthInput(BaseModel):
    username:str
    password:str


@routers.post("/login")
def login(auth:AuthInput):
    if(auth.username=="admin" and auth.password=="admin"):
        token=create_token({"sub":auth.username})
        return {"access_token":token}
    return {"error":"Invalid credential"}