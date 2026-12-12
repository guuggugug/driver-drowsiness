# CHƯƠNG 2: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG

## 2.1. Phương pháp luận và quy trình phát triển

Để chuyển hóa nhu cầu thực tế thành đặc tả kỹ thuật một cách nhất quán và có khả năng mở rộng, đề tài kết hợp hai phương pháp luận là phân tích thiết kế hướng đối tượng và thiết kế lấy người dùng làm trung tâm, đồng thời tuân thủ một số nguyên tắc kiến trúc phù hợp với một ứng dụng thị giác máy tính thời gian thực, có cả phiên bản cục bộ và phiên bản web.

### 2.1.1. Phương pháp phân tích và thiết kế hướng đối tượng

Quá trình phân tích và thiết kế được thực hiện theo phương pháp phân tích và thiết kế hướng đối tượng (OOAD), sử dụng ngôn ngữ mô hình hóa thống nhất UML làm công cụ biểu diễn:

- ***Giai đoạn phân tích:*** xác định các tác nhân và chức năng hệ thống cung cấp thông qua biểu đồ ca sử dụng; làm rõ luồng xử lý chi tiết, các điểm rẽ nhánh và tình huống ngoại lệ thông qua biểu đồ hoạt động.
- ***Giai đoạn thiết kế:*** mô tả kiến trúc tổng thể, cấu trúc tĩnh của các thành phần bằng biểu đồ lớp, trình tự trao đổi thông điệp giữa các thành phần theo thời gian bằng biểu đồ tuần tự, và cấu trúc lưu trữ bằng mô hình thực thể liên kết.

Do hệ thống được viết bằng Python, mã nguồn kết hợp hai hình thức tổ chức: các **lớp** cho những thành phần có trạng thái cần duy trì qua nhiều khung hình (`FaceTracker`, `FaceID`, `Detector`), và các **mô-đun hàm** cho những thành phần xử lý thuần túy hoặc truy cập dữ liệu (`features`, `db`). Trên biểu đồ lớp, các mô-đun hàm được biểu diễn bằng lớp có khuôn mẫu `«module»` để thể hiện đầy đủ quan hệ phụ thuộc. Máy chủ web dùng lại ba lớp trên và bổ sung các lớp điều phối, lớp bộ chuyển đổi mô hình và lớp ánh xạ dữ liệu; giao diện web được tổ chức thành các thành phần (component) và hàm móc (hook) của React.

### 2.1.2. Phương pháp thiết kế lấy người dùng làm trung tâm

Hệ thống giám sát người dùng trong lúc họ đang tập trung làm việc. Vì vậy thiết kế tương tác tuân theo các nguyên tắc sau:

- ***Tối thiểu thao tác:*** ở phiên bản desktop, người dùng chỉ cần khởi động ứng dụng (nhấp đúp tệp `run_app.bat` hoặc chạy một lệnh). Việc nhận diện người dùng và áp dụng hồ sơ diễn ra tự động; trong khi chạy chỉ có hai phím tắt (`q` thoát, `c` hiệu chỉnh lại).
- ***Hiển thị rõ trạng thái hệ thống:*** khung khuôn mặt kèm tên người dùng, viền mắt đổi màu xanh/đỏ theo trạng thái mở/nhắm, thanh trạng thái hiển thị trạng thái hiện tại và độ tin cậy, dòng chỉ số đặc trưng phục vụ kiểm tra.
- ***Cảnh báo không phụ thuộc vào việc nhìn màn hình:*** cảnh báo được phát đồng thời bằng hình ảnh, âm thanh và giọng nói tiếng Việt, với hai mức cường độ khác nhau.
- ***Hạn chế làm phiền:*** ưu tiên giảm báo nhầm trong các hành vi tự nhiên (quay đầu, cúi nhìn, nói chuyện, cười) thông qua làm mượt, vùng trễ và phủ quyết; giọng nói có thời gian chờ giữa hai lần đọc.
- ***Nhất quán giữa hai phiên bản:*** phiên bản web dùng cùng câu cảnh báo, tần số bíp và quy ước màu mắt với phiên bản desktop. Giao diện web thích ứng theo kích thước màn hình: thanh điều hướng bên trái trên màn hình rộng được thay bằng nút mở menu trên màn hình hẹp.

### 2.1.3. Các quy tắc và nguyên lý kiến trúc tuân thủ

- ***Mô-đun hóa và một nguồn sự thật duy nhất:*** toàn bộ logic trích xuất đặc trưng nằm trong `features.py` và toàn bộ logic ra quyết định nằm trong `detector.py`. Các chương trình thu dữ liệu, nạp dữ liệu, huấn luyện, giám sát và kiểm thử đều dùng chung hai mô-đun này. Nhờ đó, đặc trưng dùng khi huấn luyện trùng khớp với đặc trưng dùng khi suy luận, và kết quả của công cụ kiểm thử phản ánh đúng hành vi của ứng dụng giám sát.
- ***Nguyên lý đơn trách nhiệm (SRP):*** mỗi thành phần đảm nhiệm một nhiệm vụ: `FaceTracker` chỉ định vị khuôn mặt và trả về điểm mốc, hệ số biểu cảm; `FaceID` chỉ trích xuất và so khớp véc-tơ khuôn mặt; `Detector` chỉ suy luận trạng thái và mức cảnh báo; `db` chỉ truy cập cơ sở dữ liệu.
- ***Nguyên lý đóng/mở (OCP):*** hàm `load_model()` chọn chiến lược dự đoán theo thứ tự ưu tiên mô hình cửa sổ, mô hình khung hình, luật dựa trên MediaPipe. Có thể thay đổi hoặc bổ sung mô hình mà không sửa vòng lặp giám sát. Khi nạp, hàm này đặt mô hình chạy một luồng (`n_jobs = 1`), vì ứng dụng dự đoán từng mẫu đơn lẻ (xem mục 3.3.3). Tương tự, `FaceTracker` tự chuyển sang API dự phòng khi API chính không khả dụng.
- ***Cấu hình tập trung:*** hàm `add_detector_args()` khai báo một lần toàn bộ 13 tham số ngưỡng của bộ quyết định, dùng chung cho `app.py` và `evaluate.py`, bảo đảm hai chương trình luôn chạy với cùng một bộ tham số. Máy chủ web cũng đọc giá trị mặc định từ chính hàm này.
- ***Phân tầng ở phiên bản web:*** hệ thống chia thành tầng trình diễn (React trên trình duyệt), tầng dịch vụ (FastAPI, gồm REST API và WebSocket), tầng lõi phân tích (`app/core`) và tầng dữ liệu (SQLAlchemy, PostgreSQL). Trình duyệt chỉ thu hình, vẽ và phát cảnh báo, không chứa logic ra quyết định. Mã nguồn giao diện và máy chủ nằm ở hai thư mục riêng, chỉ trao đổi qua REST API và WebSocket.
- ***Không chặn vòng lặp sự kiện:*** máy chủ web xử lý bất đồng bộ, nên các tác vụ tốn CPU hoặc chờ CSDL được chuyển sang luồng riêng để không làm chậm các kết nối khác.
- ***Nguyên tắc thiết kế cơ sở dữ liệu quan hệ:*** phiên bản desktop dùng SQLite, một hệ quản trị cơ sở dữ liệu quan hệ nhúng không cần máy chủ. Lược đồ được chuẩn hóa: mỗi thực thể (người dùng, phiên, mẫu, sự kiện, khuôn mặt) là một bảng riêng, liên kết bằng khóa ngoại tới khóa chính số nguyên. Bảng có số dòng lớn nhất (`samples`) được tạo chỉ mục theo khóa ngoại để tăng tốc truy vấn khi huấn luyện. Lược đồ có cơ chế nâng cấp tự động không làm mất dữ liệu (`_migrate()`), và mức nền hiệu chỉnh được gắn số phiên bản công thức (`base_ver`). Phiên bản web giữ nguyên năm thực thể này trên PostgreSQL, bổ sung thông tin tài khoản vào bảng `users` và quản lý lược đồ bằng Alembic.

## 2.2. Phân tích yêu cầu hệ thống

### 2.2.1. Phân tích người dùng và nhu cầu

Hệ thống hướng tới người dùng làm việc, học tập trước máy tính có webcam, và xem xét tài xế xe công nghệ là nhóm đối tượng áp dụng tiềm năng. Nhóm không thực hiện khảo sát định lượng. Vì vậy chân dung người dùng và bản đồ hành trình trình bày tại Phụ lục A là **giả định thiết kế**, được xây dựng từ trải nghiệm của các thành viên nhóm và quá trình thử nghiệm thực tế, không phải kết quả khảo sát. Bảng 2.1 tổng hợp các rào cản và nhu cầu tương ứng làm cơ sở cho các yêu cầu chức năng.

| Rào cản | Nhu cầu của người dùng |
|---|---|
| Người đang buồn ngủ thường không tự nhận biết chính xác mức độ suy giảm của bản thân | Được cảnh báo tự động và khách quan dựa trên biểu hiện thực tế |
| Giải pháp giám sát thương mại cần phần cứng chuyên dụng và dịch vụ trả phí | Chạy được trên máy tính và webcam sẵn có |
| Các công cụ đơn giản báo nhầm khi quay đầu, cúi nhìn, nói chuyện, cười | Phân biệt rõ buồn ngủ với các hành vi tự nhiên |
| Độ mở mắt tự nhiên và tư thế ngồi khác nhau giữa các người | Ngưỡng phát hiện được điều chỉnh theo từng người |
| Nhiều người có thể dùng chung một máy | Hệ thống tự nhận ra ai đang ngồi để áp dụng thiết lập phù hợp |
| Lo ngại về quyền riêng tư khi bị camera ghi hình | Không lưu ảnh khuôn mặt; có lựa chọn xử lý hoàn toàn cục bộ |
| Muốn xem lại mình thường mệt mỏi vào lúc nào, không phải cài đặt phần mềm phân tích | Giám sát trên trình duyệt, có tài khoản riêng, thống kê và lịch sử |
| Người quản lý cần theo dõi nhiều người dùng | Vai trò quản trị xem được dữ liệu của mọi tài khoản |
| Người dùng không phải lúc nào cũng nhìn màn hình | Cảnh báo bằng âm thanh và giọng nói, có phân cấp mức độ |

*Bảng 2.1. Tổng hợp rào cản và nhu cầu của người dùng*

### 2.2.2. Phân tích vai trò người dùng và câu chuyện người dùng

#### a) Phân loại vai trò

Ở **phiên bản desktop**, hệ thống không có tài khoản đăng nhập. Mọi chương trình chạy với quyền của người sử dụng máy tính, nên vai trò được phân chia theo **mục đích sử dụng**:

- **Người dùng:** người ngồi trước camera và được giám sát. Người dùng đăng ký khuôn mặt, hiệu chỉnh mắt, chạy ứng dụng giám sát và nhận cảnh báo. Người dùng chưa đăng ký được hệ thống xử lý dưới hồ sơ mặc định `khach`.
- **Người vận hành (huấn luyện và kiểm thử):** người chịu trách nhiệm chuẩn bị mô hình và đánh giá chất lượng, trong đồ án là các thành viên nhóm. Người vận hành thu thập dữ liệu có nhãn, nạp bộ dữ liệu công khai, huấn luyện mô hình, chạy kiểm thử tự động và điều chỉnh tham số ngưỡng.

Ở **phiên bản web**, vai trò là **quyền truy cập** do máy chủ kiểm soát, lưu trong cột `users.role`:

- **Người dùng (`driver`):** tự đăng ký tài khoản; giám sát, đăng ký khuôn mặt và hiệu chỉnh cho chính mình; chỉ xem được phiên, sự kiện và thống kê của mình. Mọi tài khoản tạo từ trang đăng ký đều có vai trò này.
- **Quản trị viên (`admin`):** có mọi quyền của người dùng; xem dữ liệu của tất cả tài khoản, lọc theo từng người, và có thể đăng ký khuôn mặt, hiệu chỉnh thay cho người khác. Tài khoản quản trị chỉ được tạo bằng dòng lệnh trên máy chủ (`init_db.py --create-admin`).

Trên giao diện web, người dùng được gọi là "tài xế". Báo cáo dùng thống nhất từ "người dùng".

Ngoài ra, hệ thống tương tác với các **tác nhân hệ thống**: webcam (nguồn khung hình), thiết bị âm thanh và bộ máy đọc văn bản của hệ điều hành (kênh cảnh báo), cùng các kho mô hình trực tuyến được dùng để tải mô hình `face_landmarker.task` và SFace ở lần chạy đầu.

Phiên bản web có thêm tác nhân hệ thống là camera, loa và bộ đọc văn bản do trình duyệt cung cấp. Ma trận chức năng theo vai trò được trình bày tại Phụ lục B.

#### b) Câu chuyện người dùng

Từ các nhu cầu tại Bảng 2.1, nhóm xây dựng các câu chuyện người dùng theo cấu trúc: "Là một *vai trò*, tôi muốn *hành động* để *đạt mục tiêu*". Danh sách đầy đủ được trình bày tại Phụ lục C. Đây là cơ sở để phân rã thành các yêu cầu chức năng tại mục 2.2.4.

### 2.2.3. Xác định quy trình nghiệp vụ

#### a) Danh sách các quy trình nghiệp vụ cốt lõi

Bảng 2.2 liệt kê bốn quy trình cốt lõi thể hiện giá trị chính của hệ thống. Các quy trình hỗ trợ (nạp bộ dữ liệu YawDD, nạp bộ dữ liệu NTHU-DDD, kiểm thử tự động theo kịch bản) được trình bày tại Phụ lục D.

| STT | Tên quy trình | Mục tiêu quy trình |
|---|---|---|
| QT1 | Quy trình đăng ký người dùng và hiệu chỉnh | Thu các véc-tơ đặc trưng khuôn mặt của người dùng từ nhiều góc nhìn để phục vụ nhận diện, sau đó đo mức nền của mắt và tư thế đầu để cá nhân hóa ngưỡng phát hiện. (Cơ sở lý thuyết tại mục 1.2.5 và 1.2.7) |
| QT2 | Quy trình giám sát và cảnh báo thời gian thực | Nhận diện người dùng, phân tích từng khung hình để xác định trạng thái, phát cảnh báo hai mức qua nhiều kênh và ghi nhận sự kiện vào cơ sở dữ liệu. (Cơ sở lý thuyết tại mục 1.2.2 đến 1.2.8) |
| QT3 | Quy trình thu thập dữ liệu và huấn luyện mô hình | Thu dữ liệu có nhãn từ webcam (hoặc từ bộ dữ liệu công khai), huấn luyện hai mô hình Extra Trees, đánh giá trên tập kiểm tra tách theo phiên và lưu mô hình để ứng dụng giám sát sử dụng. (Cơ sở lý thuyết tại mục 1.2.6) |
| QT4 | Quy trình giám sát qua ứng dụng web | Xác thực tài khoản, nhận khung hình từ trình duyệt qua WebSocket, phân tích trên máy chủ, trả kết quả để trình duyệt cảnh báo và lưu phiên vào PostgreSQL. (Cơ sở lý thuyết tại mục 1.2.10) |

