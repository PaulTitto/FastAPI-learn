# from enum import Enum
#
# from fastapi import FastAPI
#
# app = FastAPI()
#
#
# # How to See Interactive API docs?
# # http://localhost:8000/docs
#
# # Or with Alternative API docs?
# # http://localhost:8000/redocs
#
# # First Step
# @app.get("/")
# def root():
#     return {
#         "message": "Hello World"
#     }
#
#
# # Path Parameters
#
# # @app.get("/items/{item_id}")
# # # async def read_item(item_id):This is For String
# # # output http://localhost:8000/items/paul
# #
# # # async def read_item(item_id = int ):This is For String
# # # output http://localhost:8000/items/10
# #
# # async def read_item(item_id):
# #     return {
# #         "item_id": item_id
# #     }
#
#
# # Enum Class with Pydantic
#
# class ModelName(str, Enum):
#     alexnet = "alexnet"
#     resnet18 = "resnet"
#     lenet = "lenet"
#
#
# @app.get("/models/{model_name}")
# async def get_model(model_name: ModelName):
#     if model_name is ModelName.alexnet:
#         return {
#             "model_name": model_name,
#             "message": "Deep Learning FTW"
#         }
#
#     if model_name == "lenet":
#         return {
#             "model_name": model_name,
#             "message": "LeCNN all the images"
#         }
#
#     return {
#         "model_name": model_name,
#         "message": "Have some resudauls"
#     }
#
#
# @app.get("/files/{file_path:path}")
# async def get_file(file_path: str):
#     return {
#         "file_path": file_path
#     }
#
#
# # Query Parameters
# fake_items_db = [
#     {
#         "items_name": "Foo"
#     },
#     {
#         "items_name": "Bar"
#     },
#     {
#         "items_name": "Baz"
#     },
#     {
#         "items_name": "Bar"
#     },
#     {
#         "items_name": "Baz"
#     },
#     {
#         "items_name": "Foo"
#     },
#     {
#         "items_name": "Bar"
#     },
#     {
#         "items_name": "Baz"
#     }
# ]
#
#
# # http://127.0.0.1:8000/items/ u can going to url
# # http://127.0.0.1:8000/items/?skip=0&limit=10
#
#
# @app.get("/items/")
# async def read_item(skip: int = 0, limit: int = 10):
#     return fake_items_db[skip: skip + limit]
#
#
# # Option Parameters
# # @app.get("/items/{item_id}")
# # async def read_item(item_id: str, q: str | None = None, short: bool = False):
# #     item = {
# #         "item_id": item_id,
# #     }
# #     if q:
# #         item.update({"q": q})
# #     if not short:
# #         item.update(
# #             {
# #                 "description": "This is Amazing"
# #             }
# #         )
# #     return {"item_id": item_id}
#
#
# # Multipath and query params
# @app.get("/users/{user_id}/items/{item_id}")
# async def read_user_item(
#         user_id: int,
#         item_id: str,
#         q: str | None = None,
#         short: bool = False
# ):
#     item = {
#         "item_id": item_id,
#         "owner_id": user_id
#     }
#
#     if q:
#         item.update({"q": q})
#     if not short:
#         item.update(
#             {
#                 "description": "This is Amazing"
#
#             }
#         )
#
#     return item
#
#
# @app.get("/items/{item_id}")
# async def read_user_item(item_id: str, needy: str):
#     item = {"item_id": item_id, "needy": needy}
#     return item