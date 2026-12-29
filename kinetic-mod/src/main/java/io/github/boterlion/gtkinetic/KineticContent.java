package io.github.boterlion.gtkinetic;

import com.simibubi.create.api.stress.BlockStressValues;
import com.simibubi.create.content.kinetics.base.KineticBlockEntity;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.Item;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraftforge.eventbus.api.IEventBus;
import net.minecraftforge.fml.event.lifecycle.FMLCommonSetupEvent;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;

/** Everything that is a plain Forge/Create registration rather than a GregTech machine. */
public final class KineticContent {
    private static final DeferredRegister<Block> BLOCKS = DeferredRegister.create(ForgeRegistries.BLOCKS, KineticMod.ID);
    private static final DeferredRegister<Item> ITEMS = DeferredRegister.create(ForgeRegistries.ITEMS, KineticMod.ID);
    private static final DeferredRegister<BlockEntityType<?>> ENTITIES =
            DeferredRegister.create(ForgeRegistries.BLOCK_ENTITY_TYPES, KineticMod.ID);
    private static final DeferredRegister<CreativeModeTab> TABS =
            DeferredRegister.create(Registries.CREATIVE_MODE_TAB, KineticMod.ID);

    public static final RegistryObject<KineticCouplerBlock> COUPLER = BLOCKS.register("kinetic_coupler",
            () -> new KineticCouplerBlock(BlockBehaviour.Properties.of().strength(2.0F).noOcclusion()));
    private static final RegistryObject<Item> COUPLER_ITEM = ITEMS.register("kinetic_coupler",
            () -> new BlockItem(COUPLER.get(), new Item.Properties()));
    static final RegistryObject<BlockEntityType<KineticBlockEntity>> COUPLER_ENTITY = ENTITIES.register("kinetic_coupler",
            () -> BlockEntityType.Builder.of(
                    (pos, state) -> new KineticBlockEntity(KineticContent.COUPLER_ENTITY.get(), pos, state),
                    COUPLER.get()).build(null));

    static {
        TABS.register("main", () -> CreativeModeTab.builder()
                .title(Component.translatable("itemGroup.gtkinetic"))
                .icon(() -> COUPLER_ITEM.get().getDefaultInstance())
                .displayItems((parameters, output) -> {
                    output.accept(COUPLER_ITEM.get());
                    output.accept(KineticMod.KINETIC_INPUT_HATCH.asStack());
                    output.accept(KineticMod.KINETIC_TEST_MACHINE.asStack());
                })
                .build());
    }

    static void register(IEventBus bus) {
        BLOCKS.register(bus);
        ITEMS.register(bus);
        ENTITIES.register(bus);
        TABS.register(bus);
        bus.addListener((FMLCommonSetupEvent event) -> event.enqueueWork(() -> BlockStressValues.IMPACTS
                .register(COUPLER.get(), () -> KineticConfig.hvStress() / (double) KineticConfig.minRpm())));
    }
}
