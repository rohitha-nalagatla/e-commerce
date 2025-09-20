from flask import Flask
from flask_smorest import Api
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from .config import Config
from .db import db,bcrypt
from .models import User  # Import models to ensure they are registered with SQLAlchemy
from .models import Order, Cart, CartItem, Product, Category, OrderItem
from .routes.user import auth_bp
from .routes.category import category_bp
from .routes.product import product_bp
from flask_jwt_extended import JWTManager   

migrate = Migrate()
jwt = JWTManager()
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    bcrypt.init_app(app)
    jwt.init_app(app)

    # from app.resources.user import blp as UserBlueprint
         # app.register_blueprint(UserBlueprint)
    app.register_blueprint(auth_bp)
    app.register_blueprint(category_bp)
    app.register_blueprint(product_bp)
    api = Api(app)
    return app
