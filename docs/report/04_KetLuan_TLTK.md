# KẾT LUẬN

## 1. Những kết quả đạt được

### a) Về phía nhóm thực hiện

- **Về chuyên môn kỹ thuật:** nhóm đã nắm được quy trình xây dựng một hệ thống thị giác máy tính hoàn chỉnh, từ khảo sát phương pháp, thu thập và gán nhãn dữ liệu, thiết kế đặc trưng, huấn luyện và đánh giá mô hình, đến tích hợp vào ứng dụng thời gian thực. Nhóm đã vận dụng các mô hình học sẵn (MediaPipe Face Landmarker, SFace), thuật toán Extra Trees và cơ sở dữ liệu quan hệ SQLite vào một bài toán cụ thể. Nhóm cũng rút ra kinh nghiệm về các vấn đề thực tế như báo nhầm khi quay đầu, sai lệch giữa các phiên bản thư viện, và đánh giá mô hình tránh rò rỉ dữ liệu bằng cách tách tập kiểm tra theo phiên.
- **Về phát triển ứng dụng web:** nhóm đã đưa một phần lõi xử lý ảnh viết cho máy tính cá nhân lên mô hình khách – chủ: truyền khung hình qua WebSocket, tách tác vụ nặng khỏi vòng lặp bất đồng bộ của FastAPI, xác thực bằng JWT, quản lý lược đồ PostgreSQL bằng Alembic và xây dựng giao diện bằng React.
- **Về kỹ năng làm việc:** nhóm hoàn thiện kỹ năng làm việc nhóm, quản lý mã nguồn bằng Git, tiếp thu góp ý của giảng viên hướng dẫn để điều chỉnh phạm vi đề tài (tổng quát hóa đối tượng sử dụng), và viết tài liệu kỹ thuật.

### b) Về phía hệ thống sản phẩm

Hệ thống đã được cài đặt với các chức năng theo thiết kế, gồm phiên bản desktop và phiên bản web dùng chung phần lõi phân tích:

- **Giám sát thời gian thực** năm trạng thái (tỉnh táo, buồn ngủ, ngáp, nhìn chỗ khác, không thấy khuôn mặt), cảnh báo hai mức qua ba kênh: hình ảnh, âm thanh và giọng nói tiếng Việt.
- **Bộ quyết định lai** kết hợp mô hình Extra Trees tự huấn luyện với luật dựa trên hệ số biểu cảm của MediaPipe; các cơ chế phủ quyết, vùng trễ, đếm thời gian và làm mượt giúp phân biệt buồn ngủ với quay đầu, cúi nhìn, nói chuyện, cười.
- **Cá nhân hóa:** hiệu chỉnh mức nền 8 giây cho từng người dùng; nhận diện người dùng bằng khuôn mặt (SFace) và tự chuyển hồ sơ khi đổi người.
- **Quy trình dữ liệu và huấn luyện khép kín:** thu dữ liệu từ webcam, nạp bộ dữ liệu YawDD (đã nạp 124.223 khung hình hợp lệ) và NTHU-DDD, huấn luyện hai mô hình. Trên tập kiểm tra tách theo phiên, mô hình cửa sổ đạt F1 bằng 0,98 cho lớp ngáp.
- **Công cụ kiểm thử theo kịch bản** tự động chấm độ chính xác theo khung hình, precision, recall, F1, tỷ lệ phát hiện cảnh báo, số lần báo nhầm, độ trễ cảnh báo và tỷ lệ nhận diện đúng người dùng.
- **Kết quả thực nghiệm thời gian thực:** qua năm điều kiện ánh sáng và vị trí ngồi, hệ thống đạt độ chính xác theo khung hình 90,3%, phát hiện 100% các kịch bản buồn ngủ và rời vị trí, F1 nhận biết ngáp 99,9%, nhận diện đúng người dùng 100% (sau khi loại hồ sơ trùng); 10 trên 11 kịch bản kiểm thử thủ công đạt yêu cầu.
- **Phiên bản web:** đăng ký, đăng nhập, phân quyền hai vai trò; giám sát và cảnh báo ngay trên trình duyệt; đăng ký khuôn mặt và hiệu chỉnh; bốn chỉ số, bốn biểu đồ thống kê và lịch sử phiên. Cả 14 kịch bản kiểm thử phía máy chủ đạt yêu cầu. Với bốn luồng camera đồng thời, mỗi luồng đạt khoảng 10,6 khung hình/giây, thời gian phản hồi trung bình dưới 90 ms khi đo trên cùng một máy.
- **Sẵn sàng mở rộng mô hình:** máy chủ có giao diện chung để gắn thêm mô hình biểu cảm PyTorch hoặc TensorFlow mà không sửa bộ quyết định.
- **Phiên bản desktop chạy hoàn toàn cục bộ trên CPU:** sau khi tối ưu số luồng dự đoán, tổng thời gian xử lý mỗi khung hình khoảng 19 ms (trần khoảng 54 khung hình/giây); không lưu ảnh khuôn mặt, chỉ lưu véc-tơ đặc trưng; phiên giám sát luôn được đóng kể cả khi người dùng tắt cửa sổ dòng lệnh.

