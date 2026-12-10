# BỘ 120 KỊCH BẢN KIỂM THỬ HỆ THỐNG AI NHẬN DIỆN TÀI XẾ & GIÁM SÁT BUỒN NGỦ, SAO NHÃNG

Tài liệu này quy định đầy đủ **120 kịch bản kiểm thử (Test Cases: `TC001` – `TC120`)** dùng để đánh giá toàn diện mô hình AI của dự án trên 8 khía cạnh: chống báo nhầm khi lái xe tỉnh táo, phát hiện buồn ngủ/nhắm mắt theo các mốc thời gian (1s – 2s – 10s), phát hiện ngáp vs. giao tiếp với hành khách, phát hiện quay đầu sao nhãng, nhận diện khuôn mặt tài xế SFace & đa khuôn mặt trên xe công nghệ, độ bền theo môi trường/ánh sáng/phụ kiện, pipeline huấn luyện AI kết hợp, và hiệu năng thời gian thực.

---

## Tổng quan phân bổ 120 kịch bản

| Nhóm | Phạm vi kiểm thử AI | Mã kịch bản | Số lượng |
|---|---|---|---|
| **Nhóm 1** | Trạng thái Tỉnh táo & Hành vi lái xe tự nhiên (Chống báo giả - False Positive) | `TC001` – `TC018` | 18 |
| **Nhóm 2** | Phát hiện Buồn ngủ, Lim dim, Ngủ gật & Mốc nhắm mắt (1s – 2s – 10s) | `TC019` – `TC038` | 20 |
| **Nhóm 3** | Phát hiện Ngáp & Phân biệt với Nói chuyện/Cười cùng hành khách | `TC039` – `TC054` | 16 |
| **Nhóm 4** | Phát hiện Sao nhãng (Quay đầu, Cúi nhìn điện thoại) & Mất khuôn mặt | `TC055` – `TC070` | 16 |
| **Nhóm 5** | Nhận diện Khuôn mặt Tài xế (SFace) & Đa khuôn mặt trên Xe công nghệ | `TC071` – `TC088` | 18 |
| **Nhóm 6** | Điều kiện Ánh sáng, Phụ kiện (Kính/Mũ) & Góc lắp đặt Camera trên xe | `TC089` – `TC104` | 16 |
| **Nhóm 7** | Huấn luyện AI qua Dataset + Video thời gian thực & Kết hợp 2 Mô hình | `TC105` – `TC114` | 10 |
| **Nhóm 8** | Hiệu năng CPU thời gian thực, Cảnh báo Âm thanh/TTS & Lưu trữ SQLite | `TC115` – `TC120` | 6 |
| **TỔNG** | **Toàn bộ hệ thống AI** | **`TC001` – `TC120`** | **120** |

---

## Nhóm 1: Trạng thái Tỉnh táo & Hành vi lái xe tự nhiên (`TC001` – `TC018`)

*Mục tiêu: Đảm bảo AI không phát cảnh báo buồn ngủ giả (`False Positive = 0`) trong các thao tác điều khiển xe bình thường.*

| Mã KB | Tên kịch bản | Hành vi / Đầu vào thực hiện | Điều kiện | Trạng thái kỳ vọng | Cảnh báo kỳ vọng |
|---|---|---|---|---|---|
| `TC001` | Nhìn thẳng tiêu chuẩn | Tài xế nhìn thẳng về phía trước, mắt mở tự nhiên trong 20 giây | Đủ sáng | `Tỉnh táo` | Không cảnh báo; viền mắt màu xanh lá |
| `TC002` | Chớp mắt sinh lý chậm | Chớp mắt tự nhiên 12–15 lần/phút (mỗi lần chớp < 0.25s) | Đủ sáng | `Tỉnh táo` | Không cảnh báo |
| `TC003` | Chớp mắt liên tục nhanh | Chớp mắt nhanh 30–40 lần/phút trong 15 giây (mỏi/khô mắt nhẹ) | Đủ sáng | `Tỉnh táo` | Không cảnh báo (thời gian nhắm mỗi nhịp < 1.0s) |
| `TC004` | Chớp mắt kép (Double blink) | Chớp mắt 2 nhịp sát nhau rồi mở to nhìn thẳng | Đủ sáng | `Tỉnh táo` | Không cảnh báo |
| `TC005` | Liếc nhanh gương chiếu hậu trái | Quay nhẹ đầu sang trái `~20–30°` trong 1.0 giây rồi nhìn thẳng lại | Đủ sáng | `Tỉnh táo` | Không báo buồn ngủ, không báo sao nhãng (< `distract-after`) |
| `TC006` | Liếc nhanh gương chiếu hậu phải | Quay nhẹ đầu sang phải `~20–30°` trong 1.0 giây rồi nhìn thẳng lại | Đủ sáng | `Tỉnh táo` | Không báo buồn ngủ, không báo sao nhãng |
| `TC007` | Quan sát gương chiếu hậu giữa | Ngước nhẹ mắt và đầu lên góc gương giữa trong 1.2 giây | Đủ sáng | `Tỉnh táo` | Không cảnh báo |
| `TC008` | Liếc bảng đồng hồ taplo | Cúi nhẹ mặt nhìn đồng hồ tốc độ trong 1.0 giây, mắt vẫn mở | Đủ sáng | `Tỉnh táo` | Không báo buồn ngủ (`open-veto` giữ trạng thái tỉnh táo) |
| `TC009` | Liếc nhanh màn hình bản đồ | Nhìn chéo xuống điện thoại gắn trên giá đỡ 1.2 giây rồi nhìn đường | Đủ sáng | `Tỉnh táo` | Không cảnh báo |
| `TC010` | Ngẩng nhẹ nhìn biển báo/đèn đỏ | Ngẩng đầu lên `~15°` quan sát đèn tín hiệu trên cao trong 5 giây | Đủ sáng | `Tỉnh táo` | Không cảnh báo |
| `TC011` | Nhíu mày khi nắng chói | Nhíu chân mày nhẹ nhưng tròng mắt vẫn mở nhìn đường trong 8 giây | Ánh sáng mạnh | `Tỉnh táo` | Không cảnh báo (`blink_avg < 0.5`) |
| `TC012` | Mở to mắt tập trung cao | Mở to mắt khi qua ngã tư đông trong 10 giây | Đủ sáng | `Tỉnh táo` | Không cảnh báo; độ tự tin `conf` > 85% |
| `TC013` | Nghiêng đầu nhẹ sang vai trái | Đầu nghiêng góc `roll ~ 12°` sang trái, mắt mở nhìn thẳng 8 giây | Đủ sáng | `Tỉnh táo` | Không cảnh báo (EAR 3D không bị méo theo góc nghiêng) |
| `TC014` | Nghiêng đầu nhẹ sang vai phải | Đầu nghiêng góc `roll ~ 12°` sang phải, mắt mở nhìn thẳng 8 giây | Đủ sáng | `Tỉnh táo` | Không cảnh báo |
| `TC015` | Gật đầu chào hành khách 1 nhịp | Cúi gật đầu nhanh 1 lần (< 0.8s) khi khách lên xe, mắt mở | Đủ sáng | `Tỉnh táo` | Không báo ngủ gật |
| `TC016` | Tài xế có mắt nhỏ / mắt một mí | Người có `base_ear` tự nhiên thấp ngồi lái bình thường sau hiệu chỉnh 8s | Đã calibrate | `Tỉnh táo` | Không báo nhầm nhờ chuẩn hóa theo `base_ear` & `base_blink` |
| `TC017` | Uống nước nhanh khi dừng đèn đỏ | Đưa chai nước/ống hút lên uống trong 2 giây, không che kín hai mắt | Đủ sáng | `Tỉnh táo` | Không báo buồn ngủ hay ngáp |
| `TC018` | Dịch chuyển khoảng cách ghế lái | Ngồi dịch từ 45 cm ra 80 cm so với camera, mắt mở bình thường | Đủ sáng | `Tỉnh táo` | Tỷ lệ chuẩn hóa giữ ổn định, không báo nhầm |

