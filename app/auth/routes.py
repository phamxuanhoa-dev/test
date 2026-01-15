from flask import Blueprint,request, render_template,redirect,url_for,flash
from flask_login import login_required, login_user, logout_user,current_user
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import or_

from ..models import db, User

auth = Blueprint("auth", __name__)

@auth.route("/register", methods=["GET", "POST"])
def register():
    errors = {}
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")
    
        # kiem tra email
        if not email:
            errors["email"] = "Email không được để trống"
        
        # kiem tra username
        if not username:
            errors["username"] = "Username không được để trống"
        
        # kiem tra password
        if not password:
            errors["password"] = "Mật khẩu không được để trống"
        elif len(password) < 6:
            errors["password"] = "Mật khẩu phải có ít nhất 6 ký tự"
        
        # kiem tra confirm password
        if not confirm_password:
            errors["confirm_password"] = "Vui lòng xác nhận mật khẩu"
        elif password != confirm_password:
            errors["confirm_password"] = "Mật khẩu xác nhận không khớp"
    
        # kiem tra user da ton tai
        if not errors:
            existing_user = User.query.filter(or_(User.username == username, User.email == email)).first()
            if existing_user:
                if existing_user.username == username:
                    errors["username"] = "Username này đã được sử dụng"
                if existing_user.email == email:
                    errors["email"] = "Email này đã được sử dụng"
        
        if not errors:
            # tao user moi
            user = User(
                username=username,
                email=email,
                password=generate_password_hash(password)
            )
        
            db.session.add(user)
            db.session.commit()
        
            flash("Đăng ký thành công! Vui lòng đăng nhập", "success")
            return redirect(url_for("auth.login"))
    
    form_data = {
        'username': request.form.get('username', ''),
        'email': request.form.get('email', ''),
        'password': request.form.get('password', ''),
        'confirm_password': request.form.get('confirm_password', ''),
        'fullname': request.form.get('fullname', '')
    }
    return render_template("auth/sign-up.html", errors=errors, form_data=form_data)

@auth.route("/login", methods=["GET", "POST"])
def login():
    errors = {}
    if request.method == "POST":
        input_value = request.form.get("email-username", "").strip()
        password = request.form.get("password", "")
        
        # kiem tra input
        if not input_value:
            errors["email-username"] = "Vui lòng nhập username hoặc email"
        
        if not password:
            errors["password"] = "Vui lòng nhập mật khẩu"
        
        if not errors:
            user = User.query.filter(
                or_(User.username == input_value, User.email == input_value)
            ).first()
        
            if not user:
                errors["email-username"] = "Tài khoản hoặc email không tồn tại"
            elif not check_password_hash(user.password, password):
                errors["password"] = "Mật khẩu không đúng"
            else:
                login_user(user, remember=True)
                next_page = request.args.get("next")
                return redirect(next_page or url_for("main.home"))
    
    return render_template("auth/sign-in.html", errors=errors, form_data={'email-username': request.form.get('email-username', '')})

@auth.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))