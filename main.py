from fastapi import FastAPI ,HTTPException
from pydantic import BaseModel
import requests

app = FastAPI()

@app.get("/")
def home() -> dict :
    return {"message" : "Hello from Fastapi!"}

@app.get("/product/{product_id}")
def get_product(product_id : int) -> dict:
    return {"id": product_id, "name" : "Laptop"}

class Product(BaseModel):
    name : str
    price : int
    in_stock: bool

@app.post("/product")
def create_product(product:Product) -> dict:
    return {"message" : "Product created!" , "data":product}

@app.get("/todo/{todo_id}")
def get_todo(todo_id : int) -> dict:
    response = requests.get(f"https://jsonplaceholder.typicode.com/todos/{todo_id}")
    if response.status_code != 200:
        raise HTTPException(status_code = 404, detail="Todo not found")
    
    return response.json()

