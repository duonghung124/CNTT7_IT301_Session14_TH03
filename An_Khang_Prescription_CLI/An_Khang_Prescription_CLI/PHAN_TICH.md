# Phân tích và thiết kế: An Khang Prescription CLI

## 1. Cấu trúc dữ liệu

Sử dụng hai dict nằm trong `book`:

- `orders`: khóa là mã đơn (`DT0001`), giá trị gồm số điện thoại và danh sách cặp `(mã thuốc, số lượng)`.
- `by_phone`: khóa là số điện thoại, giá trị là list mã đơn theo đúng thứ tự tạo.
- `next`: số thứ tự sẽ cấp cho đơn hợp lệ tiếp theo.

Ví dụ một đơn trong `orders`:

```python
"DT0001": {
    "phone": "0912345678",
    "items": [("PARA", 2), ("VITC", 1)]
}
```

## 2. Input / Output và các trường hợp lỗi

| Chức năng | Input | Output khi thành công | Trường hợp lỗi |
|---|---|---|---|
| Tạo đơn | Số điện thoại và chuỗi thuốc, ví dụ `PARA x2, VITC x1` | Thêm đơn vào hai dict, trả mã `DTxxxx` | Số điện thoại sai: `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; dòng thuốc sai: `Dòng thuốc sai dạng: <phần sai>`; thuốc trùng sau chuẩn hóa: `Thuốc lặp trong đơn: <MÃ>` |
| Tra cứu - danh sách | Số điện thoại, chọn `1` | Các mã đơn theo thứ tự tạo | `Khách <số> chưa có đơn` |
| Tra cứu - thuốc mua nhiều | Số điện thoại, chọn `2` | Mã thuốc và tổng số lượng lớn nhất | `Khách <số> chưa có đơn` |
| Hủy đơn | Mã đơn | Xóa khỏi `orders` và xóa mã khỏi list trong `by_phone`; trả số điện thoại | `Không có đơn <MÃ>` |
| Thoát | Chọn `4` | In số đơn còn lại và kết thúc | Lựa chọn menu sai sẽ báo lỗi và tiếp tục |

Số điện thoại được bỏ khoảng trắng trước khi kiểm tra; kết quả phải có đúng 10 chữ số và bắt đầu bằng `0`.

Mỗi dòng thuốc phải có mã dài 2-8 ký tự chữ/số, dấu `x` (không phân biệt hoa thường) và số lượng từ 1 đến 10. Mã thuốc được chuyển thành chữ hoa trước khi kiểm tra trùng. Vì vậy `PARA` và `para` là cùng một thuốc. Dòng rỗng, thiếu `x`, số lượng ngoài khoảng, mã quá ngắn/dài hoặc có ký tự lạ đều bị từ chối.

## 3. Luồng chương trình

1. `make_book()` tạo sổ và nạp ba đơn mẫu.
2. In menu chính và đọc lựa chọn.
3. Tạo đơn: chuẩn hóa/kiểm tra điện thoại, phân tích toàn bộ dòng thuốc, sau đó mới lấy mã và cập nhật hai dict.
4. Tra cứu: lấy trực tiếp list mã đơn từ `by_phone`; menu phụ chọn danh sách hoặc tính tổng thuốc.
5. Hủy đơn: tìm đơn theo mã trong `orders`, xóa đơn và xóa mã tương ứng trong `by_phone`. Nếu khách không còn đơn thì xóa luôn khóa số điện thoại.
6. Mọi lỗi nghiệp vụ được bắt tại menu, in `Lỗi: ...` rồi quay lại menu. Lựa chọn không hợp lệ cũng không làm chương trình dừng.
7. Chọn `4` để kết thúc.

### Mã giả tạo đơn

```text
chuẩn hóa và kiểm tra số điện thoại
phân tích tất cả dòng thuốc
nếu có dòng sai hoặc mã trùng: báo lỗi, không thay đổi sổ
tạo mã từ book.next
lưu đơn vào orders
dùng by_phone.setdefault(phone, []) rồi thêm mã đơn
tăng book.next
trả mã đơn
```

### Mã giả tra thuốc mua nhiều nhất

```text
lấy list mã đơn từ by_phone[phone]
duyệt các đơn của riêng khách đó
cộng số lượng từng mã thuốc vào dict totals
chọn khóa có tổng lớn nhất
nếu bằng nhau, max giữ khóa được thêm trước nên thuốc xuất hiện trước được chọn
```

## 4. Hai dict sau từng thao tác của màn hình mẫu

Sổ mẫu ban đầu:

| `orders` | `by_phone` |
|---|---|
| `DT0001` → `0912345678`: PARA x2, VITC x1 | `0912345678` → [`DT0001`, `DT0003`] |
| `DT0002` → `0987654321`: AMOX x1 | `0987654321` → [`DT0002`] |
| `DT0003` → `0912345678`: VITC x3 | |

Các thao tác tra cứu chỉ đọc dữ liệu nên hai dict không đổi.

| Thao tác | `orders` | `by_phone` |
|---|---|---|
| Ban đầu | DT0001, DT0002, DT0003 | 0912345678 → [DT0001, DT0003]; 0987654321 → [DT0002] |
| Tạo đơn lỗi trùng PARA | Không đổi | Không đổi |
| Tạo đơn lỗi `AMOX 2` | Không đổi | Không đổi |
| Tạo đơn hợp lệ cho 0987654321: `AMOX x2` | Thêm DT0004 | 0987654321 → [DT0002, DT0004] |
| Tra khách 0900000000 | Không đổi | Không đổi |
| Hủy DT0001 | Xóa DT0001 | 0912345678 → [DT0003]; 0987654321 → [DT0002, DT0004] |
| Hủy DT0009 không tồn tại | Không đổi | Không đổi |
| Tra danh sách 0912345678 | Không đổi | Kết quả [DT0003] |

Lưu ý: ví dụ màn hình trong đề minh họa các thao tác độc lập; bảng trên bám theo đúng thứ tự phím của kịch bản kiểm tra tự động.

## 5. Vì sao chỉ tạo mã sau khi kiểm tra dữ liệu?

Nếu tăng `next` hoặc ghi đơn trước khi xác thực xong, một đơn sai có thể làm nhảy số thứ tự hoặc để lại dữ liệu dở dang. Vì vậy chương trình kiểm tra số điện thoại và phân tích toàn bộ dòng thuốc trước. Chỉ khi tất cả hợp lệ mới tạo `DTxxxx`, cập nhật hai dict và tăng `next`. Đơn lỗi không làm thay đổi sổ hay số thứ tự.

## 6. Độ phức tạp Big-O

Gọi `N` là tổng số đơn toàn chuỗi, `k` là số đơn của một khách.

- Tra danh sách đơn bằng `by_phone.get(phone)`: trung bình **O(1)** để tìm khóa dict, sau đó **O(k)** để trả/hiển thị k mã đơn.
- Tra cứu thuốc mua nhiều nhất: **O(k + m)**, với `m` là tổng số dòng thuốc trong các đơn của khách đó.
- Cách cũ duyệt list toàn bộ đơn: **O(N)** cho mỗi lần tra cứu, dù khách chỉ có vài đơn.

Với 30.000 đơn và 3.000 khách, tra theo `by_phone` chỉ xử lý các đơn thuộc khách đang hỏi, không quét toàn bộ 30.000 đơn. `setdefault` tạo list cho khách mới một cách gọn và chỉ thêm mã đơn theo thứ tự tạo.
