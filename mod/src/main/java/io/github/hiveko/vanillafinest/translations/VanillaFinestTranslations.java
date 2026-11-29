package io.github.hiveko.vanillafinest.translations;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.loader.api.FabricLoader;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * Vanilla Finest Translations: everything the Vanilla Finest modpacks need to show other mods, shader
 * packs and data packs in the player's language. The code makes texts translatable that are not (the
 * modules below); the translations themselves are resource packs, and the Hungarian ones are built into
 * the 26.3 jar ({@code HungarianPacks}). English corrections are not here: they are in Vanilla Finest Fixes.
 *
 * <ul>
 *   <li><b>Hard-coded texts</b> (texts/, 26.3): texts written into other mods' code become translatable
 *       ({@code vanilla-finest-translations.<mod>.<name>}; the list is vanilla-finest-translations.texts.json).</li>
 *   <li><b>Data pack texts</b> (26.3): plain advancement, chat, action bar and title texts from data packs
 *       ({@code vanilla-finest-translations.dp.<the English text>}).</li>
 *   <li><b>Shader menus</b> (26.3): shader pack menu texts from resource packs, and resource packs' Iris
 *       texts win over Iris' own language files again.</li>
 *   <li><b>Extreme Sound Muffler</b> (26.3): block and sound names in the game's language.</li>
 *   <li><b>Editors</b> (26.3): Axiom's and Flashback's editors stay English while their add-on is off.</li>
 *   <li><b>Gnetum</b> (gnetum/, all versions): its page in Video Settings follows the current language.</li>
 * </ul>
 * Each module only runs when its mod is installed in a version it was made for ({@link ModuleCheck}).
 */
public class VanillaFinestTranslations implements ClientModInitializer {
    public static final String MOD_ID = "vanilla-finest-translations";
    public static final Logger LOGGER = LoggerFactory.getLogger("Vanilla Finest Translations");

    @Override
    public void onInitializeClient() {
        if (check("Gnetum", "gnetum")) {
            LOGGER.info("Gnetum module active (its page in Video Settings follows the current language)");
        }
        if (check("Extreme Sound Muffler", "extremesoundmuffler")) {
            LOGGER.info("Extreme Sound Muffler module active (block and sound names in the game's language)");
        }
        if (ModuleCheck.inThisVersion("iris.menutexts") && FabricLoader.getInstance().isModLoaded("iris")) {
            report("Iris language fix", "iris.lang");
            report("Shader menu texts from resource packs", "iris.menutexts");
        }
    }

    private static void report(String module, String key) {
        if (ModuleCheck.matches(key)) {
            LOGGER.info("{} active", module);
        } else {
            LOGGER.info("{} off: made for {}, found {}", module, ModuleCheck.expectedText(key),
                    ModuleCheck.installedVersion(ModuleCheck.modId(key)));
        }
    }

    /**
     * True when the module is in this jar and its mod is installed in a version it was made for. When the
     * mod is installed in another version, logs that the module is off. Nothing is logged without the mod.
     */
    private static boolean check(String module, String key) {
        if (!ModuleCheck.inThisVersion(key) || !FabricLoader.getInstance().isModLoaded(ModuleCheck.modId(key))) {
            return false;
        }
        if (ModuleCheck.matches(key)) {
            return true;
        }
        LOGGER.warn("{} module off: made for {}, found {}", module, ModuleCheck.expectedText(key),
                ModuleCheck.installedVersion(ModuleCheck.modId(key)));
        return false;
    }
}
