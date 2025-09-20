from flask import request, jsonify
from app.models.product import Product
from app.models.category import Category
from flask_smorest import Blueprint
from app.db import db
from app.auth import token_required

product_bp = Blueprint('product', __name__, description='Product related operations')
@product_bp.route('/products', methods=['POST'])
@token_required
def create_product(current_user):
    if not current_user.is_admin:
        return jsonify({"message": "Admin privileges required"}), 403

    data = request.get_json()
    name = data.get('name')
    price = data.get('price')
    category_id = data.get('category_id') 
    description = data.get('description', None)
    stock = data.get('stock', 0)
    if not name or not price or not category_id:
        return jsonify({"message": "Name, price, and category ID are required"}), 400
    category = Category.query.get(category_id)
    if not category:
        return jsonify({"message": "Category not found"}), 404
        
    existing_product = Product.query.filter_by(name=name,category_id=category_id).first()
    if existing_product:
        return jsonify({"message": "Product already exists"}), 400
    new_product = Product(
        name=name,
        price=price,
        description=description,
        stock=stock,
        category_id=category_id
    )
    db.session.add(new_product)
    db.session.commit()
    return jsonify({"message": "Product created successfully", "product_id": new_product.id}), 201


@product_bp.route('/products', methods=['GET'])
@token_required
def get_products(current_user):
    products = Product.query.all()
    return jsonify([{
        "id": product.id,
        "name": product.name,
        "price": product.price,
        "description": product.description,
        "stock": product.stock,
        "category_id": product.category_id
    } for product in products]), 200


@product_bp.route('/products/{category_id}', methods=['GET'])
@token_required
def get_products(current_user,category_id):
    category = Category.query.get(category_id)
    if not category:
        return jsonify({"message": "Category not found"}), 404
    products = Product.query.filter_by(category_id=category_id)
    return jsonify([{
        "id": product.id,
        "name": product.name,
        "price": product.price,
        "description": product.description,
        "stock": product.stock,
        "category_id": product.category_id
    } for product in products]), 200


@product_bp.route('/product/{product_id}', methods=['GET'])
@token_required
def get_product(current_user,product_id):
    product = Product.query.get(product_id)
    if not product:
        return jsonify({"message": "Product not found"}), 404
    return jsonify({
        "id": product.id,
        "name": product.name,
        "price": product.price,
        "description": product.description,
        "stock": product.stock,
        "category_id": product.category_id
    }), 200
   

@product_bp.route('/product/{product_id}', methods=['DELETE'])
@token_required
def delete_product(current_user,product_id):
    if not current_user.is_admin:
        return jsonify({"message": "Admin privileges required"}), 403


    if not product_id:
        return jsonify({"message": "Product ID is required"}), 400

    product = Product.query.get(product_id)
    if not product:
        return jsonify({"message": "Product not found"}), 404
    
    

    db.session.delete(product)
    db.session.commit()

    return jsonify({"message": "Product deleted successfully"}), 200


@product_bp.route('/product', methods=['PUT'])
@token_required
def update_product(current_user):
    if not current_user.is_admin:
        return jsonify({"message": "Admin privileges required"}), 403

    data = request.get_json()
    product_id = data.get('id')
    name = data.get('name')
    price = data.get('price')
    description = data.get('description', None)
    stock = data.get('stock', 0)
    category_id = data.get('category_id')

    if not product_id or not name or not price or not category_id:
        return jsonify({"message": "Product ID, name, price, and category ID are required"}), 400

    product = Product.query.get(product_id)
    if not product:
        return jsonify({"message": "Product not found"}), 404

    product.name = name
    product.price = price
    product.description = description
    product.stock = stock
    product.category_id = category_id

    db.session.commit()

    return jsonify({"message": "Product updated successfully"}), 200
