# PHỤ LỤC

## Phụ lục A - Chân dung người dùng và Bản đồ hành trình người dùng

Các chân dung người dùng dưới đây là **giả định thiết kế**, được nhóm xây dựng từ trải nghiệm của các thành viên và quá trình thử nghiệm, không phải kết quả khảo sát định lượng. Chân dung A.3 mô tả nhóm đối tượng áp dụng tiềm năng; hệ thống hiện chưa được triển khai trên phương tiện.

| Mục | Nội dung |
|---|---|
| Đại diện | Sinh viên đại học, 20–22 tuổi |
| Bối cảnh | Học bài, làm đồ án, ôn thi trên máy tính xách tay có webcam, thường vào buổi tối và đêm khuya |
| Mục tiêu | Duy trì tập trung trong các buổi học dài; nhận biết sớm khi mệt để nghỉ ngơi hợp lý |
| Khó khăn | Ngủ gật trước máy mà không nhận ra; các ứng dụng nhắc nhở theo giờ không phản ánh trạng thái thật; lo ngại bị ghi hình |
| Kỳ vọng với hệ thống | Cài đặt đơn giản, chạy được trên máy sẵn có; không báo nhầm khi cúi xuống đọc sách hay quay sang ghi chép; không lưu ảnh |
| Chức năng liên quan | Giám sát thời gian thực, cảnh báo giọng nói, hiệu chỉnh cá nhân, xử lý cục bộ |

*Bảng A.1. Chân dung người dùng đại diện 1: Sinh viên học tập trước máy tính*

| Mục | Nội dung |
|---|---|
| Đại diện | Nhân viên văn phòng, lập trình viên, 23–35 tuổi |
| Bối cảnh | Làm việc 8–10 giờ mỗi ngày trước máy tính; máy có thể được dùng chung giữa nhiều người trong ca làm việc |
| Mục tiêu | Giảm sai sót do mệt mỏi vào cuối ca; theo dõi được thời điểm thường mất tập trung |
| Khó khăn | Mệt mỏi tích lũy vào buổi chiều; công cụ hiện có không phân biệt được người đang dùng máy |
| Kỳ vọng với hệ thống | Tự nhận ra người đang ngồi để áp dụng thiết lập riêng; có lịch sử sự kiện để xem lại; cảnh báo không gây phiền trong lúc họp, nói chuyện |
| Chức năng liên quan | Nhận diện người dùng, tự chuyển hồ sơ, ghi sự kiện, chống báo nhầm khi nói chuyện, cười |

*Bảng A.2. Chân dung người dùng đại diện 2: Người làm việc văn phòng*

| Mục | Nội dung |
|---|---|
| Đại diện | Tài xế xe công nghệ, 25–45 tuổi (đối tượng áp dụng tiềm năng) |
| Bối cảnh | Làm việc nhiều giờ liên tục, kể cả ban đêm; thiết bị sẵn có chủ yếu là điện thoại thông minh |
| Mục tiêu | Được nhắc nghỉ ngơi khi có dấu hiệu mệt mỏi thực sự, không chỉ dựa trên số giờ làm việc |
| Khó khăn | Thiết bị giám sát chuyên dụng đắt, chủ yếu dành cho doanh nghiệp vận tải; điều kiện ánh sáng thay đổi liên tục |
| Kỳ vọng với hệ thống | Cảnh báo bằng âm thanh, giọng nói vì không thể nhìn màn hình; không báo nhầm khi quay đầu quan sát; chạy trên điện thoại |
| Mức độ đáp ứng hiện tại | Đã có: cảnh báo âm thanh, giọng nói; xử lý quay đầu. Có phiên bản web nhưng chưa có HTTPS để dùng camera điện thoại. Chưa có: ứng dụng di động, camera hồng ngoại, kiểm thử trên phương tiện (thuộc hướng phát triển) |

*Bảng A.3. Chân dung người dùng đại diện 3: Tài xế xe công nghệ*

| Giai đoạn | Hành động của người dùng | Điểm chạm với hệ thống | Cảm nhận, rủi ro | Giải pháp của hệ thống |
|---|---|---|---|---|
| Thiết lập | Cài đặt, đăng ký khuôn mặt, hiệu chỉnh | `enroll.py`, màn hình đăng ký | Lo lắng thao tác phức tạp; lo ngại bị lưu ảnh | Hướng dẫn trên màn hình theo từng bước; chỉ lưu véc-tơ đặc trưng |
| Bắt đầu sử dụng | Khởi động ứng dụng | `run_app.bat`, màn hình nhận diện 3 giây | Muốn dùng ngay, không thao tác thêm | Tự nhận diện, tự nạp mức nền |
| Làm việc tỉnh táo | Đọc, gõ phím, quay đầu, cúi xuống, nói chuyện | Màn hình giám sát | Khó chịu nếu bị báo nhầm | Phủ quyết mắt mở, vùng trễ quay đầu, phủ quyết ngáp khi nói chuyện |
| Bắt đầu mệt mỏi | Ngáp, mắt lim dim | Cảnh báo ngáp, cảnh báo buồn ngủ mức 1 | Có thể không để ý màn hình | Âm thanh và giọng nói tiếng Việt |
| Buồn ngủ rõ | Nhắm mắt kéo dài, gật gù | Báo động mức 2 | Nguy cơ cao | Tiếng bíp tần số cao, nhịp dày; viền đỏ |
| Thay đổi môi trường | Đổi chỗ ngồi, đổi ánh sáng, đổi người | Phím `c`, tự chuyển hồ sơ | Ngưỡng cũ không còn phù hợp | Hiệu chỉnh lại nhanh 8 giây; tự nhận diện người mới |
| Kết thúc | Thoát ứng dụng | Phím `q` hoặc đóng cửa sổ | Muốn lưu lại lịch sử | Phiên và sự kiện được lưu trong `monitor.db`; ở phiên bản web xem lại được trên trang thống kê và lịch sử |

*Bảng A.4. Bản đồ hành trình người dùng qua các giai đoạn sử dụng*

## Phụ lục B - Ma trận chức năng theo vai trò người dùng

Phiên bản desktop không có cơ chế tài khoản và phân quyền: mọi chương trình đều chạy với quyền của người sử dụng máy tính. Bảng B.1 thể hiện **phạm vi chức năng dành cho từng vai trò theo mục đích sử dụng**, không phải quyền truy cập được hệ thống cưỡng chế.

| Nhóm chức năng | Chương trình | Người dùng | Người vận hành |
|---|---|---|---|
| Đăng ký khuôn mặt, hiệu chỉnh | `enroll.py` | ✓ | ✓ |
| Giám sát thời gian thực, nhận cảnh báo | `app.py`, `run_app.bat` | ✓ | ✓ |
| Hiệu chỉnh lại, chọn hồ sơ, tắt nhận diện | `app.py` (phím `c`, `--user`, `--no-faceid`) | ✓ | ✓ |
| Điều chỉnh ngưỡng phát hiện | `app.py` (13 tham số của bộ quyết định) | Tùy chọn | ✓ |
| Thu thập dữ liệu có nhãn | `collect_data.py` | — | ✓ |
| Nạp bộ dữ liệu công khai | `ingest_yawdd.py`, `ingest_nthu.py` | — | ✓ |
| Huấn luyện mô hình | `train.py` | — | ✓ |
| Kiểm thử theo kịch bản, tổng hợp báo cáo | `evaluate.py` | — | ✓ |
| Tra cứu, dọn dẹp CSDL | DB Browser for SQLite (công cụ ngoài) | — | ✓ |

*Bảng B.1. Ma trận chức năng theo vai trò của phiên bản desktop*

Ở phiên bản web, quyền truy cập được máy chủ kiểm soát theo vai trò lưu trong tài khoản.

| Chức năng | REST API hoặc WebSocket | Khách (chưa đăng nhập) | `driver` | `admin` |
|---|---|---|---|---|
| Đăng ký, đăng nhập | `/api/auth/register`, `/api/auth/login` | ✓ | ✓ | ✓ |
| Giám sát trên trình duyệt | `/ws/monitor` | ✗ | Tài khoản của mình | Tài khoản của mình |
| Đăng ký khuôn mặt, hiệu chỉnh | `/api/users/{name}/enroll`, `/calibrate` | ✗ | Của mình | Mọi người dùng |
| Xem danh sách người dùng | `/api/users` | ✗ | Chỉ hồ sơ của mình | Tất cả |
| Xem thống kê, phiên, sự kiện | `/api/stats/*`, `/api/sessions`, `/api/events` | ✗ | Của mình | Tất cả, lọc theo người dùng |
| Tạo tài khoản quản trị | Dòng lệnh `init_db.py --create-admin` | ✗ | ✗ | Người có quyền trên máy chủ |

*Bảng B.2. Ma trận phân quyền của phiên bản web*

## Phụ lục C - Danh sách câu chuyện người dùng

