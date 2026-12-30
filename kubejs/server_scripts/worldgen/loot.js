// Exploring pays in coins, food, books and gear, never in what a production line makes (MODPACK_DESIGN.md §11).
// Ordinary metal gear stays: no recipe turns it into more than a nugget.
const PRODUCTION_ITEMS = ['#forge:ingots', '#forge:nuggets', '#forge:raw_materials', '#forge:ores', '#forge:storage_blocks',
  '#forge:gems', '#forge:dusts/redstone', '#forge:dusts/glowstone', 'minecraft:netherite_scrap', '@gtceu', '@create', '@ae2']

const $TagKey = Java.loadClass('net.minecraft.tags.TagKey')
const $Registries = Java.loadClass('net.minecraft.core.registries.Registries')

// "Any structure of this mod", for the loot below and for structure tasks in the quest book.
ServerEvents.tags('worldgen/structure', event => ['towns_and_towers', 'structory', 'dungeons_arise']
  .forEach(mod => event.add(`kubejs:${mod}`, `@${mod}`)))

LootJS.modifiers(event => {
  // kaisyn is the namespace of the tables of Towns and Towers.
  event.addLootTableModifier(/^(dungeons_arise|structory|kaisyn):.*/).removeLoot(PRODUCTION_ITEMS)

  // Most chests of Towns and Towers use vanilla's tables, which stay as they are in vanilla's own structures.
  // LootJS's anyStructure only looks at the nearest structure of a tag, so ask for the one around the chest.
  const townsAndTowers = $TagKey.create($Registries.STRUCTURE, 'kubejs:towns_and_towers')
  event.addLootTableModifier(/^minecraft:chests\/.*/).apply(context => {
    if (context.level.structureManager().getStructureWithPieceAt(context.blockPos, townsAndTowers).isValid()) {
      context.removeLoot(PRODUCTION_ITEMS)
    }
  })

  const coins = (min, max) => LootEntry.of('kubejs:coin').limitCount([min, max])
  // Every chest, but not the arrow dispensers of the jungle temple. One big dungeon holds about ninety, so only its treasure pays more.
  event.addLootTableModifier(/^(structory:|kaisyn:|dungeons_arise:chests\/|minecraft:chests\/(?!.*dispenser)).*/).randomChance(0.5).addLoot(coins(1, 2))
  event.addLootTableModifier(/^dungeons_arise:chests\/.*treasure.*/).addLoot(coins(3, 6))
})
