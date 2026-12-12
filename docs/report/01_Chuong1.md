# CHƯƠNG 1: TỔNG QUAN VỀ HỆ THỐNG

## 1.1. Tổng quan về phân tích trạng thái khuôn mặt và giám sát buồn ngủ bằng thị giác máy tính

### 1.1.1. Khái niệm và đặc điểm

#### a) Khái niệm buồn ngủ và các biểu hiện quan sát được trên khuôn mặt

Buồn ngủ là trạng thái chuyển tiếp giữa tỉnh táo và giấc ngủ, trong đó mức độ chú ý, tốc độ phản xạ và khả năng xử lý thông tin của con người suy giảm. Trạng thái này không xuất hiện đột ngột mà diễn tiến dần qua các dấu hiệu có thể quan sát từ bên ngoài. Trong phạm vi đề tài, nhóm tập trung vào bốn nhóm biểu hiện trên khuôn mặt và đầu:

- **Biểu hiện ở mắt:** thời gian nhắm mắt mỗi lần chớp kéo dài, mắt lim dim (mí mắt khép một phần), hoặc nhắm hẳn trong nhiều giây. Đây là dấu hiệu quan trọng nhất và được nghiên cứu nhiều nhất.
- **Biểu hiện ở miệng:** ngáp, tức há miệng to, thường kèm cử động tròn môi, kéo dài vài giây. Ngáp là dấu hiệu sớm của mệt mỏi nhưng cần được phân biệt với nói chuyện hoặc cười.
- **Biểu hiện ở tư thế đầu:** gật gù, đầu cúi dần xuống khi mắt nhắm.
- **Biểu hiện mất tập trung:** quay mặt khỏi hướng cần tập trung trong thời gian dài, hoặc rời khỏi vị trí làm việc.

#### b) Khái niệm hệ thống phân tích trạng thái khuôn mặt

Phân tích trạng thái khuôn mặt bằng trí tuệ nhân tạo là quá trình sử dụng thị giác máy tính để định vị khuôn mặt, trích xuất các đặc trưng hình học và biểu cảm, sau đó suy luận trạng thái của con người. Lĩnh vực này có quan hệ gần với tính toán cảm xúc (affective computing), trong đó cử động khuôn mặt thường được mô tả theo hệ thống mã hóa cử động khuôn mặt FACS của Ekman và Friesen [8]. Tùy mục tiêu, đầu ra có thể là cảm xúc cơ bản (vui, buồn, giận...) hoặc trạng thái sinh lý và nhận thức (tỉnh táo, buồn ngủ, mất tập trung). Đề tài thuộc nhóm thứ hai.

Trong phạm vi đề tài, **hệ thống giám sát buồn ngủ và nhận diện người dùng thời gian thực qua camera** được định nghĩa là phần mềm chạy trên máy tính cá nhân hoặc trên trình duyệt web, liên tục thu khung hình từ webcam, nhận diện người dùng đang ngồi trước camera, theo dõi các biểu hiện nêu trên và phát cảnh báo khi phát hiện dấu hiệu buồn ngủ, ngáp hoặc mất tập trung.

#### c) Đặc điểm của hệ thống

Hệ thống có hai phiên bản dùng chung phần lõi phân tích: **phiên bản desktop** chạy cục bộ và **phiên bản web** có máy chủ, phục vụ nhiều tài khoản. Dựa trên kiến trúc và mã nguồn thực tế, hệ thống có năm đặc điểm chính:

- **Không tiếp xúc, chi phí thấp:** chỉ dùng webcam thông thường và CPU, không cần cảm biến đeo, camera hồng ngoại hay GPU.
- **Kết hợp nhiều nguồn tín hiệu:** đặc trưng hình học tự tính từ điểm mốc (EAR, MAR, pitch, roll), hệ số biểu cảm và góc quay đầu do mô hình học sẵn MediaPipe cung cấp, cùng mô hình phân loại do nhóm tự huấn luyện.
- **Cá nhân hóa theo người dùng:** mỗi người dùng có hồ sơ mức nền riêng được đo trong 8 giây hiệu chỉnh; hệ thống tự nhận ra người dùng bằng khuôn mặt để áp dụng đúng hồ sơ.
- **Xét yếu tố thời gian:** quyết định không dựa trên một khung hình đơn lẻ mà trên cửa sổ 45 khung hình, kèm bộ đếm thời gian nhắm mắt, cơ chế làm mượt và vùng trễ nhằm hạn chế báo nhầm.
- **Lưu trữ và đo lường được:** toàn bộ phiên làm việc, mẫu dữ liệu, sự kiện cảnh báo và mẫu khuôn mặt được lưu trong cơ sở dữ liệu quan hệ (SQLite ở phiên bản desktop, PostgreSQL ở phiên bản web); công cụ kiểm thử theo kịch bản cho phép đo độ chính xác một cách lặp lại.

### 1.1.2. Thực trạng và nhu cầu ứng dụng công nghệ hiện nay

#### a) Thực trạng các giải pháp giám sát hiện có

Giám sát trạng thái người điều khiển phương tiện (Driver Monitoring System, DMS) là lĩnh vực ứng dụng thương mại phổ biến nhất của công nghệ phát hiện buồn ngủ qua camera. Tại châu Âu, các giao thức đánh giá an toàn Euro NCAP có tính điểm cho chức năng phát hiện buồn ngủ, và hệ thống giám sát người lái đang dần trở thành công nghệ an toàn bắt buộc [11]. Tuy nhiên, các giải pháp này có những đặc điểm sau:

