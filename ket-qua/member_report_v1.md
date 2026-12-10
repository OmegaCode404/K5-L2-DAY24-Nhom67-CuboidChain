# Báo cáo đóng góp & kết quả cải thiện Vòng 2 (v1)

> **Lưu ý tuân thủ Rubric:**
> - Đo lại **cùng định nghĩa, cùng đơn vị, cùng cơ sở so sánh** đã chốt ở `member_report_v0.md`.
> - **Tuyệt đối không xếp hạng người kiểm** (vi phạm bị trừ −5 điểm).

## 1. Thông tin chung

- **Mã nhóm:** K5-L2-DAY24-Nhom67
- **Lớp / Level:** K5-L2
- **Mốc bản nhãn v1 (đã khóa trước QC5 & Gold):** `ket-qua/snapshots/r2_L1_K2.csv` … `r2_L5_K2.csv`
- **Nguồn dữ liệu đối chiếu:** `ket-qua/schedule_r2.csv`, `ket-qua/audit_log_r2.csv`, `ket-qua/audit_report_r2.json`

---

## 2. Số liệu Vòng 2 & mức đạt mục tiêu cải thiện (7 điểm)

Công thức theo `RUBRIC.md`:
- `Tỷ lệ đạt = clamp((số_v2 − số_v1) / (mục_tiêu − số_v1), 0, 1)` *(giữ nguyên, xấu đi hoặc thiếu số liệu tính là `0`)*.
- `Điểm cải thiện nhóm = 7 × trung bình tỷ lệ đạt của tất cả thành viên`.

| Thành viên | Phần việc | Chỉ số & đơn vị | Số Vòng 1 (`v1`) | Mục tiêu (`target`) | Số Vòng 2 (`v2`) | Tỷ lệ đạt (`0.00`–`1.00`) | Ghi chú chênh lệch (`v2 - v1`) |
|---|---|---|---:|---:|---:|---:|---|
| **Vũ Minh Châu** | L1 | Cờ `checks` / 10 hộp | `1.00` | `0.20` | *(chờ `r2_L1_T.csv`)* | `0.00` | Chưa có snapshot Vòng 2 |
| **Bùi Công Đạt** | L2 | Lỗi / 10 hộp | `3.26` | `1.50` | `2.82` | `0.25` | `-0.44` (`24` lỗi / `85` hộp: `16 E2`, `8 E3`) |
| **Chu Việt Hùng** | L3 | Cờ `checks` / 10 hộp | `0.22` | `0.00` | *(chờ `r2_L3_T.csv`)* | `0.00` | Chưa có snapshot Vòng 2 |
| **Trần Quang Vinh** | L4 | Lỗi / 10 hộp | `0.99` | `0.00` | *(chờ `r2_L4_T.csv`)* | `0.00` | Chưa có snapshot Vòng 2 |
| **Phạm Công Bằng** | L5 | Cờ `checks` / 10 hộp | `0.05` | `0.00` | *(chờ `r2_L5_T.csv`)* | `0.00` | Chưa có snapshot Vòng 2 |

- **Trung bình tỷ lệ đạt hiện tại (tính trên dữ liệu đã có):** `0.0500` *(sẽ cập nhật đủ 5 người ngay khi có đủ `r2_L*_T.csv` và `audit_log_r2.csv`)*.
- **Điểm cải thiện tạm tính (`7 × trung bình`):** `0.35 / 7.00`

---

## 3. Giải thích bối cảnh số đo Vòng 2

