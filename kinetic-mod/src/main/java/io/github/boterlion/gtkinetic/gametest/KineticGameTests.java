package io.github.boterlion.gtkinetic.gametest;

import com.gregtechceu.gtceu.api.blockentity.MetaMachineBlockEntity;
import com.gregtechceu.gtceu.api.machine.MachineDefinition;
import com.gregtechceu.gtceu.api.machine.trait.NotifiableEnergyContainer;
import com.gregtechceu.gtceu.api.machine.trait.NotifiableItemStackHandler;
import com.gregtechceu.gtceu.api.machine.trait.RecipeLogic;
import com.gregtechceu.gtceu.common.data.GTMachines;
import com.gregtechceu.gtceu.common.machine.multiblock.part.EnergyHatchPartMachine;
import com.gregtechceu.gtceu.common.machine.multiblock.part.ItemBusPartMachine;
import com.simibubi.create.AllBlocks;
import com.simibubi.create.api.stress.BlockStressValues;
import com.simibubi.create.content.kinetics.base.DirectionalKineticBlock;
import com.simibubi.create.content.kinetics.base.RotatedPillarKineticBlock;
import com.simibubi.create.content.kinetics.motor.CreativeMotorBlockEntity;
import io.github.boterlion.gtkinetic.KineticConfig;
import io.github.boterlion.gtkinetic.KineticContent;
import io.github.boterlion.gtkinetic.KineticMod;
import io.github.boterlion.gtkinetic.KineticTestMachine;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.gametest.framework.GameTest;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.contents.TranslatableContents;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;
import net.minecraftforge.gametest.GameTestHolder;
import net.minecraftforge.gametest.PrefixGameTestTemplate;

import java.util.ArrayList;

import static com.gregtechceu.gtceu.api.GTValues.HV;

@GameTestHolder(KineticMod.ID)
@PrefixGameTestTemplate(false)
public class KineticGameTests {
    private static final String NO_COUPLER = "gtkinetic.waiting.no_coupler";
    private static final String TOO_SLOW = "gtkinetic.waiting.too_slow";
    private static final String NO_ROTATION = "gtkinetic.waiting.no_rotation";
    private static final String OVERSTRESSED = "gtkinetic.waiting.overstressed";

    @GameTest(template = "empty_5x5", timeoutTicks = 900)
    public static void noStartWithoutDrive(GameTestHelper helper) {
        var rig = new Rig(helper);
        var motorPos = rig.motorPos;
        var side = rig.front.getClockWise();
        helper.runAfterDelay(40, () -> {
            rig.checkNotStarted(NO_COUPLER);
            // A turning coupler that does not face away from the hatch does not count.
            helper.setBlock(rig.couplerPos, coupler(side));
            rig.motorPos = rig.couplerPos.relative(side);
            rig.motorFacing = side.getOpposite();
            rig.drive(64);
        });
        helper.runAfterDelay(80, () -> {
            rig.checkNotStarted(NO_COUPLER);
            rig.stopMotor();
            rig.motorPos = motorPos;
            rig.motorFacing = rig.front.getOpposite();
            rig.placeCoupler();
        });
        helper.runAfterDelay(120, () -> {
            rig.checkNotStarted(NO_ROTATION);
            rig.drive(32);
        });
        helper.runAfterDelay(160, () -> {
            rig.checkNotStarted(TOO_SLOW);
            // Positive control: at the minimum speed the same rig does work.
            rig.drive(64);
            rig.awaitCompletion();
        });
    }

    @GameTest(template = "empty_5x5", timeoutTicks = 900)
    public static void pauseAndResume(GameTestHelper helper) {
        var rig = new Rig(helper);
        rig.placeCoupler();
        rig.drive(64);
        rig.awaitHalfway(() -> rig.pauseThenResume(rig::stopMotor, () -> rig.drive(64), NO_ROTATION, false));
    }

    @GameTest(template = "empty_5x5", timeoutTicks = 900)
    public static void reloadWhilePaused(GameTestHelper helper) {
        var rig = new Rig(helper);
        rig.placeCoupler();
        rig.drive(64);
        rig.awaitHalfway(() -> rig.pauseThenResume(rig::stopMotor, () -> rig.drive(64), NO_ROTATION, true));
    }

