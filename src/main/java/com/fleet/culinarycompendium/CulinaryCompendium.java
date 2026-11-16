package com.fleet.culinarycompendium;

import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.ModContainer;
import net.neoforged.fml.common.Mod;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

@Mod(CulinaryCompendium.MOD_ID)
public class CulinaryCompendium {
    public static final String MOD_ID = "culinary_compendium";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

    public CulinaryCompendium(IEventBus modEventBus, ModContainer modContainer) {
        LOGGER.info("Initializing Culinary Compendium compatibility layer.");
    }
}