- Được tích hợp sẵn vào phương tiện bởi nhà sản xuất, hoặc bán dưới dạng thiết bị camera hành trình chuyên dụng cho doanh nghiệp vận tải, đi kèm nền tảng đám mây và dịch vụ trả phí theo thuê bao [12], [13].
- Hướng đến khách hàng doanh nghiệp quản lý đội xe, ít phù hợp với người dùng cá nhân.
- Dữ liệu hình ảnh khi phát hiện sự kiện thường được gửi về trung tâm giám sát hoặc nền tảng của nhà cung cấp để phân tích [12].

Đối với các nền tảng gọi xe công nghệ, việc quản lý mệt mỏi của tài xế hiện chủ yếu dựa trên dữ liệu thời gian làm việc. Ví dụ, nền tảng Grab công bố sử dụng hệ thống quản lý mệt mỏi dựa trên khoa học dữ liệu để nhắc tài xế nghỉ ngơi khi làm việc quá lâu, và sử dụng nhận diện khuôn mặt qua ảnh tự chụp chủ yếu cho mục đích xác thực danh tính [14]. Cách tiếp cận dựa trên thời gian làm việc không phản ánh trực tiếp trạng thái tỉnh táo tức thời của tài xế.

Ở phía các phương pháp mã nguồn mở, cách tiếp cận phổ biến là tính chỉ số EAR từ điểm mốc khuôn mặt và so với một ngưỡng cố định. Cách làm này đơn giản nhưng có ba hạn chế mà nhóm đã gặp trong quá trình thử nghiệm ban đầu: báo nhầm với người có mắt nhỏ tự nhiên; giá trị EAR giảm giả tạo khi người dùng quay đầu do một bên mắt bị che khuất; và không phân biệt được ngáp với nói chuyện, cười.

#### b) Nhu cầu ứng dụng công nghệ

Từ thực trạng trên, có thể xác định nhu cầu về một giải pháp:

- Chạy được trên thiết bị phổ thông với webcam sẵn có, không phụ thuộc phần cứng chuyên dụng hay dịch vụ đám mây.
- Phát hiện trực tiếp các biểu hiện trên khuôn mặt theo thời gian thực, thay vì chỉ suy luận gián tiếp từ thời gian làm việc.
- Thích ứng với đặc điểm khuôn mặt và tư thế ngồi của từng người, nhận ra ai đang sử dụng để áp dụng thiết lập phù hợp.
- Phân biệt được buồn ngủ với các hành vi tự nhiên như quay đầu, cúi nhìn, nói chuyện, cười, nhằm giảm báo nhầm gây phiền toái.
- Có khả năng mở rộng sang nhóm người dùng có nhu cầu cao như tài xế xe công nghệ.

## 1.2. Các công nghệ và thuật toán cốt lõi

### 1.2.1. Tổng quan các công nghệ sử dụng

Hệ thống được xây dựng bằng Python và JavaScript cùng các thư viện mã nguồn mở. Bảng 1.1 trình bày công nghệ của phần lõi phân tích và phiên bản desktop, Bảng 1.2 trình bày công nghệ bổ sung của phiên bản web. Số phiên bản được ghi nhận từ các môi trường đã cài đặt của dự án.

| Công nghệ | Phiên bản | Vai trò trong hệ thống |
|---|---|---|
| Python | 3.15.2 | Ngôn ngữ lập trình của phần lõi, phiên bản desktop và máy chủ web |
| OpenCV (`opencv-python`) | 5.0.0 | Đọc khung hình từ webcam và video, vẽ giao diện giám sát, chạy mô hình nhận diện khuôn mặt SFace (`cv2.FaceRecognizerSF`) |
| MediaPipe (Tasks API, Face Landmarker) | 1.2.2 | Phát hiện khuôn mặt, trích xuất 478 điểm mốc 3D, hệ số biểu cảm blendshape và ma trận biến đổi khuôn mặt |
| NumPy | 2.5.4 | Tính toán véc-tơ đặc trưng |
| pandas | 3.1.1 | Đọc dữ liệu từ CSDL, xuất tập dữ liệu CSV, tổng hợp báo cáo kiểm thử |
| scikit-learn | 1.9.1 | Huấn luyện và đánh giá mô hình `ExtraTreesClassifier` |
| joblib | 1.6.0 | Lưu và nạp mô hình đã huấn luyện |
| SQLite (`sqlite3`) | Thư viện chuẩn | Cơ sở dữ liệu cục bộ `monitor.db` |
| pygame-ce | 2.5.8 | Phát âm thanh cảnh báo (tiếng bíp 700 Hz và 1400 Hz) |
| pyttsx3 | 2.99 | Đọc câu cảnh báo bằng giọng nói tiếng Việt |
| Pillow | 13.0.0 | Vẽ chữ tiếng Việt có dấu (Unicode) lên khung hình |

*Bảng 1.1. Các công nghệ và thư viện của phần lõi và phiên bản desktop*

