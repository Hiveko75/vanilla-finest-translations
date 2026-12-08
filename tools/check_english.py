#!/usr/bin/env python3
"""Hungarian keys without an English text anywhere.

With Hungarian as the second language (the setup screen adds it), Language Reload looks up a key in the
first language, then in Hungarian, and only then uses a text's built-in English fallback. So a key that only
the Hungarian files have shows in Hungarian in an English game. This lists every key of pack/ and addons/
hu_hu.json files that is neither in the English snapshot (source/26.3/en_us.json, the mods' own English), nor
in an en_us.json of this repository (the mod's own, the add-ons'). The minecraft namespace is left out (the
game's English is not in the snapshot), as are the keys in KNOWN_UNUSED: keys of other versions of a mod that
the 26.3 version does not use.

Usage: python3 tools/check_english.py   (exit code 1 when something is missing)
"""
import glob, json, sys

KNOWN_UNUSED = ("clienttweaks", "headbrowser", "horseman", "reachbehind")

src = json.load(open("source/26.3/en_us.json", encoding="utf-8"))
english = set()
for d in src.values():
    english |= set(d)
for f in glob.glob("mod/**/lang/en_us.json", recursive=True) + glob.glob("addons/*/assets/*/lang/en_us.json"):
    english |= set(json.load(open(f, encoding="utf-8")))

missing = []
for f in sorted(glob.glob("pack/assets/*/lang/hu_hu.json") + glob.glob("addons/*/assets/*/lang/hu_hu.json")):
    ns = f.split("/assets/")[1].split("/")[0]
    if ns == "minecraft" or ns in KNOWN_UNUSED:
        continue
    for k in json.load(open(f, encoding="utf-8")):
        if k not in english:
            missing.append((f, k))

for f, k in missing:
    print(f"{f}: {k}")
print(f"{len(missing)} key(s) without English")
sys.exit(1 if missing else 0)
