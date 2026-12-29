package io.github.boterlion.gtkinetic;

import net.minecraftforge.common.ForgeConfigSpec;

public final class KineticConfig {
    public static final ForgeConfigSpec.IntValue MIN_RPM, HV_STRESS;
    static final ForgeConfigSpec SPEC;

    static {
        var builder = new ForgeConfigSpec.Builder();
        MIN_RPM = builder.comment("Lowest speed at which a Kinetic Input Hatch works.")
                .defineInRange("minimumRpm", 64, 1, 256);
        HV_STRESS = builder.comment("Stress of an HV coupler at the minimum speed. Faster rotation costs proportionally more.")
                .defineInRange("hvStress", 4096, 1, Integer.MAX_VALUE);
        SPEC = builder.build();
    }

    // Create asks for the impact in item tooltips too, before the server config exists.
    static int minRpm() {
        return SPEC.isLoaded() ? MIN_RPM.get() : MIN_RPM.getDefault();
    }

    static int hvStress() {
        return SPEC.isLoaded() ? HV_STRESS.get() : HV_STRESS.getDefault();
    }
}
