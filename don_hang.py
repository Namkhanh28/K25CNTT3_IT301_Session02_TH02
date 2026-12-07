
"""
Nghiệp vụ kho sách của nhà sách Fahasa chi nhánh Nguyễn Huệ.

Mỗi đầu sách là một list:
[ma_sach, ten_sach, so_cuon_ton, gia_ban]
"""

SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    return [book[:] for book in SAMPLE_BOOKS]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def format_book(book):
    return f"{book[0]} | {book[1]} | tồn {book[2]} | {money(book[3])}"


def parse_positive(text, message):
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)

    return int(text)


def stock_summary(books):
    """
    Tính tổng số đầu sách, tổng số cuốn và tổng giá trị tồn kho.

    Giá trị trả về: (số đầu sách, tổng số cuốn, tổng giá trị).
    """

    total_books = len(books)
    total_quantity = 0
    total_value = 0
    for book in books:
        quantity = book[2]
        price = book[3]

        total_quantity += quantity
        total_value += quantity * price

    return total_books, total_quantity, total_value


def find_book(books, code):
    """
    Tìm đầu sách theo mã.

    Không phân biệt chữ hoa, chữ thường.
    Bỏ khoảng trắng ở hai đầu mã.

    Trả về đầu sách nếu tìm thấy, ngược lại trả về None.
    """
    code = str(code).strip().upper()

    for book in books:
        if book[0].strip().upper() == code:
            return book

    return None


def add_stock(book, qty_text):
    """
    Cộng thêm số lượng sách vào đầu sách đã có.

    Số lượng phải là số nguyên dương.
    Trả về số lượng tồn mới.
    """

    quantity = parse_positive(
        qty_text,
        "Số lượng phải là số nguyên dương"
    )
    book[2] += quantity

    return book[2]


def add_book(books, code, title, price_text, qty_text):
    """
    Thêm đầu sách mới vào cuối kho.

    Các lỗi:
    - Mã sách không được để trống
    - Mã sách <MÃ> đã có trong kho
    - Tên sách không được để trống
    - Giá bán phải là số nguyên dương
    - Số lượng phải là số nguyên dương

    Trả về đầu sách mới nếu thành công.
    """
    code = str(code).strip().upper()
    if code == "":
        raise ValueError("Mã sách không được để trống")

    if find_book(books, code) is not None:
        raise ValueError(f"Mã sách {code} đã có trong kho")

    title = str(title).strip()

    if title == "":
        raise ValueError("Tên sách không được để trống")

    price = parse_positive(
        price_text,
        "Giá bán phải là số nguyên dương"
    )
    quantity = parse_positive(
        qty_text,
        "Số lượng phải là số nguyên dương"
    )

    new_book = [code, title, quantity, price]
    books.append(new_book)

    return new_book


def sell_book(books, code, qty_text):
    """
    Bán số lượng sách được yêu cầu.

    Các lỗi:
    - Mã sách <MÃ> không có trong kho
    - Số lượng phải là số nguyên dương
    - Không đủ sách: còn <n> cuốn

    Trả về đầu sách sau khi bán.
    """

    code = str(code).strip().upper()

    book = find_book(books, code)

    if book is None:
        raise ValueError(f"Mã sách {code} không có trong kho")
    quantity = parse_positive(
        qty_text,
        "Số lượng phải là số nguyên dương"
    )

    if quantity > book[2]:
        raise ValueError(f"Không đủ sách: còn {book[2]} cuốn")
    book[2] -= quantity

    return book


def top_stock(books, k):
    """
    Trả về k đầu sách có số lượng tồn nhiều nhất.

    - Sắp xếp số lượng tồn giảm dần.
    - Nếu bằng nhau, giữ thứ tự ban đầu.
    - Không thay đổi thứ tự danh sách books.
    """

    sorted_books = sorted(
        books,
        key=lambda book: book[2],
        reverse=True
    )
    return sorted_books[:k]
