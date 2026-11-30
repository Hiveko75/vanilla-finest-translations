# Hungarian translation style: Vanilla Finest mod texts

These texts are shown inside Minecraft (Fabric 26.3, the Vanilla Finest modpacks). The readers are Hungarian
players, from children to adults. The texts appear on settings screens, on buttons (narrow, fixed width), in
tooltips, on the HUD, in toasts and in chat messages. The pack is a resource pack that adds `hu_hu` texts for
mods that have none, so every text sits next to vanilla Minecraft's own Hungarian and must read like it.

## Files in your batch folder

- `input.json`: `{"namespace": {"key": {"en": "English text", ...}}}`. Optional fields:
  - `ref`: a translation from an older Hungarian community pack (MIT licence). Use it if it is right for
    the current English. Fix it if it is wrong, clumsy or uses different words than vanilla.
  - `current` with `"review": true`: the mod's own Hungarian text as it ships now. Return a better version
    (typos, Title Case → sentence case, unnatural wording, vanilla terms) or the same text if it is already
    good. Keep the mod's good terms (for example Xaero: "útpont" for waypoint).
- `glossary.json`: vanilla Minecraft English → Hungarian for the words found in your texts (lower-case English →
  list of Hungarian forms vanilla uses), made from vanilla's `en_us.json` and `hu_hu.json` (same keys; not in this
  repository, take them from the game). Grep those two files for how vanilla words a phrase.
- `existing_hu.json`: Hungarian the mods already have for other keys (context and terminology).

## Rules

1. **Register: informal "te"**, as vanilla: "Biztos, hogy törölni akarod ezt a világot?", "Kattints", "Nyomd meg".
   Never "Ön". Friendly, plain, not stiff; no slang.
2. **Vanilla words first.** Blocks, items, mobs, effects, biomes, dimensions and UI words use vanilla's Hungarian:
   Kész, Mégse, Vissza, Igen/Nem, BE/KI (every on/off value, also when the English is On/Off or on/off, as in
   vanilla's options.on/off; verbs in sentences stay lowercase: "kapcsold ki"; Hiveko, 28 Nov), Beállítások, Látótávolság, chunk (also
   "%s chunk"), Forráscsomag (resource pack), Adatcsomag (data pack), Eszköztár (hotbar; vanilla says gyorstár, Bedrock eszköztár), Célkereszt (crosshair),
   Képernyőkép (screenshot), Előrelépések (advancements), Felhők, Részecskék, Grafika, Fényerő, Látószög (FOV),
   Teljes képernyő, Kitinszárny (elytra), Láda, Játékos, Világ, Szerver, Biom, Felszíni világ (Overworld), Alvilág
   (the Nether as a place: az Alvilágban; structures there are "alvilági": alvilági erőd; things named after
   it keep Nether: Nether-portál, nethertégla, netherit; Hiveko, 28 Nov), Az End (The End), Entitás, debugfelület (debug overlay). Grep vanilla when unsure.
3. **Common words** (use these unless vanilla says otherwise): Enabled/Disabled → Bekapcsolva/Kikapcsolva (BE/KI
   in tight space); True/False → Igaz/Hamis; Default → "Alap" as a button or list value ("Zene gyakorisága: Alap", "5 (alap)"; Hiveko, 30 Nov: "All should be Alap"), "alapértelmezett" only inside sentences and in labels such as "Alapértelmezett nyelv"; Reset to Default → Visszaállítás; Reset → Visszaállítás; General → Általános;
   Advanced → Speciális; Performance → Teljesítmény; Quality → Minőség; Color/Colour → Szín; Opacity →
   Láthatóság (also for vanilla's own two options, which say Átlátszatlanság, and for a mod's "Alpha" or
   "Transparency" setting that sets how visible something is: "Csík láthatósága", "Láthatatlanság sebessége"
   for alpha 0; real transparency features such as Improved Transparency stay átlátszóság); Scale → Méret; Offset → Eltolás; Armor → páncél, also the Armor attribute (vanilla says vértezet there); Armor Toughness → páncélkeménység; Slot → hely (vanilla: rekesz; endings: helyen, helyre, helyről, "Eszköztár 1. helye"); Inventory → felszerelés, as container.inventory, short on screens and tabs; where you open or close it, Bedrock's felszereléstár ("Felszereléstár megnyitása/bezárása", "Nyisd meg a felszereléstárad") (never eszköztár, which is the hotbar; ClientSort's "inventory" meaning any container screen → tároló); Action bar → eszköztár-felirat; Chat → "Chat" on buttons and short labels (Chat megnyitása, Chat beállításai...), "csevegés" in sentences (A csevegés korlátozva van…), as vanilla; Tick → tick (endings as vanilla: tickben, ticken, tickenként), and where a setting is measured in ticks its description adds "(20 tick = 1 másodperc)", since most players don't know the word; Position → Pozíció; Multiplier, Factor → never "szorzó" (Hiveko, 30 Nov; shaders since 27 Nov): name what changes ("Rotation Speed Multiplier" → "Forgási sebesség", "Fog Density Factor" → "Köd sűrűsége", "Elytra Tilt Multiplier" → "Szárnydöntés mértéke"); in descriptions "ennyiszeresére változik" where the factor matters; real arithmetic (blend mode Multiply = Szorzás, multiply coordinates by 8) stays; Carousel (Skin Shuffle) → the screen's title "Kinézetek képernyő", moving through it → lapozás; Preset → Előbeállítás (vanilla world
   presets: Minta); Profile → Profil; Toggle X (key binding) → "X ki-/bekapcsolása" (vanilla style); Key
   binding → billentyű / gyorsbillentyű; Tooltip → leírás (item tooltip: tárgyleírás); Shader → shader, plural
   shaderek, shader pack → shadercsomag; LOD, FPS, GUI, HUD, VSync, OpenGL stay as they are; Waypoint (Xaero) →
   útpont (vanilla's own locator-bar waypoints are "irányjelző", don't mix them); Minimap (the thing) →
   minitérkép; World map → világtérkép; Mod → mod (modok).
