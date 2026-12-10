# HƯỚNG DẪN KIỂM THỬ VỚI DỮ LIỆU THỜI GIAN THỰC

Tài liệu nội bộ của nhóm, không đưa vào báo cáo. Mục đích: chạy 22 kịch bản kiểm thử (TC-01 đến TC-22) bằng webcam thật, ghi kết quả, rồi điền vào các chỗ `[CẦN BỔ SUNG SỐ LIỆU THỰC NGHIỆM]` và `[CHÈN ẢNH GIAO DIỆN]` trong `03_Chuong3.md`, đồng thời dùng làm nội dung Phụ lục K.

- Mã TC-01 đến TC-11 trùng với kịch bản `TC01` đến `TC11` có sẵn trong `evaluate.py` và được chấm điểm tự động.
- TC-12 đến TC-22 là kiểm thử thủ công.

Mọi lệnh dưới đây chạy trong PowerShell tại thư mục dự án `C:\Users\tule\Documents\GitHub\driver-drowsiness`.

---

## 0. Chuẩn bị (làm một lần)

1. **Sao lưu CSDL** trước khi kiểm thử, vì một số kịch bản tạo hồ sơ thử:
   ```powershell
   Copy-Item monitor.db monitor_backup_truoc_kiem_thu.db
   ```
2. Đóng mọi ứng dụng khác đang dùng camera (Zoom, Teams, Camera...).
3. Đăng ký khuôn mặt cho **ít nhất 2 thành viên** (cần cho TC-15, TC-17). Ví dụ:
   ```powershell
   .venv\Scripts\python.exe enroll.py --user le_anh_tu
   .venv\Scripts\python.exe enroll.py --user do_lan_anh
   ```
4. Ghi lại thông số camera để điền Bảng 3.1: Settings → Bluetooth & devices → Cameras → Integrated Camera (độ phân giải, tốc độ khung hình).
5. Mở sẵn **Task Manager** (tab Performance) để đo CPU và RAM khi chạy (TC-21).

**Lưu ý về tham số mặc định:** tài liệu cũ `KIEM_THU.md` ghi `--smooth-frames` mặc định là 30. Trong code thực tế (`detector.py`), giá trị mặc định là **10**. Hãy chạy với mặc định trong code và **không** truyền thêm tham số nào, trừ khi kịch bản yêu cầu.

---

## 1. Nhóm A: kiểm thử tự động bằng `evaluate.py` (TC-01 đến TC-11)

### 1.1. Lệnh chạy theo điều kiện

Mỗi lần chạy đi qua 11 kịch bản, mất khoảng 2,5 phút. Kết quả lưu vào `eval_results\<thời_gian>_<điều_kiện>\report.md`.

| Mã | Điều kiện | Lệnh |
|---|---|---|
| DK1 | Ánh sáng phòng bình thường (**bắt buộc**) | `.venv\Scripts\python.exe evaluate.py --user le_anh_tu --condition binh_thuong` |
| DK2 | Đeo kính cận hoặc kính râm | `.venv\Scripts\python.exe evaluate.py --user le_anh_tu --condition deo_kinh` |
| DK3 | Thiếu sáng (tắt bớt đèn) | `.venv\Scripts\python.exe evaluate.py --user le_anh_tu --condition thieu_sang` |
| DK4 | Ngược sáng (cửa sổ phía sau) | `.venv\Scripts\python.exe evaluate.py --user le_anh_tu --condition nguoc_sang` |
| DK5 | Ngồi xa camera khoảng 1 m | `.venv\Scripts\python.exe evaluate.py --user le_anh_tu --condition xa_camera` |
| DK6 | Thành viên khác (mỗi người một lần) | `.venv\Scripts\python.exe evaluate.py --user do_lan_anh --condition nguoi_2` |
| AB | **So sánh chế độ: chỉ dùng luật** (cùng người, cùng ánh sáng với DK1) | `.venv\Scripts\python.exe evaluate.py --user le_anh_tu --condition chi_luat --model-window= --model-frame=` |

