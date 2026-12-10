# BAO CAO KIEM THU

Ho so: le_anh_tu | Che do: window+MediaPipe | Dieu kien: nguoc_sang | smooth=10 switch=0.6 blink=0.5 yaw=0.25 warn=1.0s alarm=2.0s

## Tong ket

| Chi so | Gia tri |
|---|---|
| Do chinh xac theo frame (sau thoi gian chuyen) | **97.2%** |
| Ty le phat hien canh bao dung (kich ban phai canh bao) | **100.0%** |
| So lan bao NHAM buon ngu (kich ban khong buon ngu) | **6** |
| Bao nham / phut | 4.79 |
| Do tre canh bao buon ngu trung binh (giay) | 0.02 |
| So kich ban dat / tong | 6 / 11 |
| Tong so frame cham diem | 1916 |

## Theo tung kich ban

| Lan | Ma | Kich ban | Ky vong | Chinh xac frame | Canh bao | Bao nham | Tre (s) | Dat |
|---|---|---|---|---|---|---|---|---|
| 1 | TC01 | Nhìn thẳng, mắt mở bình thường | tinh_tao | 97.1% | khong duoc co ✅ | 0 | - | ✅ |
| 1 | TC02 | Chớp mắt bình thường, liên tục | tinh_tao | 98.1% | khong duoc co ❌ | 1 | - | ❌ |
| 1 | TC03 | NHẮM MẮT hoàn toàn và giữ nguyên | buon_ngu | 100.0% | phai co: drowsy ✅ | 0 | 0.01 | ✅ |
| 1 | TC04 | Lim dim (mắt hé rất nhỏ) | buon_ngu | 100.0% | phai co: drowsy ✅ | 0 | 0.01 | ✅ |
| 1 | TC05 | Quay đầu sang TRÁI, mắt mở | nhin_cho_khac | 100.0% | khong duoc co ❌ | 1 | - | ❌ |
| 1 | TC06 | Quay đầu sang PHẢI, mắt mở | nhin_cho_khac | 100.0% | khong duoc co ❌ | 1 | - | ❌ |
| 1 | TC07 | Cúi nhìn xuống (như xem điện thoại), mắt mở | tinh_tao | 98.7% | khong duoc co ❌ | 1 | - | ❌ |
| 1 | TC08 | NGÁP (há miệng to, giữ 3-4 giây) | ngap | 100.0% | khong duoc co ✅ | 0 | - | ✅ |
| 1 | TC09 | Nói chuyện / cười tự nhiên | tinh_tao | 83.5% | khong duoc co ❌ | 2 | - | ❌ |
| 1 | TC10 | Gật gù + nhắm mắt (như ngủ gật) | buon_ngu | 100.0% | phai co: drowsy ✅ | 0 | 0.03 | ✅ |
| 1 | TC11 | Rời khỏi khung hình (che camera/đứng dậy) | khong_thay_mat | 100.0% | phai co: no_face ✅ | 0 | 0.63 | ✅ |

## Precision / Recall / F1 theo trang thai

| Trang thai | So frame | Precision | Recall | F1 |
|---|---|---|---|---|
| khong_thay_mat | 106 | 100.0% | 100.0% | 100.0% |
| tinh_tao | 1082 | 100.0% | 95.1% | 97.5% |
| buon_ngu | 329 | 86.1% | 100.0% | 92.5% |
| ngap | 103 | 100.0% | 100.0% | 100.0% |
| nhin_cho_khac | 296 | 100.0% | 100.0% | 100.0% |

## Ma tran nham lan (hang = thuc te, cot = app du doan)

| thuc_te \ du_doan | khong_thay_mat | tinh_tao | buon_ngu | ngap | nhin_cho_khac |
|---|---|---|---|---|---|
| khong_thay_mat | 106 | 0 | 0 | 0 | 0 |
| tinh_tao | 0 | 1029 | 53 | 0 | 0 |
| buon_ngu | 0 | 0 | 329 | 0 | 0 |
| ngap | 0 | 0 | 0 | 103 | 0 |
| nhin_cho_khac | 0 | 0 | 0 | 0 | 296 |

## Nhan dien tai xe

- Ky vong: **le_anh_tu**
- So lan nhan dien: 81, dung: 25 (**30.9%**)