| Mã | Vai trò | Câu chuyện người dùng | Yêu cầu liên quan |
|---|---|---|---|
| US-01 | Người dùng | Là người dùng, tôi muốn đăng ký khuôn mặt một lần để hệ thống tự nhận ra tôi ở các lần sau. | FR-01, FR-04 |
| US-02 | Người dùng | Là người dùng, tôi muốn bổ sung thêm ảnh khuôn mặt (ví dụ khi đeo kính) mà không mất dữ liệu cũ để hệ thống nhận diện tốt hơn. | FR-02 |
| US-03 | Người dùng | Là người dùng, tôi muốn được cảnh báo nếu khuôn mặt tôi bị đăng ký trùng với người khác để tránh nhầm hồ sơ. | FR-03 |
| US-04 | Người dùng | Là người dùng, tôi muốn hệ thống hiệu chỉnh theo mắt và tư thế ngồi của tôi để không bị báo nhầm vì mắt tôi nhỏ. | FR-07 |
| US-05 | Người dùng | Là người dùng, tôi muốn hiệu chỉnh lại bằng một phím khi đổi chỗ ngồi hoặc ánh sáng để hệ thống luôn chính xác. | FR-08 |
| US-06 | Người dùng | Là người dùng, tôi muốn khởi động giám sát bằng một thao tác để không mất thời gian thiết lập. | FR-04, FR-11 |
| US-07 | Người dùng | Là người dùng, tôi muốn được cảnh báo khi nhắm mắt quá lâu, với mức cảnh báo mạnh hơn nếu kéo dài, để kịp tỉnh táo lại. | FR-12, FR-17 |
| US-08 | Người dùng | Là người dùng, tôi muốn được nhắc khi ngáp nhưng không bị báo nhầm khi nói chuyện hay cười để cảnh báo đáng tin cậy. | FR-13, FR-18 |
| US-09 | Người dùng | Là người dùng, tôi không muốn bị báo buồn ngủ khi quay đầu hoặc cúi nhìn tài liệu, nhưng muốn được nhắc nếu nhìn chỗ khác quá lâu. | FR-14, FR-18 |
| US-10 | Người dùng | Là người dùng, tôi muốn nghe cảnh báo bằng giọng nói tiếng Việt để nhận biết ngay cả khi không nhìn màn hình. | FR-20, FR-21 |
| US-11 | Người dùng | Là người dùng, tôi muốn thấy rõ hệ thống đang nhận ra tôi và đang thấy mắt tôi mở hay nhắm để tin tưởng kết quả. | FR-16 |
| US-12 | Người dùng | Là người dùng dùng chung máy, tôi muốn hệ thống tự đổi sang hồ sơ của tôi khi tôi ngồi vào để không phải khởi động lại. | FR-06 |
| US-13 | Người dùng | Là người dùng, tôi muốn lịch sử cảnh báo được lưu lại để xem mình thường mệt vào lúc nào. | FR-23, FR-24 |
| US-14 | Người dùng | Là người dùng, tôi muốn điều chỉnh độ nhạy cảnh báo để phù hợp với thói quen của mình. | FR-22 |
| US-15 | Người vận hành | Là người vận hành, tôi muốn thu dữ liệu có nhãn từ webcam theo từng phiên để huấn luyện mô hình riêng. | FR-26 |
| US-16 | Người vận hành | Là người vận hành, tôi muốn nạp bộ dữ liệu công khai và tự cắt đúng đoạn ngáp để có thêm dữ liệu mà không gán nhãn thủ công. | FR-27, FR-28 |
| US-17 | Người vận hành | Là người vận hành, tôi muốn huấn luyện và xem kết quả đánh giá ngay sau khi huấn luyện để quyết định có dùng mô hình mới hay không. | FR-29 |
| US-18 | Người vận hành | Là người vận hành, tôi muốn chạy bộ kịch bản kiểm thử có chấm điểm tự động để so sánh các cấu hình một cách khách quan. | FR-30, FR-31 |
| US-19 | Người vận hành | Là người vận hành, tôi muốn tổng hợp kết quả kiểm thử ở nhiều điều kiện ánh sáng và nhiều người để đánh giá độ ổn định. | FR-32 |
| US-20 | Người vận hành | Là người vận hành, tôi muốn CSDL cũ được tự nâng cấp khi cập nhật phần mềm để không mất dữ liệu đã thu. | FR-25 |
| US-21 | Người dùng (web) | Là người dùng, tôi muốn có tài khoản riêng để dữ liệu của tôi không bị người khác xem. | FR-33 đến FR-36 |
| US-22 | Người dùng (web) | Là người dùng, tôi muốn giám sát ngay trên trình duyệt để không phải cài môi trường Python. | FR-37, FR-38 |
| US-23 | Người dùng (web) | Là người dùng, tôi muốn đăng ký khuôn mặt và hiệu chỉnh có hướng dẫn trên web để tự làm được. | FR-39, FR-40 |
| US-24 | Người dùng (web) | Là người dùng, tôi muốn hệ thống tự kết nối lại khi mạng chập chờn để việc giám sát không bị gián đoạn lâu. | FR-41 |
| US-25 | Người dùng (web) | Là người dùng, tôi muốn xem biểu đồ và lịch sử cảnh báo để biết mình thường mệt lúc nào. | FR-42, FR-43 |
| US-26 | Quản trị viên | Là quản trị viên, tôi muốn xem thống kê của từng người dùng để phát hiện người thường xuyên mệt mỏi. | FR-36, FR-42 |
| US-27 | Quản trị viên | Là quản trị viên, tôi muốn gắn thêm mô hình mới mà không phải sửa phần giám sát. | FR-44 |

*Bảng C.1. Danh sách câu chuyện người dùng*

## Phụ lục D - Chi tiết quy trình nghiệp vụ khác

| STT | Tên quy trình | Mục tiêu quy trình |
|---|---|---|
| QT5 | Quy trình nạp bộ dữ liệu YawDD | Chuyển video YawDD thành các đoạn mẫu có nhãn tỉnh táo/nói chuyện và ngáp, chuẩn hóa cùng thang với dữ liệu webcam |
| QT6 | Quy trình nạp bộ dữ liệu NTHU-DDD | Chuyển ảnh theo thư mục lớp hoặc video kèm tệp nhãn thành mẫu có nhãn |
| QT7 | Quy trình kiểm thử tự động theo kịch bản | Chạy bộ kịch bản có hướng dẫn, ghi kết quả từng khung hình và sinh báo cáo chỉ số |

*Bảng D.1. Danh sách các quy trình nghiệp vụ khác*

| Bước | Thực thể thực hiện | Nội dung xử lý nghiệp vụ | Biểu mẫu và dữ liệu |
|---|---|---|---|
| B1 | Người vận hành | Chạy chế độ thử `ingest_yawdd.py --root <thư mục> --dry-run` để xem số video theo thư mục (`Dash`, `Mirror`) và hành vi | Dòng lệnh |
| B2 | Người vận hành | Chạy nạp thật, có thể chọn `--only-dash`, `--only-mirror`, `--stride`, `--workers`, `--rebuild` | Dòng lệnh |
| B3 | Hệ thống | Phân tích tên tệp: tập con (`dash`/`mirror`), mã người (giới tính và số thứ tự), hành vi (`normal`, `talking`, `yawning`, hoặc `mixed` với `Dash`) | Thông tin video |
| B4 | Hệ thống | Bỏ qua các video đã có phiên trong CSDL (trừ khi `--rebuild`, khi đó xóa mẫu rồi xóa phiên YawDD cũ) | Bảng `sessions` |
| B5 | Hệ thống | Xử lý song song nhiều video; mỗi tiến trình có một `FaceTracker` riêng; trích đặc trưng thô của các khung hình có khuôn mặt | Véc-tơ đặc trưng |
| B6 | Hệ thống | `Mirror` bình thường/nói chuyện: lấy tối đa 450 khung hình, hiệu chỉnh trên chính video, gán nhãn 0 | Nhãn 0 |
| B7 | Hệ thống | `Mirror` ngáp: ước lượng mức nền từ khung hình "bình thường" ($jaw < 0{,}18$, $MAR < 0{,}25$); đánh dấu khung hình há miệng ($jaw \geq 0{,}38$ hoặc $MAR \geq 0{,}45$); ghép thành đoạn liên tục (gộp khe ngắn tới 0,35 s; giữ đoạn dài từ 0,8 s và từ 20 khung hình); gán nhãn 2 | Nhãn 2 |
| B8 | Hệ thống | `Dash`: ước lượng mức nền ($jaw < 0{,}16$, $MAR < 0{,}24$); cắt đoạn ngáp (từ 1,0 s, từ 25 khung hình, gộp khe 0,4 s) gán nhãn 2; cắt đoạn bình thường cách đoạn ngáp tối thiểu 1,2 s, $jaw < 0{,}30$, $MAR < 0{,}36$, dài từ 2 s và từ 45 khung hình, tổng tối đa 450 khung hình, gán nhãn 0 | Nhãn 0, 2 |
| B9 | Hệ thống | Mỗi đoạn được lưu thành một phiên riêng thuộc người dùng đại diện `yawdd_dataset`, với `kind` theo quy ước tại mục 2.5.1; in thống kê khi hoàn tất | Bảng `sessions`, `samples` |

*Bảng D.2. Đặc tả quy trình nạp bộ dữ liệu YawDD*

*Luật nghiệp vụ:* video có ít khung hình thấy mặt (dưới 25 với `Mirror`, dưới 45 với `Dash`) bị bỏ qua; khoảng đệm 1,2 giây quanh đoạn ngáp không được gán nhãn bình thường để tránh nhãn sai ở biên.

| Bước | Thực thể thực hiện | Nội dung xử lý nghiệp vụ | Biểu mẫu và dữ liệu |
|---|---|---|---|
| B1 | Người vận hành | Chạy `ingest_nthu.py --root <thư mục> --dry-run` để xem số ảnh, video và nhãn mà hệ thống đoán được theo từng thư mục | Dòng lệnh |
| B2 | Hệ thống | Đoán nhãn từ tên thư mục và tên tệp theo bộ từ khóa; từ khóa phủ định (ví dụ `nondrowsy`, `no_yawn`) được kiểm tra trước từ khóa gốc để tránh nhận nhầm | Nhãn 0/1/2 |
| B3 | Người vận hành | Nếu có thư mục không đoán được nhãn, tạo tệp `map.json` ánh xạ tên thư mục sang nhãn và chạy lại với `--map` | Tệp JSON |
| B4 | Hệ thống | Dạng ảnh: nhóm ảnh theo (nhóm đối tượng, nhãn); lấy theo `--stride` và tối đa `--max-per-group` (mặc định 4.000) ảnh mỗi nhóm; ước lượng mức nền từ ảnh nhãn tỉnh táo; lưu mỗi nhóm thành phiên `nthu_img:<nhóm>` | Bảng `sessions`, `samples` |
| B5 | Hệ thống | Dạng video: tìm tệp nhãn cùng tên (`.txt`, `.csv`, `.lab`) hoặc tệp có chữ "label" trong cùng thư mục; nhị phân hóa nhãn (từ 1 trở lên là buồn ngủ); lưu thành phiên `nthu_vid:<đường dẫn>` | Bảng `sessions`, `samples` |
| B6 | Hệ thống | In số mẫu đã lưu và số ảnh bị bỏ qua (không thấy mặt hoặc lỗi đọc tệp) | Dòng lệnh |

