# Changelog

## Unreleased

- **Hungarian, Salt's Anti-Aliasing:** the whole settings screen (modes, sliders, advanced settings, DLSS setup;
  218 texts). Anti-aliasing is "élsimítás", upscaling "felskálázás", sharpening "élesítés"; DLSS/FSR mode names
  stay as they are.
- **Hungarian, Voxy server side:** the map fill ("Térkép kitöltése") and its messages, and the newer status and
  settings-file messages (35 texts).
- **Hungarian, Simple Music Control:** "Egyenletes zeneválasztás" and its description.
- **Raise Sound Limit Simplified:** its settings screen writes its texts into the code; the title and button
  ("RSLS beállításai") and the two limits are now translatable (hard-coded texts, 19 mods).
- **Hard-coded texts, 147 more:** the English that mods write into their code and that shows in normal play.
  Axiom: the introduction screen, the colour and gradient tabs of the creative menu, the display and marker entity
  screens with the values and key hints shown while moving them, tool and toolbar switching, its toasts and overlay
  messages. Iris: its page in Video Settings, the Vulkan warning, "Download Shaders". Sodium: "Prefer Vulkan"
  ("Inkább Vulkan", as in vanilla). Smaller ones in Atmospherics, Resourceful Config, YetAnotherConfigLib, Cloth
  Config, More Culling, Schematic Preview, Skyboxify, Detail Armor Bar, Elytra Trails, Lumina, Sound Physics
  Remastered, LambDynamicLights, Better Clouds, CreativeCore, EclipseUI, Immersive Storms and RSLS. All are in
  Hungarian. The table now covers 36 mods.
- **Hungarian, Euphoria Patches:** "Homok barlangokban" and "Moha helye" show BE / KI like every other on/off value
  (were "Bekapcsolva" / "Kikapcsolva"); the Photonics tooltips say "Minimális teljesítményigény" and "Nincs
  teljesítményigénye", like the "NAGY TELJESÍTMÉNYIGÉNY" next to them.
