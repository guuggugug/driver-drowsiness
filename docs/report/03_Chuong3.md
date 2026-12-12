# CHƯƠNG 3: CÀI ĐẶT, THỰC NGHIỆM VÀ ĐÁNH GIÁ KẾT QUẢ

## 3.1. Môi trường và công cụ phát triển

### 3.1.1. Môi trường phần cứng và phần mềm

#### a) Môi trường phần cứng

Hệ thống được phát triển, huấn luyện và đo hiệu năng trên máy tính có cấu hình trong Bảng 3.1. Thông số được đọc trực tiếp từ hệ điều hành. Hệ thống không sử dụng GPU: mọi tính toán (MediaPipe, SFace, Extra Trees) đều chạy trên CPU. Máy chủ web, PostgreSQL và trình duyệt của phiên bản web cũng chạy trên chính máy này.

| Thành phần | Thông số |
|---|---|
| Bộ vi xử lý | AMD Ryzen 9 7945HX with Radeon Graphics, 16 nhân, 32 luồng |
| Bộ nhớ trong | 31,7 GB |
| Hệ điều hành | Microsoft Windows 11 Home 64-bit, phiên bản 10.0.26300 |
| Camera | Camera tích hợp của máy tính xách tay (Integrated Camera), độ phân giải tối đa 640×480 (0,3 megapixel), là độ phân giải ứng dụng sử dụng |
| Thiết bị kiểm thử bổ sung | `[CẦN ĐIỀN THÔNG TIN: cấu hình máy và camera của các thành viên khác nếu tham gia kiểm thử điều kiện DK6]` |

*Bảng 3.1. Thông số môi trường phần cứng*

#### b) Môi trường phần mềm

| Công cụ và công nghệ | Mục đích sử dụng |
|---|---|
| Python 3.15.2 và môi trường ảo `.venv` | Ngôn ngữ và môi trường chạy toàn bộ hệ thống |
| OpenCV 5.0.0, MediaPipe 1.2.2 | Thị giác máy tính: đọc camera và video, định vị khuôn mặt, nhận diện khuôn mặt SFace |
| scikit-learn 1.9.1, NumPy 2.5.4, pandas 3.1.1, joblib 1.6.0 | Huấn luyện, đánh giá mô hình; xử lý dữ liệu; lưu mô hình |
| SQLite (thư viện chuẩn `sqlite3`) | Cơ sở dữ liệu cục bộ `monitor.db` |
| pygame-ce 2.5.8, pyttsx3 2.99, Pillow 13.0.0 | Âm thanh, giọng nói tiếng Việt, vẽ chữ Unicode |
| FastAPI 0.166.0, Uvicorn 0.56.0, SQLAlchemy 2.1.10, Alembic 1.20.1 (môi trường ảo `backend/.venv`) | Máy chủ của phiên bản web |
| Node.js 26.13.0, React 18.3.1, Vite 5.4.21, Tailwind CSS 3.4.19, Recharts 2.15.4 | Xây dựng giao diện web |
| Docker 29.9.2, PostgreSQL 16 | Cơ sở dữ liệu của phiên bản web |
| Swagger UI (tích hợp trong FastAPI, đường dẫn `/docs`) | Tra cứu và thử REST API |
| Visual Studio Code | Soạn thảo và gỡ lỗi mã nguồn |
| Git và GitHub | Quản lý phiên bản mã nguồn |
| DB Browser for SQLite | Tra cứu dữ liệu trong `monitor.db` |
| Bộ dữ liệu YawDD, NTHU-DDD | Dữ liệu huấn luyện bổ sung |

*Bảng 3.2. Môi trường phần mềm và các công cụ hỗ trợ*

### 3.1.2. Triển khai hệ thống

#### a) Phiên bản desktop

Phiên bản desktop được triển khai theo mô hình **ứng dụng cục bộ chạy trên một máy tính**, không có máy chủ. Quy trình cài đặt gồm các bước:

1. Sao chép mã nguồn từ kho Git về máy.
2. Tạo môi trường ảo Python `.venv` và cài đặt thư viện bằng lệnh `pip install -r requirements.txt`.
3. Ở lần chạy đầu, hệ thống tự tải hai mô hình học sẵn nếu chưa có trên máy: `face_landmarker.task` từ kho mô hình MediaPipe của Google (lưu vào thư mục tạm của hệ điều hành) và `face_recognition_sface_2021dec.onnx` từ kho mô hình OpenCV (lưu vào thư mục `models/`). Từ lần chạy sau, hệ thống hoạt động không cần mạng.
4. Mỗi người dùng chạy `enroll.py` để đăng ký khuôn mặt và hiệu chỉnh một lần.
5. Người dùng khởi động giám sát bằng cách nhấp đúp tệp `run_app.bat`. Tệp này kích hoạt môi trường ảo, chạy `app.py` và giữ cửa sổ dòng lệnh sau khi ứng dụng thoát để người dùng đọc thông báo.

Bảng 3.3 liệt kê các thành phần cần có trên máy khi triển khai cùng dung lượng đo được.

| Thành phần | Vị trí | Dung lượng | Nguồn gốc |
|---|---|---|---|
| Mã nguồn Python (11 tệp `.py`) | Thư mục dự án | Khoảng 2.300 dòng lệnh | Nhóm phát triển |
| `face_landmarker.task` | Thư mục tạm của hệ điều hành | 3,6 MB | Tải tự động từ kho mô hình MediaPipe |
| `face_recognition_sface_2021dec.onnx` | `models/` | 36,9 MB | Tải tự động từ kho mô hình OpenCV |
| `model_window.joblib` | Thư mục dự án | 8,8 MB | Huấn luyện bằng `train.py` |
| `model_frame.joblib` | Thư mục dự án | 176,4 MB | Huấn luyện bằng `train.py` |
| `monitor.db` | Thư mục dự án | 11,3 MB (tại thời điểm báo cáo) | Sinh ra khi sử dụng |

*Bảng 3.3. Thành phần triển khai và dung lượng của phiên bản desktop*

*Ghi chú:* thông báo trong mã nguồn khi tải `face_landmarker.task` ghi dung lượng khoảng 50 MB, trong khi tệp thực tế là 3,6 MB. Tệp `model_frame.joblib` có dung lượng lớn do chứa 300 cây quyết định huấn luyện trên hơn 124 nghìn mẫu. Mô hình này chỉ là phương án dự phòng, vì ứng dụng ưu tiên dùng `model_window.joblib`.

#### b) Phiên bản web

Phiên bản web được triển khai ở **môi trường phát triển trên một máy**, chưa đưa lên máy chủ công khai. Mã nguồn gồm khoảng 2.900 dòng Python ở `backend/` và 2.500 dòng JavaScript ở `frontend/src/`. Các bước triển khai:

