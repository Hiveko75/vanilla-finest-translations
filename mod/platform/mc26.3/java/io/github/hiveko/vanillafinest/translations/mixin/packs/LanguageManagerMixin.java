package io.github.hiveko.vanillafinest.translations.mixin.packs;

import io.github.hiveko.vanillafinest.translations.HungarianPacks;
import net.minecraft.client.resources.language.LanguageManager;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/**
 * Runs after every language load, the full resource reload as well as Language Reload's quick one: when Hungarian
 * was added to or removed from the languages, the pack list is brought up to date ({@link HungarianPacks}).
 */
@Mixin(LanguageManager.class)
public abstract class LanguageManagerMixin {
    @Inject(method = "onResourceManagerReload", at = @At("TAIL"))
    private void vanillaFinest$checkHungarian(CallbackInfo ci) {
        HungarianPacks.languagesReloaded();
    }
}
