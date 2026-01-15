from flask import Flask
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

from .models import db, User, Post
from .auth.routes import auth
from .config import Config
from .main import main
from .post import post_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.config["SECRET_KEY"] = "super-secret-key"

    # db
    db.init_app(app)
    migrate = Migrate(app,db)
    
    # khoi tao login manager
    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.init_app(app)
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    app.register_blueprint(auth, url_prefix="/auth")
    
    app.register_blueprint(main)
    
    app.register_blueprint(post_bp)
    
    return app