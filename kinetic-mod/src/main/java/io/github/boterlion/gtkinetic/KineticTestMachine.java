package io.github.boterlion.gtkinetic;

import com.gregtechceu.gtceu.api.machine.IMachineBlockEntity;
import com.gregtechceu.gtceu.api.machine.multiblock.WorkableElectricMultiblockMachine;
import com.gregtechceu.gtceu.api.machine.trait.RecipeLogic;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;

import javax.annotation.Nullable;
import java.util.List;

public final class KineticTestMachine extends WorkableElectricMultiblockMachine {
    KineticTestMachine(IMachineBlockEntity holder) {
        super(holder);
    }

    @Nullable
    private Component kineticProblem() {
        for (var part : getParts()) {
            if (part instanceof KineticInputHatch hatch) return hatch.kineticProblem();
        }
        return Component.translatable("gtkinetic.waiting.no_coupler");
    }

    @Override
    public void addDisplayText(List<Component> textList) {
        super.addDisplayText(textList);
        var reason = recipeLogic.getWaitingReason();
        if (recipeLogic.isWaiting() && reason != null) {
            textList.add(reason.copy().withStyle(ChatFormatting.YELLOW));
        }
    }

    @Override
    protected RecipeLogic createRecipeLogic(Object... args) {
        return new RecipeLogic(this) {
            @Override
            public void serverTick() {
                if (!isSuspend()) {
                    // Gate both recipe search and tick IO before GT can consume anything.
                    var problem = kineticProblem();
                    if (problem != null) {
                        setWaiting(problem);
                        // GT's power-fail back-off would keep this reason on screen after the drive returns.
                        runDelay = 0;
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

            // GT only suspends at once from IDLE; waiting for drive with nothing running would still start a recipe.
            @Override
            public void setWorkingEnabled(boolean allowed) {
                if (!allowed && duration == 0) setStatus(Status.SUSPEND);
                else super.setWorkingEnabled(allowed);
            }
        };
    }
}