| Công nghệ | Phiên bản | Vai trò trong phiên bản web |
|---|---|---|
| FastAPI, Uvicorn | 0.166.0, 0.56.0 | Khung phát triển REST API và WebSocket, máy chủ ứng dụng [17] |
| PostgreSQL (Docker `postgres:16-alpine`) | 16 | Cơ sở dữ liệu của phiên bản web [22] |
| SQLAlchemy, psycopg, Alembic | 2.1.10, 3.3.10, 1.20.1 | Ánh xạ đối tượng – quan hệ, kết nối PostgreSQL, quản lý phiên bản lược đồ |
| PyJWT, bcrypt | 2.15.1, 5.1.0 | Ký và kiểm tra mã thông báo, băm mật khẩu |
| OpenCV (`opencv-python-headless`) | 5.1.0 | Giải mã ảnh và chạy SFace trên máy chủ, không có phần giao diện |
| React, React Router | 18.3.1, 6.30.6 | Xây dựng giao diện và điều hướng trang [18] |
| Vite, Tailwind CSS | 5.4.21, 3.4.19 | Đóng gói mã nguồn giao diện, định dạng hiển thị |
| Recharts, axios, lucide-react | 2.15.4, 1.22.0, 0.468.0 | Biểu đồ thống kê, gọi REST API, biểu tượng |
| API chuẩn của trình duyệt | — | `getUserMedia` mở camera, Canvas vẽ lớp phủ, Web Audio phát tiếng bíp, SpeechSynthesis đọc cảnh báo |

*Bảng 1.2. Các công nghệ bổ sung của phiên bản web*

Máy chủ web dùng cùng phiên bản MediaPipe 1.2.2, scikit-learn 1.9.1 và joblib 1.6.0 với phiên bản desktop nên nạp được trực tiếp các tệp mô hình đã huấn luyện.

*Ghi chú:* tệp `requirements.txt` ghi ràng buộc `numpy<2`, trong khi môi trường `.venv` thực tế đang dùng NumPy 2.5.4. Nhóm ghi nhận điểm không nhất quán này để điều chỉnh tệp cấu hình ở bước hoàn thiện.

### 1.2.2. Mô hình điểm mốc khuôn mặt MediaPipe Face Landmarker

MediaPipe là khung phát triển các đường ống xử lý tri giác do Google công bố [3]. Mô-đun Face Landmarker kế thừa mô hình hình học bề mặt khuôn mặt của Kartynnik và cộng sự [2]. Mô hình này ước lượng lưới khuôn mặt 3D từ ảnh của một camera thông thường và đủ nhẹ để chạy thời gian thực. Trong hệ thống, Face Landmarker được khởi tạo với một khuôn mặt (`num_faces=1`), bật hai đầu ra bổ sung và trả về ba nhóm thông tin [15]:

1. **478 điểm mốc khuôn mặt** dạng tọa độ chuẩn hóa $(x, y, z)$, gồm 468 điểm lưới mặt và 10 điểm mống mắt. Hệ thống nhân tọa độ với kích thước ảnh, trong đó $z$ được nhân với chiều rộng ảnh để cùng tỷ lệ với $x$.
2. **Hệ số biểu cảm (blendshape):** các giá trị trong đoạn $[0, 1]$ mô tả mức độ của từng cử động khuôn mặt, tương tự khái niệm đơn vị cử động trong FACS [8]. Hệ thống sử dụng `eyeBlinkLeft`, `eyeBlinkRight` (mức nhắm mắt), `jawOpen` (mức há hàm), `mouthFunnel`, `mouthPucker` (mức tròn môi), `mouthSmileLeft`, `mouthSmileRight` (mức cười) và `mouthClose` (mức khép môi).
3. **Ma trận biến đổi khuôn mặt** $4 \times 4$, từ đó trích ra ma trận quay $R$ ($3 \times 3$) để tính góc quay ngang của đầu.

Mô hình `face_landmarker.task` được tự động tải về thư mục tạm của hệ điều hành ở lần chạy đầu. Nếu không khởi tạo được Tasks API, hệ thống tự chuyển sang API FaceMesh thế hệ cũ. Ở chế độ này không có blendshape, và mức nhắm mắt được ước lượng gián tiếp từ EAR.

**Hiệu chỉnh hệ số há miệng.** Để phân biệt ngáp với cười và mím môi, hệ thống không dùng trực tiếp `jawOpen` mà tính hệ số hiệu dụng $J$. Gọi $j$ là `jawOpen`, $f = \max(\text{mouthFunnel}, 0{,}5 \cdot \text{mouthPucker})$, $s$ là trung bình hai hệ số cười và $c$ là `mouthClose`:

$$J = \min\big(1,\; j + 0{,}18 f \cdot \mathbb{1}[j > 0{,}22]\big)$$

Sau đó, nếu $c > 0{,}35$ thì $J \leftarrow J(1 - 0{,}7c)$; nếu $s > 0{,}30$ và $j < 0{,}65$ thì $J \leftarrow J(1 - 0{,}65 s)$. Cuối cùng $J$ được giới hạn trong $[0, 1]$. Cơ sở của quy tắc này là ngáp thường đi kèm há hàm và tròn môi, trong khi cười có hệ số cười cao và mím môi có hệ số khép môi cao.

**Góc quay ngang (yaw).** Từ ma trận quay $R$:

$$\theta_{yaw} = \operatorname{atan2}(R_{0,2},\, R_{2,2}) \cdot \frac{180}{\pi}$$

Hệ thống lưu giá trị $yaw = \theta_{yaw} / 100$, nghĩa là $yaw = 0{,}25$ tương ứng quay khoảng $25^\circ$. Khi không có ma trận (chế độ dự phòng), góc quay được ước lượng từ vị trí đầu mũi (điểm 1) so với hai gò má (điểm 234 và 454):