*Bảng D.3. Đặc tả quy trình nạp bộ dữ liệu NTHU-DDD*

| Bước | Thực thể thực hiện | Nội dung xử lý nghiệp vụ | Biểu mẫu và dữ liệu |
|---|---|---|---|
| B1 | Người vận hành | Chạy `evaluate.py --user <hồ sơ> --condition <điều kiện>`, có thể chọn `--only` để chạy một số kịch bản, `--expect-name` để kiểm tra nhận diện | Dòng lệnh |
| B2 | Hệ thống | Nạp mô hình, mức nền của hồ sơ (hiệu chỉnh nếu chưa có), danh sách khuôn mặt đã đăng ký | Bảng `users`, `faces` |
| B3 | Hệ thống | Với mỗi kịch bản: đặt lại bộ quyết định; hiển thị 3 giây chuẩn bị; ghi trong thời lượng quy định; vẽ trạng thái nhận được so với kỳ vọng | Màn hình kiểm thử |
| B4 | Hệ thống | Ghi mỗi khung hình: trạng thái kỳ vọng, trạng thái hiển thị, trạng thái thô, mức và loại cảnh báo, cờ chấm điểm (sau thời gian chuyển); khoảng mỗi giây khi nhìn gần thẳng thì ghi kết quả nhận diện đúng/sai | Bộ nhớ |
| B5 | Người vận hành | Nhấn `r` để làm lại kịch bản, `s` để bỏ qua, `q` để dừng | Bàn phím |
| B6 | Hệ thống | Lưu `frames.csv` và sinh `report.md` gồm: tổng kết, bảng theo kịch bản, precision/recall/F1 theo trạng thái, ma trận nhầm lẫn, tỷ lệ nhận diện | Thư mục `eval_results/` |
| B7 | Người vận hành | Chạy `evaluate.py --summary` để tổng hợp mọi lần chạy | `eval_results/_TONG_HOP/report.md` |

*Bảng D.4. Đặc tả quy trình kiểm thử tự động theo kịch bản*

*Luật nghiệp vụ:* kịch bản chỉ được ghi nhận khi chạy đủ thời lượng; kịch bản Đạt khi độ chính xác theo khung hình từ 80% trở lên và cảnh báo đúng yêu cầu; số lần cảnh báo được đếm theo sườn lên của mức cảnh báo.

## Phụ lục E - Yêu cầu phi chức năng chi tiết

Mỗi yêu cầu được ghi kèm hiện trạng đáp ứng. Trừ các mục ghi rõ "web", hiện trạng được đánh giá trên phiên bản desktop.

### 1. Yêu cầu bảo mật (SEC)

- **SEC-1:** Hệ thống phải xử lý hình ảnh camera cục bộ, không gửi hình ảnh hay dữ liệu người dùng ra mạng. *Hiện trạng: đáp ứng; kết nối mạng chỉ dùng để tải mô hình ở lần chạy đầu.*
- **SEC-2:** Hệ thống phải dùng câu lệnh tham số hóa cho mọi truy vấn có dữ liệu đầu vào. *Hiện trạng: đáp ứng.*
- **SEC-3:** Hệ thống chỉ được nạp mô hình từ các tệp trong thư mục dự án và kiểm tra số đặc trưng đầu vào trước khi dùng. *Hiện trạng: đáp ứng; lưu ý định dạng `joblib` có thể thực thi mã khi nạp, nên chỉ được dùng tệp mô hình do nhóm tự huấn luyện.*
- **SEC-4:** Hệ thống nên bảo vệ tệp CSDL khỏi truy cập trái phép. *Hiện trạng: chưa đáp ứng; tệp không mã hóa, không có xác thực.*
- **SEC-5 (web):** Máy chủ phải xác thực và kiểm tra quyền ở mọi yêu cầu dữ liệu, chỉ lưu mật khẩu đã băm. *Hiện trạng: đáp ứng (TC-23 đến TC-28).*
- **SEC-6 (web):** Đường truyền phải được mã hóa và đăng nhập sai nhiều lần phải bị giới hạn. *Hiện trạng: chưa đáp ứng.*

### 2. Yêu cầu về tính khả dụng và hiệu suất (AVL)

- **AVL-1:** Thời gian xử lý mỗi khung hình phải nhỏ hơn chu kỳ khung hình của webcam (khoảng 33 ms ở 30 khung hình/giây). *Hiện trạng: đáp ứng trong phép đo offline, trung bình 18,60 ms ở chế độ mặc định (Bảng 3.6).*
- **AVL-2:** Cảnh báo buồn ngủ mức 1 phải xuất hiện trong khoảng 1–1,5 giây kể từ khi mắt nhắm. *Hiện trạng: thiết kế đặt ngưỡng 1,0 giây; độ trễ thực tế đo bằng TC-03, TC-04, TC-10.*
- **AVL-3:** Thao tác chậm (đọc giọng nói) không được chặn vòng lặp xử lý. *Hiện trạng: đáp ứng; chạy ở luồng nền.*
- **AVL-4:** Bộ quyết định phải bắt đầu đưa ra dự đoán theo cửa sổ khi có tối thiểu 15 khung hình (khoảng 0,5 giây). *Hiện trạng: đáp ứng.*
- **AVL-5 (web):** Máy chủ phải phục vụ đồng thời bốn luồng camera với ít nhất 10 khung hình/giây mỗi luồng. *Hiện trạng: đáp ứng khi đo trên cùng một máy (Bảng 3.7).*

### 3. Yêu cầu về tính tin cậy và phục hồi (REL)

- **REL-1:** Hệ thống phải tiếp tục hoạt động khi thiếu mô hình tự huấn luyện, thiếu mô hình nhận diện khuôn mặt, thiếu bộ đọc giọng nói hoặc thiếu API MediaPipe mới. *Hiện trạng: đáp ứng thông qua các chế độ dự phòng.*
- **REL-2:** Phiên giám sát phải được đóng khi ứng dụng kết thúc, kể cả khi bị đóng bất thường. *Hiện trạng: đáp ứng trong phiên bản hiện tại (thoát vòng lặp khi đóng cửa sổ hình ảnh, xử lý sự kiện đóng cửa sổ dòng lệnh, `atexit`).*
- **REL-3:** Khi hiệu chỉnh hoặc đăng ký thất bại, hệ thống phải báo lỗi rõ ràng và không lưu dữ liệu không hợp lệ. *Hiện trạng: đáp ứng.*
- **REL-4:** Nâng cấp phần mềm không được làm mất dữ liệu đã thu. *Hiện trạng: đáp ứng nhờ `_migrate()`.*
- **REL-5:** Khi mất khuôn mặt ngắn hạn (dưới 0,5 giây), hệ thống không được xóa lịch sử đang theo dõi. *Hiện trạng: đáp ứng.*
- **REL-6 (web):** Khi mất kết nối mạng, trình duyệt phải tự kết nối lại và máy chủ phải đóng phiên cũ. *Hiện trạng: phía máy chủ đáp ứng (TC-34); phía trình duyệt đã cài đặt, chưa kiểm thử.*
- **REL-7 (web):** Khi mất CSDL, cảnh báo phải tiếp tục hoạt động. *Hiện trạng: đáp ứng (TC-36); sự kiện phát sinh trong thời gian này không được lưu lại.*

### 4. Yêu cầu về khả năng sử dụng (USE)

- **USE-1:** Người dùng phải khởi động được giám sát bằng một thao tác. *Hiện trạng: đáp ứng (`run_app.bat`).*
- **USE-2:** Thông báo, cảnh báo trên giao diện và giọng nói phải bằng tiếng Việt. *Hiện trạng: đáp ứng một phần; thanh trạng thái, dải cảnh báo và giọng nói bằng tiếng Việt có dấu; một số chữ phụ và thông báo dòng lệnh là tiếng Việt không dấu.*
- **USE-3:** Giao diện phải thể hiện được hệ thống đang thấy gì (khuôn mặt, mắt mở/nhắm, trạng thái). *Hiện trạng: đáp ứng.*
- **USE-4:** Trạng thái hiển thị không được dao động liên tục. *Hiện trạng: đáp ứng nhờ bỏ phiếu và vùng trễ.*
- **USE-5 (web):** Giao diện phải dùng được trên nhiều kích thước màn hình. *Hiện trạng: đã cài đặt bố cục thích ứng; chưa kiểm thử trên điện thoại (TC-38).*

### 5. Yêu cầu về khả năng bảo trì và mở rộng (EXT)

- **EXT-1:** Logic đặc trưng và ra quyết định phải dùng chung cho mọi chương trình. *Hiện trạng: đáp ứng.*
- **EXT-2:** Tham số ngưỡng phải khai báo tập trung. *Hiện trạng: đáp ứng (`add_detector_args`).*
- **EXT-3:** Thay đổi công thức đặc trưng phải tự vô hiệu hóa mức nền cũ. *Hiện trạng: đáp ứng (`BASE_VER`).*
- **EXT-4:** Có thể thay mô hình mà không sửa ứng dụng. *Hiện trạng: đáp ứng (`load_model`).*

### 6. Yêu cầu về khả năng tương thích (COM)

- **COM-1:** Chạy trên Windows 64-bit với webcam thông thường. *Hiện trạng: đáp ứng; chưa hỗ trợ hệ điều hành khác do đường dẫn phông chữ và tệp `.bat`.*
- **COM-2:** Tương thích với cả MediaPipe Tasks API và FaceMesh thế hệ cũ. *Hiện trạng: đáp ứng; chế độ cũ không có blendshape.*
- **COM-3:** Tệp cấu hình thư viện phải khớp với môi trường thực tế. *Hiện trạng: chưa đáp ứng; `requirements.txt` ghi `numpy<2` trong khi môi trường dùng NumPy 2.5.4.*
- **COM-4 (web):** Chạy được trên trình duyệt hỗ trợ `getUserMedia`, WebSocket và Web Audio. *Hiện trạng: đã cài đặt; chưa kiểm thử trên nhiều trình duyệt (TC-37).*

