# OCR

Đồ án nhận dạng chữ tiếng Việt: Tesseract cho chữ in, VietOCR fine-tune cho chữ viết tay, giao diện web bằng Streamlit.

## 1. Cấu trúc thư mục

```
OCR/
├── data/              # ảnh và nhãn, KHÔNG đưa lên GitHub
├── docs/              # decisions.md, experiments.md
├── src/               # mã nguồn
├── app.py             # giao diện web
├── requirements.txt   # thư viện và phiên bản
└── .env               # API key, KHÔNG đưa lên GitHub
```

## 2. Đặt tên

| Đối tượng | Quy tắc | Ví dụ |
|---|---|---|
| File Python, thư mục | chữ thường, nối bằng `_` | `segment_lines.py` |
| Biến, hàm | `snake_case`, tiếng Anh | `read_image()` |
| Class | `PascalCase` | `LineSegmenter` |
| Hằng số | `UPPER_CASE` | `MAX_WIDTH` |
| Nhánh | `loại/số-issue-mô-tả` | `feature/12-segment-lines` |
| Ảnh trang và nhãn | `p<người>_<số trang>` | `p1_001.jpg`, `p1_001.txt` |

Tên file không dùng tiếng Việt có dấu và không có khoảng trắng.

## 3. Commit

Mỗi commit làm một việc, ghi theo dạng `loại: làm gì`.

| Loại | Dùng khi | Ví dụ |
|---|---|---|
| `feat` | thêm tính năng | `feat: add line segmentation` |
| `fix` | sửa lỗi | `fix: handle empty result` |
| `data` | đổi quy tắc hoặc script dữ liệu | `data: add split script` |
| `docs` | sửa tài liệu | `docs: add setup guide` |
| `chore` | việc lặt vặt | `chore: update gitignore` |

## 4. Quy trình làm việc

1. `git switch main` rồi `git pull`.
2. Tạo nhánh mới, ví dụ `git switch -c feature/12-segment-lines`.
3. Code, chạy thử, commit.
4. `git push -u origin <tên-nhánh>` và mở Pull Request.
5. Ít nhất một người khác duyệt rồi mới merge.

Không push thẳng vào `main`. `main` luôn phải chạy được.

## 5. Quy tắc viết code

- Mỗi hàm có một docstring ngắn.
- Comment giải thích **vì sao**, không chỉ làm gì.
- Thêm thư viện mới thì cập nhật `requirements.txt`.
- Không ghi đường dẫn riêng của máy mình (như `D:\...`) vào code.

## 6. Dữ liệu và gán nhãn

- Chép đúng những gì viết trên giấy, kể cả lỗi chính tả.
- Giữ nguyên chỗ xuống dòng, lưu UTF-8 (Unicode NFC).
- Bỏ qua chữ gạch xoá. Dòng không đọc được thì loại, không đoán.
- Người khác soát lại nhãn.
- Chia train/val/test theo trang.

## 7. Không đưa lên GitHub

`.env`, `venv/`, `data/`, `__pycache__/`, file `.pth`. Ảnh, nhãn và trọng số chia sẻ qua Google Drive.
