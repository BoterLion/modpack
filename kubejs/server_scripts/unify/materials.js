// Create's crushing wheels destroy anything they have no recipe for, which would be almost every GregTech ore.
ServerEvents.recipes(event => {
  // Create turns these five into create:crushed_raw_*, which nothing uses. Give GregTech's crushed ore instead.
  const dead = ['tin', 'lead', 'nickel', 'silver', 'platinum']
  dead.forEach(metal => event.replaceOutput({ mod: 'create' }, `create:crushed_raw_${metal}`, `gtceu:crushed_${metal}_ore`))

  // Every other ore: the same result as GregTech's forge hammer, so the wheels never beat a macerator.
  // Iron, copper, gold and zinc already have a working Create chain.
  const create = dead.concat(['iron', 'copper', 'gold', 'zinc'])
  event.forEachRecipe({ type: 'gtceu:forge_hammer' }, recipe => {
    const input = recipe.json.getAsJsonObject('inputs').getAsJsonArray('item').get(0).getAsJsonObject()
      .getAsJsonObject('content').getAsJsonObject('ingredient')
    if (!input.has('tag')) return
    const tag = String(input.get('tag').getAsString())
    if (!tag.startsWith('forge:raw_materials/')) return
    const metal = tag.substring('forge:raw_materials/'.length)
    if (create.indexOf(metal) >= 0) return

    const out = recipe.json.getAsJsonObject('outputs').getAsJsonArray('item').get(0).getAsJsonObject()
      .getAsJsonObject('content')
    const crushed = String(out.getAsJsonObject('ingredient').get('item').getAsString())
    event.recipes.create.crushing(Item.of(crushed, out.get('count').getAsInt()), `#${tag}`)
      .processingTime(400)
      .id(`kubejs:crushing/raw_${metal}`)
    // Blocks of raw ore too, or the wheels eat all nine.
    event.recipes.create.crushing(Item.of(crushed, out.get('count').getAsInt() * 9), `#forge:storage_blocks/raw_${metal}`)
      .processingTime(400)
      .id(`kubejs:crushing/raw_${metal}_block`)
  })
})

// GregTech has no zinc ore, so its machines did not know Create's raw zinc: it never doubled, unlike other metals.
ServerEvents.recipes(event => {
  // Same yield as other ores: one in the forge hammer, two in a macerator. Blocks hold nine.
  const zinc = (name, input, count) => {
    event.recipes.gtceu.forge_hammer(`kubejs:hammer_${name}`)
      .itemInputs(input).itemOutputs(`${count}x gtceu:zinc_dust`).duration(10 * count).EUt(16)
    event.recipes.gtceu.macerator(`kubejs:macerate_${name}`)
      .itemInputs(input).itemOutputs(`${2 * count}x gtceu:zinc_dust`).duration(400 * count).EUt(2)
  }
  zinc('raw_zinc', '#forge:raw_materials/zinc', 1)
  zinc('raw_zinc_block', '#forge:storage_blocks/raw_zinc', 9)
})

// One item per material: where both mods have it, Create's recipes hand out GregTech's.
// Their inputs stay as they are: they ask through shared tags, which take either one.
const PRIMARY = {
  'create:zinc_ingot': 'gtceu:zinc_ingot', 'create:zinc_nugget': 'gtceu:zinc_nugget', 'create:zinc_block': 'gtceu:zinc_block',
  'create:brass_ingot': 'gtceu:brass_ingot', 'create:brass_nugget': 'gtceu:brass_nugget', 'create:brass_block': 'gtceu:brass_block',
  'create:brass_sheet': 'gtceu:brass_plate', 'create:copper_sheet': 'gtceu:copper_plate', 'create:iron_sheet': 'gtceu:iron_plate',
  'create:golden_sheet': 'gtceu:gold_plate', 'create:copper_nugget': 'gtceu:copper_nugget',
  'create:wheat_flour': 'gtceu:wheat_dust', 'create:powdered_obsidian': 'gtceu:obsidian_dust',
  'create:cinder_flour': 'gtceu:netherrack_dust'
}

ServerEvents.recipes(event => {
  // Create's recipes only: GTCEu's replaceOutput resets stack counts.
  Object.keys(PRIMARY).forEach(copy => event.replaceOutput({ mod: 'create' }, copy, PRIMARY[copy]))

  // The one copy that recipes ask for by item ID.
  event.replaceInput({ mod: 'create' }, 'create:cinder_flour', '#forge:dusts/netherrack')
})

ServerEvents.tags('item', event => {
  // Create's dough recipes ask for forge:flour/wheat, which GregTech's flour is not in.
  event.add('forge:flour/wheat', 'gtceu:wheat_dust')
  event.add('forge:dusts/netherrack', 'create:cinder_flour')
})