*Bảng 2.2. Danh sách các quy trình nghiệp vụ cốt lõi*

#### b) Mô tả chi tiết các quy trình

**Quy trình 1: Quy trình đăng ký người dùng và hiệu chỉnh**

*Mục tiêu:* tạo hồ sơ nhận diện và hồ sơ mức nền cho một người dùng.

| Bước | Thực thể thực hiện | Nội dung xử lý nghiệp vụ | Biểu mẫu và dữ liệu |
|---|---|---|---|
| B1 | Người dùng | Chạy chương trình đăng ký với tên người dùng (`enroll.py --user <tên>`), tùy chọn `--add` để bổ sung mẫu vào hồ sơ cũ thay vì ghi đè | Tham số dòng lệnh |
| B2 | Hệ thống | Tải mô hình SFace (nếu chưa có), kết nối CSDL, lấy hoặc tạo bản ghi người dùng, nạp danh sách khuôn mặt của các người dùng khác | Bảng `users`, `faces` |
| B3 | Người dùng | Trong 10 giây, nhìn camera và lần lượt xoay đầu theo hướng dẫn trên màn hình: nhìn thẳng, sang trái, sang phải, ngẩng lên, cúi xuống | Màn hình đăng ký |
| B4 | Hệ thống | Với mỗi khung hình có khuôn mặt, cứ 0,3 giây trích một véc-tơ 128 chiều; hiển thị số mẫu đã lấy và cảnh báo khi không thấy mặt | Danh sách véc-tơ |
| B5 | Hệ thống | Kiểm tra số mẫu. Nếu ít hơn 8 mẫu, dừng và yêu cầu kiểm tra ánh sáng, camera | Thông báo lỗi |
| B6 | Hệ thống | So véc-tơ trung bình với các người dùng khác; nếu trùng với một người dùng đã đăng ký thì in cảnh báo | Thông báo cảnh báo |
| B7 | Hệ thống | Lưu các véc-tơ vào CSDL (xóa mẫu cũ của người dùng, trừ khi có `--add`) | Bảng `faces` |
| B8 | Người dùng và hệ thống | Hiệu chỉnh 8 giây: người dùng nhìn thẳng, mắt mở bình thường; hệ thống tính mức nền $ear_{nen}$, $pitch_{nen}$, $b_0$ | Màn hình hiệu chỉnh |
| B9 | Hệ thống | Lưu mức nền kèm số phiên bản công thức vào hồ sơ người dùng | Bảng `users` |

*Bảng 2.3. Đặc tả quy trình đăng ký người dùng và hiệu chỉnh*

*Luật nghiệp vụ cốt lõi:*

- Mỗi người dùng được định danh duy nhất bởi tên (ràng buộc `UNIQUE`).
- Cần tối thiểu 8 véc-tơ khuôn mặt hợp lệ để hoàn tất đăng ký; với 10 giây và chu kỳ lấy mẫu 0,3 giây, mỗi lần đăng ký thường thu được khoảng 20–30 véc-tơ.
- Hiệu chỉnh cần tối thiểu 10 khung hình có khuôn mặt; nếu có ít nhất 10 khung hình nhìn thẳng ($|yaw| < 0{,}12$) thì chỉ dùng các khung hình này.
- Mức nền chỉ có hiệu lực khi số phiên bản công thức lưu kèm khớp với phiên bản hiện tại (`BASE_VER = 3`).

**Quy trình 2: Quy trình giám sát và cảnh báo thời gian thực**

*Mục tiêu:* phát hiện buồn ngủ, ngáp, mất tập trung và rời vị trí của người dùng, phát cảnh báo kịp thời và ghi nhận sự kiện.

| Bước | Thực thể thực hiện | Nội dung xử lý nghiệp vụ | Biểu mẫu và dữ liệu |
|---|---|---|---|
| B1 | Người dùng | Khởi động ứng dụng giám sát (`run_app.bat` hoặc `app.py`), có thể chỉ định người dùng (`--user`) hoặc tắt nhận diện (`--no-faceid`) | Tham số dòng lệnh |
| B2 | Hệ thống | Nạp mô hình dự đoán theo thứ tự ưu tiên cửa sổ, khung hình, luật; khởi tạo âm thanh, camera, `FaceTracker`, `FaceID` và danh sách khuôn mặt đã đăng ký | Tệp `.joblib`, bảng `faces` |
| B3 | Hệ thống | Nếu có người dùng đã đăng ký: quan sát 3 giây và bỏ phiếu danh tính; chấp nhận nếu một tên chiếm ít nhất 60% số phiếu. Không nhận ra thì dùng hồ sơ `khach` | Màn hình nhận diện |
| B4 | Hệ thống | Nạp mức nền của người dùng; nếu chưa có hoặc đã lỗi thời thì chạy hiệu chỉnh 8 giây | Bảng `users` |
| B5 | Hệ thống | Tạo phiên giám sát mới (`kind = 'monitor'`) | Bảng `sessions` |
| B6 | Hệ thống | Với mỗi khung hình: định vị khuôn mặt; trích xuất và chuẩn hóa đặc trưng; khoảng mỗi 1 giây, khi người dùng nhìn gần thẳng, nhận diện lại danh tính | Véc-tơ đặc trưng |
| B7 | Hệ thống | Nếu 3 lần nhận diện liên tiếp cùng ra một người dùng khác đã có mức nền: kết thúc phiên cũ, chuyển hồ sơ, mở phiên mới, đặt lại bộ quyết định và đọc lời chào | Bảng `sessions` |
| B8 | Hệ thống | Bộ quyết định xác định trạng thái (tỉnh táo, buồn ngủ, ngáp, nhìn chỗ khác, không thấy mặt) và mức cảnh báo (0, 1, 2) | Trạng thái, mức |
| B9 | Hệ thống | Khi mức cảnh báo tăng hoặc loại cảnh báo thay đổi: ghi sự kiện vào CSDL (sự kiện ngáp tối đa một lần mỗi 5 giây) | Bảng `events` |
| B10 | Hệ thống | Phát cảnh báo: viền màu và dải chữ tiếng Việt; tiếng bíp 700 Hz mỗi 2 giây (mức 1) hoặc 1400 Hz mỗi 0,7 giây (mức 2); giọng nói tiếng Việt cách nhau tối thiểu 4 giây | Màn hình, loa |
| B11 | Người dùng | Nhấn `c` để hiệu chỉnh lại khi đổi chỗ ngồi hoặc ánh sáng; nhấn `q` hoặc đóng cửa sổ hình ảnh để thoát | Bàn phím, cửa sổ |
| B12 | Hệ thống | Khi thoát, kể cả khi người dùng đóng cửa sổ dòng lệnh hoặc chương trình dừng do lỗi: ghi thời điểm kết thúc phiên, giải phóng camera | Bảng `sessions` |

*Bảng 2.4. Đặc tả quy trình giám sát và cảnh báo thời gian thực*

*Luật nghiệp vụ cốt lõi:*

- Cảnh báo buồn ngủ mức 1 khi mắt nhắm liên tục từ `warn_after` = 1,0 giây; mức 2 từ `alarm_after` = 2,0 giây. Lần mở mắt ngắn hơn `release_after` = 0,4 giây không làm đặt lại bộ đếm.
- Không cảnh báo buồn ngủ khi người dùng đang quay mặt ($|yaw|$ vượt ngưỡng 0,25) hoặc đang ngáp. Quay mặt liên tục từ 2 giây thì nhắc "nhìn về phía trước"; không thấy khuôn mặt từ 1,5 giây thì cảnh báo "không thấy khuôn mặt".
- Thứ tự ưu tiên loại cảnh báo: buồn ngủ, sau đó ngáp, sau đó mất tập trung.
- Cảnh báo đã bật được giữ tối thiểu 1,5 giây.
- Nhận diện lại chỉ thực hiện khi $|yaw| < 0{,}2$; chỉ chuyển hồ sơ khi người dùng mới đã có mức nền hợp lệ và người dùng không được chỉ định thủ công.

**Quy trình 3: Quy trình thu thập dữ liệu và huấn luyện mô hình**

*Mục tiêu:* tạo mô hình phân loại riêng giúp tăng độ chính xác so với chỉ dùng luật.

| Bước | Thực thể thực hiện | Nội dung xử lý nghiệp vụ | Biểu mẫu và dữ liệu |
|---|---|---|---|
| B1 | Người vận hành | Chạy chương trình thu dữ liệu (`collect_data.py --user <tên>`); hệ thống hiệu chỉnh nếu chưa có mức nền | Màn hình thu dữ liệu |
| B2 | Người vận hành | Chọn nhãn bằng phím `0` (tỉnh táo), `1` (buồn ngủ), `2` (ngáp); nhấn `SPACE` để bắt đầu ghi | Bàn phím |
| B3 | Hệ thống | Mỗi lần bật ghi tạo một phiên mới (`kind = 'collect'`); mỗi khung hình có khuôn mặt sinh một mẫu 7 đặc trưng đã chuẩn hóa kèm nhãn; ghi theo lô 100 mẫu | Bảng `sessions`, `samples` |
| B4 | Người vận hành | Nhấn `SPACE` để dừng phiên; lặp lại với các nhãn khác (khuyến nghị ít nhất 3 phiên mỗi nhãn); nhấn `q` để thoát | Bàn phím |
| B5 | Người vận hành | (Tùy chọn) Nạp bộ dữ liệu công khai YawDD hoặc NTHU-DDD (Phụ lục D) | Bảng `samples` |
| B6 | Người vận hành | Chạy chương trình huấn luyện (`train.py`) | Dòng lệnh |
| B7 | Hệ thống | Đọc toàn bộ mẫu; loại bỏ mẫu cũ thiếu hệ số nhắm mắt; xuất `dataset_frames.csv`; in thống kê hệ số nhắm mắt, há miệng theo nhãn và cảnh báo nếu mẫu "buồn ngủ" có mắt mở gần bằng mẫu "tỉnh táo" | Tệp CSV, nhật ký |
| B8 | Hệ thống | Huấn luyện mô hình khung hình (300 cây); đánh giá trên 20% số phiên được tách riêng; huấn luyện lại trên toàn bộ dữ liệu và lưu | `model_frame.joblib` |
| B9 | Hệ thống | Tạo mẫu cửa sổ (45 khung hình, bước trượt 5) từ các phiên liên tục; chỉ giữ cửa sổ có một nhãn chiếm ít nhất 80%; xuất `dataset_windows.csv` | Tệp CSV |
| B10 | Hệ thống | Huấn luyện mô hình cửa sổ (400 cây), nhân đôi trọng số mẫu "tỉnh táo nhưng quay mặt"; đánh giá trên 25% số phiên tách riêng, in ma trận nhầm lẫn và 5 đặc trưng quan trọng nhất; huấn luyện lại trên toàn bộ dữ liệu và lưu | `model_window.joblib` |

*Bảng 2.5. Đặc tả quy trình thu thập dữ liệu và huấn luyện mô hình*

*Luật nghiệp vụ cốt lõi:*

- Mỗi mô hình chỉ được huấn luyện khi dữ liệu có ít nhất 2 nhãn khác nhau; chỉ đánh giá tách riêng khi có ít nhất 3 phiên.
- Việc chia tập huấn luyện và tập kiểm tra thực hiện **theo phiên** (`GroupShuffleSplit`), không theo từng mẫu, để tránh các khung hình liền kề của cùng một phiên rơi vào cả hai tập.
- Dữ liệu ảnh rời rạc (phiên có `kind` bắt đầu bằng `nthu_img`) không được dùng để tạo cửa sổ thời gian vì không có thứ tự thời gian thực.
- Khi ứng dụng giám sát nạp mô hình, mô hình có số đặc trưng đầu vào không khớp với bộ đặc trưng hiện tại sẽ bị bỏ qua và người vận hành được nhắc huấn luyện lại.

**Quy trình 4: Quy trình giám sát qua ứng dụng web**

*Mục tiêu:* cho phép người dùng giám sát ngay trên trình duyệt, với cùng bộ quyết định như phiên bản desktop.

| Bước | Thực thể thực hiện | Nội dung xử lý nghiệp vụ | Biểu mẫu và dữ liệu |
|---|---|---|---|
| B1 | Người dùng | Đăng ký hoặc đăng nhập bằng email và mật khẩu | Trang đăng ký, đăng nhập |
| B2 | Máy chủ | Kiểm tra mật khẩu bằng bcrypt, cấp JWT có thời hạn mặc định 720 phút | Bảng `users` |
| B3 | Người dùng | Bấm "Bắt đầu giám sát" và cho phép trình duyệt dùng camera | Trang giám sát |
| B4 | Máy chủ | Xác thực token khi mở WebSocket; tạo phiên `monitor`; nạp mức nền của tài khoản và các véc-tơ khuôn mặt đã đăng ký | Bảng `users`, `sessions`, `faces` |
| B5 | Trình duyệt | Thu nhỏ khung hình về chiều ngang tối đa 480 điểm ảnh, nén JPEG và gửi dạng nhị phân, tối đa khoảng 15 khung hình/giây | Tin nhắn WebSocket |
| B6 | Máy chủ | Nếu chưa có mức nền hợp lệ: dùng 8 giây đầu để hiệu chỉnh và lưu mức nền. Nếu đã có: phân tích khung hình, khoảng mỗi giây đối chiếu khuôn mặt với tài khoản | Bảng `users` |
| B7 | Máy chủ | Trả trạng thái, mức cảnh báo, chỉ số và tọa độ khuôn mặt; ghi sự kiện qua hàng đợi theo cùng quy tắc với Quy trình 2 | JSON, bảng `events` |
| B8 | Trình duyệt | Vẽ khung mặt, viền mắt, miệng; hiển thị dải cảnh báo, phát tiếng bíp và đọc câu cảnh báo | Màn hình, loa |
| B9 | Người dùng | Bấm "Dừng giám sát", hoặc đóng trang | Trang giám sát |
| B10 | Máy chủ | Lưu thống kê thời gian theo trạng thái và thời điểm kết thúc phiên, kể cả khi mất kết nối đột ngột | Bảng `sessions` |

*Bảng 2.6. Đặc tả quy trình giám sát qua ứng dụng web*

