# Báo cáo đối chiếu Gold · Day 24 (CuboidChain)

> **Xác nhận tuân thủ:** Không lưu, không copy và không commit dữ liệu Gold gốc của Coach vào fork Public này. Báo cáo này chỉ ghi lại bảng số liệu Coach công bố trên lớp và phần đối chiếu từ bộ snapshot v1 đã khóa của nhóm.

## 1. Thông tin khóa bản v1 & phiên đối chiếu

- **Mã nhóm:** Nhóm 67 (`L2`)
- **Bộ snapshot v1 đã khóa trước QC5:**
  - `ket-qua/snapshots/r2_L1_K2.csv`
  - `ket-qua/snapshots/r2_L2_K2.csv`
  - `ket-qua/snapshots/r2_L3_K2.csv`
  - `ket-qua/snapshots/r2_L4_K2.csv`
  - `ket-qua/snapshots/r2_L5_K2.csv`
- **Commit hash khóa v1 trước QC5:** `*(Điền hash commit)*`
- **Thời điểm Coach công bố Gold:** `*(dd/mm/yyyy HH:MM)*`

---

## 2. Kết quả F1 theo lớp (tổng tối đa 15 điểm)

> Quy tắc `RUBRIC.md`: F1 ghép cặp đúng lớp có `BEV-IoU ≥ 0,50` (các cặp `0,50 ≤ BEV-IoU < 0,70` vẫn tính F1 và ghi riêng là lỗi `E7`). Trung bình theo số hộp Gold từng lớp; tăng tuyến tính từ `0` điểm tại `F1 ≤ 0,50` đến `15` điểm tại `F1 ≥ 0,85`.

| Lớp đối tượng | Số hộp Gold | Số hộp nhóm (v1) | TP (`BEV-IoU ≥ 0,50`) | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Car` | `0` | `0` | `0` | `0` | `0` | `0.000` | `0.000` | `0.000` |
| `Pedestrian` | `0` | `0` | `0` | `0` | `0` | `0.000` | `0.000` | `0.000` |
| `Cyclist` | `0` | `0` | `0` | `0` | `0` | `0.000` | `0.000` | `0.000` |
| *(Lớp khác nếu có)* | `0` | `0` | `0` | `0` | `0` | `0.000` | `0.000` | `0.000` |
| **Tổng / Trung bình theo số hộp Gold** | `0` | `0` | `0` | `0` | `0` | — | — | **`0.000`** |

- **Điểm F1 ước tính theo thang Rubric:** `0.00 / 15.00`

---

## 3. Chỉ số hướng đầu & hình học (tổng tối đa 8 điểm)

| Hạng mục | Kết quả đo | Ngưỡng đạt tối đa (Rubric) | Điểm ước tính | Ghi chú |
|---|---:|---|---:|---|
| **Số ca ngược đầu (`> 90°`)** | `0` ca | `0` ca → 4đ · `1` ca → 3đ · `2` ca → 1đ · `≥3` ca → 0đ | `0 / 4` | *(Liệt kê frame/box nếu có)* |
| **Sai số đáy trung bình (m)** | `0.000` m | `≤ 0,20 m` (kết hợp kích thước tối đa 4đ) | `0 / 4` | *(Đạt / Chưa đạt)* |
| **Sai số kích thước trung bình (%)** | `0.0` % | `≤ 15%` (lấy sai số tương đối lớn nhất trong L/W/H mỗi cặp) | *(chung mục trên)* | *(Đạt / Chưa đạt)* |
| **Số ca lỗi E7 (`0,50 ≤ BEV-IoU < 0,70`)** | `0` ca | Theo dõi riêng | — | *(Tỷ lệ trên tổng TP)* |

---

## 4. So sánh quyết định QC5 nội bộ với kết quả Gold

- **Quyết định QC5 của nhóm (trong `decision.md` / `qc5.pdf`):** *(Release / Hold / Rework)*
- **Các điểm khớp với Gold:** *(Ghi cụ thể số liệu: VD tỷ lệ lỗi phát hiện trong mẫu QC5 so với FP/FN thực tế trên Gold)*
- **Các điểm lệch so với Gold (bài học rút ra):** *(Ghi cụ thể số ca bỏ sót hoặc lỗi kích thước/đáy lệch)*