1. Khởi động PostgreSQL bằng `docker compose up -d`. Cổng CSDL chỉ mở cho địa chỉ nội bộ `127.0.0.1`.
2. Tạo môi trường ảo `backend/.venv`, cài `requirements.txt`, sau đó cài MediaPipe riêng bằng `requirements-mediapipe.txt` với tùy chọn `--no-deps` để tránh xung đột giữa `opencv-contrib-python` và `opencv-python-headless`.
3. Sao chép `backend/.env.example` thành `backend/.env` và đặt khóa bí mật `JWT_SECRET_KEY`. Tệp `.env` không được đưa vào kho Git.
4. Chạy `python scripts/init_db.py` để tạo năm bảng bằng Alembic; thêm `--create-admin` để tạo tài khoản quản trị.
5. Chạy máy chủ bằng Uvicorn ở cổng 8000.
6. Trong `frontend/`, chạy `npm install` rồi `npm run dev`, sau đó mở `http://localhost:5173`. Máy chủ phát triển của Vite chuyển tiếp `/api` và `/ws` sang cổng 8000. Lệnh `npm run build` tạo bản phát hành; nhóm đã kiểm tra lệnh này chạy thành công.

**Điều kiện truy cập camera:** trình duyệt chỉ cho phép trang web mở camera khi trang được tải qua HTTPS hoặc `localhost`. Vì vậy, để dùng từ điện thoại hoặc máy khác, cần cấu hình HTTPS cho máy chủ. Cấu hình hiện tại chưa có phần này.

## 3.2. Kết quả cài đặt hệ thống và giao diện người dùng

Các mục 3.2.1 đến 3.2.9 trình bày phiên bản desktop, các mục 3.2.10 đến 3.2.14 trình bày phiên bản web.

Giao diện của phiên bản desktop là cửa sổ hiển thị hình ảnh camera kèm thông tin vẽ chồng lên, có tiêu đề "Drowsiness Monitor", và cửa sổ dòng lệnh hiển thị thông báo vận hành.

### 3.2.1. Chức năng đăng ký khuôn mặt và hiệu chỉnh

Người dùng chạy `python enroll.py --user <tên>`. Màn hình đăng ký hiển thị dải thông tin phía trên gồm tên người dùng, số giây còn lại, hướng xoay đầu cần thực hiện và số mẫu đã lấy. Khung khuôn mặt cùng viền hai mắt được vẽ trực tiếp để người dùng biết hệ thống đang nhìn thấy mình. Sau 10 giây, chương trình chuyển sang màn hình hiệu chỉnh 8 giây với dòng hướng dẫn "Nhìn thẳng vào camera, mắt mở to" và số khung hình hợp lệ đã thu.

Tại thời điểm viết báo cáo, CSDL có hai hồ sơ đã đăng ký khuôn mặt, mỗi hồ sơ 29 véc-tơ, phù hợp với ước lượng 20–30 mẫu cho một lần đăng ký 10 giây.

[CHÈN ẢNH GIAO DIỆN: Hình 3.1. Giao diện màn hình đăng ký khuôn mặt (chụp ở bước "Xoay nhẹ sang TRÁI", thấy dòng "Da lay N mau")]

[CHÈN ẢNH GIAO DIỆN: Hình 3.2. Giao diện màn hình hiệu chỉnh mắt 8 giây]

### 3.2.2. Chức năng nhận diện người dùng và tự chuyển hồ sơ

Khi khởi động `app.py`, nếu đã có người dùng đăng ký, màn hình hiển thị "DANG NHAN DIEN TAI XE... nhin vao camera" trong 3 giây, kèm tên và điểm tương đồng của khuôn mặt nhận ra ở từng khung hình. Cửa sổ dòng lệnh in tên người dùng được chọn hoặc thông báo dùng hồ sơ `khach`. Trong khi giám sát, tên hiển thị trên khung khuôn mặt được cập nhật khoảng mỗi giây. Khi một người dùng khác đã đăng ký ngồi vào vị trí, dòng lệnh in thông báo đổi người dùng và loa đọc lời chào kèm tên người dùng mới.

Một số chuỗi hiển thị trên giao diện vẫn dùng từ "tài xế" viết không dấu, ví dụ "DANG NHAN DIEN TAI XE". Đây là di sản từ phiên bản đầu của mã nguồn trước khi tổng quát hóa đối tượng sử dụng; nhóm ghi nhận để đồng bộ lại thuật ngữ.

[CHÈN ẢNH GIAO DIỆN: Hình 3.3. Giao diện nhận diện người dùng khi khởi động (thấy tên và điểm tương đồng trên khung khuôn mặt)]

### 3.2.3. Chức năng giám sát thời gian thực

Màn hình giám sát gồm bốn thành phần:

- **Thanh trạng thái** phía trên, chữ tiếng Việt có dấu, theo mẫu `[<chế độ>+MediaPipe] <trạng thái> (<độ tin cậy>%)`. Chế độ là `window`, `frame` hoặc `rule`. Trạng thái là một trong: "Tỉnh táo", "BUỒN NGỦ", "ĐANG NGÁP", "Đang nhìn chỗ khác", "Không thấy mặt". Màu chữ đổi theo trạng thái.
- **Dòng chỉ số** ngay dưới thanh trạng thái: hệ số nhắm mắt, hệ số há miệng, MAR, pitch và yaw đã làm mượt, hỗ trợ người vận hành theo dõi và điều chỉnh ngưỡng.
- **Khung khuôn mặt** kèm tên người dùng và điểm tương đồng (hoặc "Nguoi la").
- **Viền mắt:** đường bao và khung chữ nhật quanh mỗi mắt, chấm tâm mống mắt; màu xanh lá khi mắt mở, màu đỏ khi mắt nhắm.

Cửa sổ dòng lệnh khi khởi động in chế độ đang dùng. Với các tệp mô hình hiện có, ứng dụng chạy ở chế độ "MODEL WINDOW cua ban + MediaPipe".

[CHÈN ẢNH GIAO DIỆN: Hình 3.4. Giao diện giám sát ở trạng thái tỉnh táo (viền mắt xanh, thanh trạng thái "Tỉnh táo")]

### 3.2.4. Chức năng cảnh báo đa kênh

Khi có cảnh báo, khung hình được bao bởi viền dày; dải nền bán trong suốt ở đáy hiển thị câu cảnh báo tiếng Việt cỡ chữ lớn; loa phát tiếng bíp và đọc câu cảnh báo. Năm tình huống cảnh báo đã cài đặt:

- **Buồn ngủ mức 1** (nhắm mắt từ 1 giây): viền cam, dòng chữ "CẢNH BÁO: BẠN ĐANG BUỒN NGỦ!"; tiếng bíp 700 Hz mỗi 2 giây; giọng nói "Cảnh báo! Bạn đang buồn ngủ. Hãy tỉnh táo!".
- **Buồn ngủ mức 2** (nhắm mắt từ 2 giây): viền đỏ, dòng chữ "NGUY HIỂM! HÃY NGHỈ NGƠI NGAY!"; tiếng bíp 1400 Hz mỗi 0,7 giây; giọng nói "Nguy hiểm! Mắt nhắm quá lâu. Hãy nghỉ ngơi ngay!".
- **Ngáp:** viền cam, dòng chữ "CẢNH BÁO: BẠN ĐANG NGÁP - HÃY NGHỈ NGƠI!"; tiếng bíp 700 Hz; giọng nói "Bạn đang ngáp. Hãy nghỉ ngơi!".
- **Quay mặt từ 2 giây:** viền cam, dòng chữ "HÃY NHÌN VỀ PHÍA TRƯỚC!"; tiếng bíp 700 Hz; giọng nói "Hãy nhìn về phía trước!".
- **Không thấy khuôn mặt từ 1,5 giây:** viền cam, dòng chữ "KHÔNG THẤY KHUÔN MẶT"; tiếng bíp 700 Hz; giọng nói "Không thấy khuôn mặt.".

