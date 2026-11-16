package com.fleet.culinarycompendium.compat.emi;

import com.fleet.culinarycompendium.CulinaryCompendium;
import dev.emi.emi.api.EmiEntrypoint;
import dev.emi.emi.api.EmiPlugin;
import dev.emi.emi.api.EmiRegistry;
import dev.emi.emi.api.recipe.EmiRecipeCategory;
import dev.emi.emi.api.stack.EmiStack;
import net.minecraft.resources.Identifier;

@EmiEntrypoint
public class CulinaryEmiPlugin implements EmiPlugin {
    public static final EmiRecipeCategory RESTAURANT_CATEGORY = new EmiRecipeCategory(
            Identifier.fromNamespaceAndPath(CulinaryCompendium.MOD_ID, "restaurant"),
            EmiStack.of(net.minecraft.world.item.Items.COOKED_BEEF)
    );

    @Override
    public void register(EmiRegistry registry) {
        registry.addCategory(RESTAURANT_CATEGORY);
    }
}
