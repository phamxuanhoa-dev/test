from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(225), nullable=False)
    
    # relationship
    posts = db.relationship("Post", backref="user", lazy=True)
    
    def __repr__(self):
        return f"<User {self.username}>"
    
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    
    user_id = db.Column(db.Integer,db.ForeignKey("user.id"), nullable=False)
    
    image_url = db.Column(db.String(225), nullable=False)
    caption = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<Post {self.id} by User {self.user_id}>"