---

## Nhóm 2: Phát hiện Buồn ngủ, Lim dim, Ngủ gật & Mốc nhắm mắt (`TC019` – `TC038`)

*Mục tiêu: Kiểm tra độ nhạy (`Recall`), độ trễ phát hiện và phân cấp cảnh báo từ chớm buồn ngủ (1s – 2s) đến ngủ sâu nguy hiểm (10s).*

| Mã KB | Tên kịch bản | Hành vi / Đầu vào thực hiện | Điều kiện | Trạng thái kỳ vọng | Cảnh báo kỳ vọng |
|---|---|---|---|---|---|
| `TC019` | Nhắm mắt ngắn dưới ngưỡng (0.6s) | Nhắm mắt 0.6 giây rồi mở to bình thường | Mặc định | `Tỉnh táo` | Chưa phát còi cảnh báo (< `warn-after 1.0s`) |
| `TC020` | Nhắm mắt chạm ngưỡng cảnh báo nhẹ (1.2s) | Nhắm kín 2 mắt liên tục trong 1.2 giây | Mặc định | `Buồn ngủ` | Cảnh báo Mức 1 (viền cam/đỏ, Beep `700Hz`, TTS nhắc tỉnh táo) |
| `TC021` | Nhắm mắt vượt ngưỡng báo động mạnh (2.5s) | Nhắm kín 2 mắt liên tục trong 2.5 giây | Mặc định | `Buồn ngủ` | Báo động Mức 2 (khung đỏ, Beep `1400Hz` dồn dập, TTS nguy hiểm) |
| `TC022` | Nhắm mắt kéo dài 5 giây | Nhắm kín mắt giữ nguyên tư thế đầu thẳng trong 5 giây | Mặc định | `Buồn ngủ` | Báo động Mức 2 duy trì liên tục; viền mắt đỏ; ghi `events` |
| `TC023` | **Nhắm mắt sâu liên tục 10 giây (mốc 10s)** | Tài xế nhắm mắt hoàn toàn trong suốt 10 giây (`--alarm-after 10` hoặc mặc định) | Mặc định / Mốc 10s | `Buồn ngủ` | Duy trì `Buồn ngủ` xuyên suốt 10s, kích hoạt báo động khẩn cấp chính xác tại mốc cấu hình |
| `TC024` | Mắt lim dim (mở hé 20–30%) trong 3s | Không nhắm hẳn nhưng mí mắt sụp xuống che phần lớn con ngươi 3s | Đủ sáng | `Buồn ngủ` | Phát hiện `Buồn ngủ` & cảnh báo Mức 1 -> Mức 2 |
| `TC025` | Mắt lim dim kéo dài 10 giây | Giữ trạng thái mắt lờ đờ nửa nhắm nửa mở trong 10 giây | Đủ sáng | `Buồn ngủ` | Cảnh báo `Buồn ngủ` ổn định, không bị nhảy về `Tỉnh táo` |
| `TC026` | PERCLOS cao (chớp mắt nặng trĩu) | Nhắm mắt 0.8s – mở 0.2s lặp lại liên tục trong 6 giây | Đủ sáng | `Buồn ngủ` | Bộ đếm `release_after (0.4s)` cộng dồn và báo `Buồn ngủ` |
| `TC027` | Mở hé mắt thoáng qua (< 0.3s) khi đang ngủ gật | Nhắm mắt 1.5s -> hé mắt 0.25s -> nhắm tiếp 2s | Đủ sáng | `Buồn ngủ` | Không bị hủy bộ đếm thời gian nhắm mắt, lên thẳng Mức 2 |
| `TC028` | Phục hồi tỉnh táo sau khi cảnh báo | Nhắm mắt 3s (đã kêu còi) -> mở to mắt nhìn thẳng > 2s | Đủ sáng | `Tỉnh táo` | Giữ cảnh báo đủ `hold_alert (1.5s)` rồi tắt hẳn về `Tỉnh táo` |
| `TC029` | Ngủ gật cúi gục đầu về trước | Nhắm mắt kèm đầu gục xuống (`dpitch < -0.13`) trong 5 giây | Đủ sáng | `Buồn ngủ` | Báo động Mức 2 nhanh và chính xác |
| `TC030` | Ngủ gật gục đầu từng nhịp (Nodding) | Mắt lim dim kèm đầu gật xuống rồi giật nhẹ lên 3 lần trong 8 giây | Đủ sáng | `Buồn ngủ` | Nhận diện `Buồn ngủ` và phát cảnh báo |
| `TC031` | Ngủ gật ngửa đầu ra tựa ghế | Tựa đầu ngửa ra sau ghế lái, mắt nhắm kín trong 5 giây | Đủ sáng | `Buồn ngủ` | Phát hiện mắt nhắm qua Blendshape/EAR và báo động |
| `TC032` | Ngủ gật nghiêng đầu sang vai trái | Đầu nghiêng `roll > 20°` sang trái + nhắm mắt trong 5 giây | Đủ sáng | `Buồn ngủ` | Báo động `Buồn ngủ` Mức 2 |
| `TC033` | Ngủ gật nghiêng đầu sang vai phải | Đầu nghiêng `roll > 20°` sang phải + nhắm mắt trong 5 giây | Đủ sáng | `Buồn ngủ` | Báo động `Buồn ngủ` Mức 2 |
| `TC034` | Buồn ngủ khi mặt hơi xoay nhẹ (`yaw ~ 15°`) | Mặt xoay nhẹ 15° (chưa tới ngưỡng quay mặt 25°) và nhắm cả 2 mắt 4s | Đủ sáng | `Buồn ngủ` | Cả 2 mắt đều nhắm (`min(bl, br)` cao) -> báo `Buồn ngủ` đúng |
| `TC035` | Diễn tiến buồn ngủ tự nhiên 15s | 5s đầu tỉnh táo -> 4s chớp chậm lim dim -> 6s nhắm mắt gục đầu | Đủ sáng | `Tỉnh táo` → `Buồn ngủ` | Chuyển trạng thái mượt, độ trễ từ lúc nhắm mắt < 1.5s |
| `TC036` | Nhắm một mắt (nheo 1 mắt), mắt kia mở to | Nhắm 1 bên mắt, mắt còn lại mở bình thường nhìn đường 5s | Đủ sáng | `Tỉnh táo` | Khi hơi nghiêng/nhìn thẳng không báo ngủ gật sai nếu mắt chính mở rõ |
| `TC037` | Dụi mắt bằng 1 tay trong 2.5 giây | Đưa tay lên dụi mắt làm che/nhắm mắt trong 2.5 giây | Đủ sáng | `Buồn ngủ` hoặc `Không thấy mặt` | Phát cảnh báo nhắc nhở an toàn vì mắt không quan sát đường |
| `TC038` | Ngủ gật lặp lại lần 2 trong cùng phiên lái | Tỉnh lại 10s sau `TC022` rồi tiếp tục nhắm mắt 3s lần thứ 2 | Đủ sáng | `Buồn ngủ` | Phát cảnh báo lần 2 và ghi thêm bản ghi mới vào bảng `events` |

