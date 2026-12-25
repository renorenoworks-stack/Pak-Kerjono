#!/usr/bin/env python3
"""Pemeriksaan offline untuk arsip, gambar master dan prompt Pak Kerjono."""
import argparse
import csv
import hashlib
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / "assets/pak-kerjono.png"
SHA = "40226c96ca120e5398411011b0b671db5cdec95255b30e6be0670de1bb87e8f8"
VERSIONS = {"IG-SEP-A": 47, "IG-SEP-B": 55, "IG-SEP-C": 55, "IG-OKT-A": 63,
            "IG-OKT-B": 140, "STUDIO": 90, "TT-28": 98, "TT-7": 35}


def read_rows(filename):
    with (ROOT / "arsip" / filename).open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if any(None in r or None in r.values() for r in rows):
        raise ValueError(f"Jumlah kolom tidak sesuai di {filename}")
    return rows


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def check_prompt(path):
    prompt = path.read_text(encoding="utf-8-sig")
    size, words = len(prompt), len(prompt.split())
    print(f"{size}/2406 karakter termasuk spasi dan baris baru, {words}/370 kata.")
    require(0 < words <= 370 and size <= 2406, "Prompt kosong atau melebihi batas Grok proyek.")


def check(rows):
    require(hashlib.sha256(MASTER.read_bytes()).hexdigest() == SHA, "PNG berbeda dari master.")
    require(SHA in (ROOT / "references/karakter.md").read_text(encoding="utf8"), "Periksa hash di panduan.")
    require(Counter(r["versi"] for r in rows) == VERSIONS, "Jumlah per versi berubah.")
    require(len({(r["versi"], r["id_asli"]) for r in rows}) == len(rows), "ID ganda dalam satu versi.")
    for r in rows:
        date.fromisoformat(r["tanggal_rencana"])
    for ver, counts in [("TT-7", {"Langsung": 35}),
                        ("TT-28", {"Langsung": 65, "Adaptasi": 16, "Khusus TikTok": 17})]:
        require(Counter(r["mirroring"] for r in rows if r["versi"] == ver) == counts,
                f"Periksa kategori mirroring {ver}.")
    status = read_rows("status-oktober.csv")
    require(status == [r for r in rows if r["versi"] == "IG-OKT-B" and r["status_sumber"] != "Belum dibuat"],
            "Status Oktober tidak cocok dengan kalender.")
    require(Counter(r["status_sumber"] for r in status) == {"Sudah upload": 23, "Siap upload": 3, "Draft visual": 1},
            "Periksa kembali status historis Oktober.")
    inventory = read_rows("inventaris.csv")
    require(len(inventory) == len({r["berkas"] for r in inventory}) == 168, "Inventaris tidak lengkap.")
    for doc in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf8")):
            if link.startswith(("https://", "http://", "#")):
                continue
            target = (doc.parent / unquote(link.split("#")[0])).resolve()
            require(target.is_relative_to(ROOT) and target.is_file(), f"Tautan lokal rusak di {doc.name} — {link}")
    check_prompt(ROOT / "templates/grok.txt")
    print(f"PNG sesuai. {len(rows)} baris, {len(VERSIONS)} versi, {len(inventory)} berkas. Tautan lokal valid.")
    print("Cek ini tidak menilai kemiripan visual turunan, akses Drive atau status aktual media sosial.")


def print_rows(rows):
    if not rows:
        print("Tidak ada kecocokan di indeks. Periksa sumber lain sebelum menyimpulkan.")
    for r in rows:
        print(" | ".join(str(r[key]) for key in ["versi", "id_asli", "tanggal_rencana", "wib", "format",
                                                  "judul_atau_topik", "status_sumber", "mirroring"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("cek", help="Periksa PNG, indeks, status dan tautan lokal.")
    find = commands.add_parser("cari", help="Cari ID atau frasa dalam indeks semua versi.")
    find.add_argument("query")
    find.add_argument("--versi", choices=VERSIONS)
    day = commands.add_parser("hari", help="Cari rencana pada tanggal WIB dengan prioritas mirroring.")
    day.add_argument("tanggal", type=date.fromisoformat)
    day.add_argument("--versi", choices=VERSIONS)
    commands.add_parser("prompt", help="Ukur prompt Grok.").add_argument("path", type=Path)
    args = parser.parse_args()
    if args.action == "prompt":
        check_prompt(args.path)
        return
    rows = read_rows("kalender.csv")
    if args.action == "cek":
        check(rows)
        return
    if args.versi:
        rows = [r for r in rows if r["versi"] == args.versi]
    if args.action == "cari":
        query = args.query.strip().casefold()
        require(query, "Masukkan ID atau frasa.")
        print_rows([r for r in rows if any(query in v.casefold() for v in r.values())])
        return
    matches = [r for r in rows if r["tanggal_rencana"] == args.tanggal.isoformat()]
    if not matches:
        print("Tidak ada jadwal untuk tanggal dan versi ini. Buat draf baru jika diminta.")
        return
    priority = ["TT-7", "TT-28", "STUDIO", "IG-OKT-B", "IG-OKT-A", "IG-SEP-C", "IG-SEP-B", "IG-SEP-A"]
    version = next(v for v in priority if any(r["versi"] == v for r in matches))
    print(f"Rencana historis WIB, versi {version}. Status sesuai sumber pada waktu pengarsipan.")
    def time_key(row):
        time = re.search(r"[0-2][0-9]:[0-5][0-9]", row["wib"])
        return time.group() if time else ("00:00" if "Tengah malam" in row["wib"] else "99:99")
    print_rows(sorted((r for r in matches if r["versi"] == version), key=time_key))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, csv.Error) as exc:
        print(f"Periksa kembali — {exc}", file=sys.stderr)
        sys.exit(1)
