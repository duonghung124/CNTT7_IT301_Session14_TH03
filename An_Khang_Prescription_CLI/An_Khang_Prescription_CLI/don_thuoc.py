"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang."""

import re


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def _normalize_phone(phone_text):
    """Bỏ khoảng trắng và kiểm tra số điện thoại."""
    phone = "".join(phone_text.split())
    if not re.fullmatch(r"0\d{9}", phone):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def parse_items(text):
    """Đọc các dòng thuốc, chuẩn hóa mã và phát hiện thuốc lặp."""
    result = []
    seen = set()

    for part in text.split(","):
        item_text = part.strip()
        match = re.fullmatch(r"([A-Za-z0-9]{2,8})\s+[xX]\s*(\d+)", item_text)
        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {item_text}")

        code = match.group(1).upper()
        quantity = int(match.group(2))
        if quantity < 1 or quantity > 10:
            raise ValueError(f"Dòng thuốc sai dạng: {item_text}")
        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")

        seen.add(code)
        result.append((code, quantity))

    return result


def add_order(book, phone_text, items_text):
    """Tạo đơn mới sau khi đã xác thực toàn bộ dữ liệu; trả mã đơn."""
    phone = _normalize_phone(phone_text)
    items = parse_items(items_text)

    # Chỉ tăng số thứ tự sau khi mọi dữ liệu đã hợp lệ.
    order_code = f"DT{book['next']:04d}"
    book["orders"][order_code] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_code)
    book["next"] += 1
    return order_code


def orders_of(book, phone_text):
    """Trả danh sách mã đơn của khách theo thứ tự tạo."""
    phone = _normalize_phone(phone_text)
    order_codes = book["by_phone"].get(phone, [])
    if not order_codes:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return list(order_codes)


def top_medicine(book, phone_text):
    """Trả thuốc có tổng lượng mua cao nhất; hòa thì giữ thuốc xuất hiện trước."""
    phone = _normalize_phone(phone_text)
    order_codes = book["by_phone"].get(phone, [])
    if not order_codes:
        raise ValueError(f"Khách {phone} chưa có đơn")

    totals = {}
    for order_code in order_codes:
        for medicine, quantity in book["orders"][order_code]["items"]:
            totals[medicine] = totals.get(medicine, 0) + quantity

    best_code = max(totals, key=totals.get)
    return best_code, totals[best_code]


def cancel_order(book, order_text):
    """Hủy đơn; trả về số điện thoại của khách sở hữu đơn."""
    order_code = order_text.strip().upper()
    order = book["orders"].get(order_code)
    if order is None:
        raise ValueError(f"Không có đơn {order_code}")

    phone = order["phone"]
    del book["orders"][order_code]
    book["by_phone"][phone].remove(order_code)
    if not book["by_phone"][phone]:
        del book["by_phone"][phone]
    return phone