*Luật nghiệp vụ cốt lõi:*

- Kết nối WebSocket thiếu token hoặc token không hợp lệ bị đóng với mã 1008. Máy chủ xử lý tối đa `MAX_LIVE_STREAMS` = 4 luồng camera cùng lúc; luồng vượt giới hạn bị đóng với mã 1013.
- Phiên luôn thuộc về tài khoản đang đăng nhập. Khi khuôn mặt không khớp tài khoản, nhãn trên khung khuôn mặt chuyển sang màu cam, ghi "Người lạ" hoặc tên người nhận ra kèm chữ "(khác tài khoản)", nhưng hệ thống **không** tự chuyển hồ sơ, khác với phiên bản desktop.
- Khi mất CSDL trong lúc giám sát, việc phân tích và cảnh báo vẫn tiếp tục; người dùng nhận thông báo không lưu được dữ liệu.

### 2.2.4. Yêu cầu chức năng

Các yêu cầu chức năng dưới đây được xác định từ câu chuyện người dùng, các quy trình nghiệp vụ và đối chiếu với mã nguồn đã cài đặt. FR-01 đến FR-32 được xây dựng cho phiên bản desktop; FR-33 đến FR-44 dành cho phiên bản web. Phiên bản web dùng chung phần lõi nên cũng đáp ứng các yêu cầu về giám sát trạng thái từ FR-09 đến FR-15 và FR-17, FR-18.

| Nhóm chức năng | Mã FR | Mô tả chức năng |
|---|---|---|
| Quản lý người dùng và nhận diện | FR-01 | Hệ thống phải cho phép đăng ký khuôn mặt người dùng theo tên, thu véc-tơ đặc trưng từ nhiều góc nhìn trong 10 giây, yêu cầu tối thiểu 8 mẫu. |
| | FR-02 | Hệ thống phải cho phép bổ sung mẫu khuôn mặt cho người dùng đã đăng ký mà không xóa mẫu cũ. |
| | FR-03 | Hệ thống phải cảnh báo khi khuôn mặt đang đăng ký trùng khớp với một người dùng khác đã đăng ký. |
| | FR-04 | Hệ thống phải tự nhận diện người dùng khi khởi động giám sát; dùng hồ sơ mặc định khi không nhận ra. |
| | FR-05 | Hệ thống phải cho phép chỉ định người dùng thủ công và cho phép tắt chức năng nhận diện khuôn mặt. |
| | FR-06 | Hệ thống phải nhận diện lại người dùng định kỳ trong khi giám sát và tự chuyển hồ sơ khi một người dùng khác đã đăng ký ngồi vào vị trí. |
| Hiệu chỉnh cá nhân | FR-07 | Hệ thống phải đo mức nền của mắt, tư thế đầu và hệ số nhắm mắt trong 8 giây và lưu vào hồ sơ người dùng. |
| | FR-08 | Hệ thống phải cho phép hiệu chỉnh lại theo yêu cầu (phím tắt hoặc tham số) và tự yêu cầu hiệu chỉnh khi mức nền đã lỗi thời. |
| Giám sát trạng thái | FR-09 | Hệ thống phải trích xuất và chuẩn hóa đặc trưng khuôn mặt từ từng khung hình webcam theo thời gian thực. |
| | FR-10 | Hệ thống phải phân loại trạng thái người dùng thành: tỉnh táo, buồn ngủ, ngáp, nhìn chỗ khác, không thấy khuôn mặt. |
| | FR-11 | Hệ thống phải tự chọn chế độ dự đoán theo thứ tự ưu tiên: mô hình cửa sổ, mô hình khung hình, luật dựa trên MediaPipe. |
| | FR-12 | Hệ thống phải phát hiện buồn ngủ khi mắt nhắm kéo dài, lim dim hoặc gật đầu kèm nhắm mắt. |
| | FR-13 | Hệ thống phải phát hiện ngáp và phân biệt ngáp với nói chuyện, cười. |
| | FR-14 | Hệ thống phải phát hiện người dùng quay mặt khỏi phía trước và không coi trạng thái này là buồn ngủ. |
| | FR-15 | Hệ thống phải phát hiện khi không thấy khuôn mặt trong khung hình. |
| | FR-16 | Hệ thống phải hiển thị khung khuôn mặt kèm tên và điểm nhận diện, viền mắt đổi màu theo trạng thái mở/nhắm, thanh trạng thái kèm độ tin cậy và các chỉ số đặc trưng. |
| Cảnh báo | FR-17 | Hệ thống phải cảnh báo buồn ngủ hai mức theo thời gian nhắm mắt liên tục (mặc định 1,0 giây và 2,0 giây). |
| | FR-18 | Hệ thống phải cảnh báo khi phát hiện ngáp, khi quay mặt liên tục quá thời gian cho phép và khi không thấy khuôn mặt. |
| | FR-19 | Hệ thống phải cảnh báo bằng hình ảnh: viền màu quanh khung hình và dải chữ tiếng Việt mô tả loại cảnh báo. |
| | FR-20 | Hệ thống phải phát âm thanh cảnh báo với tần số và chu kỳ khác nhau theo mức độ. |
| | FR-21 | Hệ thống phải đọc câu cảnh báo bằng giọng nói tiếng Việt mà không làm gián đoạn vòng lặp xử lý. |
| | FR-22 | Hệ thống phải cho phép điều chỉnh các ngưỡng và thời gian cảnh báo qua tham số dòng lệnh. |
| Lưu trữ | FR-23 | Hệ thống phải ghi nhận phiên giám sát (thời điểm bắt đầu, kết thúc, người dùng) và tạo phiên mới khi chuyển người dùng. |
| | FR-24 | Hệ thống phải ghi nhận sự kiện cảnh báo gồm thời điểm, loại, mức và độ tin cậy. |
| | FR-25 | Hệ thống phải tự nâng cấp cơ sở dữ liệu từ phiên bản lược đồ cũ mà không làm mất dữ liệu. |
| Dữ liệu và huấn luyện | FR-26 | Hệ thống phải cho phép thu dữ liệu có nhãn từ webcam theo từng phiên ghi. |
| | FR-27 | Hệ thống phải cho phép nạp bộ dữ liệu video YawDD, tự cắt đoạn ngáp và đoạn bình thường, hỗ trợ chạy thử, xử lý song song và bỏ qua video đã nạp. |
| | FR-28 | Hệ thống phải cho phép nạp bộ dữ liệu NTHU-DDD dạng ảnh theo thư mục lớp hoặc dạng video kèm tệp nhãn, hỗ trợ tệp ánh xạ nhãn tùy chỉnh. |
| | FR-29 | Hệ thống phải huấn luyện mô hình khung hình và mô hình cửa sổ, đánh giá trên tập kiểm tra tách theo phiên và xuất tập dữ liệu ra tệp CSV. |
| Kiểm thử | FR-30 | Hệ thống phải cung cấp công cụ chạy các kịch bản kiểm thử có hướng dẫn trên màn hình, cho phép bỏ qua, làm lại hoặc dừng kịch bản. |
| | FR-31 | Hệ thống phải xuất báo cáo kiểm thử gồm độ chính xác theo khung hình, precision, recall, F1, ma trận nhầm lẫn, tỷ lệ phát hiện cảnh báo, số lần báo nhầm và độ trễ cảnh báo. |
| | FR-32 | Hệ thống phải tổng hợp kết quả nhiều lần kiểm thử theo điều kiện và đo tỷ lệ nhận diện đúng người dùng. |
| Tài khoản và phân quyền (web) | FR-33 | Hệ thống phải cho phép đăng ký tài khoản bằng tên, email và mật khẩu; từ chối tên hoặc email đã tồn tại và mật khẩu dưới 6 ký tự. |
| | FR-34 | Hệ thống phải cho phép đăng nhập, cấp JWT có thời hạn, đăng xuất và tự chuyển về trang đăng nhập khi token hết hạn. |
| | FR-35 | Hệ thống phải từ chối mọi yêu cầu dữ liệu và kết nối giám sát không có token hợp lệ. |
| | FR-36 | Hệ thống phải giới hạn người dùng trong dữ liệu của chính mình và cho phép quản trị viên xem dữ liệu của mọi tài khoản. |
| Giám sát trên web | FR-37 | Hệ thống phải giám sát qua camera của trình duyệt, trả kết quả theo thời gian thực và hiển thị lớp phủ khuôn mặt, trạng thái, các chỉ số, tốc độ khung hình và độ trễ. |
| | FR-38 | Trình duyệt phải cảnh báo bằng dải chữ, viền nháy, tiếng bíp và giọng nói tiếng Việt; người dùng tắt được âm thanh. |
| | FR-39 | Hệ thống phải cho phép đăng ký khuôn mặt 10 giây theo 5 hướng và hiệu chỉnh 8 giây trên trình duyệt; hiệu chỉnh lại được trong khi giám sát. |
| | FR-40 | Hệ thống phải đối chiếu khuôn mặt với tài khoản đang đăng nhập và hiển thị rõ khi khuôn mặt thuộc tài khoản khác hoặc là người lạ. |
| | FR-41 | Trình duyệt phải tự kết nối lại khi mất kết nối; máy chủ phải đóng phiên khi kết nối bị ngắt. |
| Thống kê và lịch sử (web) | FR-42 | Hệ thống phải hiển thị chỉ số tổng hợp và biểu đồ theo 24 giờ, 7 ngày hoặc 30 ngày; quản trị viên lọc được theo người dùng. |
| | FR-43 | Hệ thống phải hiển thị danh sách phiên có phân trang và chi tiết cảnh báo của từng phiên, lọc được theo loại. |
| Mở rộng mô hình (web) | FR-44 | Máy chủ phải hỗ trợ nạp mô hình phân loại biểu cảm PyTorch hoặc TensorFlow qua một giao diện chung mà không sửa bộ quyết định. |

*Bảng 2.7. Danh sách các yêu cầu chức năng*

### 2.2.5. Yêu cầu phi chức năng

Các yêu cầu phi chức năng được tổng hợp theo tám nhóm trong Bảng 2.8. Mỗi yêu cầu được đối chiếu với cách hệ thống hiện đáp ứng; chi tiết từng yêu cầu được trình bày tại Phụ lục E.

| Nhóm yêu cầu | Mô tả |
|---|---|
| Bảo mật (SEC) | Toàn bộ xử lý thực hiện cục bộ; sau khi tải mô hình ở lần chạy đầu, hệ thống không gửi dữ liệu ra mạng. Truy vấn CSDL dùng câu lệnh tham số hóa. Hệ thống không có cơ chế xác thực người dùng, tệp CSDL không được mã hóa. Các đặc điểm này áp dụng cho phiên bản desktop. Phiên bản web xác thực bằng JWT, băm mật khẩu bằng bcrypt, kiểm tra quyền ở máy chủ cho mọi yêu cầu dữ liệu. |
| Tính khả dụng và hiệu suất (AVL) | Xử lý thời gian thực trên CPU; thao tác ghi chậm (giọng nói) chạy ở luồng nền; vẽ chữ tiếng Việt chỉ trên vùng cần thiết của khung hình; quyết định dựa trên cửa sổ ngắn để phản hồi dưới khoảng 1,5 giây. Máy chủ web chạy mỗi luồng camera trên một luồng xử lý riêng và chỉ xử lý khung hình mới nhất. |
| Tính tin cậy và phục hồi (REL) | Không dừng đột ngột khi thiếu mô hình nhận diện, thiếu mô hình tự huấn luyện hoặc thiếu API MediaPipe mới; báo lỗi rõ ràng khi hiệu chỉnh hay đăng ký thất bại; phiên giám sát luôn được đóng khi thoát, kể cả khi đóng cửa sổ dòng lệnh hoặc gặp lỗi. Phiên bản web tự kết nối lại tối đa 8 lần với thời gian chờ tăng dần, tiếp tục cảnh báo khi mất CSDL, và đóng các phiên bị bỏ dở khi khởi động lại máy chủ. |
| Khả năng sử dụng (USE) | Khởi động bằng một thao tác; giao diện và cảnh báo bằng tiếng Việt; hướng dẫn trực tiếp trên màn hình khi đăng ký, hiệu chỉnh, thu dữ liệu, kiểm thử. Giao diện web hiển thị được trên nhiều kích thước màn hình. |
| Khả năng bảo trì và mở rộng (EXT) | Đặc trưng và bộ quyết định dùng chung cho mọi chương trình; cấu hình tham số tập trung; lược đồ CSDL tự nâng cấp; mức nền gắn số phiên bản công thức. Phiên bản web quản lý lược đồ bằng Alembic, cấu hình qua biến môi trường và có giao diện cắm thêm mô hình. |
| Khả năng tương thích (COM) | Chạy trên Windows với webcam thông thường; có chế độ dự phòng cho MediaPipe thế hệ cũ; có phông chữ dự phòng khi không tìm thấy phông hệ thống. Phiên bản web cần trình duyệt hỗ trợ `getUserMedia`, WebSocket và chỉ mở được camera qua HTTPS hoặc `localhost`. |
| Quyền riêng tư và bảo vệ dữ liệu (PRI) | Không lưu ảnh hay video từ webcam; chỉ lưu véc-tơ đặc trưng khuôn mặt và các chỉ số số học. Véc-tơ khuôn mặt là dữ liệu sinh trắc học nên chỉ được lưu cục bộ. Ở phiên bản web, khung hình được gửi đến máy chủ để phân tích nhưng không ghi ra đĩa; véc-tơ được lưu trong PostgreSQL của máy chủ. |
| Sử dụng tài nguyên (RES) | Chỉ theo dõi một khuôn mặt; nhận diện lại danh tính thưa (khoảng 1 giây một lần); ghi mẫu theo lô; nạp dữ liệu song song có giới hạn số tiến trình. Phiên bản web giới hạn số luồng camera đồng thời, dung lượng và kích thước mỗi ảnh. |

*Bảng 2.8. Danh sách các yêu cầu phi chức năng*

## 2.3. Phân tích chức năng và luồng hoạt động

### 2.3.1. Biểu đồ ca sử dụng

#### a) Sơ đồ ca sử dụng tổng quát của hệ thống

