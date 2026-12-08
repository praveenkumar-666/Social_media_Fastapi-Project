from fastapi import FastAPI
from .config import settings
from .routers import posts,users,votes,auth
app = FastAPI()


app.include_router(posts.routers)
app.include_router(users.routers)
app.include_router(auth.routers)
app.include_router(votes.routers)
@app.get("/")
def root():
    return {"message": "WELCOME TO API"}
    
