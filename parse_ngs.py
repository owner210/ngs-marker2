#!/usr/bin/env python3
"""Usage: python parse_ngs.py IA.zip   -> writes data/marks.geojson"""
import sys, re, json, zipfile, os

CATS = {"DB":"benchmark","DV":"benchmark","B":"benchmark","DS":"triangulation","DH":"horizontal","DD":"horizontal",
 "DR":"reference","DZ":"azimuth","DJ":"tidal","DU":"boundary","DE":"traverse","I":"rod","F":"rod","P":"other"}

def cat_for(code, text):
    if code in CATS: return CATS[code]
    t = text.upper()
    for key, c in [("BENCH","benchmark"),("TRIANG","triangulation"),("REFERENCE","reference"),("AZIMUTH","azimuth"),
                   ("TIDAL","tidal"),("BOUNDARY","boundary"),("TRAVERSE","traverse"),("ROD","rod"),
                   ("HORIZONTAL","horizontal"),("DISK","horizontal")]:
        if key in t: return c
    return "other" if code else "unknown"

POS = re.compile(r"POSITION-\s+(\d+)\s+(\d+)\s+([\d.]+)\(N\)\s+(\d+)\s+(\d+)\s+([\d.]+)\(W\)\s*(\S*)")
def dms(d,m,s): return int(d)+int(m)/60+float(s)/3600

def parse_sheet(sheet):
    lines = [l[7:] if len(l) > 7 else "" for l in sheet.splitlines()]
    body = "\n".join(lines)
    pid = re.search(r"\bPID\s+-\s+(\w{6})", body)
    if not pid: return None
    m = None
    for pat in ("NAD 83", "NAD_83", "ITRF", "WGS"):
        for mm in POS.finditer("\n".join(l for l in lines if pat in l)): m = mm; break
        if m: break
    if not m:
        for mm in POS.finditer(body): m = mm; break
    if not m: return None
    g = lambda p: (re.search(p, body) or [None, ""])[1].strip()
    mk = re.search(r"MARKER:\s*(\w+)\s*=\s*([^\n]+)", body)
    code, mtext = (mk[1], mk[2].strip()) if mk else ("", "")
    desc = ""
    d = re.search(r"STATION DESCRIPTION\s*\n(.*)", body, re.S)
    if d: desc = " ".join(x.strip() for x in d[1].splitlines() if x.strip())[:1500]
    status = "destroyed" if re.search(r"(DESTROYED|NOT FOUND|MARK (IS )?MISSING)", body[-3000:].upper()) else ""
    return {"type":"Feature","geometry":{"type":"Point","coordinates":[round(-dms(*m.group(4,5,6)),6), round(dms(*m.group(1,2,3)),6)]},
      "properties":{"pid":pid[1],"name":g(r"DESIGNATION\s+-\s+([^\n]+)"),"county":g(r"STATE/COUNTY-\s*([^\n]+)"),
      "marker":code,"markerText":mtext,"category":cat_for(code, mtext),"setting":g(r"SETTING:\s*([^\n]+)"),
      "stamping":g(r"STAMPING:\s*([^\n]+)"),"scaled":m.group(7).upper()=="SCALED" or "SCALED" in m.group(7).upper(),
      "status":status,"desc":desc}}

def main(path):
    feats, seen = [], set()
    texts = []
    if path.lower().endswith(".zip"):
        with zipfile.ZipFile(path) as z:
            for n in z.namelist():
                if n.endswith("/"): continue
                texts.append(z.read(n).decode("latin-1"))
    else:
        texts.append(open(path, encoding="latin-1").read())
    for t in texts:
        for sheet in re.split(r"(?m)^1\s+National Geodetic Survey", t):
            f = parse_sheet(sheet)
            if f and f["properties"]["pid"] not in seen:
                seen.add(f["properties"]["pid"]); feats.append(f)
    os.makedirs("data", exist_ok=True)
    json.dump({"type":"FeatureCollection","features":feats}, open("data/marks.geojson","w"), separators=(",",":"))
    print(f"Wrote {len(feats)} marks to data/marks.geojson")

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(sys.argv[1])