---

## Nhóm 3: Phát hiện Ngáp & Phân biệt với Giao tiếp hành khách (`TC039` – `TC054`)

*Mục tiêu: Bắt nhạy dấu hiệu ngáp mệt mỏi nhưng không báo nhầm khi tài xế xe công nghệ trò chuyện, cười hoặc trao đổi với khách.*

| Mã KB | Tên kịch bản | Hành vi / Đầu vào thực hiện | Điều kiện | Trạng thái kỳ vọng | Cảnh báo kỳ vọng |
|---|---|---|---|---|---|
| `TC039` | Ngáp tiêu chuẩn (3–4 giây) | Há miệng to tự nhiên theo chu kỳ ngáp trong 3.5 giây | Đủ sáng | `Đang ngáp` | Cảnh báo `yawn` Mức 1 sau ~1.0s, TTS nhắc nghỉ ngơi |
| `TC040` | Ngáp dài kèm nheo mắt sinh lý (6 giây) | Ngáp lớn trong 6s khiến hai mắt tự động nheo nhỏ lại | Đủ sáng | `Đang ngáp` | Báo `Đang ngáp` (cờ `actively_yawning` chặn báo đè sang `Buồn ngủ`) |
| `TC041` | Há miệng ngắn dưới ngưỡng (< 0.7s) | Mở to miệng thoáng qua 0.5 giây rồi khép lại ngay | Đủ sáng | `Tỉnh táo` | Không báo ngáp (< `yawn-after 1.0s`) |
| `TC042` | Nhả trạng thái ngay khi khép miệng | Ngáp 3s (đã lên `Đang ngáp`) rồi khép miệng nhìn thẳng | Đủ sáng | `Đang ngáp` → `Tỉnh táo` | Phủ quyết ngáp ngay khi `jaw_avg < 0.28` và `mar_avg < 0.35` |
| `TC043` | Ngáp liên tiếp 2 lần sát nhau (< 4s) | Ngáp lần 1 (2.5s) -> nghỉ 2s -> ngáp lần 2 (2.5s) | Đủ sáng | `Đang ngáp` | Hiển thị đúng `Đang ngáp`, nhưng CSDL chống ghi trùng `events` trong 5s |
| `TC044` | Ngáp lặp lại sau khoảng nghỉ (> 6s) | Ngáp lần 1 -> lái bình thường 7s -> ngáp lần 2 | Đủ sáng | `Đang ngáp` | Cảnh báo lại và ghi nhận sự kiện ngáp thứ 2 vào `events` |
| `TC045` | Ngáp khi đang hơi quay mặt (`yaw ~ 20°`) | Đầu hơi xoay sang bên 20° và ngáp lớn 3 giây | Đủ sáng | `Đang ngáp` | Vẫn bắt được `Đang ngáp` nhờ `jawOpen` 3D & `MAR` |
| `TC046` | Ngáp tròn miệng (Funnel yawn) | Ngáp dạng chu/tròn miệng (bề ngang hẹp nhưng hàm hạ sâu) 3s | Đủ sáng | `Đang ngáp` | Công thức cộng hưởng `jawOpen + 0.18 * mouthFunnel` bắt chính xác |
| `TC047` | Ngáp lịch sự che một phần miệng | Hơi đưa mu bàn tay che hờ phía dưới cằm/môi dưới khi ngáp 3s | Đủ sáng | `Đang ngáp` hoặc `Tỉnh táo` | Không gây crash landmark; bắt được ngáp nếu lộ viền môi |
| `TC048` | Nói chuyện bình thường với hành khách | Trò chuyện liên tục câu dài trong 15 giây ở nhịp độ tự nhiên | Đủ sáng | `Tỉnh táo` | Không báo ngáp, không báo buồn ngủ |
| `TC049` | Nói to / phát âm chữ "A, O" ngắn | Nói to rõ chữ khiến miệng mở theo từng âm tiết ngắn (< 0.6s) | Đủ sáng | `Tỉnh táo` | Không báo ngáp nhờ bộ đếm liên tục `yawn_after` |
| `TC050` | Cười tươi với hành khách | Cười mỉm và cười tươi lộ răng trong 8 giây | Đủ sáng | `Tỉnh táo` | Hệ số giảm trừ `mouthSmile` ngăn báo nhầm thành ngáp |
| `TC051` | Cười lớn há miệng | Cười sảng khoái há miệng vừa phải (`smile > 0.30`, `jaw < 0.65`) 4s | Đủ sáng | `Tỉnh táo` | Không báo nhầm là `Đang ngáp` |
| `TC052` | Vừa nói chuyện vừa liếc gương nhẹ | Vừa trả lời khách vừa liếc gương trái/phải ngắn trong 10 giây | Đủ sáng | `Tỉnh táo` | Không phát sinh bất kỳ cảnh báo giả nào |
| `TC053` | Nhai kẹo cao su / mím môi | Nhai kẹo hoặc mím môi liên tục (`mouthClose > 0.35`) trong 10 giây | Đủ sáng | `Tỉnh táo` | Hệ số triệt tiêu `mouthClose` giữ `jaw_eff` thấp, không báo ngáp |
| `TC054` | Ngáp xong chuyển sang nhắm mắt ngủ gật | Ngáp to 3s -> khép miệng -> nhắm mắt gục đầu 3s | Đủ sáng | `Đang ngáp` → `Buồn ngủ` | Chuyển cảnh báo từ nhắc ngáp (Mức 1) lên báo động buồn ngủ (Mức 2) |

