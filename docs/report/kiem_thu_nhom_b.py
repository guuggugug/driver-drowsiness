"""Tro ly kiem thu NHOM B (TC-12 den TC-22) - cong cu noi bo, khong thuoc he thong.

Chay tu thu muc du an:
    .venv\\Scripts\\python.exe docs\\report\\kiem_thu_nhom_b.py

Script dan tung kich ban: in huong dan, tu chay lenh, tu kiem tra CSDL truoc/sau,
tu do CPU/RAM (TC-21), roi ghi ket qua vao eval_results/nhom_b_ketqua.json va
eval_results/nhom_b_ketqua.md. Co the chay nhieu lan; ket qua cu duoc giu lai.
"""
import ctypes
import ctypes.wintypes as wt
import datetime
import json
import os
import re
import sqlite3
import subprocess
import sys
import threading
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
PY = str(ROOT / ".venv" / "Scripts" / "python.exe")
DB = ROOT / "monitor.db"
OUT_JSON = ROOT / "eval_results" / "nhom_b_ketqua.json"
OUT_MD = ROOT / "eval_results" / "nhom_b_ketqua.md"
TEST_USERS = ("tv_test", "tv_rong", "tu_ban_sao")
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


# ─── Tien ich ────────────────────────────────────────────────────────────────
def q(sql, params=()):
    con = sqlite3.connect(DB, timeout=5)
    try:
        return con.execute(sql, params).fetchall()
    finally:
        con.close()


def ask(msg, default=""):
    s = input(f"{msg}{f' [{default}]' if default else ''}: ").strip()
    return s or default


def yes(msg):
    return ask(msg + " (c/k)", "c").lower().startswith("c")


def pause(msg="Nhan Enter khi san sang..."):
    input(f"\n>>> {msg}")


def run(args, note=""):
    """Chay lenh, in truc tiep ra man hinh va thu lai toan bo dau ra."""
    print(f"\n--- Dang chay: {' '.join(args)} {note}")
    env = dict(os.environ, PYTHONUNBUFFERED="1", PYTHONIOENCODING="utf-8")
    p = subprocess.Popen(args, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         text=True, encoding="utf-8", errors="replace", env=env)
    lines = []
    for line in p.stdout:
        lines.append(line)
        print("   | " + line, end="")
    p.wait()
    return p.returncode, "".join(lines), p


def max_monitor_sid():
    return q("SELECT COALESCE(MAX(id),0) FROM sessions WHERE kind='monitor'")[0][0]


def baselines():
    return {r[0]: r[1:] for r in q("SELECT name, base_ear, base_pitch, base_blink FROM users")}


def face_count(name):
    return q("SELECT COUNT(*) FROM faces f JOIN users u ON u.id=f.user_id WHERE u.name=?", (name,))[0][0]


def identified(out):
    m = re.search(r"Tai xe: (\S+)", out)
    return m.group(1) if m else None


# ─── Do CPU / RAM bang Windows API (khong can psutil) ───────────────────────
class _PMC(ctypes.Structure):
    _fields_ = [("cb", wt.DWORD), ("PageFaultCount", wt.DWORD), ("PeakWorkingSetSize", ctypes.c_size_t),
                ("WorkingSetSize", ctypes.c_size_t), ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPagedPoolUsage", ctypes.c_size_t), ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                ("QuotaNonPagedPoolUsage", ctypes.c_size_t), ("PagefileUsage", ctypes.c_size_t),
                ("PeakPagefileUsage", ctypes.c_size_t)]


class _PE32(ctypes.Structure):
    _fields_ = [("dwSize", wt.DWORD), ("cntUsage", wt.DWORD), ("th32ProcessID", wt.DWORD),
                ("th32DefaultHeapID", ctypes.c_void_p), ("th32ModuleID", wt.DWORD), ("cntThreads", wt.DWORD),
                ("th32ParentProcessID", wt.DWORD), ("pcPriClassBase", ctypes.c_long), ("dwFlags", wt.DWORD),
                ("szExeFile", ctypes.c_wchar * 260)]


