# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | Người học hoạt động | Có ít nhất một sự kiện trong 02, 04, 05 hoặc 08 từ 17–30/11, sau lọc cohort | `ma_hv`, `thoi_diem_vn` của 02/04/05/08 | Output | Mẫu số chung cho tính năng; 314 người. |
| 2 | Tiếp cận giá trị lần đầu (proxy activation) | Trong giai đoạn quan sát, có ít nhất một cặp người–video phát ≥80% thời lượng không trùng | 03 `do_dai_giay`; 04 `cac_doan_da_xem` | Outcome proxy | Mở video không đủ; 109 người có tín hiệu này. Không phải activation toàn đời vì log trái kiểm duyệt. |
| 3 | Xem phần lớn video | Cặp người–video mở có ≥80% thời lượng được phát, đoạn trùng chỉ tính một lần | 03, 04 | Outcome proxy | So với `video_ended` để thấy luật ảnh hưởng số: 846/1.962 = 43,12%. |
| 4 | Người tự hỏi AI | Người có ít nhất một tin dài ≥8 ký tự, bỏ hai mẫu câu do nút tự điền | 05 `cau_hoc_vien_viet` | Output | Phân biệt tự viết với nhấn nút: 78/314 = 24,84%; heuristic chưa phải nhãn đã kiểm tay. |
| 5 | Người viết Sổ hiểu bài | Có `07_notebook_entries.csv` cập nhật từ 17–30/11 | 07 `cap_nhat_luc_vn` | Outcome proxy | Viết ý chính gần giá trị hơn mở tab: 25/314 = 7,96%; chưa kiểm độ đúng. |
| 6 | Quay lại tuần sau | Từ tuần đầu có hoạt động trong cửa sổ, có hoạt động ở tuần lịch kế tiếp; chỉ tính người có thể quan sát trọn tuần kế tiếp | 02/04/05/08 `thoi_diem_vn` | Engagement | 103/158 = 65,19%; không phải retention toàn đời. |
| 7 | Canh chừng nhấn nút | Tin trùng hai mẫu câu tự điền / tổng tin chat trong kỳ | 05 `cau_hoc_vien_viet` | Guardrail | 183/581 tin; tăng chat không nhất thiết tăng chủ động. |

**Activation đề xuất:** bắt đầu ở sự kiện học đầu tiên trong cửa sổ; tín hiệu giá trị là lần đầu phát ≥80% một video trong 7 ngày. Chưa tính cohort activation chuẩn vì các nguồn log bắt đầu ngày khác nhau và có người đã dùng trước 17/11. Chỉ số 109 ở bảng là số người có tín hiệu giá trị, không nên gọi là tỷ lệ activation.

**Retention (6 thành phần):**
1. Ai: tài khoản thuộc sáu nhóm học viên đã xác định, có hoạt động trong 17–30/11.
2. Mốc bắt đầu: tuần lịch đầu tiên có sự kiện trong cửa sổ.
3. Hành vi tính là quay lại: có sự kiện ở 02/04/05/08 trong tuần kế tiếp.
4. Nhịp: tuần lịch, hợp với nhịp học theo buổi hơn là ngày.
5. Kỳ đo: tuần kế tiếp sau tuần đầu.
6. Mẫu số: 158 người có thể quan sát **trọn** tuần kế tiếp trước khi data kết thúc; không chia cho 314.

**North Star mong muốn:** số người tự giải thích đúng một ý bài học trước buổi lớp; data hiện tại không đo trực tiếp. **Proxy gần nhất:** người viết ý chính trong Sổ (25). **Chỉ báo sớm:** người có video ≥80% (109). **Canh chừng:** tỷ trọng tin do nút tự điền (183/581), vì có thể làm tăng chat nhưng không tăng học chủ động.

## Ba giả thuyết
1. Người quay lại nhiều ngày có tỷ lệ phát ≥80% video cao hơn nhóm chỉ ghé một ngày. Kiểm qua phân nhóm theo số ngày hoạt động.
2. Tỷ lệ mở Sổ cao hơn tỷ lệ viết ý chính; người học có thể thử tính năng nhưng chưa nhận giá trị.
3. Nếu tính tin nhấn nút như tin tự hỏi, tỷ lệ dùng AI sẽ bị thổi lên; cần nhãn tay để kiểm heuristic.

## Lọc tài khoản (Bước 2)
Giữ sáu `nhom_lop`: `AI20K Level 3-4`, `AI20K Level 2`, `3A`, `3B`, `2A`, `2B`. Loại 21 `labcoach-k3`, 5 `dev`, 53 không ghi nhóm vì chưa xác nhận là học viên. Còn **2.036/2.115** tài khoản. Trong 17–30/11, người có bất kỳ dấu vết giảm từ **318 xuống 314**. Nhóm không ghi là trường hợp nhạy: cần hỏi đội data trước khi kết luận phải bỏ.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Chỉ sáu nhóm học viên: 2.036 tài khoản; 314 hoạt động | 314 | Giữ mọi nhóm: 2.115 tài khoản; 318 hoạt động | 318 | Tránh test/dev/coach trong chỉ số học viên; nhóm trống cần kiểm thêm. |
| N2 | Người hoạt động | Bất kỳ sự kiện ở 02/04/05/08, 17–30/11 | 314 | Chỉ `session_started` trong 02, cùng kỳ | 225 | Có thể thiếu phiên được ghi trong 02; dùng cùng cửa sổ cho các nguồn. |
| N3 | Xem hết | ≥80% thời lượng phát không trùng / cặp người–video đã mở | 846/1.962 = 43,12% | Có sự kiện `video_ended` / cặp đã mở | 787/1.962 = 40,11% | `ended` là tới cuối, có thể do tua; coverage gần hơn với phần đã phát. |
| N4 | Dùng Sổ | Viết ít nhất một ý / người hoạt động từ 17/11 | 25/314 = 7,96% | Chỉ mở Sổ / cùng mẫu số | 113/314 = 35,99% | Mở tab chưa phải học. |
| N5 | Quay lại | Hoạt động ở tuần lịch kế tiếp / người quan sát đủ tuần | 103/158 = 65,19% | Có ≥2 sự kiện `session_started` trong cửa sổ / người hoạt động | 127/314 = 40,45% | Nhiều phiên cùng ngày không chứng minh quay lại theo nhịp học; hai mẫu số trả lời câu khác nhau. |

