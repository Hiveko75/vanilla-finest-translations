# Changelog

## Unreleased

- Hungarian: the lowest quality level ("Potato") is "Minimális" in the Complementary, Euphoria Patches and Eclipse
  menus (profile, water reflections, detail, and the tooltips that name it), and "Gyenge gépekhez" for MiniHUD's
  worker thread setting, whose next level is already "Minimális". "Krumpli" is not used in Hungarian for this.
- Hungarian, Euphoria Patches: Cloud Height is "Felhők vastagsága"; it had the same name as Cloud Altitude
  ("Felhők magassága").
- Hungarian, Euphoria Patches: the version texts in the menu name Complementary r5.10.1 and Euphoria Patches 1.11.3.
  These versions have no other new or changed menu texts.
- Hungarian, Euphoria Patches: Smooth World Animations is now "Animált időugrás", and its description says what it
  does: after a time command or sleeping, the clouds, stars and other effects move quickly to their new place instead
  of jumping.
- Hungarian, Euphoria Patches: Frozen Daylight Cycle is now "Megálló animációk" (it sounded as if it stopped the day
  cycle), and its description says when the clouds, aurora and caustics stop.
- Hungarian, Euphoria Patches: the Pixelated Shadows Mode tooltip says what Automatikus and Kézi do, and that the
  option also sets the pixel grid of Pixeles blokkfény.
- Hungarian, Euphoria Patches, moss and sand layer: the third Moss Active In value is "Csak a szabad ég alatt" (it
  was "KI", but it only keeps the moss out of caves), Moss / Sand / Snow Transparency is "Moha fedése" / "Homok
  fedése" / "Hó fedése" (a higher value covers more of the block), and the distance tooltips say when they apply.
- Hungarian, Euphoria Patches: Letterboxes is "Szélesvásznú kép" (was "Fekete sávok"); the tooltips say what it looks
  like and that an aspect ratio up to your screen's own shows no bars.
- Hungarian, Euphoria Patches: Exclude Entities is "Entitások látszanak a sávokon"; the tooltip says what stays visible
  over the bars and that the bars are then always fully black.
- Hungarian, Euphoria Patches: the Light Settings menu (under Világ) is "Fények beállításai", so it is not mixed up with
  the main Megvilágítás menu.
- Hungarian, Euphoria Patches: two tooltips name the other option or value exactly as the button shows it (Barlangi
  megvilágítás erőssége, BE + ACT).
- Hungarian, Euphoria Patches: Blocklight Caustics is "Blokkfény víz alatti fényjátéka" (it only shows underwater).
- Hungarian shader menus (Complementary, Euphoria Patches, Bliss, Eclipse): blocklight is "fényforrások" instead of
  "blokkfény", for example Fényforrások (menu), Fényforrások pixeles fénye, Fényforrások víz alatti fényjátéka,
  Felületi egyenetlenség fényforrásoknál with Lerakott / Kézi fényforrás intenzitása.

## 1.0.0

First version of **Vanilla Finest Translations**, for Minecraft 26.3, 26.2, 26.1.2, 1.21.11 and 1.21.1.

The mod:

- The translation modules of Vanilla Finest Fixes moved here, so the code and the translations it needs are
  always the same version: hard-coded texts, data pack texts, shader menu texts from resource packs, the Iris
  language fix, Extreme Sound Muffler's lists and the editor modules (all 26.3), and Gnetum's page (every version).
- Text keys are now `vanilla-finest-translations.<mod>.<name>` and `vanilla-finest-translations.dp.<English>`
  (they were `vanilla-finest-fixes.…`), and shader menu texts are read from
  `assets/vanilla-finest-translations/shader_lang/`.
- **Hungarian Translations and its three add-ons are built into the 26.3 jar** and listed under Resource Packs
  (`vanilla-finest-translations:hungarian`, `…:hungarian_colourful_containers`, `…:hungarian_axiom_editor`,
  `…:hungarian_flashback_editor`). The main pack is on by default; the add-ons are off. They are no longer
  released as zips.
- **Extreme Sound Muffler:** music discs are named from the jukebox song's text ("Music Disc – C418 – far"),
  also other mods' discs. A row that cannot be named keeps its id without the rows after it losing their
  names, and names with a "%" in them don't break the naming.

Hungarian Translations (the built-in pack):

