from fastapi import FastAPI

from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float
    description: str = ""

app = FastAPI()

items = []

@app.get("/items")
def get_items():
    return items

@app.post("/items")
def create_item(item: Item):
    items.append(item)
    return item

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    items[item_id] = item
    return item

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    items.pop(item_id)
    return {"deleted": item_id}