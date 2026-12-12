# Driver Monitor — Phiên bản Web

Hệ thống giám sát buồn ngủ tài xế chạy trên trình duyệt. Webcam được mở ngay trong trình duyệt và gửi khung hình lên máy chủ qua WebSocket. Máy chủ phân tích bằng **đúng lõi AI của bản desktop** (MediaPipe FaceLandmarker, `features.py`, `detector.py`, `face_id.py`, ExtraTrees) rồi trả kết quả về. Trình duyệt hiển thị kết quả và phát cảnh báo. Mọi phiên và cảnh báo đều được lưu vào PostgreSQL.

```text
Trình duyệt (React)                          Máy chủ (FastAPI)                          PostgreSQL
┌───────────────────────┐  JPEG (binary)  ┌──────────────────────────────┐  async   ┌──────────────┐
│ getUserMedia → canvas ├────────────────►│ /ws/monitor?token=<JWT>      │  queue   │ users        │
│ overlay + HUD + beep  │◄────────────────┤  thread pool: MediaPipe →    ├─────────►│ sessions     │
│ + giọng nói vi-VN     │   JSON result   │  Detector → FaceID (1s/lần)  │          │ events       │
│ Dashboard (Recharts)  │◄── REST /api ──►│ REST: auth, users, sessions, │◄────────►│ faces (BYTEA)│
└───────────────────────┘   Bearer JWT    │ events, stats                │          │ samples      │
                                          └──────────────────────────────┘          └──────────────┘
```

| Thành phần | Công nghệ |
|---|---|
| Frontend | React 18 + Vite 5 + Tailwind CSS 3 + Recharts + lucide-react (`frontend/`) |
| Backend | Python 3.10+ · FastAPI · Uvicorn · WebSocket (`backend/`) |
| CV / AI | `opencv-python-headless`, MediaPipe FaceLandmarker, scikit-learn (joblib), plugin PyTorch / TensorFlow |
| CSDL | PostgreSQL 16 (Docker) · SQLAlchemy 2 · Alembic |
| Xác thực | JWT (PyJWT) + bcrypt |

---

## 1. Yêu cầu

- **Docker Desktop**, để chạy PostgreSQL.
- **Python 3.10 trở lên.**
- **Node.js 18 trở lên** và npm.
- Webcam, cùng trình duyệt Chrome, Edge hoặc Firefox. Trang phải được mở qua `http://localhost` hoặc HTTPS, vì trình duyệt chặn camera trên các origin khác.
- Các file model có sẵn trong repo:
  - `model_window.joblib`, `model_frame.joblib` ở thư mục gốc.
  - `models/face_recognition_sface_2021dec.onnx`.

> Mọi lệnh dưới đây chạy từ **thư mục gốc dự án**, trừ khi có ghi chú khác. Ví dụ cho Windows (PowerShell). Trên macOS/Linux, thay `.venv\Scripts\` bằng `.venv/bin/`.

## 2. Bước 1 — Khởi động PostgreSQL (Docker)

```powershell
docker compose up -d
docker compose ps        # chờ cột STATUS báo "healthy"
```

- Container: `driver-monitor-postgres`; database `driver_monitor`; user/mật khẩu `driver` / `driver`.
- Cổng `127.0.0.1:5432`. Nếu máy đã có PostgreSQL chiếm cổng 5432, đổi cổng bằng `$env:POSTGRES_PORT=5433; docker compose up -d` rồi sửa `DATABASE_URL` trong `backend/.env` cho khớp.
- Dữ liệu nằm trong volume `driver_monitor_pgdata`. Lệnh `docker compose down` vẫn giữ dữ liệu; `docker compose down -v` sẽ **xoá** dữ liệu.

## 3. Bước 2 — Backend (FastAPI)

### 3.1 Cài môi trường ảo riêng cho backend

```powershell
cd backend
python -m venv .venv
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\pip install --no-deps -r requirements-mediapipe.txt
```

> **Vì sao MediaPipe cài riêng với `--no-deps`?** Gói `mediapipe` khai báo phụ thuộc `opencv-contrib-python`, là bản OpenCV có GUI. Bản này xung đột với `opencv-python-headless` mà server dùng. Vì vậy MediaPipe được cài không kèm phụ thuộc, còn các phụ thuộc thật sự cần thì đã liệt kê sẵn trong `requirements.txt`. Lệnh `pip check` sẽ báo thiếu `opencv-contrib-python`; cảnh báo này **là bình thường**.
>
> `scikit-learn` được ghim đúng phiên bản đã dùng để train `model_window.joblib`. Đừng nâng cấp, nếu không model sẽ không nạp được.

### 3.2 Cấu hình `.env`

```powershell
copy .env.example .env
# Tạo khoá bí mật JWT rồi dán vào JWT_SECRET_KEY trong backend\.env
.venv\Scripts\python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Các biến quan trọng:

