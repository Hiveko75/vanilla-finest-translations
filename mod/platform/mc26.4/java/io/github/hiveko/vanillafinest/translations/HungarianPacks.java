package io.github.hiveko.vanillafinest.translations;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.resource.v1.ResourceLoader;
import net.fabricmc.fabric.api.resource.v1.pack.PackActivationType;
import net.fabricmc.loader.api.FabricLoader;
import net.fabricmc.loader.api.ModContainer;
import net.minecraft.client.Minecraft;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.Identifier;
import net.minecraft.server.packs.repository.Pack;
import net.minecraft.server.packs.repository.PackRepository;

import java.util.ArrayList;
import java.util.Collection;
import java.util.List;
import java.util.Map;
import java.util.Set;

/**
 * The resource packs built into the jar (26.3) and listed under Resource Packs like any other pack, so the
 * translations always match the code that makes the texts translatable:
 * <ul>
 *   <li>{@code vanilla-finest-translations:hungarian}: Hungarian Translations, the main pack. On by default;
 *       it can be moved or switched off in the list.</li>
 *   <li>{@code …:hungarian_axiom_editor} and {@code …:hungarian_flashback_editor}: its editor add-ons, off by
 *       default.</li>
 *   <li>{@code …:hungarian_colourful_containers}: Colourful Containers Fixes, off by default (the Vanilla Finest
 *       packs' resource pack profiles switch it on). Coloured ON/OFF values in English and Hungarian, and
 *       Colourful Containers' own texts in Hungarian.</li>
 * </ul>
 * The three Hungarian-only packs exist only while Hungarian is one of the chosen languages (the game's language
 * or one of Language Reload's further languages): otherwise they are left out of the pack list
 * ({@link #removeHiddenPacks}), so neither the Resource Packs screen nor Packed Packs shows them, and profiles
 * that name them skip them. When Hungarian is added or removed later, the list is refreshed
 * ({@link #languagesReloaded}); on adding, Hungarian Translations is switched on again right below Colourful
 * Containers Fixes (where the Vanilla Finest profiles have it). Colourful Containers Fixes is always listed.
 * <p>
 * The packs are folders under {@code resourcepacks/} in the jar. Needs Fabric API (its resource loader);
 * without it the modules still work and the packs are just not there.
 */
public class HungarianPacks implements ClientModInitializer {
    public static final String MAIN = "hungarian";
    public static final String COLOURFUL_CONTAINERS = "hungarian_colourful_containers";
    public static final String AXIOM_EDITOR = "hungarian_axiom_editor";
    public static final String FLASHBACK_EDITOR = "hungarian_flashback_editor";

    static final String HUNGARIAN = "hu_hu";
    /** The packs that are only listed while Hungarian is chosen. */
    static final Set<String> HUNGARIAN_ONLY = Set.of(packId(MAIN), packId(AXIOM_EDITOR), packId(FLASHBACK_EDITOR));

    /** Whether Hungarian was chosen at the last language load; null before the first one. */
    private static Boolean lastChosen;
    /** Whether Hungarian Translations was registered (Fabric API present); without it there is nothing to hide. */
    private static boolean registered;

    @Override
    public void onInitializeClient() {
        FabricLoader loader = FabricLoader.getInstance();
        if (!loader.isModLoaded("fabric-resource-loader-v1")) {
            VanillaFinestTranslations.LOGGER.warn("Fabric API is not installed: the built-in Hungarian resource packs are not available");
            return;
        }
        ModContainer mod = loader.getModContainer(VanillaFinestTranslations.MOD_ID).orElseThrow();
        registered = register(mod, MAIN, "Hungarian Translations", PackActivationType.DEFAULT_ENABLED);
        boolean ok = registered
                & register(mod, COLOURFUL_CONTAINERS, "Colourful Containers Fixes", PackActivationType.NORMAL)
                & register(mod, AXIOM_EDITOR, "Hungarian Translations - Axiom Editor", PackActivationType.NORMAL)
                & register(mod, FLASHBACK_EDITOR, "Hungarian Translations - Flashback Editor", PackActivationType.NORMAL);
        if (ok) VanillaFinestTranslations.LOGGER.info("Built-in resource packs registered (Hungarian Translations, two Hungarian add-ons, Colourful Containers Fixes)");
    }

