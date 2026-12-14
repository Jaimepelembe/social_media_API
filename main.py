from fastapi import FastAPI
#from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

#Pydantic Model
class Post(BaseModel):
    title:str
    content:str
    published:bool=True
    rating:Optional[int]=None # Campo opcional com o valor padrão None


@app.get("/")
async def root():
    return {"message":"Hello world!"}


@app.get("/posts")
def get_posts():
    return {"data":"This is your post"}


@app.post("/posts")
def create_posts(post:Post):
    #print(post.dict()) # Converte os dados recebidos em um dicionario
    return {"data":post}