from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "Welcome to the FastAPI application!"
    }


@app.get("/greet/{name}")
def greet(name: str):
    return {
        "message": f"Hello, {name}!"
    }

# Query parameter: /items/?category=books
@app.get("/items/")
def list_items(category: str | None = None, limit: int = 10):
    return {
        "category": category,
        "limit": limit,
        "items": ["notebook", "pen", "book"][:limit],
    }


# Path parameter: /items/42
@app.get("/items/{item_id}")
def get_item(item_id: int):
    return {"item_id": item_id, "name": "Notebook"}


class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True


# Request body: POST /items/
@app.post("/items/")
def create_item(item: Item):
    return {"message": "Item created", "item": item}


# Update an item: PUT /items/42
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_id": item_id, "updated_item": item}


# Delete an item: DELETE /items/42
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id < 1:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": f"Item {item_id} deleted"}