package io.github.boterlion.gtkinetic;

import com.mojang.logging.LogUtils;
import net.minecraftforge.fml.common.Mod;

@Mod(KineticMod.ID)
public class KineticMod {
    public static final String ID = "gtkinetic";

    public KineticMod() {
        LogUtils.getLogger().info("GT Kinetic loaded");
    }
}
