from fastapi import FastAPI
from models import Product

app = FastAPI()

@app.get("/")
def greet():
    return "Welcome to Invent!"

products = [
    Product(id=1, name="Phone",  description="budget phone", price=99, quantity=10),
    Product(id=2, name="Laptop", description="Gaming Laptop", price=20, quantity=6),
    Product(id=3, name="Pen", description="blue pen", price=2, quantity=3),
    Product(id=4, name="table", description="wooden table", price=199.90,quantity=4)
]

@app.get("/products")
def get_all_products():
    return products

@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product
        
    return "Product not found"

@app.post("/product")
def add_product(product: Product):
    products.append(product)
    return product

@app.put("/products/{product_id}")
def update_product(product_id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == product_id:
            products[i] = product
            return {"message":"Product updated successfully","product":product}
        

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for i in range(len(products)):
        if products[i].id == product_id:
            del products[i]
            return {"message": "Product deleted successfully"}
    return {"error: product not found"}