---

## Nhóm 4: Phát hiện Sao nhãng (Quay đầu) & Mất khuôn mặt (`TC055` – `TC070`)

*Mục tiêu: Đánh giá khả năng phát hiện tài xế mất tập trung nhìn ra ngoài/nhìn ghế sau và kiểm chứng cơ chế chống dao động Hysteresis.*

| Mã KB | Tên kịch bản | Hành vi / Đầu vào thực hiện | Điều kiện | Trạng thái kỳ vọng | Cảnh báo kỳ vọng |
|---|---|---|---|---|---|
| `TC055` | Quay đầu sang trái kéo dài (> 3s) | Quay mặt sang trái `~35°` giữ nguyên 5 giây, mắt mở | Mặc định | `Đang nhìn chỗ khác` | Sau `distract-after (2.0s)` bật cảnh báo `distracted` + TTS nhắc nhìn trước |
| `TC056` | Quay đầu sang phải kéo dài (> 3s) | Quay mặt sang phải `~35°` giữ nguyên 5 giây, mắt mở | Mặc định | `Đang nhìn chỗ khác` | Sau 2.0s bật cảnh báo nhắc nhìn về phía trước, **không** báo nhầm buồn ngủ |
| `TC057` | Quay đầu góc lớn 50° nhìn cửa sổ bên | Xoay mặt sâu 50° sang cửa kính bên ghế lái trong 5 giây | Đủ sáng | `Đang nhìn chỗ khác` | Cảnh báo sao nhãng; mắt xa bị khuất không gây báo giả buồn ngủ |
| `TC058` | Ngoái đầu ra sau nói chuyện với khách | Tài xế ngoái hẳn đầu `> 70°` ra ghế sau quá 3 giây | Đủ sáng | `Đang nhìn chỗ khác` hoặc `Không thấy mặt` | Phát cảnh báo nhắc tài xế quay lại nhìn đường |
| `TC059` | Kiểm tra Hysteresis biên góc quay (`25°` → `22°`) | Quay đầu lên `27°` (vào `Nhìn chỗ khác`), giảm nhẹ về `22°` giữ 3s | `yaw_thresh=0.25` | `Đang nhìn chỗ khác` | Giữ nguyên trạng thái (chưa xuống dưới `0.8 * 25° = 20°`), chữ không nhấp nháy |
| `TC060` | Thoát Hysteresis khi nhìn thẳng lại (`< 18°`) | Từ góc quay `30°` xoay đầu về thẳng `0–10°` | `yaw_thresh=0.25` | `Tỉnh táo` | Tắt trạng thái sao nhãng mượt mà về `Tỉnh táo` |
| `TC061` | Quay trái – phải liên tục tìm số nhà | Xoay đầu trái 3s -> xoay thẳng 0.3s -> xoay phải 3s | Đủ sáng | `Đang nhìn chỗ khác` | Nhắc nhở sao nhãng phù hợp, không báo nhầm buồn ngủ |
| `TC062` | Cúi nhìn điện thoại đặt thấp dưới đùi (mắt mở) | Cúi đầu thấp nhìn xuống dưới trong 6s nhưng mắt vẫn mở | Đủ sáng | `Tỉnh táo` (không báo ngủ gật) | `open-veto` ngăn báo buồn ngủ sai khi mắt không nhắm |
| `TC063` | Cúi gằm sâu làm khuất toàn bộ mắt (> 3s) | Cúi gập đầu sâu sát vô lăng khiến camera mất landmark mặt | Đủ sáng | `Không thấy mặt` | Sau `no-face-after (1.5s)` phát cảnh báo không thấy khuôn mặt |
| `TC064` | Quay mặt sang bên đồng thời ngáp lớn | Xoay đầu 30° sang phải và há miệng ngáp to 3 giây | Đủ sáng | `Đang ngáp` | Ưu tiên hiển thị & cảnh báo `Đang ngáp` (`AWAY if pred != YAWN`) |
| `TC065` | Tắt tính năng nhắc sao nhãng (`--distract-after 0`) | Chạy app với `--distract-after 0`, quay đầu sang trái 6 giây | Cấu hình CLI | `Đang nhìn chỗ khác` | Hiển thị trạng thái nhìn chỗ khác nhưng không phát còi cảnh báo |
| `TC066` | Nhiễu mất mặt thoáng qua (< 0.4s) | Đưa tay lướt nhanh ngang ống kính camera trong 0.3 giây | Đủ sáng | Giữ trạng thái trước đó | Không xóa lịch sử cửa sổ 45 frame, không nháy sang `Không thấy mặt` |
| `TC067` | Che khuất camera hoàn toàn (> 2s) | Dùng tay/vật cản che kín camera trong 4 giây | Đủ sáng | `Không thấy mặt` | Sau 1.5s phát cảnh báo `no_face` Mức 1 + giọng đọc *"Không thấy khuôn mặt"* |
| `TC068` | Tài xế rời khỏi ghế lái | Tài xế bước ra khỏi khung hình trong 8 giây | Đủ sáng | `Không thấy mặt` | Xóa sạch bộ đệm cũ sau 0.5s, bật cảnh báo `no_face` sau 1.5s |
| `TC069` | Tài xế quay trở lại ghế lái sau khi rời đi | Từ trạng thái `TC068`, tài xế ngồi lại nhìn thẳng vào camera | Đủ sáng | `Tỉnh táo` | Tự động nhận diện lại khuôn mặt và khôi phục giám sát bình thường |
| `TC070` | Nửa khuôn mặt bị cắt ở mép khung hình | Tài xế nhoài người lệch hẳn sang mép phải làm mất nửa mặt ngoài khung | Đủ sáng | `Không thấy mặt` | Cảnh báo mất khuôn mặt để tài xế điều chỉnh tư thế/camera |