$$yaw \approx \operatorname{clip}\!\left(\left(\frac{x_{mui} - x_{234}}{x_{454} - x_{234}} - 0{,}5\right) \cdot 1{,}6,\; -0{,}9,\; 0{,}9\right)$$

### 1.2.3. Các đặc trưng hình học: EAR, MAR và tư thế đầu

#### a) Tỷ lệ khung mắt EAR

Chỉ số EAR do Soukupová và Čech đề xuất [1] dùng sáu điểm mốc quanh mỗi mắt $p_1, \dots, p_6$, trong đó $p_1, p_4$ là hai khóe mắt và $p_2, p_3, p_5, p_6$ nằm trên mí trên và mí dưới:

$$EAR = \frac{\lVert p_2 - p_6 \rVert + \lVert p_3 - p_5 \rVert}{2\,\lVert p_1 - p_4 \rVert}$$

EAR gần như không đổi khi mắt mở và giảm nhanh về gần 0 khi mắt nhắm. Hệ thống dùng các điểm mốc MediaPipe `[362, 385, 387, 263, 373, 380]` cho mắt trái và `[33, 160, 158, 133, 153, 144]` cho mắt phải, và tính khoảng cách trong không gian 3D để giảm méo khi đầu nghiêng.

Khi người dùng quay đầu với $|yaw| > 0{,}12$ (khoảng $12^\circ$), mắt phía xa camera bị che khuất một phần nên EAR của mắt đó giảm giả tạo. Khi đó hệ thống chỉ dùng EAR của mắt gần camera, xác định là mắt có độ rộng 2D lớn hơn. Ngược lại, EAR là trung bình của hai mắt. Nguyên tắc tương tự được áp dụng cho hệ số nhắm mắt của MediaPipe: khi quay đầu, hệ thống lấy giá trị nhỏ hơn của hai mắt (mắt "mở hơn"), vì khi buồn ngủ thật thì cả hai mắt đều nhắm.

#### b) Tỷ lệ mở miệng MAR

MAR được tính từ tám điểm mốc miệng `[78, 308, 13, 14, 81, 178, 311, 402]`, ký hiệu $m_0, \dots, m_7$, trong đó $m_0, m_1$ là hai khóe miệng và ba cặp còn lại là các điểm đối xứng trên môi trên và môi dưới:

$$MAR = \frac{\lVert m_2 - m_3 \rVert + \lVert m_4 - m_5 \rVert + \lVert m_6 - m_7 \rVert}{3\,\lVert m_0 - m_1 \rVert}$$

MAR lớn khi miệng mở theo chiều dọc. Hệ thống coi $MAR > 0{,}45$ là miệng mở rõ, có thể là ngáp.

#### c) Góc gật đầu (pitch) và góc nghiêng đầu (roll)

Hệ thống ước lượng mức gật đầu tương đối $pitch$ bằng vị trí đầu mũi so với trung điểm hai khóe mắt ngoài, chuẩn hóa theo chiều cao khuôn mặt (từ trung điểm mắt đến cằm, điểm 152):

$$pitch = \frac{y_{mui} - y_{mat}}{\lVert e_{mat} - p_{152} \rVert}$$

Góc nghiêng $roll$ (độ) là góc của đường nối hai khóe mắt ngoài (điểm 33 và 263) so với phương ngang. Sau hiệu chỉnh, hệ thống dùng độ lệch $dpitch = pitch - pitch_{nen}$. Giá trị âm rõ rệt ($dpitch < -0{,}13$) được hiểu là đầu đang cúi gục.

### 1.2.4. Chỉ số PERCLOS và đặc trưng cửa sổ thời gian

PERCLOS là tỷ lệ thời gian mí mắt khép phần lớn trong một khoảng quan sát. Nghiên cứu của Dinges và cộng sự cho Cục Quản lý An toàn Giao thông Đường cao tốc Hoa Kỳ (NHTSA) kết luận PERCLOS là thước đo đáng tin cậy và có giá trị nhất trong các chỉ số mắt được khảo sát để đánh giá mức tỉnh táo [4]. Ưu điểm của PERCLOS là tập trung vào các lần khép mi chậm, kéo dài thay vì các lần chớp mắt nhanh bình thường.

Hệ thống hiện thực hóa tư tưởng của PERCLOS trên **cửa sổ trượt 45 khung hình** (khoảng 1,5 đến 2 giây ở 25–30 khung hình/giây). Với mỗi khung hình, véc-tơ đặc trưng sau chuẩn hóa gồm bảy thành phần $[ear_n, mar, dpitch, roll, yaw, blink, jaw]$. Từ một cửa sổ, hệ thống tính 18 đặc trưng thống kê như trong Bảng 1.3.

