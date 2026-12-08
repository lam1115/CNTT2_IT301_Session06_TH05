# Phân tích và thiết kế: hệ thống sao kê tài khoản MB Bank

## 1. Input / Output

| Hàm / chức năng                     | Đầu vào                                           | Kết quả khi hợp lệ                                                                                                   | Trường hợp dữ liệu không hợp lệ / biên                                                                                                                                                |
| ----------------------------------- | ------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `make_txs()`                        | Không có                                          | Trả về bản sao của 5 giao dịch mẫu                                                                                   | Không có                                                                                                                                                                              |
| `make_big_txs(n)`                   | `n`: số nguyên không âm                           | Trả về danh sách gồm n giao dịch giả lập                                                                             | Hàm phục vụ tạo dữ liệu kiểm tra; n được truyền từ chương trình                                                                                                                       |
| `money(amount)`                     | `amount`: số nguyên                               | Trả về chuỗi tiền có dấu, phân cách hàng nghìn bằng dấu chấm và kết thúc bằng `đ`                                    | Không xử lý dữ liệu ngoài kiểu số nguyên                                                                                                                                              |
| `statement_slow(txs)`               | Danh sách giao dịch cũ trước, mới sau             | Trả về danh sách mới theo thứ tự mới nhất trước                                                                      | Lịch sử rỗng trả về danh sách rỗng                                                                                                                                                    |
| `add_tx(txs, content, amount_text)` | Danh sách giao dịch, nội dung, số tiền dạng chuỗi | Tạo mã mới, chuẩn hóa nội dung, chuyển số tiền thành số nguyên, thêm giao dịch vào cuối và trả về giao dịch vừa thêm | Nội dung rỗng: `Nội dung không được để trống`; số tiền bằng 0, chữ, số thập phân hoặc chỉ có dấu: `Số tiền phải là số nguyên khác 0 (âm là tiền ra)`. Khi lỗi, lịch sử không thay đổi |
| `latest_first(txs, k)`              | Danh sách giao dịch và số lượng k                 | Trả về tối đa k giao dịch mới nhất theo thứ tự mới nhất trước                                                        | k lớn hơn số giao dịch: trả về toàn bộ; lịch sử rỗng: trả về danh sách rỗng                                                                                                           |
| `capacity_steps(n)`                 | n: số lần thêm phần tử                            | Trả về các cặp (số phần tử, dung lượng byte) tại thời điểm list đổi dung lượng                                       | Chương trình CLI chỉ nhận n từ 1 đến 100                                                                                                                                              |
| `benchmark(sizes, number)`          | Danh sách kích thước cần đo và số lần lặp         | Trả về các bộ (n, thời gian bản cũ, thời gian bản mới), đơn vị ms                                                    | Không có dữ liệu cần nhập từ bàn phím                                                                                                                                                 |
| Chức năng 1                         | k: số giao dịch muốn xem                          | In k giao dịch mới nhất                                                                                              | k không phải số nguyên dương: in thông báo lỗi; k lớn hơn lịch sử thì in toàn bộ                                                                                                      |
| Chức năng 2                         | Nội dung và số tiền                               | In mã giao dịch và số tiền vừa ghi                                                                                   | Nội dung trống hoặc số tiền sai: in lỗi, không thoát chương trình                                                                                                                     |
| Chức năng 3                         | n từ 1 đến 100                                    | In các mốc dung lượng list                                                                                           | n sai hoặc ngoài phạm vi: `Lỗi: Số phần tử phải là số nguyên từ 1 đến 100`                                                                                                            |
| Chức năng 4                         | Không có                                          | In bảng thời gian của n = 20.000, 40.000, 80.000                                                                     | Không có                                                                                                                                                                              |
| Chức năng 5                         | Lựa chọn 5                                        | In lời cảm ơn và kết thúc                                                                                            | Lựa chọn menu khác 1–5: in thông báo lựa chọn không hợp lệ                                                                                                                            |

## 2. Luồng xử lý

### 2.1. Xem sao kê gần nhất

1. Nhận số lượng giao dịch k từ bàn phím.
2. Kiểm tra k là số nguyên dương.
3. Tính vị trí bắt đầu: `max(0, len(txs) - k)`.
4. Duyệt chỉ số từ phần tử cuối về vị trí bắt đầu.
5. Dùng `append()` để đưa từng giao dịch vào danh sách kết quả.
6. In từng giao dịch theo định dạng mã, nội dung và số tiền.

