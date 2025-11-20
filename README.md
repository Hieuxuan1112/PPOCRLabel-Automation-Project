# Dự án Tự động hóa OCR với PPOCRLabel

Đây là bài tập môn học Xử lý ngôn ngữ tự nhiên/Thị giác máy tính. Dự án thực hiện quy trình OCR (Nhận diện quang học) hoàn chỉnh từ khâu gán nhãn thủ công đến xử lý dữ liệu tự động.

## 📋 Nội dung thực hiện
1. Sử dụng công cụ **PPOCRLabel** để gán nhãn và chỉnh sửa lỗi nhận diện trên 4 trang tài liệu "Đại Việt sử ký toàn thư".
2. Thực hiện chỉnh sửa thủ công (Manual Correction):
   - Sửa lỗi chính tả tiếng Việt.
   - Vẽ lại các khung (box) bị thiếu (Dropcap, đoạn văn bị bỏ sót).
3. Viết script Python (`convert_output.py`) để chuyển đổi dữ liệu từ file nhãn (`Label.txt`) sang định dạng Excel (`output.xlsx`).

## 📂 Cấu trúc thư mục
- `Label.txt`: File kết quả nhãn sau khi sửa bằng PPOCRLabel.
- `convert_output.py`: Code Python xử lý dữ liệu.
- `output.xlsx`: Kết quả cuối cùng.
- `Review.docx`: Báo cáo chi tiết quá trình.

## 🚀 Cách chạy
Cài đặt thư viện:
```bash
pip install pandas openpyxl