[CHÈN ẢNH GIAO DIỆN: Hình 3.5. Giao diện cảnh báo buồn ngủ mức 1]

[CHÈN ẢNH GIAO DIỆN: Hình 3.6. Giao diện báo động buồn ngủ mức 2]

[CHÈN ẢNH GIAO DIỆN: Hình 3.7. Giao diện cảnh báo ngáp]

[CHÈN ẢNH GIAO DIỆN: Hình 3.8. Giao diện nhắc nhìn về phía trước và cảnh báo không thấy khuôn mặt]

### 3.2.5. Chức năng thu thập dữ liệu từ webcam

Chương trình `collect_data.py` hiển thị trạng thái ghi (`REC` màu đỏ hoặc `PAUSED`), nhãn đang chọn, số mẫu đã thu theo từng nhãn cùng hệ số nhắm mắt và yaw hiện tại. Khi chọn nhãn tỉnh táo, màn hình nhắc người dùng mở mắt nhưng quay đầu, nhìn xuống, nhìn lên để tạo mẫu khó. Dữ liệu được ghi theo lô 100 mẫu.

CSDL hiện có 2.300 mẫu thu từ webcam (419 tỉnh táo, 1.241 buồn ngủ, 640 ngáp). Toàn bộ số mẫu này được thu trước khi hệ thống bổ sung hệ số nhắm mắt của MediaPipe, nên thiếu thuộc tính `blink` và bị chương trình huấn luyện loại bỏ.

[CHÈN ẢNH GIAO DIỆN: Hình 3.9. Giao diện thu thập dữ liệu (trạng thái REC, nhãn và bộ đếm mẫu)]

### 3.2.6. Chức năng nạp bộ dữ liệu công khai

Chương trình `ingest_yawdd.py` có chế độ chạy thử (`--dry-run`) để thống kê số video theo thư mục và hành vi trước khi nạp. Khi nạp thật, chương trình xử lý song song nhiều video, in kết quả cắt đoạn của từng video, bỏ qua video đã nạp và cho phép nạp lại từ đầu (`--rebuild`).

Kết quả nạp thực tế: bộ dữ liệu YawDD trên máy gồm 348 tệp video. CSDL ghi nhận 488 phiên (đoạn) từ YawDD với tổng 124.223 khung hình, gồm 103.759 khung hình nhãn tỉnh táo/nói chuyện và 20.464 khung hình nhãn ngáp. Chương trình `ingest_nthu.py` đã được cài đặt nhưng CSDL chưa chứa dữ liệu NTHU-DDD.

[CHÈN ẢNH GIAO DIỆN: Hình 3.10. Kết quả dòng lệnh khi nạp bộ dữ liệu YawDD]

### 3.2.7. Chức năng huấn luyện mô hình

Chương trình `train.py` in toàn bộ quá trình ra dòng lệnh: số mẫu bị loại, phân bố nhãn, hệ số nhắm mắt và há miệng trung bình theo nhãn, báo cáo phân loại trên tập kiểm tra, ma trận nhầm lẫn và năm đặc trưng quan trọng nhất. Kết quả lần huấn luyện gần nhất được trình bày tại mục 3.3.2.

Thống kê trung bình theo nhãn do chương trình in ra xác nhận dữ liệu được gán nhãn hợp lý:

- Nhãn tỉnh táo: blink = 0,06; jaw = 0,03; MAR = 0,08.
- Nhãn ngáp: blink = 0,16; jaw = 0,55; MAR = 0,57.

Chương trình cũng thông báo dữ liệu hiện chỉ gồm hai lớp tỉnh táo/nói chuyện và ngáp, trạng thái buồn ngủ được phát hiện bằng MediaPipe trong ứng dụng.

[CHÈN ẢNH GIAO DIỆN: Hình 3.11. Kết quả dòng lệnh của chương trình huấn luyện]

### 3.2.8. Chức năng kiểm thử tự động theo kịch bản

Chương trình `evaluate.py` dẫn người kiểm thử lần lượt qua 11 kịch bản. Mỗi kịch bản có 3 giây chuẩn bị, sau đó ghi trong thời lượng quy định. Màn hình hiển thị tên kịch bản, thời gian đã ghi, trạng thái hệ thống nhận ra so với trạng thái kỳ vọng kèm dấu đúng/sai, và mức cảnh báo. Kết quả được lưu trong thư mục `eval_results/<thời gian>_<điều kiện>/` gồm `frames.csv` (dữ liệu từng khung hình) và `report.md` (báo cáo chỉ số). Chế độ `--summary` tổng hợp mọi lần chạy.

[CHÈN ẢNH GIAO DIỆN: Hình 3.12. Giao diện công cụ kiểm thử theo kịch bản]

[CHÈN ẢNH GIAO DIỆN: Hình 3.13. Báo cáo report.md sinh ra sau một lần kiểm thử]

### 3.2.9. Chức năng lưu trữ và tra cứu dữ liệu

Toàn bộ dữ liệu được lưu trong `monitor.db` và có thể tra cứu bằng DB Browser for SQLite. Tại thời điểm viết báo cáo, CSDL gồm:

- 6 hồ sơ người dùng (kể cả hồ sơ đại diện bộ dữ liệu `yawdd_dataset`) và 58 véc-tơ khuôn mặt.
- 508 phiên, trong đó 488 phiên YawDD, 1 phiên thu dữ liệu webcam và 19 phiên giám sát.
- 126.523 mẫu và 65 sự kiện cảnh báo.

Phân bố 65 sự kiện cảnh báo ghi nhận trong 19 phiên giám sát thử nghiệm (từ ngày 11/11/2026 đến ngày 09/12/2026): 30 sự kiện buồn ngủ mức 1, 4 sự kiện buồn ngủ mức 2, 21 sự kiện ngáp, 7 sự kiện không thấy khuôn mặt và 3 sự kiện nhìn chỗ khác. Đây là nhật ký sử dụng thử của nhóm trong quá trình phát triển, không có nhãn đúng/sai, nên không dùng để đánh giá độ chính xác. Trong 19 phiên giám sát này, chỉ 8 phiên có thời điểm kết thúc. Nguyên nhân là ở các phiên bản trước, lệnh kết thúc phiên chỉ chạy khi người dùng nhấn phím `q`; khi ứng dụng bị đóng bằng nút tắt cửa sổ dòng lệnh, phiên không được đóng. Nhóm đã khắc phục trong phiên bản hiện tại bằng ba cơ chế: (1) phát hiện cửa sổ hình ảnh bị đóng để thoát vòng lặp đúng cách; (2) đăng ký bộ xử lý sự kiện đóng cửa sổ dòng lệnh của Windows (`SetConsoleCtrlHandler`), tự ghi thời điểm kết thúc phiên bằng một kết nối CSDL riêng; (3) đăng ký hàm đóng phiên với `atexit` cho trường hợp chương trình dừng do lỗi hoặc Ctrl+C. Cơ chế (2) được kiểm chứng bằng thử nghiệm: mở một tiến trình trong cửa sổ dòng lệnh riêng, tạo phiên trên bản sao CSDL, gửi lệnh đóng cửa sổ; sau khi cửa sổ đóng, phiên có thời điểm kết thúc. Kiểm thử trên ứng dụng thật được thực hiện ở kịch bản TC-22.