| Biến | Mặc định | Ý nghĩa |
|---|---|---|
| `DATABASE_URL` | `postgresql+psycopg://driver:driver@localhost:5432/driver_monitor` | Kết nối PostgreSQL |
| `JWT_SECRET_KEY` | *(phải đổi)* | Khoá ký token |
| `JWT_EXPIRE_MINUTES` | `720` | Thời hạn token, tính bằng phút |
| `CORS_ORIGINS` | `http://localhost:5173,...` | Origin của frontend |
| `MODEL_WINDOW_PATH` / `MODEL_FRAME_PATH` | `model_window.joblib` / `model_frame.joblib` | Model ExtraTrees, đường dẫn tính từ thư mục gốc |
| `SFACE_MODEL_PATH` | `models/face_recognition_sface_2021dec.onnx` | Model nhận diện khuôn mặt |
| `EXPRESSION_MODELS_DIR` | `backend/models` | Thư mục cắm model biểu cảm PyTorch/TensorFlow |
| `CALIBRATION_SECONDS` | `8` | Thời gian hiệu chỉnh |
| `FACEID_INTERVAL` | `1.0` | Chu kỳ nhận diện khuôn mặt, tính bằng giây |
| `MAX_LIVE_STREAMS` | `4` | Số luồng camera đồng thời tối đa |
| `APP_TIMEZONE` | `Asia/Ho_Chi_Minh` | Múi giờ dùng khi gom thống kê theo giờ/ngày |

### 3.3 Tạo bảng và tài khoản admin

```powershell
.venv\Scripts\python scripts\init_db.py
.venv\Scripts\python scripts\init_db.py --create-admin --name "Quan tri" --email admin@example.com --password admin123
```

- `init_db.py` chờ PostgreSQL sẵn sàng rồi chạy `alembic upgrade head` để tạo 5 bảng: `users`, `sessions`, `events`, `faces`, `samples`.
- Cờ `--reset` xoá toàn bộ bảng rồi tạo lại. **Chỉ dùng khi dev.**
- Khi đổi model ORM: chạy `.venv\Scripts\alembic revision --autogenerate -m "mo ta"`, sau đó `.venv\Scripts\alembic upgrade head`.

### 3.4 Chạy server

```powershell
.venv\Scripts\python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

- Kiểm tra: mở http://127.0.0.1:8000/health, phải thấy `{"status":"ok","database":true}`.
- Tài liệu API (Swagger): http://127.0.0.1:8000/docs. Bấm **Authorize** để đăng nhập bằng email và mật khẩu.
- Nếu PostgreSQL chưa chạy, server **vẫn khởi động**. Khi đó các API trả `503` kèm hướng dẫn, và server tự kết nối lại khi CSDL lên.

## 4. Bước 3 — Frontend (Vite + React)

Mở terminal thứ hai:

```powershell
cd frontend
npm install
npm run dev
```

Mở http://localhost:5173.

- Vite dev server proxy `/api` và `/ws` sang `http://127.0.0.1:8000`, nên không cần cấu hình CORS hay URL.
- Nếu backend chạy ở địa chỉ khác, đặt `VITE_BACKEND_URL` trong `frontend/.env` (xem `frontend/.env.example`).
- Build bản production: `npm run build` (sinh ra `frontend/dist/`). Nếu frontend và backend deploy ở hai domain khác nhau, đặt `VITE_API_URL=https://api.example.com` trước khi build, và thêm domain của frontend vào `CORS_ORIGINS`.

## 5. Sử dụng

1. **Đăng ký** tài khoản tài xế tại `/register`: tên, email, mật khẩu ít nhất 6 ký tự. Sau khi đăng ký, hệ thống tự đăng nhập.
2. Vào **Tài xế & Khuôn mặt** và bấm **Đăng ký khuôn mặt + hiệu chỉnh**:
   - 10 giây quay đa góc: thẳng, trái, phải, lên, xuống. Dữ liệu này dùng cho FaceID.
   - 8 giây nhìn thẳng để hiệu chỉnh. Hệ thống lưu `base_ear`, `base_pitch`, `base_blink` với `base_ver = 3`.
   - Sau bước này, badge ở thanh bên chuyển sang **Đã hiệu chỉnh**.
