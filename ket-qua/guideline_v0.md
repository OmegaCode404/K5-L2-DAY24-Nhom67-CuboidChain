# Guideline v0 · K5-L2-DAY24-Nhom67

**Phạm vi:** cuboid **Shape** theo từng frame, trong bán kính ngang 50 m tính từ tâm hộp. Đơn vị mét; ghi tâm `(x,y,z)`, kích thước `(l,w,h)`, yaw và `occluded`. Chỉ dùng 5 lớp: `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`. Kiểm Top, Side, Front và ảnh camera; bao phần vật suy luận được, không bao dư. Bản v0 áp dụng sau khi nhóm thống nhất; mọi thay đổi tiếp theo đi qua `cr_form.csv`.

## Quy tắc gán nhãn

1. **[R-N67-01] Vật bị che / thưa điểm.** Bật `occluded=1` khi một vật khác che một phần vật đang gán; nếu không bị che thì `0`. Ít hơn 5 điểm LiDAR trong hộp là tín hiệu phải kiểm lại, không tự động xóa hộp. Giữ/gán vật thưa khi có khoảng 15–20% thể tích nhìn thấy hoặc ảnh camera nhận diện rõ; nếu không đủ bằng chứng, ghi `LOW_VISIBILITY` kèm frame và chuyển phân xử.
2. **[R-N67-02] Hướng đầu.** Căn trục `+X` theo hướng di chuyển; vật đứng yên thì theo đầu xe, xác nhận bằng camera. Sai số yaw ≤30° đạt; >30° đến 90° ghi `E1` mức chính; >90° ghi `E1` mức nặng (ngược đầu).
3. **[R-N67-03] Đáy hộp.** Tính đáy `z_bottom = z - h/2` và so với mặt đường cục bộ ở Side/LiDAR. Chênh lệch tuyệt đối ≤0,30 m đạt; >0,30 m hoặc hộp chìm/lơ lửng rõ ghi `E2` và chỉnh cả hộp theo phương đứng, không kéo riêng cạnh đáy.
4. **[R-N67-04] Car/Truck.** Bán tải, xe chở hàng, van chở hàng và xe công trình gán `Truck`; sedan, hatchback, SUV, minivan và van chở người gán `Car`. Rơ-moóc gán `Truck` bằng cuboid riêng. Nếu ảnh/cụm điểm không đủ phân biệt loại van, ghi `UNCERTAIN_CLASS`, nêu bằng chứng và hỏi Coach; không đoán.
5. **[R-N67-05] Kích thước và tâm.** Chỉnh sát vật trên cả ba view; mục tiêu sai số theo Day 13 là ±5% cho `Car/Truck/Bus`, ±10% cho `Pedestrian/Cyclist`, theo kích thước đúng. So với đúng loại vật trong Bảng 4.3; chiều lệch >15% so với vật hoặc kích thước ngoài khoảng tham chiếu phù hợp cần kiểm lại và ghi `E3`. Nếu tâm lệch rõ khỏi cụm điểm (thường >0,30 m), ghi `E7`.

## Mã lỗi và mức mặc định

| Mã | Lỗi | Mức |
| --- | --- | --- |
| E1 | Sai hướng; >90° là ngược đầu | Chính / nặng nếu >90° |
| E2 | Đáy sai >0,30 m | Chính |
| E3 | Sai kích thước | Chính |
| E4 | Sai lớp; Pedestrian ↔ Cyclist là nặng | Chính / nặng |
| E5 | Thiếu vật đủ bằng chứng trong 50 m | Nặng ≤30 m; chính 30–50 m |
| E6 | Hộp ma, không khớp vật thật | Chính |
| E7 | Tâm lệch; ghi số đo nếu >0,30 m | Chính |
| E8 | Thuộc tính `occluded` sai | Nhẹ |

**Audit:** mỗi lỗi ghi frame, ID hộp (hoặc vị trí nếu E5), lớp, mã lỗi, mức, đã sửa hay chưa, nguồn phát hiện và bằng chứng đo/quan sát được. Ca mơ hồ phải ghi dấu hiệu cụ thể và chuyển phân xử; không tự thêm mã lỗi hoặc đổi quy tắc ngoài quy trình.
