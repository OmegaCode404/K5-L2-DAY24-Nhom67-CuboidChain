# Báo cáo đóng góp & mục tiêu cải thiện Vòng 1 (v0)

> **Lưu ý tuân thủ Rubric:** Mọi kết luận phải gắn với số liệu cụ thể (tử số/mẫu số hoặc đơn vị rõ ràng). **Tuyệt đối không xếp hạng người kiểm** (vi phạm bị trừ −5 điểm).

## 1. Thông tin chung

- **Mã nhóm:** K5-L2-DAY24-Nhom67
- **Lớp / Level:** K5-L2
- **Mốc bản nhãn v0:** `ket-qua/snapshots/r1_L1_K2.csv` … `r1_L5_K2.csv`
- **Nguồn dữ liệu đối chiếu:** `ket-qua/schedule.csv`, `ket-qua/audit_log_r1.csv`, `ket-qua/audit_report_r1.json`

### Thành viên và phân công (đối chiếu `TEAM.md`)

| Thành viên | Phần việc (`T`) | MSSV | Vai K1 Vòng 1 | Vai K2 Vòng 1 |
|---|---|---|---|---|
| **Vũ Minh Châu** | L1 | `2A202603102` | L5 | L4 |
| **Bùi Công Đạt** | L2 | `2A202603068` | L1 | L5 |
| **Chu Việt Hùng** | L3 | `2A202603203` | L2 | L1 |
| **Trần Quang Vinh** | L4 | `2A202603054` | L3 | L2 |
| **Phạm Công Bằng** | L5 | `2A202603134` | L4 | L3 |

---

## 2. Đóng góp Vòng 1 của 5 thành viên (`L1`–`L5`)

Số liệu tính tự động từ `scripts/prelabel.py cost` (`r0_L<n>.csv` → `r1_L<n>_K2.csv`) và `local/calc_e_reports.py summary --round 1`:

| Thành viên | Phần việc | Số hộp `r0` | Số hộp `r1_T` | Số hộp `r1_K2` | Xóa | Thêm | Sửa | Chi phí sửa (`0,3×xóa + 1×thêm + 0,5×sửa`) | Số dòng audit ghi nhận ở vai K1/K2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Vũ Minh Châu** | L1 | `141` | `141` | `141` | `0` | `0` | `0` | `0.0` | `0` |
| **Bùi Công Đạt** | L2 | `86` | `86` | `85` | `10` | `9` | `7` | `15.5` | `0` |
| **Chu Việt Hùng** | L3 | `181` | `180` | `180` | `1` | `0` | `57` | `28.8` | `24` |
| **Trần Quang Vinh** | L4 | `77` | `81` | `81` | `11` | `15` | `12` | `24.3` | `71` |
| **Phạm Công Bằng** | L5 | `185` | `183` | `183` | `2` | `0` | `80` | `40.6` | `8` |
| **Tổng** | **L1–L5** | `670` | `671` | `670` | `24` | `24` | `156` | `109.2` | `103` |

- **Ghi chú:**
  - **Chu Việt Hùng (`C`):** ở vai K1 của `L2` đã ghi nhận 24 dòng audit (`E1`: 5, `E2`: 1, `E5`: 9, `E6`: 9; cả 24 dòng đã sửa).
  - **Trần Quang Vinh (`D`):** ghi nhận 4 dòng ở `L2/K2` và 67 dòng tiền xử lý `nguon_loi=PL` ở `L3/K1`.
  - **Phạm Công Bằng (`E`):** ở vai K1 của `L4` đã phát hiện và sửa 8 ca `E2` (lệch đáy `0,31–0,93 m`).

---

## 3. Điểm yếu có số liệu ở Vòng 1

