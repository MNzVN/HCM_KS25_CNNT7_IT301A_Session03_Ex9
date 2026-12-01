# Phân tích và thiết kế: tra cứu giao dịch theo mã

## 1. Input / Output

| Hàm | Đầu vào | Kết quả |
|---|---|---|
| `find_transaction(codes, target, index=0)` | `list[str]`, mã `str`, chỉ số `int` | Vị trí 0-based đầu tiên từ `index`, hoặc `-1`. Mã được chuẩn hóa. |
| `count_matches(codes, target, index=0)` | Như trên | Số lần khớp từ `index`; list rỗng hoặc không khớp trả `0`. |
| `search_message(codes, target)` | List mã và mã cần tìm | Chuỗi thông báo; target rỗng báo nhập lại, không có báo không tìm thấy, mã trùng kèm số lần. |

## 2. Ba câu hỏi kiểm tra

| Câu hỏi | `find_transaction` | `count_matches` |
|---|---|---|
| Cơ sở | `index >= len(codes)` trả `-1` | `index >= len(codes)` trả `0` |
| Phần ghép | Nếu phần tử hiện tại khớp trả `index`, nếu không dùng kết quả phần còn lại | `int(phần tử hiện tại khớp)` cộng kết quả phần còn lại |
| Tiến về cơ sở | Mỗi lời gọi tăng `index` một đơn vị | Mỗi lời gọi tăng `index` một đơn vị |

## 3. Cắt list và truyền vị trí

Nếu dùng `codes[1:]`, với n phần tử tổng số phần tử bị sao chép là `(n-1)+...+0 = n(n-1)/2`, tức O(n²). Cách truyền `index` không sao chép list, chỉ tốn O(1) phụ thêm cho mỗi lời gọi; đây là cách được triển khai.

## 4. Chạy tay

Với `find_transaction(["A", "B", "C"], "C")`: `index=0` thấy A không khớp, gọi `index=1`; thấy B không khớp, gọi `index=2`; C khớp nên trả 2. Kết quả 2 được trả ngược qua hai lời gọi trước.

## 5. Call stack khi tìm ở dòng 600; trường hợp 5.000 giao dịch

Mã ở dòng 600 tạo khoảng 600 lời gọi đệ quy, từ `index=0` đến `index=599`, cộng các khung bên ngoài. Với 5.000 giao dịch, đệ quy Python có thể vượt giới hạn mặc định và gây `RecursionError`. Trong hệ thống thực tế nên dùng vòng lặp cho dữ liệu lớn, hoặc chỉ tăng giới hạn sau khi đánh giá stack và giới hạn dữ liệu.

## 6. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ, gồm call stack |
|---|---|---|
| `find_transaction` | O(n) | O(n) stack, O(1) ngoài stack |
| `count_matches` | O(n) | O(n) stack, O(1) ngoài stack |
| `search_message` | O(n), tối đa khoảng 2n lượt xử lý | O(n); hai lần đệ quy không lồng nhau |

## 7. Bộ dữ liệu kiểm thử

| Input | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `CODES`, `"MM2403"` | dòng 3 | đạt |
| `CODES`, `"mm2405 "` | dòng 5 | đạt |
| `CODES`, `"MM2402"` | dòng 2, xuất hiện 2 lần | đạt |
| `CODES`, `"MM9999"` | không tìm thấy | đạt |
| `[]`, `"MM2401"` | không tìm thấy | đạt |
| `CODES`, `"   "` | mã giao dịch trống | đạt |