    private static boolean register(ModContainer mod, String path, String name, PackActivationType activation) {
        Identifier id = Identifier.fromNamespaceAndPath(VanillaFinestTranslations.MOD_ID, path);
        boolean ok = ResourceLoader.registerBuiltinPack(id, mod, Component.literal(name), activation);
        if (!ok) VanillaFinestTranslations.LOGGER.warn("Could not register the built-in resource pack {}", id);
        return ok;
    }

    /** The pack id as the pack list knows it ({@code vanilla-finest-translations:<path>}). */
    static String packId(String path) {
        return VanillaFinestTranslations.MOD_ID + ":" + path;
    }

    /**
     * The chosen languages: the game's language, then Language Reload's further languages (read from its
     * settings, which are there before the game's language manager exists).
     */
    static List<String> chosenLanguages() {
        List<String> out = new ArrayList<>();
        Minecraft mc = Minecraft.getInstance();
        if (mc != null) {
            if (mc.getLanguageManager() != null) out.add(mc.getLanguageManager().getSelected());
            else if (mc.options != null) out.add(mc.options.languageCode);
        }
        if (FabricLoader.getInstance().isModLoaded("languagereload")) {
            try {
                Class<?> config = Class.forName("jerozgen.languagereload.config.Config");
                Object settings = config.getMethod("getInstance").invoke(null);
                if (settings != null && config.getField("fallbacks").get(settings) instanceof Collection<?> more) {
                    for (Object code : more) out.add(String.valueOf(code));
                }
            } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
                VanillaFinestTranslations.LOGGER.debug("Could not read Language Reload's languages", e);
            }
        }
        return out;
    }

    static boolean hungarianChosen() {
        for (String code : chosenLanguages()) if (HUNGARIAN.equalsIgnoreCase(code)) return true;
        return false;
    }

    /**
     * Takes the Hungarian-only packs out of a pack list that is being built, unless Hungarian is chosen. Works on
     * the list itself, before the game copies it, so Packed Packs (which keeps its own reference to the same list)
     * doesn't see them either. Data pack lists never contain these packs and are left alone.
     */
    public static void removeHiddenPacks(Map<String, Pack> found) {
        boolean has = false;
        for (String id : HUNGARIAN_ONLY) has |= found.containsKey(id);
        if (!has || hungarianChosen()) return;
        found.keySet().removeAll(HUNGARIAN_ONLY);
    }

    /**
     * After every language load: when Hungarian was added or removed, the pack list is brought up to date. At the
     * first language load of a session the list is only checked against the languages (in case Language Reload's
     * settings could not be read yet when the list was first built).
     */
    public static void languagesReloaded() {
        if (!registered) return;
        boolean chosen = hungarianChosen();
        Boolean before = lastChosen;
        lastChosen = chosen;
        Minecraft mc = Minecraft.getInstance();
        boolean listed = mc.getResourcePackRepository().isAvailable(packId(MAIN));
        if (before == null ? chosen == listed : before == chosen) return;
        mc.execute(() -> updatePackList(mc, chosen));
    }

    private static void updatePackList(Minecraft mc, boolean chosen) {
        PackRepository repo = mc.getResourcePackRepository();
        String main = packId(MAIN);
        boolean wasSelected = repo.getSelectedIds().contains(main);
        repo.reload(); // lists or leaves out the Hungarian-only packs; left-out packs drop out of the selection
        if (chosen && !wasSelected && repo.isAvailable(main)) {
            List<String> ids = new ArrayList<>(repo.getSelectedIds()); // lowest priority first
            ids.remove(main);
            int fixes = ids.indexOf(packId(COLOURFUL_CONTAINERS));
            if (fixes >= 0) ids.add(fixes, main); else ids.add(main);
            repo.setSelected(ids);
        }
        VanillaFinestTranslations.LOGGER.info(chosen
                ? "Hungarian was added to the languages: the Hungarian resource packs are listed again"
                : "Hungarian is no longer one of the languages: the Hungarian resource packs are hidden");
        mc.options.updateResourcePacks(repo); // saves options.txt and reloads the resources when the list changed
    }
}