3. Vào **Giám sát trực tiếp** và bấm **Bắt đầu giám sát**, rồi cho phép dùng camera.
   - Màn hình hiển thị khung mặt kèm tên tài xế; khung mắt màu xanh khi mở, màu đỏ khi nhắm; viền miệng.
   - Thẻ trạng thái cho biết tình trạng hiện tại, kèm các thanh chỉ số blink, jaw, MAR, pitch, yaw.
   - Khi phát hiện bất thường, hệ thống cảnh báo:
     - Mức 1: viền nháy cam và beep 700 Hz.
     - Mức 2: viền nháy đỏ và beep 1400 Hz.
     - Kèm theo là giọng nói tiếng Việt (speechSynthesis).
   - Nút **Hiệu chỉnh (8s)** hiệu chỉnh lại ngay trong phiên.
   - Nếu tài khoản chưa hiệu chỉnh, phiên sẽ tự hiệu chỉnh trong 8 giây đầu.
4. **Thống kê & Biểu đồ**: các KPI gồm số phiên, số cảnh báo, số lần buồn ngủ mức nguy hiểm và tỉ lệ tập trung. Kèm theo diễn biến theo giờ/ngày và phân bố loại cảnh báo.
5. **Lịch sử phiên**: bấm một phiên để xem biểu đồ cảnh báo theo phút và danh sách cảnh báo, có lọc theo loại.

**Phân quyền:** tài khoản `driver` chỉ thấy dữ liệu của chính mình. Tài khoản `admin` thấy mọi tài xế, có thể lọc theo tài xế và đăng ký khuôn mặt hoặc hiệu chỉnh hộ tài xế khác.

## 6. API tóm tắt

Mọi endpoint, trừ `register` và `login`, đều yêu cầu header `Authorization: Bearer <access_token>`.

| Phương thức | Đường dẫn | Mô tả |
|---|---|---|
| POST | `/api/auth/register` | `{name, email, password}` → `{access_token, token_type, user}` |
| POST | `/api/auth/login` | `{email, password}` → `{access_token, token_type: "bearer", user}` |
| GET | `/api/auth/me` | Thông tin người dùng, kèm `is_calibrated` và `has_face_enrolled` |
| GET | `/api/users` | Danh sách tài xế (driver chỉ thấy chính mình) |
| POST | `/api/users/{name}/enroll` | `{images: [dataURL...], replace}` → lưu embedding SFace vào `faces` |
| POST | `/api/users/{name}/calibrate` | `{images: [...]}` → lưu baseline (`base_ver = 3`) |
| POST | `/api/sessions/start` · `/api/sessions/{id}/end` | Mở hoặc đóng phiên thủ công |
| GET | `/api/sessions` · `/api/sessions/{id}` | Danh sách phiên (phân trang, lọc `user_id`, `active`) |
| GET | `/api/events` | Lọc theo `session_id`, `user_id`, `type`, `level`, `from`, `to` (ISO 8601) |
| GET | `/api/stats/summary?days=7` | KPI |
| GET | `/api/stats/timeline?days=7&bucket=day` | Chuỗi thời gian; `bucket` là `minute`, `hour` hoặc `day`; có thể truyền `session_id` |

### Giao thức WebSocket `/ws/monitor?token=<JWT>`

- Token được kiểm tra **trước khi** chấp nhận kết nối. Nếu token sai hoặc hết hạn, server đóng kết nối với mã `1008`.
- **Client → server:**
  - Binary: một khung hình JPEG.
  - Text: `{"type": "calibrate" | "stop" | "ping"}`.
- **Server → client:**
  - `hello`: `session_id`, `phase`, thông tin model.
  - `calibration`: `progress`, `frames_ok`, và `baseline` khi hiệu chỉnh xong.
  - `result`: `status`, `level`, `alert_type`, `confidence`, `eyes_closed`, `yawning`, `metrics`, `geometry` (toạ độ 0..1), `identity`, `event`, `fps`, `latency_ms`.
  - `warning`, `error` (`fatal` cho biết lỗi có làm dừng phiên không), `ended` (gửi khi đóng phiên, kèm `summary`).
- Mỗi kết nối tạo một bản ghi trong `sessions`. Server tự ghi `ended_at` khi client ngắt kết nối, kể cả khi mất kết nối đột ngột.
- Sự kiện được lưu vào `events` khi mức cảnh báo tăng hoặc loại cảnh báo đổi. Riêng cảnh báo ngáp được lưu tối đa 1 lần mỗi 5 giây.
- Xử lý ảnh chạy trong thread pool riêng của từng kết nối. Server chỉ giữ khung hình mới nhất và bỏ khung cũ, nên độ trễ luôn thấp. Việc ghi CSDL đi qua hàng đợi bất đồng bộ, không chặn event loop.

## 7. Cắm model biểu cảm PyTorch / TensorFlow

Đặt file model vào `backend/models/`:
- PyTorch: `.pt` hoặc `.pth` (TorchScript, hoặc toàn bộ model).
- TensorFlow/Keras: `.h5` hoặc `.keras`.

