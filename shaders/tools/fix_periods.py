"""Iris shows a shader tooltip line by line: it drops a final '.' and splits the text at every '. '
(period + space), removing that period. So abbreviations inside tooltips need care:
- 'pl. ' is written out ('például '), so no line break and no lost period;
- 'Max. ' (part of a setting name) gets a no-break space after the period, so Iris doesn't split there;
- 'stb.' at the end of a sentence gets a second period ('stb.. Next'), which Iris turns into 'stb.' + new line;
  'stb. ' inside a sentence gets a no-break space.
Only for tooltip keys (.comment)."""
import re
NBSP = ' '
UPPER = 'A-ZÁÉÍÓÖŐÚÜŰ'
def fix_comment(v):
    v = re.sub(r'\b([Pp])l\. ', lambda m: ('P' if m.group(1) == 'P' else 'p') + 'éldául ', v)
    v = re.sub(r'\b(Max|max|Min|min)\. ', r'\1.' + NBSP, v)
    v = re.sub(r'\bstb\. (?=[' + UPPER + '§\\-])', 'stb.. ', v)
    v = re.sub(r'\bstb\. ', 'stb.' + NBSP, v)
    s = v.rstrip(' ')
    if s.endswith('stb.') and not s.endswith('stb..'):
        v = s + '.' + v[len(s):]
    return v