[CHÈN ẢNH GIAO DIỆN: Hình 3.14. Dữ liệu bảng events xem bằng DB Browser for SQLite]

### 3.2.10. Đăng ký, đăng nhập và điều hướng trên web

Trang đăng ký yêu cầu tên, email, mật khẩu và nhập lại mật khẩu; lỗi được kiểm tra ngay trên giao diện và kiểm tra lại ở máy chủ. Đăng ký thành công thì người dùng được đăng nhập luôn. Khi đăng nhập sai, máy chủ trả cùng một thông báo cho trường hợp sai email và sai mật khẩu, để không làm lộ email nào đã đăng ký.

Sau khi đăng nhập, thanh điều hướng có bốn mục: "Giám sát trực tiếp", "Thống kê & Biểu đồ", "Lịch sử phiên", "Tài xế & Khuôn mặt". Phần tài khoản hiển thị tên, email, nhãn "Đã hiệu chỉnh" hoặc "Chưa hiệu chỉnh", và nhãn "Admin" với quản trị viên. Trên màn hình hẹp, thanh bên được thay bằng thanh trên cùng với nút mở menu.

[CHÈN ẢNH GIAO DIỆN: Hình 3.15. Giao diện trang đăng nhập và đăng ký (ghép hai trang)]

[CHÈN ẢNH GIAO DIỆN: Hình 3.16. Giao diện web trên màn hình hẹp (thu nhỏ cửa sổ trình duyệt, menu đang mở)]

### 3.2.11. Giám sát trực tiếp trên trình duyệt

Trang giám sát gồm hai phần:

- **Phần hình ảnh:** video từ camera hiển thị dạng gương, phía trên là lớp Canvas vẽ khung khuôn mặt kèm tên, viền hai mắt (xanh khi mở, đỏ khi nhắm) và viền miệng (vàng khi ngáp). Khi có cảnh báo, khung hình nháy cam (mức 1) hoặc đỏ (mức 2) và hiện dải chữ. Nội dung câu cảnh báo, tần số và chu kỳ bíp giống phiên bản desktop (mục 3.2.4).
- **Phần thông tin:** trạng thái và độ tin cậy; năm thanh chỉ số (nhắm mắt, há miệng, MAR, pitch, yaw) kèm ngưỡng; FPS và độ trễ; kết quả đối chiếu khuôn mặt; mô hình đang dùng; các cảnh báo gần đây.

Các nút điều khiển gồm bắt đầu, dừng, hiệu chỉnh lại, bật/tắt âm thanh và thử âm báo. Trình duyệt chỉ cho phát âm thanh sau thao tác của người dùng, nên hệ thống kích hoạt âm thanh ngay khi người dùng bấm "Bắt đầu giám sát". Khi dừng, trang hiển thị tóm tắt gồm thời gian giám sát, tỷ lệ tỉnh táo và số cảnh báo.

[CHÈN ẢNH GIAO DIỆN: Hình 3.17. Giao diện giám sát trực tiếp trên trình duyệt ở trạng thái tỉnh táo]

[CHÈN ẢNH GIAO DIỆN: Hình 3.18. Giao diện cảnh báo buồn ngủ mức 2 trên trình duyệt]

### 3.2.12. Đăng ký khuôn mặt và hiệu chỉnh trên web

Trang "Tài xế & Khuôn mặt" chụp khoảng 30 ảnh trong 10 giây theo 5 hướng nhìn, mỗi hướng 2 giây, rồi khoảng 32 ảnh trong 8 giây để hiệu chỉnh. Trang có khung oval căn khuôn mặt và thanh tiến độ. Máy chủ trích véc-tơ, yêu cầu tối thiểu 8 mẫu, báo số ảnh không thấy mặt và cảnh báo nếu khuôn mặt giống tài khoản khác. Thẻ hồ sơ hiển thị số mẫu và các giá trị mức nền. Quản trị viên chọn được người dùng cần cập nhật.

[CHÈN ẢNH GIAO DIỆN: Hình 3.19. Giao diện đăng ký khuôn mặt và hiệu chỉnh trên web]

### 3.2.13. Thống kê và lịch sử phiên

Trang thống kê có bộ lọc 24 giờ, 7 ngày, 30 ngày, với bốn chỉ số: tổng số phiên, tổng số cảnh báo, số lần buồn ngủ mức nguy hiểm và tỷ lệ tập trung (thời gian tỉnh táo chia cho tổng thời gian giám sát). Bốn biểu đồ gồm: diễn biến tỷ lệ thời gian buồn ngủ và sao nhãng, số cảnh báo theo thời gian, phân bố loại cảnh báo và tổng cảnh báo theo loại.

Trang lịch sử liệt kê 15 phiên mỗi trang. Khi chọn một phiên, trang hiển thị thời lượng, tỷ lệ tỉnh táo, FPS trung bình, biểu đồ cảnh báo theo phút và danh sách cảnh báo lọc được theo loại. Ở cả hai trang, quản trị viên có thêm bộ lọc theo người dùng.

[CHÈN ẢNH GIAO DIỆN: Hình 3.20. Giao diện trang thống kê và biểu đồ]

[CHÈN ẢNH GIAO DIỆN: Hình 3.21. Giao diện lịch sử phiên và chi tiết cảnh báo]

### 3.2.14. Máy chủ và giao diện lập trình

Máy chủ cung cấp 16 điểm cuối REST và một điểm cuối WebSocket (Phụ lục I), kèm trang tài liệu Swagger. Khi PostgreSQL chưa sẵn sàng, máy chủ vẫn khởi động, trả mã 503 cho các yêu cầu cần CSDL và tự kết nối lại. Khi khởi động, máy chủ đóng các phiên giám sát bị bỏ dở ở lần chạy trước.

Ba điểm cuối chưa được giao diện sử dụng là mở phiên, đóng phiên bằng REST và thông tin hệ thống, vì WebSocket tự quản lý phiên.

## 3.3. Thực nghiệm và đánh giá

### 3.3.1. Kiểm thử chức năng

Kiểm thử chức năng nhằm xác minh hệ thống được cài đặt đúng các yêu cầu tại mục 2.2.4, trên dữ liệu thời gian thực từ webcam. Bộ kiểm thử gồm 38 kịch bản, chia làm ba nhóm:

