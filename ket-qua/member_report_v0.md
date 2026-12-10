# Báo cáo đóng góp & mục tiêu cải thiện Vòng 1 (v0)

> **Lưu ý tuân thủ Rubric:** Mọi kết luận phải gắn với số liệu cụ thể (tử số/mẫu số hoặc đơn vị rõ ràng). **Tuyệt đối không xếp hạng người kiểm** (vi phạm bị trừ −5 điểm).

## 1. Thông tin chung

- **Mã nhóm:** Nhóm 67
- **Lớp / Level:** L2
- **Mốc bản nhãn v0:** `ket-qua/snapshots/r1_L1_K2.csv` … `r1_L5_K2.csv`
- **Nguồn dữ liệu đối chiếu:** `ket-qua/schedule.csv`, `ket-qua/audit_log_r1.csv`, `ket-qua/audit_report_r1.json`

### Bảng quy đổi bí danh ↔ Thành viên (đối chiếu `TEAM.md`)

| Bí danh | Phần việc (`T`) | Họ và tên | MSSV | Vai K1 Vòng 1 | Vai K2 Vòng 1 |
|---|---|---|---|---|---|
| **A** | L1 | *(Điền họ tên từ `TEAM.md`)* | *(MSSV)* | L5 | L4 |
| **B** | L2 | *(Điền họ tên từ `TEAM.md`)* | *(MSSV)* | L1 | L5 |
| **C** | L3 | *(Điền họ tên từ `TEAM.md`)* | *(MSSV)* | L2 | L1 |
| **D** | L4 | *(Điền họ tên từ `TEAM.md`)* | *(MSSV)* | L3 | L2 |
| **E** | L5 | *(Điền họ tên từ `TEAM.md`)* | *(MSSV)* | L4 | L3 |

---

## 2. Đóng góp Vòng 1 của 5 thành viên (`L1`–`L5`)

*(Chạy `python local/calc_e_reports.py summary --round 1 ...` và `python scripts/prelabel.py cost ...` để điền số liệu thật.)*

| Bí danh | Phần việc | Số hộp `r0` | Số hộp `r1_T` | Số hộp `r1_K2` | Xóa | Thêm | Sửa | Chi phí sửa (`0,3×xóa + 1×thêm + 0,5×sửa`) | Số dòng audit ghi nhận ở vai K1/K2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **A** | L1 | `0` | `0` | `0` | `0` | `0` | `0` | `0.0` | `0` |
| **B** | L2 | `0` | `0` | `0` | `0` | `0` | `0` | `0.0` | `0` |
| **C** | L3 | `0` | `0` | `0` | `0` | `0` | `0` | `0.0` | `0` |
| **D** | L4 | `0` | `0` | `0` | `0` | `0` | `0` | `0.0` | `0` |
| **E** | L5 | `0` | `0` | `0` | `0` | `0` | `0` | `0.0` | `0` |
| **Tổng** | **L1–L5** | `0` | `0` | `0` | `0` | `0` | `0` | `0.0` | `0` |

---

## 3. Điểm yếu có số liệu ở Vòng 1

| Bí danh | Phần việc | Tổng lỗi tác giả (`nguon_loi = T`) | Tổng hộp `r1_T` | Số lỗi / 10 hộp | Mã lỗi nổi bật (kèm số ca) |
|---|---|---:|---:|---:|---|
| **A** | L1 | `0` | `0` | `0.00` | *(VD: `E3` 2 ca, `E4` 1 ca)* |
| **B** | L2 | `0` | `0` | `0.00` | *(Điền số thật)* |
| **C** | L3 | `0` | `0` | `0.00` | *(Điền số thật)* |
| **D** | L4 | `0` | `0` | `0.00` | *(Điền số thật)* |
| **E** | L5 | `0` | `0` | `0.00` | *(Điền số thật)* |

---

## 4. Chốt chỉ số & mục tiêu cải thiện trước Vòng 2

> **Quy tắc bắt buộc (7 điểm cải thiện trong `RUBRIC.md`):**
> - Mỗi thành viên phải chốt **trước Vòng 2** một chỉ số và một mục tiêu **khác số Vòng 1**.
> - Giữ nguyên định nghĩa, đơn vị và cơ sở so sánh khi đo lại ở Vòng 2 (ví dụ: *số lỗi tác giả trên 10 hộp*).

| Bí danh | Tên chỉ số | Định nghĩa & đơn vị | Cơ sở so sánh | Số Vòng 1 (`v1`) | Mục tiêu Vòng 2 (`target`) | Hành động cụ thể sẽ thử ở Vòng 2 |
|---|---|---|---|---:|---:|---|
| **A** | Tỷ lệ lỗi tác giả | Lỗi (`nguon_loi=T`) / 10 hộp | Tập hộp `r*_L1_T` | `0.00` | `0.00` | *(VD: kiểm tra góc nhìn Side để hạ đáy trước khi lưu)* |
| **B** | Tỷ lệ lỗi tác giả | Lỗi (`nguon_loi=T`) / 10 hộp | Tập hộp `r*_L2_T` | `0.00` | `0.00` | *(Điền hành động cụ thể)* |
| **C** | Tỷ lệ lỗi tác giả | Lỗi (`nguon_loi=T`) / 10 hộp | Tập hộp `r*_L3_T` | `0.00` | `0.00` | *(Điền hành động cụ thể)* |
| **D** | Tỷ lệ lỗi tác giả | Lỗi (`nguon_loi=T`) / 10 hộp | Tập hộp `r*_L4_T` | `0.00` | `0.00` | *(Điền hành động cụ thể)* |
| **E** | Tỷ lệ lỗi tác giả | Lỗi (`nguon_loi=T`) / 10 hộp | Tập hộp `r*_L5_T` | `0.00` | `0.00` | *(Điền hành động cụ thể)* |
