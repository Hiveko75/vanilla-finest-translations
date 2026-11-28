# Hungarian Translations

Magyar fordítás a Vanilla Finest modpackok modjaihoz: a resource pack that adds Hungarian (`hu_hu`) texts to
the mods of the Vanilla Finest packs that have none, and improves the mods' own Hungarian where it had typos
or Title Case (Xaero's Minimap, Iris, Mod Menu).

- Works on Minecraft 1.21 – 26.4 (pack formats 34–110). The texts were made from the mods of the 26.3 pack;
  a key a mod doesn't have in another version is simply unused.
- Only does anything when the game language is Magyar. Mods without a Hungarian text stay in English.
- Wording follows vanilla Minecraft's own Hungarian (informal "te", the same words for options and menus);
  [tools/STYLE.md](tools/STYLE.md) has the rules.
- Names of blocks, items, mobs, effects and enchantments follow **Minecraft Bedrock's Hungarian** where it
  differs from Java's (about 240 names: Boldog Ghast, Sorvasztó, Zombi falusi, Csikorgó, Fakótölgy, Kopott
  réz…), because players coming from Bedrock know those. Vanilla texts that mention them (advancements,
  subtitles, death messages) are changed to match, and so is the Pale Garden: Fakó kert (Bedrock's name on
  its camp map; Java says Sápadt liget), also in mod texts. Armor trims take Bedrock's short names as
  "… páncéldísz" (Villám-páncéldísz, Torony-páncéldísz…). Kept from Java on purpose: the "páncél" names
  (lópáncél, farkaspáncél, páncélállvány; Bedrock says vértezet), Lángpallos (Fire Aspect), Sorvadás (the
  Wither effect), Netheritrúd, and "nether" wherever Bedrock wrongly wrote "netherit" (Nethertégla,
  Netherrügyek). "Nether" stays Nether; only Traveler's Titles shows "Alvilág" when you enter it.

## What is translated

Version 1.0.0 covers the texts players see and every mod's settings screen it can (about 15,500 texts in all
the 26.3 pack's mods and 2 resource packs):

| Area | Mods |
|---|---|
| Video settings | Sodium, Enchanted's Sodium Options, Voxy, Iris (and Iris Search), Better Block Entities, More Culling, Continuity, Entity Culling, LambDynamicLights, Lumina, Skyboxify, Sodium Shadowy Path Blocks, RSLS, Picture Mode, GUI Scaler, Cubes Without Borders, Better Clouds (with its settings screen); Dynamic FPS messages |
| Maps | Xaero's Minimap, Xaero's World Map (with their settings screens) |
| Axiom (outside the editor) | the Alt menu and its tooltips (capabilities, flight, block attributes), the colour picker and gradient helper in the creative inventory, builder tool hints, the display entity windows, Axiom's settings, key bindings and game rules |
| In game | Jade (without its settings screen), Inline Tooltips, Enhanced Tooltips, Shulker Box Tooltip, Horseman, AppleSkin, Bookshelf Inspector, Traveler's Titles (dimension titles and its settings; vanilla biome titles use the game's own names), Simple Music Control, Inventory Item Groups, Armor Stands (the armor stand and mannequin screens, poses, settings), Chat Heads (with its settings), Head Tracker, sound subtitles (Presence Footsteps, Cool Rain, Immersive Storms) |
| Menus and screens | Mod Menu, Packed Packs, ViaFabricPlus, Head Browser, Open to LAN (mcwifipnp), Scribble, Big Sign Writer, Twemoji picker, Language Reload, Cherished Worlds, FastQuit, Name Tag Upgrade, Server Country Flags, the config screen libraries (YACL, Cloth Config, MidnightLib, SpruceUI, EclipseUI, Resourceful Config, Config Manager), Fabric API messages |
| Settings screens | MiniHUD, Tweakeroo, Litematica and MaLiLib (names, comments, hotkeys, messages), Atmospherics, Flashback (with its replay editor), Elytra Trails, Jade, XaeroPlus, Entity Texture Features, Entity Model Features, Fzzy Config, Voxy server side, ClientSort, EaseGUI, AsyncParticles, ModernFix, Custom Block Highlight, SkinShuffle, Detail Armor Bar, Not Enough Animations, Pick Up Notifications, Extreme Sound Muffler, Leawind's Third Person, Debugify, Freecam, Client Tweaks, Sound Physics Remastered, Dynamic FPS, Smooth Scroll, Blur, CreativeCore, Reach Around, Perspective API, Remove Reloading Screen, WorldEditCUI, Particle Core, Effect Timer Plus, InvMove, Gnetum, Wavey Capes and the other small mods |
| Everywhere | key bindings and their categories of all mods, the descriptions of every mod in Mod Menu (also libraries and Fabric API modules) |
| Resource packs | Dungeons and Taverns (structures, maps, items, enchantments, advancements, potions), Chat Reporting Helper |