Các ca sử dụng được chia theo hai phiên bản. **Phiên bản desktop** (Hình 2.1) có hai tác nhân con người là **Người dùng** và **Người vận hành**, cùng tác nhân hệ thống **Webcam** cung cấp khung hình. Người vận hành kế thừa toàn bộ ca sử dụng của Người dùng, vì để kiểm thử cần thực hiện được các thao tác như người dùng thông thường. Ca sử dụng "Hiệu chỉnh mắt" được bao hàm (`include`) trong ca đăng ký khuôn mặt, ca thu thập dữ liệu và kiểm thử, và mở rộng (`extend`) ca giám sát khi chưa có mức nền hoặc người dùng yêu cầu hiệu chỉnh lại. Ca "Nhận diện người dùng" được bao hàm trong ca giám sát. Ca "Nhận cảnh báo" mở rộng ca giám sát khi mức cảnh báo lớn hơn 0.

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle
actor "Người dùng" as ND
actor "Người vận hành" as NVH
actor "Webcam" as CAM <<hệ thống>>
NVH -|> ND

rectangle "Hệ thống giám sát buồn ngủ và nhận diện người dùng" {
  usecase "UC-01 Đăng ký khuôn mặt" as UC01
  usecase "UC-02 Hiệu chỉnh mắt" as UC02
  usecase "UC-03 Giám sát buồn ngủ\nthời gian thực" as UC03
  usecase "UC-04 Nhận diện người dùng" as UC04
  usecase "UC-05 Nhận cảnh báo" as UC05
  usecase "UC-06 Thu thập dữ liệu\ntừ webcam" as UC06
  usecase "UC-07 Nạp bộ dữ liệu\ncông khai" as UC07
  usecase "UC-08 Huấn luyện mô hình" as UC08
  usecase "UC-09 Kiểm thử tự động\ntheo kịch bản" as UC09
  usecase "UC-10 Tổng hợp báo cáo\nkiểm thử" as UC10
}

ND --> UC01
ND --> UC03
NVH --> UC06
NVH --> UC07
NVH --> UC08
NVH --> UC09
NVH --> UC10
UC01 ..> UC02 : <<include>>
UC06 ..> UC02 : <<include>>
UC09 ..> UC02 : <<include>>
UC03 ..> UC04 : <<include>>
UC02 ..> UC03 : <<extend>>\n(chưa có mức nền\nhoặc nhấn phím c)
UC05 ..> UC03 : <<extend>>\n(mức cảnh báo > 0)
UC01 -- CAM
UC03 -- CAM
UC06 -- CAM
UC09 -- CAM
@enduml
```

*Hình 2.1. Sơ đồ ca sử dụng của phiên bản desktop*

*Ghi chú:* ca UC-09 chỉ gọi hiệu chỉnh khi hồ sơ dùng để kiểm thử chưa có mức nền hợp lệ hoặc khi có tham số `--recalibrate`. Do giới hạn ký hiệu UML, quan hệ này được biểu diễn chung là `include`.

**Phiên bản web** (Hình 2.2) có hai tác nhân là Người dùng và Quản trị viên. Quản trị viên kế thừa các ca sử dụng của Người dùng, với phạm vi dữ liệu mở rộng ra mọi tài khoản. Các ca UC-13 đến UC-16 đều yêu cầu đã đăng nhập.

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle
actor "Người dùng\n(driver)" as ND
actor "Quản trị viên\n(admin)" as QTV
actor "Camera và loa\ncủa trình duyệt" as TB <<hệ thống>>
QTV -|> ND

rectangle "Ứng dụng web giám sát buồn ngủ" {
  usecase "UC-11 Đăng ký tài khoản" as UC11
  usecase "UC-12 Đăng nhập" as UC12
  usecase "UC-13 Giám sát trên\ntrình duyệt" as UC13
  usecase "UC-14 Đăng ký khuôn mặt\nvà hiệu chỉnh trên web" as UC14
  usecase "UC-15 Xem thống kê\nvà biểu đồ" as UC15
  usecase "UC-16 Xem lịch sử phiên" as UC16
  usecase "Chọn người dùng\ncần xem hoặc cập nhật" as CHON
}

ND --> UC11
ND --> UC12
ND --> UC13
ND --> UC14
ND --> UC15
ND --> UC16
QTV --> CHON
CHON ..> UC14 : <<extend>>
CHON ..> UC15 : <<extend>>
CHON ..> UC16 : <<extend>>
UC13 -- TB
UC14 -- TB
@enduml
```

*Hình 2.2. Sơ đồ ca sử dụng của phiên bản web*

#### b) Đặc tả các ca sử dụng trọng tâm

| Thuộc tính | Chi tiết |
|---|---|
| Mã, tên ca sử dụng | UC-03. Giám sát buồn ngủ thời gian thực |
| Tác nhân | Người dùng (chính); Webcam (hệ thống) |
| Mô tả | Hệ thống liên tục phân tích khuôn mặt người dùng qua webcam, xác định trạng thái và phát cảnh báo khi phát hiện buồn ngủ, ngáp, mất tập trung hoặc rời vị trí. |
| Tiền điều kiện | Máy tính có webcam hoạt động; môi trường Python và thư viện đã cài đặt; mô hình `face_landmarker.task` đã có sẵn hoặc có kết nối mạng để tải ở lần đầu. |
| Hậu điều kiện | Một phiên giám sát được ghi vào bảng `sessions` với thời điểm bắt đầu và kết thúc; các sự kiện cảnh báo trong phiên được ghi vào bảng `events`. |
| Luồng chính | 1. Người dùng khởi động ứng dụng.<br>2. Hệ thống nạp mô hình dự đoán và thông báo chế độ đang dùng (cửa sổ, khung hình hoặc chỉ luật).<br>3. Hệ thống thực hiện UC-04 để xác định người dùng.<br>4. Hệ thống nạp mức nền của người dùng.<br>5. Hệ thống tạo phiên giám sát mới.<br>6. Với mỗi khung hình, hệ thống định vị khuôn mặt, trích xuất và chuẩn hóa đặc trưng, cập nhật bộ quyết định.<br>7. Hệ thống vẽ khung mặt, viền mắt, chỉ số và thanh trạng thái.<br>8. Nếu mức cảnh báo lớn hơn 0, hệ thống thực hiện UC-05.<br>9. Lặp lại bước 6 đến 8 cho đến khi người dùng nhấn `q` hoặc đóng cửa sổ hình ảnh.<br>10. Hệ thống ghi thời điểm kết thúc phiên và đóng camera. |
| Luồng thay thế | 3a. Người dùng chỉ định tên bằng `--user`: bỏ qua nhận diện ban đầu và không tự chuyển hồ sơ.<br>3b. Người dùng dùng `--no-faceid`, hoặc chưa có ai đăng ký, hoặc không tải được mô hình SFace: dùng hồ sơ `khach` (hoặc tên đã chỉ định), không vẽ tên nhận diện.<br>4a. Chưa có mức nền hoặc mức nền đã lỗi thời, hoặc có `--recalibrate`: thực hiện UC-02 trước khi giám sát.<br>6a. Trong khi giám sát, 3 lần nhận diện liên tiếp ra cùng một người dùng khác đã có mức nền: kết thúc phiên hiện tại, chuyển hồ sơ, tạo phiên mới, đặt lại bộ quyết định, đọc lời chào.<br>9a. Người dùng nhấn `c`: thực hiện UC-02, cập nhật mức nền và đặt lại bộ quyết định, sau đó tiếp tục bước 6. |
| Luồng ngoại lệ | E1. Không đọc được khung hình từ webcam: thoát vòng lặp, kết thúc phiên.<br>E2. Hiệu chỉnh thu được ít hơn 10 khung hình có khuôn mặt: dừng chương trình và thông báo kiểm tra camera, ánh sáng.<br>E3. Không khởi tạo được bộ đọc giọng nói: hệ thống vẫn chạy, chỉ bỏ kênh giọng nói.<br>E4. Tệp mô hình tự huấn luyện có bộ đặc trưng cũ: bỏ qua tệp đó, chuyển sang chế độ ưu tiên tiếp theo.<br>E5. Người dùng đóng cửa sổ dòng lệnh, hoặc chương trình dừng do lỗi hay Ctrl+C: bộ xử lý sự kiện đóng cửa sổ dòng lệnh của Windows (hoặc hàm đăng ký bằng `atexit`) vẫn ghi thời điểm kết thúc phiên. |
| Quy tắc nghiệp vụ | Theo luật nghiệp vụ của Quy trình 2 (mục 2.2.3). |

*Bảng 2.9. Đặc tả ca sử dụng giám sát buồn ngủ thời gian thực*

| Thuộc tính | Chi tiết |
|---|---|
| Mã, tên ca sử dụng | UC-01. Đăng ký khuôn mặt |
| Tác nhân | Người dùng (chính); Webcam (hệ thống) |
| Mô tả | Người dùng đăng ký khuôn mặt để hệ thống tự nhận ra mình khi giám sát, đồng thời hiệu chỉnh mức nền cá nhân. |
| Tiền điều kiện | Webcam hoạt động; mô hình SFace đã có sẵn hoặc có kết nối mạng để tải. |
| Hậu điều kiện | Bảng `faces` chứa ít nhất 8 véc-tơ khuôn mặt của người dùng; bảng `users` chứa mức nền hợp lệ của người dùng. |
| Luồng chính | 1. Người dùng chạy chương trình đăng ký với tên của mình.<br>2. Hệ thống tạo hồ sơ nếu tên chưa tồn tại.<br>3. Hệ thống hướng dẫn xoay đầu theo 5 hướng trong 10 giây và thu véc-tơ khuôn mặt mỗi 0,3 giây.<br>4. Hệ thống kiểm tra đủ tối thiểu 8 mẫu.<br>5. Hệ thống so với các người dùng đã đăng ký khác.<br>6. Hệ thống xóa mẫu cũ của người dùng và lưu các mẫu mới.<br>7. Hệ thống thực hiện UC-02 (hiệu chỉnh 8 giây) và lưu mức nền.<br>8. Hệ thống thông báo hoàn tất. |
| Luồng thay thế | 1a. Người dùng thêm tham số `--add`: tại bước 6 giữ nguyên mẫu cũ và bổ sung mẫu mới.<br>1b. Người dùng thay đổi thời lượng đăng ký bằng `--seconds`.<br>5a. Khuôn mặt trùng với người dùng khác (điểm tương đồng từ 0,363): in cảnh báo kèm tên và điểm, vẫn tiếp tục lưu. |
| Luồng ngoại lệ | E1. Người dùng nhấn `q` trong khi đăng ký: hủy, không lưu gì.<br>E2. Thu được ít hơn 8 mẫu: dừng và yêu cầu kiểm tra ánh sáng, camera, thử lại.<br>E3. Hiệu chỉnh thất bại (ít hơn 10 khung hình có khuôn mặt): dừng; các mẫu khuôn mặt đã lưu ở bước 6 được giữ lại, người dùng cần hiệu chỉnh lại khi chạy giám sát. |
| Quy tắc nghiệp vụ | Theo luật nghiệp vụ của Quy trình 1 (mục 2.2.3). |

*Bảng 2.10. Đặc tả ca sử dụng đăng ký khuôn mặt*

| Thuộc tính | Chi tiết |
|---|---|
| Mã, tên ca sử dụng | UC-13. Giám sát trên trình duyệt |
| Tác nhân | Người dùng (chính); camera và loa của trình duyệt (hệ thống) |
| Tiền điều kiện | Đã đăng nhập; trang được mở qua HTTPS hoặc `localhost`; máy chủ và CSDL sẵn sàng. |
| Hậu điều kiện | Phiên giám sát có thời điểm kết thúc và thống kê trong bảng `sessions`; các cảnh báo nằm trong bảng `events`. |
| Luồng chính | 1. Người dùng bấm "Bắt đầu giám sát"; trình duyệt xin quyền và mở camera.<br>2. Trình duyệt mở WebSocket kèm token; máy chủ xác thực, tạo phiên và trả tin nhắn `hello`.<br>3. Trình duyệt gửi khung hình; máy chủ phân tích và trả tin nhắn `result`.<br>4. Trình duyệt vẽ lớp phủ, cập nhật trạng thái và chỉ số; cảnh báo khi mức lớn hơn 0.<br>5. Lặp bước 3 và 4 đến khi người dùng bấm "Dừng giám sát".<br>6. Máy chủ đóng phiên, trả tin nhắn `ended`; trình duyệt hiển thị tóm tắt phiên. |
| Luồng thay thế | 2a. Tài khoản chưa có mức nền hợp lệ: hiệu chỉnh 8 giây trước khi giám sát.<br>4a. Người dùng bấm "Hiệu chỉnh": hiệu chỉnh lại trong cùng phiên.<br>4b. Khuôn mặt không khớp tài khoản: nhãn khuôn mặt đổi sang màu cam, tiếp tục giám sát. |
| Luồng ngoại lệ | E1. Bị từ chối quyền camera hoặc không có camera: hiển thị hướng dẫn, không mở phiên.<br>E2. Token hết hạn (mã 1008): đăng xuất, chuyển về trang đăng nhập.<br>E3. Máy chủ đủ số luồng hoặc CSDL chưa sẵn sàng (mã 1013): hiển thị thông báo và thử kết nối lại.<br>E4. Mất kết nối: máy chủ đóng phiên; trình duyệt tự kết nối lại và mở phiên mới.<br>E5. Hiệu chỉnh không thấy đủ 10 khung hình có khuôn mặt trong 24 giây: báo lỗi và hiệu chỉnh lại. |
| Quy tắc nghiệp vụ | Theo luật nghiệp vụ của Quy trình 4 (mục 2.2.3). |

*Bảng 2.11. Đặc tả ca sử dụng giám sát trên trình duyệt*

Đặc tả các ca sử dụng còn lại được trình bày tại Phụ lục F.

### 2.3.2. Biểu đồ hoạt động

Mục này trực quan hóa hai tiến trình cốt lõi. Biểu đồ hoạt động của tiến trình huấn luyện mô hình, kiểm thử tự động và giám sát trên trình duyệt được trình bày tại Phụ lục G.

#### a) Biểu đồ hoạt động xử lý một khung hình trong giám sát

Biểu đồ mô tả luồng xử lý lặp lại với mỗi khung hình: định vị khuôn mặt, nhận diện lại người dùng theo chu kỳ, suy luận trạng thái, ghi sự kiện và phát cảnh báo.