---

## Nhóm 5: Nhận diện Khuôn mặt Tài xế (SFace) & Đa khuôn mặt trên Xe công nghệ (`TC071` – `TC088`)

*Mục tiêu: Đánh giá độ chính xác định danh tài xế bằng mô hình AI có sẵn OpenCV SFace và hoạt động trong môi trường khoang xe công nghệ có nhiều người.*

| Mã KB | Tên kịch bản | Hành vi / Đầu vào thực hiện | Điều kiện | Trạng thái kỳ vọng | Cảnh báo / Định danh kỳ vọng |
|---|---|---|---|---|---|
| `TC071` | Đăng ký tài xế mới (`enroll.py`) | Chạy `enroll.py --user tai_xe_a`, xoay 5 hướng 10s + calibrate 8s | Đủ sáng | Lưu ~20 vector 128-D | Tạo bản ghi trong bảng `users` và `faces` thành công |
| `TC072` | Nhận diện tài xế đã đăng ký lúc khởi động | Mở `app.py` (không truyền `--user`), `tai_xe_a` ngồi trước camera 3s | Đủ sáng | Nhận đúng `tai_xe_a` | Khung mặt màu xanh/vàng ghi `tai_xe_a (score >= 0.36)`, nạp đúng baseline |
| `TC073` | Nhận diện tài xế thứ 2 trong danh sách | Đăng ký thêm `tai_xe_b`, mở `app.py` khi `tai_xe_b` ngồi lái | Gallery >= 2 người | Nhận đúng `tai_xe_b` | Không nhầm sang `tai_xe_a`; nạp baseline của `tai_xe_b` |
| `TC074` | Người lạ (chưa đăng ký) ngồi vào ghế lái | Một người chưa từng chạy `enroll.py` ngồi trước camera mở `app.py` | Đủ sáng | Gán nhãn `Nguoi la` | Điểm Cosine `< 0.363`, khung cam, tự chuyển sang hồ sơ mặc định `khach` |
| `TC075` | Hai tài xế đổi ca trực tiếp khi app đang chạy | `tai_xe_a` đang lái -> rời ghế -> `tai_xe_b` (đã đăng ký) vào ngồi 4s | Real-time | Tự đổi sang `tai_xe_b` | Sau 3 lần nhận diện liên tiếp: đóng session A, mở session B, nạp baseline B, TTS chào *"Xin chào tai_xe_b"* |
| `TC076` | Người lạ ngồi thay tài xế khi app đang chạy | `tai_xe_a` đang lái -> đổi sang một người chưa đăng ký ngồi vào | Real-time | Hiển thị `Nguoi la` | Khung mặt đổi sang màu cam cảnh báo `Nguoi la`, không gán nhầm tên `tai_xe_a` |
| `TC077` | Tài xế đã đăng ký đeo thêm kính cận | `tai_xe_a` đăng ký lúc không kính, sau đó đeo kính gọng mảnh vào lái | Đeo kính | Nhận đúng `tai_xe_a` | Vector SFace 128-D vẫn đạt Cosine `>= 0.363` |
| `TC078` | Tài xế đã đăng ký đội mũ lưỡi trai | `tai_xe_a` đội mũ lưỡi trai không che mắt ngồi lái xe | Đội mũ | Nhận đúng `tai_xe_a` | Định danh ổn định nhờ 5 điểm mốc vùng mắt – mũi – miệng |
| `TC079` | Bổ sung mẫu khuôn mặt đeo kính (`--add`) | Chạy `enroll.py --user tai_xe_a --add` khi đeo kính/đổi ánh sáng | Đa mẫu | Cộng thêm mẫu vào `faces` | Điểm tương đồng Cosine tăng lên rõ rệt (`> 0.50`) |
| `TC080` | Tạm ngưng định danh khi mặt đang quay ngang | Tài xế xoay mặt `> 20°` sang bên trong lúc chu kỳ 1s của FaceID chạy | Real-time | Giữ nguyên tên hiện tại | Điều kiện `abs(raw[4]) < 0.2` chặn lấy embedding méo góc, không nhảy sang `Nguoi la` |
| `TC081` | Hai người có ngoại hình tương đồng | Hai thành viên cùng giới tính, độ tuổi gần nhau (chỉ 1 người đăng ký) | Đủ sáng | Phân biệt đúng | Người chưa đăng ký vẫn có Cosine `< 0.363` (`Nguoi la`) |
| `TC082` | **Xe công nghệ: 1 hành khách ngồi ghế sau bên phụ** | Tài xế ngồi ghế lái gần camera + 1 hành khách ngồi ghế sau lọt vào góc ảnh | 2 khuôn mặt | Giám sát đúng tài xế | Hệ thống khóa khuôn mặt chính của tài xế ở tiền cảnh, không nhảy sang khách |
| `TC083` | **Xe công nghệ: 2–3 hành khách ngồi băng ghế sau** | Tài xế lái phía trước + 2 hành khách ngồi trò chuyện ở hàng ghế sau | 3 khuôn mặt | Giám sát đúng tài xế | Chỉ số `EAR/MAR/yaw` tính trên mặt tài xế, không bị nhiễu bởi khách phía sau |
| `TC084` | **Hành khách phía sau ngủ gật, tài xế vẫn tỉnh táo** | Khách ngồi ghế sau nhắm mắt ngủ, tài xế phía trước mở mắt nhìn đường | Đa khuôn mặt | `Tỉnh táo` | **Không** báo nhầm buồn ngủ vì trạng thái chỉ xét trên khuôn mặt tài xế |
| `TC085` | **Hành khách phía sau ngáp/cười lớn, tài xế tỉnh táo** | Khách phía sau ngáp to, tài xế mím môi nhìn thẳng lái xe | Đa khuôn mặt | `Tỉnh táo` | **Không** báo nhầm ngáp |
| `TC086` | **Tài xế buồn ngủ trong khi hành khách phía sau mở mắt** | Khách ngồi sau mở mắt nhìn ra ngoài, tài xế ghế lái nhắm mắt 3s | Đa khuôn mặt | `Buồn ngủ` | Phát báo động `Buồn ngủ` chính xác cho tài xế |
| `TC087` | Hành khách nhoài người lên gần vai tài xế chỉ đường | Khách ghế sau nghiêng người lên gần ghế phụ trong 5s, tài xế vẫn ngồi chính diện | 2 mặt gần nhau | Giữ đúng hồ sơ tài xế | Bộ bỏ phiếu `name_votes (5 lần)` giữ ổn định danh tính tài xế |
| `TC088` | Chạy chế độ tắt nhận diện khuôn mặt (`--no-faceid`) | Khởi chạy `python app.py --user tai_xe_a --no-faceid` | Cấu hình CLI | Dùng cố định `tai_xe_a` | Bỏ qua SFace để tiết kiệm tối đa CPU, chức năng buồn ngủ chạy bình thường |