### 2.2. Ghi giao dịch

1. Nhận nội dung và số tiền dưới dạng chuỗi.
2. Xóa khoảng trắng thừa ở đầu và cuối nội dung.
3. Kiểm tra nội dung không được rỗng.
4. Kiểm tra chuỗi số tiền chỉ gồm chữ số, có thể có một dấu `+` hoặc `-` ở đầu.
5. Chuyển số tiền thành số nguyên và kiểm tra khác 0.
6. Tạo mã giao dịch theo số lượng giao dịch hiện có, ví dụ `MB006`.
7. Thêm giao dịch vào cuối danh sách.

### 2.3. Quan sát dung lượng list

1. Tạo một list rỗng.
2. Ghi nhận dung lượng ban đầu bằng `sys.getsizeof()`.
3. Thêm lần lượt n phần tử bằng `append()`.
4. Sau mỗi lần thêm, lấy dung lượng hiện tại.
5. Nếu dung lượng thay đổi, lưu lại số phần tử và dung lượng mới.

### 2.4. So sánh hiệu năng

1. Tạo lịch sử giả lập với từng kích thước 20.000, 40.000 và 80.000.
2. Dùng `timeit.timeit()` để đo `statement_slow()`.
3. Dùng `timeit.timeit()` để đo `latest_first()`.
4. Quy đổi thời gian sang mili giây và in thành bảng.

## 3. Phân tích thuật toán và độ phức tạp

### 3.1. Số phần tử phải dịch chuyển trong `statement_slow`

Khi thêm một phần tử vào đầu list bằng `insert(0, ...)`, các phần tử đã có phải dịch sang phải một vị trí.

Với n giao dịch:

- Lần thêm thứ nhất: dịch 0 phần tử.
- Lần thêm thứ hai: dịch 1 phần tử.
- Lần thêm thứ ba: dịch 2 phần tử.
- ...
- Lần thêm thứ n: dịch n - 1 phần tử.

Tổng số phần tử phải dịch chuyển:

\[
S = 0 + 1 + 2 + \dots + (n-1)
= \frac{n(n-1)}{2}
\]

Vì vậy, độ phức tạp thời gian của `statement_slow()` là **O(n²)**.

### 3.2. So sánh hai cách tạo sao kê

| Tiêu chí              | `statement_slow()`                        | `latest_first()`                             |
| --------------------- | ----------------------------------------- | -------------------------------------------- |
| Cách thực hiện        | Duyệt từ đầu và chèn vào đầu list kết quả | Duyệt chỉ số từ cuối và thêm bằng `append()` |
| Số lần duyệt          | n lần                                     | k lần                                        |
| Thao tác chính        | `insert(0, ...)`                          | Truy cập chỉ số và `append()`                |
| Độ phức tạp thời gian | O(n²)                                     | O(k)                                         |
| Bộ nhớ phụ            | O(n)                                      | O(k)                                         |
| Ảnh hưởng lịch sử gốc | Không thay đổi list gốc                   | Không thay đổi list gốc                      |

Với trường hợp lấy toàn bộ lịch sử, k = n, `latest_first()` có độ phức tạp O(n). Khi chỉ lấy một số giao dịch gần nhất, thuật toán chỉ duyệt đúng số phần tử cần lấy.

### 3.3. Vì sao append vẫn nhanh?

List trong Python sử dụng vùng nhớ liên tục và thường cấp phát dư dung lượng để dự phòng các lần thêm phần tử tiếp theo.

Phần lớn thao tác `append()` chỉ cần đặt phần tử vào vị trí trống tiếp theo và tăng số lượng phần tử. Khi vùng nhớ hiện tại không còn đủ chỗ, Python mới cấp phát vùng nhớ lớn hơn và chuyển các phần tử sang vùng nhớ mới.

Việc chuyển vùng nhớ có thể tốn thời gian ở một số lần thêm, nhưng không xảy ra sau mỗi lần `append()`. Vì vậy, chi phí trung bình của `append()` là O(1), còn n lần thêm có tổng thời gian O(n).

