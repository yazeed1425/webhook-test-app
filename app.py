"""Inventory API — webhook test project."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Inventory API", version="1.0.0")

_items: dict[int, dict] = {}
_next_id = 1


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    quantity: int = Field(ge=0)


class Item(BaseModel):
    id: int
    name: str
    quantity: int


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/items", response_model=Item)
def create_item(payload: ItemCreate):
    global _next_id
    item = {"id": _next_id, "name": payload.name, "quantity": payload.quantity}
    _items[_next_id] = item
    _next_id += 1
    return item


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    if item_id not in _items:
        raise HTTPException(status_code=404, detail="Item not found")
    return _items[item_id]
