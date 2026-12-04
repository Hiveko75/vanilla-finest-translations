package io.github.hiveko.vanillafinest.translations.mixin.packs;

import io.github.hiveko.vanillafinest.translations.HungarianPacks;
import net.minecraft.server.packs.repository.Pack;
import net.minecraft.server.packs.repository.PackRepository;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.ModifyArg;

import java.util.Map;

/**
 * Leaves the Hungarian-only built-in packs out of the pack list while Hungarian is not chosen ({@link HungarianPacks}).
 * Changes the list the game has just filled, right before it is copied: Packed Packs keeps a reference to that same
 * list for its pack aliases, so the packs stay out of its menus too.
 */
@Mixin(PackRepository.class)
public abstract class PackRepositoryMixin {
    @ModifyArg(method = "discoverAvailable", at = @At(value = "INVOKE",
            target = "Lcom/google/common/collect/ImmutableMap;copyOf(Ljava/util/Map;)Lcom/google/common/collect/ImmutableMap;"))
    private Map<String, Pack> vanillaFinest$hideHungarianPacks(Map<String, Pack> found) {
        HungarianPacks.removeHiddenPacks(found);
        return found;
    }
}
