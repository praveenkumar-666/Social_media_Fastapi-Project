from pydantic import BaseModel, ConfigDict, EmailStr
from datetime import datetime
from typing import Optional,Literal




class UserOut(BaseModel):
    id : int
    email : EmailStr
    created_at : datetime

    model_config = ConfigDict(from_attributes=True)


class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True
   

class CreatePost(PostBase):
    pass

class PostResponse(PostBase):
    id : int
    created_at : datetime
    user_id : int
    user : UserOut

    model_config = ConfigDict(from_attributes=True)

class PostOut(BaseModel):
    Post : PostResponse
    votes : int

    model_config = ConfigDict(from_attributes=True)


class CreateUsers(BaseModel):
    email : EmailStr
    password : str
    

class UserLogin(BaseModel):
     email : EmailStr
     password : str

class Token(BaseModel):
     access_token : str
     token_type : str

class TokenData(BaseModel):
     id : Optional[str] = None

class Vote(BaseModel):
     post_id : int
     dir : Literal[0,1]