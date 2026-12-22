# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Nguyễn Lê Quốc Khánh
- **Lớp:** cntt3
- **Link repository:**https://github.com/khanh23K/hackathon1_NguyenLeQuocKhanh_De08
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):**Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**https://share.gemini.google/kBbDIRkxyd9K

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [ X] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
2 passed in 0.02s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1: roi_hang("DG-101") trên hàng rỗng -> False (OK)
TH2: roi_hang("DG-101") trên hàng 1 phần tử -> True, head=None, tail=None, size=0 (OK)
TH3: roi_hang phần tử cuối rồi enqueue("DG-999") -> True, peek/to_list đúng (OK)
TH4: roi_hang("KHONG-CO") -> False, danh sách giữ nguyên (OK)

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | | |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng | Đúng| |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | Đúng| |
| TH4. Mã đơn giặt không có trong hàng |Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n)|Trong trường hợp xấu nhất (node ở cuối hàng hoặc không tồn tại), vòng lặp while phải duyệt qua toàn bộ $n$ node của hàng đợi. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)|Chỉ cần cập nhật lại con trỏ next của node đứng trước (và head/tail nếu cần) cùng biến _size trong số bước cố định. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

(Viết 1-2 câu – xoá dòng này)
Không giảm, vẫn là $O(n)$ trong trường hợp xấu nhất. Dù danh sách liên kết đôi giúp gỡ node nhanh chóng mà không cần giữ biến prev, bước tốn thời gian nhất vẫn là duyệt tuần tự từ đầu hàng để tìm node có giá trị value cần xoá.