4. **Don't translate names**: mod and product names (Sodium, Iris, Voxy, Jade, Xaero's Minimap, Xaero's World
   Map, Mod Menu, Packed Packs, ViaFabricPlus, Modrinth, CurseForge, Discord…), commands and their arguments
   (`/waypoint`, `@p`), file and folder names, URLs, ids like `minecraft:stone`, keyboard keys ("C", "F3", Shift,
   Ctrl). Translate a descriptive name only when it is plainly a description (e.g. a setting called "Fast Leaves").
5. **Sentence case.** Only the first word and proper names start with a capital: "Útpont szerkesztése", not
   "Útpont Szerkesztése". Keep ALL CAPS only where the English is all caps, and for on/off values (BE/KI).
6. **Placeholders and codes stay exactly as they are**: `%s`, `%d`, `%.1f`, `%1$s`, `%%`, `{0}`, `{}`, `§a`…`§r`,
   `\n`, `<b>`/`</>`. You may reorder arguments for Hungarian word order with positional forms (`%2$s … %1$s`);
   then use positional forms for every argument in that text. A placeholder's value is unknown, so never glue a
   suffix to it ("%s-t", "%s-ban"): rephrase with a colon or a noun ("Törölve: %s", "a(z) %s nevű világ" — prefer
   the colon). After numbers Hungarian uses the singular: "%s blokk", "%s másodperc", "%s chunk".
7. **Length.** Buttons and setting labels have fixed width and Hungarian runs longer. Keep labels about as long as
   the English (at most ~1.3×). Drop articles (a, az) in labels, use the shorter synonym, use the noun form
   ("Felhők magassága", not "A felhők magasságának beállítása"). Tooltips and descriptions are full sentences
   and may be longer.
8. **Punctuation**: keep the English ending (".", ":", "!", "…", "...", none). Keep the same quote characters as
   the English. Keep leading/trailing spaces.
9. **Units**: blokk, chunk, tick, másodperc (mp in tight labels), perc, ms, px. Decimal numbers come from code.
10. **Meaning unclear?** Use the key name and the neighbouring keys (same prefix) to work out where the text
    appears. If still unsure, translate the most likely meaning, keep it short and list the key in `notes.md`.
11. **Values that aren't text** (colour hex codes, numbers, ids) don't appear in input.json. If one slipped in,
    return it unchanged.

## How to deliver

- Write your translations as one or more files in `parts/` (create it), each `{"namespace": {"key": "Hungarian"}}`
  — for example one file per mod, or 150–200 keys per file for a big mod. Plain UTF-8 JSON, real "é/ő/ű"
  characters (no \u escapes needed). Mind JSON escaping of `"` and `\n` inside strings.
- Run `python3 -I tools/check.py <batch folder>`. It merges `parts/` into `hu.json` and checks
  every key. Fix every ERROR. Look at the warnings: "left in English" is fine only for names and words Hungarian
  uses as they are; "much longer" needs a shorter wording unless it can't be helped.
- Write `notes.md`: at most ~25 lines — keys you were unsure about (key, your choice, why), words you chose for
  recurring terms, and anything a person should check in game.
- Touch nothing outside your batch folder.