- **Nhóm A, TC-01 đến TC-11 (kiểm thử tự động):** trùng với 11 kịch bản cài sẵn trong `evaluate.py` (mã `TC01` đến `TC11`). Kết quả được chấm tự động theo khung hình và theo cảnh báo.
- **Nhóm B, TC-12 đến TC-22 (kiểm thử thủ công):** kiểm tra đăng ký, nhận diện, chuyển hồ sơ, hiệu chỉnh lại, ghi CSDL, các chế độ dự đoán và xử lý lỗi. Kết quả được đối chiếu bằng quan sát và truy vấn CSDL.
- **Nhóm C, TC-23 đến TC-38 (phiên bản web):** kiểm tra tài khoản, phân quyền, giám sát qua WebSocket, lưu trữ và xử lý lỗi. TC-23 đến TC-36 kiểm tra máy chủ bằng một chương trình khách tự động; TC-37 và TC-38 kiểm tra giao diện trên trình duyệt.

**Tiêu chí đạt cho nhóm A** (theo cài đặt của `evaluate.py`):

1. Độ chính xác theo khung hình (tính sau thời gian chuyển trạng thái) từ 80% trở lên.
2. Cảnh báo đúng yêu cầu: kịch bản "phải cảnh báo" thì có cảnh báo đúng loại; kịch bản "không được cảnh báo" thì không có lần cảnh báo buồn ngủ nào.

Nhóm A được chạy ở năm điều kiện DK1 đến DK5 với cùng một người dùng (hồ sơ `le_anh_tu`), cùng lần chạy so sánh chế độ AB; điều kiện DK6 (người dùng thứ hai) chưa thực hiện. Nhóm B đã thực hiện 10 trên 11 kịch bản; TC-17 cần hai người dùng đã đăng ký nên chưa thực hiện.

**Nhóm C** được thực hiện ngày 12/12/2026 trên máy chủ thật với một CSDL PostgreSQL tạm. Chương trình khách gửi khung hình giống trình duyệt (chiều ngang 480 điểm ảnh, JPEG chất lượng 0,7, chỉ gửi khung hình mới khi đã nhận kết quả). Nguồn hình là video YawDD thư mục `Dash`, không phải webcam. Kết quả, 14 trên 14 kịch bản phía máy chủ đạt yêu cầu. Hai kịch bản trên trình duyệt (TC-37, TC-38) chưa thực hiện. Nhóm C xác minh **chức năng** của phiên bản web, không đo độ chính xác nhận biết trạng thái.

Bảng 3.4 tổng hợp các kịch bản tiêu biểu; kết quả nhóm A trong bảng lấy ở điều kiện DK1. Toàn bộ 38 kịch bản được trình bày tại Phụ lục K.

| Kịch bản | Dữ liệu đầu vào | Quy trình thực hiện và kết quả kỳ vọng | Kết quả |
|---|---|---|---|
| TC-03: Nhắm mắt hoàn toàn | Người dùng đã hiệu chỉnh; nhìn thẳng, nhắm kín hai mắt 6 giây | Kỳ vọng: trạng thái "buồn ngủ"; có cảnh báo `drowsy` | Độ chính xác khung hình 100%; có cảnh báo buồn ngủ. **Đạt.** Đạt ở cả 5 điều kiện |
| TC-05: Quay đầu sang trái, mắt mở | Quay đầu khoảng 30–45 độ sang trái, mắt mở, 8 giây | Kỳ vọng: trạng thái "nhìn chỗ khác"; không có cảnh báo buồn ngủ | Độ chính xác khung hình 100% nhưng phát sinh 1 lần cảnh báo buồn ngủ. **Không đạt.** Đạt 2 trên 5 điều kiện |
| TC-08: Ngáp | Há miệng to, giữ 3–4 giây | Kỳ vọng: trạng thái "ngáp"; không có cảnh báo buồn ngủ | Độ chính xác khung hình 100% nhưng phát sinh 1 lần cảnh báo buồn ngủ. **Không đạt.** Đạt 4 trên 5 điều kiện |
| TC-09: Nói chuyện, cười | Nói chuyện và cười tự nhiên 10 giây | Kỳ vọng: trạng thái "tỉnh táo"; không nhận nhầm là ngáp; không có cảnh báo buồn ngủ | Độ chính xác khung hình 96,6%; không nhận nhầm là ngáp; không có cảnh báo. **Đạt.** Đạt 1 trên 5 điều kiện |
| TC-22: Đóng phiên khi thoát bất thường | Ứng dụng đang giám sát; (a) đóng cửa sổ dòng lệnh, (b) đóng cửa sổ hình ảnh | Kỳ vọng: phiên giám sát có thời điểm kết thúc trong cả hai trường hợp | (a) 1 phiên mới, đã đóng; (b) 1 phiên mới, đã đóng, ứng dụng thoát bình thường. **Đạt** |
| TC-27: Giới hạn dữ liệu theo tài khoản (web) | Hai tài khoản `driver`; tài khoản này yêu cầu dữ liệu và hồ sơ của tài khoản kia | Kỳ vọng: máy chủ từ chối | Bốn yêu cầu thống kê, phiên, sự kiện, hiệu chỉnh trả mã 403; chi tiết phiên trả mã 404. **Đạt** |
| TC-32: Ghi sự kiện khi giám sát qua web | Gửi video có ngáp, sau đó là khung hình đen | Kỳ vọng: sự kiện trong CSDL trùng với cảnh báo đã trả về | 3 sự kiện `yawn` và 1 sự kiện `no_face`, trùng khớp hoàn toàn. **Đạt** |
| TC-36: Mất CSDL khi đang giám sát qua web | Tắt PostgreSQL trong lúc gửi khung hình | Kỳ vọng: vẫn trả kết quả, báo lỗi lưu trữ, tự phục hồi khi CSDL hoạt động lại | Nhận tiếp 272 kết quả và 1 thông báo lỗi ghi; REST trả mã 503, kết nối mới bị đóng với mã 1013; phục hồi khi CSDL chạy lại. **Đạt** |

*Bảng 3.4. Tổng hợp kết quả kiểm thử chức năng tiêu biểu*

### 3.3.2. Đánh giá độ chính xác và hiệu quả của hệ thống

Các số liệu trong mục này đo trên **phiên bản desktop**. Phiên bản web dùng cùng thuật toán, ngưỡng và tệp mô hình, nhưng có tốc độ khung hình thấp hơn và ảnh được nén JPEG, nên các số liệu này **không được suy ra** cho phiên bản web. `[CẦN BỔ SUNG SỐ LIỆU THỰC NGHIỆM: độ chính xác của phiên bản web với webcam trên trình duyệt]`

Độ chính xác được đánh giá ở hai cấp: cấp **mô hình** trên dữ liệu bộ dữ liệu công khai, và cấp **hệ thống hoàn chỉnh** trên dữ liệu thời gian thực từ webcam.

#### a) Đánh giá mô hình trên tập kiểm tra tách theo phiên