```mermaid
flowchart LR
    subgraph P1["Phân tích khung hình"]
        direction TB
        KB1((B)) --> B[Đọc khung hình từ webcam]
        B --> C{Đọc được?}
        C -- Không --> Z1([Đóng phiên, giải phóng camera])
        C -- Có --> D[FaceTracker: điểm mốc,<br/>blendshape, góc yaw]
        D --> E{Thấy khuôn mặt?}
        E -- Không --> F[Detector.no_face: từ 0,5 s xóa lịch sử,<br/>từ 1,5 s cảnh báo 'no_face']
        E -- Có --> G[Tính đặc trưng thô]
        G --> H{Quá 1 s từ lần nhận diện trước<br/>và yaw nhỏ hơn 0,2?}
        H -- Có --> I[FaceID nhận diện; nếu 3 lần liên tiếp là<br/>người dùng khác đã hiệu chỉnh thì đóng phiên cũ,<br/>chuyển hồ sơ, mở phiên mới, đặt lại Detector]
        H -- Không --> L
        I --> L[Chuẩn hóa theo mức nền; Detector.update;<br/>vẽ khung mặt, tên, viền mắt]
        F --> KA1((A))
        L --> KA1
    end
    subgraph P2["Cảnh báo và điều khiển"]
        direction TB
        KA2((A)) --> O[Ghi sự kiện nếu mức tăng hoặc đổi loại cảnh báo;<br/>sự kiện ngáp tối đa 1 lần mỗi 5 s]
        O --> R[Nếu mức lớn hơn 0: phát bíp theo chu kỳ,<br/>đọc câu cảnh báo cách nhau 4 s,<br/>vẽ viền màu và dải chữ]
        R --> T[Vẽ thanh trạng thái, hiển thị khung hình]
        T --> U{Phím được nhấn hoặc<br/>cửa sổ bị đóng?}
        U -- "q hoặc đóng cửa sổ" --> Z2([Đóng phiên, giải phóng camera])
        U -- c --> V[Hiệu chỉnh lại 8 s,<br/>lưu mức nền, đặt lại Detector]
        V --> KB2((B))
        U -- Khác --> KB2
    end
    P1 ~~~ P2
```

*Hình 2.3. Biểu đồ hoạt động xử lý một khung hình trong tiến trình giám sát*

*Ghi chú:* biểu đồ được chia thành hai cột để vừa khổ trang; các vòng tròn ghi chữ A, B là điểm nối theo ký hiệu lưu đồ: luồng đi tới điểm nối A ở cột trái tiếp tục từ điểm nối A ở cột phải, tương tự với điểm nối B.

#### b) Biểu đồ hoạt động đăng ký người dùng và hiệu chỉnh

```mermaid
flowchart LR
    subgraph P1["Thu mẫu khuôn mặt"]
        direction TB
        A([Chạy enroll.py --user tên]) --> B[Tải mô hình SFace nếu chưa có;<br/>kết nối CSDL; lấy hoặc tạo hồ sơ]
        B --> C[Nạp véc-tơ khuôn mặt của<br/>các người dùng khác; mở webcam]
        C --> E{Đã hết 10 giây?}
        E -- Chưa --> F[Đọc khung hình; hiển thị hướng xoay:<br/>thẳng, trái, phải, lên, xuống]
        F --> G{Thấy khuôn mặt và đã<br/>qua 0,3 s từ mẫu trước?}
        G -- Có --> H[Trích véc-tơ 128 chiều,<br/>thêm vào danh sách]
        G -- Không --> I
        H --> I{Người dùng nhấn q?}
        I -- Có --> X([Hủy, không lưu])
        I -- Không --> E
        E -- Rồi --> KA1((A))
    end
    subgraph P2["Lưu mẫu và hiệu chỉnh"]
        direction TB
        KA2((A)) --> J{Số mẫu ít nhất 8?}
        J -- Không --> Y([Báo lỗi, yêu cầu thử lại])
        J -- Có --> K[So véc-tơ trung bình với người dùng khác;<br/>nếu điểm từ 0,363 thì in cảnh báo trùng]
        K --> M{Có tham số --add?}
        M -- Có --> N[Thêm mẫu mới vào bảng faces]
        M -- Không --> O[Xóa mẫu cũ, lưu mẫu mới]
        N --> P[Hiệu chỉnh 8 giây: nhìn thẳng, mắt mở]
        O --> P
        P --> Q{Ít nhất 10 khung hình<br/>có khuôn mặt?}
        Q -- Không --> Y2([Báo lỗi hiệu chỉnh])
        Q -- Có --> R[Tính mức nền ear, pitch, blink;<br/>lưu vào users kèm BASE_VER]
        R --> S([Thông báo hoàn tất])
    end
    P1 ~~~ P2
```

*Hình 2.4. Biểu đồ hoạt động đăng ký người dùng và hiệu chỉnh*

## 2.4. Thiết kế hệ thống

### 2.4.1. Kiến trúc hệ thống

Hệ thống gồm hai phiên bản dùng chung thuật toán lõi và các tệp mô hình, nhưng triển khai và lưu trữ độc lập.

#### a) Phiên bản desktop

Phiên bản desktop chạy cục bộ, không có thành phần máy chủ. Kiến trúc được tổ chức thành năm tầng như Hình 2.5:

- **Tầng thiết bị ngoại vi:** webcam cung cấp khung hình; cửa sổ hiển thị OpenCV; loa phát âm thanh qua pygame; bộ máy đọc văn bản của hệ điều hành được gọi qua thư viện pyttsx3.
- **Tầng chương trình điều phối:** bốn chương trình tương tác với người dùng gồm `app.py` (giám sát), `enroll.py` (đăng ký khuôn mặt), `collect_data.py` (thu dữ liệu) và `evaluate.py` (kiểm thử theo kịch bản). Các chương trình này chỉ điều phối luồng xử lý và giao diện, không chứa logic phân tích.
- **Tầng xử lý lõi:** `features.py` (lớp `FaceTracker`, các hàm trích xuất, hiệu chỉnh, chuẩn hóa và đặc trưng cửa sổ), `detector.py` (lớp `Detector`, hàm `rule_predict`, `load_model`, `add_detector_args`) và `face_id.py` (lớp `FaceID`, hàm vẽ khung khuôn mặt `draw_face`).
- **Tầng huấn luyện ngoại tuyến:** `ingest_yawdd.py`, `ingest_nthu.py` (nạp bộ dữ liệu công khai) và `train.py` (huấn luyện, đánh giá). Tầng này chạy độc lập với ứng dụng giám sát; kết quả bàn giao cho ứng dụng là các tệp mô hình.
- **Tầng dữ liệu và mô hình:** `db.py` là lớp truy cập duy nhất tới CSDL SQLite `monitor.db`; các tệp mô hình tự huấn luyện `model_frame.joblib`, `model_window.joblib`; các mô hình học sẵn `face_recognition_sface_2021dec.onnx` (thư mục `models/`) và `face_landmarker.task` (thư mục tạm của hệ điều hành); các tệp xuất `dataset_frames.csv`, `dataset_windows.csv` và thư mục kết quả kiểm thử `eval_results/`.

```mermaid
flowchart TB
    subgraph NV["Tầng thiết bị ngoại vi"]
        direction LR
        CAM[Webcam] ~~~ SCR[Cửa sổ hiển thị OpenCV] ~~~ SPK[Loa - pygame] ~~~ TTS[Bộ đọc văn bản - pyttsx3]
    end
    subgraph DP["Tầng chương trình điều phối"]
        direction LR
        APP[app.py<br/>Giám sát] ~~~ ENR[enroll.py<br/>Đăng ký] ~~~ COL[collect_data.py<br/>Thu dữ liệu] ~~~ EVA[evaluate.py<br/>Kiểm thử]
    end
    subgraph LOI["Tầng xử lý lõi"]
        direction LR
        FEA[features.py<br/>FaceTracker, đặc trưng,<br/>hiệu chỉnh, chuẩn hóa] ~~~ DET[detector.py<br/>Detector, rule_predict,<br/>load_model] ~~~ FID[face_id.py<br/>FaceID, draw_face]
    end
    subgraph HL["Tầng huấn luyện ngoại tuyến"]
        direction LR
        IY[ingest_yawdd.py] ~~~ IN[ingest_nthu.py] ~~~ TR[train.py]
    end
    subgraph DL["Tầng dữ liệu và mô hình"]
        direction LR
        DBM[db.py] --> SQL[(monitor.db)]
        JOB[(model_window.joblib<br/>model_frame.joblib)]
        ONX[(SFace .onnx<br/>face_landmarker.task)]
        OUTF[(dataset_*.csv<br/>eval_results/)]
    end
    EXT[/Bộ dữ liệu YawDD, NTHU-DDD/]
    REM[/Kho mô hình trực tuyến/]

    NV -- "khung hình" --> DP
    DP -- "hình ảnh, âm thanh, giọng nói" --> NV
    DP -- "gọi trích xuất, ra quyết định, nhận diện" --> LOI
    HL -- "dùng chung trích xuất đặc trưng" --> LOI
    LOI -- "nạp mô hình" --> DL
    DP -- "đọc, ghi qua db.py" --> DL
    HL -- "ghi mẫu, lưu mô hình, xuất CSV" --> DL
    EXT --> HL
    REM -. "chỉ tải ở lần chạy đầu" .-> DL
```

*Hình 2.5. Sơ đồ kiến trúc phiên bản desktop*

Kiến trúc này bảo đảm hai tính chất quan trọng. Thứ nhất, **tính nhất quán giữa huấn luyện và suy luận**: mọi đường dữ liệu, từ webcam, video YawDD hay ảnh NTHU-DDD, đều đi qua cùng các hàm `raw_features()` và `normalize()` trước khi được lưu hoặc dự đoán. Thứ hai, **khả năng thay thế độc lập**: có thể huấn luyện lại mô hình, thay mô hình nhận diện khuôn mặt hay thay đổi ngưỡng mà không phải sửa các chương trình điều phối.

#### b) Phiên bản web

Phiên bản web theo mô hình khách – chủ như Hình 2.6:

- **Tầng trình diễn (`frontend/`):** sáu trang React gồm Đăng nhập, Đăng ký, Giám sát trực tiếp, Thống kê, Lịch sử phiên, Tài xế và Khuôn mặt. Ba hàm móc tách riêng phần giao tiếp: `useCamera` mở camera và chụp khung hình, `useWebSocket` quản lý kết nối, `useAudioAlert` phát bíp và giọng nói.
- **Tầng dịch vụ (`backend/app/api`, `backend/app/ws`):** 16 điểm cuối REST và một điểm cuối WebSocket `/ws/monitor`, liệt kê tại Phụ lục I.
- **Tầng lõi (`backend/app/core`):** `features.py`, `detector.py`, `face_id.py` được chuyển từ phiên bản desktop, chỉ bỏ phần vẽ hình và vòng lặp camera; công thức và ngưỡng giữ nguyên. `pipeline.py` điều phối một phiên theo đúng trình tự của `app.py`. `ml_adapter.py` bọc các mô hình.
- **Tầng dữ liệu:** năm lớp ánh xạ SQLAlchemy và CSDL PostgreSQL chạy trong Docker.

```mermaid
flowchart TB
    subgraph TD["Tầng trình diễn - trình duyệt, React"]
        direction LR
        PG[6 trang giao diện] ~~~ HK[useCamera<br/>useWebSocket<br/>useAudioAlert] ~~~ AX[services/api.js<br/>axios]
    end
    subgraph DV["Tầng dịch vụ - FastAPI"]
        direction LR
        SEC[security.py<br/>JWT, bcrypt, phân quyền] ~~~ API[api: auth, users,<br/>sessions, events, stats] ~~~ WS[ws/monitor.py<br/>WebSocket]
    end
    subgraph LC["Tầng lõi phân tích - app/core"]
        direction LR
        PL[pipeline.py<br/>MonitorPipeline,<br/>ImageAnalyzer] ~~~ CO[features.py<br/>detector.py<br/>face_id.py] ~~~ ML[ml_adapter.py<br/>MLRegistry]
    end
    subgraph DLW["Tầng dữ liệu"]
        direction LR
        ORM[models<br/>SQLAlchemy] --> PGS[(PostgreSQL 16)]
        MOD[(model_window.joblib<br/>SFace .onnx<br/>face_landmarker.task)]
    end
    TD <-- "REST: JSON kèm Bearer JWT" --> DV
    TD <-- "WebSocket: gửi ảnh JPEG, nhận kết quả JSON" --> DV
    DV -- "gọi trong luồng riêng" --> LC
    LC -- "nạp mô hình" --> DLW
    DV -- "đọc, ghi qua SQLAlchemy" --> DLW
```

*Hình 2.6. Sơ đồ kiến trúc phiên bản web*

Bốn quyết định thiết kế chính của phiên bản web:

1. **Mỗi kết nối một luồng xử lý:** mỗi WebSocket có một `MonitorPipeline` và một `ThreadPoolExecutor` một luồng, nên trạng thái của bộ quyết định không bị chia sẻ giữa các người dùng và khung hình được xử lý đúng thứ tự.
2. **Ghi CSDL qua hàng đợi:** sự kiện, mức nền và thống kê (mỗi 10 giây) được đưa vào hàng đợi và ghi ở luồng khác, nên CSDL chậm không làm chậm cảnh báo.
3. **Vẽ ở trình duyệt:** máy chủ chỉ trả tọa độ đã chuẩn hóa về đoạn [0; 1]; trình duyệt vẽ lên Canvas, nhờ đó không phải gửi ảnh ngược lại.
4. **Bộ chuyển đổi mô hình:** lớp trừu tượng `BaseExpressionClassifier` cho phép đặt thêm tệp PyTorch (`.pt`, `.pth`) hoặc TensorFlow (`.h5`, `.keras`) vào `backend/models`. Kết quả chỉ là thông tin bổ trợ, không tham gia quyết định cảnh báo. **Hiện chưa có mô hình biểu cảm nào được huấn luyện hoặc cài đặt**, nên chức năng này ở trạng thái chờ.

### 2.4.2. Thiết kế quy trình trích xuất đặc trưng và nhận diện người dùng

Hình 2.7 mô tả đường xử lý dữ liệu từ một khung hình đến các đầu ra phục vụ ra quyết định và nhận diện.

```mermaid
flowchart LR
    F[Khung hình BGR] --> T[FaceTracker.landmarks]
    T --> P[478 điểm mốc 3D]
    T --> X[extras: blink_l, blink_r,<br/>jaw hiệu dụng, smile, yaw_deg]
    P & X --> R[raw_features<br/>EAR, MAR, pitch, roll,<br/>yaw, blink, jaw]
    B[(Mức nền người dùng<br/>ear, pitch, blink)] --> N
    R --> N[normalize<br/>ear_n, mar, dpitch, roll,<br/>yaw, blink_n, jaw]
    N --> M1[Mô hình khung hình<br/>7 đặc trưng]
    N --> W[Bộ đệm cửa sổ 45 khung hình]
    W --> WF[window_features<br/>18 đặc trưng]
    WF --> M2[Mô hình cửa sổ<br/>hoặc rule_predict]
    M1 & M2 --> D[Detector: kết hợp, phủ quyết,<br/>đếm thời gian, làm mượt]
    P --> Y[Dựng véc-tơ 5 điểm dạng YuNet]
    F --> AC
    Y --> AC[alignCrop: cắt, căn chỉnh khuôn mặt]
    AC --> S[SFace: véc-tơ 128 chiều,<br/>chuẩn hóa độ dài 1]
    G[(Véc-tơ đã đăng ký<br/>bảng faces)] --> ID
    S --> ID[identify: cosine,<br/>trung bình 3 điểm cao nhất,<br/>ngưỡng 0,363]
    ID --> NM[Tên người dùng hoặc người lạ]
```

