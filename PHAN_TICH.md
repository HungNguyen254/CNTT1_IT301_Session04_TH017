# Phân tích và thiết kế: sinh mã quà tặng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `clean_chars` | `chars` là chuỗi bất kỳ (hoặc list ký tự) mà nhân viên gõ, ví dụ `" b a 1 a "` | list ký tự in hoa, không trùng, không khoảng trắng, xếp tăng dần, ví dụ `["1", "A", "B"]` | `""` → `[]` (bẫy 1: ký tự bẩn và lặp bị bỏ, chỉ giữ một lần) |
| `count_codes` | `chars` là bộ ký tự (chưa làm sạch), `length` là số nguyên ≥ 0 | số nguyên: số mã dài `length` thỏa quy tắc hai ký tự cạnh nhau không trùng | `length` 0 → 1 (chuỗi rỗng, bẫy 2); `"7"` độ dài 3 → 0 (bẫy 3); cấu hình lớn vẫn trả về đúng số (bẫy 4) |
| `generate_codes` | như `count_codes` | list mọi mã dạng chuỗi, xếp tăng dần theo thứ tự từ điển | `length` 0 → `[""]` (bẫy 2); `"7"` độ dài 3 → `[]` (bẫy 3); không dùng cho cấu hình lớn vì bộ nhớ (bẫy 4) |
| `codes_message` | như trên | chuỗi thông báo cho bộ phận khuyến mãi | độ dài ≤ 0 hoặc bộ ký tự rỗng → "Cấu hình mã không hợp lệ." (bẫy 2); `"7"` độ dài 3 → "Không sinh được mã nào với cấu hình này." (bẫy 3); `"0123456789"` độ dài 12 → thông báo vượt giới hạn, chỉ đếm không sinh (bẫy 4) |

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

| Hàm | Cơ sở | Phần ghép | Tiến về cơ sở | Độ sâu lớn nhất |
|---|---|---|---|---|
| `count_codes` | `length` 0 → 1; `length` 1 → số ký tự | số mã dài L = số mã dài L-1 × (n - 1) với n = len(chars) | mỗi lần gọi giảm `length` đi 1 | L (với bài này L ≤ 12, rất an toàn) |
| `generate_codes` | `length` 0 → `[""]`; `length` 1 → list ký tự | mỗi mã nhỏ hơn nối thêm ký tự đứng trước nó (không trùng ký tự cuối) | mỗi lần gọi giảm `length` đi 1 | L |
| `codes_message` | cấu hình không hợp lệ → trả chuỗi lỗi | gọi `count_codes` rồi rẽ nhánh theo kết quả | luôn dừng vì `count_codes` dừng | 1 + L (một tầng của chính nó cộng call stack của `count_codes`) |
| `clean_chars` | — | — | — | — (viết bằng vòng lặp) |

Hàm viết bằng vòng lặp: `clean_chars`. Lý do: nó duyệt qua từng ký tự của chuỗi (duyệt danh sách), không có cấu trúc tự đệ quy như "độ dài giảm dần"; một vòng `for` với điều kiện `if` là tự nhiên, dễ đọc hơn và không tốn call stack. Đệ quy ở đây chỉ gây khó hiểu.

## 3. Công thức đệ quy cho số mã; liệt kê tay độ dài 2

Gọi n là số ký tự của bộ ký tự (đã làm sạch). Số mã dài L:

- L = 0: đúng 1 mã là chuỗi rỗng → `count(L) = 1`.
- L = 1: mỗi ký tự là một mã → `count(1) = n`.
- L ≥ 2: mỗi mã dài L-1 đều nối thêm được `n - 1` ký tự mới (mọi ký tự trừ ký tự đang đứng cuối) → `count(L) = count(L-1) × (n - 1)`.

Kiểm tra tay với `"AB12"` (n = 4), độ dài 2 — liệt kê theo từng ký tự đầu:

- đầu `1`: 12, 1A, 1B (3 mã)
- đầu `2`: 21, 2A, 2B (3 mã)
- đầu `A`: A1, A2, AB (3 mã)
- đầu `B`: B1, B2, BA (3 mã)

