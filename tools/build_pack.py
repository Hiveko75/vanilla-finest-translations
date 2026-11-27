"""Puts checked translations into the pack.

    python3 tools/build_pack.py [--into <pack folder>] <minecraft version> <batch dir> [<batch dir> ...]

--into puts the texts into another pack folder of this repository instead of pack/ (an add-on such as
addons/axiom-editor); its assets/<namespace>/lang/hu_hu.json files are made the same way.

Each batch dir has input.json ({"namespace": {"key": {"en": ..., "current"?: ..., "review"?: true}}}) and
hu.json ({"namespace": {"key": "Hungarian"}}), checked with tools/check.py. The Hungarian texts are merged into
pack/assets/<namespace>/lang/hu_hu.json (existing entries are replaced), and the English each text was made
from goes into source/<minecraft version>/en_us.json, so a later mod update can show which English texts
changed. Review items (a mod's own Hungarian that was improved) go in only when the new text differs.
"""
import json, os, sys, subprocess

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]
into = 'pack'
if args[:1] == ['--into']:
    into, args = args[1].rstrip('/'), args[2:]
version, dirs = args[0], args[1:]
src_file = os.path.join(root, 'source', version, 'en_us.json')
source = json.load(open(src_file, encoding='utf-8')) if os.path.exists(src_file) else {}
added = {}
for d in dirs:
    if subprocess.run([sys.executable, '-I', os.path.join(root, 'tools', 'check.py'), d],
                      stdout=subprocess.DEVNULL).returncode != 0:
        sys.exit(f'{d}: check.py reports errors, fix them first')
    inp = json.load(open(os.path.join(d, 'input.json'), encoding='utf-8'))
    hu = json.load(open(os.path.join(d, 'hu.json'), encoding='utf-8'))
    for ns, keys in inp.items():
        for k, item in keys.items():
            text = hu[ns][k]
            if item.get('review') and text == item.get('current'):
                continue
            added.setdefault(ns, {})[k] = text
            source.setdefault(ns, {})[k] = item['en']
total = 0
for ns, keys in sorted(added.items()):
    f = os.path.join(root, into, 'assets', ns, 'lang', 'hu_hu.json')
    os.makedirs(os.path.dirname(f), exist_ok=True)
    cur = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    cur.update(keys)
    # same order as the English file the texts came from
    order = list(source.get(ns, {}))
    cur = {k: cur[k] for k in sorted(cur, key=lambda k: (order.index(k) if k in order else len(order), k))}
    with open(f, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(cur, fh, ensure_ascii=False, indent=2)
        fh.write('\n')
    total += len(keys)
os.makedirs(os.path.dirname(src_file), exist_ok=True)
with open(src_file, 'w', encoding='utf-8', newline='\n') as fh:
    json.dump({ns: source[ns] for ns in sorted(source)}, fh, ensure_ascii=False, indent=1)
    fh.write('\n')
print(f'{total} texts in {len(added)} namespaces')
