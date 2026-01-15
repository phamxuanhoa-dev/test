# 📸 Micro Socials - Tạo Bài Đăng (Create Post Feature)

## ✨ Tính Năng

Giao diện tạo bài đăng hoàn toàn tương tự Instagram với đầy đủ chức năng:

### 🎯 Chính Năng Chính:
1. **Upload Ảnh**: Chọn ảnh từ thiết bị hoặc kéo ảnh vào
2. **Chú Thích**: Viết chú thích bài đăng (tối đa 2200 ký tự)
3. **Vị Trí**: Thêm vị trí cho bài đăng
4. **Gắn Thẻ**: Gắn thẻ người dùng khác
5. **Tuỳ Chọn Riêng Tư**:
   - Tắt bình luận
   - Ẩn số lượt thích
6. **Xem Trước Ảnh**: Hiển thị ảnh trước khi đăng
7. **Chế Độ Tối**: Hỗ trợ giao diện sáng/tối hoàn toàn

### 🎨 Giao Diện:
- Modal Instagram-style
- Responsiveness trên mobile
- Animation mượt mà
- Dark mode support

### 📱 Các Endpoint API:

#### 1. Tạo Bài Đăng
```
POST /post/create
Content-Type: multipart/form-data

Parameters:
- image (file): Ảnh bài đăng
- caption (string): Chú thích
- location (string): Vị trí (optional)
- tags (string): Gắn thẻ (optional)
- disable_comments (boolean): Tắt bình luận
- hide_likes (boolean): Ẩn lượt thích
```

**Response (Success):**
```json
{
    "success": true,
    "message": "Bài đăng được tạo thành công!",
    "post_id": 1
}
```

#### 2. Lấy Danh Sách Bài Đăng
```
GET /post/list?page=1
```

**Response:**
```json
{
    "success": true,
    "posts": [
        {
            "id": 1,
            "username": "username",
            "image_url": "/static/uploads/...",
            "caption": "Chú thích bài đăng",
            "created_at": "2026-01-15 10:30:00",
            "user_id": 1,
            "is_owner": true
        }
    ],
    "has_next": true,
    "page": 1
}
```

#### 3. Xóa Bài Đăng
```
DELETE /post/delete/<post_id>
```

**Response:**
```json
{
    "success": true,
    "message": "Bài đăng đã bị xóa"
}
```

## 🚀 Cách Sử Dụng

### 1. Mở Modal Tạo Bài Đăng
Click nút **"Create"** (+ icon) trên navbar tái

### 2. Upload Ảnh
- Click vào khu vực upload hoặc kéo ảnh vào
- Hỗ trợ: PNG, JPG, GIF, WebP
- Tối đa: 10MB

### 3. Viết Chú Thích
- Tối đa 2200 ký tự
- Hiển thị số ký tự hiện tại

### 4. Thêm Thông Tin Thêm
- Vị trí: (optional)
- Gắn thẻ: (optional)
- Tắt bình luận: (checkbox)
- Ẩn lượt thích: (checkbox)

### 5. Đăng Bài
- Click "Đăng bài" để hoàn tất
- Ảnh được lưu tại: `app/static/uploads/`
- Tên file: `{user_id}_{uuid}.{ext}`

## 📁 Cấu Trúc File

```
app/
├── post/
│   ├── __init__.py          # Import blueprint
│   ├── routes.py            # API routes (tạo, xóa, lấy bài đăng)
│
├── templates/
│   └── components/
│       └── create-post-modal.html    # UI Modal
│
├── static/
│   ├── css/
│   │   └── components/
│   │       ├── create-post.css       # Styling modal
│   │       └── post-item.css         # Styling bài đăng
│   ├── js/
│   │   └── main.js                   # Helper functions
│   └── uploads/                      # Thư mục lưu ảnh
```

## 🔐 Bảo Mật

- Yêu cầu đăng nhập: Tất cả endpoint đều bảo vệ bằng `@login_required`
- Kiểm tra quyền sở hữu: Chỉ chủ bài đăng mới được xóa
- Xác thực file: Kiểm tra loại file (image only)
- Giới hạn dung lượng: 10MB max

## ✅ Được Triển Khai

- [x] Upload ảnh
- [x] Viết chú thích
- [x] Xem trước ảnh
- [x] Tuỳ chọn riêng tư
- [x] Drag & drop upload
- [x] Dark mode support
- [x] Responsiveness
- [x] Delete posts
- [x] Flash messages

## 📝 Cần Làm Thêm

- [ ] Like/Unlike posts (database & UI)
- [ ] Comment system
- [ ] Bookmark posts
- [ ] Image editing (filter, crop)
- [ ] Multi-image upload
- [ ] Video upload support
- [ ] Share/Repost
- [ ] Notifications

## 🐛 Troubleshooting

**Lỗi "Không thể upload ảnh":**
- Kiểm tra kích thước ảnh < 10MB
- Kiểm tra định dạng (PNG, JPG, GIF, WebP)
- Kiểm tra quyền ghi vào `app/static/uploads/`

**Ảnh không hiển thị:**
- Kiểm tra đường dẫn trong database
- Kiểm tra file có tồn tại tại `app/static/uploads/`

**Modal không mở:**
- Kiểm tra console cho lỗi JavaScript
- Kiểm tra modal HTML được include trong base.html

## 📚 Tài Liệu Liên Quan

- [Flask File Upload](https://flask.palletsprojects.com/en/2.3.x/patterns/fileuploads/)
- [Werkzeug Utilities](https://werkzeug.palletsprojects.com/en/2.3.x/utils/)
- [Instagram UI Inspiration](https://www.instagram.com/)
