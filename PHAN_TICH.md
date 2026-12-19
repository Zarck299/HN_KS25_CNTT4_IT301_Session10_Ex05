PHÂN TÍCH VÀ THIẾT KẾ - MOMO PAYMENT QUEUE CLI

## 1. Input, Output và xử lý bẫy dữ liệu

- Chức năng 1 - Xem hàng đợi
Trường hợp thường: Hàng đợi có 4 yêu cầu. In từng dòng gồm mã YC, số điện thoại, số tiền và dòng tổng kết Đang chờ 4 yêu cầu.
Bẫy dữ liệu: Hàng đợi rỗng. In Đang chờ 0 yêu cầu, không phát sinh lỗi.

- Chức năng 2 - Gửi yêu cầu
Trường hợp thường: Số điện thoại 10 chữ số bắt đầu bằng 0, số tiền nguyên từ 1.000 đến 50.000.000. Thêm vào cuối hàng đợi và in thông báo đã nhận.
Bẫy dữ liệu: Số điện thoại sai định dạng thì báo lỗi số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0. Số tiền không phải số nguyên hoặc nằm ngoài khoảng thì báo lỗi số tiền phải là số nguyên từ 1.000 đến 50.000.000.

- Chức năng 3 - Xử lý yêu cầu
Trường hợp thường: Nhập k nguyên dương. Lấy k phần tử đầu bằng popleft theo đúng thứ tự FIFO và in danh sách đã xử lý.
Bẫy dữ liệu: k không phải số nguyên dương thì báo lỗi và quay lại menu. k lớn hơn số yêu cầu đang chờ thì xử lý hết toàn bộ yêu cầu hiện có. Hàng đợi rỗng thì báo hàng đợi đang trống, không gây lỗi.

- Chức năng 4 - Đo ba cách cài hàng đợi
Trường hợp thường: Lấy hết n phần tử với n là 20.000, 40.000, 80.000 bằng list pop 0, LinkedQueue và deque. Sau đó in số byte của list và deque với 80.000 phần tử bằng sys getsizeof.
Bẫy dữ liệu: Dựng sẵn cả ba cấu trúc ngoài phần tính giờ để chỉ đo đúng thao tác lấy hết. Số liệu bộ nhớ phải đo trực tiếp trên máy kiểm tra.

- Chức năng 5 - Thoát và Menu chính
Trường hợp thường: Chọn 5 để thoát chương trình.
Bẫy dữ liệu: Nhập chữ, số ngoài 1 đến 5 hoặc chuỗi rỗng thì báo lỗi lựa chọn không hợp lệ và in lại menu. Nếu gặp EOFError hoặc KeyboardInterrupt thì thoát an toàn.

## 2. Luồng chương trình (mã giả)

Bước 1: Khởi tạo queue bằng make_queue gồm 4 yêu cầu mẫu.
Bước 2: Lặp vô hạn, in menu từ 1 đến 5 và đọc lựa chọn của người dùng.
Bước 3: Nếu lựa chọn là 1 thì in danh sách yêu cầu và số lượng đang chờ.
Bước 4: Nếu lựa chọn là 2 thì đọc số điện thoại và số tiền, gọi hàm gui_yeu_cau rồi in kết quả hoặc thông báo lỗi.
Bước 5: Nếu lựa chọn là 3 thì đọc k, kiểm tra số nguyên dương, gọi hàm xu_ly_yeu_cau rồi in các yêu cầu đã xử lý.
Bước 6: Nếu lựa chọn là 4 thì dựng sẵn dữ liệu ngoài đồng hồ, đo thời gian lấy hết và bộ nhớ, sau đó in bảng kết quả.
Bước 7: Nếu lựa chọn là 5 thì dừng vòng lặp và thoát chương trình.
Bước 8: Các trường hợp khác thì in thông báo lỗi menu và quay lại Bước 2.

## 3. Độ phức tạp Big O

- Lấy 1 phần tử đầu: list pop 0 là O của n do phải dịch chuyển các phần tử còn lại. LinkedQueue dequeue là O của 1. collections deque popleft là O của 1.
- Lấy hết n phần tử: list pop 0 là O của n bình phương. LinkedQueue là O của n. collections deque là O của n.
Thêm vào cuối hàng đợi: list append là O của 1 trung bình. LinkedQueue enqueue là O của 1. collections deque append là O của 1.

## 4. Bảng số đo chức năng 4 và hệ số tăng khi n gấp đôi

- Số liệu tham chiếu trên Python 3.10:
Với n bằng 20.000: list pop 0 là 26,9 ms, LinkedQueue là 3,5 ms, deque là 0,4 ms.
Với n bằng 40.000: list pop 0 là 125,0 ms, LinkedQueue là 6,9 ms, deque là 0,8 ms.
Với n bằng 80.000: list pop 0 là 517,9 ms, LinkedQueue là 14,5 ms, deque là 1,6 ms.

- Hệ số tăng khi n gấp đôi:
Từ 20.000 lên 40.000: list pop 0 tăng khoảng 4,65 lần, LinkedQueue tăng khoảng 1,97 lần, deque tăng khoảng 2,00 lần.
Từ 40.000 lên 80.000: list pop 0 tăng khoảng 4,14 lần, LinkedQueue tăng khoảng 2,10 lần, deque tăng khoảng 2,00 lần.
Khi chạy thực tế trên máy kiểm tra, cần cập nhật lại bằng giá trị đo được từ hàm do_ba_cach.

## 5. So sánh bộ nhớ, ưu nhược điểm và kết luận

- Bộ nhớ list và deque: Cả hai đều lưu tham chiếu đối tượng. deque chia thành các khối nhỏ nên kích thước sys getsizeof thường nhỉnh hơn list một chút với cùng 80.000 phần tử, nhưng đổi lại không bị suy giảm tốc độ khi lấy phần tử ở đầu hàng.
- LinkedQueue tự cài: Ưu điểm là thao tác thêm và lấy đều có độ phức tạp O của 1, không bị cấp phát lại mảng lớn. Nhược điểm là tốn thêm bộ nhớ cho từng node, chậm hơn deque cài bằng C, đồng thời tốn công viết và bảo trì.
=> Kết luận cho MoMo: Chọn collections deque cho hàng đợi thanh toán giờ cao điểm vì tốc độ cao, độ phức tạp ổn định O của 1 và dễ bảo trì.