#!/usr/bin/env python3
"""mp3.py – färdiga röstfiler (sv-SE-SofieNeural via edge-tts). Kör: python3 mp3.py

Every file in public/ljud was re-recorded on 2026-12-13 with Shipholm's voice `omni` (the `speak`
tool, OmniVoice) under the same names, so the whole app has one voice. This script (edge-tts) would
only make files for new lines – record a new line with `omni` too, or the app gets two voices."""
import hashlib
import json
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
LJUD = os.path.join(HERE, "public", "ljud")
os.makedirs(LJUD, exist_ok=True)

VOICE = "sv-SE-SofieNeural"
RATE = "-4%"


def synth(text):
    fid = hashlib.sha1((VOICE + "|" + text).encode("utf-8")).hexdigest()[:10]
    path = os.path.join(LJUD, fid + ".mp3")
    if os.path.exists(path) and os.path.getsize(path) > 400:
        return fid
    for forsok in range(6):
        if forsok:
            time.sleep(2 + forsok * 3)
        p = subprocess.run(
            ["edge-tts", "--text", text, "--voice", VOICE, "--rate", RATE, "--write-media", path],
            capture_output=True, text=True, timeout=90)
        if p.returncode == 0 and os.path.exists(path) and os.path.getsize(path) > 400:
            return fid
    if os.path.exists(path):
        os.remove(path)
    return None


def main():
    lista = json.load(open(os.path.join(HERE, "stemmer.json"), encoding="utf-8"))
    lines, miss = {}, 0
    with ThreadPoolExecutor(max_workers=6) as pool:
        for i, (text, fid) in enumerate(zip(lista, pool.map(synth, lista)), 1):
            if not fid:
                miss += 1
                print("MISS", text[:70])
                continue
            lines[text] = fid
            print(f"{i}/{len(lista)}", flush=True)
    with open(os.path.join(LJUD, "lines.js"), "w", encoding="utf-8") as f:
        f.write("window.__ROST = " + json.dumps(lines, ensure_ascii=False, indent=1) + ";\n")
    print(f"klart: {len(lines)} filer, {miss} miss")
    assert miss == 0, "nån mening saknar fil"


main()