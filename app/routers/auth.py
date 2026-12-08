from .. import models,schema,utils,oauth2
from ..database import get_db
from fastapi import status , HTTPException,Depends,APIRouter
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm



routers = APIRouter()

@routers.post('/login')
def user_login(user_credentials : OAuth2PasswordRequestForm = Depends() ,db: Session = Depends(get_db)):

    user = db.query(models.Users).filter(models.Users.email == user_credentials.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="invalid credentials")

    if not utils.verify(user_credentials.password,user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="invalid credentials")


    access_token = oauth2.create_access_token(data={"user_id":user.id})

    return{"Access_Token" : access_token,"Token_type": "bearer"}

