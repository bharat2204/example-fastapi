from fastapi import FastAPI
from .routers import post, user, auth,vote

from . import models
from . database import engine
from .config import settings
from fastapi.middleware.cors import CORSMiddleware
import os

from sqlalchemy import create_engine




SQLALCHEMY_DATABASE_URL = os.getenv("SQLALCHEMY_DATABASE_URL")

engine = create_engine(
   SQLALCHEMY_DATABASE_URL,
    connect_args ={"sslmode": "require"}
)



 



app = FastAPI()




origins = ["https://www.google.com"]

app.add_middleware(
    CORSMiddleware,
    allow_origins = origins,
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
    
)

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/")
def root():
    return {"message": "Petra Lafingeyy na kodaka!"}


