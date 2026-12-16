from fastapi import FastAPI,HTTPException,Response,status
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
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item nao encontrado")
    

@app.post("/posts",status_code=status.HTTP_201_CREATED)
def create_posts(post:Post):
    """Create a Post"""
    
    global id
    post=post.dict()
    id+=1    
    my_posts[id]=post
    

@app.delete("/posts/{post_id}",status_code=status.HTTP_204_NO_CONTENT )
async def deletar_post(post_id:int):
    try:
        if post_id in my_posts.keys():
            del my_posts[post_id]
            return Response(status_code=status.HTTP_204_NO_CONTENT) #{"detail":"Post apagado com sucesso"}
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Esse post nao existe")
    except KeyError as e:
        print(f"ID invalido: {e}")
    
    except Exception as e:
        print(f"Error: {e}")
        

@app.put("/posts/{post_id}",status_code=status.HTTP_200_OK)
async def actualizar_post_put(post_id:int,post:Post):
    try:
        if post_id in my_posts.keys(): 
            postActualizado=post.model_dump(exclude_unset=True) #Cria um dicionario do modelo (Post)
            my_posts[post_id]=postActualizado
            
            return my_posts
            
        else:
            raise HTTPException(status_code=404,detail="Post nao encontrado")            
        
    except KeyError as e:
        print(f"ID invalido: {e}")
    except Exception as e:
        print(f"Error: {e}")



@app.patch("/posts/{post_id}",status_code=status.HTTP_200_OK)
async def actualizar_post_patch(post_id:int,post:Post):
    try:
        if post_id in my_posts.keys():
            postAntigo=my_posts[post_id]
            
            #Pegar apenas os campos que o cliente realmente enviou
            postActualizado=post.model_dump(exclude_unset=True)
            
            #Actualizar somente os campos enviados pelo cliente
            postAntigo.update(postActualizado)
            my_posts[post_id]=postAntigo
            
            return my_posts
            
        else:
            raise HTTPException(status_code=404,detail="Post nao encontrado")            
        
    except KeyError as e:
        print(f"ID invalido: {e}")
    except Exception as e:
        print(f"Error: {e}")
    

