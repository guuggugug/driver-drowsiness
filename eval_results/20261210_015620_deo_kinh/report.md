# BAO CAO KIEM THU

Ho so: le_anh_tu | Che do: window+MediaPipe | Dieu kien: deo_kinh | smooth=10 switch=0.6 blink=0.5 yaw=0.25 warn=1.0s alarm=2.0s

## Tong ket

| Chi so | Gia tri |
|---|---|
| Do chinh xac theo frame (sau thoi gian chuyen) | **86.2%** |
| Ty le phat hien canh bao dung (kich ban phai canh bao) | **100.0%** |
| So lan bao NHAM buon ngu (kich ban khong buon ngu) | **4** |
| Bao nham / phut | 3.20 |
| Do tre canh bao buon ngu trung binh (giay) | 0.37 |
| So kich ban dat / tong | 7 / 11 |
| Tong so frame cham diem | 2409 |

## Theo tung kich ban

| Lan | Ma | Kich ban | Ky vong | Chinh xac frame | Canh bao | Bao nham | Tre (s) | Dat |
|---|---|---|---|---|---|---|---|---|
| 1 | TC01 | Nhìn thẳng, mắt mở bình thường | tinh_tao | 98.1% | khong duoc co ✅ | 0 | - | ✅ |
| 1 | TC02 | Chớp mắt bình thường, liên tục | tinh_tao | 62.8% | khong duoc co ❌ | 2 | - | ❌ |
| 1 | TC03 | NHẮM MẮT hoàn toàn và giữ nguyên | buon_ngu | 100.0% | phai co: drowsy ✅ | 0 | 1.08 | ✅ |
| 1 | TC04 | Lim dim (mắt hé rất nhỏ) | buon_ngu | 100.0% | phai co: drowsy ✅ | 0 | 0.01 | ✅ |
| 1 | TC05 | Quay đầu sang TRÁI, mắt mở | nhin_cho_khac | 100.0% | khong duoc co ✅ | 0 | - | ✅ |
| 1 | TC06 | Quay đầu sang PHẢI, mắt mở | nhin_cho_khac | 100.0% | khong duoc co ✅ | 0 | - | ✅ |
| 1 | TC07 | Cúi nhìn xuống (như xem điện thoại), mắt mở | tinh_tao | 77.8% | khong duoc co ❌ | 1 | - | ❌ |
| 1 | TC08 | NGÁP (há miệng to, giữ 3-4 giây) | ngap | 99.2% | khong duoc co ✅ | 0 | - | ✅ |
| 1 | TC09 | Nói chuyện / cười tự nhiên | tinh_tao | 66.0% | khong duoc co ❌ | 1 | - | ❌ |
| 1 | TC10 | Gật gù + nhắm mắt (như ngủ gật) | buon_ngu | 100.0% | phai co: drowsy ✅ | 0 | 0.00 | ✅ |
| 1 | TC11 | Rời khỏi khung hình (che camera/đứng dậy) | khong_thay_mat | 57.7% | phai co: no_face ✅ | 2 | 5.15 | ❌ |

## Precision / Recall / F1 theo trang thai

| Trang thai | So frame | Precision | Recall | F1 |
|---|---|---|---|---|
| khong_thay_mat | 104 | 100.0% | 57.7% | 73.2% |
| tinh_tao | 1380 | 97.6% | 79.2% | 87.4% |
| buon_ngu | 413 | 57.5% | 100.0% | 73.0% |
| ngap | 128 | 100.0% | 99.2% | 99.6% |
| nhin_cho_khac | 384 | 100.0% | 100.0% | 100.0% |

## Ma tran nham lan (hang = thuc te, cot = app du doan)

| thuc_te \ du_doan | khong_thay_mat | tinh_tao | buon_ngu | ngap | nhin_cho_khac |
|---|---|---|---|---|---|
| khong_thay_mat | 60 | 26 | 18 | 0 | 0 |
| tinh_tao | 0 | 1093 | 287 | 0 | 0 |
| buon_ngu | 0 | 0 | 413 | 0 | 0 |
| ngap | 0 | 1 | 0 | 127 | 0 |
| nhin_cho_khac | 0 | 0 | 0 | 0 | 384 |

## Nhan dien tai xe

- Ky vong: **le_anh_tu**
- So lan nhan dien: 86, dung: 76 (**88.4%**)
