# Báo cáo đóng góp & kết quả cải thiện Vòng 2 (v1)

> **Lưu ý tuân thủ Rubric:**
> - Đo lại **cùng định nghĩa, cùng đơn vị, cùng cơ sở so sánh** đã chốt ở `member_report_v0.md`.
> - **Tuyệt đối không xếp hạng người kiểm** (vi phạm bị trừ −5 điểm).

## 1. Thông tin chung

- **Mã nhóm:** Nhóm 67
- **Lớp / Level:** L2
- **Mốc bản nhãn v1 (đã khóa trước QC5 & Gold):** `ket-qua/snapshots/r2_L1_K2.csv` … `r2_L5_K2.csv`
- **Nguồn dữ liệu đối chiếu:** `ket-qua/schedule_r2.csv`, `ket-qua/audit_log_r2.csv`, `ket-qua/audit_report_r2.json`

---

## 2. Số liệu Vòng 2 & mức đạt mục tiêu cải thiện (7 điểm)

Công thức theo `RUBRIC.md`:
- `Tỷ lệ đạt = clamp((số_v2 − số_v1) / (mục_tiêu − số_v1), 0, 1)` *(giữ nguyên, xấu đi hoặc thiếu số liệu tính là `0`)*.
- `Điểm cải thiện nhóm = 7 × trung bình tỷ lệ đạt của tất cả thành viên`.

*(Chạy `python local/calc_e_reports.py score --member A:... --member B:... ...` để tự động tính bảng này.)*

| Bí danh | Phần việc | Chỉ số & đơn vị | Số Vòng 1 (`v1`) | Mục tiêu (`target`) | Số Vòng 2 (`v2`) | Tỷ lệ đạt (`0.00`–`1.00`) | Ghi chú chênh lệch (`v2 - v1`) |
|---|---|---|---:|---:|---:|---:|---|
| **A** | L1 | Lỗi / 10 hộp | `0.00` | `0.00` | `0.00` | `0.00` | `0.00` |
| **B** | L2 | Lỗi / 10 hộp | `0.00` | `0.00` | `0.00` | `0.00` | `0.00` |
| **C** | L3 | Lỗi / 10 hộp | `0.00` | `0.00` | `0.00` | `0.00` | `0.00` |
| **D** | L4 | Lỗi / 10 hộp | `0.00` | `0.00` | `0.00` | `0.00` | `0.00` |
| **E** | L5 | Lỗi / 10 hộp | `0.00` | `0.00` | `0.00` | `0.00` | `0.00` |

- **Trung bình tỷ lệ đạt của nhóm:** `0.0000`
- **Điểm cải thiện dự kiến (`7 × trung bình`):** `0.00 / 7.00`

---

## 3. Giải thích bối cảnh số đo Vòng 2

1. **Đổi chỗ người kiểm `K1 ↔ K2` giữa Vòng 1 và Vòng 2:**
   - `L1` (Tác giả `A`): Vòng 1 `K1=B, K2=C` → Vòng 2 `K1=C, K2=B`
   - `L2` (Tác giả `B`): Vòng 1 `K1=C, K2=D` → Vòng 2 `K1=D, K2=C`
   - `L3` (Tác giả `C`): Vòng 1 `K1=D, K2=E` → Vòng 2 `K1=E, K2=D`
   - `L4` (Tác giả `D`): Vòng 1 `K1=E, K2=A` → Vòng 2 `K1=A, K2=E`
   - `L5` (Tác giả `E`): Vòng 1 `K1=A, K2=B` → Vòng 2 `K1=B, K2=A`
2. **Tác động của cổng QC (`ket-qua/checks.py`) và `guideline_v1.md`:**
   - Số cờ tự động bắt được ở lượt `T` trước khi chuyền sang `K1`: `...` cờ (đã sửa `...`, giữ lại có lý do `...`).
   - Thay đổi quy tắc đã duyệt trong `cr_form.csv`: *(liệt kê mã CR áp dụng ở Vòng 2)*.
3. **Biến động số lượng hộp:** Tổng số hộp `r1_K2` = `...` hộp so với `r2_K2` = `...` hộp.

---

## 4. Tự đánh giá của từng thành viên (không xếp hạng người kiểm)

| Bí danh | Việc làm tốt nhất ở Vòng 2 (kèm số liệu) | Điểm cần rút kinh nghiệm |
|---|---|---|
| **A** | *(VD: giảm lỗi X từ ... xuống ... ca trên L1)* | *(Ghi ngắn gọn có số)* |
| **B** | *(Điền số liệu)* | *(Ghi ngắn gọn có số)* |
| **C** | *(Điền số liệu)* | *(Ghi ngắn gọn có số)* |
| **D** | *(Điền số liệu)* | *(Ghi ngắn gọn có số)* |
| **E** | *(Điền số liệu)* | *(Ghi ngắn gọn có số)* |
