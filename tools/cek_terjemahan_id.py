#!/usr/bin/env python3
"""Cek kelengkapan terjemahan Indonesia (jalankan dari root repo).

  python3 tools/cek_terjemahan_id.py

Yang dicek:
  1. Teks Inggris di runtime/ui/i18n_*.inc (bahasa lain) yang belum ada di i18n_id.inc
  2. Teks di i18n_id.inc yang sudah tidak ada lagi di bahasa lain (usang)
  3. Format %s / %d / %.0f / \\n yang tidak sama antara Inggris dan Indonesia
  4. Nama string di res/values/strings.xml yang belum ada di res/values-in/strings.xml
Teks yang belum diterjemahkan ditulis ke string_baru.txt (siap dikirim ke Claude).
"""
import glob, os, re, sys

UI = "runtime/ui"
RES = "android/botwrecompandroid/app/src/main/res"


def parse_inc(path):
    s = open(path, encoding="utf-8").read()
    s = re.sub(r"^//.*$", "", s, flags=re.M)
    n, i, out = len(s), 0, []

    def lit(i):
        vals = []
        while True:
            while i < n and s[i] in " \t\r\n":
                i += 1
            if i < n and s[i] == '"':
                j, buf = i + 1, []
                while s[j] != '"':
                    if s[j] == "\\":
                        buf.append(s[j:j + 2]); j += 2
                    else:
                        buf.append(s[j]); j += 1
                vals.append("".join(buf)); i = j + 1
            else:
                break
        return "".join(vals), i

    while i < n:
        if s[i] == "{":
            a, i = lit(i + 1)
            while s[i] in " \t\r\n,":
                i += 1
            b, i = lit(i)
            out.append((a, b))
            while i < n and s[i] != "}":
                i += 1
            i += 1
        else:
            i += 1
    return out


def fmt(s):
    s = re.sub(r"(?<=\d)% [a-zA-Z]", "", s)  # "1% of" bukan format
    return sorted(re.findall(r"%[-+ #0]*\d*(?:\.\d+)?[a-zA-Z%]|##%d_%d|\\n|\\\"", s))


def main():
    idp = os.path.join(UI, "i18n_id.inc")
    if not os.path.exists(idp):
        sys.exit("Jalankan dari root repo (folder yang berisi runtime/ dan android/).")
    ident = dict(parse_inc(idp))
    master = []
    seen = set()
    order = ["i18n_pt.inc"] + sorted(
        os.path.basename(p) for p in glob.glob(os.path.join(UI, "i18n_*.inc"))
        if not p.endswith(("i18n_pt.inc", "i18n_id.inc")))
    for f in order:
        for k, _ in parse_inc(os.path.join(UI, f)):
            if k not in seen:
                seen.add(k); master.append(k)

    missing = [k for k in master if k not in ident]
    obsolete = [k for k in ident if k not in seen]
    badfmt = [k for k in master if k in ident and fmt(k) != fmt(ident[k])]
    print(f"Menu aplikasi : {len(master)} teks Inggris, {len(ident)} sudah Indonesia")
    print(f"  Belum diterjemahkan : {len(missing)}")
    print(f"  Usang (bisa dihapus): {len(obsolete)}")
    print(f"  Format tidak cocok  : {len(badfmt)}")
    for k in badfmt:
        print("   !", k[:80])

    base = os.path.join(RES, "values", "strings.xml")
    idx = os.path.join(RES, "values-in", "strings.xml")
    xml_missing = []
    if os.path.exists(base):
        en = re.findall(r'<string name="([^"]+)">(.*?)</string>', open(base, encoding="utf-8").read(), flags=re.S)
        have = set(re.findall(r'<string name="([^"]+)"', open(idx, encoding="utf-8").read())) if os.path.exists(idx) else set()
        xml_missing = [(n, v) for n, v in en if n not in have]
        print(f"strings.xml   : {len(en)} string, belum diterjemahkan: {len(xml_missing)}")

    if missing or xml_missing:
        with open("string_baru.txt", "w", encoding="utf-8") as f:
            if missing:
                f.write("## runtime/ui (kunci Inggris, tulis persis seperti di kode)\n")
                for k in missing:
                    f.write(k + "\n")
            if xml_missing:
                f.write("\n## res/values/strings.xml (nama<TAB>teks Inggris)\n")
                for n, v in xml_missing:
                    f.write(f"{n}\t{v}\n")
        print("-> daftar teks baru ditulis ke string_baru.txt")
    else:
        print("Semua teks sudah diterjemahkan.")


main()