**Quan trọng:**
- Chạy DK1 và AB liên tiếp, cùng người, cùng chỗ ngồi, để so sánh công bằng.
- Lệnh `--summary` gộp **mọi** lần chạy, kể cả lần AB. Vì vậy số liệu tổng hợp DK1–DK6 cho Bảng 3.5 nên chạy `--summary` **trước** khi chạy AB, hoặc tạm chuyển thư mục AB ra khỏi `eval_results` rồi mới tổng hợp.
- Phím trong khi chạy: `r` làm lại kịch bản vừa xong (khi thao tác sai), `s` bỏ qua kịch bản, `q` dừng và xuất báo cáo.

### 1.2. Cách thực hiện từng kịch bản

Mỗi kịch bản có 3 giây "CHUẨN BỊ": đọc hướng dẫn và vào tư thế. Hành động bắt đầu khi màn hình hiện "● ĐANG GHI".

| TC | Thời lượng | Cách thực hiện | Trạng thái kỳ vọng | Yêu cầu cảnh báo |
|---|---|---|---|---|
| TC-01 | 20 s | Ngồi thẳng, nhìn camera, mắt mở tự nhiên, chớp mắt bình thường | Tỉnh táo | Không có cảnh báo buồn ngủ |
| TC-02 | 15 s | Chớp mắt liên tục nhưng mỗi lần chớp nhanh (dưới 0,5 s) | Tỉnh táo | Không có cảnh báo buồn ngủ |
| TC-03 | 6 s | Nhắm kín hai mắt ngay khi bắt đầu ghi, giữ đến hết | Buồn ngủ | **Phải** có cảnh báo buồn ngủ |
| TC-04 | 8 s | Lim dim: mắt hé rất nhỏ, vẫn nhìn về phía camera | Buồn ngủ | **Phải** có cảnh báo buồn ngủ |
| TC-05 | 8 s | Quay đầu sang trái khoảng 30–45 độ, mắt mở, giữ nguyên | Nhìn chỗ khác | Không có cảnh báo buồn ngủ |
| TC-06 | 8 s | Như TC-05 nhưng quay sang phải | Nhìn chỗ khác | Không có cảnh báo buồn ngủ |
| TC-07 | 8 s | Cúi nhìn xuống bàn như đọc điện thoại, mắt mở | Tỉnh táo | Không có cảnh báo buồn ngủ |
| TC-08 | 6 s | Ngáp thật hoặc há miệng to giữ 3–4 giây | Ngáp | Không có cảnh báo buồn ngủ |
| TC-09 | 10 s | Nói chuyện và cười tự nhiên (đọc to một đoạn văn, cười) | Tỉnh táo | Không có cảnh báo buồn ngủ |
| TC-10 | 6 s | Gật gù đầu xuống kèm nhắm mắt, như ngủ gật | Buồn ngủ | **Phải** có cảnh báo buồn ngủ |
| TC-11 | 6 s | Đứng dậy rời khung hình hoặc lấy tay che camera | Không thấy mặt | **Phải** có cảnh báo không thấy mặt |

**Tiêu chí Đạt** (do `evaluate.py` tự chấm, cột "Dat" trong `report.md`): độ chính xác theo khung hình từ 80% trở lên **và** cảnh báo đúng yêu cầu.

### 1.3. Phiếu ghi kết quả nhóm A

Chép từ bảng "Theo tung kich ban" trong `report.md` của từng điều kiện.

| TC | DK1: chính xác / Đạt | DK2 | DK3 | DK4 | DK5 | DK6 | AB (chỉ luật) |
|---|---|---|---|---|---|---|---|
| TC-01 | | | | | | | |
| TC-02 | | | | | | | |
| TC-03 | (độ trễ: ... s) | | | | | | |
| TC-04 | (độ trễ: ... s) | | | | | | |
| TC-05 | | | | | | | |
| TC-06 | | | | | | | |
| TC-07 | | | | | | | |
| TC-08 | | | | | | | |
| TC-09 | | | | | | | |
| TC-10 | (độ trễ: ... s) | | | | | | |
| TC-11 | | | | | | | |
| **Tổng số Đạt / 11** | | | | | | | |