Kết quả dưới đây thu được khi chạy lại `train.py` trên CSDL hiện tại. Tập kiểm tra được tách **theo phiên** nên không có khung hình nào của cùng một đoạn video xuất hiện đồng thời ở tập huấn luyện và tập kiểm tra.

- **Mô hình khung hình:** tập kiểm tra 22.102 khung hình (17.512 tỉnh táo, 4.590 ngáp). Lớp tỉnh táo đạt precision 0,99, recall 0,97, F1 0,98. Lớp ngáp đạt precision 0,88, recall 0,96, F1 0,92. Độ chính xác tổng 0,97.
- **Mô hình cửa sổ:** tập kiểm tra 4.947 cửa sổ (4.326 tỉnh táo, 621 ngáp). Lớp tỉnh táo đạt precision 1,00, recall 1,00. Lớp ngáp đạt precision 0,97, recall 1,00, F1 0,98. Độ chính xác tổng 1,00 (làm tròn hai chữ số).
- **Ma trận nhầm lẫn của mô hình cửa sổ** (hàng là thực tế, cột là dự đoán): tỉnh táo [4.309 ; 17], ngáp [2 ; 619]. Như vậy có 17 cửa sổ tỉnh táo bị nhận nhầm là ngáp và 2 cửa sổ ngáp bị bỏ sót.
- **Năm đặc trưng quan trọng nhất** của mô hình cửa sổ: `jaw_frac` (0,264), `yawn_frac` (0,222), `jaw_max` (0,165), `mar_mean` (0,154), `mar_max` (0,115). Cả năm đều là đặc trưng miệng, phù hợp với bài toán phân biệt ngáp.

**Lưu ý khi diễn giải.** Các chỉ số này cần được hiểu với ba giới hạn:

1. Nhãn ngáp của YawDD được cắt tự động bằng chính ngưỡng hệ số há miệng và MAR. Đây cũng là nguồn của các đặc trưng đầu vào quan trọng nhất, nên mô hình về bản chất học lại quy tắc gán nhãn và điểm số mang tính lạc quan.
2. Dữ liệu chỉ có hai lớp; mô hình không đánh giá được khả năng phát hiện buồn ngủ.
3. Dữ liệu là video ghi sẵn từ góc camera của YawDD, khác với điều kiện webcam thực tế.

Vì vậy, đánh giá trên dữ liệu thời gian thực ở phần b là căn cứ chính cho độ chính xác của hệ thống.

#### b) Đánh giá hệ thống trên dữ liệu thời gian thực

Hệ thống hoàn chỉnh được đánh giá bằng `evaluate.py` với các chỉ số đã cài đặt: độ chính xác theo khung hình; precision, recall, F1 theo từng trạng thái; tỷ lệ phát hiện cảnh báo; số lần báo nhầm buồn ngủ và số lần báo nhầm trên phút; độ trễ cảnh báo; tỷ lệ nhận diện đúng người dùng. Số liệu tổng hợp được tính bằng chính các hàm của `evaluate.py` trên năm lần chạy DK1 đến DK5 (10.523 khung hình được chấm điểm).

Nhóm thực hiện thêm **thí nghiệm so sánh chế độ**: chạy cùng bộ kịch bản ở chế độ chỉ dùng luật MediaPipe (tham số `--model-window "" --model-frame ""`), nhằm đo đóng góp của mô hình tự huấn luyện.

| Chỉ số đánh giá thực nghiệm | Giá trị ghi nhận | Nguồn số liệu |
|---|---|---|
| Mô hình khung hình: độ chính xác / F1 lớp ngáp (tập kiểm tra tách theo phiên) | 0,97 / 0,92 | `train.py` |
| Mô hình cửa sổ: độ chính xác / F1 lớp ngáp (tập kiểm tra tách theo phiên) | 1,00 / 0,98 | `train.py` |
| Độ chính xác theo khung hình, điều kiện DK1 | 88,4% (1.973 khung hình) | `report.md` DK1 |
| Độ chính xác theo khung hình, tổng hợp DK1–DK5 | 90,3%; theo từng điều kiện từ 84,5% (ngồi xa) đến 97,2% (ngược sáng) | 5 lần chạy |
| Tỷ lệ phát hiện cảnh báo ở kịch bản phải cảnh báo (TC-03, TC-04, TC-10, TC-11) | 100% ở cả 5 điều kiện | 5 lần chạy |
| Precision / recall / F1 trạng thái buồn ngủ (DK1–DK5) | 66,3% / 100% / 79,7% | 5 lần chạy |
| F1 trạng thái ngáp / nhìn chỗ khác / không thấy mặt (DK1–DK5) | 99,9% / 97,6% / 95,7% | 5 lần chạy |
| Số lần báo nhầm buồn ngủ ở 7 kịch bản không buồn ngủ (DK1–DK5) | 28 lần, tương đương 4,47 lần mỗi phút | 5 lần chạy |
| Số kịch bản Đạt | 35 trên 55 lượt (DK1: 6/11) | 5 lần chạy |
| Tỷ lệ nhận diện đúng người dùng đã đăng ký (DK1, sau khi loại hồ sơ trùng) | 100% (81/81 lần) | `report.md` DK1 |
| Người lạ được xử lý bằng hồ sơ mặc định (TC-16) | Đúng | Kiểm thử nhóm B |
| So sánh chế độ: độ chính xác khung hình / số kịch bản Đạt / số lần báo nhầm | Chỉ dùng luật: 95,3% / 6 / 6; có mô hình (DK1): 88,4% / 6 / 7 | 2 lần chạy |

*Bảng 3.5. Tổng hợp số liệu thực nghiệm về độ chính xác và hiệu quả của hệ thống*

**Nhận xét kết quả.**

