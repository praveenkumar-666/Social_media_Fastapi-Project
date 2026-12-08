from .. import models,schema,utils
from ..database import get_db
from fastapi import status , HTTPException,Depends,APIRouter
from sqlalchemy.orm import Session

routers = APIRouter(
    prefix= "/users",
    tags=['Users']
)

@routers.post("/" ,status_code=status.HTTP_201_CREATED,response_model=schema.UserOut)
def create_users(user:schema.CreateUsers,db: Session = Depends(get_db)):
    hashed_password = utils.hash(user.password)
    user.password = hashed_password

    new_user = models.Users( **user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@routers.get('/{id}',response_model=schema.UserOut)
def get_user(id : int,db: Session = Depends(get_db)):
    user = db.query(models.Users).filter(models.Users.id == id).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail= f"The user with the id : {id} doesn't exists")
    
    return user
