
# 🤖 NLP Service - Phi-2 (RAG Chatbot Multi-Tenant)

Dự án cung cấp dịch vụ NLP backend sử dụng mô hình **Microsoft Phi-2**, hỗ trợ Embedding và Text Generation cho hệ thống Chatbot RAG đa tổ chức.

---

## 🛠️ Cài đặt & Thiết lập môi trường

Đảm bảo bạn đã cài đặt **Python** (khuyên dùng 3.9 trở lên).

### 1. Di chuyển vào thư mục dự án
Mở terminal (PowerShell, CMD hoặc Git Bash) và chạy lệnh:
```bash
cd D:\DATN\nlp-service
````

### 2\. Tạo môi trường ảo (Virtual Environment)

Khuyên dùng để tránh xung đột thư viện.

```bash
# Windows
python -m venv venv
venv\Scripts\activate

### 3\. Cài đặt thư viện phụ thuộc

pip install -r requirements.txt

-----

## 🚀 Khởi chạy Service

Sử dụng Uvicorn để chạy server:

uvicorn app.main:app --reload --port 8000

> **⚠️ Lưu ý quan trọng cho lần chạy đầu tiên:**
>
>   * Hệ thống sẽ tự động tải model **Phi-2 (\~5 GB)** từ Hugging Face.
>   * Thời gian chờ: **3 – 8 phút** (tùy tốc độ mạng).
>   * **Các lần sau:** Chỉ mất 15 – 40 giây để khởi động.

-----

## 🧪 Kiểm tra hoạt động

Sau khi khởi động thành công, bạn có thể kiểm tra service qua các đường dẫn sau:

- **Giao diện API (Swagger):** [http://localhost:8000/docs](http://localhost:8000/docs)  
  *(Giao diện test trực quan nhất)*

- **Health Check:** [http://localhost:8000/health](http://localhost:8000/health)  
  *(Trả về `{"status":"healthy"}` là OK)*

-----

## 📝 Hướng dẫn Test nhanh (API Usage)

Bạn có thể test trực tiếp trên giao diện Swagger UI hoặc dùng Postman.

### 1\. Test Embedding (`POST /embed`)

Chuyển đổi văn bản thành vector (2560 chiều).

  * **Input JSON:**
    ```json
    {
      "text": "Trường Đại học A được thành lập năm 1954 và là một trong những trường đại học lâu đời nhất miền Bắc.",
      "organization_id": 1
    }
    ```
  * **Kết quả mong đợi:** Mảng vector chứa các số thực.

### 2\. Test Sinh câu trả lời (`POST /generate`)

Sinh câu trả lời dựa trên ngữ cảnh (RAG).

  * **Input JSON:**
    ```json
    {
      "query": "Trường Đại học A thành lập năm bao nhiêu?",
      "context": "Trường Đại học A được thành lập ngày 15 tháng 11 năm 1954 tại Hà Nội. Đây là một trong những trường đại học lâu đời nhất Việt Nam.",
      "organization_id": 1
    }
    ```
  * **Kết quả mong đợi:** Câu trả lời văn bản được sinh ra từ model.

<!-- end list -->

````

***

