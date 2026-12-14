# Exam Drill (合)

Web tĩnh gọn nhẹ giúp tự ôn bài và luyện trắc nghiệm nhanh ngay trên trình duyệt.

## Tính năng chính

- Luyện đề theo chủ đề, trộn câu hỏi & đáp án ngẫu nhiên để tránh học tủ vị trí.
- Hỗ trợ kiểm tra đáp án ngay sau từng câu (kèm giải thích & mẹo nhớ nhanh) hoặc làm hết bài rồi chấm điểm, lọc ôn lại riêng những câu làm sai.
- Hỗ trợ nhiều dạng câu hỏi: trắc nghiệm 1 hoặc nhiều đáp án, bảng Đúng/Sai, và điền khuyết (dropdown).
- Có phím tắt bàn phím, chế độ Sáng/Tối và dùng mượt trên cả máy tính lẫn điện thoại.

---

## Tự tạo bộ đề mới (Cấu trúc JSON)

Tạo một file `.json` trong thư mục `data/` (ví dụ `data/my-exam.json`) theo cấu trúc dưới đây, sau đó thêm tên file vào `data/manifest.json`:

```json
{
  "metadata": {
    "title": "[MY-101]: Tên bộ đề luyện tập",
    "provider": "Tên nhóm / Môn học",
    "exam_code": "MY-101"
  },
  "questions": [
    {
      "question_number": 1,
      "topic": "Chương 1",
      "question_type": "multiple_choice",
      "stem": "Nội dung câu hỏi trắc nghiệm (nếu có từ 2 đáp án is_correct: true trở lên sẽ tự chuyển sang chọn nhiều đáp án)?",
      "images": [],
      "options": [
        { "label": "A", "text": "Đáp án A", "is_correct": false },
        { "label": "B", "text": "Đáp án B", "is_correct": true },
        { "label": "C", "text": "Đáp án C", "is_correct": false },
        { "label": "D", "text": "Đáp án D", "is_correct": false }
      ],
      "tip": "Mẹo nhớ nhanh bằng keyword (tùy chọn)",
      "explanation": "Giải thích chi tiết đáp án (tùy chọn)",
      "references": [
        { "title": "Tài liệu tham khảo", "url": "https://example.com" }
      ]
    },
    {
      "question_number": 2,
      "topic": "Chương 1",
      "question_type": "yes_no_statements",
      "stem": "Chọn Yes nếu mệnh đề đúng, ngược lại chọn No.",
      "statements": [
        { "statement": "Mệnh đề thứ nhất.", "answer": "Yes" },
        { "statement": "Mệnh đề thứ hai.", "answer": "No" }
      ],
      "tip": "Mẹo nhớ nhanh (tùy chọn)",
      "explanation": "Giải thích chi tiết (tùy chọn)"
    },
    {
      "question_number": 3,
      "topic": "Chương 2",
      "question_type": "dropdown",
      "stem": "Chọn cụm từ đúng để hoàn thành câu sau.",
      "dropdown_template": "Thủ đô của Việt Nam là [Dropdown 1], nằm ở khu vực [Dropdown 2].",
      "dropdowns": [
        {
          "slot": 1,
          "choices": ["Hà Nội", "Đà Nẵng", "TP.HCM"],
          "answer": "Hà Nội"
        },
        {
          "slot": 2,
          "choices": ["Đông Nam Á", "Đông Á"],
          "answer": "Đông Nam Á"
        }
      ],
      "tip": "Mẹo nhớ nhanh (tùy chọn)",
      "explanation": "Giải thích chi tiết (tùy chọn)"
    }
  ]
}
```

Khai báo file đề vào `data/manifest.json`:

```json
[
  "my-exam.json"
]
```

---

## Chạy ở máy (Local)

Chạy một HTTP server tĩnh bất kỳ tại thư mục gốc dự án:

```bash
python -m http.server 8000
```

Mở trình duyệt tại `http://localhost:8000`.
