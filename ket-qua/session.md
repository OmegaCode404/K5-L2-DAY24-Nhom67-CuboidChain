# Session · Day 24

## Thông tin buổi làm

- Mã nhóm: K5-L2-DAY24-Nhom67
- Lớp: K5-L2
- Thành viên theo thứ tự chia lịch: Vũ Minh Châu, Bùi Công Đạt, Chu Việt Hùng, Trần Quang Vinh, Phạm Công Bằng.
- Data-VF: `data/Data-VF/`
- CVAT local dự kiến: `http://localhost:8080` (phiên bản server/SDK và kiểm tra kết nối chưa ghi nhận).
- Nguồn danh sách frame hiện tại là yêu cầu nhóm, chưa có xác nhận Coach thay cho danh sách frame Coach cấp.

## Danh sách frame

- Chọn 30 ảnh đầu trong `sequence_01/cameras/cam09/` theo timestamp tăng dần: `s01f00`–`s01f29`.
- 30 timestamp camera đầu khớp thứ tự với 30 file LiDAR đầu trong `sequence_01/lidar/`.
- Tổng 30 frame, chia 6 frame cho mỗi phần việc L1–L5.
- SHA256 theo chuẩn `scripts/session.py` (nối frame bằng LF, thêm LF cuối): `d7b67582bf1ab8288d49578fcbc84f7c06250493098bedf1cd51b2627cde1022`.
- Danh sách nguồn: `local/frames.txt` (dữ liệu cục bộ; không commit Data-VF).

## Lịch chuyền

Lịch tạo bằng `scripts/session.py` theo thứ tự thành viên ở trên. Vòng 2 giữ tác giả và đổi vị trí K1/K2.

| Phần việc | Frame | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- | --- |
| L1 | s01f00–s01f05 | Vũ Minh Châu | Bùi Công Đạt | Chu Việt Hùng | Chu Việt Hùng | Bùi Công Đạt |
| L2 | s01f06–s01f11 | Bùi Công Đạt | Chu Việt Hùng | Trần Quang Vinh | Trần Quang Vinh | Chu Việt Hùng |
| L3 | s01f12–s01f17 | Chu Việt Hùng | Trần Quang Vinh | Phạm Công Bằng | Phạm Công Bằng | Trần Quang Vinh |
| L4 | s01f18–s01f23 | Trần Quang Vinh | Phạm Công Bằng | Vũ Minh Châu | Vũ Minh Châu | Phạm Công Bằng |
| L5 | s01f24–s01f29 | Phạm Công Bằng | Vũ Minh Châu | Bùi Công Đạt | Bùi Công Đạt | Vũ Minh Châu |

- Lịch vòng 1: `ket-qua/schedule.csv`
- Lịch vòng 2: `ket-qua/schedule_r2.csv`

## Hồ sơ và trạng thái snapshot

- Guideline v0: `ket-qua/guideline_v0.md` đã có bản nháp.
- Snapshot L1 vòng 1: `r1_L1_T.csv`, `r1_L1_K1.csv`, `r1_L1_K2.csv` đã xuất; mỗi file có 141 cuboid trên 6 frame (`s01f00`–`s01f05`).
- Snapshot hiện có khác: `r0_L2.csv`, `r0_L5.csv`, `r1_L2_T.csv`, `r1_L5_T.csv`.
- ID task CVAT và phiên bản server/SDK: chưa ghi nhận.
- Snapshot còn thiếu so với hồ sơ cuối buổi: r0 cho L1/L3/L4; snapshot cần thiết cho các lượt T/K1/K2 còn lại.

## Ghi chú

- Cập nhật ID task và phiên bản CVAT/SDK khi có thông tin. Xác nhận với Coach việc dùng danh sách frame hiện tại trước khi tiếp tục chuyền nhãn.
- Không commit BIN/PCD, ảnh camera, ảnh BEV hoặc thông tin đăng nhập CVAT.