*Hình 2.7. Sơ đồ quy trình trích xuất đặc trưng và nhận diện người dùng*

#### a) Trích xuất và chuẩn hóa đặc trưng

Quy trình gồm bốn bước, với công thức chi tiết đã trình bày tại mục 1.2.2 đến 1.2.5:

1. **Định vị khuôn mặt:** `FaceTracker.landmarks()` chuyển khung hình sang hệ màu RGB, gọi Face Landmarker và trả về ma trận điểm mốc. Đồng thời phương thức này ghi vào thuộc tính `extras` các hệ số nhắm mắt từng bên, hệ số há miệng hiệu dụng (đã điều chỉnh theo tròn môi, cười, khép môi) và góc quay ngang tính bằng độ. Nếu không có khuôn mặt, phương thức trả về `None`.
2. **Tính đặc trưng thô:** `raw_features()` tạo véc-tơ 7 thành phần. Giá trị nhắm mắt và há miệng được gán `NaN` nếu đang ở chế độ dự phòng không có blendshape, để bước sau xử lý thay thế.
3. **Chuẩn hóa theo người dùng:** `normalize()` chia EAR cho mức nền, trừ mức nền pitch, đưa hệ số nhắm mắt về thang tương đối so với mức nền $b_0$, và kết hợp hệ số nhắm mắt với EAR, hệ số há miệng với MAR.
4. **Tổng hợp cửa sổ:** `Detector` duy trì bộ đệm 45 véc-tơ gần nhất và bắt đầu tính 18 đặc trưng cửa sổ khi có từ 15 khung hình (khoảng 0,5 giây), không chờ đủ 45 khung hình để phản hồi sớm.

Ở các chương trình nạp dữ liệu, mức nền không đo bằng hiệu chỉnh trực tiếp mà được ước lượng từ chính video hoặc nhóm ảnh, bằng hàm `calibrate_from()` áp dụng cho các khung hình "bình thường". Với YawDD, khung hình bình thường là khung hình có $jaw < 0{,}18$ và $MAR < 0{,}25$ (thư mục `Mirror`), hoặc $jaw < 0{,}16$ và $MAR < 0{,}24$ (thư mục `Dash`). Với NTHU-DDD, đó là các mẫu nhãn tỉnh táo. Nhờ vậy, dữ liệu từ bộ dữ liệu công khai được chuẩn hóa cùng thang với dữ liệu webcam.

#### b) Nhận diện người dùng

- **Khi khởi động giám sát:** nếu đã có người dùng đăng ký, hệ thống quan sát 3 giây, nhận diện từng khung hình có khuôn mặt và bỏ phiếu. Một tên được chấp nhận khi chiếm ít nhất 60% số phiếu. Khung khuôn mặt kèm tên và điểm được vẽ trong suốt quá trình để người dùng theo dõi.
- **Trong khi giám sát:** hệ thống nhận diện lại khoảng mỗi giây, chỉ khi người dùng nhìn gần thẳng ($|yaw| < 0{,}2$) để tránh véc-tơ kém chất lượng ở góc nghiêng. Tên hiển thị là tên xuất hiện nhiều nhất trong 5 lần nhận diện gần nhất. Hồ sơ chỉ được chuyển khi 3 lần liên tiếp cùng ra một người dùng khác. Ngưỡng 3 lần này đánh đổi giữa phản ứng nhanh (khoảng 3 giây) và tránh chuyển nhầm do một lần nhận diện sai.
- **Hiển thị:** khung khuôn mặt màu xanh dương kèm tên khi nhận ra, màu cam khi là người lạ; viền đa giác và khung chữ nhật quanh hai mắt màu xanh lá khi mắt mở, màu đỏ khi mắt nhắm; chấm tâm mống mắt khi có đủ 478 điểm mốc.

### 2.4.3. Thiết kế bộ quyết định trạng thái và cảnh báo

Bộ quyết định là lớp `Detector` trong `detector.py`. Phương thức `update(n, now)` được gọi mỗi khung hình có khuôn mặt, phương thức `no_face(now)` được gọi khi không thấy khuôn mặt. Cả hai trả về trạng thái đã làm mượt, trạng thái thô, mức cảnh báo, loại cảnh báo, độ tin cậy hiển thị và cờ mắt nhắm. Thiết kế gồm sáu bước xử lý tuần tự trong `update`.

#### a) Bước 1: Tiền xử lý và vùng trễ góc quay đầu

- Véc-tơ hiển thị được làm mượt theo trung bình trượt hàm mũ: $\bar{n}_t = 0{,}75\,\bar{n}_{t-1} + 0{,}25\,n_t$.
- Trạng thái quay mặt dùng vùng trễ: vào khi $|yaw| > \tau$, thoát khi $|yaw| \leq 0{,}8\tau$, với $\tau$ là `yaw_thresh` (mặc định 0,25).
- Hệ thống duy trì trung bình 8 khung hình gần nhất của hệ số nhắm mắt ($\bar{b}$), MAR ($\overline{mar}$) và hệ số há miệng ($\bar{j}$).
- Thời điểm bắt đầu nhắm mắt được ghi nhận ngay khi $blink_n > 0{,}9\theta_b$ và chỉ bị xóa khi $\bar{b} < 0{,}7\theta_b$, với $\theta_b$ là `blink_thresh` (mặc định 0,5). Nhờ đó, thời gian nhắm mắt được đo từ đúng lúc bắt đầu, không bị trễ bởi bộ trung bình.

#### b) Bước 2: Dự đoán cơ sở theo chế độ

- **Chế độ khung hình:** mô hình dự đoán từng véc-tơ 7 đặc trưng; kết quả là nhãn chiếm đa số trong 7 lần dự đoán gần nhất, độ tin cậy là tỷ lệ phiếu.
- **Chế độ cửa sổ:** khi bộ đệm có từ 15 khung hình, mô hình dự đoán trên 18 đặc trưng; độ tin cậy là xác suất lớn nhất.
- **Chế độ luật** (`rule_predict`, khi chưa có mô hình tự huấn luyện), áp dụng theo thứ tự:
  1. `away_frac > 0,35`: tỉnh táo (đang quay mặt, không đánh giá buồn ngủ).
  2. `jaw_frac > 0,45`, hoặc `yawn_frac > 0,45` và `jaw_max > 0,32`: ngáp.
  3. `blink_closed_frac > 0,55`: buồn ngủ (mắt nhắm phần lớn cửa sổ, tương đương PERCLOS cao).
  4. `pitch_mean < -0,13` và (`blink_closed_frac > 0,30` hoặc `blink_mean` $> 0{,}8\theta_b$): buồn ngủ (gật đầu kèm nhắm hoặc lim dim).
  5. Còn lại: tỉnh táo.

#### c) Bước 3: Xử lý ngáp

- Miệng được coi là "há to" tại khung hình hiện tại khi $jaw \geq 0{,}38$, hoặc $jaw \geq 0{,}30$ và $MAR \geq 0{,}45$, hoặc $MAR \geq 0{,}52$; hoặc theo trung bình khi $\bar{j} \geq 0{,}92 \times 0{,}38$, hoặc $\bar{j} \geq 0{,}28$ và $\overline{mar} \geq 0{,}95 \times 0{,}45$.
- Bộ đếm thời gian há miệng bắt đầu khi miệng há to và chỉ bị xóa khi miệng khép quá 0,35 giây liên tục.
- **Phủ quyết ngáp:** nếu mô hình dự đoán ngáp nhưng $\bar{j} < 0{,}28$, $\overline{mar} < 0{,}35$ và miệng không há to, kết quả được chuyển về tỉnh táo. Trường hợp này thường là nói chuyện, miệng chỉ mở nhẹ.
- **Xác nhận ngáp:** nếu miệng há to liên tục từ `yawn_after` giây (mặc định 1,0), kết quả là ngáp dù mô hình dự đoán gì. Độ tin cậy được tính từ mức há miệng trung bình.

#### d) Bước 4: Kết hợp cho buồn ngủ và quay mặt

- **Phủ quyết mắt mở:** nếu dự đoán là buồn ngủ nhưng $\bar{b} <$ `open_veto` (mặc định 0,25) và người dùng không cúi gục ($dpitch > -0{,}15$), kết quả chuyển về tỉnh táo. Quy tắc này ngăn mô hình tự huấn luyện báo buồn ngủ khi MediaPipe xác nhận mắt đang mở rõ.
- **Khi đang quay mặt:** mọi dự đoán buồn ngủ bị hủy. Nếu quay mặt liên tục từ `distract_after` giây (mặc định 2,0), đặt cảnh báo mức 1 loại `distracted`.
- **Khi nhìn về phía trước và không đang ngáp:** nếu $\bar{b} > \theta_b$, hoặc $dpitch < -0{,}13$ và $\bar{b} > 0{,}72\theta_b$, kết quả là buồn ngủ. Quy tắc này bảo đảm buồn ngủ vẫn được phát hiện bằng MediaPipe ngay cả khi mô hình tự huấn luyện chỉ học hai lớp tỉnh táo và ngáp. Trường hợp đang ngáp được loại trừ vì khi ngáp, mắt thường nheo lại tự nhiên.

#### e) Bước 5: Đếm thời gian và xác định mức cảnh báo

- Khi dự đoán là buồn ngủ, thời điểm bắt đầu được lấy từ thời điểm bắt đầu nhắm mắt ở bước 1 (nếu có). Bộ đếm chỉ bị đặt lại khi không còn dự đoán buồn ngủ quá `release_after` giây (mặc định 0,4).
- Thời gian buồn ngủ $d$: mức 2 nếu $d \geq$ `alarm_after` (2,0 giây), mức 1 nếu $d \geq$ `warn_after` (1,0 giây).
- Nếu chưa có cảnh báo nào và trạng thái là ngáp, đặt mức 1 loại `yawn`. Thứ tự ưu tiên loại cảnh báo là buồn ngủ, ngáp, mất tập trung.
- **Giữ cảnh báo:** mức cảnh báo mới được chấp nhận nếu cao hơn mức hiện tại, cùng loại, hoặc mức cũ đã hết thời gian giữ; mỗi lần đặt, thời hạn giữ được kéo dài thêm `hold_alert` giây (mặc định 1,5). Mức chỉ về 0 khi đã hết thời hạn giữ.

#### f) Bước 6: Làm mượt trạng thái hiển thị và xử lý mất khuôn mặt

- Trạng thái thô là "nhìn chỗ khác" nếu đang quay mặt và không ngáp; ngược lại là kết quả dự đoán. Trạng thái hiển thị chỉ đổi khi trạng thái mới chiếm ít nhất `switch_ratio` (0,6) trong `smooth_frames` (10) khung hình gần nhất.
- Khi không thấy khuôn mặt: nếu kéo dài trên 0,25 giây, trạng thái "không thấy mặt" được đưa vào bộ làm mượt; trên 0,5 giây, toàn bộ lịch sử và bộ đếm được xóa để tránh dùng dữ liệu cũ khi khuôn mặt xuất hiện lại; từ `no_face_after` (1,5 giây), đặt cảnh báo mức 1 loại `no_face`.

#### g) Thiết kế kênh cảnh báo

Ứng dụng giám sát ánh xạ kết quả của bộ quyết định sang các kênh như sau:

- **Hình ảnh:** viền dày quanh khung hình (đỏ khi mức 2, cam khi ngáp hoặc mức 1), dải nền bán trong suốt ở đáy kèm câu cảnh báo tiếng Việt: "CẢNH BÁO: BẠN ĐANG BUỒN NGỦ!", "NGUY HIỂM! HÃY NGHỈ NGƠI NGAY!", "CẢNH BÁO: BẠN ĐANG NGÁP - HÃY NGHỈ NGƠI!", "HÃY NHÌN VỀ PHÍA TRƯỚC!", "KHÔNG THẤY KHUÔN MẶT". Chữ tiếng Việt được vẽ bằng Pillow chỉ trên vùng ảnh chứa chữ để giảm chi phí chuyển đổi ảnh.
- **Âm thanh:** sóng sin sinh trực tiếp bằng NumPy; mức 1 dùng 700 Hz, dài 0,3 giây, lặp mỗi 2,0 giây; mức 2 dùng 1400 Hz, dài 0,7 giây, lặp mỗi 0,7 giây.
- **Giọng nói:** câu tiếng Việt tương ứng với loại và mức cảnh báo, đọc ở luồng nền, tối thiểu 4 giây giữa hai lần đọc và không đọc chồng khi câu trước chưa xong. Hệ thống ưu tiên chọn giọng đọc tiếng Việt nếu hệ điều hành có cài đặt.
- **Ghi sự kiện:** chỉ ghi khi mức tăng hoặc loại cảnh báo thay đổi, tránh ghi lặp mỗi khung hình; sự kiện ngáp được ghi tối đa một lần mỗi 5 giây.

### 2.4.4. Biểu đồ tuần tự

Mục này đặc tả trình tự trao đổi thông điệp của ba tiến trình cốt lõi: giám sát trên desktop, huấn luyện mô hình và giám sát trên web. Biểu đồ tuần tự của các tiến trình còn lại được trình bày tại Phụ lục H.

#### a) Tiến trình giám sát thời gian thực

```mermaid
sequenceDiagram
    actor ND as Người dùng
    participant CAM as Webcam
    participant APP as app.py
    participant FT as FaceTracker
    participant FE as features
    participant FID as FaceID
    participant DET as Detector
    participant DB as db / monitor.db
    participant OUT as Loa và giọng nói

    loop Mỗi khung hình cho đến khi nhấn q hoặc đóng cửa sổ
        APP->>CAM: read()
        CAM-->>APP: frame
        APP->>FT: landmarks(frame)
        FT-->>APP: pts, extras
        alt Không thấy khuôn mặt
            APP->>DET: no_face(now)
        else Thấy khuôn mặt
            APP->>FE: raw_features(pts, extras)
            FE-->>APP: raw
            opt Đã quá 1 s và |yaw| < 0,2
                APP->>FID: embed(frame, pts)
                FID-->>APP: emb
                APP->>FID: identify(emb, gallery)
                FID-->>APP: tên, điểm
                opt 3 lần liên tiếp là người dùng khác đã hiệu chỉnh
                    APP->>DB: end_session(sid)
                    APP->>DB: get_user(tên), get_baseline()
                    APP->>DB: new_session(user_id, 'monitor')
                    APP->>DET: reset()
                    APP->>OUT: speak("Xin chào ...")
                end
            end
            APP->>FE: normalize(raw, base)
            FE-->>APP: n
            APP->>DET: update(n, now)
        end
        DET-->>APP: status, level, etype, conf, closed
        opt Mức tăng hoặc đổi loại cảnh báo
            APP->>DB: add_event(sid, etype, level, conf)
        end
        opt level > 0
            APP->>OUT: play beep theo chu kỳ
            APP->>OUT: speak(câu cảnh báo) trên luồng nền
        end
        APP-->>ND: hiển thị khung hình kèm khung mặt, viền mắt, trạng thái
    end
    APP->>DB: end_session(sid)
```

