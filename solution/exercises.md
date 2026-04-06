# Exercises — Day 1 LLM API Foundation

## Bài tập 2.1 — Độ Nhạy Của Temperature

Gọi `call_openai` với các giá trị temperature 0.0, 0.5, 1.0 và 1.5 sử dụng prompt:  
**"Hãy kể cho tôi một sự thật thú vị về Việt Nam."**

### Quy luật nhận thấy
Khi temperature tăng thì tính ngẫu nhiên của câu trả lời cũng tăng theo, khiến nội dung đa dạng hơn.  
Ở mức 0.0–0.5, phản hồi thường ổn định và bám sát một hướng nội dung.  
Từ mức 1.0–1.5, câu trả lời sáng tạo và đa dạng hơn, nhưng cũng dễ lệch và kém ổn định hơn.

### Nên đặt temperature bao nhiêu cho chatbot hỗ trợ khách hàng? Vì sao?
Tôi sẽ đặt temperature ở mức khoảng **0.2–0.4**.  
Lý do là chatbot hỗ trợ khách hàng cần ưu tiên tính ổn định, nhất quán và bám sát dữ liệu thực tế, tránh việc mô hình sinh thêm các thông tin không chính xác.

---

## Bài tập 2.2 — Đánh Đổi Chi Phí

### Ước tính GPT-4o đắt hơn GPT-4o-mini bao nhiêu lần
Giả sử:
- 10.000 người dùng hoạt động mỗi ngày
- mỗi người thực hiện 3 lần gọi API
- mỗi lần trung bình khoảng 350 token

Tổng số token mỗi ngày là:

10.000 × 3 × 350 = 10.500.000 token/ngày

Dựa trên đơn giá:
- GPT-4o: **0,010 USD / 1.000 token**
- GPT-4o-mini: **0,0006 USD / 1.000 token**

Chi phí mỗi ngày:
- **GPT-4o** = 10.500.000 / 1.000 × 0,010 = **105 USD/ngày**
- **GPT-4o-mini** = 10.500.000 / 1.000 × 0,0006 = **6,3 USD/ngày**

Kết luận:
**GPT-4o đắt hơn GPT-4o-mini khoảng 16,67 lần.**

Nếu tính theo tháng (30 ngày):
- GPT-4o: **3.150 USD/tháng**
- GPT-4o-mini: **189 USD/tháng**

### Khi nào GPT-4o xứng đáng với chi phí cao hơn?
GPT-4o xứng đáng khi bài toán cần khả năng lập luận tốt hơn và độ chính xác cao hơn.  
Ví dụ: chatbot tư vấn kỹ thuật chuyên sâu, phân tích tài liệu phức tạp, hoặc các tác vụ mà sai sót đầu ra có thể gây ảnh hưởng lớn tới chất lượng hệ thống.

### Khi nào GPT-4o-mini là lựa chọn tốt hơn?
GPT-4o-mini phù hợp khi cần tốc độ, chi phí thấp và khả năng mở rộng quy mô lớn.  
Ví dụ: phân loại phản hồi người dùng, tóm tắt hội thoại ngắn, viết lại nội dung đơn giản hoặc hỗ trợ các tác vụ lặp đi lặp lại với khối lượng lớn.

---

## Bài tập 2.3 — Trải Nghiệm Người Dùng với Streaming

Streaming quan trọng nhất trong các ứng dụng tương tác trực tiếp giữa người và máy như chatbot hoặc trợ lý ảo.  
Nó giúp giảm độ trễ cảm nhận vì người dùng thấy câu trả lời xuất hiện dần thay vì phải chờ toàn bộ phản hồi hoàn tất. Điều này tạo cảm giác hệ thống phản hồi nhanh và tự nhiên hơn.  
Ngược lại, non-streaming phù hợp hơn với các tác vụ xử lý nền như phân loại văn bản, sinh JSON hoàn chỉnh, hoặc các bước trong pipeline cần đầu ra đầy đủ để hệ thống xử lý tiếp.

---

## Danh Sách Kiểm Tra Nộp Bài
- [x] Tất cả tests pass: `pytest tests/ -v`
- [x] `call_openai` đã triển khai và kiểm thử
- [x] `call_openai_mini` đã triển khai và kiểm thử
- [x] `compare_models` đã triển khai và kiểm thử
- [x] `streaming_chatbot` đã triển khai và kiểm thử
- [x] `retry_with_backoff` đã triển khai và kiểm thử
- [x] `batch_compare` đã triển khai và kiểm thử
- [x] `format_comparison_table` đã triển khai và kiểm thử
- [x] `exercises.md` đã điền đầy đủ
- [x] Sao chép bài làm vào folder `solution` và đặt tên theo quy định