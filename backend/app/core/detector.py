"""Bo quyet dinh trang thai (dung chung cho app.py va evaluate.py).

Dau vao moi frame: vector n da normalize [ear_n, mar, dpitch, roll, yaw, blink, jaw].
Dau ra: trang thai hien thi da LAM MUOT + muc canh bao.

Cac co che phan hoi nhanh (< 1.5s) nhung van chong "nhay chu":
  - smooth_frames : so frame bo phieu cho trang thai hien thi (mac dinh 10 ~ 0.4s)
  - switch_ratio  : trang thai moi phai chiem >= ty le nay trong cua so moi duoc doi
  - hysteresis yaw: vao "nhin cho khac" o yaw_thresh, thoat o 0.8 * yaw_thresh
  - release_after : mat mo lai < release_after giay thi chua huy dem thoi gian nham mat
  - yawn_after    : mieng ha to lien tuc >= yawn_after giay -> xac nhan ngap & canh bao
  - hold_alert    : canh bao da bat thi giu toi thieu hold_alert giay
"""
import collections
import os

import joblib
import numpy as np

from . import features as F

FI = F.FI
NO_FACE, ALERT, DROWSY, YAWN, AWAY = -1, 0, 1, 2, 3
STATE_NAMES = {NO_FACE: "khong_thay_mat", ALERT: "tinh_tao", DROWSY: "buon_ngu",
               YAWN: "ngap", AWAY: "nhin_cho_khac"}
MIN_WIN = 15  # du ~0.5s frame la bat dau du doan cua so (khong cho du 45 frame)


def rule_predict(f, blink_thresh=F.BLINK_CLOSED):
    """Luat dua tren model co san cua MediaPipe (khi chua train model rieng)."""
    if f[FI["away_frac"]] > 0.35:
        return ALERT
    if f[FI["jaw_frac"]] > 0.45 or (f[FI["yawn_frac"]] > 0.45 and f[FI["jaw_max"]] > 0.32):
        return YAWN        # mieng ha to keo dai -> ngap, khong phai noi chuyen
    if f[FI["blink_closed_frac"]] > 0.55:
        return DROWSY      # mat nham phan lon thoi gian trong cua so
    if f[FI["pitch_mean"]] < -0.13 and (
            f[FI["blink_closed_frac"]] > 0.30 or f[FI["blink_mean"]] > blink_thresh * 0.8):
        return DROWSY      # gat dau + mat nham / lim dim ro
    return ALERT


def load_model(model_window="model_window.joblib", model_frame="model_frame.joblib"):
    """-> (mode, model). mode in {'window', 'frame', 'rule'}."""
    for m, path, nfeat in (("window", model_window, len(F.FEATURE_NAMES)),
                           ("frame", model_frame, len(F.FRAME_FEATURES))):
        if path and os.path.exists(path):
            mdl = joblib.load(path)["model"]
            if getattr(mdl, "n_features_in_", nfeat) != nfeat:
                print(f"Bo qua {path}: model cu (khac bo dac trung) -> hay chay lai train.py")
                continue
            # Model luu tu train.py voi n_jobs=-1; khi du doan TUNG mau, chi phi chia luong
            # lon hon tinh toan (~45 ms/lan) -> chay 1 luong nhanh hon ~4-5 lan.
            if hasattr(mdl, "n_jobs"):
                mdl.n_jobs = 1
            return m, mdl
    return "rule", None


def add_detector_args(ap):
    """Them cac tham so cua bo quyet dinh vao argparse (dung chung app/evaluate)."""
    ap.add_argument("--model-window", default="model_window.joblib")
    ap.add_argument("--model-frame", default="model_frame.joblib")
    ap.add_argument("--warn-after", type=float, default=1.0, help="giay mat nham -> canh bao nhe")
    ap.add_argument("--alarm-after", type=float, default=2.0, help="giay mat nham -> bao dong manh")
    ap.add_argument("--yawn-after", type=float, default=1.0,
                    help="giay ha mieng to lien tuc -> xac nhan dang ngap & canh bao")
    ap.add_argument("--blink-thresh", type=float, default=F.BLINK_CLOSED,
                    help="diem nham mat > nguong nay = mat nham (mac dinh 0.5)")
    ap.add_argument("--open-veto", type=float, default=0.25,
                    help="diem nham mat TB < nguong nay = mat MO ro -> bo canh bao buon ngu cua model")
    ap.add_argument("--yaw-thresh", type=float, default=F.YAW_AWAY,
                    help="|yaw| > nguong nay = dang quay mat")
    ap.add_argument("--distract-after", type=float, default=2.0,
                    help="giay quay mat lien tuc -> nhac nhin ve phia truoc (0 = tat)")
    ap.add_argument("--no-face-after", type=float, default=1.5,
                    help="giay khong thay khuon mat -> canh bao")
    ap.add_argument("--smooth-frames", type=int, default=10,
                    help="so frame lam muot trang thai hien thi (mac dinh 10 ~ 0.4s)")
    ap.add_argument("--switch-ratio", type=float, default=0.6,
                    help="trang thai moi phai chiem ty le nay trong cua so moi duoc doi")
    ap.add_argument("--release-after", type=float, default=0.4,
                    help="mat mo lai ngan hon so giay nay thi van tinh la dang nham")
    ap.add_argument("--hold-alert", type=float, default=1.5,
                    help="canh bao da bat thi giu toi thieu so giay nay")
    return ap