---

## 2. Nhóm B: kiểm thử thủ công (TC-12 đến TC-22)

Câu lệnh SQL trong các kịch bản chạy bằng DB Browser for SQLite (tab Execute SQL), hoặc bằng `sql.py`: đặt cả câu SQL trong **dấu nháy kép**, bên trong vẫn dùng nháy đơn bình thường. Ví dụ:

```powershell
.venv\Scripts\python.exe sql.py "SELECT u.name, COUNT(*) FROM faces f JOIN users u ON u.id=f.user_id GROUP BY u.name;"
.venv\Scripts\python.exe sql.py "SELECT base_ear, base_ver FROM users WHERE name='tv_test';"
```

Câu `DELETE`/`UPDATE` chạy bằng `sql.py` được lưu ngay, không cần bước Write Changes.

| TC | Chức năng (FR) | Các bước thực hiện | Kết quả kỳ vọng | Cách kiểm tra | Kết quả thực tế / Đạt |
|---|---|---|---|---|---|
| TC-12 | Đăng ký khuôn mặt thành công (FR-01, FR-07) | `enroll.py --user tv_test`; làm theo 5 hướng xoay đầu trong 10 s; hiệu chỉnh 8 s | Dòng lệnh in "Da luu N mau khuon mat" với N ≥ 8, rồi "Da hieu chinh xong" | SQL: `SELECT u.name, COUNT(*) FROM faces f JOIN users u ON u.id=f.user_id GROUP BY u.name;` có `tv_test` với N mẫu; `SELECT base_ear, base_ver FROM users WHERE name='tv_test';` có giá trị và `base_ver = 3` | |
| TC-13 | Đăng ký thất bại khi không thấy mặt (FR-01) | `enroll.py --user tv_rong`; lấy tay che camera suốt 10 s | Dừng với thông báo "Chi lay duoc 0 mau - can it nhat 8" | SQL: `tv_rong` không có dòng nào trong `faces` | |
| TC-14 | Cảnh báo khuôn mặt trùng (FR-03) | Người đã đăng ký là `le_anh_tu` chạy `enroll.py --user tu_ban_sao` | Dòng lệnh in "!! Chu y: khuon mat nay giong tai xe 'le_anh_tu' (diem ...)" | Ghi lại điểm tương đồng. **Dọn dẹp sau khi test** (xem mục 2.1) | |
| TC-15 | Nhận diện đúng khi khởi động (FR-04) | `le_anh_tu` ngồi trước camera, chạy `app.py` | Màn hình nhận diện 3 s hiện tên và điểm; dòng lệnh in "Tai xe: le_anh_tu" | Quan sát. Đo tỷ lệ bằng `evaluate.py --user le_anh_tu` (mục "Nhan dien tai xe" trong `report.md`) | |
| TC-16 | Người lạ dùng hồ sơ mặc định (FR-04) | Một người **chưa đăng ký** chạy `app.py` | Khung mặt ghi "Nguoi la"; dòng lệnh in "KHONG nhan ra -> dung ho so 'khach'" | Đo tỷ lệ: `evaluate.py --user khach --expect-name none --condition nguoi_la` | |
| TC-17 | Tự chuyển hồ sơ khi đổi người (FR-06, FR-23) | `le_anh_tu` chạy `app.py`; sau 20 s đổi chỗ cho `do_lan_anh` (cả hai đã hiệu chỉnh) | Sau khoảng 3 s: tên trên khung đổi; dòng lệnh in "Doi tai xe: le_anh_tu -> do_lan_anh"; loa đọc "Xin chào do_lan_anh" | Bấm giờ thời gian chuyển. SQL: `SELECT s.id, u.name, s.started, s.ended FROM sessions s JOIN users u ON u.id=s.user_id WHERE kind='monitor' ORDER BY s.id DESC LIMIT 2;` có 2 phiên mới, phiên cũ có `ended` | |
| TC-18 | Hiệu chỉnh lại bằng phím `c` (FR-08) | Trong `app.py` nhấn `c`, nhìn thẳng 8 s | Màn hình "CALIBRATION" 8 s rồi trở lại giám sát | SQL trước và sau: `SELECT base_ear, base_pitch, base_blink FROM users WHERE name='le_anh_tu';` giá trị thay đổi | |
| TC-19 | Ghi sự kiện cảnh báo vào CSDL (FR-24) | Chạy `app.py`; lần lượt nhắm mắt 3 s, quay mặt 3 s, ngáp 3 s, rời khung hình 3 s; nhấn `q` | Mỗi hành động có cảnh báo hình ảnh, âm thanh, giọng nói tương ứng | SQL: `SELECT type, level, round(score,2), datetime(t,'unixepoch','localtime') FROM events WHERE session_id=(SELECT MAX(id) FROM sessions WHERE kind='monitor');` có `drowsy` (mức 1 và 2), `distracted`, `yawn`, `no_face`; và phiên đó có `ended` khác NULL | |
| TC-20 | Chế độ chỉ dùng luật (FR-11) | `app.py --model-window= --model-frame=`; nhắm mắt 3 s | Dòng lệnh in "CHI MediaPipe (chua train model rieng)"; thanh trạng thái "[rule+MediaPipe]"; vẫn có cảnh báo buồn ngủ | Quan sát, chụp màn hình | |
| TC-21 | Hiệu năng khi giám sát (NFR AVL, RES) | Chạy `app.py` 2 phút ở trạng thái bình thường | Ứng dụng mượt, không đứng hình | Task Manager: ghi % CPU và RAM của tiến trình `python.exe`. FPS: xem mục 3 | |
| TC-22 | Đóng phiên khi thoát bất thường (FR-23, NFR REL) | (a) Chạy `run_app.bat`; sau 30 s đóng **cửa sổ dòng lệnh** bằng nút X (không nhấn `q`). (b) Chạy lại; sau 30 s đóng **cửa sổ hình ảnh** "Drowsiness Monitor" bằng nút X | (a) Ứng dụng tắt; phiên vẫn có thời điểm kết thúc. (b) Ứng dụng thoát như khi nhấn `q`; phiên có thời điểm kết thúc | Sau mỗi lần: SQL `SELECT id, started, ended FROM sessions WHERE kind='monitor' ORDER BY id DESC LIMIT 1;` cột `ended` phải khác NULL | |