## Kiểm tay 10 cặp người × video (Bước 4)
**Chưa làm thủ công.** Script đã gộp các đoạn trùng theo cặp người–video, nhưng Gate 2 còn đòi người học tự đọc 10 cặp và ghi số khớp. Không ghi số khớp giả.

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời AI không kèm luật: **chưa chạy phiên hỏi riêng**.
- Số tính theo luật đã ghi: **846/1.962 = 43,12%** cặp người–video mở.
- Cần đối chiếu sau khi có câu trả lời nguyên văn của phiên AI độc lập.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời AI không kèm luật: **chưa chạy phiên hỏi riêng**.
- Số tính theo luật đã ghi: **101/314 = 32,17%** người hoạt động có tin chat; nếu chỉ tính tin tự viết ≥8 ký tự, bỏ hai mẫu nút tự điền: **78/314 = 24,84%**.
- Chưa gọi 78 là ground truth: heuristic cần nhãn tay.

## Dashboard (Bước 5)

**Ảnh dashboard:** [dashboard/dashboard.png](dashboard/dashboard.png) · **Nguồn:** `compute_metrics.py` → `dashboard/metrics.json` → `dashboard/render_dashboard.py`. Chỉ có bảng tổng hợp, không xuất chữ người học.

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| Người có hoạt động | 314 | Có event ở 02/04/05/08 trong 17–30/11 | 2.036 tài khoản học viên đã lọc | Output |
| Video ≥80% | 43,12% | 846 cặp người–video phát ≥80% thời lượng không trùng | 1.962 cặp mở video | Outcome proxy |
| Người chat với AI | 32,17% | 101 người có ít nhất một tin | 314 người hoạt động | Output |
| Người viết Sổ | 7,96% | 25 người có bản viết cập nhật trong kỳ | 314 người hoạt động | Outcome proxy |
| Quay lại tuần sau | 65,19% | 103 người hoạt động ở tuần kế tiếp | 158 người đủ thời gian quan sát | Engagement |
| Tự viết tin AI (heuristic) | 24,84% | 78 người có tin ≥8 ký tự, bỏ 2 mẫu câu nút | 314 người hoạt động | Output |

### B. Theo tính năng
- **Video:** 846/1.962 cặp mở đạt ≥80%; `video_ended` chỉ cho 787/1.962. Chưa vẽ đường rơi theo vị trí video.
- **Trợ giảng AI:** 101 người có tin; 78 người có tin được heuristic xem là tự viết; 183/581 tin khớp hai mẫu câu tự điền. Chưa phân loại mức độ sâu.
- **Sổ hiểu bài:** 113 người mở, 25 người viết, 16 người có bản viết được nhờ nhận xét ≥2 lần. Chỉ dùng cửa sổ sau ngày ra mắt 17/11.

### C. Phân nhóm người dùng (bản định lượng; xem Chặng 4)

Chia theo số ngày có bất kỳ event, không chia bằng chỉ số video/chat/Sổ rồi lại kết luận các chỉ số ấy khác nhau. 1 ngày: 119 người; 2–3 ngày: 115; 4+ ngày: 80. Biểu đồ C có tỷ lệ dùng ba tính năng của từng nhóm. Đây là phân nhóm mô tả, chưa phải kết luận ai là pro user.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | Người hoạt động 4+ ngày có 53/80 = 66,25% từng phát ≥80% một video; nhóm một ngày 13/119 = 10,92%. | Người học đều có nhiều cơ hội xem; chưa biết nguyên nhân hay mức hiểu. | Kiểm theo cùng số ngày học có nội dung và xem cohort dài hơn. |
| 2 | 113/314 người mở Sổ nhưng chỉ 25/314 có bản viết trong kỳ. | Có thể giao diện mở dễ nhưng bước viết tốn công; cũng có thể mục đích mở khác. | Kiểm luồng từ mở đến viết và hỏi người học. |
| 3 | 183/581 tin chat khớp hai mẫu câu do nút tự điền. | Số tin cao có thể phản ánh thao tác nút, không phải người học tự đặt câu hỏi. | Dùng nhãn A và kiểm tay trước khi dùng chat làm thước đo chất lượng. |

Giả thuyết 1 được hỗ trợ ở mức **liên hệ mô tả**, không chứng minh nhân quả. Giả thuyết 2 và 3 có dấu hiệu từ log, cần kiểm tay và hỏi người học. Data hiện tại **chưa chứng minh người học hiểu bài**.

**Trạng thái Gate 2:** đã có luật, số liệu và dashboard tái lập được; còn thiếu kiểm tay 10 cặp và hai câu trả lời AI độc lập theo đúng yêu cầu đề.
