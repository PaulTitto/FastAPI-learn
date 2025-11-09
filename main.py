from fastapi import FastAPI

app = FastAPI()

#  curl http://localhost:8000/
@app.get("/")
async def root():
    return {"message": "Hello World"}


#  curl http://localhost:8000/hello/Steve
@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


# Learn Query Parameters
#  curl http://localhost:8000/hello?name=Steve
@app.get("/hello")
def hello(name: str = "Paul"):
    return {
        "message": f"Hello {name}"
    }


from pydantic import BaseModel

class Item(BaseModel):
    name: str
@app.post("/review")
def review(item: Item):
    name = item.name
    return {
        "message": f"We have {name}"
    }