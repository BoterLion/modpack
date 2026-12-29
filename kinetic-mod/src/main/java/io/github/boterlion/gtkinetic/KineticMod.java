package io.github.boterlion.gtkinetic;

import com.gregtechceu.gtceu.GTCEu;
import com.gregtechceu.gtceu.api.GTCEuAPI;
import com.gregtechceu.gtceu.api.data.RotationState;
import com.gregtechceu.gtceu.api.machine.MachineDefinition;
import com.gregtechceu.gtceu.api.machine.multiblock.PartAbility;
import com.gregtechceu.gtceu.api.machine.property.GTMachineModelProperties;
import com.gregtechceu.gtceu.api.pattern.FactoryBlockPattern;
import com.gregtechceu.gtceu.api.registry.registrate.GTRegistrate;
import com.gregtechceu.gtceu.common.data.GCYMBlocks;
import com.gregtechceu.gtceu.common.data.GTRecipeTypes;
import net.minecraft.resources.ResourceLocation;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.config.ModConfig;
import net.minecraftforge.fml.javafmlmod.FMLJavaModLoadingContext;

import static com.gregtechceu.gtceu.api.GTValues.HV;
import static com.gregtechceu.gtceu.api.pattern.Predicates.*;

@Mod(KineticMod.ID)
public class KineticMod {
    public static final String ID = "gtkinetic";
    static final GTRegistrate REGISTRATE = GTRegistrate.create(ID);
    private static final PartAbility KINETIC_INPUT = new PartAbility("gtkinetic_input");
    public static MachineDefinition KINETIC_INPUT_HATCH;
    public static MachineDefinition KINETIC_TEST_MACHINE;

    public KineticMod(FMLJavaModLoadingContext context) {
        context.getModEventBus()
                .addGenericListener(MachineDefinition.class, this::registerMachines);
        REGISTRATE.registerRegistrate();
        KineticContent.register(context.getModEventBus());
        context.registerConfig(ModConfig.Type.SERVER, KineticConfig.SPEC);
    }

    private void registerMachines(GTCEuAPI.RegisterEvent<ResourceLocation, MachineDefinition> event) {
        KINETIC_INPUT_HATCH = REGISTRATE.machine("hv_kinetic_input_hatch", KineticInputHatch::new)
                .tier(HV)
                .rotationState(RotationState.ALL)
                .abilities(KINETIC_INPUT)
                .modelProperty(GTMachineModelProperties.IS_FORMED, false)
                .overlayTieredHullModel(GTCEu.id("block/machine/part/muffler_hatch"))
                .register();

        KINETIC_TEST_MACHINE = REGISTRATE.multiblock("kinetic_test_machine", KineticTestMachine::new)
                .recipeType(GTRecipeTypes.MACERATOR_RECIPES)
                .noRecipeModifier()
                .appearanceBlock(GCYMBlocks.CASING_SECURE_MACERATION)
                .pattern(definition -> FactoryBlockPattern.start()
                        .aisle("E", "I", "S", "O", "K")
                        .where('S', controller(blocks(definition.get())))
                        .where('E', abilities(PartAbility.INPUT_ENERGY))
                        .where('I', abilities(PartAbility.IMPORT_ITEMS))
                        .where('O', abilities(PartAbility.EXPORT_ITEMS))
                        .where('K', abilities(KINETIC_INPUT))
                        .build())
                .workableCasingModel(GTCEu.id("block/casings/gcym/secure_maceration_casing"),
                        GTCEu.id("block/multiblock/gcym/large_maceration_tower"))
                .register();
    }
}
