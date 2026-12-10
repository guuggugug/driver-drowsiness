# BAO CAO KIEM THU

Ho so: le_anh_tu | Che do: window+MediaPipe | Dieu kien: binh_thuong | smooth=10 switch=0.6 blink=0.5 yaw=0.25 warn=1.0s alarm=2.0s

## Tong ket

| Chi so | Gia tri |
|---|---|
| Do chinh xac theo frame (sau thoi gian chuyen) | **88.4%** |
| Ty le phat hien canh bao dung (kich ban phai canh bao) | **100.0%** |
| So lan bao NHAM buon ngu (kich ban khong buon ngu) | **7** |
| Bao nham / phut | 5.59 |
| Do tre canh bao buon ngu trung binh (giay) | 0.03 |
| So kich ban dat / tong | 6 / 11 |
| Tong so frame cham diem | 1973 |

## Theo tung kich ban

| Lan | Ma | Kich ban | Ky vong | Chinh xac frame | Canh bao | Bao nham | Tre (s) | Dat |
|---|---|---|---|---|---|---|---|---|
| 1 | TC01 | Nhìn thẳng, mắt mở bình thường | tinh_tao | 100.0% | khong duoc co ✅ | 0 | - | ✅ |
| 1 | TC02 | Chớp mắt bình thường, liên tục | tinh_tao | 64.6% | khong duoc co ❌ | 4 | - | ❌ |
| 1 | TC03 | NHẮM MẮT hoàn toàn và giữ nguyên | buon_ngu | 100.0% | phai co: drowsy ✅ | 0 | 0.02 | ✅ |
| 1 | TC04 | Lim dim (mắt hé rất nhỏ) | buon_ngu | 100.0% | phai co: drowsy ✅ | 0 | 0.02 | ✅ |
| 1 | TC05 | Quay đầu sang TRÁI, mắt mở | nhin_cho_khac | 100.0% | khong duoc co ❌ | 1 | - | ❌ |
| 1 | TC06 | Quay đầu sang PHẢI, mắt mở | nhin_cho_khac | 63.5% | khong duoc co ✅ | 0 | - | ❌ |
| 1 | TC07 | Cúi nhìn xuống (như xem điện thoại), mắt mở | tinh_tao | 64.0% | khong duoc co ❌ | 1 | - | ❌ |
| 1 | TC08 | NGÁP (há miệng to, giữ 3-4 giây) | ngap | 100.0% | khong duoc co ❌ | 1 | - | ❌ |
| 1 | TC09 | Nói chuyện / cười tự nhiên | tinh_tao | 96.6% | khong duoc co ✅ | 0 | - | ✅ |
| 1 | TC10 | Gật gù + nhắm mắt (như ngủ gật) | buon_ngu | 100.0% | phai co: drowsy ✅ | 0 | 0.05 | ✅ |
| 1 | TC11 | Rời khỏi khung hình (che camera/đứng dậy) | khong_thay_mat | 100.0% | phai co: no_face ✅ | 0 | 0.40 | ✅ |

## Precision / Recall / F1 theo trang thai

| Trang thai | So frame | Precision | Recall | F1 |
|---|---|---|---|---|
| khong_thay_mat | 107 | 100.0% | 100.0% | 100.0% |
| tinh_tao | 1130 | 94.6% | 84.5% | 89.3% |
| buon_ngu | 338 | 65.9% | 100.0% | 79.4% |
| ngap | 102 | 100.0% | 100.0% | 100.0% |
| nhin_cho_khac | 296 | 100.0% | 81.8% | 90.0% |

## Ma tran nham lan (hang = thuc te, cot = app du doan)

| thuc_te \ du_doan | khong_thay_mat | tinh_tao | buon_ngu | ngap | nhin_cho_khac |
|---|---|---|---|---|---|
| khong_thay_mat | 107 | 0 | 0 | 0 | 0 |
| tinh_tao | 0 | 955 | 175 | 0 | 0 |
| buon_ngu | 0 | 0 | 338 | 0 | 0 |
| ngap | 0 | 0 | 0 | 102 | 0 |
| nhin_cho_khac | 0 | 54 | 0 | 0 | 242 |

## Nhan dien tai xe

- Ky vong: **le_anh_tu**
- So lan nhan dien: 81, dung: 81 (**100.0%**)
