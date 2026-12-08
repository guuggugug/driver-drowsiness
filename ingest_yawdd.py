"""Nap dataset video YawDD (gồm cả 2 thu muc Mirror va Dash) vao monitor.db de train phat hien ngap.

Cau truc thu muc YawDD tieu chuan (vd C:/Users/tule/Downloads/archive):
  - Mirror/.../*.avi : Moi nguoi co cac video Normal, Talking, Yawning, TalkingYawning (goc guong chieu hau).
  - Dash/.../*.avi   : Moi nguoi co 1 video quay THANG truoc mat (giong webcam), gom Normal -> Talking -> Yawning.

Vi trong video Yawning (hoac Dash), tai xe chi ngap vai giay con lai la lai xe binh thuong/noi chuyen,
script dung MediaPipe blendshape (jawOpen + MAR) de TU DONG cat dung cac doan dang ngap that su (nhan 2)
va cac doan lai xe / noi chuyen binh thuong (nhan 0), tranh gan nhan sai cho cac frame ngam mieng.

Cach dung:
    python ingest_yawdd.py --root "C:/Users/tule/Downloads/archive" --dry-run
    python ingest_yawdd.py --root "C:/Users/tule/Downloads/archive"
    python ingest_yawdd.py --root "C:/Users/tule/Downloads/archive" --only-dash
    python train.py
"""
import argparse
import concurrent.futures
import os
import re
import time

import cv2
import numpy as np

import db
import features as F

VID_EXT = {".avi", ".mp4", ".mov", ".mkv"}
_WORKER_TRACKER = None


def _init_worker():
    global _WORKER_TRACKER
    _WORKER_TRACKER = F.FaceTracker()


def find_videos(root):
    out = []
    for dp, _, fns in os.walk(root):
        for fn in sorted(fns):
            if os.path.splitext(fn)[1].lower() in VID_EXT:
                out.append(os.path.join(dp, fn))
    return out


def parse_video_info(path):
    """Tra ve dict {'subset': 'dash'|'mirror', 'subj': 'F1'|'M1'..., 'action': 'normal'|'talking'|'yawning'|'mixed', 'stem': ...}"""
    norm_p = path.replace("\\", "/").lower()
    fn = os.path.basename(path)
    stem = fn
    while stem.lower().endswith(".avi") or stem.lower().endswith(".mp4"):
        stem = os.path.splitext(stem)[0]
    stem = stem.strip()

    gender = "F" if "female" in norm_p or "female" in stem.lower() else "M"
    m = re.match(r"^(\d+)", stem)
    num = m.group(1) if m else "0"
    subj = f"{gender}{num}"

    if "/dash/" in norm_p:
        return {"subset": "dash", "subj": f"dash_{subj}", "action": "mixed", "stem": stem, "path": path}

    low = stem.lower()
    if "yawn" in low:
        action = "yawning"
    elif "talk" in low:
        action = "talking"
    else:
        action = "normal"
    return {"subset": "mirror", "subj": subj, "action": action, "stem": stem, "path": path}


