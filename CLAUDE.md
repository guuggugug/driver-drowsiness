# QUY TẮC PHÁT TRIỂN DỰ ÁN WEB — DRIVER DROWSINESS DETECTION

## 1. Nguyên tắc bất di bất dịch (Hard Rules)
- **KHÔNG viết lại từ đầu logic AI/CV cốt lõi**: Kế thừa trực tiếp thuật toán trích xuất đặc trưng (`features.py`), bộ quyết định trạng thái (`detector.py`), và nhận diện khuôn mặt (`face_id.py`). Chỉ refactor để tách rời khỏi vòng lặp `cv2.imshow` / `pygame` / `pyttsx3` (vì âm thanh và hiển thị sẽ do trình duyệt đảm nhận).
- **KHÔNG phá vỡ các cơ chế chống báo nhầm**: Giữ nguyên toàn bộ tham số và logic hysteresis yaw (0.25/0.20), open-veto (0.25), smooth_frames (10, ratio 0.6), release_after (0.4s), hold_alert (1.5s), và ưu tiên cảnh báo (`drowsy-2 > drowsy-1 > yawn > distracted`).
- **Tách biệt rõ Backend & Frontend**: Tuyệt đối không trộn mã nguồn React vào thư mục Python.
- **Mở rộng AI Model theo chuẩn Plugin/Adapter**: Hỗ trợ chạy mặc định model hiện có (`model_window.joblib` / `model_frame.joblib` + MediaPipe rules), đồng thời tạo sẵn interface trừu tượng `BaseExpressionClassifier` để cắm model **PyTorch (`.pt`/`.pth`)** hoặc **TensorFlow (`.h5`/`.keras`)** phân loại biểu cảm mà không cần sửa `detector.py`.
- **Hiệu năng Real-time**: Không chạy tác vụ nặng (MediaPipe/OpenCV/DB commit) trực tiếp làm nghẽn event loop chính của FastAPI; sử dụng `run_in_executor` / thread pool và xử lý bất đồng bộ cho ghi log PostgreSQL.

## 2. Tech Stack bắt buộc
- **Frontend**: ReactJS + Vite + Tailwind CSS + Recharts (biểu đồ thống kê).
- **Backend**: Python 3.10+ + FastAPI + Uvicorn + WebSocket.
- **CV & AI**: OpenCV (`opencv-python-headless` cho server), MediaPipe (`FaceLandmarker`), scikit-learn (`joblib`), sẵn sàng tích hợp PyTorch / TensorFlow.
- **Database**: PostgreSQL + SQLAlchemy (async hoặc sync có connection pool) + Alembic (migration).
## 5. Quy chuẩn Xác thực (Đăng nhập & Đăng ký)
- **Cơ chế**: Sử dụng **JWT (Access Token)** kết hợp mã hóa mật khẩu bằng **bcrypt** (`passlib[bcrypt]` hoặc `bcrypt`).
- **Tích hợp bảng `users`**: Mở rộng trực tiếp bảng `users` hiện có (thêm `email`, `password_hash`, `role`), không tạo bảng tài khoản rời rạc để mỗi tài khoản gắn liền với hồ sơ hiệu chỉnh (`base_ear`, `base_pitch`, `base_blink`, `base_ver`), khuôn mặt (`faces`) và lịch sử phiên (`sessions`) của chính tài xế đó.
- **Bảo mật API & WebSocket**:
  - Toàn bộ REST API (trừ `/api/auth/register`, `/api/auth/login`) bắt buộc yêu cầu header `Authorization: Bearer <token>`.
  - WebSocket `/ws/monitor` xác thực qua query parameter `?token=<access_token>`; từ chối kết nối (close code `1008`) nếu token không hợp lệ.
  - Phân quyền cơ bản: `driver` chỉ xem được phiên, sự kiện và biểu đồ của chính mình; `admin` xem được toàn bộ tài xế.

## 3. Quy chuẩn Code & Cấu trúc thư mục
```text
project-root/
├── backend/
│   ├── app/
│   │   ├── main.py              # Entrypoint FastAPI, CORS, WebSocket routes
│   │   ├── config.py            # Biến môi trường (.env), ngưỡng Detector
│   │   ├── database.py          # Kết nối PostgreSQL (SQLAlchemy)
│   │   ├── models/              # ORM Models (User, Session, Event, Face, Sample)
│   │   ├── schemas/             # Pydantic Schemas (request/response/WS payload)
│   │   ├── api/                 # REST endpoints (users, sessions, events, stats, calibrate)
│   │   ├── ws/                  # WebSocket handler nhận frame & trả kết quả real-time
│   │   └── core/                # Lõi AI/CV chuyển từ dự án cũ
│   │       ├── features.py
│   │       ├── detector.py
│   │       ├── face_id.py
│   │       └── ml_adapter.py    # Adapter cho ExtraTrees + PyTorch/TensorFlow
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/          # CameraMonitor, AlertBanner, MetricsHUD, Charts...
│   │   ├── pages/               # Dashboard, LiveMonitor, History, Enrollment
│   │   ├── hooks/               # useWebSocket, useAudioAlert (Web Audio API + SpeechSynthesis)
│   │   └── services/            # Axios REST API client
│   └── package.json
└── docker-compose.yml           # Chạy PostgreSQL nhanh cho dev