    @GameTest(template = "empty_5x5", timeoutTicks = 900)
    public static void switchedOffStaysOff(GameTestHelper helper) {
        var rig = new Rig(helper);
        helper.runAfterDelay(20, () -> {
            rig.controller.setWorkingEnabled(false);
            rig.placeCoupler();
            rig.drive(64);
        });
        helper.runAfterDelay(80, () -> {
            helper.assertTrue(rig.logic.getMaxProgress() == 0 && !rig.controller.isWorkingEnabled(),
                    "A switched-off machine started a recipe");
            rig.checkItems(1, 0);
            rig.controller.setWorkingEnabled(true);
            rig.awaitCompletion();
        });
    }

    @GameTest(template = "empty_5x5", timeoutTicks = 900)
    public static void noStaleReasonAfterPowerShortage(GameTestHelper helper) {
        var rig = new Rig(helper);
        rig.placeCoupler();
        rig.drive(64);
        rig.awaitHalfway(() -> {
            rig.energy.setEnergyStored(0);
            // Long enough for two failed attempts, so GT is now backing off.
            helper.runAfterDelay(80, rig::stopMotor);
            helper.runAfterDelay(100, () -> {
                rig.checkReason(NO_ROTATION);
                rig.energy.setEnergyStored(10000);
                rig.drive(64);
            });
            helper.runAfterDelay(110, () -> {
                helper.assertTrue(rig.logic.isWorking(), "Still showing " + rig.logic.getWaitingReason());
                helper.succeed();
            });
        });
    }

    @GameTest(template = "empty_5x5")
    public static void brokenBlocksDropThemselves(GameTestHelper helper) {
        var blocks = new Block[] { GTMachines.ITEM_IMPORT_BUS[HV].getBlock(), KineticMod.KINETIC_INPUT_HATCH.getBlock(),
                KineticMod.KINETIC_TEST_MACHINE.getBlock(), KineticContent.COUPLER.get() };
        for (int x = 0; x < blocks.length; x++) {
            var pos = new BlockPos(x, 1, 2);
            helper.setBlock(pos, blocks[x]);
            helper.getLevel().destroyBlock(helper.absolutePos(pos), true);
        }
        helper.runAfterDelay(2, () -> {
            var dropped = helper.getLevel()
                    .getEntitiesOfClass(ItemEntity.class, new AABB(helper.absolutePos(BlockPos.ZERO)).expandTowards(5, 5, 5))
                    .stream().map(entity -> entity.getItem().getItem()).toList();
            for (var block : blocks) {
                helper.assertTrue(dropped.contains(block.asItem()), "No drop from " + block.getDescriptionId());
            }
            helper.succeed();
        });
    }

    // Own batch: it changes the config, which every coupler reads.
    @GameTest(template = "empty_5x5", batch = "overstress", timeoutTicks = 900)
    public static void pauseWhenOverstressed(GameTestHelper helper) {
        // Room for one coupler on a creative motor at 64 RPM, not for two.
        double capacity = BlockStressValues.getCapacity(AllBlocks.CREATIVE_MOTOR.get()) * 64;
        int usual = KineticConfig.HV_STRESS.get();
        KineticConfig.HV_STRESS.set((int) (capacity * 0.6));

        var rig = new Rig(helper);
        var front = rig.front;
        var side = front.getClockWise();
        var gearbox = rig.couplerPos.relative(front);
        helper.setBlock(gearbox, AllBlocks.GEARBOX.get().defaultBlockState()
                .setValue(RotatedPillarKineticBlock.AXIS, Direction.Axis.Y));
        rig.motorPos = gearbox.relative(side);
        rig.motorFacing = side.getOpposite();
        var secondPos = gearbox.relative(side.getOpposite());
        rig.placeCoupler();
        rig.drive(64);
        rig.afterSuccess = () -> KineticConfig.HV_STRESS.set(usual);
        rig.awaitHalfway(() -> rig.pauseThenResume(
                () -> helper.setBlock(secondPos, coupler(side)),
                () -> helper.setBlock(secondPos, Blocks.AIR),
                OVERSTRESSED, false));
    }

    private static BlockState coupler(Direction shaft) {
        return KineticContent.COUPLER.get().defaultBlockState().setValue(DirectionalKineticBlock.FACING, shaft);
    }

    private static final class Rig {
        private static final BlockPos HATCH = new BlockPos(2, 4, 2);
        private final GameTestHelper helper;
        private final KineticTestMachine controller;
        private final MetaMachineBlockEntity holder;
        private final RecipeLogic logic;
        private final NotifiableItemStackHandler input, output;
        private final NotifiableEnergyContainer energy;
        private final Direction front;
        private final BlockPos couplerPos;
        private BlockPos motorPos;
        private Direction motorFacing;
        private Runnable afterSuccess = () -> {};

