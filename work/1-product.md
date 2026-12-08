# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Mở một phiên học | `02_app_sessions.csv`: `session_started` | `ma_hv`, `thoi_diem_vn`, `thiet_bi` | Biết app đã mở; không biết người học có đọc hay hiểu gì. |
| Mở video | `04_video_events.csv`: `video_opened` | `ma_hv`, `video`, `mo_tu_giay` | Biết video được mở và vị trí bắt đầu; không chứng minh đã xem. |
| Phát một đoạn video | `04_video_events.csv`: `video_segments_flushed` | `cac_doan_da_xem`, `ly_do_ghi` | Biết các đoạn trình phát ghi đã phát; có thể trùng khi xem lại hoặc phát khi người học không chú ý. |
| Hỏi Snoop hoặc trả lời bạn học AI | `05_tutor_chat.csv`: dòng tin nhắn | `ma_tin`, `kenh`, `kieu`, `agent_duoc_goi` | Biết một tin đã gửi; có tin do nút gợi ý điền sẵn, và log không chứng minh câu trả lời giúp hiểu bài. |
| Bạn học AI lên tiếng | `06_ai_classmate_messages.csv`: dòng lời AI | `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` | Biết lời đã hiện; không biết người học đã đọc. |
| Viết ý chính vào Sổ hiểu bài | `07_notebook_entries.csv`: dòng ý chính | `che_do`, `so_lan_nho_nhan_xet`, `cap_nhat_luc_vn` | Biết có bản viết và số lần nhờ nhận xét; không biết bản viết có đúng nếu chưa đọc và kiểm. |
| Mở Sổ hiểu bài | `08_notebook_events.csv`: `so_hieu_bai_opened` | `ma_hv`, `module`, `so_y_da_viet` | Biết đã mở tab; không có nghĩa đã viết hoặc ôn. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): chưa có — cần người học đăng nhập, hỏi câu thật và chụp màn hình. Không dùng ảnh giả.

Câu trả lời đó có giúp bạn hiểu không, vì sao: chưa đánh giá vì chưa có lượt dùng thử thật.

## Core Action Card (Bước 2)

**Core job của người học (giả thuyết để kiểm qua dùng thử):** hiểu ý chính của bài trước buổi học và tự giải thích được chỗ mình chưa chắc.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | Người học xem nội dung, tự diễn đạt ý chính và xử lý được chỗ chưa hiểu trước buổi lớp. | Có dấu vết xem nội dung và viết lại/ôn một ý; đây vẫn chỉ là tín hiệu gần đúng. | Đòi hỏi hành động học tiếp sau khi mở app. |
| Xem video | Người học xem đủ các đoạn cần thiết và trả lời được câu kiểm tra. | Phần video đã phát theo các đoạn không trùng; log hiện không đo trực tiếp hiểu bài. | Mở video chưa chứng minh đã xem hoặc hiểu. |
| Trợ giảng AI | Người học nêu câu vướng mắc rồi có thể tự giải thích hoặc sửa cách hiểu. | Có tin tự viết và hành động tiếp theo như trả lời bạn học AI; cần đọc nội dung để xác nhận. | AI trả lời là output, không phải bằng chứng người học hiểu. |
| Sổ hiểu bài | Người học viết ý chính bằng lời mình, xem nhận xét và chỉnh lại nếu cần. | `07_notebook_entries.csv` có bản viết và `so_lan_nho_nhan_xet`; cần kiểm chất lượng bản viết. | Mở tab sổ hoặc bấm nhận xét chưa đủ. |

## Kết luận nhịp (Bước 3)

> Giả thuyết: với Preclass, việc hiểu một phần bài thường xảy ra theo buổi học hoặc module. Vì vậy nên kiểm nhịp theo tuần học hoặc buổi học, rồi đối chiếu với phân bố ngày trong log; không mặc định dùng số lần mở app mỗi ngày.

**Quan sát từ `02_app_sessions.csv`:** có 1.939 dòng `session_started` trong khoảng 25/09–30/11/2026. Cần tính tiếp số người và ngày hoạt động theo tuần trước khi chốt nhịp.

**Trạng thái Chặng 1:** bản đồ dấu vết và Core Action Card là bản phân tích AI từ data và tài liệu; chưa phải trải nghiệm trực tiếp của Huy. Gate 1 chưa đạt khi thiếu ảnh và nhận xét của lượt hỏi Snoop thật.