*Hình 2.8. Biểu đồ tuần tự tiến trình giám sát thời gian thực*

#### b) Tiến trình huấn luyện mô hình

```mermaid
sequenceDiagram
    actor NVH as Người vận hành
    participant TR as train.py
    participant SQL as monitor.db
    participant FE as features
    participant ET as ExtraTreesClassifier
    participant FS as Hệ thống tệp

    NVH->>TR: python train.py
    TR->>SQL: SELECT samples JOIN sessions JOIN users
    SQL-->>TR: DataFrame các mẫu
    TR->>TR: Loại mẫu thiếu blink, kiểm tra nhãn bất thường
    TR->>FS: Ghi dataset_frames.csv
    alt Có ít nhất 2 nhãn
        TR->>TR: GroupShuffleSplit theo phiên (20% kiểm tra)
        TR->>ET: fit(X_train, y_train, sample_weight) [300 cây]
        TR->>ET: predict(X_test)
        ET-->>TR: dự đoán
        TR-->>NVH: classification_report mô hình khung hình
        TR->>ET: fit(toàn bộ dữ liệu)
        TR->>FS: Lưu model_frame.joblib
    end
    loop Mỗi phiên liên tục (không phải nthu_img)
        TR->>FE: window_features(45 khung hình, bước 5)
        FE-->>TR: 18 đặc trưng (giữ nếu một nhãn chiếm từ 80%)
    end
    TR->>FS: Ghi dataset_windows.csv
    TR->>TR: Trọng số cân bằng, nhân đôi mẫu "tỉnh táo nhưng quay mặt"
    TR->>TR: GroupShuffleSplit theo phiên (25% kiểm tra)
    TR->>ET: fit(X_train, y_train, sample_weight) [400 cây]
    TR->>ET: predict(X_test)
    TR-->>NVH: classification_report, ma trận nhầm lẫn, 5 đặc trưng quan trọng nhất
    TR->>ET: fit(toàn bộ dữ liệu)
    TR->>FS: Lưu model_window.joblib
```

*Hình 2.9. Biểu đồ tuần tự tiến trình huấn luyện mô hình*

#### c) Tiến trình giám sát qua ứng dụng web

```mermaid
sequenceDiagram
    actor ND as Người dùng
    participant FE as Trình duyệt (LiveMonitor)
    participant WS as ws/monitor.py
    participant PL as MonitorPipeline
    participant Q as Hàng đợi ghi CSDL
    participant DB as PostgreSQL

    ND->>FE: Bấm "Bắt đầu giám sát"
    FE->>FE: getUserMedia()
    FE->>WS: Mở /ws/monitor?token=JWT
    WS->>DB: Kiểm tra tài khoản, tạo sessions, đọc faces
    alt Token không hợp lệ
        WS-->>FE: error, đóng với mã 1008
    else Vượt số luồng hoặc CSDL chưa sẵn sàng
        WS-->>FE: error, đóng với mã 1013
    else Hợp lệ
        WS->>PL: Khởi tạo với mức nền và danh sách khuôn mặt
        WS-->>FE: hello (session_id, phase)
        loop Đến khi dừng hoặc mất kết nối
            FE->>WS: Khung hình JPEG (nhị phân)
            WS->>PL: decode_image, process(frame, now)
            PL-->>WS: trạng thái, mức, chỉ số, tọa độ
            WS-->>FE: calibration hoặc result (JSON)
            opt Có mức nền mới hoặc sự kiện mới
                WS->>Q: _save_baseline hoặc _save_event
                Q->>DB: Ghi trong luồng riêng
            end
            opt level > 0
                FE-->>ND: Dải cảnh báo, bíp, giọng nói
            end
        end
        WS->>Q: _save_stats(kết thúc phiên)
        Q->>DB: UPDATE sessions: stats, ended_at
        WS-->>FE: ended (nếu người dùng bấm dừng)
    end
```

*Hình 2.10. Biểu đồ tuần tự tiến trình giám sát qua ứng dụng web*

### 2.4.5. Biểu đồ lớp

Hình 2.11 mô tả cấu trúc tĩnh của phiên bản desktop. Ba lớp nghiệp vụ có trạng thái là `FaceTracker`, `FaceID` và `Detector`. Hai mô-đun hàm `features` và `db` được biểu diễn bằng khuôn mẫu `«module»`. Các lớp của thư viện bên ngoài được biểu diễn bằng khuôn mẫu `«external»`. Ứng dụng `app.py` được biểu diễn là lớp điều phối `MonitorApp`.

```plantuml
@startuml
skinparam classAttributeIconSize 0

class FaceTracker {
  - _mode : str = "tasks" hoặc "solutions"
  - _detector : FaceLandmarker
  - mesh : FaceMesh
  + extras : dict
  + landmarks(frame) : ndarray | None
}

class FaceID {
  - rec : FaceRecognizerSF
  + embed(frame, pts) : ndarray[128]
  + {static} identify(emb, gallery) : (str | None, float)
}

class Detector {
  - mode : str = "window", "frame" hoặc "rule"
  - model : ExtraTreesClassifier | None
  - c : Namespace
  - win : deque[45]
  - vote : deque[7]
  - blink_hist : deque[8]
  - mouth_hist : deque[8]
  - status_hist : deque
  - away_state : bool
  - eye_closed_since, bad_since, last_bad : float
  - yawn_since, last_yawn_open : float
  - away_since, no_face_since : float
  - level : int
  - etype : str
  - level_until : float
  + status : int
  + conf_disp : float
  + disp_n : ndarray
  + reset()
  + update(n, now) : dict
  + no_face(now) : dict
  - _smooth_status(raw_status) : int
  - _set_level(new_level, etype, now)
}

class "features" as features <<module>> {
  + WIN = 45
  + FEATURE_NAMES[18]
  + raw_features(pts, extras) : ndarray[7]
  + calibrate_from(raws) : dict
  + normalize(raw, base) : ndarray[7]
  + window_features(w) : list[18]
  + looking_away(n, yaw_thresh) : bool
  + run_calibration(cap, tracker, seconds) : dict
}

class "detector" as detmod <<module>> {
  + rule_predict(f, blink_thresh) : int
  + load_model(model_window, model_frame) : (str, model)
  + add_detector_args(ap)
}

class "db" as db <<module>> {
  + DB_PATH
  + BASE_VER = 3
  + connect() : Connection
  + get_user(con, name) : Row
  + get_baseline(user_row) : dict | None
  + save_baseline(con, user_id, base)
  + new_session(con, user_id, kind) : int
  + end_session(con, sid)
  + end_session_fresh(sid)
  + add_samples(con, rows)
  + add_event(con, sid, etype, level, score)
  + add_faces(con, user_id, embs, replace)
  + load_gallery(con) : dict
  - _migrate(con)
}

class MonitorApp <<app.py>> {
  - usr : Row
  - base : dict
  - sid : int
  - gallery : dict
  - name_votes : deque[5]
  - switch_votes : deque[3]
  + identify_driver(seconds) : str | None
  + speak(text)
  + put_vn(frame, text, pos, font)
  + make_beep(freq, dur)
}

class FaceLandmarker <<external>>
class FaceRecognizerSF <<external>>
class ExtraTreesClassifier <<external>>
class Connection <<external sqlite3>>

FaceTracker *-- FaceLandmarker
FaceID *-- FaceRecognizerSF
Detector o-- "0..1" ExtraTreesClassifier
Detector ..> features : dùng window_features
detmod ..> Detector : tạo cấu hình
detmod ..> ExtraTreesClassifier : nạp từ .joblib
features ..> FaceTracker : run_calibration dùng
db ..> Connection
MonitorApp --> "1" FaceTracker
MonitorApp --> "0..1" FaceID
MonitorApp --> "1" Detector
MonitorApp ..> features
MonitorApp ..> db
MonitorApp ..> detmod
@enduml
```

*Hình 2.11. Biểu đồ lớp của phiên bản desktop*

| Lớp nguồn | Loại quan hệ | Lớp đích | Diễn giải ngữ nghĩa |
|---|---|---|---|
| FaceTracker | Composition | FaceLandmarker | Bộ định vị MediaPipe được tạo bên trong và sống cùng vòng đời của `FaceTracker`. |
| FaceID | Composition | FaceRecognizerSF | Bộ nhận diện SFace được tạo khi khởi tạo `FaceID` và chỉ dùng bên trong lớp. |
| Detector | Aggregation (0..1) | ExtraTreesClassifier | Mô hình được nạp từ tệp bên ngoài và truyền vào; có thể không có (chế độ luật). |
| Detector | Dependency | features | Dùng `window_features`, các hằng số ngưỡng và tên đặc trưng. |
| detector (module) | Dependency | Detector | `add_detector_args` tạo bộ tham số cấu hình truyền cho `Detector`. |
| detector (module) | Dependency | ExtraTreesClassifier | `load_model` nạp mô hình từ `.joblib` và kiểm tra số đặc trưng đầu vào. |
| features (module) | Dependency | FaceTracker | `run_calibration` dùng `FaceTracker` để thu khung hình hiệu chỉnh. |
| db (module) | Dependency | Connection | Mọi thao tác dữ liệu đi qua kết nối SQLite. |
| MonitorApp | Association (1) | FaceTracker | Ứng dụng giám sát giữ một bộ định vị trong suốt phiên. |
| MonitorApp | Association (0..1) | FaceID | Không có khi tắt nhận diện hoặc không tải được mô hình SFace. |
| MonitorApp | Association (1) | Detector | Một bộ quyết định, được đặt lại khi chuyển người dùng hoặc hiệu chỉnh lại. |
| MonitorApp | Dependency | features, db, detector | Gọi các hàm trích xuất, lưu trữ và nạp mô hình. |

*Bảng 2.12. Mối quan hệ giữa các lớp của phiên bản desktop*

Các chương trình `enroll.py`, `collect_data.py` và `evaluate.py` có cấu trúc tương tự `MonitorApp` và dùng cùng các lớp lõi, nên không biểu diễn riêng trên biểu đồ.

Hình 2.12 mô tả các lớp phía máy chủ của phiên bản web. Ba lớp lõi `FaceTracker`, `FaceID`, `Detector` có cấu trúc như Hình 2.11 nên được vẽ rút gọn.

```plantuml
@startuml
skinparam classAttributeIconSize 0
hide empty members

package "app/ws, app/core" {
class "ws.monitor" as wsm <<module>> {
  + ws_monitor(ws, token, session_id)
  - _prepare(token, session_id, live) : dict
  - _save_event(session_id, ev)
  - _save_baseline(user_id, base)
  - _save_stats(session_id, stats, end)
}
class "security" as sec <<module>> {
  + hash_password(password) : str
  + verify_password(password, hash) : bool
  + create_access_token(user) : str
  + user_from_token(db, token) : User
  + scope_user_id(current, user_id) : int | None
}
class MonitorPipeline {
  + phase : str
  + baseline : dict
  + state_seconds : Counter
  + process(frame, now) : dict
  + recalibrate()
  + summary() : dict
  + close()
}
class ImageAnalyzer {
  + embeddings(images) : (list, int)
  + baseline(images) : (dict, int)
}
class MLRegistry {
  + state : ExtraTreesAdapter
  + expression : ExpressionLoadResult
  + info() : dict
}
class ExtraTreesAdapter {
  + mode : str
  + detector_args() : (str, model)
}
abstract class BaseExpressionClassifier {
  + predict(face_bgr) : ExpressionPrediction
  + preprocess(face_bgr) : ndarray
  # {abstract} _load()
  # {abstract} _forward(batch)
}
class TorchExpressionClassifier
class KerasExpressionClassifier
class FaceTracker
class FaceID
class Detector
}

package "app/models" {
class User {
  + name, email, password_hash, role
  + base_ear, base_pitch, base_blink, base_ver
  + is_calibrated : bool
  + baseline() : dict | None
}
class MonitorSession {
  + kind, started_at, ended_at, stats
}
class Event {
  + timestamp, type, level, score
}
class Face {
  + embedding : bytes
  + {static} pack(vec) : bytes
  + vector() : ndarray
}
class Sample
}

wsm ..> sec
wsm ..> MonitorPipeline : tạo 1 mỗi kết nối
wsm ..> MonitorSession
wsm ..> Event
MonitorPipeline *-- "1" FaceTracker
MonitorPipeline *-- "1" Detector
MonitorPipeline o-- "0..1" FaceID
MonitorPipeline --> "1" MLRegistry
ImageAnalyzer *-- "0..1" FaceTracker
ImageAnalyzer *-- "0..1" FaceID
MLRegistry *-- "1" ExtraTreesAdapter
MLRegistry o-- "0..1" BaseExpressionClassifier
BaseExpressionClassifier <|-- TorchExpressionClassifier
BaseExpressionClassifier <|-- KerasExpressionClassifier
User "1" -- "0..*" MonitorSession
User "1" -- "0..*" Face
MonitorSession "1" -- "0..*" Event
MonitorSession "1" -- "0..*" Sample
@enduml
```

*Hình 2.12. Biểu đồ lớp phía máy chủ của phiên bản web*

## 2.5. Thiết kế cơ sở dữ liệu

Hai phiên bản dùng hai CSDL độc lập với cùng năm thực thể. Phiên bản desktop sử dụng SQLite: CSDL quan hệ nhúng, lưu trong một tệp duy nhất `monitor.db` cùng thư mục với mã nguồn, không cần cài đặt máy chủ. Lựa chọn này phù hợp với yêu cầu xử lý và lưu trữ hoàn toàn cục bộ. Tệp có thể mở bằng công cụ DB Browser for SQLite để tra cứu. Phiên bản web sử dụng PostgreSQL 16 vì nhiều người dùng đọc và ghi đồng thời, cần ràng buộc khóa ngoại chặt chẽ và kiểu dữ liệu `JSONB` cho thống kê phiên.