        Rig(GameTestHelper helper) {
            this.helper = helper;
            energy = ((EnergyHatchPartMachine) place(0, GTMachines.ENERGY_INPUT_HATCH[HV])
                    .getMetaMachine()).energyContainer;
            input = ((ItemBusPartMachine) place(1, GTMachines.ITEM_IMPORT_BUS[HV]).getMetaMachine()).getInventory();
            output = ((ItemBusPartMachine) place(3, GTMachines.ITEM_EXPORT_BUS[HV]).getMetaMachine()).getInventory();
            front = place(4, KineticMod.KINETIC_INPUT_HATCH).getMetaMachine().getFrontFacing();
            couplerPos = HATCH.relative(front);
            motorPos = couplerPos.relative(front);
            motorFacing = front.getOpposite();
            holder = place(2, KineticMod.KINETIC_TEST_MACHINE);
            controller = (KineticTestMachine) holder.getMetaMachine();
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

        void placeCoupler() {
            helper.setBlock(couplerPos, coupler(front));
        }

        void drive(int rpm) {
            helper.setBlock(motorPos, AllBlocks.CREATIVE_MOTOR.get().defaultBlockState()
                    .setValue(DirectionalKineticBlock.FACING, motorFacing));
            ((CreativeMotorBlockEntity) helper.getBlockEntity(motorPos)).generatedSpeed.setValue(rpm);
        }

        void stopMotor() {
            helper.setBlock(motorPos, Blocks.AIR);
        }

        void awaitHalfway(Runnable then) {
            if (logic.getProgress() < 200) {
                helper.runAfterDelay(1, () -> awaitHalfway(then));
                return;
            }
            helper.assertTrue(logic.getMaxProgress() == 400, "Unexpected recipe duration");
            then.run();
        }

        void pauseThenResume(Runnable interrupt, Runnable restore, String reason, boolean reload) {
            interrupt.run();
            // Create needs a few ticks to pass the change through the network.
            helper.runAfterDelay(20, () -> {
                int progress = logic.getProgress();
                long stored = energy.getEnergyStored();
                checkPaused(progress, stored, reason);
                if (reload) {
                    var saved = holder.saveWithoutMetadata();
                    logic.resetRecipeLogic();
                    holder.load(saved);
                    checkPaused(progress, stored, reason);
                }
                helper.runAfterDelay(200, () -> {
                    checkPaused(progress, stored, reason);
                    restore.run();
                    awaitCompletion();
                });
            });
        }

        private void checkPaused(int progress, long stored, String reason) {
            checkReason(reason);
            helper.assertTrue(logic.getProgress() == progress && progress >= 200 && logic.getMaxProgress() == 400,
                    "Paused progress changed");
            helper.assertTrue(energy.getEnergyStored() == stored, "Energy was used while paused");
            checkItems(0, 0);
        }

        void checkNotStarted(String reason) {
            checkReason(reason);
            helper.assertTrue(logic.getMaxProgress() == 0, "Recipe started without kinetic input");
            checkItems(1, 0);
            helper.assertTrue(energy.getEnergyStored() == 10000, "Energy was used before the start");
        }

        /** The same reason must be in the recipe logic and on the multiblock screen. */
        private void checkReason(String key) {
            var lines = new ArrayList<Component>();
            controller.addDisplayText(lines);
            helper.assertTrue(logic.isWaiting() && hasKey(logic.getWaitingReason(), key),
                    "Expected waiting reason " + key + ", got " + logic.getWaitingReason());
            helper.assertTrue(lines.stream().anyMatch(line -> hasKey(line, key)), "Screen lacks " + key);
        }

        private static boolean hasKey(Component component, String key) {
            return component != null && component.getContents() instanceof TranslatableContents text
                    && text.getKey().equals(key);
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

        void awaitCompletion() {
            if (!logic.isIdle() || output.getStackInSlot(0).isEmpty()) {
                helper.runAfterDelay(1, this::awaitCompletion);
                return;
            }
            // Cut the drive while GT still caches the finished recipe.
            stopMotor();
            helper.runAfterDelay(10, () -> drive(64));
            helper.runAfterDelay(40, this::checkFinished);
        }

        private void checkFinished() {
            checkItems(0, 4);
            helper.assertTrue(energy.getEnergyStored() == 10000 - 800, "Recipe did not cost exactly 800 EU");
            helper.assertTrue(logic.isIdle(), "Recipe did not finish");
            afterSuccess.run();
            helper.succeed();
        }
    }
}
