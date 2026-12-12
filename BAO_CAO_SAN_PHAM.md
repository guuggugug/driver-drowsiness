# BÁO CÁO SẢN PHẨM — HỆ THỐNG GIÁM SÁT BUỒN NGỦ TÀI XẾ (Driver Drowsiness Detection)

> Tài liệu mô tả đầy đủ sản phẩm: mục tiêu, kiến trúc, mã nguồn từng module, cơ sở dữ liệu, mô hình học máy, toàn bộ các luồng xử lý và kết quả kiểm thử thực tế.
> Số liệu trong báo cáo được lấy trực tiếp từ mã nguồn, `monitor.db`, các file model `.joblib` và thư mục `eval_results/` tại ngày 10/12/2026.

---

## Mục lục

1. [Tổng quan sản phẩm](#1-tổng-quan-sản-phẩm)
2. [Công nghệ sử dụng](#2-công-nghệ-sử-dụng)
3. [Cấu trúc mã nguồn](#3-cấu-trúc-mã-nguồn)
4. [Kiến trúc tổng thể](#4-kiến-trúc-tổng-thể)
5. [Chi tiết từng module](#5-chi-tiết-từng-module)
6. [Cơ sở dữ liệu](#6-cơ-sở-dữ-liệu)
7. [Các luồng xử lý](#7-các-luồng-xử-lý)
8. [Đặc trưng và mô hình học máy](#8-đặc-trưng-và-mô-hình-học-máy)
9. [Bộ quyết định trạng thái (Detector)](#9-bộ-quyết-định-trạng-thái-detector)
10. [Cảnh báo và giao diện](#10-cảnh-báo-và-giao-diện)
11. [Tham số cấu hình](#11-tham-số-cấu-hình)
12. [Kiểm thử và kết quả](#12-kiểm-thử-và-kết-quả)
13. [Hạn chế đã biết và hướng phát triển](#13-hạn-chế-đã-biết-và-hướng-phát-triển)
14. [Hướng dẫn vận hành nhanh](#14-hướng-dẫn-vận-hành-nhanh)

---

## 1. Tổng quan sản phẩm

### 1.1. Bài toán
Tai nạn do tài xế buồn ngủ, mất tập trung là nguyên nhân phổ biến khi lái xe đường dài. Sản phẩm là một ứng dụng desktop chạy trên máy tính có webcam, **theo dõi khuôn mặt tài xế theo thời gian thực** và **cảnh báo bằng âm thanh + giọng nói tiếng Việt + hình ảnh** khi phát hiện dấu hiệu nguy hiểm.

### 1.2. Chức năng chính

| # | Chức năng | Mô tả |
|---|---|---|
| F1 | Phát hiện **buồn ngủ** | Mắt nhắm / lim dim kéo dài, gật gù. Cảnh báo 2 mức: nhẹ (≥ 1 s) và nguy hiểm (≥ 2 s). |
| F2 | Phát hiện **ngáp** | Há miệng to liên tục ≥ 1 s, phân biệt với nói chuyện / cười. |
| F3 | Phát hiện **mất tập trung** | Quay đầu sang bên (\|yaw\| > ~25°) liên tục ≥ 2 s → nhắc "Hãy nhìn về phía trước". |
| F4 | Phát hiện **không thấy khuôn mặt** | Mất mặt khỏi khung hình ≥ 1,5 s → cảnh báo. |
| F5 | **Nhận diện tài xế** | Nhận ra tài xế đã đăng ký bằng khuôn mặt (SFace), tự nạp hồ sơ cá nhân, tự đổi hồ sơ khi người khác ngồi lái. |
| F6 | **Hiệu chỉnh cá nhân** | Đo "mắt mở bình thường" của từng người (8 s) để chuẩn hoá đặc trưng. |
| F7 | **Lưu trữ** | Ghi người dùng, phiên lái, sự kiện cảnh báo, mẫu dữ liệu vào SQLite. |
| F8 | **Thu thập & huấn luyện** | Thu dữ liệu từ webcam hoặc dataset công khai (YawDD, NTHU-DDD), huấn luyện model riêng. |
| F9 | **Kiểm thử tự động** | Chạy 11 kịch bản chuẩn, tính accuracy/precision/recall/F1, độ trễ, báo nhầm/phút. |

### 1.3. Trạng thái đầu ra
Hệ thống phân loại mỗi khung hình vào **5 trạng thái** (`detector.py`):

| Mã | Hằng số | Tên nội bộ | Hiển thị |
|---|---|---|---|
| -1 | `NO_FACE` | `khong_thay_mat` | Không thấy mặt |
| 0 | `ALERT` | `tinh_tao` | Tỉnh táo ✓ |
| 1 | `DROWSY` | `buon_ngu` | BUỒN NGỦ ⚠ |
| 2 | `YAWN` | `ngap` | ĐANG NGÁP |
| 3 | `AWAY` | `nhin_cho_khac` | Đang nhìn chỗ khác |

Và **4 loại sự kiện cảnh báo** (`etype`): `drowsy` (mức 1 hoặc 2), `yawn`, `distracted`, `no_face` (mức 1).

---

## 2. Công nghệ sử dụng

| Thành phần | Thư viện / Model | Vai trò |
|---|---|---|
| Ngôn ngữ | Python 3 | Toàn bộ hệ thống |
| Thu hình, vẽ | `opencv-python` | Đọc webcam/video, vẽ overlay, `FaceRecognizerSF` |
| Mốc khuôn mặt | `mediapipe>=0.10.30` — **FaceLandmarker (Tasks API)** | 478 landmark 3D, 52 blendshape (`eyeBlinkLeft/Right`, `jawOpen`, `mouthFunnel`, `mouthSmile…`, `mouthClose`), ma trận biến đổi khuôn mặt (→ yaw thật) |
| Nhận diện khuôn mặt | **SFace** (`face_recognition_sface_2021dec.onnx`, OpenCV Zoo) | Vector đặc trưng 128 chiều, so khớp cosine |
| Học máy | `scikit-learn` — `ExtraTreesClassifier` | Model frame (7 đặc trưng) và model window (18 đặc trưng) |
| Dữ liệu | `numpy<2`, `pandas`, `joblib` | Xử lý mảng, xuất CSV, lưu model |
| CSDL | `sqlite3` (chuẩn Python) | `monitor.db` |
| Âm thanh | `pygame` (beep tự sinh), `pyttsx3` (TTS tiếng Việt, offline) | Cảnh báo |
| Chữ tiếng Việt trên ảnh | `pillow` + font Windows (Arial/Tahoma/Segoe UI) | OpenCV không vẽ được Unicode |

Các model tải tự động lần chạy đầu:
- `face_landmarker.task` (~50 MB) → thư mục tạm của hệ điều hành.
- `face_recognition_sface_2021dec.onnx` (~37 MB) → `models/`.

---

## 3. Cấu trúc mã nguồn

```
driver-drowsiness/
├── app.py               (333 dòng)  Ứng dụng giám sát real-time — điểm vào chính
├── detector.py          (254)       Bộ quyết định trạng thái + mức cảnh báo (dùng chung app/evaluate)
├── features.py          (251)       FaceTracker (MediaPipe), trích xuất & chuẩn hoá đặc trưng, hiệu chỉnh
├── face_id.py           (111)       Nhận diện tài xế bằng SFace + vẽ khung mặt/mắt
├── db.py                (150)       Lớp truy cập SQLite: schema, migrate, CRUD
├── enroll.py            (75)        Đăng ký khuôn mặt tài xế + hiệu chỉnh
├── collect_data.py      (79)        Thu dữ liệu có nhãn từ webcam
├── train.py             (130)       Huấn luyện model_frame / model_window
├── ingest_yawdd.py      (281)       Nạp dataset video YawDD (đa tiến trình)
├── ingest_nthu.py       (273)       Nạp dataset NTHU-DDD (ảnh hoặc video + nhãn)
├── evaluate.py          (324)       Kiểm thử theo kịch bản, xuất báo cáo Markdown
├── sql.py               (22)        Chạy câu SQL nhanh trên monitor.db (hỗ trợ kiểm thử)
├── run_app.bat                      Kích hoạt .venv và chạy app.py
├── requirements.txt
├── model_window.joblib              Model cửa sổ (đã train)
├── model_frame.joblib               Model từng frame (đã train, không commit — .gitignore)
├── monitor.db                       CSDL vận hành (không commit — .gitignore)
├── monitor_backup_truoc_kiem_thu.db Bản sao CSDL trước khi kiểm thử
├── dataset_frames.csv / dataset_windows.csv   Dataset xuất ra bởi train.py
├── models/                          SFace ONNX
├── eval_results/                    Kết quả kiểm thử (frames.csv + report.md mỗi lần)
└── docs/report/                     Báo cáo đồ án (chương 1–3, phụ lục) + script kiểm thử nhóm B
```

Tổng mã nguồn Python lõi: **~2.300 dòng**.

### 3.1. Sơ đồ phụ thuộc giữa các module

```mermaid
graph LR
    app[app.py] --> detector
    app --> features
    app --> face_id
    app --> db
    evaluate[evaluate.py] --> detector
    evaluate --> features
    evaluate --> face_id
    evaluate --> db
    enroll[enroll.py] --> face_id
    enroll --> features
    enroll --> db
    collect[collect_data.py] --> features
    collect --> db
    train[train.py] --> features
    train --> db
    yawdd[ingest_yawdd.py] --> features
    yawdd --> db
    nthu[ingest_nthu.py] --> features
    nthu --> db
    detector --> features
```

`features.py` và `db.py` là hai module nền tảng; `detector.py` là "bộ não" được **dùng chung** giữa `app.py` và `evaluate.py`, nên kết quả kiểm thử phản ánh đúng hành vi của app.

---

## 4. Kiến trúc tổng thể

```mermaid
flowchart TB
    subgraph Input
        CAM[Webcam / Video]
        DS[(Dataset YawDD / NTHU)]
    end

    subgraph Perception["Tầng nhận thức (features.py, face_id.py)"]
        MP[MediaPipe FaceLandmarker<br/>478 landmark + blendshape + ma trận]
        RAW[raw_features<br/>EAR, MAR, pitch, roll, yaw, blink, jaw]
        NORM[normalize theo baseline cá nhân]
        SF[SFace embedding 128-D]
    end

    subgraph Decision["Tầng quyết định (detector.py)"]
        ML[Model window / frame<br/>ExtraTrees]
        RULE[Luật MediaPipe]
        FUSE[Hợp nhất + làm mượt + hysteresis<br/>+ bộ đếm thời gian]
    end

    subgraph Output
        UI[Overlay OpenCV + chữ Việt]
        SND[Beep pygame]
        TTS[Giọng nói pyttsx3]
        DB[(monitor.db)]
    end

    CAM --> MP --> RAW --> NORM --> FUSE
    NORM --> ML --> FUSE
    NORM --> RULE --> FUSE
    MP --> SF -->|tên tài xế| DB
    FUSE --> UI & SND & TTS
    FUSE -->|sự kiện| DB
    DS --> MP
    NORM -->|mẫu có nhãn| DB
    DB -->|train.py| ML
```

Ý tưởng cốt lõi: **kết hợp 2 nguồn tri thức**
1. **Model có sẵn của MediaPipe** (Google đã huấn luyện, không cần dữ liệu riêng): điểm nhắm mắt, điểm há miệng, góc quay đầu thật — ổn định với nhiều khuôn mặt và góc nhìn.
2. **Model riêng** (ExtraTrees) học từ dữ liệu webcam / dataset — bắt được mẫu hình theo thời gian (PERCLOS, tần suất chớp, thời lượng há miệng).

Khi chưa có model riêng, hệ thống vẫn chạy được ở chế độ `rule` chỉ với MediaPipe.

---

## 5. Chi tiết từng module

### 5.1. `features.py` — Trích xuất đặc trưng

**Hằng số quan trọng**

| Hằng | Giá trị | Ý nghĩa |
|---|---|---|
| `WIN` | 45 | Số frame mỗi cửa sổ (~1,5–2 s) |
| `YAW_AWAY` | 0,25 | \|yaw\| > 0,25 (≈ 25°) = đang quay mặt |
| `YAW_ONE_EYE` | 0,12 | \|yaw\| > 0,12 → chỉ tin con mắt gần camera |
| `BLINK_CLOSED` | 0,5 | điểm nhắm mắt > 0,5 = mắt nhắm |
| `JAW_OPEN` | 0,38 | điểm há miệng > 0,38 = miệng há to |
| `MAR_YAWN` | 0,45 | MAR > 0,45 = miệng mở dọc rõ (ngáp) |

**Lớp `FaceTracker`**
- Ưu tiên **MediaPipe Tasks API** (`FaceLandmarker`, `num_faces=1`, bật blendshape + ma trận biến đổi). Nếu lỗi → dự phòng **legacy `face_mesh`** (không có blendshape, dùng EAR).
- `landmarks(frame)` trả mảng `(478, 3)` toạ độ pixel (x, y, z) và ghi `self.extras`:
  - `blink_l`, `blink_r` ← `eyeBlinkLeft/Right`
  - `jaw` ← `jawOpen` **đã hiệu chỉnh**: cộng thêm `0.18 × funnel` khi miệng tròn (đặc trưng ngáp); nhân giảm khi `mouthClose > 0.35` (mím môi) hoặc khi cười (`smile > 0.30`) — giảm báo nhầm ngáp khi cười/nói.
  - `yaw_deg` ← `atan2(R[0,2], R[2,2])` từ ma trận xoay.

**`raw_features(pts, extras)` → vector 7 phần tử** `[EAR, MAR, pitch, roll, yaw, blink, jaw]`
- **EAR** (Eye Aspect Ratio) tính 3D trên 6 điểm mỗi mắt; khi quay đầu (\|yaw\| > 0,12) chỉ lấy mắt có độ rộng 2D lớn hơn (mắt gần camera).
- **blink**: trung bình 2 mắt; khi quay đầu lấy `min(bl, br)` (mắt "mở hơn") vì mắt phía xa bị che — buồn ngủ thật thì cả hai đều nhắm nên vẫn bắt được.
- **MAR** (Mouth Aspect Ratio) trên 8 điểm môi.
- **pitch**: vị trí mũi so với trung điểm 2 mắt, chia chiều cao mặt (tương đối cho gật đầu).
- **roll**: góc nghiêng đường nối 2 khoé mắt (độ).
- **yaw**: `yaw_deg / 100`; nếu không có ma trận thì ước lượng từ vị trí mũi giữa 2 má.

**`calibrate_from(raws)` → baseline** `{ear: P80 của EAR, pitch: median, blink: median (kẹp 0..0,6)}` — ưu tiên các frame nhìn thẳng.

**`normalize(raw, base)` → vector `n`** `[ear_n, mar, dpitch, roll, yaw, blink_n, jaw]`
- `ear_n = EAR / base.ear`
- `blink_n`: trừ mức nền `base.blink` rồi co giãn về 0..1; khi nhìn gần thẳng lấy `max(blink_mp, 0.85 × blink_ear)` để bắt cả lim dim. Không có blendshape → suy từ EAR.
- `jaw`: `max(jawOpen, jaw_mar × hệ số)`; không có blendshape → suy từ MAR.
- `dpitch = pitch − base.pitch`

**`window_features(w)` → 18 đặc trưng cửa sổ** (xem [mục 8.2](#82-đặc-trưng-cửa-sổ-18-chiều)).

**`run_calibration(cap, tracker, seconds=8)`**: hiển thị hướng dẫn "Nhìn thẳng vào camera, mắt mở to", thu frame 8 s; cần ≥ 10 frame có mặt, nếu không ném `RuntimeError`.

### 5.2. `detector.py` — Bộ quyết định
Trình bày chi tiết ở [mục 9](#9-bộ-quyết-định-trạng-thái-detector). Gồm:
- `rule_predict(f)` — luật trên 18 đặc trưng cửa sổ.
- `load_model()` — chọn chế độ `window` > `frame` > `rule`; bỏ model cũ khác số đặc trưng; ép `n_jobs = 1` (dự đoán từng mẫu nhanh hơn ~4–5 lần).
- `add_detector_args(ap)` — khai báo 13 tham số CLI dùng chung.
- Lớp `Detector` với `update(n, now)`, `no_face(now)`, `reset()`.

### 5.3. `face_id.py` — Nhận diện tài xế
- Dùng **landmark MediaPipe** để dựng 5 điểm căn chỉnh dạng YuNet (2 mắt, mũi, 2 khoé miệng) → `alignCrop` → `feature` → chuẩn hoá L2 → vector 128-D. Không cần model dò mặt riêng.
- `identify(emb, gallery)`: với mỗi tài xế, điểm = **trung bình cosine top-3** mẫu khớp nhất; chọn người cao nhất; chấp nhận nếu ≥ `MATCH_THRESH = 0.363` (ngưỡng khuyến nghị của OpenCV), ngược lại là "Người lạ".
- `try_load()` trả `None` nếu không tải được model → app vẫn chạy, chỉ tắt nhận diện.
- `draw_face()`: khung mặt + nhãn tên, viền 2 mắt + khung quanh mắt (**xanh = mở, đỏ = nhắm**), chấm mống mắt (landmark 468, 473).

### 5.4. `db.py` — Truy cập dữ liệu
Schema ở [mục 6](#6-cơ-sở-dữ-liệu). Các hàm:

| Hàm | Chức năng |
|---|---|
| `connect()` | Mở `monitor.db` (cạnh file mã nguồn), migrate, tạo bảng nếu thiếu |
| `_migrate()` | Nâng cấp DB cũ: `drivers → users`, `driver_id → user_id`, thêm cột mới |
| `get_user(name)` | Lấy hoặc tạo người dùng |
| `get_baseline / save_baseline` | Đọc/ghi baseline; baseline có `base_ver ≠ 3` coi như không có → buộc hiệu chỉnh lại |
| `new_session / end_session` | Mở/đóng phiên |
| `end_session_fresh(sid)` | Đóng phiên bằng **kết nối riêng** (an toàn khi gọi từ luồng xử lý tín hiệu console), chỉ ghi nếu `ended IS NULL` |
| `add_samples / sample_row` | Ghi mẫu theo lô |
| `add_event` | Ghi sự kiện cảnh báo |
| `add_faces / load_gallery` | Lưu/tải embedding khuôn mặt (BLOB float32) |

### 5.5. Các script còn lại
| Script | Tóm tắt |
|---|---|
| `app.py` | Ứng dụng chính — [luồng 7.1](#71-luồng-giám-sát-real-time-apppy) |
| `enroll.py` | Đăng ký khuôn mặt — [luồng 7.2](#72-luồng-đăng-ký-tài-xế-enrollpy) |
| `collect_data.py` | Thu dữ liệu webcam — [luồng 7.3](#73-luồng-thu-thập-dữ-liệu-webcam-collect_datapy) |
| `ingest_yawdd.py` | Nạp YawDD — [luồng 7.4](#74-luồng-nạp-dataset-yawdd-ingest_yawddpy) |
| `ingest_nthu.py` | Nạp NTHU-DDD — [luồng 7.5](#75-luồng-nạp-dataset-nthu-ddd-ingest_nthupy) |
| `train.py` | Huấn luyện — [luồng 7.6](#76-luồng-huấn-luyện-trainpy) |
| `evaluate.py` | Kiểm thử — [luồng 7.7](#77-luồng-kiểm-thử-evaluatepy) |
| `sql.py` | `python sql.py "SELECT ..."` — in kết quả dạng bảng (đường dẫn `monitor.db` tương đối, cần chạy tại thư mục dự án) |
| `run_app.bat` | `cd` về thư mục dự án → kích hoạt `.venv` → `python app.py %*` → dừng chờ phím |

---

## 6. Cơ sở dữ liệu

File: `monitor.db` (SQLite).

```mermaid
erDiagram
    users ||--o{ sessions : "có"
    users ||--o{ faces : "có"
    sessions ||--o{ samples : "chứa"
    sessions ||--o{ events : "chứa"

    users {
        INTEGER id PK
        TEXT name UK
        REAL base_ear
        REAL base_pitch
        REAL base_blink
        INTEGER base_ver
        REAL created
    }
    sessions {
        INTEGER id PK
        INTEGER user_id FK
        TEXT kind
        REAL started
        REAL ended
    }
    samples {
        INTEGER id PK
        INTEGER session_id FK
        REAL t
        REAL ear_n
        REAL mar
        REAL dpitch
        REAL roll
        REAL yaw
        REAL blink
        REAL jaw
        INTEGER label
    }
    events {
        INTEGER id PK
        INTEGER session_id FK
        REAL t
        TEXT type
        INTEGER level
        REAL score
    }
    faces {
        INTEGER id PK
        INTEGER user_id FK
        BLOB emb
        REAL created
    }
```

**Quy ước giá trị**
- `sessions.kind`: `monitor` (app), `collect` (thu webcam), `yawdd:<subj>:<action>:<stem>[#i]`, `nthu_img:<nhóm>`, `nthu_vid:<file>`.
- `samples.label`: 0 = tỉnh táo, 1 = buồn ngủ, 2 = ngáp. `blink = NULL` là dữ liệu cũ (trước khi có blendshape) → `train.py` bỏ qua.
- `events.type`: `drowsy` / `yawn` / `distracted` / `no_face`; `level` 1 hoặc 2; `score` = độ tin cậy hiển thị.
- `faces.emb`: 128 × float32 = 512 byte.
- Thời gian lưu dạng Unix timestamp (giây).
- Chỉ mục: `idx_samples_session` trên `samples(session_id)`.

**Thống kê hiện tại**

| Bảng | Số dòng | Ghi chú |
|---|---|---|
| users | 7 | `khach`, `le_anh_tu`, `leanhtu`, `ten_ban`, `user1`, `vu_duc_Huy_Hoang`, `yawdd_dataset` |
| sessions | 519 | 488 `yawdd`, 30 `monitor`, 1 `collect` |
| samples | 126.523 | nhãn 0: 104.178 · nhãn 1: 1.241 · nhãn 2: 21.104 |
| events | 96 | drowsy-1: 45 · drowsy-2: 11 · yawn: 24 · no_face: 10 · distracted: 6 |
| faces | 30 | |

---

## 7. Các luồng xử lý

### 7.1. Luồng giám sát real-time (`app.py`)

#### 7.1.1. Khởi động

```mermaid
flowchart TD
    A[Khởi động app.py] --> B[Khởi tạo TTS pyttsx3<br/>chọn giọng 'vi' nếu có]
    B --> C[Nạp font Unicode<br/>Arial / Tahoma / Segoe / Times]
    C --> D[Đọc tham số CLI]
    D --> E[pygame.mixer + tạo 2 beep<br/>700 Hz 0,3s / 1400 Hz 0,7s]
    E --> F[db.connect]
    F --> G[load_model: window > frame > rule]
    G --> H[Mở camera + FaceTracker]
    H --> I{--no-faceid?}
    I -- Không --> J[FID.try_load + load_gallery]
    I -- Có --> K
    J --> K{--user được chỉ định?}
    K -- Có --> M[user_name = --user]
    K -- Không --> L{Gallery có dữ liệu?}
    L -- Có --> L2[identify_driver 3 giây<br/>bỏ phiếu, cần ≥ 60% đồng thuận]
    L -- Không --> L3[user = 'khach']
    L2 -->|nhận ra| M
    L2 -->|không| L3
    L3 --> N
    M --> N[db.get_user]
    N --> O{Có baseline hợp lệ<br/>base_ver = 3 và không --recalibrate?}
    O -- Không --> P[run_calibration 8s → save_baseline]
    O -- Có --> Q
    P --> Q[Tạo Detector, mở phiên 'monitor']
    Q --> R[Đăng ký atexit + SetConsoleCtrlHandler<br/>để luôn đóng phiên]
    R --> S[Vòng lặp chính]
```

#### 7.1.2. Vòng lặp chính (mỗi frame)

```mermaid
flowchart TD
    A[cap.read] -->|thất bại| Z[Thoát]
    A --> B[tracker.landmarks]
    B -->|Không có mặt| C[det.no_face now]
    B -->|Có mặt| D[raw_features]
    D --> E{FaceID bật, đã ≥ 1s từ lần trước,<br/>và nhìn thẳng abs yaw < 0,2?}
    E -- Có --> F[Nhận diện lại → name_votes 5, switch_votes 3]
    F --> G{3 lần liên tiếp là tài xế khác<br/>đã có baseline, không ép --user?}
    G -- Có --> H[Đóng phiên cũ, nạp hồ sơ mới,<br/>phiên mới, det.reset, nói 'Xin chào ...']
    G -- Không --> I
    H --> I
    E -- Không --> I[normalize → det.update]
    I --> J[Vẽ khung mặt + tên + viền mắt<br/>+ dòng chỉ số blink/jaw/MAR/pitch/yaw]
    C --> K
    J --> K{Mức cảnh báo tăng hoặc đổi loại?}
    K -- Có --> L[db.add_event<br/>ngáp: tối đa 1 lần / 5s]
    K -- Không --> M
    L --> M{level > 0?}
    M -- Có --> N[Beep: mức 2 mỗi 0,7s · mức 1 mỗi 2s]
    N --> O[TTS theo loại, cooldown 4s]
    O --> P[Viền màu + dải cảnh báo chữ Việt]
    M -- Không --> Q
    P --> Q[Thanh trạng thái trên cùng:<br/>chế độ, trạng thái, % tin cậy]
    Q --> R[imshow + waitKey]
    R -->|q hoặc đóng cửa sổ| Z
    R -->|c| S[Hiệu chỉnh lại + det.reset]
    R --> A
    S --> A
    Z --> Z2[end_session, giải phóng camera]
```

**Cơ chế đảm bảo đóng phiên** (kiểm thử TC-22 đạt): đóng bằng `q`, bấm nút X cửa sổ ảnh (`WND_PROP_VISIBLE < 1`), `atexit`, và trên Windows bắt sự kiện đóng cửa sổ console / log off / shutdown qua `SetConsoleCtrlHandler` → `end_session_fresh`.

### 7.2. Luồng đăng ký tài xế (`enroll.py`)

```mermaid
sequenceDiagram
    actor U as Tài xế
    participant E as enroll.py
    participant MP as MediaPipe
    participant SF as SFace
    participant DB as monitor.db

    E->>DB: get_user(--user), load_gallery (trừ chính người này)
    loop 10 giây, 5 bước hướng dẫn
        E-->>U: "Nhìn THẲNG / Xoay TRÁI / PHẢI / Ngẩng LÊN / Cúi XUỐNG"
        E->>MP: landmarks(frame)
        alt có mặt và ≥ 0,3s từ mẫu trước
            E->>SF: embed(frame, pts)
            SF-->>E: vector 128-D
        end
    end
    alt < 8 mẫu
        E-->>U: Báo lỗi, thoát (không lưu gì)
    else đủ mẫu
        E->>E: Trung bình embedding → identify với gallery
        opt giống tài xế khác
            E-->>U: "!! Chú ý: giống tài xế 'X' (điểm s)"
        end
        E->>DB: add_faces (ghi đè, hoặc thêm nếu --add)
        E->>U: run_calibration 8 giây
        E->>DB: save_baseline
    end
```

### 7.3. Luồng thu thập dữ liệu webcam (`collect_data.py`)

```mermaid
stateDiagram-v2
    [*] --> HieuChinh: chưa có baseline / --recalibrate
    [*] --> TamDung: đã có baseline
    HieuChinh --> TamDung
    TamDung --> DangGhi: SPACE (tạo phiên 'collect' mới)
    DangGhi --> TamDung: SPACE (flush buffer, đóng phiên)
    DangGhi --> DangGhi: mỗi frame có mặt → buffer (flush mỗi 100 mẫu)
    TamDung --> TamDung: phím 0/1/2 đổi nhãn
    DangGhi --> DangGhi: phím 0/1/2 đổi nhãn
    TamDung --> HieuChinh: c
    DangGhi --> [*]: q (flush + đóng phiên)
    TamDung --> [*]: q
```

Mỗi lần bật/tắt ghi là **một phiên liên tục** — cần thiết để `train.py` tạo cửa sổ trượt mà không trộn dữ liệu giữa các lần ghi. Màn hình gợi ý khi nhãn 0: "mắt MỞ, quay đầu trái/phải, nhìn gương, nhìn xuống, nhìn lên" để model học *quay mặt ≠ buồn ngủ*.

### 7.4. Luồng nạp dataset YawDD (`ingest_yawdd.py`)

```mermaid
flowchart TD
    A[Duyệt --root tìm .avi/.mp4/.mov/.mkv] --> B[parse_video_info<br/>subset dash/mirror, subj F/M+số, action]
    B --> C{--dry-run?}
    C -- Có --> C1[In thống kê, dừng]
    C -- Không --> D[User 'yawdd_dataset'; --rebuild thì xoá dữ liệu cũ]
    D --> E[Bỏ qua video đã có trong DB theo 'kind']
    E --> F[ProcessPoolExecutor, mỗi worker 1 FaceTracker]
    F --> G{subset}
    G -- Mirror Normal/Talking --> H[Tối đa 450 frame,<br/>baseline từ chính video → nhãn 0]
    G -- Mirror Yawning --> I[Baseline từ frame 'miệng khép'<br/>mask = jaw ≥ 0,38 hoặc MAR ≥ 0,45<br/>find_segments ≥ 0,8s → nhãn 2]
    G -- Dash --> J[Đoạn ngáp ≥ 1,0s → nhãn 2<br/>Đoạn bình thường xa ngáp ±1,2s,<br/>≥ 2s, ≥ 45 frame → nhãn 0 trong ngân sách 450]
    H & I & J --> K[save_segment: mỗi đoạn = 1 phiên,<br/>t = now + thời điểm trong video]
```

Điểm hay: **tự động cắt đúng đoạn đang ngáp** bằng MediaPipe thay vì gán nhãn cả video "Yawning" (vốn phần lớn thời gian là lái bình thường), tránh nhãn sai.

### 7.5. Luồng nạp dataset NTHU-DDD (`ingest_nthu.py`)

```mermaid
flowchart TD
    A[--root] --> B{--dry-run?}
    B -- Có --> B1[Đếm ảnh/video, đoán nhãn theo tên thư mục,<br/>liệt kê thư mục không đoán được, nhóm subject]
    B -- Không --> C{Có ảnh?}
    C -- Có --> D[guess_label: từ khoá phủ định kiểm tra TRƯỚC<br/>'nondrowsy' → 0, 'yawn' → 2, 'drowsy' → 1<br/>hoặc --map map.json]
    D --> E[Nhóm theo subject; nếu chỉ 1 nhóm → nhóm theo nhãn<br/>áp --stride, --max-per-group]
    E --> F[Baseline từ ảnh nhãn 0 của nhóm → normalize<br/>phiên 'nthu_img:nhóm']
    C --> G{Có video?}
    G -- Có --> H[Tìm file nhãn .txt/.csv/.lab cùng tên<br/>hoặc file có 'label' trong thư mục]
    H --> I[Nhãn theo frame: ≥1 → 1, còn lại 0<br/>phiên 'nthu_vid:đường dẫn']
```

> Phiên `nthu_img` **không** dùng để tạo cửa sổ thời gian (ảnh rời rạc không có thứ tự thật), chỉ dùng cho model frame.

### 7.6. Luồng huấn luyện (`train.py`)

```mermaid
flowchart TD
    A[Đọc samples JOIN sessions JOIN users] --> B[Bỏ mẫu blink NULL - dữ liệu cũ]
    B --> C[Xuất dataset_frames.csv, in phân bố nhãn & nguồn]
    C --> D[Kiểm tra nhãn hợp lý:<br/>blink TB nhãn 1 phải > nhãn 0 + 0,1]
    D --> E[MODEL FRAME<br/>X = 7 đặc trưng frame]
    E --> E1[ExtraTrees 300 cây, min_leaf 2<br/>sample_weight balanced]
    E1 --> E2{≥ 3 phiên?}
    E2 -- Có --> E3[GroupShuffleSplit 80/20 theo phiên → báo cáo]
    E2 --> E4[Fit toàn bộ → model_frame.joblib]
    D --> F[MODEL WINDOW<br/>bỏ phiên nthu_img]
    F --> F1[Cửa sổ trượt 45 frame, bước 5<br/>giữ cửa sổ có ≥ 80% cùng nhãn]
    F1 --> F2[Xuất dataset_windows.csv]
    F2 --> F3[ExtraTrees 400 cây, balanced<br/>'mẫu khó': nhãn 0 & away_frac > 0,2 → trọng số ×2]
    F3 --> F4{≥ 3 phiên?}
    F4 -- Có --> F5[GroupShuffleSplit 75/25 → báo cáo + ma trận nhầm lẫn]
    F4 --> F6[Fit toàn bộ, in top-5 đặc trưng quan trọng<br/>→ model_window.joblib]
```

Chia train/test **theo phiên** (GroupShuffleSplit) để tránh rò rỉ dữ liệu giữa các frame liền kề của cùng một video.

### 7.7. Luồng kiểm thử (`evaluate.py`)

```mermaid
flowchart TD
    A[Chọn kịch bản --only] --> B[Nạp model, baseline, gallery]
    B --> C[Với mỗi kịch bản]
    C --> D[det.reset]
    D --> E[3s CHUẨN BỊ: hiện hướng dẫn]
    E --> F[GHI N giây: mỗi frame lưu<br/>expect, pred, raw_pred, level, etype, scored, id_ok]
    F -->|s| G[Bỏ qua]
    F -->|r| D
    F -->|q| H
    F -->|hết giờ| C
    G --> C
    C -->|hết kịch bản| H[frames.csv]
    H --> I[write_report → report.md<br/>accuracy, phát hiện, báo nhầm/phút,<br/>độ trễ, P/R/F1, ma trận nhầm lẫn, Face ID]
    J[--summary] --> K[Gộp mọi frames.csv → _TONG_HOP/report.md]
```

Frame trong `grace` giây đầu của kịch bản **không chấm điểm** (thời gian chuyển trạng thái hợp lệ). Kịch bản **Đạt** khi: cảnh báo đúng yêu cầu (có cảnh báo bắt buộc / không có báo nhầm buồn ngủ) **và** độ chính xác frame ≥ 80%.

---

## 8. Đặc trưng và mô hình học máy

### 8.1. Đặc trưng frame (7 chiều)
`ear_n, mar, dpitch, roll, yaw, blink, jaw` — xem [5.1](#51-featurespy--trích-xuất-đặc-trưng).

### 8.2. Đặc trưng cửa sổ (18 chiều)

| Nhóm | Đặc trưng | Công thức trên cửa sổ |
|---|---|---|
| Mắt (EAR) | `ear_mean`, `ear_min`, `ear_std`, `closed_frac` | mean, min, std, tỉ lệ `ear_n < 0,75` |
| Miệng (MAR) | `mar_mean`, `mar_max`, `yawn_frac` | mean, max, tỉ lệ `MAR > 0,45` |
| Đầu | `pitch_mean`, `pitch_min`, `roll_abs` | mean, min dpitch, mean \|roll\| |
| Hướng nhìn | `yaw_abs_mean`, `yaw_abs_max`, `away_frac` | mean/max \|yaw\|, tỉ lệ \|yaw\| > 0,25 |
| Nhắm mắt (MediaPipe) | `blink_mean`, `blink_max`, `blink_closed_frac` | mean, max, tỉ lệ `blink > 0,5` (≈ **PERCLOS**) |
| Há miệng (MediaPipe) | `jaw_max`, `jaw_frac` | max, tỉ lệ `jaw > 0,38` |

### 8.3. Model hiện có

| File | Thuật toán | Số đặc trưng | Lớp đã học | Dữ liệu |
|---|---|---|---|---|
| `model_window.joblib` | ExtraTrees, 400 cây | 18 | **{0, 2}** | 20.845 cửa sổ (0: 18.722 · 2: 2.123) |
| `model_frame.joblib` | ExtraTrees, 300 cây | 7 | **{0, 2}** | 124.223 frame (0: 103.759 · 2: 20.464) |

> **Lưu ý quan trọng:** ở lần huấn luyện gần nhất, dữ liệu chủ yếu từ YawDD nên model chỉ học **Tỉnh táo vs Ngáp**. Trạng thái **Buồn ngủ** hiện do **MediaPipe + luật** trong `Detector` đảm nhiệm (blink trung bình, gật đầu). Đây là thiết kế có chủ đích (`train.py` in ghi chú khi thiếu nhãn 1). CSDL hiện đã có 1.241 mẫu nhãn 1 — có thể train lại để model học thêm lớp buồn ngủ.

### 8.4. Luật dự phòng `rule_predict` (chế độ `rule`)
Thứ tự ưu tiên:
1. `away_frac > 0,35` → ALERT (đang quay mặt, không xét buồn ngủ).
2. `jaw_frac > 0,45` hoặc (`yawn_frac > 0,45` và `jaw_max > 0,32`) → YAWN.
3. `blink_closed_frac > 0,55` → DROWSY.
4. `pitch_mean < −0,13` và (`blink_closed_frac > 0,30` hoặc `blink_mean > 0,4`) → DROWSY (gật đầu + lim dim).
5. Còn lại → ALERT.

---

## 9. Bộ quyết định trạng thái (Detector)

`Detector.update(n, now)` nhận vector đã chuẩn hoá và thời điểm hiện tại, trả về
`{status, raw_status, level, etype, conf, yawn, closed}`.

### 9.1. Các bộ nhớ đệm

| Bộ đệm | Kích thước | Dùng cho |
|---|---|---|
| `win` | 45 frame | Cửa sổ đặc trưng (bắt đầu dự đoán khi đủ `MIN_WIN = 15` frame ≈ 0,5 s) |
| `vote` | 7 | Bỏ phiếu dự đoán ở chế độ `frame` |
| `blink_hist`, `mouth_hist` | 8 | Trung bình trượt blink / MAR / jaw |
| `status_hist` | `smooth_frames` (10) | Làm mượt trạng thái hiển thị |
| `disp_n` | EMA α = 0,25 | Chỉ số hiển thị trên màn hình |

### 9.2. Thuật toán từng frame

```mermaid
flowchart TD
    A[n, now] --> B[Hysteresis yaw:<br/>vào AWAY ở 0,25, thoát ở 0,20]
    B --> C[Cập nhật blink_avg, mar_avg, jaw_avg]
    C --> D[eye_closed_since: đặt khi blink > 0,45,<br/>xoá khi blink_avg < 0,35]
    D --> E["(1) Dự đoán model: window / frame / rule"]
    E --> F["(2) NGÁP: miệng há (tức thời hoặc trung bình)<br/>→ yawn_since; khép > 0,35s → xoá"]
    F --> G{pred=YAWN nhưng miệng khép?}
    G -- Có --> G1[Phủ quyết → ALERT]
    G -- Không --> G2{Há liên tục ≥ yawn_after 1s?}
    G2 -- Có --> G3[pred = YAWN]
    G1 & G2 & G3 --> H["(3) Veto: pred=DROWSY nhưng blink_avg < 0,25<br/>và không cúi đầu → ALERT"]
    H --> I{Đang quay mặt?}
    I -- Có --> I1[DROWSY → ALERT<br/>quay ≥ 2s → mức 1 'distracted']
    I -- Không --> I2{Không đang ngáp và<br/>blink_avg > 0,5 hoặc cúi + blink_avg > 0,36?}
    I2 -- Có --> I3[pred = DROWSY]
    I1 & I2 & I3 --> J["(4) Bộ đếm buồn ngủ: bad_since<br/>(lấy mốc nhắm mắt thật sớm nhất)<br/>mở mắt > release_after 0,4s mới huỷ"]
    J --> K[dur ≥ 2s → mức 2 · dur ≥ 1s → mức 1 'drowsy']
    K --> L[raw_status = AWAY nếu quay mặt và không ngáp]
    L --> M[Làm mượt: đổi status khi trạng thái mới<br/>chiếm ≥ 60% trong 10 frame]
    M --> N{Chưa có cảnh báo và đang ngáp?}
    N -- Có --> N1[mức 1 'yawn']
    N --> O[_set_level: giữ cảnh báo tối thiểu hold_alert 1,5s]
```

### 9.3. Các cơ chế chống báo nhầm & chống "nháy chữ"

| Cơ chế | Mục đích |
|---|---|
| **Làm mượt bỏ phiếu** (10 frame, 60%) | Trạng thái hiển thị không nhảy liên tục |
| **Hysteresis yaw** (0,25 vào / 0,20 ra) | Không chập chờn giữa "nhìn chỗ khác" và "tỉnh táo" ở góc biên |
| **release_after** 0,4 s | Mắt mở lại thoáng qua không reset bộ đếm buồn ngủ |
| **hold_alert** 1,5 s | Cảnh báo đã bật không tắt-bật liên tục; mức cao hơn được ghi đè ngay |
| **Open-veto** (blink_avg < 0,25) | Model báo buồn ngủ nhưng MediaPipe thấy mắt mở rõ → bỏ |
| **Quay mặt ≠ buồn ngủ** | Khi \|yaw\| lớn, mắt phía xa bị che → không kết luận buồn ngủ |
| **Ngáp không ép buồn ngủ** | Ngáp thường nheo mắt tự nhiên |
| **Phủ quyết ngáp** khi miệng khép | Tránh nhầm nói chuyện thành ngáp |
| **Hiệu chỉnh jaw** (cười, mím môi, miệng tròn) | Ở tầng `FaceTracker` |
| **no_face chỉ reset sau 0,5 s** | 1 frame mất mặt (nhiễu) không xoá lịch sử |

### 9.4. Ưu tiên cảnh báo
`drowsy (mức 2) > drowsy (mức 1) > yawn > distracted`; `no_face` xử lý riêng khi không có mặt.

---

## 10. Cảnh báo và giao diện

| Loại | Mức | Beep | Giọng nói (TTS) | Dải chữ trên màn hình | Màu |
|---|---|---|---|---|---|
| drowsy | 1 | 700 Hz/0,3 s, mỗi 2 s | "Cảnh báo! Bạn đang buồn ngủ. Hãy tỉnh táo!" | ⚠ CẢNH BÁO: BẠN ĐANG BUỒN NGỦ! | Cam |
| drowsy | 2 | 1400 Hz/0,7 s, mỗi 0,7 s | "Nguy hiểm! Mắt nhắm quá lâu. Hãy nghỉ ngơi ngay!" | 🚨 NGUY HIỂM! HÃY NGHỈ NGƠI NGAY! | Đỏ |
| yawn | 1 | 700 Hz | "Bạn đang ngáp. Hãy nghỉ ngơi!" | 🥱 CẢNH BÁO: BẠN ĐANG NGÁP - HÃY NGHỈ NGƠI! | Cam |
| distracted | 1 | 700 Hz | "Hãy nhìn về phía trước!" | 👀 HÃY NHÌN VỀ PHÍA TRƯỚC! | Cam |
| no_face | 1 | 700 Hz | "Không thấy khuôn mặt." | ⚠ KHÔNG THẤY KHUÔN MẶT | Cam |

- TTS chạy trên **luồng nền** (không chặn vòng lặp), cooldown 4 s, bỏ qua nếu đang nói.
- Sự kiện `yawn` ghi DB tối đa 1 lần / 5 s.
- Giao diện: viền khung hình dày 14 px theo màu mức, dải đáy bán trong suốt, thanh trạng thái trên cùng `[chế_độ+MediaPipe] Trạng thái (độ tin cậy%)`, dòng chỉ số `Nhắm mắt / Há miệng / MAR / pitch / yaw`, khung mặt + tên tài xế (xanh dương = đã nhận ra, cam = người lạ), viền mắt xanh/đỏ.
- Vẽ chữ tiếng Việt chỉ trên **vùng ROI** cần thiết (nhanh hơn ~8 lần so với chuyển cả ảnh sang PIL).

---

## 11. Tham số cấu hình

Dùng chung cho `app.py` và `evaluate.py` (khai báo trong `detector.add_detector_args`):

| Tham số | Mặc định | Ý nghĩa |
|---|---|---|
| `--model-window` | `model_window.joblib` | Đường dẫn model cửa sổ |
| `--model-frame` | `model_frame.joblib` | Đường dẫn model frame |
| `--warn-after` | 1,0 s | Mắt nhắm → cảnh báo nhẹ |
| `--alarm-after` | 2,0 s | Mắt nhắm → báo động mạnh |
| `--yawn-after` | 1,0 s | Há miệng to liên tục → xác nhận ngáp |
| `--blink-thresh` | 0,5 | Ngưỡng điểm nhắm mắt |
| `--open-veto` | 0,25 | blink TB dưới mức này = mắt mở rõ → bỏ cảnh báo buồn ngủ của model |
| `--yaw-thresh` | 0,25 | Ngưỡng quay mặt (~25°) |
| `--distract-after` | 2,0 s | Quay mặt liên tục → nhắc nhìn phía trước (0 = tắt) |
| `--no-face-after` | 1,5 s | Không thấy mặt → cảnh báo |
| `--smooth-frames` | 10 | Số frame làm mượt |
| `--switch-ratio` | 0,6 | Tỉ lệ đồng thuận để đổi trạng thái |
| `--release-after` | 0,4 s | Mở mắt ngắn hơn mức này vẫn tính đang nhắm |
| `--hold-alert` | 1,5 s | Giữ cảnh báo tối thiểu |

Riêng `app.py`: `--user`, `--no-faceid`, `--camera`, `--recalibrate`.
Riêng `evaluate.py`: `--user` (mặc định `khach`), `--only`, `--condition`, `--expect-name`, `--recalibrate`, `--summary`.

Phím tắt: **app** `q` thoát, `c` hiệu chỉnh lại · **collect** `0/1/2` nhãn, `SPACE` ghi, `c`, `q` · **evaluate** `s` bỏ qua, `r` làm lại, `q` dừng · **enroll** `q` huỷ.

---

## 12. Kiểm thử và kết quả

### 12.1. Nhóm A — Kịch bản nhận dạng trạng thái (`evaluate.py`)

11 kịch bản chuẩn:

| Mã | Kịch bản | Thời lượng | Kỳ vọng | Cảnh báo yêu cầu |
|---|---|---|---|---|
| TC01 | Nhìn thẳng, mắt mở | 20 s | Tỉnh táo | Không được báo buồn ngủ |
| TC02 | Chớp mắt bình thường liên tục | 15 s | Tỉnh táo | Không được báo |
| TC03 | Nhắm mắt hoàn toàn | 6 s | Buồn ngủ | **Phải có** drowsy |
| TC04 | Lim dim | 8 s | Buồn ngủ | **Phải có** drowsy |
| TC05 | Quay trái, mắt mở | 8 s | Nhìn chỗ khác | Không được báo buồn ngủ |
| TC06 | Quay phải, mắt mở | 8 s | Nhìn chỗ khác | Không được báo buồn ngủ |
| TC07 | Cúi nhìn xuống (xem điện thoại) | 8 s | Tỉnh táo | Không được báo |
| TC08 | Ngáp 3–4 s | 6 s | Ngáp | Không được báo buồn ngủ |
| TC09 | Nói chuyện / cười | 10 s | Tỉnh táo | Không được báo |
| TC10 | Gật gù + nhắm mắt | 6 s | Buồn ngủ | **Phải có** drowsy |
| TC11 | Rời khỏi khung hình | 6 s | Không thấy mặt | **Phải có** no_face |

**Kết quả theo điều kiện** (7 lần chạy, ngày 10/12/2026, hồ sơ `le_anh_tu`):

| Điều kiện | Chế độ | Chính xác frame | Phát hiện đúng | Báo nhầm buồn ngủ | Báo nhầm/phút | Độ trễ TB (s) | Đạt |
|---|---|---|---|---|---|---|---|
| Bình thường (lần 1) | window | 91,6% | 100% | 6 | 4,79 | 1,20 | 7/11 |
| Đeo kính | window | 86,2% | 100% | 4 | 3,20 | 0,37 | 7/11 |
| Thiếu sáng | window | 95,7% | 100% | 4 | 3,19 | 0,02 | 9/11 |
| Ngược sáng | window | 97,2% | 100% | 6 | 4,79 | 0,02 | 6/11 |
| Xa camera | window | 84,5% | 100% | 7 | 5,59 | 0,02 | 7/11 |
| Chỉ luật (không model) | rule | 95,3% | 100% | 6 | 4,79 | 0,31 | 6/11 |
| Bình thường (lần 2) | window | 88,4% | 100% | 7 | 5,59 | 0,03 | 6/11 |
| **Tổng hợp** | | **91,4%** | **100%** | **40** | **4,56** | **0,28** | **48/77** |

Tổng 15.419 frame được chấm điểm.

**Precision / Recall / F1 theo trạng thái (tổng hợp)**

| Trạng thái | Số frame | Precision | Recall | F1 |
|---|---|---|---|---|
| Không thấy mặt | 742 | 100,0% | 94,1% | 96,9% |
| Tỉnh táo | 8.856 | 98,3% | 86,8% | 92,1% |
| Buồn ngủ | 2.642 | 69,4% | **99,9%** | 81,9% |
| Ngáp | 813 | 98,9% | 99,9% | **99,4%** |
| Nhìn chỗ khác | 2.366 | 99,0% | 95,3% | 97,1% |

**Ma trận nhầm lẫn (hàng = thực tế, cột = dự đoán)**

| | Không thấy mặt | Tỉnh táo | Buồn ngủ | Ngáp | Nhìn chỗ khác |
|---|---|---|---|---|---|
| Không thấy mặt | **698** | 26 | 18 | 0 | 0 |
| Tỉnh táo | 0 | **7.683** | 1.141 | 9 | 23 |
| Buồn ngủ | 0 | 3 | **2.639** | 0 | 0 |
| Ngáp | 0 | 1 | 0 | **812** | 0 |
| Nhìn chỗ khác | 0 | 106 | 6 | 0 | **2.254** |

**Nhận xét**
- **Không bỏ sót** tình huống nguy hiểm: 100% kịch bản phải cảnh báo đều được cảnh báo; recall buồn ngủ 99,9%.
- Phát hiện **ngáp** và **quay mặt** rất tốt (F1 ≥ 97%).
- Điểm yếu là **báo nhầm buồn ngủ** (precision 69,4%): 1.141 frame "tỉnh táo" bị coi là buồn ngủ, tập trung ở **TC02 (chớp mắt liên tục)**, **TC07 (cúi nhìn xuống)** và **TC09 (nói/cười)**. Hệ thống đang thiên về an toàn (thà báo nhầm còn hơn bỏ sót).
- Điều kiện **xa camera** và **đeo kính** làm giảm độ chính xác (landmark mắt kém tin cậy hơn).
- Chế độ chỉ luật đạt 95,3% — cho thấy phần lớn năng lực đến từ MediaPipe + logic hợp nhất.

### 12.2. Nhóm A — Nhận diện tài xế trong khi kiểm thử
572 lần nhận diện, đúng 384 → **67,1%** (đo trong cả các kịch bản nhắm mắt, ngáp, cúi đầu… vốn làm khuôn mặt biến dạng; app thực tế chỉ nhận diện khi |yaw| < 0,2 và bỏ phiếu nhiều lần nên ổn định hơn).

### 12.3. Nhóm B — Chức năng hệ thống (`docs/report/kiem_thu_nhom_b.py`)

| Mã | Kịch bản | Kết quả thực tế | Trạng thái |
|---|---|---|---|
| TC-12 | Đăng ký khuôn mặt thành công | Lưu 30 vector, `base_ver = 3` | ✅ Đạt |
| TC-13 | Đăng ký thất bại khi không thấy mặt | 0 mẫu, báo lỗi, không lưu | ✅ Đạt |
| TC-14 | Cảnh báo khuôn mặt trùng | Phát hiện trùng `tv_test`, điểm 0,95 | ✅ Đạt |
| TC-15 | Nhận diện đúng khi khởi động | Nhận ra `le_anh_tu` | ✅ Đạt |
| TC-16 | Người lạ dùng hồ sơ mặc định | Không nhận ra → `khach` | ✅ Đạt |
| TC-18 | Hiệu chỉnh lại bằng phím `c` | Baseline thay đổi (0,3100 → 0,3409 …) | ✅ Đạt |
| TC-19 | Ghi sự kiện cảnh báo | Ghi được drowsy-1, drowsy-2, yawn; **thiếu** distracted, no_face trong lần chạy đó | ❌ Không đạt |
| TC-20 | Chế độ chỉ dùng luật | Có thông báo chế độ luật, ghi 2 sự kiện buồn ngủ | ✅ Đạt |
| TC-21 | Hiệu năng khi giám sát | CPU TB 3,0% (đỉnh 4,3%, máy 32 luồng), RAM ~465 MB, mượt | ✅ Đạt |
| TC-22 | Đóng phiên khi thoát bất thường | Đóng console và đóng cửa sổ ảnh đều đóng phiên | ✅ Đạt |

Kết quả: **9/10 đạt**. Các kịch bản chi tiết: `KICH_BAN_TEST_120.md`, `KIEM_THU.md`, `docs/report/HUONG_DAN_KIEM_THU_THUC_TE.md`.

---

## 13. Hạn chế đã biết và hướng phát triển

### 13.1. Hạn chế

| # | Hạn chế | Nguyên nhân / Bằng chứng |
|---|---|---|
| 1 | Báo nhầm buồn ngủ ~4,6 lần/phút trong kịch bản kiểm thử | Precision buồn ngủ 69,4%; nhạy với chớp mắt dày, cúi nhìn xuống, cười híp mắt |
| 2 | Model riêng chưa học lớp **Buồn ngủ** | `model_window`/`model_frame` chỉ có lớp {0, 2}; buồn ngủ hoàn toàn dựa vào luật MediaPipe |
| 3 | TC-19 chưa đạt | Lần kiểm thử không ghi nhận đủ sự kiện `distracted` và `no_face` — cần kiểm tra lại kịch bản / logic ghi sự kiện khi chuyển loại cảnh báo |
| 4 | Độ chính xác nhận diện tài xế dao động | 67,1% khi đo trong mọi tư thế; ngưỡng cố định 0,363 |
| 5 | Phụ thuộc Windows | Font `C:/Windows/Fonts`, `SetConsoleCtrlHandler`, `run_app.bat` |
| 6 | Cần Internet lần đầu | Tải `face_landmarker.task` và SFace ONNX; `face_landmarker.task` lưu ở thư mục tạm, có thể bị dọn |
| 7 | Dữ liệu huấn luyện lệch | ~84% nhãn 0; ít dữ liệu buồn ngủ thật; chủ yếu từ YawDD |
| 8 | Webcam thường, không hồng ngoại | Ban đêm thật / kính râm sẽ giảm hiệu quả |
| 9 | Nhỏ | `sql.py` dùng đường dẫn tương đối; docstring `ingest_nthu.py` ghi nhầm `user.db` |

### 13.2. Hướng phát triển
1. **Thu thêm dữ liệu nhãn 1** (`collect_data.py`, NTHU-DDD video) rồi train lại để model window học buồn ngủ, giảm phụ thuộc luật.
2. Thêm "**mẫu khó**" nhãn 0: chớp mắt dày, cúi xem điện thoại, cười — giảm báo nhầm.
3. Tinh chỉnh `--blink-thresh`, `--warn-after`, `--release-after` theo kết quả `evaluate.py`; cân nhắc ngưỡng **thích nghi** theo từng người.
4. Bổ sung đặc trưng thời gian: tần suất chớp, thời lượng chớp trung bình, PERCLOS dài hạn (1 phút) để đánh giá mức mệt mỏi tích luỹ.
5. Báo cáo / dashboard từ `events` (số lần cảnh báo theo chuyến, theo tài xế).
6. Đóng gói đa nền tảng (font dự phòng, bỏ phụ thuộc Win32), lưu model MediaPipe trong `models/`.
7. Hỗ trợ camera hồng ngoại cho lái xe ban đêm; triển khai trên thiết bị nhúng (Raspberry Pi / Jetson).

---

## 14. Hướng dẫn vận hành nhanh

```bash
# Cài đặt
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# 1. Đăng ký tài xế (10s quay mặt + 8s hiệu chỉnh)
python enroll.py --user ten_tai_xe

# 2. Chạy giám sát (tự nhận diện tài xế)
python app.py                 # hoặc run_app.bat
python app.py --user ten_tai_xe --no-faceid   # chỉ định hồ sơ, tắt nhận diện

# 3. (Tuỳ chọn) Thu dữ liệu & huấn luyện model riêng
python collect_data.py --user ten_tai_xe       # 0/1/2 chọn nhãn, SPACE ghi
python ingest_yawdd.py --root "duong/dan/YawDD" --dry-run
python ingest_yawdd.py --root "duong/dan/YawDD"
python ingest_nthu.py  --root "duong/dan/NTHU" --dry-run
python train.py

# 4. Kiểm thử
python evaluate.py --user ten_tai_xe --condition binh_thuong
python evaluate.py --summary

# 5. Tra cứu CSDL
python sql.py "SELECT type, level, COUNT(*) FROM events GROUP BY type, level;"
```

---

*Tài liệu liên quan trong repo:* `README.md` (hướng dẫn ngắn), `HUONG_DAN.md` (hướng dẫn sử dụng), `KIEM_THU.md`, `KICH_BAN_TEST_120.md`, `BAO_CAO_8_TUAN.md`, `docs/report/` (báo cáo đồ án theo chương).