---

## Nhóm 6: Điều kiện Môi trường, Ánh sáng, Phụ kiện & Góc Camera (`TC089` – `TC104`)

*Mục tiêu: Đánh giá tính bền vững (Robustness) của thuật toán trong điều kiện vận hành thực tế của xe dịch vụ/xe công nghệ.*

| Mã KB | Tên kịch bản | Hành vi / Đầu vào thực hiện | Điều kiện | Trạng thái kỳ vọng | Cảnh báo / Hệ thống kỳ vọng |
|---|---|---|---|---|---|
| `TC089` | Ánh sáng trong xe ban ngày đồng đều | Thực hiện chuỗi: Tỉnh táo (10s) -> Nhắm mắt (3s) -> Ngáp (3s) | Đủ sáng tự nhiên | Nhận đúng cả 3 trạng thái | Độ chính xác theo frame `>= 85%` |
| `TC090` | Ánh sáng yếu trong cabin buổi tối | Tắt đèn chính, chỉ để ánh sáng màn hình/đèn hắt nhẹ trong cabin | Thiếu sáng (`DK3`) | Nhận đúng Tỉnh táo & Buồn ngủ | MediaPipe vẫn bắt được landmark và cảnh báo khi nhắm mắt > 2s |
| `TC091` | Ngược sáng từ cửa kính phía sau | Nguồn sáng mạnh / cửa sổ sáng đặt ngay phía sau lưng tài xế | Ngược sáng (`DK4`) | Nhận đúng trạng thái chính | Không báo giả buồn ngủ liên tục khi tài xế mở mắt |
| `TC092` | Ánh sáng xiên một bên mặt (nắng chiều) | Đèn/nắng chiếu gắt từ 1 phía trái hoặc phải làm nửa mặt tối | Chiếu xiên | `Tỉnh táo` / `Buồn ngủ` đúng | Tận dụng mắt phía đủ sáng và Blendshape để duy trì độ chính xác |
| `TC093` | Ánh sáng thay đổi động (xe qua bóng râm/đèn đường) | Bật/tắt nguồn sáng phụ theo chu kỳ 3s mô phỏng đi dưới đèn đường | Ánh sáng động | `Tỉnh táo` | Không phát cảnh báo giả khi độ sáng khung hình thay đổi đột ngột |
| `TC094` | Tài xế đeo kính cận không độ lóa | Đeo kính cận gọng nhựa/kim loại thực hiện Tỉnh táo -> Nhắm mắt -> Quay đầu | Đeo kính (`DK2`) | Đạt `>= 80%` chính xác frame | Viền mắt xanh/đỏ đổi màu đúng khi đóng mở mắt sau kính |
| `TC095` | Kính cận bị phản chiếu ánh sáng màn hình nhẹ | Có vệt phản quang nhẹ trên tròng kính khi nhìn thẳng | Lóa kính nhẹ | `Tỉnh táo` | Không bị nhầm vệt sáng thành nhắm mắt |
| `TC096` | Tài xế đeo kính mát màu nhạt (kính đi ngày) | Đeo kính râm tròng trà/xám nhạt nhìn xuyên thấy con ngươi | Kính màu nhạt | Nhận được mở/nhắm mắt | Cảnh báo buồn ngủ hoạt động khi nhắm mắt > 2s |
| `TC097` | Tài xế đeo kính râm đen đặc (kiểm tra giới hạn) | Đeo kính đen chắn hoàn toàn vùng mắt | Kính đen đặc | Ghi nhận giới hạn hệ thống | Phát hiện ngáp & quay đầu vẫn hoạt động bình thường qua miệng và góc mặt |
| `TC098` | Tài xế đeo khẩu trang khi chở khách (kiểm tra giới hạn) | Đeo khẩu trang che mũi-miệng, để lộ hoàn toàn 2 mắt | Đeo khẩu trang | Phát hiện `Buồn ngủ` mắt | Nhắm mắt > 2s vẫn báo động buồn ngủ chính xác qua `eyeBlink` / `EAR` |
| `TC099` | Camera đặt lệch góc trái `~15–20°` (vị trí cột A) | Đặt webcam lệch bên trái người lái, bấm `c` hiệu chỉnh lại rồi test | Lệch trái | Nhận đúng Tỉnh táo/Buồn ngủ | Sau hiệu chỉnh `c`, hệ thống bù góc tĩnh và không báo nhầm |
| `TC100` | Camera đặt lệch góc phải `~15–20°` (vị trí màn hình giữa) | Đặt webcam lệch bên phải người lái (vị trí phổ biến trên taplo ô tô) | Lệch phải | Nhận đúng Tỉnh táo/Buồn ngủ | Hoạt động ổn định cho cả buồn ngủ, ngáp và quay đầu |
| `TC101` | Camera đặt thấp trên taplo nhìn hất lên | Đặt camera thấp hơn tầm mắt `~15°`, chạy hiệu chỉnh 8s (`base_pitch`) | Góc thấp | `Tỉnh táo` ổn định | `dpitch = pitch - base_pitch` khử hoàn toàn độ lệch góc đặt thấp |
| `TC102` | Camera đặt cao gần gương chiếu hậu nhìn chúc xuống | Đặt camera cao hơn tầm mắt `~15°`, chạy hiệu chỉnh 8s | Góc cao | `Tỉnh táo` / `Buồn ngủ` đúng | Không bị báo nhầm mí mắt sụp do góc nhìn từ trên xuống nhờ `base_blink` |
| `TC103` | Rung lắc nhẹ camera (mô phỏng xe chạy đường xóc) | Rung nhẹ giá đỡ webcam liên tục trong 10 giây khi tài xế mở mắt | Rung nhẹ | `Tỉnh táo` | Bộ lọc trung bình trượt `blink_hist` & `_smooth_status` khử nhiễu rung |
| `TC104` | Ngồi xa camera khoảng cách ~1 mét (`DK5`) | Tài xế ngồi lùi ra khoảng 1m so với ống kính webcam | Xa camera | Nhận diện & giám sát đúng | Landmark MediaPipe vẫn hội tụ, phát hiện nhắm mắt và ngáp chính xác |