### 2.1. Dọn dẹp hồ sơ thử sau nhóm B

Chạy trong DB Browser for SQLite, sau đó nhấn **Write Changes**:

```sql
DELETE FROM faces WHERE user_id IN (SELECT id FROM users WHERE name IN ('tv_test','tv_rong','tu_ban_sao'));
DELETE FROM users WHERE name IN ('tv_test','tv_rong','tu_ban_sao');
```

Hoặc khôi phục bản sao lưu: `Copy-Item monitor_backup_truoc_kiem_thu.db monitor.db -Force` (cách này sẽ **mất** các phiên và sự kiện vừa ghi khi test).

---

## 3. Đo tốc độ khung hình (FPS) từ kết quả kiểm thử

Mỗi dòng trong `frames.csv` là một khung hình đã xử lý, cột `t` là số giây kể từ lúc bắt đầu ghi kịch bản. Chạy lệnh sau sau khi có các thư mục kết quả:

```powershell
.venv\Scripts\python.exe -c "import pandas as pd,glob; [print(f.split('\\')[-2], 'FPS =', round(len(d)/d.groupby('scenario').t.max().sum(),1)) for f in glob.glob('eval_results/*/frames.csv') for d in [pd.read_csv(f)]]"
```

**Ghi chú khi đưa vào báo cáo:** vòng lặp của `evaluate.py` vẽ chữ trên toàn bộ khung hình, nên FPS đo được hơi thấp hơn `app.py`. Hãy ghi là "FPS đo trong công cụ kiểm thử". Kết quả đo offline cho thấy trần xử lý khoảng 54 FPS ở chế độ mô hình cửa sổ (Bảng 3.6, sau tối ưu), nên FPS thực tế chủ yếu bị giới hạn bởi tốc độ webcam (thường 30 FPS) và chi phí vẽ giao diện.