### 7. Yêu cầu về quyền riêng tư và bảo vệ dữ liệu (PRI)

- **PRI-1:** Không lưu ảnh hoặc video từ webcam. *Hiện trạng: đáp ứng.*
- **PRI-2:** Chỉ lưu véc-tơ đặc trưng khuôn mặt và các chỉ số số học cần thiết. *Hiện trạng: đáp ứng.*
- **PRI-3:** Người dùng có thể xóa dữ liệu khuôn mặt của mình. *Hiện trạng: đáp ứng một phần; chạy lại đăng ký sẽ ghi đè mẫu cũ, xóa hoàn toàn cần thao tác trên CSDL.*
- **PRI-4 (web):** Máy chủ không được lưu khung hình nhận từ trình duyệt. *Hiện trạng: đáp ứng.*

### 8. Yêu cầu sử dụng tài nguyên (RES)

- **RES-1:** Chỉ theo dõi một khuôn mặt để giảm tải. *Hiện trạng: đáp ứng.*
- **RES-2:** Nhận diện lại danh tính thưa (khoảng 1 giây một lần). *Hiện trạng: đáp ứng.*
- **RES-3:** Ghi dữ liệu theo lô để giảm thao tác đĩa. *Hiện trạng: đáp ứng (lô 100 mẫu khi thu dữ liệu).*
- **RES-4:** Nạp dữ liệu song song có giới hạn số tiến trình. *Hiện trạng: đáp ứng (mặc định tối đa 8 tiến trình, bằng một nửa số luồng CPU).*
- **RES-5 (web):** Máy chủ phải giới hạn số luồng camera và kích thước ảnh. *Hiện trạng: đáp ứng (4 luồng; ảnh tối đa 2.000.000 byte, cạnh dài được thu về 960 điểm ảnh).*

## Phụ lục F - Chi tiết các kịch bản ca sử dụng

Đặc tả UC-01, UC-03 và UC-13 được trình bày tại Bảng 2.10, Bảng 2.9 và Bảng 2.11. Phụ lục này trình bày các ca sử dụng còn lại.

| Thuộc tính | Chi tiết |
|---|---|
| Mã, tên | UC-02. Hiệu chỉnh mắt |
| Tác nhân | Người dùng; Webcam |
| Mô tả | Đo mức nền cá nhân của EAR, góc gật đầu và hệ số nhắm mắt khi người dùng nhìn thẳng, mắt mở bình thường. |
| Tiền điều kiện | Được gọi từ UC-01, UC-03 (chưa có mức nền, mức nền lỗi thời, có `--recalibrate` hoặc nhấn `c`), UC-06 hoặc UC-09. |
| Hậu điều kiện | Hồ sơ người dùng có `base_ear`, `base_pitch`, `base_blink` và `base_ver = 3`. |
| Luồng chính | 1. Hệ thống hiển thị dải hướng dẫn "CALIBRATION" và thời gian còn lại.<br>2. Người dùng nhìn thẳng camera, mắt mở bình thường trong 8 giây.<br>3. Hệ thống trích đặc trưng thô của mỗi khung hình có khuôn mặt, hiển thị số khung hình hợp lệ.<br>4. Hết 8 giây, hệ thống chọn các khung hình nhìn thẳng ($\lvert yaw \rvert < 0{,}12$) nếu có từ 10 khung hình.<br>5. Hệ thống tính phân vị 80 của EAR, trung vị pitch, trung vị hệ số nhắm mắt (giới hạn trong [0; 0,6]).<br>6. Hệ thống lưu mức nền vào hồ sơ. |
| Luồng thay thế | 4a. Có ít hơn 10 khung hình nhìn thẳng: dùng toàn bộ khung hình thu được.<br>5a. Không có blendshape (chế độ dự phòng): mức nền hệ số nhắm mắt bằng 0. |
| Luồng ngoại lệ | E1. Ít hơn 10 khung hình có khuôn mặt: dừng với thông báo kiểm tra camera, ánh sáng. |

*Bảng F.1. Đặc tả UC-02: Hiệu chỉnh mắt*

| Thuộc tính | Chi tiết |
|---|---|
| Mã, tên | UC-04. Nhận diện người dùng |
| Tác nhân | Webcam (được bao hàm trong UC-03) |
| Mô tả | Xác định người dùng đang ngồi trước camera dựa trên véc-tơ khuôn mặt đã đăng ký. |
| Tiền điều kiện | Mô hình SFace tải được; bảng `faces` có ít nhất một người dùng; không có `--no-faceid`. |
| Hậu điều kiện | Ứng dụng giám sát dùng hồ sơ của người dùng nhận ra, hoặc hồ sơ `khach`. |
| Luồng chính | 1. Trong 3 giây đầu, với mỗi khung hình có khuôn mặt: trích véc-tơ, so khớp với danh sách đã đăng ký, cộng một phiếu cho tên có điểm cao nhất (hoặc "người lạ" nếu dưới 0,363).<br>2. Tên có ít nhất 60% số phiếu được chọn.<br>3. Trong khi giám sát, khoảng mỗi giây (khi $\lvert yaw \rvert < 0{,}2$) nhận diện lại; tên hiển thị là tên xuất hiện nhiều nhất trong 5 lần gần nhất. |
| Luồng thay thế | 2a. Không tên nào đạt 60%: dùng hồ sơ `khach`.<br>3a. Ba lần liên tiếp cùng nhận ra một người dùng khác đã có mức nền, và người dùng không chỉ định `--user`: chuyển hồ sơ (UC-03, luồng 6a). |
| Luồng ngoại lệ | E1. Không tải được mô hình SFace: in thông báo, giám sát vẫn chạy không có nhận diện. |

*Bảng F.2. Đặc tả UC-04: Nhận diện người dùng*

| Thuộc tính | Chi tiết |
|---|---|
| Mã, tên | UC-05. Nhận cảnh báo |
| Tác nhân | Người dùng (mở rộng UC-03 khi mức cảnh báo lớn hơn 0) |
| Mô tả | Phát cảnh báo qua hình ảnh, âm thanh, giọng nói và ghi nhận sự kiện. |
| Tiền điều kiện | Bộ quyết định trả về mức 1 hoặc 2 cùng loại cảnh báo (`drowsy`, `yawn`, `distracted`, `no_face`). |
| Hậu điều kiện | Người dùng nhận được cảnh báo; sự kiện được ghi vào bảng `events` khi mức tăng hoặc loại thay đổi. |
| Luồng chính | 1. Hệ thống vẽ viền màu và dải chữ cảnh báo tiếng Việt theo loại và mức.<br>2. Hệ thống phát tiếng bíp 700 Hz mỗi 2 giây (mức 1) hoặc 1400 Hz mỗi 0,7 giây (mức 2).<br>3. Nếu đã qua 4 giây từ lần đọc trước và bộ đọc đang rảnh, hệ thống đọc câu cảnh báo ở luồng nền.<br>4. Nếu mức tăng hoặc loại cảnh báo thay đổi, hệ thống ghi sự kiện. |
| Luồng thay thế | 4a. Sự kiện ngáp cách lần ghi trước dưới 5 giây: không ghi. |
| Luồng ngoại lệ | E1. Không khởi tạo được bộ đọc giọng nói: bỏ qua bước 3. |

*Bảng F.3. Đặc tả UC-05: Nhận cảnh báo*

| Thuộc tính | Chi tiết |
|---|---|
| Mã, tên | UC-06. Thu thập dữ liệu từ webcam |
| Tác nhân | Người vận hành; Webcam |
| Mô tả | Ghi mẫu đặc trưng có nhãn theo từng phiên để huấn luyện mô hình riêng. |
| Tiền điều kiện | Webcam hoạt động. |
| Hậu điều kiện | Các phiên `collect` và mẫu tương ứng được lưu trong CSDL. |
| Luồng chính | 1. Người vận hành chạy `collect_data.py --user <tên>`; hệ thống hiệu chỉnh nếu cần (UC-02).<br>2. Người vận hành chọn nhãn bằng phím `0`, `1`, `2`.<br>3. Nhấn `SPACE`: hệ thống tạo phiên mới và bắt đầu ghi mỗi khung hình có khuôn mặt thành một mẫu.<br>4. Hệ thống hiển thị trạng thái ghi, nhãn, số mẫu theo nhãn, hệ số nhắm mắt và yaw; ghi theo lô 100 mẫu.<br>5. Nhấn `SPACE`: ghi phần còn lại, đóng phiên.<br>6. Nhấn `q`: thoát, in tổng số mẫu. |
| Luồng thay thế | 2a. Nhấn `c`: hiệu chỉnh lại.<br>6a. Thoát khi đang ghi: ghi phần còn lại và đóng phiên. |
| Luồng ngoại lệ | E1. Không thấy khuôn mặt: không ghi mẫu, hiển thị "NO FACE". |

*Bảng F.4. Đặc tả UC-06: Thu thập dữ liệu từ webcam*

| Thuộc tính | Chi tiết |
|---|---|
| Mã, tên | UC-07. Nạp bộ dữ liệu công khai |
| Tác nhân | Người vận hành |
| Mô tả | Nạp YawDD hoặc NTHU-DDD từ ổ đĩa vào CSDL dưới dạng mẫu có nhãn. |
| Tiền điều kiện | Bộ dữ liệu đã được tải và giải nén trên máy. |
| Hậu điều kiện | Các phiên `yawdd:...`, `nthu_img:...` hoặc `nthu_vid:...` cùng mẫu được lưu. |
| Luồng chính | Theo Quy trình QT5 (Bảng D.2) đối với YawDD và QT6 (Bảng D.3) đối với NTHU-DDD. |
| Luồng thay thế | Chạy thử `--dry-run` để kiểm tra trước; dùng `--map` khi không đoán được nhãn; dùng `--rebuild` để nạp lại YawDD từ đầu. |
| Luồng ngoại lệ | E1. Không tìm thấy video hoặc ảnh trong thư mục: thông báo kiểm tra đường dẫn.<br>E2. Video có quá ít khung hình thấy mặt, ảnh không đọc được: bỏ qua và báo số lượng bị bỏ qua. |

