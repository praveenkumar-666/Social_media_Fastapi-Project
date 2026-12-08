from fastapi import FastAPI
from . import models
from .database import engine
from .routers import posts,users,votes,auth
from .config import settings
from fastapi.middleware.cors import CORSMiddleware


#models.Base.metadata.create_all(bind=engine)

app = FastAPI()
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(posts.routers)
app.include_router(users.routers)
app.include_router(auth.routers)
app.include_router(votes.routers)

@app.get("/")
def root():
    return {"message": "WELCOME TO API"}



    
