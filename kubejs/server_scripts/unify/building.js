// Deco's private tags contain only the original sheets, ingots, nuggets and blocks.
ServerEvents.tags('item', event => {
  for (const metal of ['brass', 'zinc']) {
    event.add(`createdeco:internal/blocks/${metal}_blocks`, `gtceu:${metal}_block`)
    event.add(`createdeco:internal/ingots/${metal}_ingots`, `gtceu:${metal}_ingot`)
  }
  for (const metal of ['brass', 'zinc', 'copper']) {
    event.add(`createdeco:internal/nuggets/${metal}_nuggets`, `gtceu:${metal}_nugget`)
  }
  for (const metal of ['brass', 'zinc', 'copper', 'iron']) {
    event.add(`createdeco:internal/plates/${metal}_plates`, `gtceu:${metal}_plate`)
  }
})

ServerEvents.recipes(event => {
  const deco = { mod: 'createdeco' }
  event.replaceInput(deco, 'create:zinc_ingot', '#forge:ingots/zinc')
  event.replaceInput(deco, 'create:brass_ingot', '#forge:ingots/brass')
  event.replaceInput(deco, 'create:brass_sheet', '#forge:plates/brass')
  event.replaceInput(deco, 'create:iron_sheet', '#forge:plates/iron')
  for (const metal of ['brass', 'copper', 'zinc']) {
    event.replaceInput(deco, `create:${metal}_nugget`, `#forge:nuggets/${metal}`)
  }
  event.replaceInput(deco, 'createdeco:netherite_nugget', '#forge:nuggets/netherite')

  // Keep GregTech's plate and nugget costs. One iron ingot also stonecuts into two industrial blocks.
  event.remove({ id: 'createdeco:pressing/zinc_sheet' })
  event.remove({ id: 'createdeco:netherite_nugget_from_netherite_ingot' })
  event.remove({ id: 'createdeco:netherite_ingot' })
  event.remove({ id: 'createdeco:industrial_iron_ingot_from_industrial_iron_block' })

  event.replaceInput({ mod: 'copycats' }, 'create:zinc_ingot', '#forge:ingots/zinc')
  event.replaceInput({ id: 'copycats:crafting/copycat_vertical_stairs_from_conversion' },
    '#copycats:copycat_stairs', 'copycats:copycat_stairs')
})