*Bảng F.5. Đặc tả UC-07: Nạp bộ dữ liệu công khai*

| Thuộc tính | Chi tiết |
|---|---|
| Mã, tên | UC-08. Huấn luyện mô hình |
| Tác nhân | Người vận hành |
| Mô tả | Huấn luyện mô hình khung hình và mô hình cửa sổ từ toàn bộ mẫu trong CSDL. |
| Tiền điều kiện | CSDL có mẫu hợp lệ (có hệ số nhắm mắt) với ít nhất 2 nhãn. |
| Hậu điều kiện | Tệp `model_frame.joblib`, `model_window.joblib`, `dataset_frames.csv`, `dataset_windows.csv` được ghi mới. |
| Luồng chính | Theo Quy trình 3, bước B6 đến B10 (Bảng 2.5) và biểu đồ tuần tự Hình 2.9. |
| Luồng thay thế | Có dưới 3 phiên: bỏ qua đánh giá tách riêng, vẫn huấn luyện; không có phiên liên tục đủ 45 khung hình: chỉ huấn luyện mô hình khung hình. |
| Luồng ngoại lệ | E1. Không có mẫu mới: dừng với thông báo thu dữ liệu trước.<br>E2. Mẫu nhãn buồn ngủ có mắt mở gần bằng mẫu tỉnh táo: in cảnh báo nghi ngờ gán nhãn sai. |

*Bảng F.6. Đặc tả UC-08: Huấn luyện mô hình*

| Thuộc tính | Chi tiết |
|---|---|
| Mã, tên | UC-09. Kiểm thử tự động theo kịch bản |
| Tác nhân | Người vận hành; Webcam |
| Mô tả | Chạy bộ 11 kịch bản, chấm điểm tự động và sinh báo cáo. |
| Tiền điều kiện | Webcam hoạt động; hồ sơ kiểm thử đã có mức nền (hoặc sẽ hiệu chỉnh). |
| Hậu điều kiện | Thư mục `eval_results/<thời gian>_<điều kiện>/` chứa `frames.csv` và `report.md`. |
| Luồng chính | Theo Quy trình QT7 (Bảng D.4). |
| Luồng thay thế | `--only TC03,TC05`: chỉ chạy các kịch bản chỉ định; `--expect-name none`: kiểm tra trường hợp người lạ; truyền tham số ngưỡng để thử cấu hình khác. |
| Luồng ngoại lệ | E1. Không có kịch bản nào được ghi đủ (dừng sớm): thông báo không có dữ liệu, không sinh báo cáo. |

*Bảng F.7. Đặc tả UC-09: Kiểm thử tự động theo kịch bản*

| Thuộc tính | Chi tiết |
|---|---|
| Mã, tên | UC-10. Tổng hợp báo cáo kiểm thử |
| Tác nhân | Người vận hành |
| Mô tả | Gộp mọi lần kiểm thử để đánh giá tổng thể nhiều điều kiện. |
| Tiền điều kiện | Có ít nhất một thư mục kết quả chứa `frames.csv`. |
| Hậu điều kiện | `eval_results/_TONG_HOP/report.md` được ghi mới. |
| Luồng chính | 1. Người vận hành chạy `evaluate.py --summary`.<br>2. Hệ thống đọc mọi tệp `frames.csv`, đánh số lần chạy.<br>3. Hệ thống tính lại các chỉ số trên toàn bộ dữ liệu, liệt kê các điều kiện đã kiểm thử và ghi báo cáo. |
| Luồng ngoại lệ | E1. Chưa có lần kiểm thử nào: thông báo chạy kiểm thử trước. |

*Bảng F.8. Đặc tả UC-10: Tổng hợp báo cáo kiểm thử*

| Ca sử dụng (web) | Luồng chính | Ngoại lệ và kết quả |
|---|---|---|
| UC-11. Đăng ký tài khoản | Nhập tên, email, mật khẩu hai lần; máy chủ kiểm tra, băm mật khẩu, tạo tài khoản `driver` và cấp JWT | Trùng email hoặc tên: mã 409. Dữ liệu không hợp lệ: mã 422 |
| UC-12. Đăng nhập | Nhập email, mật khẩu; máy chủ cấp JWT; trình duyệt lưu token và chuyển đến trang giám sát | Sai thông tin: mã 401 với thông báo chung. Token hết hạn: tự đăng xuất |
| UC-14. Đăng ký khuôn mặt và hiệu chỉnh trên web | Quản trị viên chọn người dùng (tùy chọn); chụp 10 giây theo 5 hướng; máy chủ lưu véc-tơ; chụp 8 giây; máy chủ lưu mức nền. Có thể chỉ hiệu chỉnh | Dưới 8 mẫu hoặc dưới 10 ảnh có mặt khi hiệu chỉnh: mã 422, không lưu. Khuôn mặt giống người khác: vẫn lưu, kèm cảnh báo |
| UC-15. Xem thống kê và biểu đồ | Chọn khoảng thời gian; quản trị viên chọn người dùng; trang hiển thị bốn chỉ số và bốn biểu đồ | Chưa có dữ liệu: hiển thị "—" hoặc "Chưa có cảnh báo nào" |
| UC-16. Xem lịch sử phiên | Duyệt danh sách phiên theo trang; chọn một phiên để xem tóm tắt, biểu đồ theo phút và danh sách cảnh báo; lọc theo loại | Truy cập phiên của người khác: mã 404 |

*Bảng F.9. Đặc tả tóm tắt các ca sử dụng của phiên bản web*

## Phụ lục G - Biểu đồ hoạt động bổ sung

Các biểu đồ dưới đây được chia thành hai cột để vừa khổ trang; các vòng tròn ghi chữ là điểm nối theo ký hiệu lưu đồ, cùng chữ nghĩa là cùng một điểm.

```mermaid
flowchart LR
    subgraph P1["Chuẩn bị dữ liệu và mô hình khung hình"]
        direction TB
        A([Người vận hành chạy train.py]) --> B[Đọc mẫu từ CSDL, kết nối<br/>với phiên và người dùng]
        B --> C[Loại mẫu cũ thiếu hệ số nhắm mắt]
        C --> D{Còn mẫu?}
        D -- Không --> X([Báo chưa có dữ liệu, dừng])
        D -- Có --> E[Xuất dataset_frames.csv; thống kê theo nhãn;<br/>cảnh báo nếu nhãn bất thường]
        E --> F{Có từ 2 nhãn?}
        F -- Có --> G[Mô hình khung hình: đánh giá trên 20% phiên<br/>tách riêng nếu có từ 3 phiên; huấn luyện<br/>toàn bộ; lưu model_frame.joblib]
        F -- Không --> KA1((A))
        G --> KA1
    end
    subgraph P2["Mô hình cửa sổ"]
        direction TB
        KA2((A)) --> H[Tạo cửa sổ 45 khung hình, bước 5, từ phiên liên tục;<br/>giữ cửa sổ có một nhãn chiếm từ 80%]
        H --> I{Có cửa sổ và<br/>từ 2 nhãn?}
        I -- Không --> Y([Bỏ qua mô hình cửa sổ])
        I -- Có --> J[Xuất dataset_windows.csv; trọng số cân bằng;<br/>nhân đôi mẫu tỉnh táo nhưng quay mặt]
        J --> K{Có từ 3 phiên?}
        K -- Có --> L[Đánh giá trên 25% phiên tách riêng:<br/>báo cáo phân loại, ma trận nhầm lẫn]
        K -- Không --> M
        L --> M[Huấn luyện toàn bộ; in 5 đặc trưng<br/>quan trọng nhất; lưu model_window.joblib]
        M --> Z([Kết thúc])
    end
    P1 ~~~ P2
```

*Hình G.1. Biểu đồ hoạt động huấn luyện mô hình*

```mermaid
flowchart LR
    subgraph P1["Điều phối các kịch bản"]
        direction TB
        A([Người vận hành chạy evaluate.py]) --> B[Nạp mô hình, mức nền của hồ sơ,<br/>danh sách khuôn mặt đã đăng ký]
        B --> C{Còn kịch bản<br/>chưa chạy?}
        KB1((B)) --> C
        C -- Có --> KA1((A))
        C -- Không --> R[Lưu frames.csv; sinh report.md]
        KC1((C)) --> R
        R --> Z([Kết thúc])
    end
    subgraph P2["Thực hiện một kịch bản"]
        direction TB
        KA2((A)) --> D[Đặt lại Detector; hiển thị<br/>3 giây chuẩn bị]
        D --> E[Ghi khung hình: trạng thái kỳ vọng, dự đoán,<br/>mức cảnh báo, cờ chấm điểm;<br/>nhận diện người dùng khoảng mỗi giây]
        E --> F{Phím được nhấn?}
        F -- r --> D
        F -- s --> KB2((B))
        F -- q --> KC2((C))
        F -- Không --> G{Đủ thời lượng<br/>kịch bản?}
        G -- Chưa --> E
        G -- Rồi --> H[Lưu dữ liệu kịch bản;<br/>in độ chính xác khung hình]
        H --> KB2
    end
    P1 ~~~ P2
```

*Hình G.2. Biểu đồ hoạt động kiểm thử tự động theo kịch bản*