| Nhóm | Đặc trưng | Ý nghĩa |
|---|---|---|
| Mắt (EAR) | `ear_mean`, `ear_min`, `ear_std` | Trung bình, nhỏ nhất, độ lệch chuẩn của $ear_n$ |
| Mắt (EAR) | `closed_frac` | Tỷ lệ khung hình có $ear_n < 0{,}75$ |
| Miệng | `mar_mean`, `mar_max`, `yawn_frac` | Trung bình, lớn nhất của MAR; tỷ lệ khung hình có $MAR > 0{,}45$ |
| Đầu | `pitch_mean`, `pitch_min`, `roll_abs` | Mức gật đầu trung bình, nhỏ nhất; độ nghiêng tuyệt đối trung bình |
| Quay đầu | `yaw_abs_mean`, `yaw_abs_max`, `away_frac` | Mức quay đầu; tỷ lệ khung hình có $\lvert yaw \rvert > 0{,}25$ |
| Nhắm mắt (MediaPipe) | `blink_mean`, `blink_max`, `blink_closed_frac` | Mức nhắm mắt; **tỷ lệ khung hình có $blink > 0{,}5$, tương đương PERCLOS** |
| Há hàm (MediaPipe) | `jaw_max`, `jaw_frac` | Mức há hàm lớn nhất; tỷ lệ khung hình có $jaw > 0{,}38$ |

*Bảng 1.3. Mười tám đặc trưng cửa sổ thời gian*

### 1.2.5. Hiệu chỉnh cá nhân hóa và chuẩn hóa đặc trưng

Độ mở mắt tự nhiên, độ cao ngồi và góc đặt camera khác nhau giữa các người dùng. Vì vậy hệ thống thực hiện **hiệu chỉnh 8 giây** khi người dùng nhìn thẳng với mắt mở bình thường. Gọi $\mathcal{F}$ là tập khung hình thu được, ưu tiên các khung hình nhìn thẳng ($|yaw| < 0{,}12$) nếu có ít nhất 10 khung hình như vậy. Mức nền được xác định như sau:

$$ear_{nen} = P_{80}\{EAR_t\}_{t \in \mathcal{F}}, \quad pitch_{nen} = \operatorname{median}\{pitch_t\}, \quad b_0 = \operatorname{clip}\big(\operatorname{median}\{blink_t\},\, 0,\, 0{,}6\big)$$

trong đó $P_{80}$ là phân vị thứ 80. Mức nền $b_0$ phản ánh hệ số nhắm mắt khi người dùng đang mở mắt bình thường; với người có mắt hẹp, $b_0$ có thể lớn hơn 0. Nếu thu được ít hơn 10 khung hình có khuôn mặt, hiệu chỉnh thất bại và yêu cầu kiểm tra camera, ánh sáng.

Các đặc trưng thô được chuẩn hóa theo mức nền:

$$ear_n = \frac{EAR}{ear_{nen}}, \qquad b_{ear} = \operatorname{clip}\!\left(\frac{0{,}90 - ear_n}{0{,}40},\, 0,\, 1\right), \qquad b_{mp} = \operatorname{clip}\!\left(\frac{blink - b_0}{1 - b_0},\, 0,\, 1\right)$$

Hệ số nhắm mắt cuối cùng kết hợp hai nguồn khi người dùng nhìn gần thẳng, để bắt được cả trạng thái lim dim mà MediaPipe có thể đánh giá thấp:

$$blink_n = \begin{cases} \max(b_{mp},\; 0{,}85 \cdot b_{ear}) & \text{nếu } |yaw| < 0{,}25 \\ b_{mp} & \text{ngược lại} \end{cases}$$

Tương tự, hệ số há miệng kết hợp $J$ với MAR: đặt $j_{mar} = \operatorname{clip}((MAR - 0{,}15)/0{,}65, 0, 1)$, khi đó $jaw = \max\big(J,\; j_{mar} \cdot (0{,}85 \text{ nếu } J > 0{,}18 \text{, ngược lại } 0{,}45)\big)$. Mức nền được lưu kèm số phiên bản công thức (`BASE_VER = 3`); khi cách tính đặc trưng thay đổi, mức nền cũ tự động bị bỏ và người dùng được yêu cầu hiệu chỉnh lại.

### 1.2.6. Thuật toán phân loại Extra Trees

Extremely Randomized Trees (Extra Trees) là phương pháp học tập hợp gồm nhiều cây quyết định do Geurts, Ernst và Wehenkel đề xuất [5]. Khác với rừng ngẫu nhiên (Random Forest), Extra Trees mặc định huấn luyện mỗi cây trên toàn bộ tập dữ liệu, và tại mỗi nút chọn **ngưỡng chia ngẫu nhiên** cho từng đặc trưng ứng viên, sau đó giữ phép chia tốt nhất theo tiêu chí độ thuần khiết Gini. Việc ngẫu nhiên hóa mạnh giúp giảm phương sai của mô hình và rút ngắn thời gian huấn luyện. Xác suất dự đoán lớp $k$ cho mẫu $x$ là trung bình xác suất của $T$ cây:

$$\hat{P}(y = k \mid x) = \frac{1}{T} \sum_{t=1}^{T} P_t(y = k \mid x)$$

Hệ thống sử dụng cài đặt `ExtraTreesClassifier` của scikit-learn [6] cho hai mô hình:

- **Mô hình khung hình** (`model_frame.joblib`): 300 cây, đầu vào là véc-tơ 7 đặc trưng của một khung hình.
- **Mô hình cửa sổ** (`model_window.joblib`): 400 cây, đầu vào là 18 đặc trưng cửa sổ (Bảng 1.3).

Cả hai mô hình dùng `min_samples_leaf = 2` và trọng số mẫu cân bằng lớp $w_c = \frac{N}{K \cdot N_c}$, với $N$ là tổng số mẫu, $K$ là số lớp, $N_c$ là số mẫu của lớp $c$. Riêng mô hình cửa sổ, các mẫu "tỉnh táo nhưng đang quay mặt" (`away_frac > 0,2`) được nhân đôi trọng số để mô hình học được rằng quay mặt không phải là buồn ngủ. Nhóm chọn Extra Trees vì phù hợp với dữ liệu dạng bảng có số đặc trưng nhỏ, dự đoán nhanh trên CPU, cho biết mức độ quan trọng của từng đặc trưng, và theo ghi nhận trong quá trình phát triển thì tương thích tốt với phiên bản scikit-learn và NumPy mới mà nhóm sử dụng.

