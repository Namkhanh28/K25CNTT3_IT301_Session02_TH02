# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

Chức năng

Dữ liệu nhập (kiểu)

Kết quả in ra khi hợp lệ

Thông báo trong các bẫy

1. Xem kho sách

Danh sách sách (list)

In từng đầu sách kèm số thứ tự và tổng số đầu sách, tổng số cuốn, tổng giá trị tồn kho

Nếu kho rỗng: Tổng: 0 đầu sách, 0 cuốn, trị giá 0đ

2. Nhập sách

Mã sách (str), tên sách (str), giá bán (str), số lượng (str)

Sách cũ: Mã đã có: Mắt Biếc (tồn 4). và Đã cộng thêm sách. Tồn mới: 10.. Sách mới: Đã thêm sách mới FB006. Kho có 6 đầu sách.

Mã trống: Mã sách không được để trống; mã trùng: Mã sách FB001 đã có trong kho; tên trống: Tên sách không được để trống; giá sai: Giá bán phải là số nguyên dương; số lượng sai: Số lượng phải là số nguyên dương

3. Bán sách

Mã sách (str), số lượng bán (str)

Đã bán 5 cuốn sách FB001. Còn lại 7 cuốn.

Mã không tồn tại: Mã sách FB999 không có trong kho; số lượng sai: Số lượng phải là số nguyên dương; bán quá tồn: Không đủ sách: còn 4 cuốn

4. Top 3 sách tồn nhiều nhất

Danh sách sách (list), số lượng cần lấy (int)

In 3 đầu sách có số lượng tồn lớn nhất, nhiều trước; nếu bằng nhau giữ thứ tự ban đầu

Nếu kho rỗng: không có sách để hiển thị; nếu số lượng sách ít hơn 3 thì hiển thị tất cả

5. Thoát

Lựa chọn menu (str)

Đã đóng sổ kho. Hẹn gặp lại!

Không có bẫy riêng

Menu không hợp lệ

Lựa chọn (str)

Không áp dụng

Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

### Giải thích

- Chức năng 1: Sử dụng danh sách đơn hàng để hiển thị thông tin và tính tổng tiền thu hộ.
- Chức năng 2: Chuẩn hóa mã đơn bằng `strip()` và `upper()`, kiểm tra dữ liệu trước khi thêm vào danh sách.
- Chức năng 3: Chuẩn hóa mã tìm kiếm và sử dụng thuật toán tìm kiếm tuyến tính.
- Chức năng 4: So sánh tên quận bằng `lower()` để không phân biệt chữ hoa và chữ thường.
- Chức năng 5: Kết thúc vòng lặp menu bằng `break`.
- Menu không hợp lệ: Kiểm tra lựa chọn trước khi thực hiện chức năng. Nếu sai thì thông báo và yêu cầu nhập lại.

## 2. Luồng chương trình

### Các bước thực hiện

**Bước 1: Khởi tạo dữ liệu**

- Gọi hàm `make_orders()` để tạo bản sao danh sách đơn hàng mẫu.
- Lưu danh sách vào biến `orders`.

**Bước 2: Hiển thị menu**

- In tiêu đề chương trình.
- Hiển thị 5 chức năng.
- Yêu cầu người dùng nhập lựa chọn từ 1 đến 5.

**Bước 3: Kiểm tra lựa chọn**

- Nếu nhập `1`, `2`, `3`, `4` hoặc `5`: tiếp tục xử lý.
- Nếu nhập `abc`, `7`, `2.5` hoặc Enter: in thông báo lựa chọn không hợp lệ và quay lại menu.

**Bước 4: Thực hiện chức năng được chọn**

- **Chức năng 1 – Xem danh sách:**
  - Duyệt danh sách đơn hàng.
  - In từng đơn kèm số thứ tự.
  - Tính tổng tiền thu hộ.
  - In tổng số đơn và tổng tiền.

- **Chức năng 2 – Thêm đơn mới:**
  - Nhập mã đơn, người nhận, quận và tiền thu hộ.
  - Chuẩn hóa mã đơn.
  - Kiểm tra mã trống, mã trùng, người nhận trống, quận trống và tiền thu hộ.
  - Nếu dữ liệu hợp lệ, thêm đơn vào cuối danh sách.
  - Nếu dữ liệu sai, phát sinh `ValueError`, bắt lỗi và in thông báo. Danh sách không thay đổi.