## 2. Những hạn chế của hệ thống

Bên cạnh các kết quả trên, nhóm ghi nhận những hạn chế sau, được xác định từ mã nguồn và các phép đo thực tế:

- **Chưa có mô hình học máy cho trạng thái buồn ngủ.** Toàn bộ 2.300 mẫu thu từ webcam, gồm 1.241 mẫu nhãn buồn ngủ, được ghi trước khi hệ thống bổ sung hệ số nhắm mắt nên bị loại khi huấn luyện. Dữ liệu NTHU-DDD chưa được nạp. Vì vậy mô hình hiện chỉ phân biệt tỉnh táo với ngáp; buồn ngủ được phát hiện bằng luật trên hệ số nhắm mắt.
- **Đánh giá mô hình còn lạc quan.** Nhãn ngáp của YawDD được cắt tự động bằng chính ngưỡng hệ số há miệng và MAR, trùng với nhóm đặc trưng quan trọng nhất của mô hình. Trên tập kiểm tra, F1 lớp ngáp gần 1. Trên dữ liệu thời gian thực, thí nghiệm so sánh chế độ chưa cho thấy mô hình tự huấn luyện cải thiện kết quả so với chỉ dùng luật (95,3% so với 88,4% độ chính xác khung hình, mỗi chế độ một lần chạy).
- **Báo nhầm buồn ngủ còn cao.** Precision trạng thái buồn ngủ chỉ 66,3%; 28 lần báo nhầm trong các kịch bản không buồn ngủ (khoảng 4,5 lần mỗi phút kiểm thử), tập trung ở chớp mắt liên tục (13 lần), nói chuyện và cười (6 lần), cúi nhìn xuống (4 lần). Cảnh báo sai lặp lại dễ khiến người dùng bỏ qua cảnh báo thật.
- **Phạm vi kiểm thử còn hẹp.** Kiểm thử thời gian thực mới thực hiện với một người dùng; điều kiện người dùng thứ hai (DK6) và kịch bản tự chuyển hồ sơ (TC-17) chưa thực hiện. Đăng ký trùng khuôn mặt chỉ được cảnh báo, không bị chặn, và trên thực tế đã làm giảm tỷ lệ nhận diện ở các lần chạy đầu.
- **Dung lượng mô hình dự phòng lớn:** tệp `model_frame.joblib` có dung lượng 176 MB dù chỉ được dùng khi thiếu mô hình cửa sổ. Thời gian khởi tạo mô hình khoảng 1 giây.
- **Phiên bản web chưa được đánh giá đầy đủ:** kiểm thử mới thực hiện ở phía máy chủ với video có sẵn; giao diện, âm thanh, giọng nói và độ chính xác với webcam trên trình duyệt chưa được đo. Tốc độ khoảng 13 khung hình/giây làm cửa sổ 45 khung hình kéo dài khoảng 3,5 giây, khác với điều kiện của phiên bản desktop. Sự kiện phát sinh trong lúc mất CSDL không được ghi lại sau đó. Mã nguồn web chưa có bộ kiểm thử tự động đi kèm.
- **Phiên bản web mới chạy ở môi trường phát triển:** chưa triển khai HTTPS và máy chủ công khai, nên chưa dùng được camera của điện thoại. Chưa có ứng dụng di động. Chưa có chức năng thu mẫu, huấn luyện trên web và chưa có mô hình biểu cảm nào được gắn vào. Dữ liệu hai phiên bản không đồng bộ.
- **Giới hạn môi trường:** phiên bản desktop chỉ chạy trên Windows (đường dẫn phông chữ và tệp khởi động `.bat` dành cho Windows); mỗi camera chỉ theo dõi một khuôn mặt; cần đủ ánh sáng do dùng webcam thường, không có camera hồng ngoại.
- **Bảo mật cơ bản:** cả hai CSDL đều chưa mã hóa véc-tơ khuôn mặt, là dữ liệu sinh trắc học. Phiên bản desktop không có xác thực và SQLite không bật kiểm tra khóa ngoại. Phiên bản web chưa giới hạn số lần đăng nhập sai, chưa có đổi mật khẩu, thu hồi token và xóa tài khoản.
- **Chưa phân tích cảm xúc:** hệ thống chỉ phân tích các biểu hiện liên quan đến mức độ tỉnh táo, chưa phân loại trạng thái cảm xúc.
- **Một số điểm chưa nhất quán trong mã nguồn và tài liệu:** `requirements.txt` ghi `numpy<2` nhưng môi trường thực tế dùng NumPy 2.5.4; thông báo tải mô hình ghi khoảng 50 MB trong khi tệp thực tế là 3,6 MB; một số chuỗi giao diện vẫn dùng từ "tài xế"; tài liệu `KIEM_THU.md` ghi giá trị mặc định của tham số làm mượt khác với mã nguồn.

