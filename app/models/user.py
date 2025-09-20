from app.db import db

class User(db.Model):
    __tablename__ = 'users'

    email = db.Column(db.String(100), primary_key=True)
    password = db.Column(db.String(128), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer)
    is_admin = db.Column(db.Boolean, default=False)

    cart = db.relationship("Cart", back_populates="user", primaryjoin="and_(User.email==Cart.user_id, Cart.is_active==True)", uselist=False)
    orders = db.relationship("Order", back_populates="user", cascade="all, delete-orphan")


    def __repr__(self):
        return f"<User {self.email}>"