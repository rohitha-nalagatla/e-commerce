from flask import request, jsonify
from app.models.cart import Cart
from app.models.cart_items import CartItem
from flask_smorest import Blueprint
from app.db import db
from app.auth import token_required


cart_bp = Blueprint('cart', __name__, description='cart related operations')
@cart_bp.route('/cart', methods=['POST'])
@token_required
def create_cart(current_user):
    data=request.get_json()
    product_id=data.get('product_id')
    quantity=data.get('quantity')
    if not product_id:
        return jsonify({"message": "product_id is required"}), 400
    email=current_user.email
    cart=cart.query.filter_by(user_id=email and is_active = True).first()
    if not cart:
        new_cart=Cart(
            user_id=email,
            is_active=True
        )
        db.session.add(new_cart)
        db.session.commit()
        cart_item=CartItem(
            cart_id=new_cart.id,
            product_id=product_id,
            quantity=quantity
        )
    else:
        cart_item=CartItem(
            cart_id=cart.id,
            product_id=product_id,
            quantity=quantity,
        )
    db.session.add(cart_item)
    db.session.commit()
    return jsonify({"message":"cart_item created successfully"}),201
    