| Thành viên | Phần việc | Tổng lỗi tác giả (`nguon_loi = T`) | Tổng hộp `r1_T` | Số lỗi / 10 hộp | Mã lỗi nổi bật (kèm số ca) |
|---|---|---:|---:|---:|---|
| **Vũ Minh Châu** | L1 | `0` | `141` | `0.00` | Không có lỗi `nguon_loi=T` trong `audit_log_r1.csv`; giữ nguyên 141 hộp từ `r0` (`chi_phi_sua=0.0`) |
| **Bùi Công Đạt** | L2 | `28` | `86` | `3.26` | `E6` (11 ca), `E5` (10 ca), `E1` (6 ca), `E2` (1 ca) |
| **Chu Việt Hùng** | L3 | `0` | `180` | `0.00` | `0` lỗi `nguon_loi=T`; các lỗi hình học `PL` (67 ca) đã được xử lý sạch |
| **Trần Quang Vinh** | L4 | `8` | `81` | `0.99` | `E2` (8 ca: 5 `Car`, 3 `Pedestrian`, lệch đáy `0,31–0,93 m`) |
| **Phạm Công Bằng** | L5 | `0` | `183` | `0.00` | `0` lỗi `nguon_loi=T`; còn 1 ca `E6` xe xa 36,7 m (4 điểm) cần đối chiếu camera |

---

## 4. Chốt chỉ số & mục tiêu cải thiện trước Vòng 2

> **Quy tắc bắt buộc (7 điểm cải thiện trong `RUBRIC.md`):**
> - Mỗi thành viên phải chốt **trước Vòng 2** một chỉ số và một mục tiêu **khác số Vòng 1**.
> - Giữ nguyên định nghĩa, đơn vị và cơ sở so sánh khi đo lại ở Vòng 2.

| Thành viên | Tên chỉ số | Định nghĩa & đơn vị | Cơ sở so sánh | Số Vòng 1 (`v1`) | Mục tiêu Vòng 2 (`target`) | Hành động cụ thể sẽ thử ở Vòng 2 |
|---|---|---|---|---:|---:|---|
| **Vũ Minh Châu** | Tỷ lệ cờ tự động trên `r*_L1_T` | Số cờ `checks.py` / 10 hộp | Tập hộp `r*_L1_T` (141 hộp) | `1.00` | `0.20` | Chạy cổng QC `checks.py` kiểm tra đáy `E2` và kích thước `E3` trước khi lưu `r2_L1_T.csv` |
| **Bùi Công Đạt** | Tỷ lệ lỗi tác giả | Lỗi (`nguon_loi=T`) / 10 hộp | Tập hộp `r*_L2_T` (85–86 hộp) | `3.26` | `1.50` | Rà kỹ `E6` hộp ma và `E5` thiếu vật ở vùng 30–50 m kết hợp camera trước khi chuyền K1 |
| **Chu Việt Hùng** | Tỷ lệ cờ `E6` còn lại trên `r*_L3_T` | Số cờ `checks_starter` / 10 hộp | Tập hộp `r*_L3_T` (180 hộp) | `0.22` | `0.00` | Đối chiếu 4 hộp `E6` thưa điểm ở `s01f16–s01f17` bằng camera để giữ hoặc xóa dứt điểm |
| **Trần Quang Vinh** | Tỷ lệ lỗi tác giả | Lỗi (`nguon_loi=T`) / 10 hộp | Tập hộp `r*_L4_T` (81 hộp) | `0.99` | `0.00` | Kiểm tra góc nhìn Side căn đáy `z - h/2` chạm mặt đường LiDAR (sai số `≤ 0,20 m`) cho 100% hộp |
| **Phạm Công Bằng** | Tỷ lệ cờ `checks_starter` trên `r*_L5_T` | Số cờ `checks_starter` / 10 hộp | Tập hộp `r*_L5_T` (183 hộp) | `0.05` | `0.00` | Kiểm camera xác nhận ca `26436` (`s01f24`, 4 điểm) và rà hướng đầu `> 90°` trên cả 6 frame |
