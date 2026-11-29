"""Checks a batch translation.  python3 check.py <batch dir>
Merges <batch dir>/parts/*.json (each {"namespace": {"key": "Hungarian text"}}) into <batch dir>/hu.json,
then compares it with input.json: every key present, no extra keys, same placeholders (%s, %1$s, %d, %%, {0},
{}), same § formatting codes, same number of line breaks.  Errors must be fixed; warnings are worth a look."""
import json, re, sys, os, glob, collections
d = sys.argv[1]
inp = json.load(open(os.path.join(d, 'input.json'), encoding='utf-8'))
out = {}
parts = sorted(glob.glob(os.path.join(d, 'parts', '*.json')))
for p in parts:
    try: part = json.load(open(p, encoding='utf-8'))
    except Exception as e: sys.exit(f'ERROR {p} is not valid JSON: {e}')
    for ns, keys in part.items():
        if not isinstance(keys, dict): sys.exit(f'ERROR {p}: "{ns}" must map keys to texts')
        out.setdefault(ns, {}).update(keys)
if not parts and os.path.exists(os.path.join(d, 'hu.json')):
    out = json.load(open(os.path.join(d, 'hu.json'), encoding='utf-8'))
ARG = re.compile(r'%(?:(\d+)\$)?([-#+ 0,(]*\d*(?:\.\d+)?)([a-zA-Z%])')
BRACE = re.compile(r'\{[^{}\s]*\}')
TAG = re.compile(r'</?[A-Za-z_]*(?: [^<>]*)?>')
SECT = re.compile(r'§[0-9a-fk-orA-FK-OR]')
def args(s):
    res = []; i = 0; positional = plain = False
    for m in ARG.finditer(s):
        idx, flags, conv = m.groups()
        if conv == '%': continue
        if conv in 'nN': continue
        # a percent sign in running text ("50% Warning", "75%, then", Hungarian "50%-os") is not a placeholder:
        # only space/comma/hyphen "flags" and the "conversion" letter starts a whole word
        if flags and set(flags) <= set(' ,-') and m.end() < len(s) and s[m.end()].isalpha(): continue
        if idx: positional = True; res.append((int(idx), conv.lower()))
        else: plain = True; i += 1; res.append((i, conv.lower()))
    return sorted(set(res)) if positional else sorted(res), positional and plain
errors, warnings = [], []
total = 0
for ns, keys in inp.items():
    for k, item in keys.items():
        total += 1
        en = item['en']; hu = out.get(ns, {}).get(k)
        where = f'{ns} / {k}'
        if hu is None: errors.append(f'missing: {where}'); continue
        if not isinstance(hu, str) or not hu.strip(): errors.append(f'empty: {where}'); continue
        ea, _ = args(en); ha, mixed = args(hu)
        if mixed: errors.append(f'{where}: do not mix %s and %1$s in one text: {hu!r}')
        # numbered placeholders (%1$s) may leave a value out, like the English plural "s" in "%s screenshot%s"
        # (Minecraft and Vanilla Finest Translations allow unused values); everything else must match exactly
        elif ea != ha and not (ha and re.search(r'%\d+\$', hu) and set(ha) < set(ea)):
            errors.append(f'{where}: placeholders differ. English {en!r}  Hungarian {hu!r}')
        elif ea != ha: warnings.append(f'{where}: leaves out a value of the English (fine for a plural "s"): {hu!r}')
        if en.count('%%') != hu.count('%%'): errors.append(f'{where}: "%%" (a literal percent sign) count differs')
        if collections.Counter(BRACE.findall(en)) != collections.Counter(BRACE.findall(hu)):
            errors.append(f'{where}: {{…}} placeholders differ. English {en!r}  Hungarian {hu!r}')
        if collections.Counter(SECT.findall(en)) != collections.Counter(SECT.findall(hu)):
            errors.append(f'{where}: § colour/format codes differ. English {en!r}  Hungarian {hu!r}')
        if '</>' in en and collections.Counter(TAG.findall(en)) != collections.Counter(TAG.findall(hu)):
            errors.append(f'{where}: <tags> differ. English {en!r}  Hungarian {hu!r}')
        if en.count('\n') != hu.count('\n'): errors.append(f'{where}: line break (\\n) count differs')
        if (en[:1].isspace(), en[-1:].isspace()) != (hu[:1].isspace(), hu[-1:].isspace()):
            warnings.append(f'{where}: leading/trailing space differs')
        if hu == en and re.search(r'[a-z]{4}', en) and not item.get('review'):
            warnings.append(f'{where}: left in English: {en!r}')
        if len(hu) > max(12, len(en) * 1.6) and len(en) < 40:
            warnings.append(f'{where}: much longer than the English label ({len(en)} -> {len(hu)} chars): {hu!r}')
for ns, keys in out.items():
    for k in keys:
        if k not in inp.get(ns, {}): errors.append(f'extra key (not in input.json): {ns} / {k}')
if parts:
    json.dump(out, open(os.path.join(d, 'hu.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
done = sum(1 for ns, keys in inp.items() for k in keys if k in out.get(ns, {}))
print(f'{done}/{total} translated, {len(errors)} errors, {len(warnings)} warnings')
for e in errors[:80]: print('ERROR', e)
for w in warnings[:60]: print('warn ', w)
if len(errors) > 80 or len(warnings) > 60: print('(more not shown)')
sys.exit(1 if errors else 0)