_k32 = ctypes.windll.kernel32
_psapi = ctypes.windll.psapi
_k32.OpenProcess.restype = wt.HANDLE
_k32.OpenProcess.argtypes = [wt.DWORD, wt.BOOL, wt.DWORD]
_k32.CreateToolhelp32Snapshot.restype = wt.HANDLE
_k32.CreateToolhelp32Snapshot.argtypes = [wt.DWORD, wt.DWORD]
_k32.Process32FirstW.argtypes = [wt.HANDLE, ctypes.c_void_p]
_k32.Process32NextW.argtypes = [wt.HANDLE, ctypes.c_void_p]
_k32.CloseHandle.argtypes = [wt.HANDLE]
_k32.GetProcessTimes.argtypes = [wt.HANDLE] + [ctypes.POINTER(wt.FILETIME)] * 4
_psapi.GetProcessMemoryInfo.argtypes = [wt.HANDLE, ctypes.c_void_p, wt.DWORD]


def _tree(pid):
    """pid va moi tien trinh con chau (vi python.exe cua .venv co the la trinh khoi chay)."""
    snap = _k32.CreateToolhelp32Snapshot(0x2, 0)
    pe = _PE32(); pe.dwSize = ctypes.sizeof(_PE32)
    parent = {}
    ok = _k32.Process32FirstW(snap, ctypes.byref(pe))
    while ok:
        parent[pe.th32ProcessID] = pe.th32ParentProcessID
        ok = _k32.Process32NextW(snap, ctypes.byref(pe))
    _k32.CloseHandle(snap)
    out, frontier = {pid}, {pid}
    while frontier:
        frontier = {c for c, par in parent.items() if par in frontier and c not in out}
        out |= frontier
    return out


def _usage(pids):
    cpu, ram = 0, 0
    for pid in pids:
        h = _k32.OpenProcess(0x1000 | 0x0010, False, pid)
        if not h:
            continue
        c, e, k, u = wt.FILETIME(), wt.FILETIME(), wt.FILETIME(), wt.FILETIME()
        if _k32.GetProcessTimes(h, ctypes.byref(c), ctypes.byref(e), ctypes.byref(k), ctypes.byref(u)):
            cpu += ((k.dwHighDateTime << 32) | k.dwLowDateTime) + ((u.dwHighDateTime << 32) | u.dwLowDateTime)
        m = _PMC(); m.cb = ctypes.sizeof(_PMC)
        if _psapi.GetProcessMemoryInfo(h, ctypes.byref(m), m.cb):
            ram += m.WorkingSetSize
        _k32.CloseHandle(h)
    return cpu / 1e7, ram / 2**20     # giay CPU, MB


def monitor(proc, seconds, samples):
    ncpu = os.cpu_count() or 1
    t0 = time.time(); last_c, last_t = None, None
    while proc.poll() is None and time.time() - t0 < seconds:
        c, r = _usage(_tree(proc.pid)); t = time.time()
        if last_c is not None and r > 0:
            samples.append((100 * (c - last_c) / ((t - last_t) * ncpu), r))
        last_c, last_t = c, t
        time.sleep(1)
    if proc.poll() is None:
        print("\a\n   >>> DA DU THOI GIAN DO. Hay chuyen sang cua so camera va nhan q de thoat. <<<\n")


# ─── Kich ban ────────────────────────────────────────────────────────────────
def tc12():
    print("TC-12 Dang ky khuon mat thanh cong. Ngoi truoc camera, lam theo 5 huong xoay dau trong 10 s, "
          "sau do nhin thang 8 s de hieu chinh.")
    pause()
    rc, out, _ = run([PY, "enroll.py", "--user", "tv_test"])
    n = face_count("tv_test")
    ver = q("SELECT base_ver FROM users WHERE name='tv_test'")
    ver = ver[0][0] if ver else None
    ok = rc == 0 and n >= 8 and ver == 3
    return ok, f"Luu {n} vec-to khuon mat; base_ver = {ver}; ma thoat {rc}"


def tc13():
    print("TC-13 Dang ky that bai khi khong thay mat. Hay LAY TAY CHE KIN CAMERA truoc khi nhan Enter "
          "va giu suot 10 s.")
    pause()
    rc, out, _ = run([PY, "enroll.py", "--user", "tv_rong"])
    n = face_count("tv_rong")
    ok = rc != 0 and "Chi lay duoc" in out and n == 0
    m = re.search(r"Chi lay duoc \d+ mau[^\n]*", out)
    return ok, f"{m.group(0) if m else 'Khong thay thong bao loi'}; so vec-to da luu = {n}"