- **Chức năng 3 – Tra cứu đơn:**
  - Nhập mã đơn cần tìm.
  - Chuẩn hóa mã đơn.
  - Duyệt danh sách từ đầu đến cuối.
  - Tăng biến đếm số lần so sánh sau mỗi lần kiểm tra mã.
  - Nếu tìm thấy, trả về đơn hàng và dừng tìm kiếm.
  - Nếu không tìm thấy, trả về `None` và tổng số lần so sánh.
  - In kết quả tra cứu.

- **Chức năng 4 – Đếm đơn theo quận:**
  - Nhập tên quận.
  - Duyệt danh sách đơn hàng.
  - So sánh tên quận không phân biệt hoa thường.
  - Tăng biến đếm nếu quận trùng khớp.
  - In số lượng đơn thuộc quận đó.

- **Chức năng 5 – Thoát:**
  - In thông báo kết thúc.
  - Sử dụng `break` để dừng vòng lặp menu.

**Bước 5: Lặp lại chương trình**

- Sau khi hoàn thành chức năng 1, 2, 3 hoặc 4, quay lại hiển thị menu.
- Tiếp tục cho đến khi người dùng chọn chức năng 5.

### Mã giả

## 3. Số lần so sánh của tra cứu

Sử dụng thuật toán tìm kiếm tuyến tính (Linear Search).

Danh sách mẫu có 5 đơn hàng:

1. GH1001
2. GH1002
3. GH1003
4. GH1004
5. GH1005

| Trường hợp  |      5 đơn mẫu | n đơn |
| ----------- | -------------: | ----: |
| Mã ở đầu    | 1 lần (GH1001) | 1 lần |
| Mã ở cuối   | 5 lần (GH1005) | n lần |
| Mã không có | 5 lần (GH9999) | n lần |

### Giải thích

- **Mã ở đầu:** Chỉ cần so sánh với đơn đầu tiên là tìm thấy nên mất 1 lần so sánh.
- **Mã ở cuối:** Phải so sánh lần lượt tất cả 5 đơn mới tìm thấy nên mất 5 lần so sánh.
- **Mã không có:** Phải duyệt hết danh sách nhưng vẫn không tìm thấy nên mất 5 lần so sánh.

Với danh sách có n đơn:

- Trường hợp tốt nhất: 1 lần so sánh khi tìm thấy mã ở đầu danh sách (n > 0).
- Trường hợp xấu nhất: n lần so sánh khi mã nằm cuối danh sách hoặc không tồn tại.
- Nếu danh sách rỗng: 0 lần so sánh.

## 4. Big-O

| Chức năng                       | Big-O thời gian | Lý do                                                                                                                           |
| ------------------------------- | --------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Xem danh sách và tính tổng tiền | O(n)            | Phải duyệt qua toàn bộ n đơn hàng để hiển thị và tính tổng tiền thu hộ.                                                         |
| Thêm đơn mới                    | O(n)            | Phải duyệt danh sách để kiểm tra mã đơn có bị trùng hay không. Thao tác thêm vào cuối danh sách có độ phức tạp O(1) trung bình. |
| Tra cứu đơn theo mã             | O(n)            | Sử dụng tìm kiếm tuyến tính, trong trường hợp xấu nhất phải so sánh với toàn bộ n đơn hàng.                                     |
| Đếm đơn theo quận               | O(n)            | Phải duyệt toàn bộ danh sách để đếm số đơn thuộc quận được nhập nh                                                              |
| Thoát chương trình              | O(1)            | Chỉ thực hiện thao tác kết thúc vòng lặp, không cần duyệt danh sách.                                                            |

### Kết luận

Chương trình GHTK Daily Orders CLI sử dụng cấu trúc dữ liệu List để lưu trữ đơn hàng và các hàm để xử lý từng chức năng riêng biệt.

Thuật toán tìm kiếm tuyến tính giúp tra cứu đơn hàng đơn giản, dễ triển khai và phù hợp với danh sách nhỏ. Tuy nhiên, khi số lượng đơn hàng tăng lên hàng chục nghìn, thời gian tìm kiếm có thể tăng theo số lượng đơn.

Có thể sử dụng Dictionary để tối ưu chức năng tra cứu mã đơn trong phiên bản nâng cấp tiếp theo.