- **Độ nhạy cao, độ đặc hiệu chưa tốt.** Hệ thống không bỏ sót lần nào: mọi kịch bản buồn ngủ (TC-03, TC-04, TC-10) đều có cảnh báo ở cả 5 điều kiện, recall trạng thái buồn ngủ đạt 100%. Ngược lại, precision chỉ 66,3%: trong ma trận nhầm lẫn tổng hợp, 894 trên 6.033 khung hình tỉnh táo bị nhận là buồn ngủ. Đây là nguyên nhân chính khiến chỉ 35 trên 55 lượt kịch bản đạt.
- **Nguồn báo nhầm tập trung ở vài hành vi.** Phân bố 28 lần báo nhầm theo kịch bản: chớp mắt liên tục (TC-02) 13 lần, không đạt ở cả 5 điều kiện; nói chuyện và cười (TC-09) 6 lần; cúi nhìn xuống (TC-07) 4 lần; quay đầu (TC-05, TC-06) 4 lần; ngáp (TC-08) 1 lần. Với chớp mắt liên tục, các lần nhắm ngắn nối tiếp nhau bị bộ trung bình 8 khung hình và dung sai mở mắt 0,4 giây gộp thành một khoảng nhắm mắt kéo dài. Khi cười, mắt nheo lại làm tăng hệ số nhắm mắt. Đây là các điểm cần điều chỉnh ngưỡng hoặc bổ sung dữ liệu huấn luyện.
- **Các trạng thái khác được nhận biết tốt.** F1 trạng thái ngáp đạt 99,9%, phân biệt rõ với nói chuyện. Trạng thái nhìn chỗ khác đạt 97,6%.
- **Độ trễ cảnh báo đo được không phản ánh độ trễ thực.** Công cụ kiểm thử báo độ trễ trung bình 0,02–0,4 giây, thấp hơn ngưỡng thiết kế 1 giây. Nguyên nhân là người kiểm thử đã nhắm mắt ngay trong 3 giây chuẩn bị, nên cảnh báo đã bật trước khi bắt đầu ghi. Chỉ số này vì vậy không được dùng để kết luận; độ trễ theo thiết kế là 1,0 giây cho mức 1 và 2,0 giây cho mức 2.
- **Nhận diện người dùng.** Ở lần chạy DK1 đầu tiên, CSDL chứa hai hồ sơ của cùng một người (độ tương đồng chéo trung bình 0,751, gần bằng độ tương đồng giữa các mẫu trong cùng hồ sơ là 0,778). Hai hồ sơ cạnh tranh nhau nên tỷ lệ nhận diện "đúng" ở các lần chạy đầu chỉ từ 13,4% đến 91,6%. Sau khi loại hồ sơ trùng, lần chạy lại DK1 đạt 100%. Lần chạy DK1 đầu tiên vì vậy được thay bằng lần chạy lại trong số liệu tổng hợp. Kết quả này cho thấy hệ thống cần ngăn đăng ký trùng thay vì chỉ cảnh báo (TC-14 phát hiện đúng trùng lặp với điểm 0,95).
- **Đóng góp của mô hình tự huấn luyện chưa rõ.** Chế độ chỉ dùng luật đạt độ chính xác khung hình 95,3%, so với 88,4% của chế độ có mô hình ở DK1, trong khi số kịch bản Đạt và số lần báo nhầm gần như nhau. Do mô hình chỉ học hai lớp tỉnh táo và ngáp, còn trạng thái buồn ngủ ở cả hai chế độ đều do luật quyết định, kết quả này phù hợp với phân tích tại mục 3.3.2a. Mỗi chế độ mới chạy một lần với một người, nên chênh lệch chưa đủ cơ sở thống kê để kết luận chế độ nào tốt hơn.

### 3.3.3. Đánh giá hiệu năng và bảo mật hệ thống

#### a) Hiệu năng xử lý

Để đo chi phí tính toán của từng bước một cách lặp lại được, nhóm chạy đúng các hàm của hệ thống (`FaceTracker`, `raw_features`, `normalize`, `Detector.update`, `FaceID`) trên 900 khung hình (300 khung hình đầu của 3 video YawDD thư mục `Dash`, độ phân giải 640×480, trùng với độ phân giải của webcam dùng khi giám sát) trên máy tại Bảng 3.1. Phép đo không tính thời gian chờ camera, vẽ giao diện và hiển thị. Phép đo được thực hiện hai lần: trước và sau khi áp dụng điều chỉnh số luồng dự đoán trình bày bên dưới.

| Tác vụ đo lường | Trước điều chỉnh (trung bình) | Phiên bản hiện tại (trung bình) | Phiên bản hiện tại (phân vị 95%) |
|---|---|---|---|
| Đọc một khung hình từ tệp video | 1,36 ms | 1,31 ms | 1,55 ms |
| Định vị khuôn mặt, điểm mốc, blendshape (MediaPipe) | 8,35 ms | 7,92 ms | 8,86 ms |
| Tính đặc trưng thô và chuẩn hóa | 0,09 ms | 0,09 ms | 0,17 ms |
| Cập nhật bộ quyết định, chế độ luật | 0,12 ms | 0,10 ms | 0,13 ms |
| Cập nhật bộ quyết định, chế độ mô hình khung hình | 36,46 ms | 8,62 ms | 9,46 ms |
| Cập nhật bộ quyết định, chế độ mô hình cửa sổ (mặc định) | 43,89 ms | 10,56 ms | 12,08 ms |
| Trích véc-tơ khuôn mặt SFace (gồm căn chỉnh) | 4,52 ms | 4,44 ms | 4,86 ms |
| So khớp với 58 véc-tơ đã đăng ký | 0,08 ms | 0,07 ms | 0,10 ms |
| **Tổng xử lý một khung hình, chế độ mô hình cửa sổ** | **52,37 ms** | **18,60 ms** | **20,73 ms** |
| Trần tốc độ xử lý tương ứng | khoảng 19 khung hình/giây | khoảng 54 khung hình/giây | |
| Khởi tạo `FaceTracker` / `FaceID` / nạp mô hình cửa sổ | 0,69 s / 0,13 s / 1,09 s | 0,58 s / 0,08 s / 1,11 s | |
| Tốc độ khung hình thực tế với webcam, đo trong công cụ kiểm thử (DK1–DK5) | | 22,9–28,7 khung hình/giây | |
| CPU khi giám sát 2 phút (% tổng 32 luồng, TC-21) | | trung bình 3,0%, cao nhất 4,3% | |
| Bộ nhớ khi giám sát 2 phút (TC-21) | | trung bình 465 MB, cao nhất 469 MB | |

*Bảng 3.6. Kết quả đo lường hiệu năng các tác vụ chính của phiên bản desktop*

**Phân tích và tối ưu.** Ở lần đo đầu, định vị khuôn mặt bằng MediaPipe chỉ tốn khoảng 8 ms, trong khi bước dự đoán bằng mô hình Extra Trees chiếm phần lớn thời gian (khoảng 44 ms), giới hạn tốc độ xử lý ở mức khoảng 19 khung hình/giây, thấp hơn tốc độ 30 khung hình/giây thông thường của webcam.

Nhóm xác định nguyên nhân: hai mô hình được lưu với tham số `n_jobs = -1` (dùng mọi luồng CPU) từ lúc huấn luyện. Khi dự đoán từng mẫu đơn lẻ, chi phí phân chia công việc cho các luồng lớn hơn nhiều so với lượng tính toán thực tế. Thử nghiệm đo riêng hàm dự đoán, mỗi cấu hình 200 lần trên một mẫu, cho kết quả:

- Mô hình cửa sổ: 47,40 ms khi `n_jobs = -1`, còn 11,65 ms khi `n_jobs = 1`.
- Mô hình khung hình: 43,77 ms khi `n_jobs = -1`, còn 8,85 ms khi `n_jobs = 1`.

Từ kết quả này, hàm `load_model()` được bổ sung bước đặt `n_jobs = 1` khi nạp mô hình. Điều chỉnh này không thay đổi kết quả dự đoán, vì số luồng chỉ ảnh hưởng đến cách phân chia tính toán. Ở phiên bản hiện tại, tổng thời gian xử lý mỗi khung hình giảm từ 52,37 ms xuống 18,60 ms (khoảng 2,8 lần), và trần tốc độ xử lý khoảng 54 khung hình/giây đã vượt tốc độ của webcam.

