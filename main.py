import random
from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel, AfterValidator


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


app = FastAPI()


@app.post("/items")
async def create_item(item: Item):
    item_dict = item.dict()
    if item.tax is not None:
        price_with_tax = item.price * item.tax
        item_dict.update({
            "price_with_tax": price_with_tax
        })
    return item_dict


@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item, q: str | None = None):
    result = {
        "item_id": item_id, **item.dict()
    }
    if q:
        result.update({
            "q": q
        })

    return result

data = {
    "isbn-9781529046137": "The Hitchhiker's Guide to the Galaxy",
    "imdb-tt0371724": "The Hitchhiker's Guide to the Galaxy",
    "isbn-9781439512982": "Isaac Asimov: The Complete Stories, Vol. 2",
}

def check_valid_id(id: str):
    if not id.startswith(("isbn-","imdb-")):
        raise ValueError("id must start with 'isbn-' and 'imdb-'.")
@app.get("/items/")
async def read_items(
    id: Annotated[str | None, AfterValidator(check_valid_id)] = None,
):
    if id:
        item = data.get(id)
    else:
        id, item = random.choice(list(data.items()))
    return {
        "id": id,
        "name": item,
    }