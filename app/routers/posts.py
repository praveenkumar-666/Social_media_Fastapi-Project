from .. import models,schema,oauth2
from ..database import get_db
from fastapi import status , HTTPException,Depends,Response ,APIRouter
from sqlalchemy.orm import Session
from typing import List,Optional
from sqlalchemy import func


routers = APIRouter(
     prefix= "/posts",
     tags=['Posts']
)

@routers.get("/",response_model=List[schema.PostOut])
def get_post(db: Session = Depends(get_db) ,current_user :int = Depends(oauth2.get_current_user),limit:int = 10,
             skip:int=0,search:Optional[str]=""):

    
    #cursor.execute(""" SELECT * FROM posts """)
    #posts = cursor.fetchall()
   # posts = db.query(models.Post).filter(models.Post.title.contains(search)).offset(skip).limit(limit).all()

    posts = db.query(models.Post , func.count(models.Votes.post_id).label("votes")).join(
          models.Votes,models.Votes.post_id == models.Post.id, isouter= True).group_by( models.Post.id).filter(
               models.Post.title.contains(search)).offset(skip).limit(limit).all()
    return [{"Post": post, "votes": votes} for post, votes in posts]
 
    
@routers.get("/{id}",response_model=schema.PostOut)
def get_post(id : int,db: Session = Depends(get_db),current_user :int = Depends(oauth2.get_current_user)):
    #cursor.execute(""" SELECT * FROM posts WHERE id = %s""", (str(id),))
    #post = cursor.fetchone()
   # post = db.query(models.Post).filter(models.Post.id == id).first()


    posts = db.query(models.Post , func.count(models.Votes.post_id).label("votes")).join(
              models.Votes,models.Votes.post_id == models.Post.id, isouter= True).group_by( models.Post.id).filter(models.Post.id == id).first()
    
    if not posts:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail= f"The Post with this id:{id} doesn't Exists")
    return posts


@routers.post("/" ,status_code=status.HTTP_201_CREATED,response_model=schema.PostResponse)
def create_post(post:schema.CreatePost,db: Session = Depends(get_db),current_user :int = Depends(oauth2.get_current_user)):

    #cursor.execute(""" INSERT INTO posts (title,content,published) VALUES(%s,%s,%s) RETURNING *  """, (post.title,post.content,post.published))
    #new_post = cursor.fetchall()
    #conn.commit()
    
    new_post = models.Post(user_id = current_user.id, **post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@routers.delete("/{id}" , status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int , db: Session = Depends(get_db),current_user :int = Depends(oauth2.get_current_user) ):
    #cursor.execute(""" DELETE FROM posts WHERE id = %s RETURNING *""",(str(id),))
    #deleted_post = cursor.fetchone()
    #conn.commit()
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    
    if post == None:
        raise HTTPException(status_code=status  .HTTP_404_NOT_FOUND , detail=f"The Post with this id:{id} doesn't Exists")

    if post.user_id != current_user.id:
         raise HTTPException(status_code=status.HTTP_403_FORBIDDEN , detail= "Not authorized to perform this action")

    post_query.delete(synchronize_session=False)
    db.commit()
  
    return Response(status_code = status.HTTP_204_NO_CONTENT)


@routers.put("/{id}",response_model=schema.PostResponse)
def update_post(id : int, updated_post:schema.CreatePost,db: Session = Depends(get_db),current_user :int = Depends(oauth2.get_current_user)):
    #cursor.execute(""" UPDATE posts SET title = %s , content = %s , published = %s WHERE id = %s   RETURNING *""",(post.title,post.content,post.published, str(id)))
   # updated_post = cursor.fetchone()
   # conn.commit()
   post_query = db.query(models.Post).filter(models.Post.id == id)
   post = post_query.first()

   if post == None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail=f"The Post with this id:{id} doesn't Exists")

   if post.user_id != current_user.id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN , detail= "Not authorized to perform this action")
   
   post_query.update(updated_post.dict(),synchronize_session=False)
   db.commit()

   return post_query.first()