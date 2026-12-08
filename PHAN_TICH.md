# Phân tích và thiết kế: báo cáo ca Petrolimex

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp biên / dữ liệu sai |
|---|---|---|---|
| Xem nhật ký | Không | Mỗi node một dòng `mã | nhiên liệu | lít` | Nhật ký rỗng thì không có dòng bản ghi |
| Ghi lần bơm | Nhiên liệu và lít dạng chuỗi | Cấp mã tiếp theo, chuẩn hóa nhiên liệu, nối cuối; in `Đã ghi <mã>: <loại> <lít> lít.` | Không nhận nhiên liệu ngoài RON95/E5/DO; số lít phải trong 0.1–200, tối đa 1 số lẻ; dấu phẩy và dấu chấm đều nhận |
| Báo cáo ca | Ngưỡng lít, đổi sang decilít | Tổng theo thứ tự RON95/E5/DO; lần nhiều nhất; các mã đạt ngưỡng theo thứ tự ghi | Ngưỡng sai dùng cùng thông báo giới hạn số lít; nhật ký rỗng cho tổng 0, mã nhiều nhất `None`, danh sách rỗng; nếu bằng nhau lấy mã xuất hiện trước, ngưỡng bằng lượng bơm vẫn tính |
| Đo | Không | Bảng thời gian bản cũ/mới cho 500, 1.000, 2.000 | Không sửa nhật ký |
| Thoát | `"5"` | `Đã chốt ca. Tạm biệt!` | Lựa chọn chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Phân tích `report_slow`

Với n bản ghi, vòng lặp gọi `count()` một lần rồi `get(i)` tại mọi chỉ số. `totals` luôn là tuple 3 phần tử; phép cắt và ghép tạo tuple mới mỗi vòng. Danh sách `over` có q mã đạt ngưỡng.

| Dòng lệnh | Số node đi qua hoặc phần tử bị chép mỗi lần | Tổng theo n | Lý do |
|---|---:|---:|---|
| `log.count()` | n node | n | Duyệt toàn bộ danh sách để tìm số node |
| `log.get(i)` | i liên kết (tối đa i node tiến qua) | `0 + 1 + ... + (n-1) = n(n-1)/2` | Danh sách liên kết không truy cập trực tiếp theo chỉ số; mỗi lần bắt đầu lại từ head |
| `totals = totals[:k] + (...) + totals[k+1:]` | Tối đa 3 phần tử được sao chép vào tuple mới | Tối đa `3n` phần tử, tức `O(n)` tổng | Tuple luôn dài 3; phép cập nhật không phải nút thắt tiệm cận |
| `over = over + [code]` | Nếu hiện có j mã thì chép j mã cũ và thêm mã mới | `0 + 1 + ... + (q-1) + q = q(q+1)/2`, tối đa `n(n+1)/2` | Nối list tạo list mới mỗi lần đạt ngưỡng |

Do `get(i)` và nối list đều có tổng chi phí bậc hai, thời gian tệ nhất là `O(n²)`. Bộ nhớ kết quả là `O(q)` (tối đa `O(n)`); các tuple/list trung gian được cấp phát lặp lại, nhưng đỉnh bộ nhớ phụ vẫn `O(n)`. `count()` thêm một lượt tuyến tính nhưng không thay đổi bậc thời gian tổng.

## 3. Thiết kế `report_fast` và số đo

Duyệt trực tiếp từ `log.head` theo `next`, đúng một lần. Dùng ba bộ tích lũy tổng, cập nhật mã lớn nhất chỉ khi số lít **lớn hơn** giá trị lớn nhất trước đó (giữ lần đầu khi hòa), và `append` mã vào danh sách kết quả nếu lượng bơm đạt ngưỡng. Trả tổng dưới dạng tuple. Không gọi `report_slow`, `get()` hay `count()`, và không đổi liên kết/node.

Thời gian `O(n)`; bộ nhớ `O(q)` cho danh sách mã thỏa ngưỡng (tối đa `O(n)`), ngoài ra `O(1)` cho tổng và giá trị lớn nhất.

Đo trên máy này (Python 3.14, Windows; ms mỗi lần chạy):

| n | Bản cũ (ms) | Bản mới (ms) | Tăng khi n gấp đôi (cũ / mới) |
|---:|---:|---:|---|
| 500 | 3.51 | 0.09 | — |
| 1.000 | 8.16 | 0.12 | 2.32x / 1.37x |
| 2.000 | 32.14 | 0.21 | 3.94x / 1.69x |

Đo thời gian nhỏ biến động theo tải máy; xu hướng bản cũ gần bốn lần khi gấp đôi n phản ánh truy cập theo chỉ số, còn bản mới tăng gần tuyến tính. Kiểm tra tải xác nhận bản mới xử lý 200.000 bản ghi dưới giới hạn một giây.

## Nghiên cứu mở rộng: `__slots__`

Thông thường, thuộc tính của đối tượng được tra cứu qua lớp và vùng lưu thuộc tính của instance, thường là `__dict__` (một dictionary). `__slots__` khai báo trước các tên thuộc tính cần dùng; Python tạo descriptor và lưu chúng ở các slot thay vì tạo `__dict__` mặc định cho mỗi instance. Điều này thường giảm bộ nhớ và có thể cải thiện truy cập, nhưng hạn chế việc thêm thuộc tính tùy ý. Muốn hỗ trợ weak reference phải khai báo thêm `__weakref__`; lớp con cũng cần lưu ý cách bố trí slot. Mức tiết kiệm thực tế tùy phiên bản Python và cách cấp phát.

`nghien_cuu.py` đo kích thước một node thường cộng `__dict__`, kích thước node có slots, và peak `tracemalloc` khi tạo 100.000 node. Kết quả của lần chạy trên máy này:

```text
Python 3.14, Windows
Node thường (gồm __dict__): 344 bytes
Node có __slots__: 48 bytes
Peak 100.000 node thường: 12.796.016 bytes
Peak 100.000 node có slots: 8.792.896 bytes
```

Đây là số đo riêng trong môi trường chạy, không phải kích thước cố định cho mọi phiên bản/kiến trúc. `tracemalloc` đo bộ nhớ Python được theo dõi; danh sách chứa các node cũng nằm trong peak của phép đo.

Nguồn đã đọc:

1. Python Language Reference, Data Model — `__slots__`: https://docs.python.org/3/reference/datamodel.html#slots
2. Python Standard Library — [`sys.getsizeof`](https://docs.python.org/3/library/sys.html#sys.getsizeof) và [`tracemalloc`](https://docs.python.org/3/library/tracemalloc.html)
