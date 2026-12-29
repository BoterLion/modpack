package io.github.boterlion.gtkinetic;

import com.gregtechceu.gtceu.api.GTValues;
import com.gregtechceu.gtceu.api.machine.IMachineBlockEntity;
import com.gregtechceu.gtceu.api.machine.multiblock.part.TieredPartMachine;
import com.simibubi.create.content.kinetics.base.KineticBlockEntity;
import net.minecraft.network.chat.Component;

import javax.annotation.Nullable;

final class KineticInputHatch extends TieredPartMachine {
    KineticInputHatch(IMachineBlockEntity holder) {
        super(holder, GTValues.HV);
    }

    // One coupler pays for one machine.
    @Override
    public boolean canShared() {
        return false;
    }

    /** Why the coupler on the front cannot drive the multiblock right now, or null when it can. */
    @Nullable
    Component kineticProblem() {
        var level = getLevel();
        var front = getFrontFacing();
        var pos = getPos().relative(front);
        // isLoaded: a coupler across a chunk border must not force that chunk in.
        if (level == null || !level.isLoaded(pos)
                || !(level.getBlockEntity(pos) instanceof KineticBlockEntity coupler)
                || !coupler.getBlockState().is(KineticContent.COUPLER.get())
                || coupler.getBlockState().getValue(KineticCouplerBlock.FACING) != front) {
            return Component.translatable("gtkinetic.waiting.no_coupler");
        }
        if (coupler.isOverStressed()) {
            return Component.translatable("gtkinetic.waiting.overstressed");
        }
        if (coupler.getSpeed() == 0) {
            return Component.translatable("gtkinetic.waiting.no_rotation");
        }
        if (Math.abs(coupler.getSpeed()) < KineticConfig.minRpm()) {
            return Component.translatable("gtkinetic.waiting.too_slow", KineticConfig.minRpm());
        }
        return null;
    }
}
