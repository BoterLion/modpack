package io.github.boterlion.gtkinetic;

import com.gregtechceu.gtceu.api.GTValues;
import com.gregtechceu.gtceu.api.machine.IMachineBlockEntity;
import com.gregtechceu.gtceu.api.machine.multiblock.part.TieredPartMachine;

final class KineticInputHatch extends TieredPartMachine {
    KineticInputHatch(IMachineBlockEntity holder) {
        super(holder, GTValues.HV);
    }

    boolean isKineticReady() {
        // Temporary signal until the Create coupler is available.
        var level = getLevel();
        return level != null && level.hasNeighborSignal(getPos());
    }
}