def tc14():
    who = ask("TC-14 Ten nguoi DA dang ky se ngoi truoc camera", "le_anh_tu")
    print(f"Nguoi '{who}' se dang ky lai voi ten moi 'tu_ban_sao' (10 s xoay dau + 8 s hieu chinh).")
    pause()
    rc, out, _ = run([PY, "enroll.py", "--user", "tu_ban_sao"])
    m = re.search(r"giong tai xe '([^']+)'.*?diem ([0-9.]+)", out)
    ok = m is not None
    return ok, (f"Canh bao trung voi '{m.group(1)}', diem tuong dong {m.group(2)}" if m
                else "Khong xuat hien canh bao trung")


def tc15():
    who = ask("TC-15 Ten ho so cua nguoi se ngoi truoc camera", "le_anh_tu")
    print("Ung dung se nhan dien trong 3 s. Khi da vao man hinh giam sat, hay nhan q de thoat.")
    pause()
    rc, out, _ = run([PY, "app.py"])
    got = identified(out)
    return got == who, f"Ky vong '{who}', ung dung nhan la '{got}'"


def tc16():
    if not yes("TC-16 can mot nguoi CHUA dang ky. Co nguoi nay khong"):
        return None, "Bo qua: khong co nguoi chua dang ky"
    print("Nguoi chua dang ky ngoi truoc camera. Ung dung co the yeu cau hieu chinh 8 s cho ho so 'khach'. "
          "Khi vao man hinh giam sat (khung mat ghi 'Nguoi la'), nhan q.")
    pause()
    rc, out, _ = run([PY, "app.py"])
    ok = "KHONG nhan ra" in out
    return ok, f"Ung dung nhan la '{identified(out)}'"


def tc17():
    if not yes("TC-17 can HAI nguoi da dang ky va da hieu chinh. Co du khong"):
        return None, "Bo qua: chua co nguoi dang ky thu hai"
    a = ask("Ten ho so nguoi ngoi TRUOC")
    b = ask("Ten ho so nguoi ngoi SAU")
    before = max_monitor_sid()
    print(f"'{a}' ngoi truoc camera. Khoang 20 s sau khi vao man hinh giam sat, doi cho cho '{b}' "
          "va bam gio tu luc doi den luc ten tren khung mat doi. Sau do nhan q.")
    pause()
    rc, out, _ = run([PY, "app.py"])
    swapped = f"Doi tai xe: {a} -> {b}" in out
    rows = q("SELECT s.id, u.name, s.ended FROM sessions s JOIN users u ON u.id=s.user_id "
             "WHERE kind='monitor' AND s.id>? ORDER BY s.id", (before,))
    secs = ask("Thoi gian chuyen ho so ban bam duoc (giay)", "")
    ok = swapped and len(rows) >= 2 and all(r[2] for r in rows)
    return ok, (f"Thong bao doi ho so: {'co' if swapped else 'khong'}; so phien moi: {len(rows)} "
                f"({', '.join(r[1] for r in rows)}); moi phien deu dong: {all(r[2] for r in rows)}; "
                f"thoi gian chuyen do tay: {secs or 'khong ghi'} s")


def tc18():
    print("TC-18 Hieu chinh lai. Khi vao man hinh giam sat, nhan phim c, nhin thang 8 s, roi nhan q.")
    pause()
    before = baselines()
    rc, out, _ = run([PY, "app.py"])
    who = identified(out) or "khach"
    after = baselines()
    b0, b1 = before.get(who), after.get(who)
    changed = b0 is not None and b1 is not None and any(
        (x is None) != (y is None) or (x is not None and abs(x - y) > 1e-9) for x, y in zip(b0, b1))
    fmt = lambda b: "None" if b is None else ", ".join("None" if v is None else f"{v:.4f}" for v in b)
    return changed, f"Ho so '{who}': truoc ({fmt(b0)}) -> sau ({fmt(b1)})"


