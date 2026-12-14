# Exam Drill (合)

Web tĩnh gọn nhẹ giúp tự ôn bài và luyện trắc nghiệm nhanh trên trình duyệt.

## Tính năng

- Trộn câu hỏi & đáp án, lọc theo chủ đề hoặc dạng bài.
- Chấm ngay từng câu (kèm giải thích & mẹo nhớ nhanh) hoặc nộp bài chấm tổng, làm lại riêng câu sai.
- Hỗ trợ 3 dạng câu: trắc nghiệm (`multiple_choice`), bảng Đúng/Sai (`yes_no_statements`), điền khuyết (`dropdown`).

## Tạo bộ đề (`data/<ten-de>.json`)

Tạo file JSON trong `data/` rồi khai báo tên file vào `data/manifest.json`:

```json
{
  "metadata": {
    "title": "[EX-01]: Tên bộ đề",
    "provider": "Môn học",
    "exam_code": "EX-01"
  },
  "questions": [
    {
      "question_number": 1,
      "topic": "Chủ đề 1",
      "question_type": "multiple_choice",
      "stem": "Nội dung câu hỏi? (>= 2 đáp án is_correct: true sẽ tự chuyển sang chọn nhiều)",
      "options": [
        { "label": "A", "text": "Đáp án A", "is_correct": true },
        { "label": "B", "text": "Đáp án B", "is_correct": false }
      ],
      "tip": "Mẹo nhớ nhanh (tùy chọn)",
      "explanation": "Giải thích (tùy chọn)"
    },
    {
      "question_number": 2,
      "topic": "Chủ đề 1",
      "question_type": "yes_no_statements",
      "stem": "Chọn Yes hoặc No cho từng mệnh đề.",
      "statements": [
        { "statement": "Mệnh đề 1", "answer": "Yes" },
        { "statement": "Mệnh đề 2", "answer": "No" }
      ]
    },
    {
      "question_number": 3,
      "topic": "Chủ đề 2",
      "question_type": "dropdown",
      "stem": "Hoàn thành câu sau.",
      "dropdown_template": "Thủ đô Việt Nam là [Dropdown 1].",
      "dropdowns": [
        { "slot": 1, "choices": ["Hà Nội", "TP.HCM"], "answer": "Hà Nội" }
      ]
    }
  ]
}
```

## Chạy local

```bash
python -m http.server 8000
```

Mở `http://localhost:8000`.