### 1.2.7. Nhận diện khuôn mặt bằng mô hình SFace

SFace là phương pháp học biểu diễn khuôn mặt của Zhong và cộng sự [7], sử dụng hàm mất mát siêu cầu ràng buộc bởi hàm sigmoid (Sigmoid-Constrained Hypersphere Loss). Hàm mất mát này áp đặt ràng buộc nội lớp và liên lớp trên một siêu cầu, điều khiển bằng hai hàm co giãn gradient dạng sigmoid, nhằm cân bằng giữa việc kéo gần các mẫu cùng người và tránh quá khớp với nhãn nhiễu. Kho mô hình của OpenCV cung cấp mô hình SFace định dạng ONNX (`face_recognition_sface_2021dec.onnx`), dựa trên kiến trúc MobileFaceNet huấn luyện với hàm mất mát SFace [16].

Quy trình nhận diện trong hệ thống gồm các bước:

1. **Căn chỉnh:** dựng véc-tơ khuôn mặt dạng đầu ra của bộ phát hiện YuNet từ điểm mốc MediaPipe, gồm khung bao, tâm hai mắt (trung bình điểm 33–133 và 362–263), đầu mũi (điểm 1) và hai khóe miệng (điểm 61, 291). Sau đó gọi `alignCrop` để cắt và căn chỉnh khuôn mặt.
2. **Trích xuất đặc trưng:** mô hình SFace sinh véc-tơ 128 chiều, được chuẩn hóa về độ dài 1: $e = f / \lVert f \rVert$.
3. **So khớp:** do các véc-tơ đã chuẩn hóa, độ tương đồng cosine giữa hai khuôn mặt là tích vô hướng $\operatorname{sim}(e_a, e_b) = e_a \cdot e_b$. Mỗi người dùng đã đăng ký có khoảng 20–30 véc-tơ mẫu. Điểm của một người dùng $u$ là trung bình ba độ tương đồng cao nhất:

$$S(u) = \frac{1}{3} \sum_{i=1}^{3} \operatorname{sim}_{(i)}(e, \{e_u^{(k)}\})$$

Người dùng có điểm cao nhất được chấp nhận nếu $S \geq 0{,}363$, là ngưỡng cosine khuyến nghị cho mô hình SFace trong tài liệu của OpenCV. Ngược lại, khuôn mặt được xem là người lạ.

### 1.2.8. Cơ chế làm mượt và vùng trễ trong ra quyết định thời gian thực

Tín hiệu từ từng khung hình luôn có nhiễu. Nếu hiển thị trực tiếp trạng thái dự đoán của từng khung hình, giao diện sẽ "nhảy chữ" liên tục và cảnh báo bật tắt chập chờn. Hệ thống áp dụng ba kỹ thuật kinh điển trong xử lý tín hiệu và hệ thống điều khiển:

- **Bỏ phiếu đa số có ngưỡng:** trạng thái hiển thị chỉ đổi sang trạng thái mới khi trạng thái đó chiếm ít nhất tỷ lệ $\rho$ (mặc định $\rho = 0{,}6$) trong $W_s$ khung hình gần nhất (mặc định $W_s = 10$, khoảng 0,4 giây).
- **Vùng trễ (hysteresis):** trạng thái "nhìn chỗ khác" được bật khi $|yaw|$ vượt ngưỡng $\tau$ (mặc định $0{,}25$) nhưng chỉ tắt khi $|yaw|$ giảm dưới $0{,}8\tau$, nhờ đó tránh dao động khi góc quay nằm sát ngưỡng.
- **Bộ đếm thời gian có dung sai:** thời gian nhắm mắt chỉ được đặt lại khi mắt mở trở lại liên tục quá `release_after` giây (mặc định 0,4 giây). Cảnh báo đã bật được giữ tối thiểu `hold_alert` giây (mặc định 1,5 giây). Cách làm này tránh việc một lần hé mắt ngắn làm mất bộ đếm buồn ngủ.

Chi tiết cách các kỹ thuật này được kết hợp trong bộ quyết định trạng thái được trình bày tại mục 2.4.3.

### 1.2.9. Các bộ dữ liệu công khai được sử dụng

- **YawDD (Yawning Detection Dataset)** [9]: bộ video ghi hình người lái với nhiều đặc điểm khuôn mặt khác nhau (có hoặc không đeo kính), ở hai vị trí camera là dưới gương chiếu hậu (thư mục `Mirror`, gồm các video bình thường, nói chuyện, ngáp) và trên bảng điều khiển phía trước mặt (thư mục `Dash`). Hệ thống dùng YawDD để học phân biệt ngáp với trạng thái bình thường và nói chuyện. Do trong một video "ngáp" người được ghi hình chỉ ngáp vài giây, công cụ nạp dữ liệu tự cắt các đoạn há miệng liên tục dựa trên ngưỡng $jaw \geq 0{,}38$ hoặc $MAR \geq 0{,}45$ để gán nhãn ngáp.
- **NTHU-DDD (NTHU Driver Drowsiness Detection Dataset)** [10]: bộ dữ liệu được cung cấp cho cuộc thi phát hiện buồn ngủ tại hội thảo ACCV 2016, gồm các kịch bản có kính, không kính, ban đêm và kính râm. Hệ thống có công cụ nạp bộ dữ liệu này ở cả dạng ảnh chia theo thư mục lớp và dạng video kèm tệp nhãn. Tuy nhiên, tại thời điểm viết báo cáo, cơ sở dữ liệu của nhóm chưa chứa mẫu nào từ NTHU-DDD.

