from fastapi import FastAPI , HTTPException 
from pydantic import BaseModel
import database
app=FastAPI()
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
database.mk_tb()
class signup(BaseModel):
    user_name:str
    password:str
    type:str
class login(BaseModel):
    user_name:str
    password:str
class product_data(BaseModel):
    id_p:int |None=None
    name:str| None=None
    price:float
    amount:int
class buy(BaseModel):
    product_inf:int
    amount:int
@app.post("/makeaccount")
def signup1(data:signup):
   u= database.signup(data.user_name,data.password,data.type)
   if  not u :
    raise HTTPException(status_code=404)
   return u
@app.post("/login")
def login1(data:login):
   a=database.login(data.user_name,data.password)
   if not a :
      raise HTTPException(status_code=404)
   return a
@app.get("/all_products/{id}")
def all_data(id):
   b=database.all_product(id)
   if not b:
      raise HTTPException(status_code=404)
   return b
@app.put("/change_price/{id}/{type}")
def chang_price(id,data:product_data,type):
 if type=="seller":
   c=database.change_price(data.price,id,data.id_p)
   if not c:
      raise HTTPException(status_code=404)
   return c
 else:
    raise HTTPException(status_code=403)
 
@app.put("/change_amount/{id}/{type}")
def change_price(id,data:product_data,type):
 if type=="seller":
   d=database.change_amount(data.amount,id,data.id_p)
   if not d:
      raise HTTPException(status_code=404)
   return d
 else:
    raise HTTPException(status_code=403)
@app.put("/buy/{id}/{type}")
def buy_bro(id,type,data:buy):
 if type=="customer":
   y=database.buy(data.product_inf,data.amount,id)
   if not y:
      raise HTTPException(status_code=404)
   return y
 else:
    raise HTTPException(status_code=403)
@app.get("/sellershow/{id}/{type}")
def seller(id,type):
 if type=="seller":
   m=database.seller(id)
   if not m :
      raise HTTPException(status_code=404)
   return m
 else:
    raise HTTPException(status_code=403)
@app.post("/addpr/{id}/{type}")
def add(id,data:product_data,type):
  if type=="seller":
    o=database.add_p(data.name,data.price,data.amount,id)
    if not o:
       raise HTTPException(satus_code=404)
  else:
     raise HTTPException(status_code=403)
    