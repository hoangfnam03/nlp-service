NLP Service Phi-2 (Chatbot RAG đa tổ chức)

# 1. Mở terminal (PowerShell / CMD / CMD / Git Bash đều được)
# 2. Vào thư mục dự án
cd D:\DATN\nlp-service

# 3. Tạo môi trường ảo (khuyến khích, chỉ làm lần đầu)
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/Mac

# 4. Cài các thư viện cần thiết (chỉ làm lần đầu)
pip install -r requirements.txt

# 5. Khởi động service
uvicorn app.main:app --reload --port 8000

Lần đầu chạy đầu tiên: sẽ tự động tải model Phi-2 (~5 GB) từ Hugging Face → chờ 3–8 phút tùy tốc độ mạng.
Các lần sau: chỉ mất 15–40 giây để khởi động.
Kiểm tra service đã chạy ngon chưa
Mở trình duyệt bất kỳ, gõ một trong các link sau:

Giao diện test đẹp nhất → http://localhost:8000/docs


Kiểm tra nhanh → http://localhost:8000/health
(nếu hiện {"status":"healthy","model":"microsoft/phi-2"} là OK)

Test nhanh ngay trên trang Swagger
1. Test embedding

Tìm POST /embed → Try it out → dán JSON:

JSON{
  "text": "Trường Đại học A được thành lập năm 1954 và là một trong những trường đại học lâu đời nhất miền Bắc.",
  "organization_id": 1
}
→ Execute → nhận về vector dài 2560 số → thành công!
2. Test sinh câu trả lời

Tìm POST /generate → Try it out → dán JSON:

JSON{
  "query": "Trường Đại học A thành lập năm bao nhiêu?",
  "context": "Trường Đại học A được thành lập ngày 15 tháng 11 năm 1954 tại Hà Nội. Đây là một trong những trường đại học lâu đời nhất Việt Nam.",
  "organization_id": 1
}