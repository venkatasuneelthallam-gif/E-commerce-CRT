from flask import Flask, jsonify, request
from pymongo import MongoClient
from bson.objectid import ObjectId
client = MongoClient("mongodb+srv://venkatasuneelthallam_db_user:suneel076@cluster0.0daj34e.mongodb.net/?appName=Cluster0")
db = client["E-commerce-CRT"]
users_collection=db["users"]
products_collection=db["products"]
cart_collection=db["cart"]
print("DB CONNECTED")
app=Flask(__name__)
@app.route('/')
def home():
    return "Welcome to E-Commerce website"
@app.route('/users', methods=['GET'])
def get_users():
    users=[]
    user_list=users_collection.find()
    for user in user_list:
        user["_id"]=str(user["_id"])
        users.append(user)
    return jsonify(users)
@app.route('/users',methods=['POST'])
def add_user():
    data=request.get_json()
    user={
        "name": data.get("name"),
        "email": data.get("email")
    }
    users_collection.insert_one(user)
    return jsonify({"message": "User Added Successfully"})
@app.route('/users/<id>', methods=['GET'])
def get_user(id):
    user=users_collection.find_one({"_id": ObjectId(id)})
    if user:
        user["_id"]=str(user["_id"])
        return jsonify(user)
    return jsonify({"message":"User Not Found"})
@app.route('/users/<id>',methods=['PUT'])
def update_user(id):
    data = request.get_json()
    updated_data = {
        "name":data.get("name"),
        "email":data.get("email")
    }
    users_collection.update_one({"_id": ObjectId(id)},{"$set": updated_data})
    return jsonify({"message":"User Updated Successfully"})
@app.route('/users/<id>', methods=['DELETE'])
def delete_user(id):
    users_collection.delete_one({"_id": ObjectId(id)})
    return jsonify({"message":"User Deleted Successfully"})
@app.route('/products',methods=['GET'])
def get_products():
    products=[]
    product_list=products_collection.find()
    for product in product_list:
        product["_id"] = str(product["_id"])
        products.append(product)
    return jsonify(products)
@app.route('/products', methods=['POST'])
def add_product():
    data = request.get_json()
    product={
        "name": data.get("name"),
        "price": data.get("price"),
        "category": data.get("category"),
        "stock": data.get("stock")
    }
    products_collection.insert_one(product)
    return jsonify({"message": "Product Added Successfully"})
@app.route('/products/<id>',methods=['GET'])
def get_product(id):
    product=products_collection.find_one({"_id": ObjectId(id)})
    if product:
        product["_id"]=str(product["_id"])
        return jsonify(product)
    return jsonify({"message": "Product Not Found"})
@app.route('/products/<id>', methods=['PUT'])
def update_product(id):
    data=request.get_json()
    updated_data={
        "name": data.get("name"),
        "price": data.get("price"),
        "category": data.get("category"),
        "stock": data.get("stock")
    }
    products_collection.update_one({"_id": ObjectId(id)},{"$set": updated_data})
    return jsonify({"message": "Product Updated Successfully"})
@app.route('/products/<id>', methods=['DELETE'])
def delete_product(id):
    products_collection.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Product Deleted Successfully"})
@app.route('/cart',methods=['GET'])
def get_cart():
    cart_items = []
    items = cart_collection.find()
    for item in items:
        item["_id"]=str(item["_id"])
        cart_items.append(item)
    return jsonify(cart_items)
@app.route('/cart', methods=['POST'])
def add_to_cart():
    data = request.get_json()
    cart_item = {
        "user_id":data.get("user_id"),
        "product_id":data.get("product_id"),
        "quantity":data.get("quantity")
    }
    cart_collection.insert_one(cart_item)
    return jsonify({"message": "Item Added To Cart"})
@app.route('/cart/<id>', methods=['DELETE'])
def delete_cart_item(id):
    cart_collection.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Cart Item Deleted"})
@app.errorhandler(404)
def unavailable_page(error):
    return jsonify({"message": "Sorry Page Not Available"})
if __name__=="__main__":
    app.run(debug=True)