## 3. Hướng phát triển trong tương lai

- **Tối ưu thêm hiệu năng và dung lượng:** giảm số cây hoặc độ sâu của mô hình khung hình để thu nhỏ dung lượng tệp; lưu mô hình với `n_jobs = 1` ngay từ bước huấn luyện thay vì điều chỉnh khi nạp.
- **Giảm báo nhầm buồn ngủ:** dùng kết quả kiểm thử để điều chỉnh các ngưỡng (`blink_thresh`, `release_after`, độ dài cửa sổ trung bình) và phân biệt chuỗi chớp mắt nhanh với nhắm mắt kéo dài, ví dụ đếm số lần mở mắt trong cửa sổ; bổ sung dữ liệu cười, cúi nhìn có nhãn tỉnh táo; mở rộng kiểm thử với nhiều người dùng.
- **Hoàn thiện dữ liệu và mô hình buồn ngủ:** thu lại dữ liệu webcam có hệ số nhắm mắt cho cả ba nhãn, nạp NTHU-DDD, huấn luyện mô hình ba lớp; gán nhãn thủ công một phần dữ liệu YawDD để có tập kiểm tra độc lập với quy tắc cắt tự động.
- **Hoàn thiện phiên bản web:** đánh giá độ chính xác với webcam trên trình duyệt theo cùng bộ kịch bản; quy đổi các cửa sổ tính theo số khung hình sang thời gian thực để kết quả không phụ thuộc FPS; triển khai HTTPS; lưu tạm và ghi lại sự kiện khi CSDL phục hồi; viết bộ kiểm thử tự động; đồng bộ hồ sơ giữa hai phiên bản.
- **Mở rộng sang phân tích cảm xúc:** tận dụng các hệ số biểu cảm mà MediaPipe đã cung cấp, vốn tương ứng với các đơn vị cử động khuôn mặt trong FACS, để xây dựng bộ phân loại trạng thái cảm xúc như căng thẳng, khó chịu, mệt mỏi. Giao diện `BaseExpressionClassifier` trên máy chủ web cho phép gắn mô hình này khi đã huấn luyện xong.
- **Ứng dụng cho tài xế xe công nghệ:** phát triển ứng dụng di động sử dụng REST API và WebSocket sẵn có, hoặc xử lý ngay trên điện thoại (MediaPipe có phiên bản cho Android và iOS) để không phụ thuộc kết nối mạng khi di chuyển; bổ sung camera hồng ngoại cho điều kiện ban đêm; kết hợp cảnh báo trạng thái tức thời với dữ liệu thời gian làm việc để đưa ra gợi ý nghỉ ngơi. Hướng này cần kiểm thử riêng trong điều kiện phương tiện chuyển động và cần tuân thủ quy định về an toàn khi sử dụng thiết bị trên xe.
- **Tăng cường độ tin cậy và bảo mật:** chặn đăng ký khi khuôn mặt trùng với người dùng đã có (thay vì chỉ cảnh báo); mã hóa véc-tơ khuôn mặt hoặc toàn bộ CSDL; bật kiểm tra khóa ngoại của SQLite; bổ sung xác nhận trước khi chuyển hồ sơ; giới hạn số lần đăng nhập sai, hỗ trợ đổi mật khẩu, thu hồi token và cho người dùng tự xóa dữ liệu của mình.
- **Đồng bộ mã nguồn và tài liệu:** cập nhật `requirements.txt`, thống nhất thuật ngữ "người dùng" trên giao diện.

Mục tiêu dài hạn của đề tài là phát triển hệ thống thành một trợ lý giám sát trạng thái gọn nhẹ, chạy trên thiết bị phổ thông, tôn trọng quyền riêng tư, có thể đồng hành cùng người làm việc trước máy tính và tài xế xe công nghệ trong việc duy trì sự tỉnh táo và an toàn.

---

# DANH MỤC TÀI LIỆU THAM KHẢO

[1] Soukupová T., Čech J. (2016), "Real-Time Eye Blink Detection using Facial Landmarks", *Proceedings of the 21st Computer Vision Winter Workshop (CVWW 2016)*, Rimske Toplice, Slovenia.

