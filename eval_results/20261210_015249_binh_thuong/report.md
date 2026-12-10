# BAO CAO KIEM THU

Ho so: le_anh_tu | Che do: window+MediaPipe | Dieu kien: binh_thuong | smooth=10 switch=0.6 blink=0.5 yaw=0.25 warn=1.0s alarm=2.0s

## Tong ket

| Chi so | Gia tri |
|---|---|
| Do chinh xac theo frame (sau thoi gian chuyen) | **91.6%** |
| Ty le phat hien canh bao dung (kich ban phai canh bao) | **100.0%** |
| So lan bao NHAM buon ngu (kich ban khong buon ngu) | **6** |
| Bao nham / phut | 4.79 |
| Do tre canh bao buon ngu trung binh (giay) | 1.20 |
| So kich ban dat / tong | 7 / 11 |
| Tong so frame cham diem | 2363 |

## Theo tung kich ban

| Lan | Ma | Kich ban | Ky vong | Chinh xac frame | Canh bao | Bao nham | Tre (s) | Dat |
|---|---|---|---|---|---|---|---|---|
| 1 | TC01 | Nhìn thẳng, mắt mở bình thường | tinh_tao | 97.7% | khong duoc co ❌ | 1 | - | ❌ |
| 1 | TC02 | Chớp mắt bình thường, liên tục | tinh_tao | 62.6% | khong duoc co ❌ | 3 | - | ❌ |
| 1 | TC03 | NHẮM MẮT hoàn toàn và giữ nguyên | buon_ngu | 100.0% | phai co: drowsy ✅ | 0 | 1.32 | ✅ |
| 1 | TC04 | Lim dim (mắt hé rất nhỏ) | buon_ngu | 98.2% | phai co: drowsy ✅ | 0 | 0.04 | ✅ |
| 1 | TC05 | Quay đầu sang TRÁI, mắt mở | nhin_cho_khac | 100.0% | khong duoc co ❌ | 1 | - | ❌ |
| 1 | TC06 | Quay đầu sang PHẢI, mắt mở | nhin_cho_khac | 100.0% | khong duoc co ✅ | 0 | - | ✅ |
| 1 | TC07 | Cúi nhìn xuống (như xem điện thoại), mắt mở | tinh_tao | 87.0% | khong duoc co ❌ | 1 | - | ❌ |
| 1 | TC08 | NGÁP (há miệng to, giữ 3-4 giây) | ngap | 100.0% | khong duoc co ✅ | 0 | - | ✅ |
| 1 | TC09 | Nói chuyện / cười tự nhiên | tinh_tao | 97.2% | khong duoc co ✅ | 0 | - | ✅ |
| 1 | TC10 | Gật gù + nhắm mắt (như ngủ gật) | buon_ngu | 100.0% | phai co: drowsy ✅ | 0 | 2.23 | ✅ |
| 1 | TC11 | Rời khỏi khung hình (che camera/đứng dậy) | khong_thay_mat | 100.0% | phai co: no_face ✅ | 1 | 2.40 | ✅ |

## Precision / Recall / F1 theo trang thai

| Trang thai | So frame | Precision | Recall | F1 |
|---|---|---|---|---|
| khong_thay_mat | 105 | 100.0% | 100.0% | 100.0% |
| tinh_tao | 1363 | 99.7% | 85.7% | 92.2% |
| buon_ngu | 409 | 67.6% | 99.3% | 80.4% |
| ngap | 125 | 100.0% | 100.0% | 100.0% |
| nhin_cho_khac | 361 | 100.0% | 100.0% | 100.0% |

## Ma tran nham lan (hang = thuc te, cot = app du doan)

| thuc_te \ du_doan | khong_thay_mat | tinh_tao | buon_ngu | ngap | nhin_cho_khac |
|---|---|---|---|---|---|
| khong_thay_mat | 105 | 0 | 0 | 0 | 0 |
| tinh_tao | 0 | 1168 | 195 | 0 | 0 |
| buon_ngu | 0 | 3 | 406 | 0 | 0 |
| ngap | 0 | 0 | 0 | 125 | 0 |
| nhin_cho_khac | 0 | 0 | 0 | 0 | 361 |

## Nhan dien tai xe

- Ky vong: **le_anh_tu**
- So lan nhan dien: 83, dung: 76 (**91.6%**)
