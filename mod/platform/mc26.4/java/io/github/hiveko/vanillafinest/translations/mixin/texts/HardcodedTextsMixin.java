package io.github.hiveko.vanillafinest.translations.mixin.texts;

import org.spongepowered.asm.mixin.Mixin;

/**
 * Empty on purpose: it only makes these classes pass through {@code MixinPlugin}, where
 * {@link io.github.hiveko.vanillafinest.translations.texts.TextPatcher} makes their hard-coded texts translatable.
 * Keep the list the same as the classes in vanilla-finest-translations.texts.json. The plugin applies it only to
 * classes whose mod is installed. Priority 2000: after other mods' mixins (Head Tracker puts its compass
 * letters into LocatorBar with one).
 */
@Mixin(targets = {
        // Screenshot Gallery 2.1
        "net.hicham.screenshotgallery.gui.GalleryScreen",
        "net.hicham.screenshotgallery.gui.GalleryScreen$SortMode",
        "net.hicham.screenshotgallery.gui.ConfigScreenFactory",
        "net.hicham.screenshotgallery.util.ScreenshotMetadata",
        // Better Advancements 0.6 (its Cloth Config screen)
        "betteradvancements.fabric.config.ConfigValues",
        // Head Tracker 0.5 (compass letters on the locator bar)
        "net.minecraft.client.gui.contextualbar.LocatorBar",
        // MiniHUD 0.41 (the pack's date format setting, "Day {DAY_1}")
        "fi.dy.masa.minihud.info.world.InfoLineTimeWorldFormatted",
        // macOS Input Fixes 1.16 (its options on the Mouse Settings screen, shown on every system)
        "com.hamarb123.macos_input_fixes.client.ModOptions",
        // Cloth Config 26.3 ("Value: %d" on sliders, the search field, "Invalid Value!" in drop-down lists)
        "me.shedaniel.clothconfig2.gui.entries.IntegerSliderEntry",
        "me.shedaniel.clothconfig2.gui.entries.LongSliderEntry",
        "me.shedaniel.clothconfig2.gui.widget.SearchFieldEntry",
        "me.shedaniel.clothconfig2.gui.entries.DropdownBoxEntry$DefaultSelectionTopCellElement",
        // Better Happy Ghast Controls 1.0.6 (its whole settings screen)
        "com.paulnz.ghastcontrols.config.menu.ConfigScreen",
        // Debugify 26.3 (the bug titles on its settings screen)
        "dev.isxander.debugify.client.gui.ConfigGuiHelper",
        // SpectreLib 0.23 (Cherished Worlds' settings: enum values)
        "com.illusivesoulworks.spectrelib.config.client.screen.EditConfigScreen$EnumConfigEntry",
        "com.illusivesoulworks.spectrelib.config.client.screen.EditConfigScreen$ConfigList",
        // Key Overlay 26.3 (its settings screen)
        "me.seyit.config.ConfigScreen",
        // Mouse Tweaks 2.31 (its settings screen)
        "yalter.mousetweaks.ConfigScreen",
        // Network Protocol Disconnect 2.0.0 (its settings screen)
        "net.mobilelize.netprodis.config.ConfigMenu",
        // Toggle Nametags 2.7.9 (settings screen and chat messages)
        "sh.ndy.screens.ConfigScreen",
        "sh.ndy.ToggleNametagsModMenu",
        "sh.ndy.features.listeners.BossbarToggleListener",
        "sh.ndy.features.listeners.NametagsToggleListener",
        "sh.ndy.features.listeners.SelfNametagToggleListener",
        // EMF Compat Core 2.4.0 (its settings screen, also the Not Enough Animations addon's options)
        "strm.emfcompat.core.client.ConfigScreen",
        "strm.emfcompat.core.client.ConfigScreen$OptionEntry",
        "strm.emfcompat.core.client.ConfigScreen$HeaderEntry",
        // Puzzles Lib 26.3 (the Fabric settings screen of Fuzs's mods: Cut Through, Locked In Slots, Name Tag
        // Upgrade, Reach Behind; its setting names are made from the config keys)
        "fuzs.puzzleslib.fabric.impl.client.config.FabricConfigurationScreen",
        // Multi Key Bindings 1.4 (the Visible / Hidden buttons in its key visibility edit mode)
        "us.kenny.core.MultiKeyBindingEntry",
        "us.kenny.core.profile.KeyEntryVisibilityController",
        // Axiom 6.2 (its chat messages: tips on joining, server permissions, file and blueprint notices; its toasts and
        // overlay messages; the values and key hints shown at display and marker entities)
        "com.moulberry.axiom.AxiomClient",
        "com.moulberry.axiom.ClientEvents",
        "com.moulberry.axiom.clipboard.Clipboard",
        "com.moulberry.axiom.clipboard.Placement",
        "com.moulberry.axiom.world_modification.Dispatcher",
        "com.moulberry.axiom.displayentity.DisplayEntityManipulator",
        "com.moulberry.axiom.marker.MarkerEntityManipulator",
        "com.moulberry.axiom.editor.EditorUI",
        "com.moulberry.axiom.editor.windows.BlueprintCreateWindow",
        "com.moulberry.axiom.editor.windows.MainMenuBar",
        "com.moulberry.axiom.editor.windows.clipboard.BlueprintBrowserWindow",
        "com.moulberry.axiom.restrictions.ClientRestrictions",
        "com.moulberry.axiom.tools.script_brush.ScriptBrushTool",
        "com.moulberry.axiom.GeneralGameFeatures",
        "com.moulberry.axiom.buildertools.SmearBuilderTool",
        "com.moulberry.axiom.tools.floodfill.FloodfillTool",
        "com.moulberry.axiom.clipboard.Selection",
        "com.moulberry.axiom.editor.windows.operations.PaletteReplaceWindow",
        "com.moulberry.axiom.utils.RegionHelper",
        "com.moulberry.axiom.capabilities.Tinker",
        "com.moulberry.axiom.operations.RebuildOperation",
        "com.moulberry.axiom.editor.windows.AllowImageAnnotationHostOverlay",
        "com.moulberry.axiom.buildertools.CloneBuilderTool",
        "com.moulberry.axiom.buildertools.MoveBuilderTool",
        // Axiom 6.1, group axiom-screens (its own screens: the introduction, the colour and gradient tabs of the
        // creative menu, display and marker entity editing, tool and toolbar switching)
        "com.moulberry.axiom.screen.AxiomIntroductionScreen",
        "com.moulberry.axiom.screen.CreativeColourScreen",
        "com.moulberry.axiom.screen.CreativeGradientScreen",
        "com.moulberry.axiom.screen.EditDisplayEntityScreen",
        "com.moulberry.axiom.screen.EditMarkerScreen",
        "com.moulberry.axiom.screen.SwitchBuilderToolScreen",
        "com.moulberry.axiom.screen.SwitchHotbarScreen",
        // Raise Sound Limit Simplified 1.4 (its Cloth Config settings screen and the button that opens it)
        "com.ishland.fabric.rsls.common.cloth_config.ConfigScreenUtils",
        // Atmospherics 2.6 (copy and paste messages of its colour pickers, the [ON] / [OFF] marks of the bulk apply and
        // bulk copy screens)
        "com.beash.atmospherics.screen.FogConfigScreen$BulkApplyScreen",
        "com.beash.atmospherics.screen.FogConfigScreen$BulkCopyOptionsScreen",
        "com.beash.atmospherics.screen.HazeConfigScreen",
        "com.beash.atmospherics.screen.NightFogScreen",
        "com.beash.atmospherics.screen.NightHazeScreen",
        "com.beash.atmospherics.screen.SkyConfigScreen",
        // Better Clouds 1.15 (the "built-in" mark of the noise presets)
        "com.qendolin.betterclouds.config.gui.NoisePresetGUI",
        // CreativeCore 2.14 (the empty ingredient picker)
        "team.creative.creativecore.common.util.ingredient.GuiCreativeIngredientHandler$4",
        // Detail Armor Bar Reconstructed 5.3 (its slider names and the number input)
        "com.redlimerl.detailab.screen.OptionsScreen",
        "com.redlimerl.detailab.screen.TextInputScreen",
        // EclipseUI 1.0 (the default title and category name of its settings screens)
        "dev.eclipseui.impl.ConfigScreenBuilderImpl",
        "dev.eclipseui.impl.ConfigScreenBuilderImpl$CategoryBuilderImpl",
        // Elytra Trails 1.6 (the message of the contrails key)
        "dbrighthd.elytratrails.ElytraTrailsKeybind",
        // Immersive Storms 1.8 (the title of its settings screen)
        "com.thedeathlycow.immersive.storms.ImmersiveStormsModMenu",
        // Iris 1.11 (its page in the Sodium video settings, the Vulkan warning, the shader pack list)
        "net.irisshaders.iris.compat.sodium.config.IrisConfig",
        "net.irisshaders.iris.gui.element.ShaderPackSelectionList",
        // LambDynamicLights 4.13 (its search fields)
        "dev.lambdaurora.lambdynlights.gui.SettingsScreen$TabContext",
        // Lumina 0.1 (the full brightness message)
        "com.barce.client.LuminaClient",
        // More Culling 1.9 ("Value:" on its sliders)
        "ca.fxco.moreculling.config.cloth.DynamicFloatSliderEntry",
        "ca.fxco.moreculling.config.cloth.DynamicIntSliderEntry",
        // Resourceful Config 6.0 (link window, select and remove buttons, an empty key)
        "com.teamresourceful.resourcefulconfig.client.components.CustomLinkModal",
        "com.teamresourceful.resourcefulconfig.client.components.options.Options",
        "com.teamresourceful.resourcefulconfig.client.components.options.misc.draggable.DraggableItem",
        "com.teamresourceful.resourcefulconfig.client.components.options.types.KeybindOptionWidget",
        // Schematic Preview 0.0.17 (the messages in the preview box)
        "ru.dimaskama.schematicpreview.gui.widget.SchematicPreviewWidget",
        // Skyboxify 3.4 (its list of skies)
        "btw.lowercase.skyboxify.screen.SkyboxListScreen",
        // Sodium 0.9 (one value of its graphics API setting)
        "net.caffeinemc.mods.sodium.client.gui.SodiumConfigBuilder",
        // Sound Physics Remastered 1.5 (the marks after the block names in its block lists)
        "com.sonicether.soundphysics.config.blocksound.BlockSoundTypeDefinition",
        "com.sonicether.soundphysics.config.blocksound.BlockTagDefinition",
        // YetAnotherConfigLib 3.9 (the empty text field)
        "dev.isxander.yacl3.gui.controllers.string.StringControllerElement"
}, priority = 2000, remap = false)
public abstract class HardcodedTextsMixin {
}
