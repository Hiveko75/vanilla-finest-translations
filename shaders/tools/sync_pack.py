#!/usr/bin/env python3
"""Copies the shader menu translations into the resource pack, where Vanilla Finest Translations hands them to Iris
(assets/vanilla-finest-translations/shader_lang/<folder>/hu_hu.lang; index.json there says which shader pack uses which
folder). Run it after every change to shaders/*/hu_*.lang.

  python3 -I shaders/tools/sync_pack.py              copy into pack/
  python3 -I shaders/tools/sync_pack.py --crowdin F  also write Euphoria Patches' file without our extra
                                                     tooltips (shaders/euphoria-patches/extra_keys.txt) to F
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SOURCES = {  # folder in the resource pack: file in shaders/
    'complementary': 'complementary/hu_HU.lang',
    'euphoria_patches': 'euphoria-patches/hu_HU.lang',
    'bliss': 'bliss/hu_hu.lang',
    'eclipse': 'eclipse/hu_hu.lang',
}
target = ROOT / 'pack/assets/vanilla-finest-translations/shader_lang'
for folder, source in SOURCES.items():
    data = (ROOT / 'shaders' / source).read_bytes()
    out = target / folder / 'hu_hu.lang'
    out.parent.mkdir(parents=True, exist_ok=True)
    if not out.exists() or out.read_bytes() != data:
        out.write_bytes(data)
        print('updated', out.relative_to(ROOT))
if '--crowdin' in sys.argv:
    dest = pathlib.Path(sys.argv[sys.argv.index('--crowdin') + 1])
    extra = {l.strip() for l in (ROOT / 'shaders/euphoria-patches/extra_keys.txt').read_text(encoding='utf-8').splitlines()
             if l.strip() and not l.startswith('#')}
    lines = (ROOT / 'shaders/euphoria-patches/hu_HU.lang').read_text(encoding='utf-8').split('\n')
    kept = [l for l in lines if l.split('=', 1)[0].strip() not in extra]
    dest.write_text('\n'.join(kept), encoding='utf-8')
    print(f'{dest}: {len(lines) - len(kept)} extra tooltips left out')
