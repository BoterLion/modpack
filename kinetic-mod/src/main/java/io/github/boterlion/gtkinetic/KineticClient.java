package io.github.boterlion.gtkinetic;

import com.simibubi.create.AllPartialModels;
import com.simibubi.create.content.kinetics.base.KineticBlockEntity;
import com.simibubi.create.content.kinetics.base.KineticBlockEntityRenderer;
import com.simibubi.create.content.kinetics.base.OrientedRotatingVisual;
import dev.engine_room.flywheel.lib.visualization.SimpleBlockEntityVisualizer;
import net.createmod.catnip.render.CachedBuffers;
import net.createmod.catnip.render.SuperByteBuffer;
import net.minecraft.client.renderer.block.BlockModelShaper;
import net.minecraft.client.renderer.blockentity.BlockEntityRendererProvider;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.client.event.EntityRenderersEvent;
import net.minecraftforge.client.event.ModelEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.event.lifecycle.FMLClientSetupEvent;

/** The coupler's looks: casing and turning half shaft. Client only: nothing else may refer to this class. */
@Mod.EventBusSubscriber(modid = KineticMod.ID, value = Dist.CLIENT, bus = Mod.EventBusSubscriber.Bus.MOD)
public final class KineticClient {
    @SubscribeEvent
    public static void clientSetup(FMLClientSetupEvent event) {
        SimpleBlockEntityVisualizer.builder(KineticContent.COUPLER_ENTITY.get())
                .factory(OrientedRotatingVisual.of(AllPartialModels.SHAFT_HALF))
                .neverSkipVanillaRender()
                .apply();
    }

    @SubscribeEvent
    public static void wrapCouplerModels(ModelEvent.ModifyBakingResult event) {
        for (var state : KineticContent.COUPLER.get().getStateDefinition().getPossibleStates()) {
            event.getModels().computeIfPresent(BlockModelShaper.stateToModelLocation(state),
                    (location, model) -> new KineticCouplerModel(model));
        }
    }

    @SubscribeEvent
    public static void renderers(EntityRenderersEvent.RegisterRenderers event) {
        event.registerBlockEntityRenderer(KineticContent.COUPLER_ENTITY.get(), Renderer::new);
    }

    // Used when Flywheel is off; Create's renderer does nothing while Flywheel draws.
    private static final class Renderer extends KineticBlockEntityRenderer<KineticBlockEntity> {
        private Renderer(BlockEntityRendererProvider.Context context) {
            super(context);
        }

        @Override
        protected SuperByteBuffer getRotatedModel(KineticBlockEntity entity, BlockState state) {
            return CachedBuffers.partialFacing(AllPartialModels.SHAFT_HALF, state);
        }
    }
}
