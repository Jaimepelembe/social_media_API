from fastapi import FastAPI,HTTPException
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


id=1
my_posts={}
my_posts[id]={"title":"Post 1","content":"This is my first post."}
id+=1
my_posts[id]={"title":"Post 2","content":"This is my second post."}


@app.get("/")
async def root():
    return {"message":"Hello world!"}


@app.get("/posts")
async def get_posts():
    """Get all Posts"""
    return my_posts

#Deve vir antes do get_post para evitar conflitos com o Path parameter
@app.get("/posts/latest")
def get_latest_post():
    """"Get the latest post"""
    return my_posts[len(my_posts)]


@app.get("/posts/{post_id}")
async def get_post(post_id:int):
    """Get a specific Post by ID"""
    if post_id in my_posts.keys():
        return my_posts[post_id]
    else:
        raise HTTPException(status_code=404, detail="Item nao encontrado")
    

@app.post("/posts")
def create_posts(post:Post):
    """Create a Post"""
    
    global id
    post=post.dict()
    id+=1    
    my_posts[id]=post
    

