from fastapi import FastAPI, HTTPException    # pip install fastapi # pip install uvicorn
from pydantic import BaseModel
from typing import List, Optional
 
app = FastAPI()
 
class Item(BaseModel):
    id: int
    name: str
    price: float
    description: Optional[str] = None
 
# In-memory data storage
items_db: List[Item] = []
 
 
#get all items
@app.get("/items", response_model=List[Item])
def get_all_items(min_price: Optional[float] = None):
    if min_price is not None:
        return [item for item in items_db if item.price >= min_price]
    return items_db
 
# get item by id
@app.get("/items/{item_id}", response_model=Item)
def get_item_by_id(item_id: int):
    for item in items_db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")
 
# post to create new item
@app.post("/items", response_model=Item)
def create_item(item: Item):
    for existing in items_db:
        if existing.id == item.id:
            raise HTTPException(status_code=400, detail="Item with this ID already exists")
    items_db.append(item)
    return item
 
 