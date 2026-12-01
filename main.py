from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
import data_base
data_base.make_tb()
class user_info(BaseModel):
    user:str
    password:str

class take_data(BaseModel):
    title:str
    task:str
    id_user:int

class update(BaseModel):
    text:str
@app.post("/sign_up")
def new_user(data:user_info):
   u= data_base.add_acc(data.user,data.password)
   if not u:
       raise HTTPException(status_code=404)
   return u
@app.post("/log_in")
def log(data:user_info):
    log_id=data_base.login(data.user,data.password)
    if not log_id:
         raise HTTPException(status_code=404)
    return log_id

@app.post("/new_task")
def new_task(data:take_data):
  
  a= data_base.add_data(data.title,data.task,data.id_user)
  if  not a :
      raise HTTPException(status_code=404)
  return a

@app.get("/home")
def all_task(id:take_data):
     
      
     return  data_base.all_tasks(id.id_user) 
  
@app.get("/{id}/show")
def one(id:int,id_u:take_data):
  
    
    if data_base.one_task(id,id_u.id_user)==None:
      raise HTTPException (status_code=404)
    return data_base.one_task(id)
    

  

@app.put("/change/{id}")
def ch(id:int,data:update,id_u:take_data):
  
       b= data_base.upd(id,data.text,id_u.id_user)
       if not b:
 
        raise HTTPException (status_code=404)
       return b

@app.delete("/del/{id}")
def dell(id:int,id_u:take_data):

      c= data_base.delete1(id,id_u.id_user)
      if not c:
       raise HTTPException (status_code=404)
      return c

@app.put("/done/{id}")
def done(id:int,id_u:take_data):

     d= data_base.d_task(id,id_u.id_user)
     if not d:
       raise HTTPException (status_code=404)
     return d

@app.get("/done_tasks")
def show_all(id:take_data):

        return data_base.show_d(id.id_user)