- Made from the mods of the Vanilla Finest 26.3 pack: the texts players see first (video
  settings, Xaero's Minimap and World Map, Jade and tooltips, menus and screens, key bindings, Mod Menu),
  and the Dungeons and Taverns and Chat Reporting Helper resource packs.
- Data pack advancements in Hungarian: All Mob Heads' 662 head names,
  its collections and drop chances, and the info tabs of Mini Blocks, Almost Double Shulker Shells, Players Drop
  Heads and Wandering Trader Microblocks (`assets/vanilla_finest/lang/hu_hu.json`, keys `vanilla-finest-translations.dp.<English>`).
- Chat messages: Axiom's tips and server notices (33), the Vanilla
  Finest profile data packs' two messages, and No Creative in Survival's warning.
- Video Settings colours: Particles "Minden" is green, Texture Filtering "Nincs" is red. In English ("All", "None")
  the Colourful Containers add-on does the same.
- Improved Hungarian for Xaero's Minimap, Iris and Mod Menu, whose own Hungarian had typos and Title Case.
- **Shader menus in Hungarian** for Complementary Reimagined / Unbound, the same with Euphoria Patches, Bliss and
  Eclipse (about 6,200 texts in `assets/vanilla-finest-translations/shader_lang/`). The mod hands them to Iris; the shader packs themselves are not changed (Complementary's licence does not
  allow a modpack to modify it, and it takes no translations). A shader's own Hungarian file wins where it has one.
- "Hide Sky Flashes" is "Ég villanásainak elrejtése" (vanilla: "Ég villogásának elrejtése"), and its tooltip now
  says it also hides End flashes, as the English does (the vanilla Hungarian still mentions only lightning).
  The End flash subtitle is "End-villanás morajlik" (vanilla: mennydörög).
- Settings screens that had no texts to translate: Cut Through, Locked In Slots, Name Tag Upgrade and Reach
  Behind (their NeoForge-style settings, `<mod>.configuration.<setting>`), Ambient Sounds (CreativeCore's
  `config.ambientsounds.…` names for its general settings, dimensions, areas, sounds and sound categories),
  and Toggle Nametags' key bindings. Key Overlay, Mouse Tweaks, Network Protocol Disconnect, Toggle Nametags
  (screen and chat messages) and EMF Compat write their texts into their code; the hard-coded texts module
  makes them translatable (`vanilla-finest-translations.<mod>.…`).
- Bedrock's Hungarian names for about 240 blocks, items, mobs, effects and enchantments (Boldog Ghast,
  Sorvasztó, Zombi falusi…), with the vanilla texts that mention them; "páncél" names, Sorvadás
  and the netherite names stay as in Java. The Pale Garden is Fakó liget (Java: Sápadt liget, Bedrock: Fakó kert), to match
  Fakótölgy, also in the biome title, the camp maps and mod texts (Dungeons and Taverns, Immersive
  Storms). The Nether as a place is "Alvilág", as in the film (advancements, game rules, Nether
  Wastes = Alvilági pusztaság, alvilági erőd, and the mods' texts); blocks, items and the Nether-portál keep their names.
  The Overworld is "Felszíni világ" (Java: Felvilág), the Illusioner is "Illuzionista" (Java: Szemfényvesztő),
  the Plains biome is "Síkság" (Java: Mező), and the single biome screen is "Egybiomos világ testreszabása".
  Enchantments: Fire Aspect is "Tűzpenge" (Java: Lángpallos), Wind Burst is "Széllöket" (Java: Förgeteg).
- Opacity is "láthatóság" everywhere (74 texts, also vanilla's Háttér láthatósága and Szöveg láthatósága),
  instead of Java's long "átlátszatlanság".
- Texts that mods write into their code, made translatable by the mod's hard-coded texts module: Screenshot
  Gallery (gallery, menus, messages, settings), Better Advancements' settings screen, Head Tracker's
  compass (É, K, D, Ny), Cloth Config's "Érték:" and "Keresés...", macOS Input Fixes' options on the
  Mouse Settings screen, and MiniHUD's day ("1. nap" instead
  of "Day 1").
- Better Happy Ghast Controls' settings screen (72 texts), Debugify's 90 bug titles and the option values of
  Cherished Worlds' settings screen, also through the hard-coded texts module.
- Cherished Worlds' option name and description, and Cool Rain's whole settings screen (34 options: its
  MidnightLib entries use their English names as text keys, which the pack now fills).
- Cloth Config's own Hungarian rewritten in sentence case and plain words ("Mentés és kilépés",
  "Változtatások elvetése", "Érvénytelen szám!").
