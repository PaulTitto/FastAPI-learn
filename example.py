# from fastapi import FastAPI, HTTPException
#
# app = FastAPI()
#
# #  curl http://localhost:8000/
# @app.get("/")
# async def root():
#     return {"message": "Hello World"}
#
#
# #  curl http://localhost:8000/hello/Steve
# @app.get("/hello/{name}")
# async def say_hello(name: str):
#     return {"message": f"Hello {name}"}
#
#
# # Learn Query Parameters
# #  curl http://localhost:8000/hello?name=Steve
# @app.get("/hello")
# def hello(name: str = "Paul"):
#     return {
#         "message": f"Hello {name}"
#     }
#
#
# from pydantic import BaseModel
#
# class Item(BaseModel):
#     name: str
# @app.post("/review")
# def review(item: Item):
#     name = item.name
#     return {
#         "message": f"We have {name}"
#     }
#
#
#
# class Item2(BaseModel):
#     name: str
#     description: str
#
# items = {
#     "banana":"Yellow Fruits"
# }
#
# @app.put("/items")
# def update_item(item: Item2):
#     name = item.name
#     # Update the description
#     items[name] = item.description
#     return item
#
# @app.get("/items")
# def items_get():
#     return items
#
#
# class ItemDelete(BaseModel):
#     name: str
# item_delete = {"apples", "oranges", "bananas"}
# @app.delete("/items")
# def items_delete(item: ItemDelete):
#     name = item.name
#     item_delete.remove(name)
#     return items
#
#
# # Error Handling
#
# class ItemEH(BaseModel):
#     name: str
#
# itemsEH= {"apples","oranges"}
#
# @app.delete("/itemseh")
# def delete_item(item: ItemEH):
#     name = item.name
#     if name in itemsEH:
#         itemsEH.remove(name)
#     else:
#         raise HTTPException(status_code=404, detail="Item not found")
#     return itemsEH
#
#
#
# class ItemAsync(BaseModel):
#     name: str
#
# itemsAsync = {"rock", "paper", "scissors"}
#
# @app.delete("/itemsasync")
# async def items_async_delete(item: ItemAsync):
#     name = item.name
#     if name not in itemsAsync:
#         raise HTTPException(status_code=404, detail="Item not found")
#     itemsAsync.remove(name)
#     return {"message":"Item Delete"}