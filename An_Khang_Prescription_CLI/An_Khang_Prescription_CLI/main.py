"""Chương trình menu dòng lệnh đơn thuốc An Khang."""
from don_thuoc import make_book, add_order, orders_of, top_medicine, cancel_order


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    """Chạy menu liên tục; lỗi nhập liệu chỉ hiện thông báo và quay lại menu."""
    book = make_book()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            phone = input("Số điện thoại: ")
            items = input("Thuốc: ")
            try:
                order_code = add_order(book, phone, items)
                print(f"Đã tạo đơn {order_code}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            continue

        if choice == "2":
            phone = input("Số điện thoại: ")
            print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
            sub_choice = input("Chọn: ").strip()
            try:
                if sub_choice == "1":
                    codes = orders_of(book, phone)
                    print("Các đơn: " + ", ".join(codes))
                elif sub_choice == "2":
                    medicine, quantity = top_medicine(book, phone)
                    print(f"Mua nhiều nhất: {medicine} ({quantity})")
                else:
                    print("Lựa chọn không hợp lệ.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            continue

        if choice == "3":
            order_code = input("Mã đơn: ")
            try:
                phone = cancel_order(book, order_code)
                print(f"Đã hủy đơn của khách {phone}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            continue

        if choice == "4":
            print(f"Đang lưu {len(book['orders'])} đơn. Tạm biệt!")
            break

        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