- **New add-on: Hungarian Translations - Axiom Editor** (`addons/axiom-editor/`, 817 texts): Axiom's
  full-screen editor with its menus, windows, tutorial, tools and history. Separate from the main pack.
- Mod Menu descriptions for every mod in the 26.3 packs (220 more, 242 in all), including the libraries
  bundled inside other mods and the Fabric API modules. Mod Menu shows them for any mod with that id, so
  the other packs benefit too.
- Ticks explained: settings measured in ticks say "(20 tick = 1 másodperc)" in their description (Sprint
  Window, ClientSort, Tweakeroo, XaeroPlus, MaLiLib, MiniHUD, Flashback, Perspective, Sound Physics, Elytra
  Trails). Sprint Window ("Futásindítási idő"), Attack/Destroy ("Támadás/Rombolás") and Use Item/Place Block
  ("Használat/Lerakás") have new names,
  since vanilla's Hungarian for both read badly.
- Armor is "páncél" everywhere, also the Armor attribute (vanilla: vértezet) and in Jade, Inline Tooltips,
  Enhanced Tooltips, Xaero's Better PvP and EMF; Armor Toughness is "páncélkeménység" (vanilla:
  páncél-ellenállás).
- Armor trims use Bedrock's shorter names, each as "… páncéldísz" (Villám-, Folyam-, Torony-, Őrző-,
  Navigátor-páncéldísz…), on the smithing templates and on trimmed armor.
- The hotbar is "eszköztár" (Bedrock's word; vanilla Java: gyorstár) and a slot is "hely" (vanilla:
  rekesz), in vanilla and mod texts alike (178 texts): "Eszköztár 1. helye" for the hotbar keys,
  Eszköztárcsere, Eszköztár-felirat (action bar). Inventory is "Felszerelés" on screens and tabs (also the
  key category and /clear's messages, which said eszköztár), and Bedrock's "felszereléstár" where you open
  it: "Felszereléstár megnyitása/bezárása", "Nyisd meg a felszereléstárad". ClientSort's container screens
  are "tároló". The creative inventory's Survival Inventory tab is "Felszerelés" (vanilla: Túlélő
  felszerelés). Also fixes vanilla's /item message that showed the slot count instead of
  the item, and its "visszállítás" typo.
- Axiom outside its editor (414 texts): the Alt menu and its tooltips (capabilities such as Buldózer,
  Végtelen elérés, Csere mód; flight, liquid opacity, brightness), block attributes, the colour picker
  (Színválasztó) and gradient helper (Színátmenet-segéd) in the creative inventory, builder tool hints, the
  display entity windows, world properties (time, weather), the key press overlay, undo/redo history
  messages of the builder tools, Axiom's settings, key bindings and game rules. The Editor UI stays English
  for now.
- Armor Stands (305 texts: the armor stand and mannequin screens, pose names, alignment, settings), the
  Better Clouds settings screen (204), and the rest of Big Sign Writer (47), Chat Heads (30) and Cubes Without
  Borders (33). Better Clouds' old-renderer warning names the Hungarian menu path.
- Every remaining settings screen (about 10,150 texts in 68 mods): MiniHUD, Tweakeroo, Litematica and
  MaLiLib, Atmospherics, Flashback, Elytra Trails, Jade's settings, XaeroPlus, Entity Texture/Model Features,
  Fzzy Config, Voxy server side, ClientSort, EaseGUI and about fifty smaller mods. Shared terms: gyorsbillentyű
  (hotkey), fedőréteg (overlay), séma / elhelyezés / origó (Litematica), tárolóelőnézet (inventory preview),
  előbeállítás (preset), felvétel (replay). Traveler's Titles' settings screen (104 texts), with "felirat"
  for the biome and dimension titles. Gnetum's HUD element list (in Sodium's video settings) has Hungarian
  names instead of English ones made from the ids: Páncél védelme, Életerő, Éhség, Levegő, Infósáv,
  Hatásikonok, Főellenség életereje…, with tooltips for the Air, Info and Boss bars, and its page names
  "Általános" / "Elemek" and "%s menet" (made translatable by the mod's Gnetum module, which
  also keeps the list in the current language without a restart).
