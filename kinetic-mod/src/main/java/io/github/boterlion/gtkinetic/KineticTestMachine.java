package io.github.boterlion.gtkinetic;

import com.gregtechceu.gtceu.api.machine.IMachineBlockEntity;
import com.gregtechceu.gtceu.api.machine.multiblock.WorkableElectricMultiblockMachine;
import com.gregtechceu.gtceu.api.machine.trait.RecipeLogic;
import net.minecraft.network.chat.Component;

public final class KineticTestMachine extends WorkableElectricMultiblockMachine {
    private static final Component WAITING = Component.translatable("gtkinetic.waiting.kinetic_input");

    KineticTestMachine(IMachineBlockEntity holder) {
        super(holder);
    }

    @Override
    protected RecipeLogic createRecipeLogic(Object... args) {
        return new RecipeLogic(this) {
            @Override
            public void serverTick() {
                if (!isSuspend()) {
                    // Gate both recipe search and tick IO before GT can consume anything.
                    if (getParts().stream().noneMatch(part ->
                            part instanceof KineticInputHatch hatch && hatch.isKineticReady())) {
                        setWaiting(WAITING);
                        return;
                    }
                    // GT caches the finished recipe at duration zero. WAITING would
                    // otherwise make serverTick finish that cached recipe a second time.
                    if (isWaiting() && duration == 0) {
                        setStatus(Status.IDLE);
                    }
                }
                super.serverTick();
            }
        };
    }
}
