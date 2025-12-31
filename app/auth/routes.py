from flask import Blueprint,request, render_template,redirect,url_for,flash
from flask_login import login_required, login_user, logout_user,current_user
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import or_

from ..models import db, User

auth = Blueprint("auth", __name__)

@auth.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")
    
        # kiem tra du lieu
        if not username or not email or not password or not confirm_password:
            return "Vui long nhap du thong tin", 400
        
        # kiem tra mat khau nhap lai
        if password != confirm_password:
            return "Mat khong xac nhan khong khop", 400
    
        # kiem tra user da ton tai
        if User.query.filter(or_(User.username == username, User.email == email)).first():
            return "User da ton tai", 400
        
        # tao user moi
        user = User(
            username=username,
            email=email,
            password=generate_password_hash(password)
        )
    
        db.session.add(user)
        db.session.commit()
    
        return redirect(url_for("auth.login"))
    return render_template("auth/sign-up.html")

@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        input_value = request.form.get("email-username")
        password = request.form.get("password")
        remember = True
    
        user = User.query.filter(
            or_(User.username == input_value, User.email == input_value)
        ).first()
    
        if not user or not check_password_hash(user.password, password):
            return "Sai username hoặc mật khẩu", 401
    
        login_user(user, remember=True)
        next_page = request.args.get("next")
        return redirect(next_page or url_for("main.home"))
    return render_template("auth/sign-in.html")

@auth.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))