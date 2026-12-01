# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Số lượt k (chuỗi đổi sang int) | In tối đa k lượt gần nhất dạng <i>. <HH:MM> | <mã thẻ> (mới nhất trước) | k <= 0 hoặc không phải số: Lỗi: Số lượt phải là số nguyên dương; k > số lượt thì in hết |
| 2 | Mã thẻ (str), giờ HH:MM (str) | Đã ghi lượt <MÃ> lúc <HH:MM>. Tổng <n> lượt. | Sai mã: Lỗi: Mã thẻ phải gồm VT và 4 chữ số; sai giờ: Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59; giờ sớm hơn lượt cuối: Lỗi: Giờ quẹt không được sớm hơn lượt trước (<HH:MM>) |
| 3 (2 tra cứu) | Chọn 1 hoặc 2; mã thẻ (str) nếu chọn 1 | Chọn 1: Thẻ <MÃ> quẹt <số> lượt. Chọn 2: Giờ đông nhất: <HH>:00-<HH>:59 với <số> lượt. | Nhật ký rỗng khi chọn 2: Chưa có lượt quẹt nào.; bằng lượt lấy giờ sớm hơn |
| 4 | Chọn chức năng 4 | Bảng thời gian chạy (ms) và tỉ lệ tăng với n = 20000, 40000, 80000 | Không có dữ liệu nhập tay nên không phát sinh lỗi nhập liệu |
| Menu chính, menu phụ | Lựa chọn menu (str) | Vào chức năng tương ứng hoặc thoát (chọn 5 in Đã lưu nhật ký. Tạm biệt!) | Menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.; menu phụ sai: Lựa chọn không hợp lệ. |

## 2. Luồng chương trình

Bước 1: Khởi tạo danh sách nhật ký mẫu 8 lượt từ make_logs().
Bước 2: Lặp vô hạn việc hiển thị menu chính (1 đến 5) và đọc lựa chọn từ bàn phím.
Bước 3: Gọi hàm xử lý tương ứng (1 xem lượt gần nhất, 2 ghi lượt mới, 3 tra cứu, 4 đo hiệu năng). Nếu gặp dữ liệu sai thì bắt lỗi ValueError, in thông báo lỗi và quay lại menu chính chứ không dừng chương trình.
Bước 4: Khi người dùng chọn 5 thì in lời chào tạm biệt và thoát vòng lặp.

## 3. Big-O

| Thao tác | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| Xem k lượt gần nhất (latest) | O(k) | O(k) | Chỉ duyệt lùi tối đa k phần tử cuối và tạo list mới chứa tối đa k phần tử |
| Ghi lượt mới (add_swipe) | O(1) | O(1) | Kiểm tra lượt cuối và append vào cuối list mất thời gian cố định |
| Đếm theo thẻ (count_card) | O(n) | O(1) | Duyệt qua toàn bộ n lượt trong nhật ký và chỉ dùng 1 biến đếm |
| Giờ đông nhất (busiest_hour) | O(n) | O(1) | Duyệt qua n lượt và dùng mảng đếm cố định 24 phần tử (tương ứng 24 giờ) |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.10 (cậu chạy python main.py chọn mục 4 rồi sửa lại đúng thông số máy và bảng số đo bên dưới)

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---|---|
| 20.000 | 0.39 | 0.76 |
| 40.000 | 0.79 (x2.0) | 1.51 (x2.0) |
| 80.000 | 1.58 (x2.0) | 3.05 (x2.0) |

Nhận xét: Khi n tăng gấp đôi (từ 20.000 lên 40.000 và 80.000), thời gian chạy của cả hai thao tác đều tăng xấp xỉ 2.0 lần, khớp với độ phức tạp tuyến tính O(n). Không nên kết luận chỉ từ một lần chạy vì kết quả đo lẻ dễ bị nhiễu bởi các tiến trình chạy ngầm trên hệ điều hành hoặc bộ nhớ đệm của CPU, nên cần đo lặp nhiều lần rồi lấy trung bình.