[2] Kartynnik Y., Ablavatski A., Grishchenko I., Grundmann M. (2019), "Real-time Facial Surface Geometry from Monocular Video on Mobile GPUs", *arXiv preprint arXiv:1907.06724*.

[3] Lugaresi C. và cộng sự (2019), "MediaPipe: A Framework for Building Perception Pipelines", *arXiv preprint arXiv:1906.08172*.

[4] Dinges D. F., Mallis M. M., Maislin G., Powell J. W. (1998), *Evaluation of Techniques for Ocular Measurement as an Index of Fatigue and the Basis for Alertness Management*, Báo cáo DOT HS 808 762, National Highway Traffic Safety Administration, Hoa Kỳ.

[5] Geurts P., Ernst D., Wehenkel L. (2006), "Extremely randomized trees", *Machine Learning*, 63(1), 3–42.

[6] Pedregosa F. và cộng sự (2011), "Scikit-learn: Machine Learning in Python", *Journal of Machine Learning Research*, 12, 2825–2830.

[7] Zhong Y., Deng W., Hu J., Zhao D., Li X., Wen D. (2021), "SFace: Sigmoid-Constrained Hypersphere Loss for Robust Face Recognition", *IEEE Transactions on Image Processing*, 30.

[8] Ekman P., Friesen W. V. (1978), *Facial Action Coding System: A Technique for the Measurement of Facial Movement*, Consulting Psychologists Press, Palo Alto.

[9] Abtahi S., Omidyeganeh M., Shirmohammadi S., Hariri B. (2014), "YawDD: A Yawning Detection Dataset", *Proceedings of the 5th ACM Multimedia Systems Conference (MMSys '14)*, 24–28.

[10] Weng C.-H., Lai Y.-H., Lai S.-H. (2017), "Driver Drowsiness Detection via a Hierarchical Temporal Deep Belief Network", trong *Computer Vision – ACCV 2016 Workshops*, Lecture Notes in Computer Science, vol. 10118, Springer.

[11] Địa chỉ trang Web: https://www.affectiva.com, Ngày truy cập: 10/12/2026, Tên bài: "In-Cabin Sensing AI" (Smart Eye – Affectiva), Đường link: https://www.affectiva.com/product/in-cabin-sensing-ai

[12] Địa chỉ trang Web: https://seeingmachines.com, Ngày truy cập: 10/12/2026, Tên bài: "Guardian – Fleet", Đường link: https://seeingmachines.com/fleet

[13] Địa chỉ trang Web: https://www.samsara.com, Ngày truy cập: 10/12/2026, Tên bài: "Drowsiness Detection", Đường link: https://www.samsara.com/products/cameras/drowsiness-detection

[14] Địa chỉ trang Web: https://www.grab.com, Ngày truy cập: 10/12/2026, Tên bài: "Making a facial recognition system for Southeast Asia", Đường link: https://www.grab.com/sg/inside-grab/stories/making-a-facial-recognition-system-for-southeast-asia/

[15] Địa chỉ trang Web: https://developers.google.com, Ngày truy cập: 10/12/2026, Tên bài: "Face landmark detection guide" (MediaPipe Face Landmarker task), Đường link: https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker

[16] Địa chỉ trang Web: https://github.com/opencv/opencv_zoo, Ngày truy cập: 10/12/2026, Tên bài: "SFace: Sigmoid-Constrained Hypersphere Loss for Robust Face Recognition" (OpenCV Model Zoo), Đường link: https://github.com/opencv/opencv_zoo/tree/main/models/face_recognition_sface

[17] Địa chỉ trang Web: https://fastapi.tiangolo.com, Ngày truy cập: 12/12/2026, Tên bài: "FastAPI", Đường link: https://fastapi.tiangolo.com/

[18] Địa chỉ trang Web: https://react.dev, Ngày truy cập: 12/12/2026, Tên bài: "React", Đường link: https://react.dev/

[19] Fette I., Melnikov A. (2011), *The WebSocket Protocol*, RFC 6455, Internet Engineering Task Force. Đường link: https://www.rfc-editor.org/rfc/rfc6455

[20] Jones M., Bradley J., Sakimura N. (2015), *JSON Web Token (JWT)*, RFC 7519, Internet Engineering Task Force. Đường link: https://www.rfc-editor.org/rfc/rfc7519

[21] Provos N., Mazières D. (1999), "A Future-Adaptable Password Scheme", *Proceedings of the 1999 USENIX Annual Technical Conference*, Monterey, California, Hoa Kỳ.

[22] Địa chỉ trang Web: https://www.postgresql.org, Ngày truy cập: 12/12/2026, Tên bài: "PostgreSQL 16 Documentation", Đường link: https://www.postgresql.org/docs/16/index.html