Axiom's full-screen editor (its menus, windows, tutorial, all tools and the history, 817 texts) is in a separate
add-on, **Hungarian Translations - Axiom Editor** (see below). Not planned: emoji names (Twemoji), Fabric tag
names, and biome names of mods that aren't in the packs. Config option ids that MaLiLib mods show as option names
(e.g. `tweakFlexibleBlockPlacement`) stay as they are; their readable names and descriptions are Hungarian.
Texts that mods write into their code can't be translated by a resource pack alone. With **Vanilla Finest
Fixes** (26.3 packs) these become translatable and are in Hungarian here (`assets/vanilla-finest-fixes`):
Screenshot Gallery (the gallery, its menus, messages and settings), Better Advancements' settings screen,
Head Tracker's compass letters (É, K, D, Ny), Cloth Config's "Érték:" and "Keresés...", macOS Input Fixes'
options on the Mouse Settings screen, Better Happy Ghast Controls' settings screen, Debugify's bug titles,
the option values on Cherished Worlds' settings screen, and MiniHUD's day
("1. nap"). Without that mod
they stay English.

Resource packs with their own Hungarian (Sodium Translations, Brewing Guide) are left to them; the packs that only add icons to vanilla names (Blob's Ench Icons, Enhanced Banner
Tooltip) are not copied, because their icons need the pack's own font.

## Add-on: Flashback Editor

`addons/flashback-editor/` (zipped as `Hungarian Translations - Flashback Editor.zip`) has the 314 texts of
Flashback's replay editor (timeline, keyframes, visuals, entities, export). Flashback's title screen and pause
menu buttons, the replay list, recording messages and its settings stay in the main pack. Separate, like the
Axiom Editor add-on, so the editor can stay English for players who follow English tutorials.

## Add-on: Axiom Editor

`addons/axiom-editor/` (zipped as `Hungarian Translations - Axiom Editor.zip`) has the 817 texts of Axiom's
full-screen editor: the menus, every window, the tutorial, all tools with their options and hints, tool masks
and the history entries. Axiom outside the editor (Alt menu, capabilities, colour picker, settings, key
bindings) stays in the main pack, so the two never overlap and their order doesn't matter. It is separate so
the editor can stay English for players who follow English Axiom tutorials. About 150 texts that Axiom writes
into its code (the paste options, some File and Window menu items, error messages) stay English.

## Add-on: Darkmode Colourful Containers

Darkmode Colourful Containers gives every language a copy of its English file, so with Magyar its creative
tab titles, coloured option values and settings screen are English. `addons/colourful-containers/` is a
separate small pack with its texts in Hungarian (143; the brewing stand title is left to Brewing Guide) and the same colours (§fHarc, §aBE, §cNehéz…),
container titles hidden like the pack's default. It is separate because these texts are only right while
Colourful Containers is on (hidden chest titles, white titles). Put it directly above Darkmode Colourful
Containers and above Hungarian Translations, in the profiles that have Colourful Containers.

## Layout

- `pack/` is the resource pack exactly as it is zipped (`pack.mcmeta` at its root), with
  `assets/<mod>/lang/hu_hu.json`, `CREDITS.txt` and `LICENSE.txt`.
- `source/26.3/en_us.json`: the English text each translation was made from, so a mod update shows which
  English texts changed.
- `tools/`: `extract_texts.py` (all mod texts of a folder of jars), `check.py` (checks a batch: every key,
  placeholders, § codes, line breaks), `build_pack.py` (puts checked batches into `pack/`), `STYLE.md`.
- `addons/axiom-editor/`: the Axiom editor add-on (`tools/build_pack.py --into addons/axiom-editor`).
- `addons/flashback-editor/`: the Flashback editor add-on (zipped as `Hungarian Translations - Flashback Editor.zip`).
- `addons/colourful-containers/`: the add-on pack above, zipped as
  `Hungarian Translations - Colourful Containers.zip` (its README.md is left out of the zip).
- `Hungarian Translations.zip` (and the add-on zip) are built only by hand: Actions → Build and release →
  Run workflow (the zips are under the run's Artifacts). When `VERSION` names a version that has no release yet, it is also published
  as that release.

## Credits and licence

Some Jade, Xaero's World Map and Balm texts started from Bayi's Hungarian Translations (bayi) and Magyar
modfordítások (SzabAndris1001), both MIT; see [pack/CREDITS.txt](pack/CREDITS.txt).

The translations are made for the Vanilla Finest modpacks: all rights reserved, see [LICENSE](LICENSE)
(also in the pack as `LICENSE.txt`). The texts from the two MIT packs keep their MIT licence.