def tc19():
    print("TC-19 Ghi su kien. Khi vao man hinh giam sat, lan luot:\n"
          "  1) nham mat 3 s   2) quay mat sang ben 3 s   3) ngap 3 s   4) roi khoi khung hinh 3 s\n"
          "  (nghi 2-3 s mat mo nhin thang giua cac hanh dong), roi nhan q.")
    pause()
    before = max_monitor_sid()
    rc, out, _ = run([PY, "app.py"])
    ev = q("SELECT e.type, e.level FROM events e JOIN sessions s ON s.id=e.session_id "
           "WHERE s.kind='monitor' AND s.id>?", (before,))
    ended = q("SELECT COUNT(*), SUM(ended IS NOT NULL) FROM sessions WHERE kind='monitor' AND id>?", (before,))[0]
    have = {(t, l) for t, l in ev}
    need = {("drowsy", 1), ("drowsy", 2), ("distracted", 1), ("yawn", 1), ("no_face", 1)}
    ok = need <= have and ended[0] and ended[0] == ended[1]
    miss = sorted(need - have)
    return ok, (f"Su kien ghi duoc: {sorted(have)}; con thieu: {miss or 'khong'}; "
                f"phien da dong: {ended[1]}/{ended[0]}")


def tc20():
    print("TC-20 Che do chi dung luat. Khi vao man hinh giam sat, nham mat 3 s (phai co canh bao), roi nhan q.")
    pause()
    before = max_monitor_sid()
    rc, out, _ = run([PY, "app.py", "--model-window", "", "--model-frame", ""])
    rule = "CHI MediaPipe" in out
    drowsy = q("SELECT COUNT(*) FROM events e JOIN sessions s ON s.id=e.session_id "
               "WHERE s.kind='monitor' AND s.id>? AND e.type='drowsy'", (before,))[0][0]
    return rule and drowsy > 0, (f"Thong bao che do luat: {'co' if rule else 'khong'}; "
                                 f"so su kien buon ngu ghi duoc: {drowsy}")


def tc21():
    secs = int(ask("TC-21 Thoi gian do (giay)", "120"))
    print(f"Ngoi lam viec binh thuong truoc camera. Script tu do CPU va RAM trong {secs} s, "
          "se keu bip va bao khi du thoi gian; luc do nhan q trong cua so camera.")
    pause()
    env = dict(os.environ, PYTHONUNBUFFERED="1", PYTHONIOENCODING="utf-8")
    p = subprocess.Popen([PY, "app.py"], cwd=ROOT, env=env)
    samples = []
    time.sleep(8)                      # bo qua giai doan khoi dong, nhan dien, hieu chinh
    monitor(p, secs, samples)
    p.wait()
    smooth = yes("Ung dung co chay muot, khong dung hinh khong")
    if not samples:
        return False, "Khong do duoc mau tai nguyen"
    c = np.array([s[0] for s in samples]); r = np.array([s[1] for s in samples])
    return smooth, (f"{len(samples)} mau; CPU (% tong may, {os.cpu_count()} luong): TB {c.mean():.1f}%, "
                    f"cao nhat {c.max():.1f}%; RAM: TB {r.mean():.0f} MB, cao nhat {r.max():.0f} MB; "
                    f"nguoi kiem thu danh gia muot: {'co' if smooth else 'khong'}")


