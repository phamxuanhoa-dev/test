from flask import Blueprint, render_template, request, jsonify, current_app
from flask_login import login_required, current_user
from app.models import db, Post
import os
from werkzeug.utils import secure_filename
from datetime import datetime
import uuid
from functools import wraps

post_bp = Blueprint('post', __name__, url_prefix='/post')

# Configure upload folder
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static', 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

# Create upload folder if it doesn't exist
try:
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    print(f"Upload folder ready: {UPLOAD_FOLDER}")
except Exception as e:
    print(f"Error creating upload folder: {e}")

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Custom decorator for JSON API authentication
def json_login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            return jsonify({'success': False, 'error': 'Please log in first'}), 401
        return f(*args, **kwargs)
    return decorated_function

@post_bp.route('/create', methods=['POST'])
@json_login_required
def create_post():
    """Create a new post with image and caption"""
    try:
        # Get caption
        caption = request.form.get('caption', '').strip()
        
        # Handle file upload
        if 'image' not in request.files:
            return jsonify({'success': False, 'error': 'No image selected'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No image selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'success': False, 'error': 'Invalid file type. Use PNG, JPG, GIF, or WebP'}), 400
        
        # Generate unique filename
        ext = file.filename.rsplit('.', 1)[1].lower()
        filename = f"{current_user.id}_{uuid.uuid4().hex}.{ext}"
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        
        # Ensure folder exists before saving
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        
        # Save file
        file.save(filepath)
        print(f"File saved to: {filepath}")
        
        # Create post in database
        post = Post(
            user_id=current_user.id,
            image_url=f'/static/uploads/{filename}',
            caption=caption
        )
        
        db.session.add(post)
        db.session.commit()
        
        return jsonify({
            'success': True, 
            'message': 'Bài đăng được tạo thành công!',
            'post_id': post.id
        }), 201
    
    except Exception as e:
        print(f"Error creating post: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

@post_bp.route('/delete/<int:post_id>', methods=['DELETE'])
@login_required
def delete_post(post_id):
    """Delete a post"""
    try:
        post = Post.query.get_or_404(post_id)
        
        # Check if current user is owner
        if post.user_id != current_user.id:
            return jsonify({'success': False, 'error': 'Unauthorized'}), 403
        
        # Delete image file
        if post.image_url:
            filepath = os.path.join('app', 'static', post.image_url.lstrip('/'))
            if os.path.exists(filepath):
                os.remove(filepath)
        
        # Delete from database
        db.session.delete(post)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Bài đăng đã bị xóa'}), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@post_bp.route('/list', methods=['GET'])
def get_posts():
    """Get all posts for feed"""
    try:
        print("GET /post/list called")
        page = request.args.get('page', 1, type=int)
        per_page = 10
        
        print(f"Fetching posts - page: {page}, per_page: {per_page}")
        posts = Post.query.order_by(Post.created_at.desc()).paginate(
            page=page, 
            per_page=per_page
        )
        
        print(f"Found {len(posts.items)} posts")
        posts_data = []
        for post in posts.items:
            is_owner = post.user_id == current_user.id if current_user.is_authenticated else False
            posts_data.append({
                'id': post.id,
                'username': post.user.username,
                'image_url': post.image_url,
                'caption': post.caption,
                'created_at': post.created_at.strftime('%Y-%m-%d %H:%M:%S'),
                'user_id': post.user_id,
                'is_owner': is_owner
            })
        
        return jsonify({
            'success': True,
            'posts': posts_data,
            'has_next': posts.has_next,
            'page': page
        }), 200
    
    except Exception as e:
        print(f"Error in get_posts: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)}), 500
