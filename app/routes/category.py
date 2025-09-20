from flask import request, jsonify
from app.models.category import Category
from flask_smorest import Blueprint
from app.db import db
from app.auth import token_required


category_bp = Blueprint('category', __name__, description='Category related operations')
@category_bp.route('/category', methods=['POST'])
@token_required
def create_category(current_user):
    if not current_user.is_admin:
        return jsonify({"message": "Admin privileges required"}), 403

    data = request.get_json()
    name = data.get('name')

    if not name:
        return jsonify({"message": "Category name is required"}), 400

    existing_category = Category.query.filter_by(name=name).first()
    if existing_category:
        return jsonify({"message": "Category already exists"}), 400

    new_category = Category(name=name)
    db.session.add(new_category)
    db.session.commit()



    return jsonify({"message": "Category created successfully", "category_id": new_category.id}), 201
    

@category_bp.route('/categories', methods=['GET'])
@token_required
def get_categories(current_user):
    categories = Category.query.all()
    return jsonify([{"id": category.id, "name": category.name} for category in categories]), 200

@category_bp.route('/category/{category_id}', methods=['DELETE'])
@token_required
def delete_category(current_user, category_id):
    if not current_user.is_admin:
        return jsonify({"message": "Admin privileges required"}), 403

    # data = request.get_json()
    # category_id = data.get('id')

    # if not category_id:
    #     return jsonify({"message": "Category ID is required"}), 400

    category = Category.query.get(category_id)
    if not category:
        return jsonify({"message": "Category not found"}), 404

    db.session.delete(category)
    db.session.commit()

    return jsonify({"message": "Category deleted successfully"}), 200


@category_bp.route('/category', methods=['PUT'])
@token_required
def update_category(current_user):
    if not current_user.is_admin:
        return jsonify({"message": "Admin privileges required"}), 403

    data = request.get_json()
    category_id = data.get('id')
    new_name = data.get('name')

    if not category_id or not new_name:
        return jsonify({"message": "Category ID and new name are required"}), 400

    category = Category.query.get(category_id)
    if not category:
        return jsonify({"message": "Category not found"}), 404

    existing_category = Category.query.filter_by(name=new_name).first()
    if existing_category and existing_category.id != category_id:
        return jsonify({"message": "Category with this name already exists"}), 400

    category.name = new_name
    db.session.commit()

    return jsonify({"message": "Category updated successfully"}), 200
    