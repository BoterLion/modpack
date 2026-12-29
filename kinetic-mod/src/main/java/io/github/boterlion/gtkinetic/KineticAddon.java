package io.github.boterlion.gtkinetic;

import com.gregtechceu.gtceu.api.addon.GTAddon;
import com.gregtechceu.gtceu.api.addon.IGTAddon;
import com.gregtechceu.gtceu.api.registry.registrate.GTRegistrate;

@GTAddon
public class KineticAddon implements IGTAddon {
    @Override
    public GTRegistrate getRegistrate() {
        return KineticMod.REGISTRATE;
    }

    @Override
    public void initializeAddon() {}

    @Override
    public String addonModId() {
        return KineticMod.ID;
    }
}
