from fastapi import FastAPI
from fastapi.params import Body

app = FastAPI()

@app.get("/")
async def root():
    return {"message":"Hello world!"}


@app.get("/posts")
def get_posts():
    return {"data":"This is your post"}

@app.post("/posts")
def create_posts(post:dict=Body(...)):
    return {"message":"Sucessfully created posts.","data":post}