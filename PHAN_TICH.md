# Phân tích và thiết kế: lọc lượt bấm lặp khi đặt phòng

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `first_repeat_brute` | `records: list[tuple]`, `k: int` | `tuple[int, int]` `(i, j)` đầu tiên có cùng khóa và `0 < j - i <= k`, hoặc `None` | `k < 0`: `ValueError("k không được âm")`; `k == 0` hoặc `records` rỗng: `None`. |
| `first_repeat` | `records: list[tuple]`, `k: int` | `tuple[int, int]` `(prev_index, j)` đầu tiên tìm được trong 1 lượt, hoặc `None` | `k < 0`: `ValueError("k không được âm")`; `k == 0` hoặc `records` rỗng: `None`. |
| `repeats_within` | `records: list[tuple]`, `k: int` | `list[int]` các vị trí `j` tăng dần bị coi là bấm lặp | `k < 0`: `ValueError("k không được âm")`; `k == 0` hoặc `records` rỗng: `[]`. |
| `clean` | `records: list[tuple]`, `k: int` | `list[tuple]` mới giữ nguyên các bản ghi không lặp, không sửa `records` | `k < 0`: `ValueError("k không được âm")`; `records` rỗng: `[]`; giữ nguyên list gốc (Bẫy 4). |

## 2. Giải pháp 1: vét cạn (các bước, chạy tay k = 2)

- **Ý tưởng**: Với từng bản ghi `j`, dò ngược tối đa `k` bản ghi đứng trước (`i` từ `j - 1` về `max(0, j - k)`) để tìm khóa trùng gần nhất.
- **Các bước**:
  - B1: Kiểm tra `k < 0` -> báo `ValueError("k không được âm")`; nếu `k == 0` hoặc `records` rỗng -> trả `None`.
  - B2: Chuẩn hóa khóa cho các bản ghi.
  - B3: Duyệt `j` từ `0` đến `n - 1`, dò ngược `i` từ `j - 1` xuống `max(0, j - k)`.
  - B4: Gặp `keys[i] == keys[j]` đầu tiên thì trả `(i, j)`. Hết vòng trả `None`.
- **Chạy tay trên 9 bản ghi với `k = 2`**:
  - `j = 0..1`: chưa có bản ghi trước.
  - `j = 2` (`KH07, P204, 12/03`): dò `i = 1, 0` -> khớp `i = 0` (`2 - 0 = 2 <= 2`) -> trả `(0, 2)`.

## 3. Giải pháp 2: từ điển khóa → vị trí gần nhất (các bước, chạy tay k = 2)

- **Ý tưởng**: Duyệt một lượt từ trái sang phải, dùng `last_seen[key]` lưu chỉ số xuất hiện gần nhất của khóa.
- **Các bước**:
  - B1: Kiểm tra `k < 0` -> báo `ValueError("k không được âm")`; nếu `k == 0` hoặc `records` rỗng -> trả `[]` / `None`.
  - B2: Khởi tạo `last_seen = {}`.
  - B3: Với mỗi `(j, record)`, tính `key = key_of(record)`. Nếu `key in last_seen` và `j - last_seen[key] <= k`, ghi nhận `j` là bấm lặp.
  - B4: Cập nhật `last_seen[key] = j` cho mọi bản ghi.

| j | Khóa | last_seen[khóa] trước khi xét | j - vị trí | Bấm lặp? |
|---|---|---|---|---|
| 0 | `(KH07, P204, 12/03)` | `None` | - | Không |
| 1 | `(KH11, P101, 12/03)` | `None` | - | Không |
| 2 | `(KH07, P204, 12/03)` | `0` | `2` | Có (lặp với 0) |
| 3 | `(KH20, P305, 13/03)` | `None` | - | Không |
| 4 | `(KH11, P101, 12/03)` | `1` | `3` | Không |
| 5 | `(KH07, P204, 14/03)` | `None` | - | Không |
| 6 | `(KH20, P305, 13/03)` | `3` | `3` | Không |
| 7 | `(KH07, P204, 12/03)` | `2` | `5` | Không |
| 8 | `(KH07, P204, 12/03)` | `7` | `1` | Có (lặp với 7) |

## 4. Phần việc lặp thừa; vì sao luôn cập nhật vị trí

- **Việc lặp thừa của vét cạn**: Với mỗi `j`, vét cạn phải quét lại nhiều bản ghi trong cửa sổ `[j - k, j - 1]` dù các khóa đó đã được biết vị trí gần nhất từ trước. Thông tin cần ghi nhớ chỉ là `last_seen[key]`.
- **Vì sao luôn cập nhật `last_seen[key] = j` kể cả khi bị coi là bấm lặp**: Nếu không cập nhật, các lần bấm lặp liên tiếp (ví dụ 4 lần liên tiếp với `k = 1`) sẽ so với lần đầu tiên từ rất xa và bị bỏ sót; đồng thời đảm bảo `last_seen` luôn giữ vị trí gần nhất đúng cho mọi truy vấn sau.

## 5. Bảng so sánh

| Tiêu chí | Vét cạn | Từ điển |
|---|---|---|
| Thời gian | $O(n \cdot k)$ | $O(n)$ trung bình |
| Bộ nhớ phụ | $O(n)$ (nếu lưu danh sách khóa) | $O(n)$ (bảng băm `last_seen`) |
| Dễ đọc | Rất cao | Cao |
| Dễ kiểm thử | Làm mốc đối chiếu (oracle) | Dễ kiểm thử qua `test_doi_chieu_vet_can_tren_400_bo_nho` |
| Phù hợp 200.000 bản ghi | Không | Rất phù hợp |

- **Ước lượng vét cạn với $n = 200.000, k = 150.000$**: Khoảng $\approx 200.000 \times 150.000 = 3 \times 10^{10}$ phép so sánh (trường hợp xấu nhất), vượt xa giới hạn 2 giây.
- **Lựa chọn và lý do**: Dùng **từ điển khóa → vị trí gần nhất** cho bản chạy thật (`repeats_within`, `first_repeat`, `clean`, `repeat_line`); giữ `first_repeat_brute` làm hàm đối chiếu trong kiểm thử.

## 6. Bộ dữ liệu thử

| Đầu vào | Mong đợi | Vét cạn | Từ điển |
|---|---|---|---|
| `records` mẫu, `k = 2` (Bẫy 1) | `first_repeat` = `(0, 2)`, lặp dòng `3, 9` | `(0, 2)` | `(0, 2)` / `[2, 8]` |
| `[("KH07","P204","12/03"), ("KH07","P204","14/03")]`, `k = 5` (Bẫy 2) | Không lặp (`[]` / `None`) | `None` | `None` / `[]` |
| `records` mẫu, `k = -1` (Bẫy 3) | `ValueError("k không được âm")` | `ValueError` | `ValueError` |
| `[]`, `k = 3` (Bẫy 3) | `[]` / `None` | `None` | `None` / `[]` |
| `clean(records, 3)` (Bẫy 4) | Giữ 5 bản ghi, `records` không đổi | - | Khớp (5 bản ghi, gốc giữ nguyên) |
| 200.000 bản ghi, `k = 150.000` (Bẫy 5) | 50.000 lặp, chạy <= 2s | Quá giờ | Đạt (<= 2s) |
