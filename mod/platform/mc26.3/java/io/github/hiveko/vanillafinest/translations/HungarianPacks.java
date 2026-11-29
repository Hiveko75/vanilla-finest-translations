package io.github.hiveko.vanillafinest.translations;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.resource.v1.ResourceLoader;
import net.fabricmc.fabric.api.resource.v1.pack.PackActivationType;
import net.fabricmc.loader.api.FabricLoader;
import net.fabricmc.loader.api.ModContainer;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.Identifier;

/**
 * The Hungarian resource packs, built into the jar (26.3) and listed under Resource Packs like any other
 * pack, so the translations always match the code that makes the texts translatable:
 * <ul>
 *   <li>{@code vanilla-finest-translations:hungarian}: Hungarian Translations, the main pack. On by default;
 *       it can be moved or switched off in the list.</li>
 *   <li>{@code vanilla-finest-translations:hungarian_colourful_containers}, {@code …:hungarian_axiom_editor}
 *       and {@code …:hungarian_flashback_editor}: its add-ons, off by default (the Vanilla Finest packs'
 *       resource pack profiles switch Colourful Containers on).</li>
 * </ul>
 * The packs are folders under {@code resourcepacks/} in the jar. Needs Fabric API (its resource loader);
 * without it the modules still work and the packs are just not there.
 */
public class HungarianPacks implements ClientModInitializer {
    public static final String MAIN = "hungarian";
    public static final String COLOURFUL_CONTAINERS = "hungarian_colourful_containers";
    public static final String AXIOM_EDITOR = "hungarian_axiom_editor";
    public static final String FLASHBACK_EDITOR = "hungarian_flashback_editor";

    @Override
    public void onInitializeClient() {
        FabricLoader loader = FabricLoader.getInstance();
        if (!loader.isModLoaded("fabric-resource-loader-v1")) {
            VanillaFinestTranslations.LOGGER.warn("Fabric API is not installed: the built-in Hungarian resource packs are not available");
            return;
        }
        ModContainer mod = loader.getModContainer(VanillaFinestTranslations.MOD_ID).orElseThrow();
        boolean ok = register(mod, MAIN, "Hungarian Translations", PackActivationType.DEFAULT_ENABLED)
                & register(mod, COLOURFUL_CONTAINERS, "Hungarian Translations - Colourful Containers", PackActivationType.NORMAL)
                & register(mod, AXIOM_EDITOR, "Hungarian Translations - Axiom Editor", PackActivationType.NORMAL)
                & register(mod, FLASHBACK_EDITOR, "Hungarian Translations - Flashback Editor", PackActivationType.NORMAL);
        if (ok) VanillaFinestTranslations.LOGGER.info("Hungarian resource packs registered (Hungarian Translations and three add-ons)");
    }

    private static boolean register(ModContainer mod, String path, String name, PackActivationType activation) {
        Identifier id = Identifier.fromNamespaceAndPath(VanillaFinestTranslations.MOD_ID, path);
        boolean ok = ResourceLoader.registerBuiltinPack(id, mod, Component.literal(name), activation);
        if (!ok) VanillaFinestTranslations.LOGGER.warn("Could not register the built-in resource pack {}", id);
        return ok;
    }
}