```mermaid
flowchart LR
    subgraph P1["Trình duyệt: mở phiên và gửi ảnh"]
        direction TB
        A([Bấm Bắt đầu giám sát]) --> B[Mở khóa âm thanh, xin quyền camera]
        B --> C{Mở được camera?}
        C -- Không --> X([Hiển thị hướng dẫn])
        C -- Có --> D[Mở WebSocket kèm token]
        D --> E{Máy chủ chấp nhận?}
        E -- "1008" --> X2([Đăng xuất, về trang đăng nhập])
        E -- "1013 hoặc mất mạng" --> F[Chờ 1 đến 10 s,<br/>thử lại tối đa 8 lần] --> D
        E -- Có --> G[Chụp và gửi khung hình khi đã có kết quả<br/>của khung hình trước hoặc quá 1 s]
        KB1((B)) --> G
        G --> KA1((A))
    end
    subgraph P2["Máy chủ phân tích, trình duyệt cảnh báo"]
        direction TB
        KA2((A)) --> H[Giữ khung hình mới nhất, giải mã]
        H --> I{Đang hiệu chỉnh?}
        I -- Có --> J[Gom đặc trưng; đủ 8 s và từ 10 khung hình<br/>thì lưu mức nền, chuyển sang giám sát]
        I -- Không --> K[Chuẩn hóa, Detector, đối chiếu khuôn mặt;<br/>đưa sự kiện mới vào hàng đợi ghi CSDL]
        J --> L[Trả JSON; trình duyệt vẽ lớp phủ,<br/>phát bíp và giọng nói nếu mức lớn hơn 0]
        K --> L
        L --> M{Bấm dừng hoặc<br/>ngắt kết nối?}
        M -- Không --> KB2((B))
        M -- Có --> Z([Lưu thống kê, đóng phiên])
    end
    P1 ~~~ P2
```

*Hình G.3. Biểu đồ hoạt động giám sát trên trình duyệt*

## Phụ lục H - Biểu đồ tuần tự bổ sung

```mermaid
sequenceDiagram
    actor ND as Người dùng
    participant ENR as enroll.py
    participant CAM as Webcam
    participant FT as FaceTracker
    participant FID as FaceID
    participant FE as features
    participant DB as db / monitor.db

    ND->>ENR: python enroll.py --user tên
    ENR->>FID: FaceID() (tải SFace nếu chưa có)
    ENR->>DB: connect(), get_user(tên), load_gallery()
    loop Trong 10 giây
        ENR->>CAM: read()
        CAM-->>ENR: frame
        ENR->>FT: landmarks(frame)
        FT-->>ENR: pts
        opt Thấy mặt và đã qua 0,3 s
            ENR->>FID: embed(frame, pts)
            FID-->>ENR: véc-tơ 128 chiều
        end
        ENR-->>ND: hướng xoay đầu, số mẫu đã lấy
    end
    alt Ít hơn 8 mẫu
        ENR-->>ND: báo lỗi, dừng
    else Đủ mẫu
        ENR->>FID: identify(véc-tơ trung bình, người dùng khác)
        FID-->>ENR: tên trùng hoặc None, điểm
        ENR->>DB: add_faces(user_id, các véc-tơ, replace)
        ENR->>FE: run_calibration(cap, tracker)
        FE-->>ENR: mức nền ear, pitch, blink
        ENR->>DB: save_baseline(user_id, mức nền)
        ENR-->>ND: thông báo hoàn tất
    end
```

*Hình H.1. Biểu đồ tuần tự đăng ký khuôn mặt và hiệu chỉnh*

```mermaid
sequenceDiagram
    actor NVH as Người vận hành
    participant IY as ingest_yawdd.py
    participant W as Tiến trình xử lý (song song)
    participant FE as features
    participant DB as db / monitor.db

    NVH->>IY: python ingest_yawdd.py --root thư mục
    IY->>IY: Tìm video, phân tích tập con, mã người, hành vi
    IY->>DB: Đọc các phiên YawDD đã có
    IY->>IY: Lọc video chưa nạp
    par Mỗi video trong một tiến trình
        IY->>W: xử lý video
        W->>FE: raw_features cho từng khung hình có mặt
        W->>FE: calibrate_from(khung hình bình thường), normalize
        W->>W: Tìm đoạn ngáp, đoạn bình thường theo ngưỡng
        W-->>IY: danh sách đoạn kèm nhãn
    end
    loop Mỗi đoạn
        IY->>DB: new_session(kind), add_samples, end_session
    end
    IY-->>NVH: Thống kê số khung hình tỉnh táo và ngáp đã thêm
```

*Hình H.2. Biểu đồ tuần tự nạp bộ dữ liệu YawDD*

```mermaid
sequenceDiagram
    actor NVH as Người vận hành
    participant EV as evaluate.py
    participant CAM as Webcam
    participant FT as FaceTracker
    participant DET as Detector
    participant FID as FaceID
    participant FS as Hệ thống tệp

    NVH->>EV: python evaluate.py --user hồ sơ --condition điều kiện
    loop Mỗi kịch bản
        EV->>DET: reset()
        loop Đến khi đủ thời lượng
            EV->>CAM: read()
            EV->>FT: landmarks(frame)
            EV->>DET: update(n, now) hoặc no_face(now)
            DET-->>EV: trạng thái, mức cảnh báo
            opt Mỗi 1 s, nhìn gần thẳng
                EV->>FID: embed, identify
                FID-->>EV: đúng hoặc sai so với kỳ vọng
            end
            EV-->>NVH: kỳ vọng, nhận được, đúng hoặc sai
        end
    end
    EV->>FS: Ghi frames.csv
    EV->>EV: Tính chỉ số theo kịch bản, theo trạng thái, ma trận nhầm lẫn
    EV->>FS: Ghi report.md
    EV-->>NVH: In bảng tổng kết
```

*Hình H.3. Biểu đồ tuần tự kiểm thử tự động theo kịch bản*

```mermaid
sequenceDiagram
    actor ND as Người dùng
    participant FE as Trình duyệt (React)
    participant API as api/auth.py, api/stats.py
    participant SEC as security.py
    participant DB as PostgreSQL

    ND->>FE: Nhập email, mật khẩu
    FE->>API: POST /api/auth/login
    API->>DB: SELECT users theo email
    API->>SEC: verify_password()
    alt Sai email hoặc mật khẩu
        API-->>FE: 401, thông báo chung
    else Đúng
        API->>SEC: create_access_token(user)
        API-->>FE: access_token, user
        FE->>FE: Lưu token, chuyển trang
        ND->>FE: Mở trang thống kê
        FE->>API: GET /api/stats/summary (Bearer token)
        API->>SEC: get_current_user, scope_user_id
        alt driver yêu cầu user_id của người khác
            API-->>FE: 403
        else Được phép
            API->>DB: Truy vấn sessions, events theo phạm vi
            API-->>FE: Chỉ số và dữ liệu biểu đồ
        end
    end
```

*Hình H.4. Biểu đồ tuần tự đăng nhập và truy vấn thống kê có phân quyền*

## Phụ lục I - Chi tiết các bảng dữ liệu vật lý và giao diện lập trình

| STT | Thuộc tính | Kiểu dữ liệu | Ràng buộc | Mô tả |
|---|---|---|---|---|
| 1 | id | INTEGER | PRIMARY KEY | Định danh sự kiện |
| 2 | session_id | INTEGER | NOT NULL, FK → sessions.id | Phiên giám sát phát sinh sự kiện |
| 3 | t | REAL | | Thời điểm ghi sự kiện |
| 4 | type | TEXT | | Loại cảnh báo: `drowsy`, `yawn`, `distracted`, `no_face` |
| 5 | level | INTEGER | | Mức cảnh báo: 1 nhắc nhở, 2 báo động |
| 6 | score | REAL | | Độ tin cậy hiển thị tại thời điểm cảnh báo |

*Bảng I.1. Cấu trúc bảng events của phiên bản desktop*

| Tệp | Khóa trong từ điển | Nội dung |
|---|---|---|
| `model_frame.joblib` | `mode` | Chuỗi `"frame"` |
| | `model` | Đối tượng `ExtraTreesClassifier` (300 cây), đầu vào 7 đặc trưng |
| | `features` | Danh sách tên 7 đặc trưng khung hình |
| `model_window.joblib` | `mode` | Chuỗi `"window"` |
| | `model` | Đối tượng `ExtraTreesClassifier` (400 cây), đầu vào 18 đặc trưng |
| | `win` | Số khung hình mỗi cửa sổ (45) |

*Bảng I.2. Cấu trúc tệp mô hình đã huấn luyện*

| STT | Cột | Mô tả |
|---|---|---|
| 1 | session_id | Định danh phiên chứa mẫu |
| 2 | kind | Loại và nguồn gốc phiên |
| 3 | user_name | Tên người dùng (hoặc người dùng đại diện bộ dữ liệu) |
| 4 | t | Thời điểm khung hình |
| 5–11 | ear_n, mar, dpitch, roll, yaw, blink, jaw | Bảy đặc trưng đã chuẩn hóa |
| 12 | label | Nhãn: 0 tỉnh táo, 1 buồn ngủ, 2 ngáp |

*Bảng I.3. Cấu trúc tệp dataset_frames.csv (xuất bởi train.py)*

| STT | Cột | Mô tả |
|---|---|---|
| 1–18 | ear_mean, ear_min, ear_std, closed_frac, mar_mean, mar_max, yawn_frac, pitch_mean, pitch_min, roll_abs, yaw_abs_mean, yaw_abs_max, away_frac, blink_mean, blink_max, blink_closed_frac, jaw_max, jaw_frac | Mười tám đặc trưng cửa sổ (Bảng 1.3) |
| 19 | label | Nhãn chiếm từ 80% trong cửa sổ |
| 20 | session_id | Phiên chứa cửa sổ, dùng để tách tập kiểm tra theo phiên |

*Bảng I.4. Cấu trúc tệp dataset_windows.csv (xuất bởi train.py)*

| STT | Cột | Mô tả |
|---|---|---|
| 1 | run | Số thứ tự lần chạy (khi tổng hợp) |
| 2 | condition | Nhãn điều kiện kiểm thử, ví dụ `binh_thuong`, `deo_kinh` |
| 3 | scenario | Mã kịch bản `TC01` đến `TC11` |
| 4 | t | Số giây kể từ khi bắt đầu ghi kịch bản |
| 5 | expect | Trạng thái kỳ vọng: -1 không thấy mặt, 0 tỉnh táo, 1 buồn ngủ, 2 ngáp, 3 nhìn chỗ khác |
| 6 | pred | Trạng thái hiển thị (đã làm mượt) |
| 7 | raw_pred | Trạng thái thô trước khi làm mượt |
| 8 | level | Mức cảnh báo 0, 1, 2 |
| 9 | etype | Loại cảnh báo khi mức lớn hơn 0 |
| 10 | scored | 1 nếu khung hình nằm sau thời gian chuyển trạng thái và được chấm điểm |
| 11 | id_expect | Tên người dùng kỳ vọng khi kiểm tra nhận diện |
| 12 | id_ok | 1 nếu nhận diện đúng, 0 nếu sai, rỗng nếu không nhận diện ở khung hình đó |

