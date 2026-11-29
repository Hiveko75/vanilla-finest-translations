"""Checks that every JSON file of the packs is valid JSON (pack.mcmeta and the lang files of pack/ and
addons/), and that no text key still uses the old vanilla-finest-fixes.<mod> names.
python3 tools/check_json.py"""
import glob, json, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad = 0
files = []
for base in ['pack'] + sorted(glob.glob(os.path.join(root, 'addons', '*'))):
    base = os.path.join(root, base)
    files += [os.path.join(base, 'pack.mcmeta')]
    files += sorted(glob.glob(os.path.join(base, 'assets', '*', 'lang', '*.json')))
    files += sorted(glob.glob(os.path.join(base, 'assets', '*', 'shader_lang', '*.json')))
for f in files:
    try:
        data = json.load(open(f, encoding='utf-8'))
    except Exception as e:
        print(f'ERROR {os.path.relpath(f, root)}: {e}'); bad += 1; continue
    if f.endswith('.json') and isinstance(data, dict):
        old = [k for k in data if k.startswith('vanilla-finest-fixes.')]
        if old:
            print(f'ERROR {os.path.relpath(f, root)}: {len(old)} keys start with vanilla-finest-fixes. (now vanilla-finest-translations.), e.g. {old[0]}'); bad += 1
print(f'{len(files)} files checked, {bad} with errors')
sys.exit(1 if bad else 0)
