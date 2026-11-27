# Shader menu texts: rules on top of STYLE.md

These texts are the settings menu of a shader pack (Complementary Shaders with the Euphoria Patches add-on, or
another shader), shown by Iris: Options → Video Settings → Shader Packs → Shader Pack Settings. They will be sent to
the shader's developer and shipped officially for every Hungarian player, so they must be correct and natural.
STYLE.md applies (informal "te", vanilla words, sentence case, short labels); TERMS.md has the fixed graphics words.

## Kinds of keys
- `screen.X` — a menu button that opens a page. `option.X` — a setting's name on its button. `value.X.N` — the
  value shown on the setting's button after the name ("Felhők: Magas"). `profile.X` — the profile button.
  `prefix.X` / `suffix.X` — text before/after a slider value. `…comment` — the tooltip shown when the mouse is on
  the button: full sentences, may be longer than the English.
- **Buttons are narrow.** Iris shows two (sometimes three) buttons per row, and the value takes room too, so names
  and values must be short: aim for the English length, at most ~1.2×. Use the noun form, drop articles, use
  common short words. Values like "Low/Medium/High" must stay short.
- `input.json` gives each key its English (`en`) and, for names and values, the setting's English tooltip
  (`hint`) or the setting's name (`setting`) to show what it does. Don't translate the hint; it is context.

## Format: copy these exactly
- `§` colour codes (`§a`, `§e`, `§c`, `§4§l`, `§r` …): same codes, in the same order, around the same words.
  Iris colours the text with them (yellow = costs performance, red = costs a lot, green = cheap).
- `\n` (a backslash and n, literally) is a line break: same number, same places in the text.
- A leading `\ ` (backslash space) and `\%` are escapes of the file format: keep them exactly.
- `[*]`, `[-]`, `>` , `<`, `->`, `+`, `%`, `°`, `x` in "4x", numbers, "X.Y.Z": keep.
- Tooltips in this shader use " - " to start each point ("- First point. - Second point."): keep the same points
  in the same order, each starting with "- ".
- URLs and www. addresses stay as they are. Mod, shader, person and product names stay (see TERMS.md).
- The developers write tooltips in the first person ("I recommend…"): keep that ("…ajánlom").
- A text in quotes that names another setting or menu ("Performance Settings" menu, "Set by Style"): use that
  setting's Hungarian name in the same quotes. The `labels` file (if your batch has one) gives the Hungarian names
  already chosen; otherwise use TERMS.md.
- Keep the English's ending punctuation and its capital letters only where they are names.

- **Iris splits tooltips at every ". "** (period + space) into separate lines and drops those periods (and
  a final "."). So in tooltips: write "például", not "pl."; put a no-break space after a period inside a
  name ("Max. fényszám"); end a sentence that ends with "stb." as "stb.." so the period survives.
  tools/fix_periods.py does this.

## Deliver
Write `parts/*.json` as `{"ep": {"key": "Hungarian"}}` (any number of files), then run
`python3 -I ../../check_shader.py .` in your batch folder; fix every ERROR. Write notes.md (≤25 lines): terms you
were unsure of, places a person should check, anything in TERMS.md you think is wrong.