---

## Nhóm 7: Kiểm thử Huấn luyện AI (Dataset + Real-time) & Kết hợp Mô hình (`TC105` – `TC114`)

*Mục tiêu: Xác nhận tính đúng đắn của quy trình nạp dataset ngoài, thu thập video thời gian thực, huấn luyện Extra-Trees và cơ chế kết hợp 2 mô hình.*

| Mã KB | Tên kịch bản | Hành vi / Đầu vào thực hiện | Điều kiện | Kết quả kỳ vọng | Tiêu chí đạt |
|---|---|---|---|---|---|
| `TC105` | Kiểm tra nạp thử dataset NTHU-DDD (`--dry-run`) | Chạy `python ingest_nthu.py --root <path> --dry-run` | Dataset NTHU | Liệt kê đúng số lượng ảnh/video từng nhãn `0, 1, 2` | Không ghi rác vào `monitor.db` khi ở chế độ `--dry-run` |
| `TC106` | Nạp dataset video ngáp YawDD vào SQLite | Chạy `python ingest_yawdd.py --root <path>` | Dataset YawDD | Tách đúng đoạn ngáp (`2`) và nói chuyện/lái thường (`0`) | Dữ liệu lưu vào bảng `sessions` & `samples` đầy đủ 7 đặc trưng |
| `TC107` | Thu thập bổ sung video thời gian thực (`collect_data.py`) | Ghi 3 phiên cho mỗi nhãn `0` (có quay mặt), `1` (nhắm mắt), `2` (ngáp) qua webcam | Webcam thực tế | Lưu các phiên `collect` vào `monitor.db` | Phím `0/1/2` đổi nhãn và `SPACE` đóng/mở phiên chính xác |
| `TC108` | Tự động phát hiện dữ liệu gán sai nhãn khi train | Cố tình ghi 1 phiên nhãn `1 (buồn ngủ)` nhưng mở to mắt rồi chạy `train.py` | Kiểm tra dữ liệu | `train.py` in `!! CANH BAO` nhãn 1 có mắt mở gần bằng nhãn 0 | Giúp người huấn luyện phát hiện và làm sạch dữ liệu lỗi |
| `TC109` | Huấn luyện kép tạo 2 model (`train.py`) | Chạy `python train.py` trên dữ liệu kết hợp Dataset + Webcam | Đủ >= 3 phiên | Sinh ra cả `model_frame.joblib` và `model_window.joblib` | In đầy đủ `classification_report`, `confusion_matrix` và Top-5 `feature_importances_` |
| `TC110` | Kiểm chứng trọng số mẫu khó (`hard_neg` x2.0) | So sánh model có và không nhân đôi trọng số cửa sổ `(label=0 & away_frac > 0.2)` | Tập test `GroupShuffleSplit` | Giảm lỗi báo nhầm buồn ngủ khi tài xế quay đầu tỉnh táo | `Precision` của lớp `Buồn ngủ` tăng, không nhầm quay mặt thành ngủ |
| `TC111` | Chạy chế độ ưu tiên `model_window` + MediaPipe | Mở `app.py` khi có đủ 2 file `.joblib` | Mặc định | App tự chọn chế độ `[window+MediaPipe]` | Bắt đầu dự đoán mượt ngay từ `MIN_WIN = 15` frame (~0.5s) |
| `TC112` | Chạy chế độ dự phòng `model_frame` | Đổi tên/ẩn `model_window.joblib`, chỉ giữ `model_frame.joblib` rồi mở `app.py` | Dự phòng cấp 1 | App tự chuyển sang `[frame+MediaPipe]` | Bỏ phiếu 7 frame (`vote`) hoạt động ổn định, không lỗi |
| `TC113` | Chạy chế độ dự phòng thuần MediaPipe (`rule`) | Ẩn cả 2 file `.joblib` rồi mở `app.py` | Dự phòng cấp 2 | App tự chuyển sang `[rule+MediaPipe]` | Vẫn phát hiện đúng nhắm mắt, ngủ gật, ngáp và quay đầu |
| `TC114` | Cơ chế `open-veto` bác bỏ dự đoán sai của ML | Giả lập model riêng trả về `DROWSY` khi tài xế đang mở mắt (`blink_avg < 0.25`, không gục đầu) | Fusion AI | `Detector` phủ quyết về `ALERT (Tỉnh táo)` | Ngăn chặn tuyệt đối cảnh báo buồn ngủ giả khi mắt đang mở rõ |