- **Axiom:** the chat message "The Editor UI keybind has conflicts: " is translated again (Axiom writes it with
  a space at the end, so the text table didn't match it).

## 1.0.2

- **Hungarian, Euphoria Patches:** "Az End központjának fénye" (was "End közepének fénye"), also in the option's
  description.
- **Hungarian, Euphoria Patches:** "Sárkány halála" (was "Sárkányhalál-effekt"), with the shorter choices
  "Térfogati" and "Térfogati + eredeti".
- **Hungarian, Euphoria Patches:** "Pixeles sugarak" (was "Voxelpixelesítés"), with a plainer tooltip.
- **Hungarian, shader menus:** "Csak Irisen működik" instead of "Csak Irisszel működik" (as the other tooltips
  already said); the dragon tooltips say "az Endersárkány halálakor megjelenő fénysugarak".
- **Hungarian, Euphoria Patches:** "Fényhatás a világra" (was "Sarki fény hatása": the aurora's colour on the
  clouds and the land), with "Felhők színezése" and "Táj színezése".
- **Hungarian, Euphoria Patches:** "Véletlen sarki fény" without a random chance is called "Complementary" (was
  "Alap"), like Euphoria Patches' other "behaves as in Complementary" choices.
- **Hungarian, Euphoria Patches:** "Felhőárnyék kezdete" (was "Felhőárnyék távolsága": the setting is the
  distance around the player inside which there are no cloud shadows).
- **Hungarian, Euphoria Patches:** "Felhőárnyék sötétsége" (was "Felhőárnyék erőssége").
- **Hungarian, Euphoria Patches:** "Csillagok kereksége" (was "Kerek csillagok"; a slider) for the Overworld and
  the End.
- **Hungarian, Photonics settings (Euphoria Patches, Eclipse):** "Max. fényforrásszám" (was "Max. fényszám"),
  also where the tooltips name it.
- **Hungarian, Euphoria Patches:** "Elvarázsolt tárgyak fénye" (was "Megbűvölt…"; as in Bedrock's glint settings,
  "az elvarázsolt tárgyakon megjelenő csillogás", and our "Elvarázsolt aranyalma").
- **Hungarian, shader menus (Euphoria Patches, Eclipse, Bliss):** "Évszakok hossza" (was "Évszak hossza").
- **Hungarian, Euphoria Patches:** the spring switch "Disable In Dry Biomes" is "Száraz biomok kihagyása" (was "Ki
  száraz biomokban", which read "Ki száraz biomokban: BE"), with a tooltip of our own.
- **Hungarian, Euphoria Patches:** "Ősz intenzitása" and "Nyár intenzitása" (were "… erőssége"), like "Tavasz
  intenzitása".
- **Hungarian, Euphoria Patches:** "Hó megjelenése" (was "Hó feltétele"), choices "Havas biomban, ha esik",
  "Havas biomban", "Mindenhol".
- **Hungarian, Euphoria Patches:** the intensity of the ten colour settings is "… intenzitása" ("Barlangi köd
  intenzitása", "Légköri köd intenzitása", "Sárkányharc sugarainak intenzitása", "Retró megjelenés intenzitása"…;
  was "… – intenzitás"). The red, green and blue ones stay "… – vörös / zöld / kék".
- **Hungarian, Euphoria Patches:** "Éjszakai sugarak" (was "Felszíni sugarak"; the Overworld's night-sky beams); its
  "Feltétel" is "Megjelenése: Teliholdkor / Minden éjjel".
- **Hungarian, Euphoria Patches:** the beams' colour mix sliders are "Köd színének átvétele" (Éjszakai sugarak) and
  "Környezeti szín átvétele" (Ender-sugarak); were "… hatása".

## 1.0.1

- **Extreme Sound Muffler:** music discs are named from the jukebox song's text ("Music Disc – C418 – far"),
  also other mods' discs. A row that cannot be named keeps its id without the rows after it losing their
  names too (before, one failed row left every later row with its id until the game restarted), and names
  with a "%" in them no longer break the naming.
- **Hungarian Translations:**
  - Zoomify in Hungarian (122 texts).
  - Skin Shuffle: presets are "kinézet" everywhere (Kinézet beállításai, Új kinézet, Kinézet neve, keys
    "1. Kinézet" … "9. Kinézet", "Gyorsbillentyű"); "Kinézetek képernyő" and "lapozás" instead of "karusszel";
    the Mojang API upload setting in Hiveko's words, with a red warning that it overwrites the skin stored in
    the Minecraft account; the tooltip of Vanilla Finest Fixes' greyed-out quick-change key button.
  - No "szorzó" in any mod's texts: the setting says what changes instead (78 texts in 24 mods).
  - Every Default button or list value is "Alap" (vanilla and mods, also shader menus); Flashback's "Reset to
    Default" is "Visszaállítás".
  - Dungeons and Taverns: Swift Soar's tooltip says the rider holds the Futás key; Aerial's Bane is
    "Levegőben lévők veszedelme".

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
- Texts that mods write into their code, made translatable by Vanilla Finest Fixes (110 texts): Screenshot
  Gallery (gallery, menus, messages, settings), Better Advancements' settings screen, Head Tracker's
  compass (É, K, D, Ny), Cloth Config's "Érték:" and "Keresés...", macOS Input Fixes' options on the
  Mouse Settings screen, and MiniHUD's day ("1. nap" instead
  of "Day 1").
- Better Happy Ghast Controls' settings screen (72 texts), Debugify's 90 bug titles and the option values of
  Cherished Worlds' settings screen, also through Vanilla Finest Fixes (needs its 26.3 build from 27 Nov).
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
  "Általános" / "Elemek" and "%s menet" (made translatable by Vanilla Finest Fixes' Gnetum module, which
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