### 1.2.10. Kỹ thuật truyền thông thời gian thực và xác thực trên web

**WebSocket.** Phiên bản web phải gửi khung hình lên máy chủ và nhận kết quả nhiều lần mỗi giây. Với HTTP thông thường, mỗi lần trao đổi là một yêu cầu riêng kèm đầy đủ phần tiêu đề. WebSocket [19] thiết lập một kết nối TCP duy nhất qua bước bắt tay HTTP, sau đó hai bên gửi tin nhắn độc lập theo cả hai chiều, ở dạng văn bản hoặc nhị phân. Hệ thống gửi ảnh JPEG dạng nhị phân và nhận kết quả dạng JSON. Các thao tác không yêu cầu thời gian thực (đăng nhập, thống kê, lịch sử) dùng REST API.

**Xử lý khung hình mới nhất.** Nếu máy chủ xếp hàng mọi khung hình nhận được, độ trễ tăng dần khi tốc độ xử lý thấp hơn tốc độ gửi. Với bài toán cảnh báo, khung hình cũ không còn giá trị. Vì vậy máy chủ chỉ giữ khung hình mới nhất chưa xử lý và bỏ các khung hình cũ hơn; phía trình duyệt chỉ gửi khung hình kế tiếp khi đã nhận kết quả của khung hình trước, hoặc sau 1 giây không có phản hồi.

**JSON Web Token.** JWT [20] là chuỗi gồm phần tiêu đề, phần nội dung và chữ ký. Sau khi đăng nhập, máy chủ cấp một token chứa mã người dùng, vai trò và thời điểm hết hạn, ký bằng thuật toán HS256 với khóa bí mật của máy chủ. Ở các yêu cầu sau, máy chủ kiểm tra chữ ký và thời hạn thay vì lưu trạng thái đăng nhập.

**Băm mật khẩu bằng bcrypt.** Hàm bcrypt của Provos và Mazières [21] gắn muối ngẫu nhiên cho từng mật khẩu và có chi phí tính toán điều chỉnh được, nhằm làm chậm việc dò mật khẩu khi CSDL bị lộ. Do bcrypt chỉ xử lý 72 byte đầu, hệ thống từ chối mật khẩu dài hơn thay vì âm thầm cắt bớt.

## 1.3. Khảo sát các hệ thống tương tự

Nhằm xác định yêu cầu thực tiễn và định vị giải pháp, nhóm khảo sát bốn hệ thống có liên quan. Thông tin được tổng hợp từ tài liệu công bố của nhà cung cấp và báo chí chuyên ngành; các số liệu hiệu quả do nhà cung cấp tự công bố không được nhóm sử dụng để so sánh.

- **Smart Eye – Automotive Interior Sensing (tích hợp Affectiva Emotion AI)** [11]: Smart Eye mua lại Affectiva, công ty chuyên về AI nhận diện cảm xúc, vào năm 2021 và tích hợp công nghệ phân tích cảm xúc vào giải pháp giám sát nội thất xe. Hệ thống phân tích chuyển động đầu, hướng nhìn và biểu cảm khuôn mặt để phát hiện sớm buồn ngủ và mất tập trung, đồng thời đánh giá cảm xúc và trạng thái nhận thức của người trên xe. Ưu điểm là phạm vi phân tích rộng, bao gồm cả cảm xúc. Hạn chế là giải pháp được bán cho nhà sản xuất ô tô để tích hợp vào phương tiện mới, người dùng cá nhân không thể tự triển khai.
- **Seeing Machines – Guardian** [12]: giải pháp cho doanh nghiệp vận tải, gồm thiết bị trong cabin phát hiện mệt mỏi và mất tập trung, kết hợp trung tâm giám sát hoạt động liên tục và cổng thông tin cho quản lý đội xe. Theo mô tả công khai, camera chỉ ghi hình khi phát hiện sự kiện, và dữ liệu được gửi về trung tâm của nhà cung cấp để phân tích. Ưu điểm là có con người thẩm định sự kiện. Hạn chế là cần phần cứng chuyên dụng, phụ thuộc dịch vụ thuê bao và không có chức năng phân tích cảm xúc.
- **Samsara – Dual-Facing AI Dash Cam** [13]: camera hành trình hai chiều cho đội xe. Theo mô tả của nhà cung cấp, mô hình AI xét hơn 17 hành vi liên quan đến mệt mỏi như gật đầu, ngáp và nhắm mắt kéo dài; khi phát hiện buồn ngủ, thiết bị phát cảnh báo âm thanh trong cabin và gửi thông báo cho người quản lý. Hạn chế là cần thiết bị chuyên dụng, dữ liệu đi qua nền tảng đám mây của nhà cung cấp, và hướng tới khách hàng doanh nghiệp.
- **Grab – quản lý mệt mỏi và xác thực khuôn mặt tài xế** [14]: nền tảng gọi xe công nghệ công bố hệ thống quản lý mệt mỏi dựa trên khoa học dữ liệu, nhắc tài xế nghỉ khi làm việc quá lâu, và yêu cầu tài xế xác thực danh tính bằng ảnh tự chụp có kiểm tra người thật. Đây là hệ thống gần nhất với nhóm đối tượng tài xế xe công nghệ. Tuy nhiên, theo các tài liệu công bố, việc đánh giá mệt mỏi dựa trên dữ liệu thời gian làm việc chứ không phân tích liên tục biểu hiện khuôn mặt, và nhận diện khuôn mặt được dùng cho xác thực danh tính chứ không cho giám sát trạng thái.