class Detector:
    def __init__(self, mode, model, cfg):
        self.mode, self.model, self.c = mode, model, cfg
        self.reset()

    def reset(self):
        self.win = collections.deque(maxlen=F.WIN)
        self.vote = collections.deque(maxlen=7)
        self.blink_hist = collections.deque(maxlen=8)
        self.mouth_hist = collections.deque(maxlen=8)
        self.status_hist = collections.deque(maxlen=max(1, self.c.smooth_frames))
        self.status = ALERT
        self.away_state = False
        self.bad_since = self.last_bad = self.eye_closed_since = None
        self.yawn_since = self.last_yawn_open = None
        self.away_since = self.no_face_since = None
        self.level, self.etype, self.level_until = 0, "drowsy", 0.0
        self.pred, self.conf, self.conf_disp = ALERT, 0.0, 0.0
        self.disp_n = None

    # ── Lam muot trang thai hien thi: chi doi khi trang thai moi ap dao ──
    def _smooth_status(self, raw_status):
        self.status_hist.append(raw_status)
        cand, cnt = collections.Counter(self.status_hist).most_common(1)[0]
        if cand != self.status and cnt >= self.c.switch_ratio * len(self.status_hist):
            self.status = cand
        return self.status

    def _set_level(self, new_level, etype, now):
        """Canh bao da bat thi giu toi thieu hold_alert giay (khong chop tat)."""
        if new_level > 0:
            if new_level > self.level or (new_level == self.level and etype == self.etype) or now >= self.level_until:
                self.level, self.etype = new_level, etype
                self.level_until = now + self.c.hold_alert
        elif now >= self.level_until:
            self.level = 0

    def no_face(self, now):
        self.no_face_since = self.no_face_since or now
        nf_dur = now - self.no_face_since
        # Chi xoa lich su khi mat khuon mat that su (> 0.5s), tranh 1 frame nhiễu reset bo dem
        if nf_dur > 0.5:
            self.win.clear(); self.vote.clear()
            self.blink_hist.clear(); self.mouth_hist.clear()
            self.away_state = False
            self.bad_since = self.last_bad = self.eye_closed_since = None
            self.yawn_since = self.last_yawn_open = self.away_since = None
            self.pred, self.conf = ALERT, 0.0
            self.disp_n = None
        no_face_after = getattr(self.c, "no_face_after", 1.5)
        lvl = 1 if nf_dur >= no_face_after else 0
        self._set_level(lvl, "no_face", now)
        status = self._smooth_status(NO_FACE) if nf_dur > 0.25 else self.status
        return {"status": status, "raw_status": NO_FACE, "level": self.level,
                "etype": self.etype, "conf": self.conf_disp, "yawn": False, "closed": False}

    def update(self, n, now):
        c = self.c
        yawn_after = getattr(c, "yawn_after", 1.0)
        self.no_face_since = None
        self.disp_n = n.copy() if self.disp_n is None else 0.75 * self.disp_n + 0.25 * n

        # Hysteresis goc quay dau
        thr = c.yaw_thresh * (0.8 if self.away_state else 1.0)
        self.away_state = abs(n[4]) > thr
        away = self.away_state

        self.blink_hist.append(n[5])
        self.mouth_hist.append((n[1], n[6]))
        blink_avg = float(np.mean(self.blink_hist))
        mar_avg = float(np.mean([x[0] for x in self.mouth_hist]))
        jaw_avg = float(np.mean([x[1] for x in self.mouth_hist]))

        # Theo doi thoi diem bat dau nham mat that su (khong bi tre boi bo trung binh)
        if n[5] > c.blink_thresh * 0.9:
            self.eye_closed_since = self.eye_closed_since or now
        elif blink_avg < c.blink_thresh * 0.7:
            self.eye_closed_since = None

        # 1) Model rieng / luat MediaPipe
        pred, conf = ALERT, 1.0 - max(blink_avg, jaw_avg)
        if self.mode == "frame":
            proba = self.model.predict_proba([n])[0]
            self.vote.append(int(self.model.classes_[proba.argmax()]))
            pred = collections.Counter(self.vote).most_common(1)[0][0]
            conf = float(np.mean([v == pred for v in self.vote]))
        else:
            self.win.append(n)
            if len(self.win) >= MIN_WIN:
                f = F.window_features(np.array(self.win))
                if self.mode == "window":
                    proba = self.model.predict_proba([f])[0]
                    pred, conf = int(self.model.classes_[proba.argmax()]), float(proba.max())
                else:
                    pred, conf = rule_predict(f, c.blink_thresh), 1.0
        self.pred, self.conf = pred, conf

        # 2) Xu ly NGAP bang MediaPipe + Model (bat nhanh ~1s, nhả ngay khi khép miệng)
        mouth_open = ((n[6] >= F.JAW_OPEN)
                      or (n[6] >= 0.30 and n[1] >= F.MAR_YAWN)
                      or (n[1] >= 0.52))
        mouth_open_avg = ((jaw_avg >= F.JAW_OPEN * 0.92)
                          or (jaw_avg >= 0.28 and mar_avg >= F.MAR_YAWN * 0.95))

        if mouth_open or mouth_open_avg:
            self.yawn_since = self.yawn_since or now
            self.last_yawn_open = now
        elif self.last_yawn_open is not None and now - self.last_yawn_open > 0.35:
            self.yawn_since = self.last_yawn_open = None

        yawn_dur = (now - self.yawn_since) if self.yawn_since is not None else 0.0

        # Phu quyet NGAP khi mieng da khep hoac chi mo nhe khi noi chuyen
        if pred == YAWN and jaw_avg < 0.28 and mar_avg < 0.35 and not mouth_open:
            pred, conf = ALERT, float(1.0 - jaw_avg)
        elif yawn_dur >= yawn_after:
            # MediaPipe xac nhan ha mieng to lien tuc >= yawn_after giay -> NGAP
            prev_conf = conf if pred == YAWN else 0.0
            pred = YAWN
            conf = float(max(prev_conf, min(1.0, max(jaw_avg, mar_avg) * 1.3)))

        # 3) Ket hop MediaPipe cho BUON NGU & QUAY MAT
        if pred == DROWSY and blink_avg < c.open_veto and n[2] > -0.15:
            pred = ALERT

        new_level, etype = 0, "drowsy"
        if away:
            self.away_since = self.away_since or now
            if pred == DROWSY:
                pred = ALERT
            if c.distract_after > 0 and now - self.away_since >= c.distract_after:
                new_level, etype = 1, "distracted"
        else:
            self.away_since = None
            # Khong ep buon ngu khi dang ngap (ngap thuong nheo mat tu nhien)
            actively_yawning = (pred == YAWN) or mouth_open or (jaw_avg >= F.JAW_OPEN * 0.9)
            eyes_drowsy = ((blink_avg > c.blink_thresh)
                           or (n[2] < -0.13 and blink_avg > c.blink_thresh * 0.72))
            if not actively_yawning and eyes_drowsy:
                pred = DROWSY
                conf = float(max(conf if self.pred == DROWSY else 0.0, blink_avg))

        # 4) Dem thoi gian nham mat & dat muc canh bao (uu tien: drowsy > yawn > distracted)
        if pred == DROWSY:
            self.bad_since = self.bad_since or self.eye_closed_since or now
            self.last_bad = now
        elif self.last_bad is not None and now - self.last_bad > c.release_after:
            self.bad_since = self.last_bad = None

        if self.bad_since is not None:
            dur = now - self.bad_since
            lvl = 2 if dur >= c.alarm_after else 1 if dur >= c.warn_after else 0
            if lvl:
                new_level, etype = lvl, "drowsy"

        raw_status = AWAY if (away and pred != YAWN) else pred
        status = self._smooth_status(raw_status)

        if new_level == 0 and (status == YAWN or (pred == YAWN and yawn_dur >= yawn_after)):
            new_level, etype = 1, "yawn"

        self._set_level(new_level, etype, now)
        self.conf_disp = 0.75 * self.conf_disp + 0.25 * conf
        return {"status": status, "raw_status": raw_status, "level": self.level,
                "etype": self.etype, "conf": self.conf_disp,
                "yawn": status == YAWN, "closed": blink_avg > c.blink_thresh}
