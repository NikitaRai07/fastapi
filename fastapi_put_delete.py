from fastapi import FastAPI
from pydantic import BaseModel

# http://localhost:8000/docs
app = FastAPI()

# Define Item model
class Item(BaseModel):
    name: str
    price: float

# Temporary storage
items = {}

# create
@app.post("/items/")
async def create_item(item: Item):
    item_id = len(items) + 1
    items[item_id] = item
    return {"id": item_id, "item": item}

# read
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return items.get(item_id, {"error": "Item not found"})

#update
@app.put("/items/{item_id}")
async def update_item(item_id:int,item:Item):
    if item_id in items:
        items[item_id] = item
        return {"message": "Item updated","item":item}
    return {"error": "Item not found"}

# Delete
@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    if item_id in items:
        deleted_item = items.pop(item_id)
        return {
            "message": "Item deleted successfully",
            "item": deleted_item
        }
    return {"error": "Item not found"}

# python -m uvicorn fastapi_put_delete:app --reload 
# http://127.0.0.1:8000/docs