## 4. Kết quả đo thực nghiệm

### 4.1. Thời gian chạy hai cách tạo sao kê

Số liệu tham khảo được đo trong môi trường Python 3.13.5 của phiên thực hiện, mỗi cách chạy một lần cho từng kích thước. Kết quả trên máy khác có thể thay đổi.

| Số giao dịch | `insert(0)` (ms) | Đọc từ cuối (ms) |
| -----------: | ---------------: | ---------------: |
|       20.000 |            47,66 |             0,69 |
|       40.000 |           210,46 |             1,45 |
|       80.000 |           719,27 |             2,85 |

Nhận xét:

- Khi số giao dịch tăng từ 20.000 lên 40.000, thời gian bản cũ tăng khoảng 4,41 lần; bản mới tăng khoảng 2,10 lần.
- Khi số giao dịch tăng từ 40.000 lên 80.000, thời gian bản cũ tăng khoảng 3,42 lần; bản mới tăng khoảng 1,97 lần.
- Bản dùng `append()` và đọc từ cuối nhanh hơn rõ rệt, đặc biệt khi lịch sử có nhiều giao dịch.
- Kết quả thực nghiệm phù hợp với phân tích lý thuyết: bản cũ có độ phức tạp O(n²), bản mới có độ phức tạp O(n) khi lấy toàn bộ lịch sử.

### 4.2. Các mốc thay đổi dung lượng list với n = 40

| Số phần tử | `getsizeof` (byte) | Dung lượng tăng thêm (byte) |
| ---------: | -----------------: | --------------------------: |
|          0 |                 56 |                           - |
|          1 |                 88 |                          32 |
|          5 |                120 |                          32 |
|          9 |                184 |                          64 |
|         17 |                248 |                          64 |
|         25 |                312 |                          64 |
|         33 |                376 |                          64 |

Các giá trị trên là kết quả đo trong môi trường Python 3.13.5. `sys.getsizeof()` có thể cho kết quả khác theo phiên bản Python và môi trường chạy.

Nhận xét:

- Dung lượng list không tăng sau từng lần thêm phần tử.
- Khi list đạt đến giới hạn vùng nhớ hiện tại, Python cấp phát thêm dung lượng.
- Việc cấp phát dư giúp giảm số lần phải mở rộng vùng nhớ.
- Vì vậy, `append()` có chi phí trung bình O(1), mặc dù một số lần thêm riêng lẻ có thể cần chuyển dữ liệu sang vùng nhớ mới.

## 5. Kiểm tra các trường hợp biên

| Trường hợp                         | Kết quả mong đợi                        |
| ---------------------------------- | --------------------------------------- |
| k lớn hơn số giao dịch             | Hiển thị toàn bộ giao dịch hiện có      |
| Lịch sử không có giao dịch         | Không in giao dịch nào                  |
| Nội dung chỉ chứa khoảng trắng     | Báo `Lỗi: Nội dung không được để trống` |
| Số tiền bằng `0` hoặc `-0`         | Báo lỗi số tiền                         |
| Số tiền là số thập phân            | Báo lỗi số tiền                         |
| Số tiền là chữ hoặc chỉ có dấu     | Báo lỗi số tiền                         |
| Số tiền có dấu `+` hoặc `-` hợp lệ | Chuyển thành số nguyên và ghi giao dịch |
| n nhỏ hơn 1 hoặc lớn hơn 100       | Báo lỗi phạm vi số phần tử              |
| Nhập lựa chọn menu không hợp lệ    | Thông báo lỗi và hiển thị lại menu      |

## 6. Kết luận

Chương trình được chia thành hai phần: `sao_ke.py` chứa các hàm xử lý nghiệp vụ và `main.py` quản lý giao diện dòng lệnh.

Việc thay thế thao tác chèn vào đầu list bằng cách duyệt chỉ số từ cuối và sử dụng `append()` giúp giảm độ phức tạp thời gian từ O(n²) xuống O(n) khi tạo toàn bộ sao kê.

Ngoài ra, `sys.getsizeof()` được sử dụng để quan sát quá trình cấp phát dung lượng list, còn `timeit` giúp so sánh thời gian thực hiện của hai thuật toán trên các kích thước dữ liệu khác nhau.