*Bảng I.5. Cấu trúc tệp frames.csv (xuất bởi evaluate.py)*

| Bảng | Cột: kiểu dữ liệu, ràng buộc |
|---|---|
| `users` | `id` INTEGER, PK; `name` VARCHAR(100), UNIQUE, NOT NULL; `email` VARCHAR(255), UNIQUE, NOT NULL; `password_hash` VARCHAR(255), NOT NULL; `role` VARCHAR(20), NOT NULL, mặc định `driver`, CHECK (`driver`, `admin`); `base_ear`, `base_pitch` FLOAT; `base_blink` FLOAT, mặc định 0; `base_ver` INTEGER, NOT NULL, mặc định 0; `created_at` TIMESTAMPTZ, NOT NULL |
| `sessions` | `id` INTEGER, PK; `user_id` INTEGER, NOT NULL, FK → `users.id`, chỉ mục; `kind` VARCHAR(100), NOT NULL; `started_at` TIMESTAMPTZ, NOT NULL, chỉ mục; `ended_at` TIMESTAMPTZ; `stats` JSONB |
| `events` | `id` INTEGER, PK; `session_id` INTEGER, NOT NULL, FK → `sessions.id`, chỉ mục; `timestamp` TIMESTAMPTZ, NOT NULL, chỉ mục; `type` VARCHAR(20), NOT NULL; `level` INTEGER, NOT NULL; `score` FLOAT |
| `faces` | `id` INTEGER, PK; `user_id` INTEGER, NOT NULL, FK → `users.id`, chỉ mục; `embedding` BYTEA, NOT NULL; `created_at` TIMESTAMPTZ, NOT NULL |
| `samples` | `id` INTEGER, PK; `session_id` INTEGER, NOT NULL, FK → `sessions.id`, chỉ mục; `timestamp` TIMESTAMPTZ, NOT NULL; `ear_n`, `mar`, `dpitch`, `roll`, `blink`, `jaw` FLOAT; `yaw` FLOAT, mặc định 0; `label` INTEGER, NOT NULL |

*Bảng I.6. Cấu trúc các bảng PostgreSQL của phiên bản web*

| Phương thức | Đường dẫn | Chức năng |
|---|---|---|
| POST | `/api/auth/register` | Đăng ký tài khoản, trả JWT |
| POST | `/api/auth/login`, `/api/auth/token` | Đăng nhập bằng JSON, hoặc bằng biểu mẫu OAuth2 dùng cho Swagger |
| GET | `/api/auth/me` | Thông tin tài khoản hiện tại |
| GET | `/api/users` | Danh sách người dùng theo quyền |
| POST | `/api/users/{name}/enroll`, `/api/users/{name}/calibrate` | Đăng ký khuôn mặt; hiệu chỉnh từ loạt ảnh |
| POST | `/api/sessions/start`, `/api/sessions/{session_id}/end` | Mở, đóng phiên bằng REST |
| GET | `/api/sessions`, `/api/sessions/{session_id}` | Danh sách phiên có phân trang; chi tiết phiên |
| GET | `/api/events` | Sự kiện, lọc theo phiên, người dùng, loại, mức, thời gian |
| GET | `/api/stats/summary`, `/api/stats/timeline` | Chỉ số tổng hợp; dữ liệu biểu đồ theo phút, giờ, ngày |
| GET | `/api/system`, `/health` | Thông tin mô hình và ngưỡng; trạng thái máy chủ (công khai) |
| WS | `/ws/monitor?token=<JWT>[&session_id=<id>]` | Giám sát thời gian thực |

*Bảng I.7. Danh sách REST API và WebSocket*

| Hướng | Tin nhắn | Nội dung |
|---|---|---|
| Trình duyệt → máy chủ | Nhị phân | Một ảnh JPEG |
| Trình duyệt → máy chủ | `calibrate`, `stop`, `ping` | Hiệu chỉnh lại, dừng phiên, kiểm tra kết nối |
| Máy chủ → trình duyệt | `hello` | Mã phiên, tài khoản, giai đoạn, mô hình đang dùng |
| Máy chủ → trình duyệt | `calibration` | Tiến độ, số khung hình hợp lệ, mức nền khi hoàn tất |
| Máy chủ → trình duyệt | `result` | Trạng thái, mức và loại cảnh báo, độ tin cậy, chỉ số, tọa độ, danh tính, FPS, sự kiện mới |
| Máy chủ → trình duyệt | `warning`, `error`, `ended`, `pong` | Cảnh báo, lỗi kèm mã, tóm tắt phiên, phản hồi kiểm tra |

*Bảng I.8. Các loại tin nhắn WebSocket*

## Phụ lục K - Chi tiết các kịch bản kiểm thử chức năng

Bộ kiểm thử gồm 38 kịch bản, thực hiện trên máy tại Bảng 3.1. Nhóm A và B (22 kịch bản) dùng dữ liệu thời gian thực từ webcam với hồ sơ `le_anh_tu`. Nhóm A (TC-01 đến TC-11) được chấm điểm tự động bởi `evaluate.py`; tiêu chí Đạt là độ chính xác theo khung hình từ 80% trở lên và cảnh báo đúng yêu cầu. Nhóm B (TC-12 đến TC-22) được thực hiện bằng một script trợ lý tự chạy lệnh và tự kiểm tra CSDL trước và sau mỗi kịch bản, ngày 10/12/2026. Nhóm C (TC-23 đến TC-38) kiểm tra phiên bản web, thực hiện ngày 12/12/2026 với điều kiện nêu tại mục 3.3.1.

| Mã | Kịch bản | Thời lượng / thời gian chuyển | Trạng thái kỳ vọng | Yêu cầu cảnh báo | Độ chính xác khung hình (DK1) | Báo nhầm buồn ngủ (DK1) | Kết quả DK1 | Số điều kiện Đạt (DK1–DK5) |
|---|---|---|---|---|---|---|---|---|
| TC-01 | Nhìn thẳng, mắt mở bình thường | 20 s / 1,0 s | Tỉnh táo | Không báo buồn ngủ | 100,0% | 0 | Đạt | 5/5 |
| TC-02 | Chớp mắt bình thường, liên tục | 15 s / 1,0 s | Tỉnh táo | Không báo buồn ngủ | 64,6% | 4 | Không đạt | 0/5 |
| TC-03 | Nhắm mắt hoàn toàn và giữ nguyên | 6 s / 1,5 s | Buồn ngủ | Phải báo buồn ngủ | 100,0% | — | Đạt | 5/5 |
| TC-04 | Lim dim (mắt hé rất nhỏ) | 8 s / 2,0 s | Buồn ngủ | Phải báo buồn ngủ | 100,0% | — | Đạt | 5/5 |
| TC-05 | Quay đầu sang trái, mắt mở | 8 s / 1,5 s | Nhìn chỗ khác | Không báo buồn ngủ | 100,0% | 1 | Không đạt | 2/5 |
| TC-06 | Quay đầu sang phải, mắt mở | 8 s / 1,5 s | Nhìn chỗ khác | Không báo buồn ngủ | 63,5% | 0 | Không đạt | 3/5 |
| TC-07 | Cúi nhìn xuống, mắt mở | 8 s / 1,5 s | Tỉnh táo | Không báo buồn ngủ | 64,0% | 1 | Không đạt | 1/5 |
| TC-08 | Ngáp (há miệng to 3–4 giây) | 6 s / 1,5 s | Ngáp | Không báo buồn ngủ | 100,0% | 1 | Không đạt | 4/5 |
| TC-09 | Nói chuyện, cười tự nhiên | 10 s / 1,0 s | Tỉnh táo | Không báo buồn ngủ | 96,6% | 0 | Đạt | 1/5 |
| TC-10 | Gật gù kèm nhắm mắt | 6 s / 2,0 s | Buồn ngủ | Phải báo buồn ngủ | 100,0% | — | Đạt | 5/5 |
| TC-11 | Rời khỏi khung hình | 6 s / 2,5 s | Không thấy mặt | Phải báo không thấy mặt | 100,0% | — | Đạt | 4/5 |
| **Tổng** | | | | | **88,4%** | **7** | **6/11** | **35/55** |

*Bảng K.1. Kịch bản kiểm thử nhóm A (tự động) và kết quả*

*Ghi chú:* độ trễ cảnh báo đo được ở TC-03, TC-04, TC-10, TC-11 (0,02–0,40 giây) không được sử dụng vì người kiểm thử đã thực hiện hành động trong thời gian chuẩn bị (xem mục 3.3.2b).

