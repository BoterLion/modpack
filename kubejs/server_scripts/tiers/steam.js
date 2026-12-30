// Steam: the Steam Mechanism, the LV hull that requires it, and optional Create lines that beat crafting by hand.
ServerEvents.recipes(event => {
  const mechanism = 'kubejs:steam_mechanism'
  // A shaft, not andesite alloy: a press also packs four or nine of one item, and would turn loose alloy into trapdoors.
  event.recipes.create.compacting(mechanism, ['#forge:plates/bronze', 'create:shaft', 'create:cogwheel'])
    .id(mechanism)

  // Keep the casing and both cables: GregTech still recycles the hull at their full cost.
  event.remove({ id: 'gtceu:shaped/lv_machine_hull' })
  event.shaped('gtceu:lv_machine_hull', ['PLP', 'CHC', ' X '], {
    P: '#forge:plates/wrought_iron', L: '#forge:plates/steel', C: 'gtceu:tin_single_cable',
    H: 'gtceu:lv_machine_casing', X: mechanism
  }).id('kubejs:shaped/lv_machine_hull')

  event.remove({ id: 'gtceu:assembler/hull_lv' })
  event.recipes.gtceu.assembler('kubejs:hull_lv')
    .itemInputs('gtceu:lv_machine_casing', '2x gtceu:tin_single_cable', mechanism)
    .inputFluids(Fluid.of('gtceu:polyethylene', 288))
    .itemOutputs('gtceu:lv_machine_hull')
    .duration(50)
    .EUt(16)

  event.recipes.create.compacting('2x gtceu:vacuum_tube', [
    'gtceu:glass_tube', '#forge:bolts/steel', '#forge:bolts/steel',
    'gtceu:copper_single_wire', 'gtceu:copper_single_wire', 'gtceu:copper_single_wire'
  ]).id('kubejs:compacting/vacuum_tube')

  event.recipes.create.pressing('gtceu:rubber_plate', '#forge:ingots/rubber')
    .id('kubejs:pressing/rubber_plate')

  // Cut two wires from a plate, but pay for all the insulation the packer can strip off.
  for (const metal of ['tin', 'copper']) {
    event.recipes.create.compacting(`2x gtceu:${metal}_single_cable`, [
      `#forge:plates/${metal}`, '#forge:plates/rubber', '#forge:plates/rubber'
    ]).id(`kubejs:compacting/${metal}_single_cable`)
  }
})