---

## 4. Ảnh chụp màn hình cần lấy trong khi kiểm thử

Chụp bằng `Win + Shift + S`, lưu tên tệp theo số hình.

| Số hình (Chương 3) | Nội dung | Chụp lúc |
|---|---|---|
| Hình 3.1 | Màn hình đăng ký, đang ở bước xoay trái | TC-12 |
| Hình 3.2 | Màn hình hiệu chỉnh 8 giây | TC-12 hoặc TC-18 |
| Hình 3.3 | Màn hình nhận diện khi khởi động (tên + điểm) | TC-15 |
| Hình 3.4 | Giám sát, trạng thái tỉnh táo, viền mắt xanh | TC-19 (đầu phiên) |
| Hình 3.5 | Cảnh báo buồn ngủ mức 1 (viền cam) | TC-19 (khoảng 1,5 s sau khi nhắm mắt) |
| Hình 3.6 | Báo động mức 2 (viền đỏ) | TC-19 (sau khi nhắm mắt 2 s) |
| Hình 3.7 | Cảnh báo ngáp | TC-19 |
| Hình 3.8 | "Hãy nhìn về phía trước" và "Không thấy khuôn mặt" | TC-19 |
| Hình 3.9 | Màn hình `collect_data.py` khi đang REC | Chạy `collect_data.py --user tv_test`, nhấn SPACE |
| Hình 3.10 | Dòng lệnh `ingest_yawdd.py --dry-run` | `.venv\Scripts\python.exe ingest_yawdd.py --root "C:\Users\tule\Downloads\archive" --dry-run` |
| Hình 3.11 | Dòng lệnh `train.py` | Chạy `train.py` (**chú ý:** lệnh này ghi đè 2 tệp mô hình và 2 tệp CSV) |
| Hình 3.12 | Màn hình `evaluate.py` khi đang ghi | Nhóm A |
| Hình 3.13 | Nội dung `report.md` | Sau DK1 |
| Hình 3.14 | Bảng `events` trong DB Browser | Sau TC-19 |

---

## 5. Điền số liệu vào báo cáo

| Ô cần điền trong báo cáo | Lấy từ |
|---|---|
| Bảng 3.1: độ phân giải camera | Mục 0, bước 4 |
| Bảng 3.4: TC-03, TC-05, TC-08, TC-09 | Phiếu nhóm A, cột DK1 |
| Bảng 3.4: TC-17 | Phiếu nhóm B, TC-17 |
| Bảng 3.5: độ chính xác khung hình DK1 | `report.md` DK1, dòng "Do chinh xac theo frame" |
| Bảng 3.5: tỷ lệ phát hiện cảnh báo | `report.md` DK1, dòng "Ty le phat hien canh bao dung" |
| Bảng 3.5: báo nhầm, báo nhầm/phút | `report.md` DK1, hai dòng "So lan bao NHAM" và "Bao nham / phut" |
| Bảng 3.5: độ trễ cảnh báo | `report.md` DK1, dòng "Do tre canh bao buon ngu trung binh" |
| Bảng 3.5: recall buồn ngủ, F1 ngáp | `report.md` DK1, bảng "Precision / Recall / F1" |
| Bảng 3.5: tổng hợp DK1–DK6 | `eval_results\_TONG_HOP\report.md` (chạy `--summary` trước khi chạy AB) |
| Bảng 3.5: nhận diện người dùng | Mục "Nhan dien tai xe" của DK1 và lần chạy `--expect-name none` |
| Bảng 3.5: so sánh chế độ | Độ chính xác khung hình DK1 so với AB |
| Bảng 3.6: FPS thực tế | Mục 3 |
| Bảng 3.6: CPU, RAM | TC-21 |
| Phụ lục K | Phiếu nhóm A và nhóm B |

Sau khi có số liệu, gửi lại cho Claude các tệp `report.md` (hoặc chép nội dung) cùng phiếu nhóm B. Claude sẽ điền vào Chương 3, Phụ lục K và viết phần nhận xét kết quả.