def tc22():
    res = []
    print("TC-22 (a) Script se mo run_app.bat trong MOT CUA SO DONG LENH MOI. Khi man hinh giam sat hien ra, "
          "doi khoang 30 s roi DONG CUA SO DONG LENH MOI do bang nut X (khong nhan q).")
    pause()
    before = max_monitor_sid()
    p = subprocess.Popen(["cmd", "/c", str(ROOT / "run_app.bat")], cwd=ROOT,
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    p.wait()
    time.sleep(2)
    rows = q("SELECT id, ended FROM sessions WHERE kind='monitor' AND id>?", (before,))
    ok_a = bool(rows) and all(r[1] for r in rows)
    res.append(f"(a) dong cua so dong lenh: {len(rows)} phien moi, da dong: {sum(1 for r in rows if r[1])}")
    print("TC-22 (b) Ung dung se mo lai. Doi khoang 30 s roi DONG CUA SO HINH ANH 'Drowsiness Monitor' bang nut X.")
    pause()
    before = max_monitor_sid()
    rc, out, _ = run([PY, "app.py"])
    rows = q("SELECT id, ended FROM sessions WHERE kind='monitor' AND id>?", (before,))
    ok_b = bool(rows) and all(r[1] for r in rows)
    res.append(f"(b) dong cua so hinh anh: {len(rows)} phien moi, da dong: {sum(1 for r in rows if r[1])}, ma thoat {rc}")
    return ok_a and ok_b, "; ".join(res)


TESTS = {"12": ("Dang ky khuon mat thanh cong", tc12), "13": ("Dang ky that bai khi khong thay mat", tc13),
         "14": ("Canh bao khuon mat trung", tc14), "15": ("Nhan dien dung khi khoi dong", tc15),
         "16": ("Nguoi la dung ho so mac dinh", tc16), "17": ("Tu chuyen ho so khi doi nguoi", tc17),
         "18": ("Hieu chinh lai bang phim c", tc18), "19": ("Ghi su kien canh bao", tc19),
         "20": ("Che do chi dung luat", tc20), "21": ("Hieu nang khi giam sat", tc21),
         "22": ("Dong phien khi thoat bat thuong", tc22)}


# ─── Kiem tra truoc, luu ket qua, don dep ───────────────────────────────────
def check_duplicates():
    g = {}
    for n, e in q("SELECT u.name, f.emb FROM faces f JOIN users u ON u.id=f.user_id"):
        g.setdefault(n, []).append(np.frombuffer(e, dtype=np.float32))
    names = sorted(g)
    dup = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            s = float((np.stack(g[a]) @ np.stack(g[b]).T).mean())
            if s >= 0.363:
                dup.append((a, b, s))
    if dup:
        print("\n!! CANH BAO: cac ho so sau co ve la CUNG MOT NGUOI (do tuong dong trung binh >= 0,363):")
        for a, b, s in dup:
            print(f"   {a} <-> {b}: {s:.3f}")
        print("   Ket qua TC-15, TC-17, TC-18 co the bi sai vi hai ho so canh tranh nhau.\n")


def load():
    return json.loads(OUT_JSON.read_text(encoding="utf-8")) if OUT_JSON.exists() else {}


def save(res):
    OUT_JSON.parent.mkdir(exist_ok=True)
    OUT_JSON.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# KET QUA KIEM THU NHOM B", "", "| Ma | Kich ban | Ket qua thuc te | Trang thai | Thoi diem |",
             "|---|---|---|---|---|"]
    for k in sorted(res):
        r = res[k]
        lines.append(f"| TC-{k} | {TESTS[k][0]} | {r['ket_qua']} | {r['trang_thai']} | {r['luc']} |")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def cleanup():
    if not yes("Xoa cac ho so thu (tv_test, tv_rong, tu_ban_sao) khoi CSDL"):
        return
    con = sqlite3.connect(DB)
    ph = ",".join("?" * len(TEST_USERS))
    con.execute(f"DELETE FROM faces WHERE user_id IN (SELECT id FROM users WHERE name IN ({ph}))", TEST_USERS)
    con.execute(f"DELETE FROM users WHERE name IN ({ph}) AND id NOT IN (SELECT user_id FROM sessions)", TEST_USERS)
    con.commit(); con.close()
    print("Da xoa.")


def main():
    print("=" * 70, "\nTRO LY KIEM THU NHOM B (TC-12 den TC-22)\n" + "=" * 70)
    check_duplicates()
    res = load()
    while True:
        print("\nKich ban:")
        for k, (name, _) in TESTS.items():
            st = res.get(k, {}).get("trang_thai", "chua chay")
            print(f"  {k}. TC-{k} {name}  [{st}]")
        print("  x. Xoa ho so thu    q. Thoat")
        c = ask("Chon so kich ban (vd 12), hoac x/q").lower()
        if c == "q":
            break
        if c == "x":
            cleanup(); continue
        if c not in TESTS:
            continue
        print()
        try:
            ok, detail = TESTS[c][1]()
        except KeyboardInterrupt:
            print("\nDa huy kich ban."); continue
        st = "Bỏ qua" if ok is None else ("Đạt" if ok else "Không đạt")
        print(f"\n==> TC-{c}: {st}. {detail}")
        note = ask("Ghi chu them (Enter de bo qua)")
        res[c] = {"trang_thai": st, "ket_qua": detail + (f". Ghi chu: {note}" if note else ""),
                  "luc": datetime.datetime.now().strftime("%d/%m/%Y %H:%M")}
        save(res)
        print(f"Da luu vao {OUT_MD}")


if __name__ == "__main__":
    main()