Kèm theo một file `.json` cùng tên, mô tả nhãn và cách tiền xử lý (xem `backend/models/README.md`). Sau đó cài `torch` hoặc `tensorflow` vào `backend/.venv` rồi khởi động lại server.

- Interface trừu tượng là `BaseExpressionClassifier` trong `backend/app/core/ml_adapter.py`. Có thể thêm framework khác bằng cách kế thừa lớp này mà **không cần sửa `detector.py`**.
- Kết quả biểu cảm chỉ mang tính tham khảo: được hiển thị trong mục *Nhận diện & mô hình* và không thay đổi logic cảnh báo.
- Tình trạng nạp model xem tại `GET /api/system`.

## 8. Kiểm tra nhanh

```powershell
# Backend: biên dịch toàn bộ và import ứng dụng (không lỗi cú pháp/import)
cd backend
.venv\Scripts\python -m compileall -q app scripts migrations
.venv\Scripts\python -c "from app.main import app; print(len(app.openapi()['paths']), 'endpoints')"   # 16

# Frontend: lint và build
cd ..\frontend
npm run lint
npm run build
```

## 9. Sự cố thường gặp

| Hiện tượng | Cách xử lý |
|---|---|
| `/health` trả `"database": false` hoặc API trả `503` | Chạy `docker compose up -d` và kiểm tra `DATABASE_URL`. Nếu thông báo yêu cầu chạy `init_db.py`, hãy chạy `scripts\init_db.py` |
| `ModuleNotFoundError: mediapipe` / `certifi` / `matplotlib` | Chạy lại đủ cả 2 lệnh `pip install` ở mục 3.1 trong `backend\.venv` |
| Model `.joblib` không nạp được (lỗi pickle) | Phiên bản `scikit-learn` phải đúng như trong `requirements.txt` |
| Trình duyệt báo *Bạn đã từ chối quyền truy cập camera* | Cho phép camera bằng biểu tượng ổ khoá trên thanh địa chỉ; mở trang qua `localhost`, không dùng IP LAN |
| Không có tiếng cảnh báo | Trình duyệt chỉ phát âm thanh sau khi người dùng thao tác: bấm **Bắt đầu giám sát** hoặc **Thử âm báo**. Giọng tiếng Việt cần hệ điều hành có voice `vi-VN` |
| WebSocket đóng với mã `1008` | Token hết hạn: đăng nhập lại. Frontend tự chuyển về `/login` |
| WebSocket đóng với mã `1013` | Server đã đạt `MAX_LIVE_STREAMS`, hoặc CSDL chưa sẵn sàng. Frontend tự thử kết nối lại |
| FaceID hiển thị *Người lạ* | Đăng ký lại khuôn mặt trong điều kiện ánh sáng tốt. FaceID chỉ chạy khi mặt gần như nhìn thẳng (\|yaw\| < 0.2) |

## 10. Cấu trúc thư mục web

```text
backend/
├── app/
│   ├── main.py            # FastAPI: lifespan, CORS, router, /health, /api/system
│   ├── config.py          # đọc .env + tham số Detector mặc định (lấy từ core/detector.py)
│   ├── database.py        # engine/pool SQLAlchemy, chờ và tự kết nối lại PostgreSQL
│   ├── models/            # ORM: User, MonitorSession, Event, Face, Sample
│   ├── schemas/           # Pydantic: auth, enroll, calibrate, session, event, payload WS
│   ├── api/               # auth, users, sessions, events, stats
│   ├── ws/monitor.py      # WebSocket giám sát real-time
│   └── core/              # lõi AI/CV kế thừa bản desktop (không GUI/âm thanh)
│       ├── features.py  detector.py  face_id.py
│       ├── ml_adapter.py  # ExtraTrees + BaseExpressionClassifier (PyTorch/TensorFlow)
│       ├── pipeline.py    # ghép MediaPipe → Detector → FaceID → sự kiện
│       └── security.py    # bcrypt + JWT + phân quyền
├── migrations/            # Alembic
├── scripts/init_db.py
├── models/                # nơi cắm model biểu cảm .pt/.pth/.h5/.keras
├── requirements.txt  requirements-mediapipe.txt  .env.example
frontend/
├── src/
│   ├── pages/             # Login, Register, LiveMonitor, Dashboard, History, Enrollment
│   ├── components/        # CameraMonitor, AlertBanner, MetricsHUD, StatusCard, Charts, Layout...
│   ├── hooks/             # useWebSocket, useCamera, useAudioAlert
│   ├── context/           # AuthContext (JWT trong localStorage)
│   └── services/api.js    # Axios + interceptor Bearer / 401
docker-compose.yml         # PostgreSQL 16
```

Bản desktop (`app.py`, `evaluate.py`, `train.py`...) ở thư mục gốc **không bị thay đổi** và vẫn chạy như trước.
