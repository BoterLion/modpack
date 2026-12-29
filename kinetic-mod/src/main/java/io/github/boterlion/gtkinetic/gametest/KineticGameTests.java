package io.github.boterlion.gtkinetic.gametest;

import com.gregtechceu.gtceu.api.blockentity.MetaMachineBlockEntity;
import com.gregtechceu.gtceu.api.machine.MachineDefinition;
import com.gregtechceu.gtceu.api.machine.trait.NotifiableEnergyContainer;
import com.gregtechceu.gtceu.api.machine.trait.NotifiableItemStackHandler;
import com.gregtechceu.gtceu.api.machine.trait.RecipeLogic;
import com.gregtechceu.gtceu.common.data.GTMachines;
import com.gregtechceu.gtceu.common.machine.multiblock.part.EnergyHatchPartMachine;
import com.gregtechceu.gtceu.common.machine.multiblock.part.ItemBusPartMachine;
import io.github.boterlion.gtkinetic.KineticMod;
import io.github.boterlion.gtkinetic.KineticTestMachine;
import net.minecraft.core.BlockPos;
import net.minecraft.gametest.framework.GameTest;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Blocks;
import net.minecraftforge.gametest.GameTestHolder;
import net.minecraftforge.gametest.PrefixGameTestTemplate;

import static com.gregtechceu.gtceu.api.GTValues.HV;

@GameTestHolder(KineticMod.ID)
@PrefixGameTestTemplate(false)
public class KineticGameTests {
    @GameTest(template = "empty_5x5", timeoutTicks = 800)
    public static void noStartWithoutSignal(GameTestHelper helper) {
        var rig = new Rig(helper);
        helper.runAfterDelay(200, () -> {
            helper.assertTrue(rig.logic.isWaiting() && rig.logic.getMaxProgress() == 0,
                    "Unpowered machine started a recipe or did not report waiting");
            rig.checkItems(1, 0);
            rig.checkEnergy(0);
            // Positive control: the structure and recipe must actually work.
            rig.signal(true);
            rig.awaitCompletion();
        });
    }

    @GameTest(template = "empty_5x5", timeoutTicks = 800)
    public static void pauseAndResume(GameTestHelper helper) {
        new Rig(helper).runToHalfway(false);
    }

    @GameTest(template = "empty_5x5", timeoutTicks = 800)
    public static void reloadWhilePaused(GameTestHelper helper) {
        new Rig(helper).runToHalfway(true);
    }

    private static final class Rig {
        private static final BlockPos SWITCH = new BlockPos(3, 4, 2);
        private final GameTestHelper helper;
        private final MetaMachineBlockEntity holder;
        private final RecipeLogic logic;
        private final NotifiableItemStackHandler input, output;
        private final NotifiableEnergyContainer energy;

        Rig(GameTestHelper helper) {
            this.helper = helper;
            energy = ((EnergyHatchPartMachine) place(0, GTMachines.ENERGY_INPUT_HATCH[HV])
                    .getMetaMachine()).energyContainer;
            input = ((ItemBusPartMachine) place(1, GTMachines.ITEM_IMPORT_BUS[HV]).getMetaMachine()).getInventory();
            output = ((ItemBusPartMachine) place(3, GTMachines.ITEM_EXPORT_BUS[HV]).getMetaMachine()).getInventory();
            place(4, KineticMod.KINETIC_INPUT_HATCH);
            holder = place(2, KineticMod.KINETIC_TEST_MACHINE);
            var controller = (KineticTestMachine) holder.getMetaMachine();
            helper.assertTrue(controller.getPattern().checkPatternAt(controller.getMultiblockState(), false),
                    "Kinetic test pattern did not match");
            controller.onStructureFormed();
            logic = controller.recipeLogic;
            energy.setEnergyStored(10000);
            // GTCEu macerate_pumpkin: one pumpkin -> four seeds, 400 ticks at 2 EU/t.
            input.setStackInSlot(0, new ItemStack(Blocks.PUMPKIN));
        }

        private MetaMachineBlockEntity place(int y, MachineDefinition definition) {
            var pos = new BlockPos(2, y, 2);
            helper.setBlock(pos, definition.getBlock());
            return (MetaMachineBlockEntity) helper.getBlockEntity(pos);
        }

        void signal(boolean ready) {
            helper.setBlock(SWITCH, ready ? Blocks.REDSTONE_BLOCK : Blocks.AIR);
        }

        void runToHalfway(boolean reload) {
            signal(true);
            helper.runAfterDelay(1, () -> awaitHalfway(reload));
        }

        private void awaitHalfway(boolean reload) {
            if (logic.getProgress() < 200) {
                helper.runAfterDelay(1, () -> awaitHalfway(reload));
                return;
            }
            helper.assertTrue(logic.getMaxProgress() == 400 && logic.getProgress() == 200, "Missed halfway");
            checkEnergy(400);
            checkItems(0, 0);
            signal(false);
            helper.runAfterDelay(100, () -> {
                checkPaused();
                if (reload) {
                    var saved = holder.saveWithoutMetadata();
                    logic.resetRecipeLogic();
                    holder.load(saved);
                    checkPaused();
                }
            });
            helper.runAfterDelay(200, () -> {
                checkPaused();
                signal(true);
                awaitCompletion();
            });
        }

        private void checkPaused() {
            helper.assertTrue(logic.isWaiting() && logic.getWaitingReason() != null, "Missing waiting reason");
            helper.assertTrue(logic.getProgress() == 200 && logic.getMaxProgress() == 400, "Paused progress changed");
            checkEnergy(400);
            checkItems(0, 0);
        }

        private void checkEnergy(long used) {
            helper.assertTrue(energy.getEnergyStored() == 10000 - used, "Unexpected energy consumption");
        }

        private void checkItems(int pumpkins, int seeds) {
            checkBus(input, new ItemStack(Blocks.PUMPKIN), pumpkins);
            checkBus(output, new ItemStack(Items.PUMPKIN_SEEDS), seeds);
        }

        private void checkBus(NotifiableItemStackHandler bus, ItemStack expected, int count) {
            int total = 0;
            for (int i = 0; i < bus.getSlots(); i++) {
                var stack = bus.getStackInSlot(i);
                helper.assertTrue(stack.isEmpty() || stack.is(expected.getItem()), "Unexpected item in bus");
                total += stack.getCount();
            }
            helper.assertTrue(total == count, "Expected " + count + " of " + expected + ", got " + total);
        }

        private void awaitCompletion() {
            if (!logic.isIdle() || output.getStackInSlot(0).isEmpty()) {
                helper.runAfterDelay(1, this::awaitCompletion);
                return;
            }
            // Drop the signal while GT still caches the completed recipe.
            signal(false);
            helper.runAfterDelay(5, () -> signal(true));
            helper.runAfterDelay(20, this::checkFinished);
        }

        private void checkFinished() {
            checkItems(0, 4);
            checkEnergy(800);
            helper.assertTrue(logic.isIdle(), "Recipe did not finish");
            helper.succeed();
        }
    }
}
