
# items  = {
#     "foo": {"name": "Foo", "price": 50.2},
#     "bar": {"name": "Bar", "price": 62},
#     "baz": {"name": "Baz", "price": 100.5},
# }

# @app.get("/health")
# async def health_check():
#     return {"status": "ok"} # will return dictionary as JSON response

# @app.get("/items/{item_id}")
# async def read_item(item_id: str):
#     for item in items:
#         if item == item_id:
#             return items[item_id]
#     return {"error": "Item not found"}


# @app.post("/items/")
# def create_item(item_id: str, name: str, price: float):
#     if item_id in items:
#         return {"error": "Item already exists", "item": items}
#     else:    
#         items[item_id] = {"name": name, "price": price}
#         # items.append["item_id": item_id, "name": name, "price": price] giving this error dict object has no attribute 'append' how ot fix it?
#         # The error is because `items` is a dictionary, and you cannot use the `append` method on a dictionary. Instead, you should add a new key-value pair to the dictionary. Here's how you can fix it:
#     return items[item_id]