### 2.5.1. Thiết kế mô hình thực thể liên kết

CSDL gồm năm thực thể:

- **Người dùng (`users`):** hồ sơ người dùng kèm mức nền hiệu chỉnh. Ngoài người dùng thật, các bộ dữ liệu công khai cũng được gán cho một "người dùng" đại diện (`yawdd_dataset`, `nthu_dataset`) để quản lý thống nhất.
- **Phiên (`sessions`):** một khoảng thời gian liên tục thu dữ liệu hoặc giám sát, phân loại bằng thuộc tính `kind`.
- **Mẫu (`samples`):** véc-tơ 7 đặc trưng đã chuẩn hóa của một khung hình, kèm nhãn.
- **Sự kiện (`events`):** một lần phát sinh hoặc thay đổi cảnh báo.
- **Khuôn mặt (`faces`):** một véc-tơ đặc trưng khuôn mặt 128 chiều của người dùng.

```mermaid
erDiagram
    users ||--o{ sessions : "có"
    users ||--o{ faces : "đăng ký"
    sessions ||--o{ samples : "chứa"
    sessions ||--o{ events : "phát sinh"

    users {
        INTEGER id PK
        TEXT name UK "NOT NULL"
        REAL base_ear
        REAL base_pitch
        REAL base_blink
        INTEGER base_ver
        REAL created
    }
    sessions {
        INTEGER id PK
        INTEGER user_id FK "NOT NULL"
        TEXT kind "NOT NULL"
        REAL started
        REAL ended
    }
    samples {
        INTEGER id PK
        INTEGER session_id FK "NOT NULL"
        REAL t
        REAL ear_n
        REAL mar
        REAL dpitch
        REAL roll
        REAL yaw
        REAL blink
        REAL jaw
        INTEGER label "NOT NULL"
    }
    events {
        INTEGER id PK
        INTEGER session_id FK "NOT NULL"
        REAL t
        TEXT type
        INTEGER level
        REAL score
    }
    faces {
        INTEGER id PK
        INTEGER user_id FK "NOT NULL"
        BLOB emb "NOT NULL"
        REAL created
    }
```

*Hình 2.13. Sơ đồ mô hình thực thể liên kết của phiên bản desktop (SQLite)*

```mermaid
erDiagram
    users ||--o{ sessions : "có"
    users ||--o{ faces : "đăng ký"
    sessions ||--o{ samples : "chứa"
    sessions ||--o{ events : "phát sinh"

    users {
        INTEGER id PK
        VARCHAR_100 name UK "NOT NULL"
        VARCHAR_255 email UK "NOT NULL"
        VARCHAR_255 password_hash "NOT NULL"
        VARCHAR_20 role "driver hoặc admin"
        FLOAT base_ear
        FLOAT base_pitch
        FLOAT base_blink
        INTEGER base_ver "NOT NULL"
        TIMESTAMPTZ created_at "NOT NULL"
    }
    sessions {
        INTEGER id PK
        INTEGER user_id FK "NOT NULL"
        VARCHAR_100 kind "NOT NULL"
        TIMESTAMPTZ started_at "NOT NULL"
        TIMESTAMPTZ ended_at
        JSONB stats
    }
    samples {
        INTEGER id PK
        INTEGER session_id FK "NOT NULL"
        TIMESTAMPTZ timestamp "NOT NULL"
        FLOAT ear_n
        FLOAT mar
        FLOAT dpitch
        FLOAT roll
        FLOAT yaw
        FLOAT blink
        FLOAT jaw
        INTEGER label "NOT NULL"
    }
    events {
        INTEGER id PK
        INTEGER session_id FK "NOT NULL"
        TIMESTAMPTZ timestamp "NOT NULL"
        VARCHAR_20 type "NOT NULL"
        INTEGER level "NOT NULL"
        FLOAT score
    }
    faces {
        INTEGER id PK
        INTEGER user_id FK "NOT NULL"
        BYTEA embedding "NOT NULL"
        TIMESTAMPTZ created_at "NOT NULL"
    }
```

*Hình 2.14. Sơ đồ mô hình thực thể liên kết của phiên bản web (PostgreSQL)*

| Thực thể nguồn | Quan hệ | Thực thể đích | Diễn giải nghiệp vụ |
|---|---|---|---|
| users | 1 - N | sessions | Một người dùng có nhiều phiên thu dữ liệu hoặc giám sát; mỗi phiên thuộc đúng một người dùng. |
| users | 1 - N | faces | Một người dùng có nhiều véc-tơ khuôn mặt thu từ nhiều góc nhìn; người dùng chưa đăng ký có 0 véc-tơ. |
| sessions | 1 - N | samples | Một phiên thu dữ liệu chứa nhiều mẫu theo thứ tự thời gian; phiên giám sát không ghi mẫu. |
| sessions | 1 - N | events | Một phiên giám sát phát sinh nhiều sự kiện cảnh báo; phiên thu dữ liệu không phát sinh sự kiện. |

*Bảng 2.13. Mối quan hệ giữa các thực thể*

**Quy ước giá trị thuộc tính `sessions.kind`** cho biết nguồn gốc phiên:

- `collect`: phiên thu dữ liệu từ webcam (mỗi lần bật ghi tạo một phiên).
- `monitor`: phiên giám sát.
- `yawdd:<mã người>:<hành vi>:<tên video>#<số đoạn>`: một đoạn video YawDD đã cắt, với hành vi là `normal`, `talking` hoặc `yawning`.
- `nthu_img:<nhóm>` và `nthu_vid:<đường dẫn video>`: dữ liệu NTHU-DDD dạng ảnh và dạng video.

Chương trình huấn luyện dựa vào tiền tố `nthu_img` để loại các phiên ảnh rời rạc khỏi việc tạo cửa sổ thời gian.

### 2.5.2. Thiết kế các bảng dữ liệu vật lý

#### a) Phiên bản desktop (SQLite)

Lược đồ vật lý được khởi tạo bởi hàm `db.connect()` bằng các câu lệnh `CREATE TABLE IF NOT EXISTS`. Thời gian được lưu dạng số thực (giây kể từ mốc Unix) để thuận tiện tính khoảng thời gian. Khóa ngoại được khai báo trong lược đồ, tuy nhiên chế độ kiểm tra khóa ngoại của SQLite (`PRAGMA foreign_keys`) không được bật; tính toàn vẹn tham chiếu do mã nguồn bảo đảm, ví dụ khi nạp lại YawDD chương trình xóa mẫu trước rồi mới xóa phiên.

Hàm `_migrate()` chạy trước mỗi lần kết nối để nâng cấp CSDL từ các phiên bản trước:

- Đổi tên bảng `drivers` thành `users` và cột `sessions.driver_id` thành `user_id`, phản ánh việc tổng quát hóa đối tượng sử dụng theo góp ý của giảng viên hướng dẫn.
- Bổ sung các cột mới nếu chưa có: `samples.yaw`, `samples.blink`, `samples.jaw`, `users.base_ver`, `users.base_blink`.

Bốn bảng cốt lõi được trình bày dưới đây. Bảng `events` và cấu trúc các tệp dữ liệu ngoài CSDL (tệp mô hình `.joblib`, tệp CSV xuất ra, tệp kết quả kiểm thử) được trình bày tại Phụ lục I.

| STT | Thuộc tính | Kiểu dữ liệu | Ràng buộc | Mô tả |
|---|---|---|---|---|
| 1 | id | INTEGER | PRIMARY KEY | Định danh người dùng |
| 2 | name | TEXT | UNIQUE, NOT NULL | Tên người dùng, dùng làm khóa nghiệp vụ khi chạy lệnh (`--user`) |
| 3 | base_ear | REAL | NULL khi chưa hiệu chỉnh | Mức nền EAR (phân vị 80 khi nhìn thẳng, mắt mở) |
| 4 | base_pitch | REAL | | Mức nền góc gật đầu (trung vị) |
| 5 | base_blink | REAL | DEFAULT 0 | Mức nền hệ số nhắm mắt khi mắt mở, trong đoạn [0; 0,6] |
| 6 | base_ver | INTEGER | DEFAULT 0 | Phiên bản công thức đặc trưng tại thời điểm hiệu chỉnh; mức nền chỉ hợp lệ khi bằng `BASE_VER` (= 3) |
| 7 | created | REAL | | Thời điểm tạo hồ sơ |

*Bảng 2.14. Cấu trúc bảng users*

| STT | Thuộc tính | Kiểu dữ liệu | Ràng buộc | Mô tả |
|---|---|---|---|---|
| 1 | id | INTEGER | PRIMARY KEY | Định danh phiên |
| 2 | user_id | INTEGER | NOT NULL, FK → users.id | Người dùng của phiên |
| 3 | kind | TEXT | NOT NULL | Loại và nguồn gốc phiên (xem quy ước tại mục 2.5.1) |
| 4 | started | REAL | | Thời điểm bắt đầu phiên |
| 5 | ended | REAL | NULL khi phiên chưa đóng | Thời điểm kết thúc phiên |

*Bảng 2.15. Cấu trúc bảng sessions*

| STT | Thuộc tính | Kiểu dữ liệu | Ràng buộc | Mô tả |
|---|---|---|---|---|
| 1 | id | INTEGER | PRIMARY KEY | Định danh mẫu; thứ tự tăng dần phản ánh thứ tự thời gian trong phiên |
| 2 | session_id | INTEGER | NOT NULL, FK → sessions.id, có chỉ mục `idx_samples_session` | Phiên chứa mẫu |
| 3 | t | REAL | | Thời điểm của khung hình |
| 4 | ear_n | REAL | | EAR đã chuẩn hóa theo mức nền |
| 5 | mar | REAL | | Tỷ lệ mở miệng |
| 6 | dpitch | REAL | | Độ lệch góc gật đầu so với mức nền |
| 7 | roll | REAL | | Góc nghiêng đầu (độ) |
| 8 | yaw | REAL | DEFAULT 0 | Góc quay ngang chia 100 |
| 9 | blink | REAL | NULL với dữ liệu cũ | Hệ số nhắm mắt đã chuẩn hóa; mẫu có giá trị NULL bị loại khi huấn luyện |
| 10 | jaw | REAL | | Hệ số há miệng kết hợp |
| 11 | label | INTEGER | NOT NULL | Nhãn: 0 tỉnh táo, 1 buồn ngủ, 2 ngáp |

*Bảng 2.16. Cấu trúc bảng samples*

| STT | Thuộc tính | Kiểu dữ liệu | Ràng buộc | Mô tả |
|---|---|---|---|---|
| 1 | id | INTEGER | PRIMARY KEY | Định danh véc-tơ khuôn mặt |
| 2 | user_id | INTEGER | NOT NULL, FK → users.id | Người dùng sở hữu véc-tơ |
| 3 | emb | BLOB | NOT NULL | Véc-tơ 128 số thực 32 bit (512 byte), đã chuẩn hóa độ dài 1, lưu dạng nhị phân |
| 4 | created | REAL | | Thời điểm thu véc-tơ |

*Bảng 2.17. Cấu trúc bảng faces*

Thiết kế bảng `faces` chỉ lưu véc-tơ đặc trưng, không lưu ảnh khuôn mặt. Hàm `load_gallery()` đọc toàn bộ bảng bằng một truy vấn kết nối với `users` và trả về từ điển ánh xạ tên người dùng tới ma trận véc-tơ kích thước $k \times 128$. Ma trận này được giữ trong bộ nhớ suốt phiên giám sát, nên mỗi lần nhận diện chỉ là một phép nhân ma trận với véc-tơ, không cần truy vấn CSDL.

#### b) Phiên bản web (PostgreSQL)

Lược đồ được tạo bằng Alembic (`init_schema_5_bang`, phiên bản `19ee484a458f`) qua tập lệnh `init_db.py`. Bảng 2.18 nêu các khác biệt so với phiên bản desktop; cấu trúc đầy đủ được trình bày tại Phụ lục I.

| Bảng | Khác biệt so với SQLite | Lý do |
|---|---|---|
| `users` | Thêm `email` (duy nhất), `password_hash`, `role` (ràng buộc `CHECK` chỉ nhận `driver` hoặc `admin`) | Mỗi tài khoản đăng nhập gắn liền với hồ sơ hiệu chỉnh, khuôn mặt và lịch sử của chính người đó |
| `sessions` | Thêm `stats` kiểu `JSONB`: số khung hình, FPS trung bình, số sự kiện và thời gian ở từng trạng thái | Tính tỷ lệ tập trung mà không phải lưu từng khung hình |
| `events` | Ba chỉ mục theo `session_id`, `timestamp` và cặp (`session_id`, `timestamp`) | Tăng tốc lọc lịch sử và gom nhóm biểu đồ |
| `faces` | Cột `emb` đổi thành `embedding` kiểu `BYTEA`, vẫn 512 byte | Tương đương kiểu `BLOB` của SQLite |
| `samples` | Cấu trúc tương đương | Có sẵn để mở rộng; phiên bản web **chưa** có chức năng ghi mẫu |
| Tất cả | Thời gian dùng `TIMESTAMPTZ` thay cho số thực; khóa ngoại có `ON DELETE CASCADE` và luôn được kiểm tra | Tính thống kê theo múi giờ; bảo đảm toàn vẹn tham chiếu ở mức CSDL |

*Bảng 2.18. Khác biệt lược đồ giữa phiên bản web và phiên bản desktop*

## Tiểu kết chương 2

Chương 2 đã chuyển hóa bài toán giám sát buồn ngủ và nhận diện người dùng thành hồ sơ thiết kế chi tiết. Từ phân tích nhu cầu và các vai trò sử dụng, nhóm xác định bốn quy trình nghiệp vụ cốt lõi, 44 yêu cầu chức năng và tám nhóm yêu cầu phi chức năng. Các ca sử dụng, luồng hoạt động và trình tự xử lý được mô hình hóa bằng UML. Kiến trúc năm tầng của phiên bản desktop bảo đảm đặc trưng dùng khi huấn luyện và khi suy luận là một. Bộ quyết định sáu bước kết hợp mô hình học máy với các luật phủ quyết dựa trên MediaPipe, cùng cơ chế vùng trễ, đếm thời gian và làm mượt để hạn chế báo nhầm. Phiên bản web dùng lại phần lõi này trong mô hình khách – chủ, truyền khung hình qua WebSocket, xác thực bằng JWT và phân quyền hai vai trò. Năm thực thể hồ sơ, phiên, mẫu, sự kiện và véc-tơ khuôn mặt được lưu trong SQLite ở phiên bản desktop và PostgreSQL ở phiên bản web. Đây là cơ sở để Chương 3 trình bày kết quả cài đặt, thực nghiệm và đánh giá.