def extract_video_raws(path, tracker, stride=1, max_frames=0):
    """Doc video -> (times_sec, raws_array) tren cac frame tim thay khuon mat."""
    cap = cv2.VideoCapture(path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    if fps < 5 or fps > 120:
        fps = 30.0
    ts, raws = [], []
    i = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if i % stride == 0:
            pts = tracker.landmarks(frame)
            if pts is not None:
                raws.append(F.raw_features(pts, tracker.extras))
                ts.append(i / fps)
                if max_frames and len(raws) >= max_frames:
                    break
        i += 1
    cap.release()
    if not raws:
        return np.array([]), np.empty((0, 7))
    return np.array(ts, dtype=float), np.array(raws, dtype=float)


def find_segments(mask, ts, min_dur=0.8, merge_gap=0.35, min_len=20):
    """Tim cac doan (start_idx, end_idx) lien tuc ma mask=True, gop cac khe ngan <= merge_gap giay."""
    idx = np.flatnonzero(mask)
    if len(idx) == 0:
        return []
    raw_segs = []
    s = p = int(idx[0])
    for k in idx[1:]:
        k = int(k)
        if k == p + 1 or (ts[k] - ts[p]) <= merge_gap:
            p = k
        else:
            raw_segs.append((s, p))
            s = p = k
    raw_segs.append((s, p))
    return [(a, b) for a, b in raw_segs if (ts[b] - ts[a]) >= min_dur and (b - a + 1) >= min_len]


def _process_one(task):
    """Xu ly 1 video trong worker -> tra ve danh sach segment [(kind, ts, norms, label), ...] va log."""
    v, stride, max_normal_frames = task
    tracker = _WORKER_TRACKER or F.FaceTracker()
    subj, action, stem = v["subj"], v["action"], v["stem"]

    if v["subset"] == "mirror":
        kind_base = f"yawdd:{subj}:{action}:{stem}"
        max_f = max_normal_frames if action in ("normal", "talking") else 0
        ts, raws = extract_video_raws(v["path"], tracker, stride=stride, max_frames=max_f)
        if len(raws) < 25:
            return [], f"{stem}: qua it frame thay mat ({len(raws)}), bo qua"

        if action in ("normal", "talking"):
            base = F.calibrate_from(raws)
            norms = np.array([F.normalize(r, base) for r in raws])
            return [(kind_base, ts, norms, 0)], f"{kind_base} -> {action}(0): {len(norms)} frames"
        else:
            calm = raws[(raws[:, 6] < 0.18) & (raws[:, 1] < 0.25)]
            base = F.calibrate_from(calm if len(calm) >= 15 else raws)
            norms = np.array([F.normalize(r, base) for r in raws])
            yawn_mask = (norms[:, 6] >= F.JAW_OPEN) | (norms[:, 1] >= F.MAR_YAWN)
            segs = find_segments(yawn_mask, ts, min_dur=0.8, merge_gap=0.35, min_len=20)
            out = [(f"{kind_base}#{si}", ts[a:b + 1], norms[a:b + 1], 2) for si, (a, b) in enumerate(segs)]
            nf = sum(len(x[2]) for x in out)
            return out, f"{kind_base} -> yawn(2): {len(segs)} doan ({nf} frames)"

    else:  # dash
        kind_y = f"yawdd:{subj}:yawning:{stem}"
        kind_n = f"yawdd:{subj}:normal:{stem}"
        ts, raws = extract_video_raws(v["path"], tracker, stride=stride, max_frames=0)
        if len(raws) < 45:
            return [], f"[Dash] {stem}: qua it frame ({len(raws)}), bo qua"

        calm = raws[(raws[:, 6] < 0.16) & (raws[:, 1] < 0.24)]
        base = F.calibrate_from(calm if len(calm) >= 20 else raws)
        norms = np.array([F.normalize(r, base) for r in raws])

        yawn_mask = (norms[:, 6] >= F.JAW_OPEN) | (norms[:, 1] >= F.MAR_YAWN)
        y_segs = find_segments(yawn_mask, ts, min_dur=1.0, merge_gap=0.4, min_len=25)

        near_yawn = np.zeros(len(ts), dtype=bool)
        for a, b in y_segs:
            near_yawn |= (ts >= ts[a] - 1.2) & (ts <= ts[b] + 1.2)

        alert_mask = (~near_yawn) & (norms[:, 6] < 0.30) & (norms[:, 1] < 0.36)
        a_segs = find_segments(alert_mask, ts, min_dur=2.0, merge_gap=0.25, min_len=F.WIN)

        out = []
        saved_y = saved_a = 0
        for si, (a, b) in enumerate(y_segs):
            seg_n = norms[a:b + 1]
            out.append((f"{kind_y}#{si}", ts[a:b + 1], seg_n, 2))
            saved_y += len(seg_n)

        budget = max_normal_frames
        for si, (a, b) in enumerate(a_segs):
            if budget <= 0:
                break
            end_b = min(b + 1, a + budget)
            if end_b - a >= F.WIN:
                seg_n = norms[a:end_b]
                out.append((f"{kind_n}#{si}", ts[a:end_b], seg_n, 0))
                saved_a += len(seg_n)
                budget -= len(seg_n)

        return out, f"[Dash] {stem}: yawn={len(y_segs)} doan ({saved_y}f), alert/talk={saved_a}f"


def save_segment(con, user_id, kind, ts, norms, label):
    sid = db.new_session(con, user_id, kind)
    t0 = time.time()
    rows = [db.sample_row(sid, t0 + float(t), n, label) for t, n in zip(ts, norms)]
    db.add_samples(con, rows)
    db.end_session(con, sid)
    return len(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, help="Thu muc goc YawDD (chua Dash va/hoac Mirror)")
    ap.add_argument("--dry-run", action="store_true", help="Chi thong ke video, khong nap DB")
    ap.add_argument("--only-dash", action="store_true", help="Chi nap thu muc Dash (goc quay thang giong webcam)")
    ap.add_argument("--only-mirror", action="store_true", help="Chi nap thu muc Mirror")
    ap.add_argument("--rebuild", action="store_true", help="Xoa du lieu yawdd cu trong DB va nap lai tu dau")
    ap.add_argument("--stride", type=int, default=1, help="Buoc nhay frame (mac dinh 1 = giu nguyen 30 FPS)")
    ap.add_argument("--max-normal-frames", type=int, default=450,
                    help="Gioi han so frame moi video Normal/Talking de can bang du lieu")
    ap.add_argument("--workers", type=int, default=max(1, min(8, (os.cpu_count() or 4) // 2)),
                    help="So tien trinh xu ly song song")
    args = ap.parse_args()

    vids = [parse_video_info(p) for p in find_videos(args.root)]
    if args.only_dash:
        vids = [v for v in vids if v["subset"] == "dash"]
    elif args.only_mirror:
        vids = [v for v in vids if v["subset"] == "mirror"]

    if not vids:
        raise SystemExit(f"Khong tim thay video nao trong: {args.root}")

    by_sub = {}
    for v in vids:
        key = (v["subset"], v["action"])
        by_sub[key] = by_sub.get(key, 0) + 1
    print(f"Tim thay {len(vids)} video trong {args.root}:", flush=True)
    for (subset, action), cnt in sorted(by_sub.items()):
        print(f"  - {subset:6s} | {action:8s} : {cnt} video", flush=True)

    if args.dry_run:
        return

    con = db.connect()
    user = db.get_user(con, "yawdd_dataset")

    if args.rebuild:
        old_sids = [r[0] for r in con.execute("SELECT id FROM sessions WHERE user_id=?", (user["id"],))]
        if old_sids:
            con.executemany("DELETE FROM samples WHERE session_id=?", [(s,) for s in old_sids])
            con.executemany("DELETE FROM sessions WHERE id=?", [(s,) for s in old_sids])
            con.commit()
            print(f"Da xoa {len(old_sids)} phien yawdd cu.", flush=True)

    existing_kinds = {r[0] for r in con.execute("SELECT kind FROM sessions WHERE user_id=?", (user["id"],))}

    def is_done(v):
        if v["subset"] == "mirror":
            p = f"yawdd:{v['subj']}:{v['action']}:{v['stem']}"
            return any(k == p or k.startswith(p + "#") for k in existing_kinds)
        py = f"yawdd:{v['subj']}:yawning:{v['stem']}"
        pn = f"yawdd:{v['subj']}:normal:{v['stem']}"
        return any(k.startswith(py + "#") or k.startswith(pn + "#") for k in existing_kinds)

    todo = [v for v in vids if not is_done(v)]
    skipped = len(vids) - len(todo)
    print(f"Bo qua {skipped} video da co trong DB. Can xu ly {len(todo)} video voi {args.workers} workers...",
          flush=True)
    if not todo:
        return

    # Dam bao model face_landmarker.task da duoc tai san truoc khi mo nhieu worker
    _ = F.FaceTracker()

    t_start = time.time()
    total_alert = total_yawn = 0
    tasks = [(v, args.stride, args.max_normal_frames) for v in todo]

    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers, initializer=_init_worker) as ex:
        for i, (segs, msg) in enumerate(ex.map(_process_one, tasks), 1):
            for kind, ts, norms, label in segs:
                n = save_segment(con, user["id"], kind, ts, norms, label)
                if label == 2:
                    total_yawn += n
                else:
                    total_alert += n
            print(f"[{i}/{len(todo)}] {msg}", flush=True)

    dt = time.time() - t_start
    print(f"\nHOAN TAT sau {dt:.1f}s | Da bo qua: {skipped} video | "
          f"Them moi: alert={total_alert} frames, yawn={total_yawn} frames.", flush=True)


if __name__ == "__main__":
    main()
