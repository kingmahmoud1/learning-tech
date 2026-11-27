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
class take_data(BaseModel):
    title:str
    task:str

class update(BaseModel):
    text:str
@app.post("/new_task")
def new_task(data:take_data):
  
  a= data_base.add_data(data.title,data.task)
  if  not a :
      raise HTTPException(status_code=404)
  return a
  
@app.get("/home")
def all_task():
     
      
     return  data_base.all_tasks() 
  
@app.get("/{id}/show")
def one(id:int):
  
    
    if data_base.one_task(id)==None:
      raise HTTPException (status_code=404)
    return data_base.one_task(id)
    

  

@app.put("/change/{id}")
def ch(id:int,data:update):
  
       b= data_base.upd(id,data.text)
       if not b:
 
        raise HTTPException (status_code=404)
       return b

@app.delete("/del/{id}")
def dell(id:int):

      c= data_base.delete1(id)
      if not c:
       raise HTTPException (status_code=404)
      return c

@app.put("/done/{id}")
def done(id:int):

     d= data_base.d_task(id)
     if not d:
       raise HTTPException (status_code=404)
     return d

@app.get("/done_tasks")
def show_all():

        return data_base.show_d()
