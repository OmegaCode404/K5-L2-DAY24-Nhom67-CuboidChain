# Báo cáo kiểm lỗi tự động · Day 24

## Luật trong `checks.py`

Ba luật mẫu và ba luật bổ sung đang hoạt động. Mọi cờ yêu cầu kiểm tra bằng mắt; script không tự xóa hoặc sửa cuboid.

| Rule ID | Luật trong code | Mã lỗi | Điều kiện gắn cờ |
| --- | --- | --- | --- |
| `R_DAY` | đáy | E2 | Đáy hộp lệch mặt đường LiDAR >0,30 m, khi ước lượng mặt đường đủ điểm. |
| `R_SIZE` | kích thước | E3 | Một chiều dài/rộng/cao ngoài dải kích thước lớp đã nới ±15% từ khoảng tham chiếu trong starter. |
| `R_PTS` | số điểm | E6 | Có <5 điểm LiDAR trong cuboid; đây là tín hiệu xem lại, không tự kết luận hộp ma. |
| `R-N67-SCRIPT-01` (`R_DUPLICATE`) | hộp trùng | E6 | Hai hộp cùng lớp có BEV-IoU >0,30 và khoảng z chồng ít nhất 50% chiều cao nhỏ hơn. Chỉ gắn cờ một hộp trong cặp. |
| `R-N67-SCRIPT-02` (`R_CENTER`) | lệch tâm lớn | E7 | Có ≥5 điểm nhưng trung vị XY của điểm trong hộp cách tâm hộp >2,00 m. Ngưỡng được nâng từ 0,50 m sau lượt rà ban đầu vì mức cũ tạo 479 cờ trên cùng 6 snapshot; ngưỡng mới tạo 32. |
| `R-N67-SCRIPT-03` (`R_HEADING_AXIS`) | trục hướng | E1 | Car/Truck/Bus có ≥12 điểm, PCA trục chính rõ (tỷ số eigenvalue ≥1,5), và yaw lệch trục chính >30° (đối xứng 180°). |

`R_HEADING_AXIS` chỉ kiểm sự thẳng hàng của trục dài; PCA không phân biệt đầu với đuôi nên không thể phát hiện ngược đầu 180°. `R_DUPLICATE` không tạo cờ trên mẫu hiện có. Các cờ chưa khớp audit chưa được kết luận là false positive; cần mở đúng snapshot bằng `bev_viz.py` để phân xử.

## Phạm vi chạy và nguồn số liệu

- Vòng 1 có đủ cặp T/K1 cho L1, L2, L4: `r1_L1_T/K1.csv`, `r1_L2_T/K1.csv`, `r1_L4_T/K1.csv`.
- `r1_L5_T.csv` được chạy riêng để lấy số cờ; chưa đưa vào precision/recall vì thiếu `r1_L5_K1.csv`. Chưa có snapshot T/K1 của L3.
- Vòng 2 hiện có cặp `r2_L2_T.csv` và `r2_L2_K1.csv`; các kết quả ở phần dưới chỉ mô tả L2.
- Đánh giá dùng `scripts/script_eval.py` với audit và lịch đã lọc đúng các phần việc có đủ snapshot. Số liệu không đại diện toàn nhóm cho đến khi đủ T/K1 mọi phần việc.

## Kết quả vòng 1 · Đánh giá một phần

Đã chạy `script_eval.py` trên đủ cặp T/K1 hiện có của L1, L2, L4: **6 snapshot**, 26 lỗi audit có hộp/ID để đối chiếu. Lỗi thiếu hộp E5 không có box ID nên 10 dòng nằm ngoài mẫu đo của script theo cuboid.

| Mã lỗi | Lỗi audit có thể đối chiếu | Cờ script | Khớp | Recall | Precision tối thiểu | Cờ chưa khớp audit |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| E1 | 6 | 22 | 0 | 0/6 = 0% | 0/22 = 0% | 22 |
| E2 | 9 | 89 | 9 | 9/9 = 100% | 9/89 = 10,1% | 80 |
| E3 | 0 | 16 | 0 | `null` (không có lỗi audit E3 trong mẫu) | 0/16 = 0% | 16 |
| E6 | 11 | 2 | 0 | 0/11 = 0% | 0/2 = 0% | 2 |
| E7 | 0 | 32 | 0 | `null` (không có lỗi audit E7 trong mẫu) | 0/32 = 0% | 32 |
| **Tổng** | **26** | **161** | **9** | **9/26 = 34,6%** | **9/161 = 5,6%** | **152** |

Precision là cận dưới theo audit, không phải số false positive đã xác minh. Cờ E2 có recall 9/9 nhưng còn 80 cờ chưa khớp audit cần xem BEV. E1 chưa bắt được 6/6 lỗi audit trong mẫu vì các ca audit là ngược đầu; luật PCA không phân biệt đầu/đuôi. E6 có 11 lỗi audit nhưng chỉ 2 cờ script. E3 và E7 không có lỗi audit đối chiếu nên recall là `null`, không phải 0. Luật `R_DUPLICATE` có 0 cờ, nên precision cũng `null` do mẫu số bằng 0.

Snapshot `r1_L5_T.csv` đã chạy riêng: 183 cuboid, 21 cờ; chưa có `r1_L5_K1.csv` nên không tính precision/recall cho L5. Chưa có snapshot T/K1 của L3. Vì vậy số liệu trên chỉ là kết quả một phần, chưa đại diện toàn nhóm.

## Kết quả vòng 2 · Cổng QC L2

Đã chạy kiểm tra trên `r2_L2_T.csv` trước lượt K1 và `r2_L2_K1.csv` trước lượt K2. Kết quả theo audit L2: **24/24 lỗi được ghi ở lượt K1 đã được script gắn cờ**; gồm E2 **16/16** và E3 **8/8**. Trên cả hai snapshot, script tạo 61 cờ, khớp 24; recall **24/24 = 100%**, precision tối thiểu **24/61 = 39,3%**. Theo mã: E2 precision tối thiểu **16/30 = 53,3%**; E3 **8/10 = 80%**. E1/E6/E7 không có audit tương ứng nên recall `null`.

So sánh các khóa `(frame, box_id, mã lỗi)` giữa hai snapshot:

- Trước K1 (`r2_L2_T.csv`): **44 cờ**.
- Sau K1, trước K2 (`r2_L2_K1.csv`): **17 cờ**.
- **30 cờ** ở T không còn ở K1; **14 cờ** vẫn còn và **3 cờ mới** xuất hiện.
- Audit hiện ghi 24 lỗi tìm thấy ở T và đánh dấu `co_bi_script_co=co`; 6 cờ biến mất còn lại chưa gắn với dòng audit cụ thể. Cần đối chiếu trước khi ghi là đã xử lý.
- **Cổng QC L2 chưa đủ điều kiện bàn giao:** xem xét 17 cờ còn ở K1, ghi cho từng cờ đã sửa hoặc lý do giữ lại. Chưa có K2 audit để xác nhận các quyết định này.

## Hồ sơ chưa đủ để kết luận toàn nhóm

Để có đánh giá vòng 1 đầy đủ, cần snapshot `r1_L3_T.csv`, `r1_L3_K1.csv` và `r1_L5_K1.csv` (cùng mọi snapshot T/K1 còn thiếu nếu được cập nhật). Sau đó chạy lại `script_eval.py` với toàn bộ lịch và audit gốc. Cờ E5 thiếu vật cần bước quét frame riêng, vì luật hiện tại chỉ duyệt các cuboid đã tồn tại.
