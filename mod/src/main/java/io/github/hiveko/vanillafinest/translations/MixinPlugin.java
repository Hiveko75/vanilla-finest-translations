package io.github.hiveko.vanillafinest.translations;

import java.util.List;
import java.util.Set;

import io.github.hiveko.vanillafinest.translations.texts.TextPatcher;
import org.objectweb.asm.tree.ClassNode;
import org.spongepowered.asm.mixin.extensibility.IMixinConfigPlugin;
import org.spongepowered.asm.mixin.extensibility.IMixinInfo;

/**
 * Applies each module's mixins only when the mod it belongs to is installed in a version the module was
 * made for ({@link ModuleCheck}): mixin.iris.* needs Iris, mixin.gnetum.* Gnetum, mixin.esm.* Extreme
 * Sound Muffler. Otherwise they are skipped, so nothing fails at startup. The data pack texts and editor
 * mixins only touch Minecraft's own classes and always apply (the editor module checks its mods itself).
 *
 * <p>mixin.texts.HardcodedTextsMixin is empty: it only brings the classes listed in
 * vanilla-finest-translations.texts.json here, applied to those whose mod is installed, and
 * {@link #postApply} lets {@link TextPatcher} make their hard-coded texts translatable.
 */
public class MixinPlugin implements IMixinConfigPlugin {
    @Override
    public void onLoad(String mixinPackage) {
    }

    @Override
    public String getRefMapperConfig() {
        return null;
    }

    @Override
    public boolean shouldApplyMixin(String targetClassName, String mixinClassName) {
        if (mixinClassName.contains(".mixin.texts.")) return TextPatcher.wanted(targetClassName);
        String key = moduleKey(mixinClassName);
        return key == null || ModuleCheck.matches(key);
    }

    /** The {@link ModuleCheck} key a mixin belongs to, or null for mixins that always apply. */
    static String moduleKey(String mixinClassName) {
        if (mixinClassName.endsWith(".mixin.iris.IrisLanguageMixin")) return "iris.lang";
        if (mixinClassName.endsWith(".mixin.iris.ShaderMenuTextsMixin")) return "iris.menutexts";
        if (mixinClassName.contains(".mixin.gnetum.")) return "gnetum";
        if (mixinClassName.contains(".mixin.esm.")) return "extremesoundmuffler";
        return null;
    }

    @Override
    public void acceptTargets(Set<String> myTargets, Set<String> otherTargets) {
    }

    @Override
    public List<String> getMixins() {
        return null;
    }

    @Override
    public void preApply(String targetClassName, ClassNode targetClass, String mixinClassName, IMixinInfo mixinInfo) {
    }

    @Override
    public void postApply(String targetClassName, ClassNode targetClass, String mixinClassName, IMixinInfo mixinInfo) {
        if (mixinClassName.contains(".mixin.texts.")) {
            TextPatcher.patch(targetClassName, targetClass);
        }
    }
}