Tổng 12 mã. Công thức: `count(2) = count(1) × (4 - 1) = 4 × 3 = 12`. Khớp.
Độ dài 3: `count(3) = 12 × 3 = 36` — khớp với kết quả chạy thử của README.

## 4. Quá trình generate_codes("AB1", 2); vì sao thứ tự tăng dần

Lời gọi `generate_codes("AB1", 2)` trước tiên gọi `generate_codes("AB1", 1)` (mã dài 1):

```
generate_codes("AB1", 2)
├── gọi generate_codes("AB1", 1)
│   └── trường hợp cơ sở length == 1 → ["A", "B", "1"]  (bộ ký tự đã xếp tăng dần)
├── nối ký tự "A" vào trước (A khác ký tự cuối, mã nhỏ hơn là 1 ký tự nên luôn được):
│   ├── "A" + "A"  → bị chặn (hai ký tự cạnh nhau trùng)
│   ├── "A" + "B"  → "AB"
│   └── "A" + "1"  → "A1"
├── nối ký tự "B":
│   ├── "B" + "A"  → "BA"
│   ├── "B" + "B"  → bị chặn
│   └── "B" + "1"  → "B1"
└── nối ký tự "1":
    ├── "1" + "A"  → "1A"
    ├── "1" + "B"  → "1B"
    └── "1" + "1"  → bị chặn
Kết quả: ["AB", "A1", "BA", "B1", "1A", "1B"] → sort → ["1A", "1B", "AB", "A1", "B1", "BA"]
```

Vì sao thứ tự kết quả tăng dần: nếu **bộ ký tự đã xếp tăng dần** và ta **nối ký tự mới vào trước** mỗi mã nhỏ hơn, thì các nhóm kết quả theo ký tự đầu đã theo đúng thứ tự bộ ký tự; trong mỗi nhóm, phần đuôi lại tự tăng dần theo cùng lập luận (đệ quy). Vì thế chỉ cần `sort()` nhẹ ở cuối (để xếp số trước chữ như thứ tự từ điển) là list hoàn toàn tăng dần.

## 5. Độ phức tạp

Gọi n = số ký tự của bộ ký tự (đã làm sạch), L = độ dài mã.

| Hàm | Thời gian | Bộ nhớ |
|---|---|---|
| `count_codes` | O(L) — mỗi tầng chỉ nhân với `(n-1)` tính sẵn | O(L) — call stack đệ quy |
| `generate_codes` | O(L × S) với S là số mã sinh ra; thời gian ~ số ký tự viết ra | O(S × L) — lưu toàn bộ list mã trong bộ nhớ |

Vì sao đếm trước khi sinh: số mã tăng theo lũy thừa `(n - 1)^(L-1)`. Với `"0123456789"` độ dài 12 là hơn 313 tỷ mã; nếu sinh trước rồi mới đếm thì bộ nhớ máy chủ đầy trước khi kịp trả kết quả. Đếm trước chỉ tốn O(L) thời gian và bộ nhớ, nên `codes_message` luôn gọi `count_codes` trước để quyết định sinh hay từ chối (bẫy 4).

## Nghiên cứu mở rộng

itertools.product: tôi đọc tài liệu chuẩn của Python (https://docs.python.org/3/library/itertools.html#itertools.product). `itertools.product` sinh ra **tích Descartes** của các tập đầu vào: mọi bộ (tuple) lấy một phần tử từ mỗi tập, theo thứ tự như đồng hồ vòng số — phần tử cuối đổi nhanh nhất. Thay vì trả về cả list (sẽ rất nặng với đầu vào lớn), nó là một **iterator**: trả về từng bộ một, chỉ sinh ra khi được yêu cầu, nên tiết kiệm bộ nhớ và có thể dừng sớm.

Đo bằng `timeit` với bộ `"0123456789"`:

| Độ dài | Số mã | Giống nhau? | generate_codes (giây) | product + lọc (giây) | Số bộ product xét |
|---|---|---|---|---|---|
| 3 | 810 | Có | 0.0002 | 0.0082 | 1000 |
| 4 | 7290 | Có | 0.0021 | 0.0110 | 10000 |
| 5 | 65610 | Có | 0.0229 | 0.0657 | 100000 |