Bảng 1.4 tổng hợp so sánh các chức năng chính. Ký hiệu "✓" là có, "✗" là không có, "—" là không có thông tin công bố.

| Tiêu chí | Smart Eye / Affectiva | Seeing Machines Guardian | Samsara AI Dash Cam | Grab | Đề tài |
|---|---|---|---|---|---|
| Phát hiện nhắm mắt / buồn ngủ qua camera | ✓ | ✓ | ✓ | ✗ (dựa trên thời gian làm việc) | ✓ |
| Phát hiện ngáp | — | — | ✓ | ✗ | ✓ |
| Phát hiện mất tập trung (quay đầu, rời vị trí) | ✓ | ✓ | ✓ | ✗ | ✓ |
| Phân tích cảm xúc | ✓ | ✗ | — | ✗ | ✗ (hướng phát triển) |
| Nhận diện danh tính bằng khuôn mặt | — | — | — | ✓ (xác thực khi đăng nhập) | ✓ (liên tục; desktop tự đổi hồ sơ, web đối chiếu với tài khoản) |
| Hiệu chỉnh ngưỡng theo từng người dùng | — | — | — | ✗ | ✓ |
| Chạy trên thiết bị phổ thông, không cần phần cứng chuyên dụng | ✗ | ✗ | ✗ | ✓ (điện thoại) | ✓ (máy tính và webcam) |
| Trang web thống kê, lịch sử và quản trị nhiều người dùng | — | ✓ | ✓ | — | ✓ (phiên bản web) |
| Xử lý và lưu trữ hoàn toàn cục bộ | — | ✗ | ✗ | ✗ | ✓ (phiên bản desktop) |
| Người dùng tự thu dữ liệu và huấn luyện lại mô hình | ✗ | ✗ | ✗ | ✗ | ✓ (phiên bản desktop) |
| Có công cụ kiểm thử, đo độ chính xác theo kịch bản | — | — | — | — | ✓ |
| Hướng tới người dùng cá nhân | ✗ | ✗ | ✗ | ✓ | ✓ |

*Bảng 1.4. Bảng tổng hợp và so sánh các chức năng chính của từng hệ thống*

**Khoảng trống nghiên cứu và định hướng của đề tài.** Kết quả so sánh cho thấy các giải pháp giám sát bằng camera hiện nay có năng lực phân tích mạnh nhưng gắn với phần cứng chuyên dụng, dịch vụ đám mây và khách hàng doanh nghiệp. Trong khi đó, giải pháp của nền tảng gọi xe tiếp cận trực tiếp tài xế nhưng chưa phân tích biểu hiện khuôn mặt theo thời gian thực. Chưa có giải pháp nào trong nhóm khảo sát kết hợp đồng thời các yếu tố: chạy trên thiết bị phổ thông, xử lý cục bộ, nhận diện liên tục người dùng để cá nhân hóa ngưỡng, và cho phép tự huấn luyện lại mô hình.

Từ khoảng trống đó, đề tài định hướng xây dựng một hệ thống gọn nhẹ dùng webcam, gồm phiên bản desktop xử lý cục bộ và phiên bản web bổ sung tài khoản, thống kê và quản trị. Hệ thống kết hợp mô hình học sẵn MediaPipe, đặc trưng hình học có hiệu chỉnh cá nhân và mô hình Extra Trees tự huấn luyện để phát hiện buồn ngủ, ngáp và mất tập trung; tích hợp nhận diện khuôn mặt SFace để tự động áp dụng hồ sơ từng người dùng. Hệ thống được thiết kế như nền tảng có thể mở rộng sang phân tích cảm xúc và sang nhóm tài xế xe công nghệ trong các giai đoạn tiếp theo.

## Tiểu kết chương 1

Chương 1 đã trình bày tổng quan về bài toán phân tích trạng thái khuôn mặt để giám sát buồn ngủ, các biểu hiện quan sát được và nhu cầu thực tế về một giải pháp chi phí thấp, cá nhân hóa. Chương cũng đã thiết lập cơ sở lý thuyết cho các thành phần cốt lõi của hệ thống, gồm mô hình điểm mốc MediaPipe Face Landmarker, các đặc trưng EAR, MAR, tư thế đầu, chỉ số PERCLOS trên cửa sổ thời gian, cơ chế hiệu chỉnh cá nhân hóa, thuật toán Extra Trees, mô hình nhận diện khuôn mặt SFace, các kỹ thuật làm mượt, vùng trễ, cùng kỹ thuật truyền thông thời gian thực và xác thực trên web. Kết quả khảo sát bốn hệ thống tương tự chỉ ra khoảng trống mà đề tài hướng tới. Đây là tiền đề để Chương 2 tiến hành phân tích yêu cầu và thiết kế chi tiết hệ thống.