1. **Đổi chỗ người kiểm `K1 ↔ K2` giữa Vòng 1 và Vòng 2:**
   - `L1` (Tác giả Vũ Minh Châu): Vòng 1 K1 Bùi Công Đạt, K2 Chu Việt Hùng → Vòng 2 K1 Chu Việt Hùng, K2 Bùi Công Đạt.
   - `L2` (Tác giả Bùi Công Đạt): Vòng 1 K1 Chu Việt Hùng, K2 Trần Quang Vinh → Vòng 2 K1 Trần Quang Vinh, K2 Chu Việt Hùng.
   - `L3` (Tác giả Chu Việt Hùng): Vòng 1 K1 Trần Quang Vinh, K2 Phạm Công Bằng → Vòng 2 K1 Phạm Công Bằng, K2 Trần Quang Vinh.
   - `L4` (Tác giả Trần Quang Vinh): Vòng 1 K1 Phạm Công Bằng, K2 Vũ Minh Châu → Vòng 2 K1 Vũ Minh Châu, K2 Phạm Công Bằng.
   - `L5` (Tác giả Phạm Công Bằng): Vòng 1 K1 Vũ Minh Châu, K2 Bùi Công Đạt → Vòng 2 K1 Bùi Công Đạt, K2 Vũ Minh Châu.
2. **Tác động của cổng QC (`ket-qua/checks.py`) và `guideline_v1.md`:**
   - Trên `L2` Vòng 2, `audit_log_r2.csv` ghi nhận `24` lỗi (`16 E2`, `8 E3`), toàn bộ đã được xử lý và khớp `24/24` trên kiểm tra tự động.
   - Các đề xuất `DX-01`, `DX-02`, `DX-03` trong `cr_form.csv` đang ở trạng thái `cho_duyet`, nên Vòng 2 giữ nguyên ngưỡng quy tắc v0.
3. **Biến động số lượng hộp:** `L2` Vòng 1 `r1_L2_K2` = `85` hộp, Vòng 2 `r2_L2_K2` = `85` hộp (không đổi số hộp; tổng Vòng 1 toàn nhóm `r1_K2` = `670` hộp).

---

## 4. Tự đánh giá của từng thành viên (không xếp hạng người kiểm)

| Thành viên | Việc làm tốt nhất ở Vòng 2 (kèm số liệu) | Điểm cần rút kinh nghiệm |
|---|---|---|
| **Vũ Minh Châu** | *(Cập nhật sau khi hoàn thành `r2_L1_T.csv`)* | *(Ghi ngắn gọn có số)* |
| **Bùi Công Đạt** | Hoàn thành đủ chuỗi Vòng 2 trên `L2` (`85` hộp), giảm tỷ lệ lỗi tác giả từ `3.26` xuống `2.82` lỗi / 10 hộp (`-0.44`). | Còn `16` ca `E2` và `8` ca `E3` ở lượt T; cần chạy `checks_starter.py` trước khi chuyền K1. |
| **Chu Việt Hùng** | Phụ trách script: bổ sung 3 luật, nâng tổng số luật lên 6; trên 6 snapshot T/K1 của L1, L2, L4, script khớp 9/26 lỗi audit (recall 34,6%); riêng E2 khớp 9/9. Ở L2 vòng 2, khớp 24/24 lỗi audit K1 ghi trên snapshot T. | E1 chỉ khớp 0/6 lỗi trong mẫu vòng 1 vì luật PCA không phân biệt đầu/đuôi. `R_CENTER` còn 32 cờ chưa khớp audit; cần xem BEV trước khi kết luận cờ nhầm. |
| **Trần Quang Vinh** | Kiểm K1 Vòng 2 cho `L2`, ghi nhận và xử lý đủ `24/24` lỗi `E2`/`E3` trong `audit_log_r2.csv`. | *(Bổ sung thêm số liệu sau khi hoàn thành `r2_L4_T.csv`)* |
| **Phạm Công Bằng** | Hoàn thành kiểm K1 `L4` (sửa `8/8` lỗi `E2`), làm `L5` Vòng 1 giảm từ `55` cờ xuống `1` cờ `E6`, và tổng hợp báo cáo `v0`/`v1` kèm `labkit --checkpoint round-1` đạt chuẩn. | Cần chạy thêm kiểm tra camera cho ca thưa điểm `26436` (`s01f24`) và hoàn tất Vòng 2 `L5` (`r2_L5_T.csv`). |