- Add-on pack "Hungarian Translations - Colourful Containers": Darkmode Colourful Containers' texts (143) in
  Hungarian with its colours (white creative tab titles, coloured ON/OFF, difficulty and graphics values,
  hidden container titles as in its default, its settings screen). Goes directly above Colourful Containers
  and above Hungarian Translations.
- Head Browser 3.0.0: the new texts (Cloth Config settings screen, search, close, progress bar, head
  info texture, skin download errors), "Mojang API nem érhető el" instead of "a hálózat nem érhető el";
  the texts of the owo-lib versions are removed.
- On/off values are BE/KI everywhere, as in Minecraft's own Hungarian (were Be/Ki in Iris, Jade, Sodium,
  Xaero Plus, Voxy, Reacharound, Accurate Block Placement, Smooth Scroll, ModernFix, Custom Block Highlight,
  Leawind's Third Person, MiniHUD's "alapértelmezés", Vanilla Finest Fixes and in the Eclipse, Euphoria
  Patches, Complementary and Mellow shader menus).
- Colourful Containers add-on: the mods' on/off values are coloured like the game's (BE/ON green, KI/OFF red,
  Gnetum's AUTO yellow), in Hungarian and English.
- Flashback's replay editor (314 texts) moved to its own add-on, **Hungarian Translations - Flashback Editor**,
  like the Axiom Editor add-on; the title screen and pause menu buttons, the replay list, recording messages
  and Flashback's settings stay in the main pack. Flashback 0.50.0: "Record First Person" (Első személyű nézet
  felvétele) replaces "Record Hotbar".
- Consistency pass: "fényerőszint" also in Xaero's maps, Inline Tooltips, LambDynamicLights, Litematica, ETF and
  Debugify (was "fényszint"); Axiom editor "Nem átlátszó"; Sound Muffler's button click sounds "– kikapcsolás /
  – bekapcsolás". Mellow: Tükröződés (forráscsomag), Felületi egyenetlenség (forráscsomag), Színes fények
  távolsága, Blokkfény (vibrálás, erősség, szín), Eső dőlésszöge, Árnyékok lágysága (PCF).
- Zoomify (122 texts), Salt's Anti-Aliasing's whole settings screen (218 texts; anti-aliasing is "élsimítás",
  upscaling "felskálázás", sharpening "élesítés", DLSS/FSR mode names stay as they are), Voxy server side's map
  fill ("Térkép kitöltése") and status messages, and Simple Music Control's "Egyenletes zeneválasztás".
- Skin Shuffle: presets are "kinézet" everywhere (Kinézet beállításai, Új kinézet, Kinézet neve, keys
  "1. Kinézet" … "9. Kinézet", "Gyorsbillentyű"); "Kinézetek képernyő" and "lapozás" instead of "karusszel"; the
  Mojang API upload setting in Hiveko's words, with a red warning that it overwrites the skin stored in the
  Minecraft account; the tooltip of Vanilla Finest Fixes' greyed-out quick-change key button.
- No "szorzó" in any mod's texts: the setting says what changes instead (78 texts in 24 mods). Every Default
  button or list value is "Alap" (vanilla and mods, also shader menus); Flashback's "Reset to Default" is
  "Visszaállítás".
- Dungeons and Taverns: Swift Soar's tooltip says the rider holds the Futás key; Aerial's Bane is "Levegőben
  lévők veszedelme".
- More texts that mods write into their code (the hard-coded texts module now covers about 880 texts of 36
  mods): Raise Sound Limit Simplified's settings screen ("RSLS beállításai"); Axiom's introduction screen, the
  colour and gradient tabs of the creative menu, the display and marker entity screens with the values and key
  hints shown while moving them, tool and toolbar switching, its toasts and overlay messages; Iris's page in
  Video Settings, its Vulkan warning and "Download Shaders"; Sodium's "Prefer Vulkan" ("Inkább Vulkan", as in
  vanilla); and smaller ones in Atmospherics, Resourceful Config, YetAnotherConfigLib, Cloth Config, More
  Culling, Schematic Preview, Skyboxify, Detail Armor Bar, Elytra Trails, Lumina, Sound Physics Remastered,
  LambDynamicLights, Better Clouds, CreativeCore, EclipseUI and Immersive Storms.
