from fastapi import FastAPI
import Items_Model
from database import session, engine
from model import Items

app = FastAPI()

Items_Model.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "hello world"

# items = [
#     Items(number=1, name="item1", description="This is item 1"),
#     Items(number=2, name="item2", description="This is item 2"),
# ]

@app.get("/items")
def read_items():
    db = session()
    items = db.query(Items_Model.Items).all()
    return items

@app.get("/item/{id}")
def get_item(id:int):
    db= session()
    items = db.query(Items_Model.Items).get(id)
    if items:
        return items
    else:
        return "no item found"

@app.post("/additem")
def add_item(item: Items):
    Items_Model_instance = Items_Model.Items(
        number=item.number, name=item.name, description=item.description
    )
    db= session()
    db.add(Items_Model_instance)
    db.commit()
    return item