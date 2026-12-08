# Vanilla Finest Translations

A Fabric mod for the Vanilla Finest modpacks that shows other mods, shader packs and data packs in the
player's language. It has two halves that only work together, which is why they are one mod:

- **Code that makes texts translatable** (`mod/`): texts written into other mods' code, plain texts from
  data packs, shader pack menus, and a few screens that ignore the game's language. See
  [What the mod does](#what-the-mod-does).
- **The translations**, as resource packs built into the jar. For now that is Hungarian: **Hungarian
  Translations** (`pack/`), its two editor add-ons and **Colourful Containers Fixes** (`addons/`). They show up
  under Options → Resource Packs like any other pack; the Hungarian ones only while Hungarian is one of the
  chosen languages. See [Built-in resource packs](#built-in-resource-packs).

One jar per Minecraft version (26.3, 26.2, 26.1.2, 1.21.11, 1.21.1). The Hungarian packs and most modules are
in the 26.3 jar; the older jars only have the Gnetum module. English corrections (for example the subtitle
"Chick hurts") are not here: they are in [Vanilla Finest Fixes](https://github.com/Hiveko75/vanilla-finest-fixes).

## What the mod does

Each module only runs when its mod is installed in a version it was made for
(`mod/platform/mc<version>/resources/vanilla-finest-translations.modules.properties`); otherwise it does
nothing and the log says why.

| Module | Minecraft | What it does |
|---|---|---|
| Hard-coded texts | 26.3 | Texts that mods write into their code become translatable, as `vanilla-finest-translations.<mod>.<name>` (about 900 texts of 36 mods: Screenshot Gallery, Better Advancements, Axiom's messages and screens, Debugify, EMF Compat, Key Overlay, Mouse Tweaks, Iris, Atmospherics…). The list is `vanilla-finest-translations.texts.json`; a text that isn't in it is left alone. |
| Data pack texts | 26.3 | Plain advancement titles and descriptions, chat messages, action bar texts and titles from data packs can be translated: each plain part is looked up as `vanilla-finest-translations.dp.<the exact English text>`. |
| Shader menus | 26.3, Iris 1.11 | A shader pack's settings menu takes missing texts from resource packs (`assets/vanilla-finest-translations/shader_lang/`), without opening or changing the shader pack. With Iris 1.11.7, resource packs' Iris texts win over Iris' own language file again. |
| Extreme Sound Muffler | 26.3 | Its block and sound lists use the game's language. |
| Editors | 26.3 | Axiom's editor and Flashback's replay editor stay fully English while their Hungarian add-on is off. |
| Gnetum | all | Gnetum's page in Video Settings follows the game's language. |

## Built-in resource packs

In the 26.3 jar (needs Fabric API). Their ids, for `options.txt` and pack profiles:

| Pack | Id | Default |
|---|---|---|
| Hungarian Translations | `vanilla-finest-translations:hungarian` | on; can be moved or switched off |
| Hungarian Translations - Axiom Editor | `vanilla-finest-translations:hungarian_axiom_editor` | off |
| Hungarian Translations - Flashback Editor | `vanilla-finest-translations:hungarian_flashback_editor` | off |
| Colourful Containers Fixes | `vanilla-finest-translations:hungarian_colourful_containers` (id kept from its old name) | off; the Vanilla Finest profiles switch it on |

The three Hungarian packs are listed only while Hungarian is one of the chosen languages (the game's language or
one of Language Reload's further languages). Otherwise they are left out of the pack list, so neither the Resource
Packs screen nor Packed Packs shows them, and pack profiles that name them skip them. When Hungarian is added
later, the list is refreshed and Hungarian Translations is switched on right below Colourful Containers Fixes
(where the Vanilla Finest profiles have it), which needs one resource reload; the editor add-ons stay off. When
Hungarian is removed, the three packs disappear from the list and from the selection.

Colourful Containers Fixes is always listed: it has English colours too (ON/OFF and other values). Because the
packs are in the same jar as the code, the text keys always match.

# Hungarian Translations

Magyar fordítás a Vanilla Finest modpackok modjaihoz: the built-in resource pack adds Hungarian (`hu_hu`)
texts to the mods of the Vanilla Finest packs that have none, and improves the mods' own Hungarian where it
had typos or Title Case (Xaero's Minimap, Iris, Mod Menu).

- The texts were made from the mods of the 26.3 pack, and the pack is built into the 26.3 jar.
- Only does anything when the game language is Magyar. Mods without a Hungarian text stay in English.
- Wording follows vanilla Minecraft's own Hungarian (informal "te", the same words for options and menus);
  [tools/STYLE.md](tools/STYLE.md) has the rules.
- Names of blocks, items, mobs, effects and enchantments follow **Minecraft Bedrock's Hungarian** where it
  differs from Java's (about 240 names: Boldog Ghast, Sorvasztó, Zombi falusi, Csikorgó, Fakótölgy, Kopott
  réz…), because players coming from Bedrock know those. Vanilla texts that mention them (advancements,
  subtitles, death messages) are changed to match, and so is the Pale Garden: Fakó liget ("fakó" as on Bedrock's
  camp map, "liget" as in Java's Sápadt liget), also in mod texts. Armor trims take Bedrock's short names as
  "… páncéldísz" (Villám-páncéldísz, Torony-páncéldísz…). Kept from Java on purpose: the "páncél" names
  (lópáncél, farkaspáncél, páncélállvány; Bedrock says vértezet), Lángpallos (Fire Aspect), Sorvadás (the
  Wither effect), Netheritrúd, and "nether" wherever Bedrock wrongly wrote "netherit" (Nethertégla,
  Netherrügyek). "Nether" stays Nether; only Traveler's Titles shows "Alvilág" when you enter it.

## What is translated

Version 1.0.0 covers the texts players see and every mod's settings screen it can (about 15,500 texts in all
the 26.3 pack's mods and 2 resource packs):

| Area | Mods |
|---|---|
| Video settings | Polytone (settings screen and messages), Sodium, Enchanted's Sodium Options, Voxy, Iris (and Iris Search), Better Block Entities, More Culling, Cull Leaves, Continuity, Entity Culling, LambDynamicLights, Lumina, Skyboxify, Sodium Shadowy Path Blocks, RSLS, Picture Mode, GUI Scaler, Cubes Without Borders, Better Clouds (with its settings screen); Dynamic FPS messages |
| Maps | Xaero's Minimap, Xaero's World Map (with their settings screens) |
| Axiom (outside the editor) | the Alt menu and its tooltips (capabilities, flight, block attributes), the colour picker and gradient helper in the creative inventory, builder tool hints, the display entity windows, Axiom's settings, key bindings and game rules |
| In game | Jade (without its settings screen), Inline Tooltips, Enhanced Tooltips, Shulker Box Tooltip, Horseman, AppleSkin, Bookshelf Inspector, Traveler's Titles (dimension titles and its settings; vanilla biome titles use the game's own names), Simple Music Control, Inventory Item Groups, Armor Stands (the armor stand and mannequin screens, poses, settings), Chat Heads (with its settings), Head Tracker, sound subtitles (Presence Footsteps, Cool Rain, Immersive Storms) |
| Menus and screens | Mod Menu, Packed Packs, ViaFabricPlus, Head Browser, Open to LAN (mcwifipnp), Scribble, Big Sign Writer, Twemoji picker, Language Reload, Cherished Worlds, FastQuit, Name Tag Upgrade, Server Country Flags, the config screen libraries (YACL, Cloth Config, MidnightLib, SpruceUI, EclipseUI, Resourceful Config, Config Manager), Fabric API messages (also the mod version mismatch screen when joining a server) |
| Settings screens | MiniHUD, Tweakeroo, Litematica and MaLiLib (names, comments, hotkeys, messages), Atmospherics, Flashback (with its replay editor), Elytra Trails, Jade, XaeroPlus, Entity Texture Features, Entity Model Features, Fzzy Config, Voxy server side, ClientSort, EaseGUI, AsyncParticles, ModernFix, Custom Block Highlight, SkinShuffle, Detail Armor Bar, Not Enough Animations, Pick Up Notifications, Extreme Sound Muffler, Leawind's Third Person, Debugify, Freecam, Client Tweaks, Sound Physics Remastered, Dynamic FPS, Smooth Scroll, Blur, CreativeCore, Reach Around, Perspective API, Remove Reloading Screen, WorldEditCUI, Particle Core, Effect Timer Plus, InvMove, Gnetum, Wavey Capes, Zoomify, Salt's Anti-Aliasing and the other small mods |
| Everywhere | key bindings and their categories of all mods, the descriptions of every mod in Mod Menu (also libraries and Fabric API modules) |
| Resource packs | Dungeons and Taverns (structures, maps, items, enchantments, advancements, potions), Chat Reporting Helper |

Axiom's full-screen editor (its menus, windows, tutorial, all tools and the history, 821 texts) is in a separate
add-on, **Hungarian Translations - Axiom Editor** (see below). Not planned: emoji names (Twemoji), Fabric tag
names, and biome names of mods that aren't in the packs. Config option ids that MaLiLib mods show as option names
(e.g. `tweakFlexibleBlockPlacement`) stay as they are; their readable names and descriptions are Hungarian.
Texts that mods write into their code can't be translated by a resource pack alone; the mod's hard-coded
texts module makes them translatable, and they are in Hungarian here (`assets/vanilla-finest-translations`):
Screenshot Gallery (the gallery, its menus, messages and settings), Better Advancements' settings screen,
Head Tracker's compass letters (É, K, D, Ny), Cloth Config's "Érték:" and "Keresés...", macOS Input Fixes'
options on the Mouse Settings screen, Better Happy Ghast Controls' settings screen, Debugify's bug titles,
the option values on Cherished Worlds' settings screen, Axiom's chat messages and MiniHUD's day ("1. nap").
Also Axiom's introduction, its colour and gradient tabs, marker and display entity screens and key hints, and the
smaller texts of 17 more mods: the Iris page in Video Settings and its Vulkan warning, Sodium's "Inkább Vulkan", the
colour messages of Atmospherics, and a few texts each of Resourceful Config, YetAnotherConfigLib, More Culling,
Schematic Preview, Skyboxify, Lumina, Elytra Trails and others.

Resource packs with their own Hungarian (Sodium Translations, Brewing Guide) are left to them; the packs that only add icons to vanilla names (Blob's Ench Icons, Enhanced Banner
Tooltip) are not copied, because their icons need the pack's own font.

## Add-on: Flashback Editor

`addons/flashback-editor/` (the built-in pack Hungarian Translations - Flashback Editor) has the 314 texts of
Flashback's replay editor (timeline, keyframes, visuals, entities, export). Flashback's title screen and pause
menu buttons, the replay list, recording messages and its settings stay in the main pack. Separate, like the
Axiom Editor add-on, so the editor can stay English for players who follow English tutorials.

## Add-on: Axiom Editor

`addons/axiom-editor/` (the built-in pack Hungarian Translations - Axiom Editor) has the 821 texts of Axiom's
full-screen editor: the menus, every window, the tutorial, all tools with their options and hints, tool masks
and the history entries. Axiom outside the editor (Alt menu, capabilities, colour picker, settings, key
bindings) stays in the main pack, so the two never overlap and their order doesn't matter. It is separate so
the editor can stay English for players who follow English Axiom tutorials. About 150 texts that Axiom writes
into its code (the paste options, some File and Window menu items, error messages) stay English.

## Colourful Containers Fixes

Darkmode Colourful Containers gives every language a copy of its English file, so with Magyar its creative
tab titles, coloured option values and settings screen are English. `addons/colourful-containers/` (the
built-in pack Colourful Containers Fixes, called Hungarian Translations - Colourful Containers until 4 Dec 2026)
is a separate small pack with its texts in Hungarian (143; the brewing stand title is left to Brewing Guide) and the same colours (§fHarc, §aBE, §cNehéz…),
container titles hidden like the pack's default. It is separate because these texts are only right while
Colourful Containers is on (hidden chest titles, white titles). Put it directly above Darkmode Colourful
Containers and above Hungarian Translations, in the profiles that have Colourful Containers.

## Layout

- `mod/` is the Fabric mod: `src/main/java` (all versions), `platform/mc<version>/` (per Minecraft version),
  `versions/` and `mc1.21.1/`, `mc1.21.11/` (build settings). Its English texts are in
  `mod/src/main/resources/assets/vanilla-finest-translations/lang/en_us.json`.
- `pack/` is the Hungarian Translations resource pack (`pack.mcmeta` at its root), with
  `assets/<mod>/lang/hu_hu.json`, `CREDITS.txt` and `LICENSE.txt`. The 26.3 build copies it into the jar as
  `resourcepacks/hungarian`.
- `addons/axiom-editor/`, `addons/flashback-editor/`, `addons/colourful-containers/`: the add-on packs, copied
  into the jar as `resourcepacks/hungarian_<name>` (their README.md is left out).
- `shaders/`: the shader menu translations and their tools; `shaders/tools/sync_pack.py` copies them into `pack/`.
- `source/26.3/en_us.json`: the English text each translation was made from, so a mod update shows which
  English texts changed.
- `tools/`: `extract_texts.py` (all mod texts of a folder of jars), `check.py` (checks a batch: every key,
  placeholders, § codes, line breaks), `build_pack.py` (puts checked batches into `pack/`,
  `--into addons/axiom-editor` for an add-on), `check_json.py` (every JSON file of the packs), `check_english.py` (Hungarian keys that have no English text anywhere, which would show in Hungarian in an
  English game with Hungarian as the second language), `STYLE.md`.
- Jars are built only by hand: Actions → Build (jars under the run's Artifacts) or Actions → Release
  (publishes `mod_version` from `mod/gradle.properties` as a release).

## Credits and licence

Some Jade, Xaero's World Map and Balm texts started from Bayi's Hungarian Translations (bayi) and Magyar
modfordítások (SzabAndris1001), both MIT; see [pack/CREDITS.txt](pack/CREDITS.txt).

The mod and the translations are made for the Vanilla Finest modpacks: all rights reserved, see
[LICENSE](LICENSE) (also in the pack as `LICENSE.txt`). The texts from the two MIT packs keep their MIT licence.
