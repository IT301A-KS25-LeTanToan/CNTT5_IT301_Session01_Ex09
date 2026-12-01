# Phân tích: Khung giờ cao điểm đặt hàng

## 1. Input và Output

### `parse_hour(text)`
- Input: `text` là chuỗi thời điểm đặt hàng.
- Output: trả về số nguyên từ 0 đến 23 nếu chuỗi đúng dạng `HH:MM`; trả về `None` nếu sai định dạng hoặc giờ/phút nằm ngoài phạm vi.
- Chuỗi có khoảng trắng ở đầu/cuối được xử lý bằng `strip()`. Ví dụ `" 09:05 "` trả về `9`.
- Các chuỗi `"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"` và `""` đều trả về `None`.

### `count_by_hour(times)`
- Input: `times` là danh sách (hoặc iterable) các chuỗi thời điểm.
- Output: một tuple gồm list có đúng 24 số đếm và số dòng không hợp lệ.
- Phần tử `counts[h]` là số đơn trong giờ `h`. Mỗi dòng không hợp lệ chỉ làm tăng biến `invalid` một lần.
- Ví dụ với dữ liệu chạy thử: `counts[20] = 3`, `counts[13] = 2`, `counts[21] = 2`, `counts[9] = 1`; có 3 dòng lỗi.

### `peak_hour_message(times)`
- Input: danh sách các chuỗi thời điểm đặt hàng.
- Output: chuỗi thông báo giờ có nhiều đơn nhất và số dòng lỗi.
- Nếu nhiều giờ có số đơn bằng nhau, chọn giờ sớm hơn.
- Nếu không có đơn hợp lệ (danh sách rỗng hoặc toàn dòng lỗi), trả về thông báo chưa có đơn hợp lệ.

## 2. Thiết kế 24 ô đếm

Mỗi đơn hợp lệ chỉ cần xác định giờ rồi tăng một ô tương ứng trong list `counts`. Ví dụ đơn lúc `20:15`, `20:47`, `20:59` đều tăng `counts[20]`.

Không cần giữ lại từng thời điểm vì sau khi đếm, thông tin cần để tìm giờ cao điểm chỉ là tổng số đơn của từng giờ. Số ô luôn là 24, không phụ thuộc số dòng đầu vào.

Với dữ liệu trong kịch bản chạy thử, các ô khác 0 là:

| Giờ | Số đơn |
|---:|---:|
| 09 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

Các ô còn lại từ 0 đến 23 đều bằng 0; có 3 dòng không hợp lệ (`24:10`, `07:60`, `9:05`).

## 3. Các bước kiểm tra trong `parse_hour`

1. Xóa khoảng trắng hai đầu bằng `strip()`.
2. Kiểm tra chuỗi có đúng 5 ký tự không.
3. Kiểm tra ký tự ở vị trí 2 có phải dấu `:` không.
4. Kiểm tra bốn vị trí còn lại đều là chữ số.
5. Chuyển hai ký tự giờ và hai ký tự phút sang số nguyên.
6. Kiểm tra giờ nằm trong khoảng 0–23 và phút nằm trong khoảng 0–59.
7. Nếu tất cả hợp lệ, trả về giờ; nếu không, trả về `None`.

Cần kiểm tra độ dài và dấu `:` trước khi gọi `int()` để bảo đảm cắt đúng hai phần giờ/phút và tránh chuyển đổi những chuỗi sai cấu trúc. Kiểm tra chữ số trước `int()` cũng giúp tránh lỗi `ValueError` với dữ liệu như `"ab:cd"`.

## 4. Mã giả của `peak_hour_message`

```text
Nhận danh sách times
Gọi count_by_hour để lấy counts và invalid
Đặt peak_hour = chưa có giờ
Đặt peak_count = 0

Duyệt hour từ 0 đến 23:
    Nếu counts[hour] > peak_count:
        peak_count = counts[hour]
        peak_hour = hour

Nếu chưa có peak_hour:
    Trả về thông báo chưa có đơn hợp lệ

Trả về thông báo giờ cao điểm và số dòng lỗi
```

Việc duyệt từ 0 đến 23 và chỉ cập nhật khi `counts[hour] > peak_count` (không dùng `>=`) bảo đảm giờ sớm hơn được giữ lại khi có nhiều giờ bằng số đơn.

## 5. Mở rộng để tìm khung giờ vắng nhất

Có thể duyệt 24 ô đếm sau khi đã đếm xong. Bỏ qua các giờ có `counts[hour] == 0`, sau đó tìm giá trị nhỏ nhất trong các giờ còn đơn. Nếu bằng nhau và cần chọn giờ sớm hơn, tiếp tục duyệt từ 0 đến 23 và chỉ cập nhật khi số đếm nhỏ hơn giá trị nhỏ nhất hiện tại.

Không cần thêm cấu trúc lưu từng đơn. Thời gian vẫn là O(n) vì bước đếm duyệt n dòng; bước tìm giờ vắng nhất chỉ duyệt 24 ô, tức O(1). Bộ nhớ phụ vẫn O(1).

## 6. Độ phức tạp

Gọi `n` là số dòng thời điểm đầu vào.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1) | O(1) |
| `count_by_hour` | O(n) | O(1) |
| `peak_hour_message` | O(n) | O(1) |

`count_by_hour` duyệt danh sách đúng một lần. List 24 ô đếm có kích thước cố định, biến đếm lỗi và một số biến tạm cũng không tăng theo `n`.

Nếu lưu tất cả giờ vào một list rồi sắp xếp, cần O(n) bộ nhớ để lưu dữ liệu và thường mất O(n log n) thời gian sắp xếp. Cách 24 ô đếm chỉ cần O(n) thời gian để đọc và đếm, sau đó duyệt 24 ô (O(1)); bộ nhớ phụ là O(1).
