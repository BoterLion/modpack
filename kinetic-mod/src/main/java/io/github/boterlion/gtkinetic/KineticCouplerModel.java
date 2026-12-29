package io.github.boterlion.gtkinetic;

import com.gregtechceu.gtceu.api.machine.MetaMachine;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.block.model.BakedQuad;
import net.minecraft.client.renderer.texture.TextureAtlasSprite;
import net.minecraft.client.resources.model.BakedModel;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.BlockAndTintGetter;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraftforge.client.model.BakedModelWrapper;
import net.minecraftforge.client.model.data.ModelData;
import net.minecraftforge.client.model.data.ModelProperty;

import javax.annotation.Nullable;
import java.util.List;

/**
 * Gives the coupler the casing of the formed hatch behind it, so the two read as one part. Client only.
 * GregTech re-renders the hatch when it forms or breaks up, which rebuilds this neighbour as well.
 */
final class KineticCouplerModel extends BakedModelWrapper<BakedModel> {
    private static final ModelProperty<TextureAtlasSprite> CASING = new ModelProperty<>();

    KineticCouplerModel(BakedModel unformed) {
        super(unformed);
    }

    @Override
    public ModelData getModelData(BlockAndTintGetter level, BlockPos pos, BlockState state, ModelData data) {
        var facing = state.getValue(KineticCouplerBlock.FACING);
        var hatchPos = pos.relative(facing.getOpposite());
        if (!(MetaMachine.getMachine(level, hatchPos) instanceof KineticInputHatch hatch) || !hatch.isFormed()) {
            return data;
        }
        var casing = hatch.getFormedAppearance(level.getBlockState(hatchPos), pos, facing);
        if (casing == null) return data;
        var sprite = Minecraft.getInstance().getBlockRenderer().getBlockModelShaper().getParticleIcon(casing);
        return data.derive().with(CASING, sprite).build();
    }

    @Override
    public List<BakedQuad> getQuads(@Nullable BlockState state, @Nullable Direction side, RandomSource random,
                                    ModelData data, @Nullable RenderType renderType) {
        var quads = super.getQuads(state, side, random, data, renderType);
        var casing = data.get(CASING);
        return casing == null ? quads : quads.stream().map(quad -> retexture(quad, casing)).toList();
    }

    private static BakedQuad retexture(BakedQuad quad, TextureAtlasSprite to) {
        var from = quad.getSprite();
        var vertices = quad.getVertices().clone();
        int stride = vertices.length / 4;
        // Block vertex layout: position (3 ints), colour (1), then u and v.
        for (int u = 4; u < vertices.length; u += stride) {
            vertices[u] = Float.floatToRawIntBits(to.getU(from.getUOffset(Float.intBitsToFloat(vertices[u]))));
            vertices[u + 1] = Float.floatToRawIntBits(to.getV(from.getVOffset(Float.intBitsToFloat(vertices[u + 1]))));
        }
        return new BakedQuad(vertices, quad.getTintIndex(), quad.getDirection(), to, quad.isShade(),
                quad.hasAmbientOcclusion());
    }
}
