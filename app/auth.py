from flask import request, jsonify
from functools import wraps
import jwt
from .models.user import User
import os


SECRET_KEY = os.getenv('SECRET_KEY')
def  token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None

        # Token should be passed in the Authorization header
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            if auth_header.startswith("Bearer "):
                token = auth_header.split(" ")[1]

        if not token:
            return jsonify({'message': 'Token is missing'}), 401

        try:
            data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
            current_user = User.query.filter_by(email=data['sub']).first()
        except Exception as e:
            return jsonify({'message': 'Token is invalid or expired', 'error': str(e)}), 401

        return f(current_user, *args, **kwargs)

    return decorated

