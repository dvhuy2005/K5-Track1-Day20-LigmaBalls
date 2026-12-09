# Chặng 4 · Phân nhóm và quyết định sản phẩm

Nguồn: `work/dashboard/metrics.json`, tính lại bằng `work/compute_metrics.py`. Cửa sổ 17–30/11/2026. Chỉ giữ sáu nhóm học viên; bỏ tài khoản dev, labcoach và 53 tài khoản chưa ghi nhóm. Đây là phân tích sự kiện, chưa thay thế phần đọc nội dung tin và chấm tay.

| Nhóm theo số ngày hoạt động | Người | % trong 314 người hoạt động | Xem ít nhất một video ≥80% | Tự viết ít nhất một tin AI dài ≥8 ký tự | Viết sổ hiểu bài |
|---|---:|---:|---:|---:|---:|
| 1 ngày | 119 | 37,90% | 13 (10,92%) | 26 (21,85%) | 6 (5,04%) |
| 2–3 ngày | 115 | 36,62% | 43 (37,39%) | 23 (20,00%) | 9 (7,83%) |
| ≥4 ngày, **ứng viên pro user** | 80 | 25,48% | 53 (66,25%) | 29 (36,25%) | 10 (12,50%) |

Mỗi tỷ lệ tính năng dùng số người của chính hàng làm mẫu số. “Tự viết” chỉ là heuristic độ dài/nút bấm, không phải nhãn nội dung. Hoạt động nhiều chưa chứng minh hiểu sâu.

## Nhận xét

1. Xem video ≥80% tăng từ 10,92% ở nhóm 1 ngày lên 66,25% ở nhóm ≥4 ngày. Đây là tương quan, chưa chứng minh video làm họ quay lại.
2. Sổ hiểu bài vẫn ít dùng ở nhóm hoạt động nhiều: 10/80 người (12,50%). Cần xem luồng mở sổ → viết bị vướng ở đâu.
3. Trong 314 người hoạt động, 101 từng dùng chat AI; 78 có ít nhất một tin được heuristic xem là tự viết. Số tin AI chưa chứng minh người học hiểu bài.

## Trả lời sếp

**Chưa đủ chứng cứ** để khẳng định sản phẩm giúp người học hiểu bài trước lớp hoặc quyết định tăng đầu tư AI. Log đo hành vi sử dụng, còn mức hiểu cần đánh giá tác vụ học. Đề xuất bổ sung sự kiện đánh giá hiểu bài trước và sau khi dùng AI, đối chiếu theo người và buổi học. Tiếp tục AI ở quy mô thử nghiệm; không dùng lượt chat làm chỉ số thành công.

## Phần cần hoàn tất bằng người

- Chọn 4 người trong nhóm ứng viên pro user, hai người đọc độc lập nội dung tin và chấm câu trả lời AI. Chân dung, 2 insight có mã tin từ 2 người và phân biệt học hiểu/lấy đáp án: **chưa làm**.
- Chặng 3 yêu cầu hai người tự dán nhãn 30 chat độc lập trước khi chạy nhãn AI; agreement và 300 nhãn AI: **chưa làm**.
- Ảnh/bằng chứng dùng app Preclass và kiểm tay 10 cặp video: **chưa có**.
