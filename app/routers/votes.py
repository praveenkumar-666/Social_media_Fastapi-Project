from .. import models,schema,oauth2
from ..database import get_db
from fastapi import status , HTTPException,Depends,Response ,APIRouter
from sqlalchemy.orm import Session

routers = APIRouter(
    prefix= "/vote",
    tags=['Vote']
)

@routers.post("/",status_code=status.HTTP_201_CREATED)
def vote(vote:schema.Vote,db:Session = Depends(get_db),current_user: int = Depends(oauth2.get_current_user)):

    post = db.query(models.Post).filter(models.Post.id == vote.post_id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail= f"The Post with this id:{vote.post_id} doesn't Exists")

    vote_query = db.query(models.Votes).filter(models.Votes.post_id == vote.post_id,models.Votes.user_id == current_user.id)
    vote_found = vote_query.first()

    if vote.dir == 1:
        if vote_found:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"user {current_user.id} has already voted on the post{vote.post_id}")
        else:
            new_vote = models.Votes(post_id = vote.post_id,user_id = current_user.id)
            db.add(new_vote)
            db.commit()

            return{"message":"Successfully added the vote"}

    else:
        if not vote_found:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail="Vote doesn't exsist")
        else:
            vote_query.delete(synchronize_session=False)
            db.commit()

            return{"message":"vote was successfully deleted"}