| Mã | Chức năng | Các bước thực hiện | Kết quả kỳ vọng | Kết quả thực tế | Trạng thái |
|---|---|---|---|---|---|
| TC-12 | Đăng ký khuôn mặt thành công (FR-01, FR-07) | Chạy `enroll.py --user tv_test`, xoay đầu theo hướng dẫn 10 s, hiệu chỉnh 8 s | Lưu từ 8 véc-tơ trở lên; hồ sơ có mức nền với `base_ver = 3` | Lưu 30 véc-tơ; `base_ver = 3`; chương trình kết thúc bình thường | Đạt |
| TC-13 | Đăng ký thất bại khi không thấy mặt (FR-01) | Che camera suốt 10 s khi đăng ký | Dừng với thông báo không đủ 8 mẫu; không lưu véc-tơ | Thông báo "Chi lay duoc 0 mau - can it nhat 8"; không lưu véc-tơ nào | Đạt |
| TC-14 | Cảnh báo khuôn mặt trùng (FR-03) | Người đã đăng ký đăng ký lại với tên `tu_ban_sao` | In cảnh báo trùng kèm tên và điểm tương đồng | Cảnh báo trùng với hồ sơ `tv_test`, điểm tương đồng 0,95; việc đăng ký vẫn tiếp tục theo thiết kế | Đạt |
| TC-15 | Nhận diện đúng khi khởi động (FR-04) | Người dùng `le_anh_tu` khởi động `app.py` | Nhận đúng tên | Nhận đúng `le_anh_tu` (sau khi loại các hồ sơ trùng mặt; lần chạy trước đó không nhận ra do ba hồ sơ cùng một người cạnh tranh) | Đạt |
| TC-16 | Người lạ dùng hồ sơ mặc định (FR-04) | Người chưa đăng ký khởi động `app.py` | Không nhận ra, dùng hồ sơ `khach` | Thông báo không nhận ra, dùng hồ sơ `khach` | Đạt |
| TC-17 | Tự chuyển hồ sơ khi đổi người (FR-06, FR-23) | Đổi người đã đăng ký khi đang giám sát | Chuyển hồ sơ sau khoảng 3 s, đọc lời chào, có phiên mới, phiên cũ được đóng | Chưa thực hiện (cần hai người dùng đã đăng ký) | Chưa thực hiện |
| TC-18 | Hiệu chỉnh lại bằng phím `c` (FR-08) | Nhấn `c` khi đang giám sát | Hiệu chỉnh 8 s; mức nền trong CSDL thay đổi | Mức nền `le_anh_tu` thay đổi: EAR 0,3100 → 0,3409; pitch 0,2928 → 0,3110; hệ số nhắm mắt 0,0391 → 0,0294 | Đạt |
| TC-19 | Ghi sự kiện cảnh báo (FR-24) | Lần lượt nhắm mắt, quay mặt, ngáp, rời khung hình | Bảng `events` có `drowsy` mức 1 và 2, `distracted`, `yawn`, `no_face` | Cả năm loại sự kiện đều được ghi vào CSDL và các phiên đều được đóng, nhưng nằm ở các lần chạy khác nhau: một phiên có `yawn`, `distracted`; phiên kế tiếp có `drowsy` mức 1 và 2, `yawn`; `no_face` được ghi ở một lần chạy ứng dụng khác trước đó (10:02 cùng ngày). Chưa có một phiên chứa đủ cả năm loại | Đạt (theo đánh giá của người kiểm thử) |
| TC-20 | Chế độ chỉ dùng luật (FR-11) | Chạy `app.py --model-window "" --model-frame ""`, nhắm mắt | Thông báo chế độ luật; vẫn cảnh báo buồn ngủ | Có thông báo chế độ chỉ dùng MediaPipe; ghi được 2 sự kiện buồn ngủ | Đạt |
| TC-21 | Hiệu năng khi giám sát (AVL, RES) | Giám sát 2 phút, đo tài nguyên mỗi giây | Không đứng hình; ghi CPU, RAM | 91 mẫu đo; CPU trung bình 3,0%, cao nhất 4,3% tổng 32 luồng; RAM trung bình 465 MB, cao nhất 469 MB; người kiểm thử đánh giá chạy mượt | Đạt |
| TC-22 | Đóng phiên khi thoát bất thường (FR-23, REL-2) | (a) Đóng cửa sổ dòng lệnh; (b) đóng cửa sổ hình ảnh | Phiên có thời điểm kết thúc trong cả hai trường hợp | (a) Phiên được đóng; (b) phiên được đóng, ứng dụng thoát bình thường | Đạt |

*Bảng K.2. Kịch bản kiểm thử nhóm B (thủ công)*

| Điều kiện | Mã | Số kịch bản Đạt / 11 | Độ chính xác khung hình | Báo nhầm buồn ngủ | Nhận diện đúng người dùng | FPS đo được | Ghi chú |
|---|---|---|---|---|---|---|---|
| Ánh sáng bình thường | DK1 | 6 | 88,4% | 7 | 100% | 23,5 | Chạy lại sau khi loại hồ sơ trùng |
| Ánh sáng bình thường (lần đầu) | DK1 cũ | 7 | 91,6% | 6 | 91,6% | 28,2 | CSDL còn hồ sơ trùng; không dùng trong tổng hợp |
| Đeo kính | DK2 | 7 | 86,2% | 4 | 88,4% | 28,7 | Nhận diện đo khi còn hồ sơ trùng |
| Thiếu sáng | DK3 | 9 | 95,7% | 4 | 81,0% | 27,0 | Nhận diện đo khi còn hồ sơ trùng |
| Ngược sáng | DK4 | 6 | 97,2% | 6 | 30,9% | 22,9 | Nhận diện đo khi còn hồ sơ trùng |
| Ngồi xa camera khoảng 1 m | DK5 | 7 | 84,5% | 7 | 63,7% | 23,4 | Nhận diện đo khi còn hồ sơ trùng |
| Người dùng khác | DK6 | — | — | — | — | — | Chưa thực hiện |
| Chỉ dùng luật (so sánh chế độ) | AB | 6 | 95,3% | 6 | 13,4% | 30,1 | Chạy sau DK5; nhận diện đo khi còn hồ sơ trùng |
| **Tổng hợp DK1–DK5** | | **35/55** | **90,3%** | **28** | | | |

*Bảng K.3. Tổng hợp kết quả nhóm A theo điều kiện kiểm thử*

| Mã | Chức năng | Các bước và kết quả kỳ vọng | Kết quả thực tế | Trạng thái |
|---|---|---|---|---|
| TC-23 | Đăng ký tài khoản (FR-33) | Đăng ký hợp lệ; trùng email; mật khẩu 3 ký tự. Kỳ vọng: tạo tài khoản `driver`; hai trường hợp sau bị từ chối | Mã 201, vai trò `driver`; mã 409; mã 422 | Đạt |
| TC-24 | Đăng nhập (FR-34) | Đúng mật khẩu; sai mật khẩu; email không tồn tại. Kỳ vọng: hai trường hợp sai có cùng thông báo | Mã 200; hai lần mã 401 với thông báo giống nhau | Đạt |
| TC-25 | Bảo vệ REST API (FR-35) | Gọi 7 điểm cuối không có token, rồi với token sai | 14 trên 14 yêu cầu trả mã 401 | Đạt |
| TC-26 | Bảo vệ WebSocket (FR-35) | Kết nối không có token, rồi với token sai | Cả hai bị đóng với mã 1008 | Đạt |
| TC-27 | Phạm vi của `driver` (FR-36) | Truy cập thống kê, phiên, sự kiện, hiệu chỉnh của tài khoản khác; mở chi tiết một phiên của tài khoản khác | Bốn yêu cầu đầu trả mã 403, yêu cầu cuối trả mã 404 | Đạt |
| TC-28 | Phạm vi của `admin` (FR-36) | Xem danh sách người dùng và phiên | Thấy cả 4 tài khoản và phiên của nhiều người; `driver` chỉ thấy 1 tài khoản | Đạt |
| TC-29 | Đăng ký khuôn mặt, hiệu chỉnh (FR-39) | Gửi 10 ảnh đen; gửi 30 ảnh có khuôn mặt | Ảnh đen: mã 422; ảnh có mặt: lưu 30 véc-tơ, mức nền với `base_ver = 3` | Đạt |
| TC-30 | Cảnh báo khuôn mặt trùng (FR-03) | Đăng ký khuôn mặt của tài khoản thứ nhất cho tài khoản thứ hai; sau đó đăng ký người khác | Lần đầu cảnh báo trùng, điểm 0,97; lần sau không cảnh báo | Đạt |
| TC-31 | Giám sát qua WebSocket (FR-37, FR-39) | Tài khoản đã hiệu chỉnh giám sát 40 giây; tài khoản mới giám sát 14 giây | Nhận đủ 514 kết quả cho 514 khung hình; tài khoản mới được hiệu chỉnh trước rồi chuyển sang giám sát | Đạt |
| TC-32 | Ghi sự kiện, thống kê (FR-24, FR-42) | Gửi video có ngáp và khung hình đen; so CSDL với cảnh báo đã nhận | 3 `yawn`, 1 `no_face`, khớp hoàn toàn; tổng sự kiện của hai API thống kê bằng nhau | Đạt |
| TC-33 | Đối chiếu khuôn mặt (FR-40) | Đăng nhập tài khoản thứ nhất, gửi hình của người thứ hai | Trả tên người thứ hai (điểm 0,98), đánh dấu không khớp, không đổi phiên. Với đúng người: khớp 514 trên 514 kết quả | Đạt |
| TC-34 | Đóng phiên khi mất kết nối (FR-41) | Ngắt WebSocket không gửi lệnh dừng | Phiên có thời điểm kết thúc | Đạt |
| TC-35 | Giới hạn số luồng (RES-5) | Mở 4 luồng rồi mở luồng thứ 5 | Luồng thứ 5 bị đóng với mã 1013; 4 luồng đầu hoạt động bình thường | Đạt |
| TC-36 | Mất và phục hồi CSDL (REL-7) | Tắt PostgreSQL khi đang giám sát, sau đó bật lại | Nhận tiếp 272 kết quả và 1 thông báo lỗi ghi; REST trả mã 503; sau khi bật lại, máy chủ tự kết nối | Đạt |
| TC-37 | Giao diện trên trình duyệt (FR-37, FR-38) | Giám sát bằng webcam trên trình duyệt; kiểm tra lớp phủ, dải cảnh báo, tiếng bíp, giọng nói, tắt tiếng | `[CẦN BỔ SUNG SỐ LIỆU THỰC NGHIỆM: kết quả trên Chrome, Edge]` | Chưa thực hiện |
| TC-38 | Hiển thị trên điện thoại (USE-5) | Mở ứng dụng web qua HTTPS trên điện thoại, đăng nhập, giám sát | `[CẦN BỔ SUNG SỐ LIỆU THỰC NGHIỆM: cần cấu hình HTTPS trước]` | Chưa thực hiện |

*Bảng K.4. Kịch bản kiểm thử nhóm C (phiên bản web)*