**Hiệu năng phiên bản web.** Nhóm đo bằng chương trình khách của nhóm kịch bản C trên cùng một máy, nên số liệu không gồm độ trễ mạng thực tế và thời gian vẽ của trình duyệt. Chương trình khách giới hạn tốc độ gửi ở khoảng 15 khung hình/giây như giao diện thật.

| Chỉ số | 1 luồng camera (40 giây) | 4 luồng đồng thời (30 giây) |
|---|---|---|
| Tốc độ khung hình mỗi luồng | 12,8 khung hình/giây | 10,6–10,7 khung hình/giây |
| Thời gian xử lý trên máy chủ, trung bình | 22,2 ms | 77,9–78,9 ms |
| Thời gian xử lý trên máy chủ, phân vị 95% | 31,2 ms | 107,8–113,0 ms |
| Thời gian từ khi gửi ảnh đến khi nhận kết quả, trung bình | 24,7 ms | 87,9–89,4 ms |
| Thời gian từ khi gửi ảnh đến khi nhận kết quả, phân vị 95% | 34,2 ms | 122,6–126,7 ms |
| Dung lượng trung bình mỗi ảnh JPEG | 22,6 KB | 21,8–25,2 KB |

*Bảng 3.7. Kết quả đo hiệu năng máy chủ của phiên bản web*

Với một luồng, việc truyền qua WebSocket chỉ cộng thêm khoảng 2,5 ms so với thời gian xử lý. Khi có bốn luồng, thời gian xử lý tăng khoảng 3,5 lần do các luồng cùng tranh chấp CPU, nhưng vẫn giữ được trên 10 khung hình/giây, phù hợp với giới hạn bốn luồng mặc định.

**Ảnh hưởng của tốc độ khung hình đến bộ quyết định.** Các ngưỡng cảnh báo buồn ngủ tính theo giây nên không phụ thuộc FPS. Ngược lại, cửa sổ đặc trưng và bộ làm mượt tính theo số khung hình. Ở 12,8 khung hình/giây, cửa sổ 45 khung hình dài khoảng 3,5 giây, so với 1,5 giây ở 30 khung hình/giây; bộ làm mượt 10 khung hình dài khoảng 0,8 giây. Trạng thái trên web vì vậy có thể đổi chậm hơn phiên bản desktop. Đây là điểm cần đánh giá và hiệu chỉnh riêng.

#### b) Bảo mật và quyền riêng tư

Đối với **phiên bản desktop**:

- **Xử lý cục bộ:** sau lần tải mô hình đầu tiên, hệ thống không kết nối mạng. Hình ảnh camera chỉ tồn tại trong bộ nhớ trong lúc xử lý, không được lưu ra đĩa.
- **Dữ liệu sinh trắc học:** chỉ véc-tơ 128 chiều được lưu trong bảng `faces`, không lưu ảnh khuôn mặt. Tuy nhiên tệp `monitor.db` không được mã hóa, và bất kỳ ai có quyền đọc tệp trên máy đều đọc được các véc-tơ này.
- **Truy vấn an toàn:** mọi câu lệnh SQL có dữ liệu đầu vào đều dùng tham số hóa (dấu `?`), tránh tấn công chèn mã SQL qua tên người dùng. Riêng câu lệnh nâng cấp lược đồ dùng chuỗi định dạng, nhưng chỉ với tên bảng và tên cột cố định trong mã nguồn.
- **Không có xác thực:** người dùng có thể chỉ định hồ sơ bất kỳ bằng tham số `--user`. Điều này chấp nhận được với ứng dụng cá nhân; nhu cầu nhiều người dùng được đáp ứng bằng phiên bản web.

Đối với **phiên bản web**:

- **Xác thực và phân quyền:** mọi REST API chứa dữ liệu đều yêu cầu JWT; WebSocket kiểm tra token trước khi tạo phiên. Quyền được kiểm tra ở máy chủ, không dựa vào giao diện. Các kịch bản TC-25 đến TC-28 xác nhận cơ chế này.
- **Mật khẩu:** chỉ lưu giá trị băm bcrypt, không lưu mật khẩu gốc.
- **Hình ảnh:** khung hình rời khỏi thiết bị của người dùng để gửi đến máy chủ, chỉ tồn tại trong bộ nhớ và không được ghi ra đĩa. Khi triển khai thật cần dùng HTTPS để mã hóa đường truyền.
- **Truy vấn an toàn:** SQLAlchemy tham số hóa giá trị đầu vào; khóa ngoại và ràng buộc vai trò được cưỡng chế ở CSDL.
- **Các điểm chưa đáp ứng:** chưa giới hạn số lần đăng nhập sai; chưa có đổi hoặc khôi phục mật khẩu, thu hồi token và xóa tài khoản; token được lưu trong `localStorage` nên có thể bị đọc nếu trang bị chèn mã độc; token của WebSocket nằm trên đường dẫn nên có thể xuất hiện trong nhật ký máy chủ; véc-tơ khuôn mặt chưa được mã hóa.

## Tiểu kết chương 3

Chương 3 đã trình bày kết quả cài đặt đầy đủ các chức năng theo thiết kế: đăng ký khuôn mặt và hiệu chỉnh, nhận diện và tự chuyển hồ sơ, giám sát thời gian thực, cảnh báo đa kênh, thu thập và nạp dữ liệu, huấn luyện, kiểm thử tự động và lưu trữ ở phiên bản desktop; tài khoản, giám sát trên trình duyệt, thống kê và lịch sử ở phiên bản web.

Trên tập kiểm tra tách theo phiên, mô hình cửa sổ đạt F1 0,98 cho lớp ngáp, nhưng kết quả này mang tính lạc quan do cách gán nhãn tự động. Phép đo hiệu năng đã phát hiện điểm nghẽn ở bước dự đoán của mô hình; sau khi điều chỉnh số luồng dự đoán, tổng thời gian xử lý mỗi khung hình giảm từ khoảng 52 ms xuống khoảng 19 ms. Lỗi không đóng phiên khi tắt cửa sổ dòng lệnh cũng đã được khắc phục và kiểm chứng.

Kiểm thử trên dữ liệu thời gian thực ở năm điều kiện cho độ chính xác theo khung hình 90,3%, phát hiện đủ 100% kịch bản buồn ngủ và rời vị trí, nhận diện đúng người dùng 100% sau khi loại hồ sơ trùng; 10 trên 11 kịch bản kiểm thử thủ công đạt yêu cầu. Ở phiên bản web, 14 trên 14 kịch bản phía máy chủ đạt yêu cầu và máy chủ giữ được trên 10 khung hình/giây với bốn luồng đồng thời; giao diện trên trình duyệt và độ chính xác với webcam chưa được kiểm thử. Điểm yếu chính là báo nhầm buồn ngủ khi chớp mắt liên tục, cười hoặc cúi nhìn, với precision trạng thái buồn ngủ 66,3%. Các kết quả này là căn cứ để tổng kết đóng góp, hạn chế và hướng phát triển của đề tài trong phần Kết luận.