---

## Nhóm 8: Hiệu năng Thời gian thực, Cảnh báo Đa kênh & Lưu trữ CSDL (`TC115` – `TC120`)

*Mục tiêu: Đảm bảo hệ thống đáp ứng yêu cầu phần cứng phổ thông, cảnh báo tiếng Việt rõ ràng và lưu vết dữ liệu đầy đủ.*

| Mã KB | Tên kịch bản | Hành vi / Đầu vào thực hiện | Điều kiện | Kết quả kỳ vọng | Tiêu chí đạt |
|---|---|---|---|---|---|
| `TC115` | Tốc độ khung hình thời gian thực trên CPU | Chạy `app.py` bật đầy đủ MediaPipe + SFace + ExtraTrees + UI Tiếng Việt | Laptop CPU phổ thông | Đạt tốc độ xử lý `20 – 30 FPS` ổn định | Hình ảnh mượt, hàm `put_vn` vẽ trên vùng ROI không gây trễ khung hình |
| `TC116` | Chống nhấp nháy chữ trạng thái trên giao diện | Chuyển đổi liên tục giữa mở mắt – chớp mắt – hơi nghiêng đầu trong 20s | `smooth_frames=10`, `switch_ratio=0.6` | Nhãn trạng thái trên thanh tiêu đề đầm, không nhảy loạn từng frame | Chỉ đổi trạng thái khi nhãn mới chiếm `>= 60%` cửa sổ làm mượt |
| `TC117` | Phân cấp âm thanh Beep 2 tần số (`pygame`) | Nhắm mắt tăng dần từ `1.2s` lên `3.0s` | Bật loa | `1.0s–2.0s`: Beep nhẹ `700Hz` mỗi 2s; `>= 2.0s`: Beep gắt `1400Hz` mỗi 0.7s | Âm thanh phát tức thời, rõ ràng theo đúng mức độ nguy hiểm |
| `TC118` | Phát giọng nói tiếng Việt đa luồng (`pyttsx3`) | Kích hoạt lần lượt cảnh báo Buồn ngủ, Ngáp, Nhìn chỗ khác, Không thấy mặt | Bật loa | Đọc đúng câu cảnh báo tiếng Việt tương ứng từng loại sự kiện | Chạy trên `daemon thread` không làm đứng hình video; tuân thủ `TTS_CD = 4.0s` |
| `TC119` | Hiệu chỉnh nóng bằng phím `c` và lưu toàn vẹn SQLite | Đang chạy `app.py` bấm `c` hiệu chỉnh lại -> tạo 2 cảnh báo -> bấm `q` thoát | Kiểm tra `monitor.db` | Cập nhật `base_ear/base_pitch/base_blink` mới; đóng `ended` của `sessions`; lưu đủ `events` | Mở `monitor.db` kiểm tra các bảng `users`, `sessions`, `events` khớp 100% thực tế |
| `TC120` | Kiểm thử độ bền vận hành liên tục (Stress Test 30 phút) | Cho hệ thống chạy giám sát liên tục trong 30 phút với nhiều lần cảnh báo & đổi người | Chạy dài hạn | Ứng dụng hoạt động ổn định từ đầu đến cuối | Không rò rỉ RAM (các `deque` đều giới hạn `maxlen`), không crash luồng âm thanh/camera |

---

## Hướng dẫn sử dụng bộ 120 kịch bản cho Báo cáo & Thực nghiệm

1. **Đưa vào Báo cáo Đồ án (Chương Thực nghiệm & Kiểm thử):**
   - Dùng bảng **Tổng quan phân bổ 120 kịch bản** ở đầu file để trình bày phương pháp kiểm thử bao phủ toàn diện 8 nhóm chức năng AI.
   - Đưa chi tiết các bảng kịch bản vào Phụ lục Kiểm thử (hoặc trích lọc 20–30 kịch bản tiêu biểu vào chính văn Chương 5 kèm kết quả `Đạt / Không đạt`).
2. **Chạy đo định lượng tự động bằng `evaluate.py`:**
   - Tổ hợp 11 kịch bản động tác cốt lõi trong `evaluate.py` chạy qua **6 điều kiện môi trường** (`binh_thuong`, `deo_kinh`, `thieu_sang`, `nguoc_sang`, `xa_camera`, `lech_goc`) và nhiều thành viên trong nhóm sẽ tự động sinh ra bảng tổng hợp `Precision`, `Recall`, `F1-Score`, `Độ trễ cảnh báo` và `Ma trận nhầm lẫn` tại `eval_results/_TONG_HOP/report.md`:
   ```powershell
   .venv\Scripts\python.exe evaluate.py --user ten_ban --condition binh_thuong
   .venv\Scripts\python.exe evaluate.py --user ten_ban --condition deo_kinh
   .venv\Scripts\python.exe evaluate.py --user ten_ban --condition thieu_sang
   .venv\Scripts\python.exe evaluate.py --user ten_ban --condition nguoc_sang
   .venv\Scripts\python.exe evaluate.py --summary
   ```
