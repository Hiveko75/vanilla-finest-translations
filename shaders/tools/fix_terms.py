"""Term changes Hiveko asked for after the first test; applied to every shader translation."""
import re, sys
RULES = [
    (re.compile(r'(?<=[Kk]örnyezeti )takarás'), 'árnyékolás'),   # ambient occlusion (27 Nov)
    (re.compile(r'^Takarás (erőssége|mérete)$'), r'Árnyékolás \1'),  # Mellow AO Strength / AO Scale
    (re.compile(r'Csatornakeverő'), 'Színcsatorna-keverő'),           # colour channel mixer (27 Nov)
    (re.compile(r'csatornakeverő'), 'színcsatorna-keverő'),
    (re.compile(r'\b([Ff])ilmszemcse\b'), lambda m: m.group(1) + 'ilmszemcsézettség'),  # film grain (27 Nov)
    # jitter = szórás (27 Nov); whole words, because the endings change with vowel harmony
    (re.compile(r'\b([Rr])emegtetéses\b'), lambda m: ('S' if m.group(1) == 'R' else 's') + 'zórásos'),
    (re.compile(r'\b([Rr])emegtetéshez\b'), lambda m: ('S' if m.group(1) == 'R' else 's') + 'záshoz'.replace('záshoz', 'zóráshoz')),
    (re.compile(r'\b([Rr])emegtetés(t|i|e)?\b'), lambda m: ('S' if m.group(1) == 'R' else 's') + 'zórás' + (m.group(2) or '')),
    # "Azt állítja, hogy…" means "it claims that…"; the tooltips mean "it sets…"
    (re.compile(r'\b([Aa])zt állítja,'), r'\1zt állítja be,'),
    (re.compile(r'Sápadt liget(i?)\b'), r'Fakó kert\1'),  # Pale Garden as in our resource pack (27 Nov)
    (re.compile(r'\b([Ee])nd-portál'), r'\1ndportál'),  # End portal as in our resource pack (27 Nov)
    (re.compile(r'^Sugárhatvány$'), 'Sugárerősség'),  # Beam Power (27 Nov)
    (re.compile(r'^Szivárványcsillagok$'), 'Szivárványszínű csillagok'),  # Mellow Rainbow Stars (27 Nov)
    (re.compile(r'^Szivárványfelhők$'), 'Szivárványszínű felhők'),  # EP Rainbow Clouds (27 Nov)
    (re.compile(r'([Ff])ejlett színes fénykövetés'), r'\1ejlett színkövetés'),  # ACT (27 Nov)
    (re.compile(r'([Rr])észletminőség'), r'\1észletesség'),  # Detail Quality (27 Nov)
    # screen space = képernyőalapú (from the picture on screen), world space = térbeli (3D world) (27 Nov)
    (re.compile(r'a képernyőtér helyett a világtérben számítja ki'), 'a képernyőn látható kép helyett a 3D világból számítja ki'),
    (re.compile(r'([Kk])épernyőtéri'), r'\1épernyőalapú'),
    (re.compile(r'Világtéri'), 'Térbeli'),
    (re.compile(r'világtéri'), 'térbeli'),
    (re.compile(r'([Kk])ézben tartott fényforrás'), r'\1ézi fényforrás'),  # handheld light (27 Nov)
    (re.compile(r'^Villanás magasságszorzója$'), 'Sugármagasság villanáskor'),  # EP End flash settings (27 Nov)
    (re.compile(r'^Villanás hatványszorzója$'), 'Sugárerősség villanáskor'),
    (re.compile(r'^Villanás keskenysége$'), 'Villanási sáv keskenysége'),
    # beams = sugarak (End-sugarak, Ender-sugarak, Felvilág-sugarak; 27 Nov)
    # light shafts / god rays stay fénynyalábok (Hiveko changed his mind, 27 Nov 21:36), so not after "fény"
    # but the light-shaft sliders "Nyalábok erőssége …" / "Nyalábok színe …" stay (Hiveko, 29 Nov evening)
    (re.compile(r'(?<![Ff]ény)([Nn])yaláb(?!ok (?:erőssége|színe)\b)(okat|oknak|okkal|ok|jaira|jai|hatvány|\b)'),
     lambda m: ('S' if m.group(1) == 'N' else 's') + {'okat': 'ugarakat', 'oknak': 'ugaraknak', 'okkal': 'ugarakkal',
        'ok': 'ugarak', 'jaira': 'ugaraira', 'jai': 'ugarai', 'hatvány': 'ugárerősség', '': 'ugár'}[m.group(2)]),
    # no "szorzó" in setting names (27 Nov): say what changes instead (colour channel, strength, size, speed)
    (re.compile(r'a megvilágítás és a légkör színszorzóinak értékeit'), 'a megvilágítás és a légkör színbeállításait'),
    (re.compile(r'az érdesség szorzójától függetlenül'), 'az érdesség erősségétől függetlenül'),
    (re.compile(r'^Az entitások árnyéktávolságának szorzója a Felvilágban és az Endben\.'),
     'Az entitások árnyéktávolságát állítja be a Felvilágban és az Endben.'),
    (re.compile(r'^(.+?) (vörös|zöld|kék) szorzója$'), r'\1 – \2'),
    (re.compile(r'^Víz alatti (vörös|zöld|kék) szorzó$'), r'Víz alatt – \1'),
    (re.compile(r'^(Vörös|Zöld|Kék) szorzó$'), r'\1'),
    (re.compile(r'(Légkör|Megvilágítás) színszorzói\b'), r'\1 színei'),
    (re.compile(r'^Színszorzók összevetése$'), 'Színek összevetése'),
    (re.compile(r'^(.+?) intenzitásszorzója$'), r'\1 erőssége'),
    (re.compile(r'^(Nap|Fény) méretszorzója$'), r'\1 mérete (árnyékok)'),  # Bliss/Eclipse shadow softness; Eclipse also has a plain Sun Size
    (re.compile(r'^(.+?) méretszorzója$'), r'\1 mérete'),
    (re.compile(r'^(.+?) sebességszorzója$'), r'\1 sebessége'),
    (re.compile(r'^(.+?) sűrűségszorzója$'), r'\1 sűrűsége'),
    (re.compile(r'^Felhősebesség szorzója$'), 'Felhők sebessége'),
    (re.compile(r'^Ködsűrűség szorzója$'), 'Köd sűrűsége'),
    (re.compile(r'^Fénynyalábok (déli|esős|napnyugtai|víz alatti|éjszakai) szorzója$'),
     lambda m: 'Fénynyalábok erőssége ' + {'déli': 'délben', 'esős': 'esőben', 'napnyugtai': 'napnyugtakor',
        'víz alatti': 'víz alatt', 'éjszakai': 'éjjel'}[m.group(1)]),
    (re.compile(r'^Felhők (nappali |éjszakai )?fényszorzója( napkeltekor/-nyugtakor)?$'), r'Felhők \1fénye\2'),
    (re.compile(r'^Felhők (éjszakai )?környezetifény-szorzója( napkeltekor/-nyugtakor)?$'), r'Felhők \1környezeti fénye\2'),
    (re.compile(r'^(Eső|Hó) láthatóságának szorzója$'), r'\1 láthatósága'),
    (re.compile(r'^\(Zseblámpa\) (Fényerő|Fénygyengülés) szorzója$'), r'(Zseblámpa) \1'),
    (re.compile(r'^SSS fényelnyelés szorzója$'), 'SSS fényelnyelése'),
    (re.compile(r'^Expozíció szorzója$'), 'Expozíció'),
    (re.compile(r'^(§e)?Hullámzás szorzója esőben'), r'\1Hullámzás esőben'),
    (re.compile(r'^Távolságszorzó$'), 'Távolság'),
    (re.compile(r'^(.+?) szorzója$'), r'\1 erőssége'),  # AO, GI, Bloom, Fáklyafény, Árnyékfény, Érdesség…
    # Volumetrics = volumetrikus hatások (Hiveko, 27 Nov)
    (re.compile(r'^Volumetrika$'), 'Volumetrikus hatások'),
    (re.compile(r'^Volumetrika megjelenítési aránya$'), 'Volumetrikus hatások felbontása'),
    (re.compile(r'^End volumetrikái$'), 'End volumetrikus hatásai'),
    (re.compile(r'([Vv])olumetrikus effekt(ek|et|re|\b)'),
     lambda m: m.group(1) + 'olumetrikus hatás' + {'ek': 'ok', 'et': 't', 're': 'ra', '': ''}[m.group(2)]),
    # caustics = víz alatti fényjáték (Hiveko, 27 Nov)
    (re.compile(r'([Vv])ízkausztiká(nak|t)'), lambda m: ('V' if m.group(1) == 'V' else 'v') + 'íz alatti fényjáték' + {'nak': 'nak', 't': 'ot'}[m.group(2)]),
    (re.compile(r'([Vv])ízkausztika'), r'\1íz alatti fényjáték'),
    (re.compile(r'^Blokkfény-kausztika$'), 'Blokkfény fényjátéka'),
    (re.compile(r'Víz alatt kausztikát ad a blokkfényhez\.'), 'Víz alatt fényjátékot ad a blokkfényhez.'),
    (re.compile(r'a sarki fény, a kausztika'), 'a sarki fény, a víz alatti fényjáték'),
    # generated normals = generált felületi mélység (Hiveko, 28 Nov)
    (re.compile(r'([Gg])enerált normáljai'), r'\1enerált felületi mélysége'),
    (re.compile(r'([Gg])enerált normálok'), r'\1enerált felületi mélység'),
    # coated textures = felületi bevonat (Hiveko, 28 Nov)
    (re.compile(r'milyen felbontásban jelenjenek meg a zajjal bevont textúrák'), 'milyen felbontásban jelenjen meg a zajból készült felületi bevonat'),
    (re.compile(r'([Bb])evont textúrák'), lambda m: ('F' if m.group(1) == 'B' else 'f') + 'elületi bevonat'),
    # Bloom: main switch "Fényragyogás (Bloom)", everything else "ragyogás" (Hiveko, 28 Nov; replaces Fényudvar)
    (re.compile(r'^(§e)?(?:Bloom|Fényudvar \(Bloom\)|Fényragyogás \(Bloom\))(§r)?$'), lambda m: (m.group(1) or '') + 'Ragyogás (Bloom)' + (m.group(2) or '')),
    (re.compile(r'"(?:Bloom|Fényudvar \(Bloom\)|Fényragyogás \(Bloom\))" beállítás'), '"Ragyogás (Bloom)" beállítás'),
    (re.compile(r'^(?:Bloomos|Fényudvaros) köd erőssége$'), 'Ragyogás ködben'),
    (re.compile(r'^Víz alatti (?:bloomos|fényudvaros) köd erőssége$'), 'Ragyogás víz alatt'),
    (re.compile(r'^(?:Bloomos|Fényudvaros) eső/hó erőssége$'), 'Ragyogás esőben és hóban'),
    (re.compile(r'A fényes dolgok ragyogásának, valamint az eső és a barlangi pára okozta (?:bloomnak|fényudvarnak) az intenzitását'),
     'A fényes dolgok, valamint az eső és a barlangi pára okozta ragyogás intenzitását'),
    (re.compile(r'A (?:bloom|fényudvar) az a lágy ragyogás'), 'A ragyogás az a lágy fény'),
    (re.compile(r'^Ragyogás víz alatti ködben$'), 'Ragyogás víz alatt'),  # no fog under water
    (re.compile(r'^(Ragyogás|Fényudvar|Bloom) simítása'), 'Ragyogás simasága'),
    (re.compile(r'A (?:ragyogás|fényudvar|bloom) simítása a TAA'), 'A Ragyogás simasága beállítás a TAA'),
    (re.compile(r'^(?:Ragyogás|Fényudvar|Bloom) beállításai$'), 'Ragyogás (Bloom) beállításai'),
    (re.compile(r'(?<!\()\b([Bb])loom(hoz|nak|tól|)\b|\b([Ff])ényudvar(hoz|nak|tól|)\b'),
     lambda m: (('R' if (m.group(1) or m.group(3)) in 'BF' else 'r') + 'agyogás'
                + {'hoz': 'hoz', 'nak': 'nak', 'tól': 'tól', '': ''}[m.group(2) if m.group(1) else m.group(4)])),
    (re.compile(r'okozta elmosódott ragyogást\.'), 'okozta elmosódott, fényudvarszerű ragyogást.'),
    (re.compile(r'^(?:A képre alkalmazott ragyogás mértékének beállítása|Állítsd be a képre alkalmazott ragyogás mértékét)\.'),
     'A képre alkalmazott fényudvarszerű ragyogás mértéke.'),
    (re.compile(r'^Állítsd be a ködre alkalmazott ragyogás erősségét\.'), 'Állítsd be a köd okozta ragyogás erősségét.'),
    (re.compile(r'^A fényes tárgyak ragyogni látszanak tőle\.'), 'A fényes tárgyak fényudvarszerűen ragyogni látszanak tőle.'),
    (re.compile(r'\b([Cc])sillámeső'), r'\1sillámló eső'),  # Glitter Rain (Hiveko, 28 Nov)
    # skylight = az égbolt fénye, never "égfény" (Hiveko, 28 Nov)
    (re.compile(r'ahová nem jut égfény'), 'ahová nem jut el az égbolt fénye'),
    (re.compile(r'^Égfény-GI bevonása$'), 'Égbolt fénye a GI-ben'),
    (re.compile(r'^Égfénytérkép szintjei\. §cAlacsony szinteken nincs napfény§r'), 'Ég fényereje szerint. §cGyenge fényben nincs napfény§r'),
    (re.compile(r'\b([Aa])z égfénytől'), r'\1z égbolt fényétől'),
    (re.compile(r'\b([Aa])z égfény\b'), r'\1z égbolt fénye'),
    # the full "felszín alatti szóródás" names carry the English acronym (Hiveko, 28 Nov)
    (re.compile(r'^(?:Égfény|Égbolt fényének) felszín alatti szóródása(?: \(SSS\))?$'), 'SSS az égbolt fényéből'),  # short enough for a button
    (re.compile(r'^Blokkfény felszín alatti szóródása(?: \(SSS\))?$'), 'SSS a blokkfényből'),
    # the short SSS names keep their full name at the start of the tooltip
    (re.compile(r'^(A leveleken, növényeken és más áttetsző anyagokon átvilágít az égbolt fénye)'), r'Égbolt fényének felszín alatti szóródása (SSS, Subsurface Scattering). \1'),
    (re.compile(r'^(A leveleken, növényeken és más áttetsző anyagokon átvilágítanak a mögöttük lévő blokkfényforrások)'), r'Blokkfény felszín alatti szóródása (SSS, Subsurface Scattering). \1'),
    (re.compile(r'^(Égbolt fényének|Blokkfény) felszín alatti szóródása \(SSS\)\. '), r'\1 felszín alatti szóródása (SSS, Subsurface Scattering). '),
    (re.compile(r'^Blokkfény felszín alatti szóródása \(SSS, Subsurface Scattering\)\. '), 'Blokkok fényének felszín alatti szóródása (SSS, Subsurface Scattering). '),
    (re.compile(r'^SSS a blokkfényből$'), 'SSS a blokkok fényéből'),
    (re.compile(r'Complementarynál'), 'Complementarynél'),  # said "komplementeri": front suffixes, like Complementaryhez
    # subsurface scattering = a fény átszűrődése; names "Fény átszűrődése (SSS)" (Hiveko, 28 Nov)
    (re.compile(r'(fényének) felszín alatti szóródása'), r'\1 átszűrődése'),
    (re.compile(r'származó felszín alatti szóródás\b'), 'származó fényátszűrődés'),
    (re.compile(r'felszín alatti szóródási'), 'fényátszűrődési'),
    (re.compile(r'^Felszín alatti szóródás módja$'), 'Fény átszűrődésének módja'),
    (re.compile(r'^Felszín alatti szóródás$'), 'Fény átszűrődése (SSS)'),
    (re.compile(r'"Felszín alatti szóródás"'), '"Fény átszűrődése (SSS)"'),
    (re.compile(r'([Ff])elszín alatti szóródás(t|ban|hoz|sal|)\b'),
     lambda m: m.group(1) + 'ény átszűrődés' + {'': 'e', 't': 'ét', 'ban': 'ében', 'hoz': 'éhez', 'sal': 'ével'}[m.group(2)]),
    (re.compile(r'automatikusan fény átszűrődését \(SSS\) alkalmaz rájuk'), 'automatikusan beállítja rajtuk a fény átszűrődését (SSS)'),
    (re.compile(r'^Fény átszűrődését ad '), 'Átszűrődő fényt ad '),
    (re.compile(r'A fény átszűrődése be- vagy kikapcsolása'), 'A fény átszűrődésének be- vagy kikapcsolása'),
    (re.compile(r'amikor erős fényt teszel a kezedhez, és az kicsit átvilágít rajta'), 'amikor erős fényt teszel a kezedhez, és az világítani kezd'),  # Hiveko 28 Nov
    # TM_WHITE_PATH "White Reachability": how easily bright colours turn white
    (re.compile(r'Fehér elérhetősége'), 'Kifehéredés mértéke'),
    (re.compile(r'milyen könnyen érik el a világosabb színek a fehéret'), 'milyen könnyen fehérednek ki a világos színek'),
    # Distance Blur strengths: the button keeps "Táv.", the tooltip (new key) shows the full name
    (re.compile(r'(?m)^(option\.WB_DB_(\w+)_I=Táv\. elmosódás – ([^\r\n]+?))(?=\r?$)(?!\r?\noption\.WB_DB_\2_I\.comment=)'), r'\1\noption.WB_DB_\2_I.comment=Távoli elmosódás – \3'),
    # Hiveko 28 Nov: the dimension is "Alvilág" (as in the film); things named after it stay "Nether"
    # (Nether-portál, Nether-fák, netherit...). Weather/fog of the place is "alvilági".
    (re.compile(r'\b([Aa]) ("?)Nether-(vihar|füst|pára|köd)'), r'\1z \2alvilági \3'),
    (re.compile(r'az "alvilági vihar'), 'az "Alvilági vihar'),
    (re.compile(r', Nether-vihar'), ', alvilági vihar'),
    (re.compile(r'WindLink Nether-köd'), 'WindLink alvilági köd'),
    (re.compile(r'Nether-(vihar|füst|pára|köd)'), r'Alvilági \1'),
    (re.compile(r'Nether-égbolt zaja'), 'Alvilág egének zaja'),
    (re.compile(r'\b([Aa]) Nether(?![\w-])'), r'\1z Alvilág'),
    (re.compile(r'\b([Aa]) Netherben'), r'\1z Alvilágban'),
    (re.compile(r'\b([Aa]) Netherhez'), r'\1z Alvilághoz'),
    (re.compile(r'Netherben'), 'Alvilágban'),
    (re.compile(r'Netherhez'), 'Alvilághoz'),
    (re.compile(r'Nether(?![\w-])'), 'Alvilág'),
    (re.compile(r'Távoli fények bokehje'), 'Távoli fények elmosása'),  # DISTANT_LIGHT_BOKEH, Hiveko 28 Nov
    (re.compile(r'(?m)^(option\.DISTANT_LIGHT_BOKEH\.comment=)(?!Távoli fények elmosása)'), r'\1Távoli fények elmosása (bokeh). '),
    # Lens flare (Hiveko 28 Nov): main switch and page "Lencse becsillanása", the rest just "becsillanás"
    (re.compile(r'Lencsecsillanás intenzitása'), 'Becsillanás intenzitása'),
    (re.compile(r'Lencsecsillanás (mérete|alakja|forgatása)'), r'Becsillanás \1'),
    (re.compile(r'Anamorf lencsecsillanás'), 'Anamorf becsillanás'),
    (re.compile(r'anamorf lencsecsillanásokat'), 'anamorf becsillanásokat'),
    (re.compile(r'A lencsecsillanás effekt erősségét'), 'A lencse becsillanásának erősségét'),
    (re.compile(r'A lencsecsillanással kapcsolatos'), 'A lencse becsillanásával kapcsolatos'),
    (re.compile(r'A lencsecsillanás teljes méretét'), 'A becsillanás teljes méretét'),
    (re.compile(r'A lencsecsillanások alakj'), 'A becsillanások alakj'),
    (re.compile(r'Lencsecsillanás'), 'Lencse becsillanása'),
    (re.compile(r'lencsecsillanás'), 'lencse becsillanása'),
    # FXAA (Hiveko 28 Nov)
    (re.compile(r'(?m)^(option\.FXAA_DEFINE=)Élsimítás \(FXAA\)'), r'\1Gyors élsimítás (FXAA)'),
    (re.compile(r'Bekapcsolja a gyors közelítő élsimítást \(FXAA\), amely lényegében egy simább képet adó effekt\.'),
     'Bekapcsolja a gyors élsimítást (FXAA, Fast Approximate Anti-Aliasing): a recés, lépcsőzetes éleket simítja ki, így simább lesz a kép.'),
    # No "átlátszatlan" (Hiveko 28 Nov)
    (re.compile(r'mennyire átlátszatlan a víz'), 'mennyire lehet átlátni a vízen'),
    (re.compile(r'tükröződését és átlátszatlanságát'), 'tükröződését, és kevésbé lesz átlátszó'),
    (re.compile(r'átlátszatlannak számítanak'), 'tömörnek számítanak'),
    # Hiveko 28 Nov: Generated Normals = Generált felületi egyenetlenség; POM = Térbeli felületmélység (POM)
    (re.compile(r'([Gg]enerált felületi )mélység'), r'\1egyenetlenség'),
    (re.compile(r'Parallaxis takarásleképezés / POM'), 'Térbeli felületmélység (POM)'),
    (re.compile(r'(?m)^(\s*option\.POM\s*=\s*(?:§e)?)Parallaxis takarásleképezés'), r'\1Térbeli felületmélység (POM)'),
    (re.compile(r'"Parallaxis takarásleképezés"'), '"Térbeli felületmélység (POM)"'),
    (re.compile(r'(?m)^(option\.PBR_POM=)POM$'), r'\1Térbeli felületmélység (POM)'),
    (re.compile(r'Parallaxis (lépései|max\. mélysége|árnyékolása)'), r'POM \1'),
    (re.compile(r'Bekapcsolja a parallaxis takarásleképezést \(POM\)'), 'Bekapcsolja a térbeli felületmélységet (POM, Parallax Occlusion Mapping)'),
    (re.compile(r'(?m)^(option\.POM\.comment=)3D hatást'), r'\1Térbeli felületmélység (POM, Parallax Occlusion Mapping): 3D hatást'),
    (re.compile(r'(?m)^(\s*option\.POM\.comment\s*=\s*§b(?:ⓘ )?Mi ez\?§r )Ez a hatás'), r'\1A térbeli felületmélység (POM, Parallax Occlusion Mapping)'),
    (re.compile(r'A parallaxis takarásleképezés beállításai'), 'A térbeli felületmélység (POM) beállításai'),
    (re.compile(r'A térbeli felületmélység \(POM\) beállításai'), 'A térbeli felületmélység (POM, Parallax Occlusion Mapping) beállításai'),
    (re.compile(r'\b([Aa]) parallaxis takarásleképezést'), r'\1 POM-ot'),
    (re.compile(r'\b([Aa]) parallaxis takarásleképezés'), r'\1 POM'),
    # GN / CT on the top buttons and in their tooltips (Hiveko 28 Nov)
    (re.compile(r'(?m)^(option\.GENERATED_NORMALS=Generált felületi egyenetlenség)$'), r'\1 (GN)'),
    (re.compile(r'(?m)^(option\.COATED_TEXTURES=Felületi bevonat)$'), r'\1 (CT)'),
    (re.compile(r'(?m)^(option\.GENERATED_NORMALS\.comment=)Automatikusan'), r'\1Generált felületi egyenetlenség (GN, Generated Normals): automatikusan'),
    (re.compile(r'(?m)^(option\.COATED_TEXTURES\.comment=)Automatikusan'), r'\1Felületi bevonat (CT, Coated Textures): automatikusan'),
    (re.compile(r'a generált felületi egyenetlenség és a felületi bevonat megjelenhetnek'), 'a generált felületi egyenetlenség (GN) és a felületi bevonat (CT) megjelenhetnek'),
    # Lava noise = Lávamintázat (Hiveko 28 Nov)
    (re.compile(r'Lávazaj (intenzitása|mennyisége)'), r'Lávamintázat \1'),
    (re.compile(r'A Láva stílusa beállításhoz tartozó zaj láthatóságát'), 'A Láva stílusa beállításhoz tartozó mintázat láthatóságát'),
    (re.compile(r'(?m)^(option\.LAVA_NOISE_AMOUNT\.comment=)A zaj mennyiségét'), r'\1A lávamintázat mennyiségét'),
    # Improved = Jobb (Hiveko 28 Nov); real fixes keep "javítás"
    (re.compile(r'Javított (időjárás-textúrák|üveg|LabPBR|tükröződések)'), r'Jobb \1'),
    (re.compile(r'az időjárás-textúrák javított kezelését'), 'az időjárás-textúrák jobb kezelését'),
    (re.compile(r'jobb kezelését, amely jobb színeket ad'), 'jobb kezelését, amely szebb színeket ad'),
    (re.compile(r'Csillagköd holdfeltétele'), 'Csillagködök holdfázisa'),  # NEBULA_MOON_CONDITION, Hiveko 28 Nov
    (re.compile(r'Részleges holdak'), 'Növő és fogyó hold'),  # NEBULA_MOON_CONDITION value, Hiveko 28 Nov
    # Darkness desaturation names shortened (Hiveko 28 Nov)
    (re.compile(r'Színtelítettség csökkentése sötétben'), 'Színtelítettség sötétben'),
    (re.compile(r'Színtelítettség csökkentése barlangban'), 'Színtelítettség barlangokban'),
    (re.compile(r'Színtelítettség csökkentése holdfázis szerint'), 'Színtelítettség holdfázis szerint'),
    # Darkness desaturation page (Hiveko 28 Nov)
    (re.compile(r'Látótávolsági halványulás'), 'Elhalványulás a távolban'),
    (re.compile(r'(Alvilág|End) látótáv\. halványulás'), r'Elhalványulás a távolban – \1'),
    (re.compile(r'(?m)^(option\.MOON_PHASE_PARTIAL_PURKINJE=)Részleges hold$'), r'\1Növő és fogyó hold'),
    (re.compile(r'Skybox színtelítettsége nem csökken'), 'Nincs a skyboxon'),
    # Darkness desaturation = Színtelenítés (Hiveko 28 Nov: "színtelítettség" reads the wrong way round)
    (re.compile(r'Színtelítettség (sötétben|barlangokban|holdfázis szerint)'), r'Színtelenítés \1'),
    (re.compile(r'[Aa] színtelítettség csökkentésének (mértékét|erőssége)'), lambda m: ('A' if m.group(0)[0]=='A' else 'a')+' színtelenítés '+m.group(1)),
    (re.compile(r'(?m)^(option\.NIGHT_DESATURATION_OW=)Felvilág intenzitása$'), r'\1Intenzitása a Felvilágban'),
    (re.compile(r'(?m)^(option\.NIGHT_DESATURATION_NETHER=)Alvilág intenzitása$'), r'\1Intenzitása az Alvilágban'),
    (re.compile(r'(?m)^(option\.NIGHT_DESATURATION_END=)End intenzitása$'), r'\1Intenzitása az Endben'),
    # Render Distance Fade: far away the lights stop reducing desaturation (composite5.glsl), Hiveko 28 Nov
    (re.compile(r'Elhalványulás a távolban'), 'Színtelenítés a távolban'),
    (re.compile(r'(?m)^(option\.PURKINJE_RENDER_DISTANCE_FADE(?:_NETHER|_END)?)(=[^\r\n]*?)(?=\r?$)(?!\r?\n\1\.comment=)'),
     r'\1\2\n\1.comment=A távolban a fényforrások nem csökkentik a színtelenítést. Minél nagyobb az érték, annál közelebbről érvényes ez. 0: nincs hatása.'),
    # Sun/Moon glare = fényudvar (Hiveko 28 Nov)
    (re.compile(r'Napvakítás mértéke'), 'Nap fényudvarának mértéke'),
    (re.compile(r'Holdvakítás mértéke'), 'Hold fényudvarának mértéke'),
    (re.compile(r'Napvakítás – '), 'Nap fényudvara – '),
    # Enchanting glint (Photonics) in vanilla words (Hiveko 28 Nov)
    (re.compile(r'Varázscsillogás erőssége'), 'Elvarázsolt tárgyak fénye'),
    (re.compile(r'A varázsolt tárgyak által kibocsátott'), 'Az elvarázsolt tárgyak által kibocsátott'),
    # End Crystal Vortex = Endkristály-sugarak (Hiveko 28 Nov)
    (re.compile(r'(?m)^(option\.END_CRYSTAL_VORTEX=)Endkristály-örvény$'), r'\1Endkristály-sugarak'),
    (re.compile(r'az Endkristály-örvényeken'), 'az Endkristály-sugarakon'),
    (re.compile(r'Láva széleffektje'), 'Láva széle'),  # LAVA_EDGE_EFFECT, Hiveko 28 Nov
    # ACT (Hiveko 28 Nov): name shows (ACT), tooltip spells out Advanced Color Tracing
    (re.compile(r'(?m)^(option\.COLORED_LIGHTING=Fejlett színkövetés)( §e\[\*\]§r)$'), r'\1 (ACT)\2'),
    (re.compile(r'(?m)^(screen\.ACT_SETTINGS=Fejlett színkövetés)$'), r'\1 (ACT)'),
    (re.compile(r'(?m)^(option\.COLORED_LIGHTING\.comment=)(?!Fejlett színkövetés)'), r'\1Fejlett színkövetés (ACT, Advanced Color Tracing): '),
    (re.compile(r'(Advanced Color Tracing\): )A Complementary Shaders funkciója\. Voxelizálással'), r'\1a Complementary Shaders funkciója. Voxelizálással'),
    (re.compile(r'(Advanced Color Tracing\): )Voxelizálással'), r'\1voxelizálással'),
    # Lightmap Normals = Egyenetlenség blokkfényben (Hiveko 28 Nov)
    (re.compile(r'(?m)^((?:screen|option)\.DIRECTIONAL_LIGHTMAP_NORMALS(?:_SETTINGS)?=)Fénytérkép-normálok$'), r'\1Egyenetlenség blokkfényben'),
    (re.compile(r'(?m)^(option\.DIRECTIONAL_LIGHTMAP_NORMALS\.comment=)Ezzel a beépített normáltérképek a blokkfénnyel is működnek\.'),
     r'\1A generált felületi egyenetlenség (GN) a blokkok fényében is látszik: a fáklyák, lámpások és a kézi fényforrás felé eső oldal világosabb, a másik árnyékosabb.'),
    # Lightmap Curves = Fényerőgörbék (Hiveko 28 Nov); tooltips from lib/lighting (smoothLighting, mainLighting)
    (re.compile(r'Fénytérképgörbék'), 'Fényerőgörbék'),
    (re.compile(r'(Felső|Alsó) fénytérképgörbe'), r'\1 fényerőgörbe'),
    (re.compile(r'(?m)^(option\.LIGHTMAP_CURVES\.comment=)A világ fénytérképgörbéit állítja\.'), r'\1Azt állítja be, hogyan halványul a blokkok fénye a fényforrástól távolodva.'),
    (re.compile(r'(?m)^(option\.UPPER_LIGHTMAP_CURVE\.comment=)A felső fényerőgörbe intenzitását állítja'), r'\1A fényforrás közvetlen közelének fényereje. Nagyobb értéknél erősebb, élesebb a fény a fáklya körül, kisebbnél lágyabb.'),
    (re.compile(r'(?m)^(option\.LOWER_LIGHTMAP_CURVE\.comment=)Az alsó (?:fényerő|fénytérkép)görbe intenzitását állítja'), r'\1A fényforrástól távolabbi, halvány fény erőssége. Nagyobb értéknél messzebbre ér a fény, kisebbnél hamarabb sötétedik. 0: csak a fényforrás közvetlen környéke világos.'),
    (re.compile(r'(?m)^(option\.UPPER_LIGHTMAP_CURVE\.comment=)A felső fénytérképgörbe intenzitását állítja'), r'\1A fényforrás közvetlen közelének fényereje. Nagyobb értéknél erősebb, élesebb a fény a fáklya körül, kisebbnél lágyabb.'),
    # Moss / sand overlay (Hiveko 28 Nov): names and tooltips from lib/materials/overlayNoise*.glsl
    (re.compile(r'(?m)^(screen\.OVERLAY_NOISE=)[^\r\n]*'), r'\1Moha- és homokréteg'),
    (re.compile(r'(?m)^(screen\.OVERLAY_NOISE)(=[^\r\n]*?)(?=\r?$)(?!\r?\nscreen\.OVERLAY_NOISE\.comment=)'), r'\1\2\n\1.comment=Pixeles moha- vagy homokréteget terít a blokkokra a közeledben, hogy a táj benőttnek vagy homokkal belepettnek látsszon. Alapból mindkettő ki van kapcsolva.'),
    (re.compile(r'(?m)^(screen\.MOSS_NOISE_SETTINGS=)[^\r\n]*'), r'\1Moharéteg beállításai'),
    (re.compile(r'(?m)^(screen\.SAND_NOISE_SETTINGS=)[^\r\n]*'), r'\1Homokréteg beállításai'),
    (re.compile(r'(?m)^(option\.MOSS_NOISE=)[^\r\n]*'), r'\1Moharéteg'),
    (re.compile(r'(?m)^(option\.MOSS_NOISE)(=[^\r\n]*?)(?=\r?$)(?!\r?\noption\.MOSS_NOISE\.comment=)'), r'\1\2\n\1.comment=Foltokban zöld, pixeles mohát terít a blokkok tetejére a közeledben. Alapból csak buja barlangokban (lásd: Moha helye).'),
    (re.compile(r'(?m)^(option\.SAND_NOISE=)[^\r\n]*'), r'\1Homokréteg'),
    (re.compile(r'(?m)^(option\.SAND_NOISE)(=[^\r\n]*?)(?=\r?$)(?!\r?\noption\.SAND_NOISE\.comment=)'), r'\1\2\n\1.comment=Foltokban homokport terít a blokkok tetejére a közeledben, alapból csak homokos biomokban (badlandben vörös homokkal). Mélyen a föld alatt elhalványul.'),
    (re.compile(r'(?m)^(option\.MOSS_NOISE_INTENSITY=)[^\r\n]*'), r'\1Mintázat erőssége'),
    (re.compile(r'(?m)^(option\.MOSS_NOISE_INTENSITY)(=[^\r\n]*?)(?=\r?$)(?!\r?\noption\.MOSS_NOISE_INTENSITY\.comment=)'), r'\1\2\n\1.comment=A réteg színének pixeles tarkasága.'),
    (re.compile(r'(?m)^(option\.SAND_NOISE_INTENSITY=)[^\r\n]*'), r'\1Mintázat erőssége'),
    (re.compile(r'(?m)^(option\.SAND_NOISE_INTENSITY)(=[^\r\n]*?)(?=\r?$)(?!\r?\noption\.SAND_NOISE_INTENSITY\.comment=)'), r'\1\2\n\1.comment=A réteg színének pixeles tarkasága.'),
    (re.compile(r'(?m)^(option\.MOSS_NOISE_REMOVE_INTENSITY=)[^\r\n]*'), r'\1Ritkítás'),
    (re.compile(r'(?m)^(option\.MOSS_NOISE_REMOVE_INTENSITY)(=[^\r\n]*?)(?=\r?$)(?!\r?\noption\.MOSS_NOISE_REMOVE_INTENSITY\.comment=)'), r'\1\2\n\1.comment=Nagyobb értéknél több a csupasz folt, kevesebb helyen van moha.'),
    (re.compile(r'(?m)^(option\.SAND_NOISE_REMOVE_INTENSITY=)[^\r\n]*'), r'\1Ritkítás'),
    (re.compile(r'(?m)^(option\.SAND_NOISE_REMOVE_INTENSITY)(=[^\r\n]*?)(?=\r?$)(?!\r?\noption\.SAND_NOISE_REMOVE_INTENSITY\.comment=)'), r'\1\2\n\1.comment=Nagyobb értéknél több a csupasz folt, kevesebb helyen van homok.'),
    (re.compile(r'(?m)^(option\.MOSS_NOISE_DISTANCE=)[^\r\n]*'), r'\1Moharéteg távolsága'),
    (re.compile(r'(?m)^(option\.MOSS_NOISE_DISTANCE)(=[^\r\n]*?)(?=\r?$)(?!\r?\noption\.MOSS_NOISE_DISTANCE\.comment=)'), r'\1\2\n\1.comment=Milyen messzire látszik a réteg körülötted.'),
    (re.compile(r'(?m)^(option\.SAND_NOISE_DISTANCE=)[^\r\n]*'), r'\1Homokréteg távolsága'),
    (re.compile(r'(?m)^(option\.SAND_NOISE_DISTANCE)(=[^\r\n]*?)(?=\r?$)(?!\r?\noption\.SAND_NOISE_DISTANCE\.comment=)'), r'\1\2\n\1.comment=Milyen messzire látszik a réteg körülötted.'),
    (re.compile(r'(?m)^(option\.MOSS_SIDE_INTENSITY=)[^\r\n]*'), r'\1Moha a falakon'),
    (re.compile(r'(?m)^(option\.MOSS_SIDE_INTENSITY)(=[^\r\n]*?)(?=\r?$)(?!\r?\noption\.MOSS_SIDE_INTENSITY\.comment=)'), r'\1\2\n\1.comment=Mennyire kúszik fel a réteg a blokkok oldalára. 0: csak a tetejükön.'),
    (re.compile(r'(?m)^(option\.SAND_SIDE_INTENSITY=)[^\r\n]*'), r'\1Homok a falakon'),
    (re.compile(r'(?m)^(option\.SAND_SIDE_INTENSITY)(=[^\r\n]*?)(?=\r?$)(?!\r?\noption\.SAND_SIDE_INTENSITY\.comment=)'), r'\1\2\n\1.comment=Mennyire kúszik fel a réteg a blokkok oldalára. 0: csak a tetejükön.'),
    (re.compile(r'(?m)^(option\.MOSS_TRANSPARENCY)(=[^\r\n]*?)(?=\r?$)(?!\r?\noption\.MOSS_TRANSPARENCY\.comment=)'), r'\1\2\n\1.comment=Mennyire látszik át alatta a blokk eredeti textúrája.'),
    (re.compile(r'(?m)^(option\.SAND_TRANSPARENCY)(=[^\r\n]*?)(?=\r?$)(?!\r?\noption\.SAND_TRANSPARENCY\.comment=)'), r'\1\2\n\1.comment=Mennyire látszik át alatta a blokk eredeti textúrája.'),
    (re.compile(r'(?m)^(option\.SAND_IN_CAVES)(=[^\r\n]*?)(?=\r?$)(?!\r?\noption\.SAND_IN_CAVES\.comment=)'), r'\1\2\n\1.comment=Kikapcsolva a homok csak ott jelenik meg, ahová besüt az ég, és a fényforrások közelében eltűnik.'),
    (re.compile(r'(?m)^(option\.SAND_CONDITION=)[^\r\n]*'), r'\1Homok helye'),
    # Bedrock Noise: a faint moving starry pattern in the void under bedrock (lib/atmospherics/bedrockNoise.glsl), Hiveko 28 Nov
    (re.compile(r'(?m)^(option\.BEDROCK_NOISE=)Alapkőzaj$'), r'\1Alapkő alatti mintázat'),
    (re.compile(r'(?m)^(option\.BEDROCK_NOISE\.comment=)Zajeffektet ad az alapkő alá az Alvilágban és a Felvilágban\.'),
     r'\1Halvány, lassan mozgó, csillagszerű mintázatot rajzol az alapkő alatti ürességbe a Felvilágban és az Alvilágban, ha lefelé nézel. Az alapkőhöz közel erősebb.'),
    # Hiveko 28 Nov: Overworld = Felszíni világ, Pale Garden = Fakó liget, Illusioner = Illuzionista (last, so they win)
    (re.compile(r'Felvilág-sugar'), 'Éjszakai sugar'),
    (re.compile(r'Felszíni sugar'), 'Éjszakai sugar'),
    (re.compile(r'FELVILÁG'), 'FELSZÍNI VILÁG'),
    (re.compile(r'felvilág-mappa'), 'mappa a Felszíni világhoz'),
    (re.compile(r'Felvilági'), 'Felszíni'),
    (re.compile(r'felvilági'), 'felszíni'),
    (re.compile(r'Felvilág'), 'Felszíni világ'),
    (re.compile(r'felvilág'), 'felszíni világ'),
    (re.compile(r'Fakó kert'), 'Fakó liget'),
    (re.compile(r'\b([Aa]) szemfényvesztő'), r'\1z szemfényvesztő'),
    (re.compile(r'szemfényvesztők'), 'illuzionisták'),
    (re.compile(r'Szemfényvesztő'), 'Illuzionista'),
    (re.compile(r'szemfényvesztő'), 'illuzionista'),
    (re.compile(r'Fényerőszintek mutatása'), 'Fényerőszint megjelenítése'),  # SHOW_LIGHT_LEVEL, Hiveko 28 Nov
    (re.compile(r'Hullámzó víz normáljai'), 'Vízfelszín hullámai'),  # WATER_WAVE_SETTINGS, Hiveko 28 Nov
    (re.compile(r'Vízhab intenzitása'), 'Hab intenzitása'),  # Hiveko 28 Nov
    (re.compile(r'Vízfénytörés intenzitása'), 'Fénytörés intenzitása'),
    # Water Opacity Factor / Water Fog Factor (Hiveko 28 Nov; what they do: lib/materials/.../water.glsl, fog/waterFog.glsl)
    (re.compile(r'Vízláthatóság tényezője'), 'Vízfelszín áttetszősége'),
    (re.compile(r'(?m)^(option\.WATER_ALPHA_MULT\.comment=)Azt állítja be, mennyire lehet átlátni a vízen\.'),
     r'\1Azt állítja be, mennyire látszik át a vízfelszínen a meder. Csak a felszínre hat, víz alatt nem.'),
    (re.compile(r'(?m)^(option\.WATER_FOG_MULT\.comment=)Azt állítja be, milyen közelről válik opálossá a víz\. Magasabb értéknél közelebbről\.'),
     r'\1Azt állítja be, milyen gyorsan válik opálossá a víz a mélységgel, kívülről nézve és víz alatt is. Magasabb értéknél közelebbről.'),
    # Hiveko 28 Nov: no "Generált" in the GN names (the (GN) on the switch says it); "automatikusan generált" stays
    (re.compile(r'(?m)^(option\.GENERATED_NORMAL_ENTITY_MULT=)Gen\. normálok entitásokon$'), r'\1Felületi egyenetlenség entitásokon'),
    (re.compile(r'Víz generált felületi egyenetlensége'), 'Víz felületi egyenetlensége'),
    # only in setting names; tooltips keep "generált" (Hiveko: "in tooltips they can stay")
    (re.compile(r'(?m)^((?:\s*)(?:option|screen)\.[A-Za-z0-9_]+\s*=\s*)Generált felületi egyenetlenség'), r'\1Felületi egyenetlenség'),
    (re.compile(r'(?m)^(option\.GENERATED_NORMALS\.comment=)Felületi egyenetlenség \(GN,'), r'\1Generált felületi egyenetlenség (GN,'),
    (re.compile(r'(?m)^((?:option|screen)\.[A-Za-z0-9_]+\.comment=[^\n]*?)\b([Aa]) felületi egyenetlenség \(GN\)'), r'\1\2 generált felületi egyenetlenség (GN)'),
    # IPBR+ emission and particles (Hiveko 28 Nov), clearer tooltips
    (re.compile(r'IPBR\+ fénykibocsátási mód'), 'IPBR+ világítás forrása'),
    (re.compile(r'(?m)^(option\.IPBR_EMISSIVE_MODE\.comment=)Meghatározza, hogyan kezelje az IntegratedPBR\+ a világító felületeket\.[^\n]*?(§c\[-\]§r)'),
     r'\1Azt dönti el, mi szabja meg a blokkok világító részeit (fáklyák, ércek, láva…). Csak IPBR+: a shader beépített anyagai. labPBR > IPBR+ és seuspbr > IPBR+: ha egy forráscsomag saját anyagtextúrát (specular) ad egy blokkhoz, annak világító részei felülírják az IPBR+ világítását. \2'),
    (re.compile(r'IPBR\+ részecskefunkciók'), 'IPBR+ részecskék'),
    (re.compile(r'(?m)^(option\.IPBR_PARTICLE_FEATURES\.comment=)Több funkciót is bekapcsol a részecskéken, például a világító lávarészecskéket és a jobb színű vízrészecskéket\.'),
     r'\1Szebb részecskéket ad: például világítanak a lávából felcsapó részecskék, és élethűbb színűek a vízrészecskék.'),
    # Normal map strength = Felületi egyenetlenség (Hiveko 28 Nov); EP/Complementary also have GN, so "(forráscsomag)"
    (re.compile(r'(?m)^(option\.NORMAL_MAP_STRENGTH=)Normáltérkép erőssége$'), r'\1Felületi egyenetlenség (forráscsomag)'),
    (re.compile(r'(?m)^(\s*option\.NORMAL_MAP_MULT\s*=\s*)Normáltérkép erőssége'), r'\1Felületi egyenetlenség'),
    (re.compile(r'(?m)^(option\.NORMAL_MAP_STRENGTH\.comment=)A felületek domború részleteinek erősségét állítja\.'),
     r'\1A forráscsomag normáltérképének (felületi egyenetlenség) erőssége: a textúrák domború részletei.'),
    (re.compile(r'(?m)^(\s*option\.NORMAL_MAP_MULT)(\s*=\s*)([^\r\n]*?)(?=\r?$)(?!\r?\n\s*option\.NORMAL_MAP_MULT\.comment)'),
     r'\1\2\3\n\1.comment\2A forráscsomag normáltérképének (felületi egyenetlenség) erőssége: a textúrák domború részletei.'),
    # Custom Emission Intensity (Hiveko 28 Nov)
    (re.compile(r'Egyéni fénykibocsátás intenzitása'), 'Fénykibocsátás (forráscsomag)'),
    (re.compile(r'(?m)^(option\.CUSTOM_EMISSION_INTENSITY\.comment=)A világító felületek intenzitását állítja\.'), r'\1A forráscsomag által megadott világító részek erőssége.'),
    (re.compile(r'(?m)^(option\.EMISSION_MULTIPLIER\.comment=)A fénykibocsátást szorozza\.'), r'\1Minden világító blokk fénykibocsátását erősíti vagy gyengíti.'),
    # Hiveko 28 Nov 13:49: one word for glow
    (re.compile(r'Fénykibocsátás \(forráscsomag\)'), 'Forráscsomag fénykibocsátása'),
    (re.compile(r'IPBR\+ világítás forrása'), 'IPBR+ fénykibocsátás forrása'),
    # Redstone page (Hiveko 28 Nov)
    (re.compile(r'(?m)^(screen\.IPBR_REDSTONE=)Integrált redstone-PBR$'), r'\1Redstone IPBR+'),
    (re.compile(r'(?m)^(option\.REDSTONE_IPBR=)Redstone IntegratedPBR$'), r'\1Redstone IPBR+'),
    (re.compile(r'(?m)^(screen\.IPBR_REDSTONE\.comment=)A redstone-ra vonatkozó IntegratedPBR beállításai\.'), r'\1A redstone-blokkok IPBR+ fénykibocsátásának beállításai.'),
    (re.compile(r'(?m)^(option\.REDSTONE_IPBR_I=)Világítás erőssége$'), r'\1Fénykibocsátás erőssége'),
    (re.compile(r'(?m)^(option\.REDSTONE_IPBR_I\.comment=)A Redstone IntegratedPBR világításának erősségét állítja'), r'\1A redstone-blokkok világító pixeleinek erősségét állítja.'),
    (re.compile(r'(?m)^(screen\.MISC_EMISSIVE_SETTINGS=)Egyéb világító$'), r'\1Egyéb világító blokkok'),  # Hiveko 28 Nov
    # glow names in line (Hiveko 28 Nov)
    (re.compile(r'(?m)^(option\.GLOWING_ORE_MULT=)Ércragyogás erőssége'), r'\1Ércek fénykibocsátása'),
    (re.compile(r'(?m)^(option\.EMISSIVE_FLOWERS_STRENGTH=)Ragyogás intenzitása'), r'\1Virágok fénykibocsátása'),
    (re.compile(r'(?m)^(\s*option\.EMISSIVE_ORES_STRENGTH\s*=\s*)Világító ércek fényereje'), r'\1Ércek fénykibocsátása'),
    (re.compile(r'(?m)^(\s*option\.EMISSIVE_TRIMS_STRENGTH\s*=\s*)Világító páncéldíszek fényereje'), r'\1Páncéldíszek fénykibocsátása'),
    (re.compile(r'(?m)^(\s*option\.EMISSIVE_TYPE\s*=\s*)Mód$'), r'\1Fénykibocsátás módja'),
    (re.compile(r'(?m)^(option\.GLOWING_LICHEN=)Világító fénylő zuzmó'), r'\1Fénylő zuzmó fénye'),
    (re.compile(r'Világító részecskék kényszerítése'), 'Színes részecskék világítanak'),  # GLOWING_COLORED_PARTICLES, Hiveko 28 Nov
    (re.compile(r'sok olyan részecske is ragyogni kezd tőle'), 'sok olyan részecske is világítani kezd tőle'),
    # On/off values in capitals like Minecraft's own Hungarian (BE/KI), Hiveko 28 Nov
    (re.compile(r'^(\s*(?:§.)?)Ki(?=\s*$|\s*[(+§–])'), r'\1KI'),
    (re.compile(r'^(\s*(?:§.)?)Be(?=\s*$|\s*[(+§–])'), r'\1BE'),
    # not values: "Be- vagy kikapcsolja", "Ki száraz biomokban" (undo the first version of the rules above)
    (re.compile(r'^BE- vagy '), 'Be- vagy '),
    (re.compile(r'^KI száraz biomokban'), 'Ki száraz biomokban'),
    (re.compile(r'"Ki"'), '"KI"'),
    (re.compile(r'"Be"'), '"BE"'),
    (re.compile(r'((?:Ajánlott|Alapértelmezett|Alapérték): )Ki(?![^\W\d_])'), r'\1KI'),
    (re.compile(r'((?:Ajánlott|Alapértelmezett|Alapérték): )Be(?![^\W\d_])'), r'\1BE'),
    # Specular texture: "Tükröződés (forráscsomag)" like the normal map's "Felületi egyenetlenség (forráscsomag)", Hiveko 28 Nov
    (re.compile(r'^Spekuláris textúra$'), 'Tükröződés (forráscsomag)'),  # PBR_SPECULAR (values only reach fix())
    (re.compile(r'A spekuláris textúra segítségével "fényessé" teszi a blokkokat\.'), 'A forráscsomag tükröződési textúrája (specular) alapján "fényessé" teszi a blokkokat.'),
    (re.compile(r'^Spekuláris beállítások$'), 'Tükröződés beállításai'),  # screen.PBR_SPECULAR_SETTINGS
    (re.compile(r'fejlett tükröző visszaverődések'), 'fejlett tükröződések'),
    (re.compile(r'bármilyen tükröző visszaverődés megjelenjen'), 'bármilyen tükröződés megjelenjen'),
    (re.compile(r'a LabPBR spekuláris textúrában tárolt'), 'a forráscsomag LabPBR anyagtextúrájában (specular) tárolt'),
    # Mellow Normal Texture like EP/Complementary's normal map, Hiveko 28 Nov
    (re.compile(r'^Normáltextúra$'), 'Felületi egyenetlenség (forráscsomag)'),  # PBR_NORMAL
    (re.compile(r'A normáltextúra segítségével "3D-ssé" teszi a blokkokat\.'), 'A forráscsomag normáltérképe (felületi egyenetlenség) alapján "3D-ssé" teszi a blokkokat.'),
    (re.compile(r'^Voxelezés távolsága$'), 'Színes fények távolsága'),  # Mellow VOXEL_DISTANCE, Hiveko 28 Nov
    # Mellow lightmap = block light (as Complementary/EP "Blokkfény vibrálása"), Hiveko 28 Nov; Fast Lightmap (debug page) stays
    (re.compile(r'^Fénytérkép vibrálása$'), 'Blokkfény vibrálása'),  # LM_FLICKER
    (re.compile(r'^Fénytérkép erőssége$'), 'Blokkfény erőssége'),  # LM_FALLOFF_CURVE
    (re.compile(r'^Fénytérkép – (vörös|zöld|kék)$'), r'Blokkfény – \1'),  # LM_RED/GREEN/BLUE
    (re.compile(r'^Eső dőlésének erőssége$'), 'Eső dőlésszöge'),  # Mellow RAIN_TILT_STRENGTH, Hiveko 28 Nov
    # Mellow PCF_STRENGTH like FXAA/POM/ACT: meaning on the button, abbreviation explained in the tooltip, Hiveko 28 Nov
    (re.compile(r'^PCF erőssége$'), 'Árnyékok lágysága (PCF)'),
    (re.compile(r'^Mennyire mossa el az árnyékokat a PCF árnyékszűrő\.$'), 'Mennyire mossa el az árnyékok szélét a PCF árnyékszűrő (ha az Árnyékszűrő értéke PCF). PCF: Percentage-Closer Filtering.'),
    # "Debug" as a heading is "Hibakeresés", as in the mods' menus (Jade, malilib, EMF, Touch'n Motion…), Hiveko 28 Nov
    (re.compile(r'^Debug$'), 'Hibakeresés'),
    (re.compile(r'^(§c)?Debug beállítása(§r)?$'), r'\1Hibakeresési beállítások\2'),
    # Mellow (Vanilla Finest fix): Custom Skyboxes no longer switches Mellow's own sky off where no skybox is drawn
    (re.compile(r'^(Engedi, hogy a forráscsomagok a saját égboltjukat rajzolják ki a Mellow égboltja helyett\.) Ez a beállítás kikapcsol más effekteket, például a felhőket, a peremködöt stb\.+$'),
     r'\1 Ahol egy csomag nem rajzol égboltot, ott megmarad a Mellow saját égboltja, felhői és peremköde.'),
]
def fix(text):
    for rx, rep in RULES:
        text = rx.sub(rep, text)
    return text
if __name__ == '__main__':
    import json, pathlib
    for p in sys.argv[1:]:
        path = pathlib.Path(p)
        s = path.read_text(encoding='utf-8')
        if p.endswith('.json'):
            d = json.loads(s)
            for ns in d:
                for k, v in d[ns].items():
                    d[ns][k] = fix(v)
            new = json.dumps(d, ensure_ascii=False, indent=1)
        else:
            lines = s.split('\n'); out = []
            for l in lines:
                if '=' in l and not l.lstrip().startswith('#'):
                    k, v = l.split('=', 1)
                    l = k + '=' + fix(v.lstrip(' ')) if not v.startswith(' ') else k + '= ' + fix(v[1:]) if v.startswith(' ') and not v.startswith('  ') else k + '=' + fix(v)
                out.append(l)
            new = '\n'.join(out)
        if new != s:
            path.write_text(new, encoding='utf-8'); print('changed', p, sum(1 for a, b in zip(s.split('\n'), new.split('\n')) if a != b) if not p.endswith('.json') else '')
