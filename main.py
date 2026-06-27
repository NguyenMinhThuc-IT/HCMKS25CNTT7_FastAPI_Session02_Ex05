from fastapi import FastAPI

# Khởi tạo ứng dụng FastAPI với đầy đủ thông tin meta
app = FastAPI(
    title="Hệ thống API Quản lý Sản phẩm - Rikkei Store",
    description="API cung cấp các tính năng quản lý sản phẩm, kho hàng và thống kê",
    version="1.0.0"
)

# Nhóm các endpoint bằng thẻ tags=["Sản phẩm"] để giao diện Swagger UI tự động gom nhóm gọn gàng
PRODUCT_TAG = ["Sản phẩm"]
STATS_TAG = ["Thống kê & Tiếp thị"]

# ==============================================================================
# I. 6 ENDPOINT CHÍNH (CRUD & BASIC)
# ==============================================================================

@app.get("/products", tags=PRODUCT_TAG, summary="Lấy danh sách tất cả sản phẩm")
def get_all_products():
    """API trả về danh sách toàn bộ sản phẩm hiện có trong kho hàng."""
    return {
        "message": "Lấy danh sách sản phẩm thành công",
        "data": [
            {"id": 1, "name": "iPhone 15 Pro Max", "price": 30000000, "stock": 15},
            {"id": 2, "name": "MacBook M3 Pro", "price": 45000000, "stock": 8}
        ]
    }


@app.get("/products/detail", tags=PRODUCT_TAG, summary="Xem chi tiết một sản phẩm")
def get_product_detail():
    """API mô phỏng việc xem thông tin chi tiết cấu hình của một sản phẩm cụ thể."""
    return {
        "message": "Lấy thông tin chi tiết sản phẩm thành công",
        "data": {
            "id": 1,
            "name": "iPhone 15 Pro Max",
            "price": 30000000,
            "stock": 15,
            "specification": "256GB, Titanium Natural, chip A17 Pro"
        }
    }


@app.post("/products", tags=PRODUCT_TAG, summary="Thêm sản phẩm mới")
def create_product():
    """API mô phỏng hành động tiếp nhận thông tin và tạo mới một sản phẩm."""
    return {
        "message": "Thêm mới sản phẩm thành công!",
        "status": "Created"
    }


@app.put("/products/update", tags=PRODUCT_TAG, summary="Cập nhật thông tin sản phẩm")
def update_product():
    """API mô phỏng hành động chỉnh sửa thông tin (giá, số lượng) của sản phẩm hiện tại."""
    return {
        "message": "Cập nhật thông tin sản phẩm thành công!",
        "status": "Updated"
    }


@app.delete("/products/delete", tags=PRODUCT_TAG, summary="Xóa một sản phẩm")
def delete_product():
    """API mô phỏng việc xóa vĩnh viễn hoặc ẩn sản phẩm khỏi hệ thống kinh doanh."""
    return {
        "message": "Xóa sản phẩm khỏi hệ thống thành công!",
        "status": "Deleted"
    }


@app.get("/products/statistics", tags=STATS_TAG, summary="Xem thống kê tổng quan kho hàng")
def get_product_statistics():
    """API phục vụ cho dashboard của quản lý, thống kê tổng số lượng hàng hóa."""
    return {
        "message": "Lấy dữ liệu báo cáo thống kê kho thành công",
        "data": {
            "total_products_types": 120,
            "total_items_in_stock": 4500,
            "estimated_total_value": "1.250.000.000 VND"
        }
    }

# ==============================================================================
# II. 2 ENDPOINT SÁNG TẠO / MỞ RỘNG
# ==============================================================================

@app.get("/products/best-sellers", tags=STATS_TAG, summary="Lấy danh sách sản phẩm bán chạy nhất")
def get_best_selling_products():
    """API lọc ra top các sản phẩm có số lượng đơn hàng phát sinh cao nhất trong tháng."""
    return {
        "message": "Lấy danh sách sản phẩm bán chạy nhất thành công",
        "data": [
            {"id": 1, "name": "iPhone 15 Pro Max", "total_sold": 350},
            {"id": 5, "name": "Tai nghe AirPods Pro 2", "total_sold": 500}
        ]
    }


@app.get("/products/sale", tags=STATS_TAG, summary="Lấy danh sách sản phẩm khuyến mãi")
def get_on_sale_products():
    """API phục vụ cho trang chủ frontend, lấy các sản phẩm đang có chương trình giảm giá."""
    return {
        "message": "Lấy danh sách sản phẩm khuyến mãi (Flash Sale) thành công",
        "data": [
            {"id": 2, "name": "MacBook M3 Pro", "original_price": 45000000, "sale_price": 41990000, "discount": "7%"}
        ]
    }