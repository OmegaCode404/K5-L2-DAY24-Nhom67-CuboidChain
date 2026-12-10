# Quyết định nghiệm thu QC 5 · K5-L2-DAY24-Nhom67

## 1. Thông tin lô đã khóa (v1)

- **Mã lô và nhóm:** `DAY24-NHOM67` · `K5-L2`
- **Nguồn manifest:** `ket-qua/schedule_r2.csv` (`30` frame: `s01f00`–`s01f29`)
- **Bộ snapshot v1 đã khóa:** `ket-qua/snapshots/r2_L1_K2.csv` … `r2_L5_K2.csv` (`670` cuboid)
- **Phiên bản guideline:** `guideline_v1.md`
- **Người phụ trách QC 5:** Trần Quang Vinh (`D`)
- **Đối chiếu phiên bản & phạm vi:** Đã đối chiếu (`≤ 50 m`)

## 2. Tổng hợp số liệu từ `qc5.csv` và `qc5-frames.csv`

| Hạng mục | Giá trị | Yêu cầu QC5 |
|---|---:|---|
| Số cuboid duy nhất đã kiểm (`qc5.csv`) | `65` | `≥ 60` |
| Số cuboid ở phần việc ít mẫu nhất (`L1`–`L5`) | `13` | `≥ 10` |
| Số cuboid trong frame bẫy | `61` | `≥ 6` |
| Phủ lớp `Truck`/`Bus` và dải `30–50 m` | `Đủ` | Bắt buộc nếu có |
| Lỗi nặng (`muc=nang`) | `0` | `0` |
| Lỗi chính (`muc=chinh`) | `0` (`0.00%`) | `≤ 5%` |
| Lỗi nhẹ / Chờ phân xử | `0` / `0` | `0` chờ phân xử |
| Số frame đã quét E5 (`qc5-frames.csv`) | `5` (`L1`–`L5`, mỗi phần 1 frame) | `≥ 1` frame/phần |
| Phát hiện E5 nặng (`≤ 30 m`) / chính (`30–50 m`) | `0` / `0` | `0` E5 nặng |

## 3. Quyết định cuối cùng cho lô

- **Quyết định:** **Release**
- **Căn cứ theo luật `docs/qc5.html`:** Đủ hạn ngạch mẫu (≥60 cuboid, ≥10/phần việc, ≥6 frame bẫy), không có lỗi nặng, lỗi chính ≤5% và không phát hiện E5 khi quét frame.
