"""Chay mot cau SQL tren monitor.db va in ket qua (dung khi kiem thu).

    .venv\\Scripts\\python.exe sql.py "SELECT id, name FROM users;"
"""
import sqlite3
import sys

if len(sys.argv) < 2:
    sys.exit('Cach dung: python sql.py "<CAU SQL>"')

con = sqlite3.connect("monitor.db")
cur = con.execute(" ".join(sys.argv[1:]))
if cur.description:
    print(" | ".join(c[0] for c in cur.description))
    rows = cur.fetchall()
    for r in rows:
        print(" | ".join("NULL" if v is None else str(v) for v in r))
    print(f"({len(rows)} dong)")
else:
    con.commit()
    print(f"Da thuc hien, {cur.rowcount} dong bi anh huong.")
con.close()
