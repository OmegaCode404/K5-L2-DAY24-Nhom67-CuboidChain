# Quyết định lô QC 5

**Quyết định: Rework** · Đã xác minh lỗi nặng trong phạm vi.

## Lô đã khóa

| Mục | Giá trị |
| --- | --- |
| Mã lô và nhóm | DAY24-NHOM67 |
| Bộ snapshot v1 | `r2_L<n>_K2.csv` · commit chua-commit (dua tren b4d7ece + ban sua cua D) |
| Phiên bản guideline | ket-qua/guideline_v1.md |
| Seed bốc mẫu | 6704 |
| Frame bẫy | s01f10, s01f15 |
| Người ký và thời điểm | D · Trần Quang Vinh |

## Mẫu cuboid

| Chỉ số | Số |
| --- | ---: |
| Cuboid duy nhất đã kiểm | 62 |
| Lỗi nặng | 0 |
| Lỗi chính | 10 (16.13%; Wilson 95%: 9.0–27.2%) |
| Lỗi nhẹ | 0 |
| Chờ phân xử | 0 |
| Trong frame bẫy | 6 |

Phân bổ theo phần việc: L1 12, L2 13, L3 13, L4 12, L5 12.

## Quét frame

| Chỉ số | Số |
| --- | ---: |
| Frame trong danh sách / đã quét | 7 / 7 |
| Frame có E5 xác minh | 1/7 |
| E5 nặng (≤30 m) | 2 |
| E5 chính (>30–50 m) | 0 |
| Chờ phân xử | 1 |

Frame đã quét: s01f05, s01f10, s01f11, s01f15, s01f17, s01f22, s01f27.

## Căn cứ theo luật quyết định

Áp các bước của Phiếu QC 5 theo thứ tự; dừng ở bước: Đã xác minh lỗi nặng trong phạm vi.

## Việc tiếp theo

- **L5 (tác giả Phạm Công Bằng):** xóa 8 hộp ma trong mẫu (26462, 26519, 26523, 26544, 26550, 26570, 26581, 26592: cột, thân cây, thùng xe tải, bãi xe đạp công cộng); rà toàn bộ Cyclist/Car nằm trên bãi xe đạp ở f24–f29 (gồm 26524, 26526 ở f27); xóa 6 hộp Car trùng xe ego (26437, 26465, 26492, 26520, 26548, 26571); thêm 2 Pedestrian ở f27 (x −9,3 y −11,3, F02/F03) và kiểm hai người này ở f26, f28.
- **L1 (tác giả Vũ Minh Châu):** xóa 6 hộp Car trùng xe ego ở f00–f05 (22493, 22651, 22666, 22686, 22712, 22720).
- **L3 (K2 vòng 2 Trần Quang Vinh):** xóa p27 ở f15 (vết hàng cây); rà lại các hộp Car ở x > 22 m sau hàng cây (f12–f17) bằng camera trước khi kiểm lại.
- **L4 · F01 (f22, người sau hàng cây, 33 m, dưới 5 điểm):** chuyển A/B phân xử theo DX-01; nếu đủ bằng chứng thì D thêm hộp trên CVAT task 30.
- **Kiểm lại:** sau khi các phần trên sửa xong và khóa lại `r2_L*_K2.csv`, D bốc mẫu mới (seed khác) và quét lại 7 frame, gồm f27.

## Ghi chú của người phụ trách QC 5

- Frame bẫy s01f10, s01f15 là lựa chọn tạm của D (hai frame khó nhất: thiếu xe buýt, nhiều hộp ma, người ở trạm chờ) vì nhóm chưa có danh sách của coach. Có danh sách thật thì chạy lại `qc5_tool.py sample --trap <frame>`.
- Trong lúc chuẩn bị QC 5, D đã hoàn tất lượt kiểm của chính mình trước khi khóa v1: K1 L3 vòng 1, K1 L2 và K2 L3 vòng 2, tác giả L4 vòng 2. Các sửa đó (xe buýt thiếu ở f10–f17, người ở trạm chờ f09–f11 và f14–f15, 82 hộp ma ở L3, xe buýt ngược đầu ở L4) đã ghi trong `audit_log_r1.csv` / `audit_log_r2.csv`, nên không tính là phát hiện của QC 5.
- Chưa dùng `--nhat-ky-sach`: cần B xác nhận hai nhật ký audit không còn ca chờ phân xử.
