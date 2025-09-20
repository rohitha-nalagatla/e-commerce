from flask import request, jsonify
from app.models.user import User
from flask_smorest import Blueprint
from flask_jwt_extended import create_access_token
from app.db import db, bcrypt
from app.auth import token_required


auth_bp = Blueprint('auth', __name__, description='Authentication related operations')
@auth_bp.route('/register', methods=['POST'])
def register():
    data= request.get_json()
    # extract fields
    email = data.get('email')
    password = data.get('password')
    full_name = data.get('full_name')
    age = data.get('age', None)
    is_admin = data.get('is_admin', False)
    # check if user already exists
    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return jsonify({"message": "User already exists"}), 400
    # hash the password
    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
    # create a new user
    new_user = User(
        email=email,
        password=hashed_password,
        full_name=full_name,
        age=age,
        is_admin=is_admin
    )
    # add to the database
    db.session.add(new_user)
    db.session.commit()
    return jsonify({"message": "User registered successfully"}), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    user = User.query.filter_by(email=email).first()
    if not user or not bcrypt.check_password_hash(user.password, password):
        return jsonify({"message": "Invalid email or password"}), 401
    # create JWT token
    access_token = create_access_token(identity=user.email)
    return jsonify({
        "message": f"Welcome {user.full_name}!",
        "access_token": access_token
    }), 200
# GET /user route

@auth_bp.route('/user', methods=['GET'])
@token_required
def get_user(current_user):
    return jsonify({
        'age': current_user.age,
        'full_name': current_user.full_name,
        'email': current_user.email
    })
