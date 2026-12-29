package io.github.boterlion.gtkinetic;

import com.simibubi.create.content.kinetics.base.DirectionalKineticBlock;
import com.simibubi.create.content.kinetics.base.KineticBlockEntity;
import com.simibubi.create.foundation.block.IBE;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;
import net.createmod.catnip.math.VoxelShaper;

/** A port on the front of the Kinetic Input Hatch. FACING is the shaft side, away from the hatch. */
public class KineticCouplerBlock extends DirectionalKineticBlock implements IBE<KineticBlockEntity> {
    // Matches models/block/kinetic_coupler.json: plate against the hatch, housing around the shaft.
    private static final VoxelShaper SHAPE = VoxelShaper.forDirectional(
            Shapes.or(box(0, 0, 0, 16, 3, 16), box(3, 3, 3, 13, 11, 13)), Direction.UP);

    KineticCouplerBlock(Properties properties) {
        super(properties);
    }

    @Override
    public VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return SHAPE.get(state.getValue(FACING));
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext context) {
        // Clicking the front of a hatch puts the shaft on the far side.
        return defaultBlockState().setValue(FACING, context.getClickedFace());
    }

    @Override
    public boolean hasShaftTowards(LevelReader level, BlockPos pos, BlockState state, Direction face) {
        return face == state.getValue(FACING);
    }

    @Override
    public Direction.Axis getRotationAxis(BlockState state) {
        return state.getValue(FACING).getAxis();
    }

    @Override
    public Class<KineticBlockEntity> getBlockEntityClass() {
        return KineticBlockEntity.class;
    }

    @Override
    public BlockEntityType<? extends KineticBlockEntity> getBlockEntityType() {
        return KineticContent.COUPLER_ENTITY.get();
    }
}
