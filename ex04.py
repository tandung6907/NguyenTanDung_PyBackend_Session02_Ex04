"""
PHẦN 1: PHÂN TÍCH INPUT/OUTPUT
- Input: danh sách books (list[dict]) có sẵn trong code, mỗi book gồm
  id, title, quantity. Không có path/query param hay request body.
- Output: JSON gồm "message" và "data" (danh sách sách sắp hết hàng).
- Điều kiện sách sắp hết hàng: quantity <= 5 và quantity phải là số
  hợp lệ (>= 0). Sách thiếu "quantity" hoặc quantity âm sẽ bị bỏ qua.

PHẦN 2: ĐỀ XUẤT GIẢI PHÁP
- Giải pháp 1: Dùng vòng lặp for, kiểm tra từng điều kiện (thiếu key,
  âm, <=5) bằng if/continue, append vào list kết quả.
- Giải pháp 2: Dùng list comprehension kết hợp book.get("quantity")
  và điều kiện lọc trong 1 dòng.

PHẦN 3: SO SÁNH & LỰA CHỌN
Tiêu chí            | for loop          | list comprehension
--------------------|-------------------|--------------------
Độ dễ hiểu          | Dễ hiểu, rõ từng  | Cần quen cú pháp,
                     | bước              | gọn nhưng khó đọc
                     |                   | hơn với nhiều điều kiện
Độ ngắn gọn         | Dài hơn           | Ngắn gọn hơn
Dễ xử lý bẫy dữ liệu| Dễ, vì có thể     | Khó hơn khi nhiều
                     | viết nhiều dòng   | điều kiện (phải gói
                     | điều kiện riêng   | trong 1 expression)
Dễ bảo trì          | Dễ thêm điều kiện | Khó mở rộng khi logic
                     | mới về sau        | phức tạp hơn

=> Lựa chọn: Giải pháp 1 (for loop). Vì bài toán có nhiều bẫy dữ liệu
(thiếu field, quantity âm) cần xử lý rõ ràng từng bước, dùng for loop
giúp code dễ đọc, dễ bảo trì và dễ mở rộng thêm quy tắc nghiệp vụ sau này.

PHẦN 4: THIẾT KẾ CÁC BƯỚC XỬ LÝ
1. Khởi tạo FastAPI app.
2. Khai báo danh sách books (data mẫu).
3. Tạo endpoint GET /books/low-stock.
4. Duyệt từng book trong books:
   - Nếu thiếu "quantity" -> bỏ qua.
   - Nếu quantity < 0 -> bỏ qua.
   - Nếu quantity <= 5 -> thêm vào danh sách kết quả.
5. Nếu danh sách kết quả rỗng -> trả message "Không có sách nào sắp hết hàng".
6. Nếu có kết quả -> trả message "Danh sách sách sắp hết hàng" kèm data.
"""

# TRIÊN KHAI CODE
from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
]

LOW_STOCK_THRESHOLD = 5


@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []

    for book in books:
        quantity = book.get("quantity")

        if quantity is None:
            continue

        if quantity < 0:
            continue

        if quantity <= LOW_STOCK_THRESHOLD:
            low_stock_books.append(book)

    if not low_stock_books:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": [],
        }

    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books,
    }