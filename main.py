from fastapi import FastAPI

app=FastAPI()

products=['yo','saks','amdhy','saks']
@app.get("/")
def abcc():
    return {"hello":"World"}

@app.get("/a")
def abc():
    return {"hello":"World"}

@app.get("/products/{id}")
def product(id:int):
    return products[id]

@app.post("/productss/{name}")
def add_product(name: str):
     products.append(name)
    return {
        "message": "Product added",
        "added": name,
        "products": products
    }
