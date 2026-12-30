// LV: the LV Mechanism, the four LV motor recipes that require it, and the blaze burner it unlocks.
ServerEvents.recipes(event => {
  const mechanism = 'kubejs:lv_mechanism'
  const incomplete = 'kubejs:incomplete_lv_mechanism'

  event.recipes.create.sequenced_assembly([mechanism], '#forge:plates/steel', [
    event.recipes.create.deploying(incomplete, [incomplete, 'kubejs:steam_mechanism']),
    event.recipes.create.deploying(incomplete, [incomplete, 'create:shaft']),
    event.recipes.create.deploying(incomplete, [incomplete, 'create:cogwheel']),
    event.recipes.create.pressing(incomplete, incomplete)
  ]).transitionalItem(incomplete).loops(1).id(mechanism)

  // Standard GregTech cost plus the Mechanism. The crafting grid is full, so two single wires become one
  // double wire (made from those two) and the Mechanism gets the free slot.
  const motor = metal => {
    const rod = `#forge:rods/${metal}`
    const magnet = `#forge:rods/magnetic_${metal}`

    event.remove({ id: `gtceu:shaped/electric_motor_lv_${metal}` })
    event.shaped('gtceu:lv_electric_motor', ['CXR', 'WMW', 'RDC'], {
      C: 'gtceu:tin_single_cable', W: 'gtceu:copper_single_wire', D: 'gtceu:copper_double_wire',
      R: rod, M: magnet, X: mechanism
    }).id(`kubejs:shaped/electric_motor_lv_${metal}`)

    event.remove({ id: `gtceu:assembler/electric_motor_lv_${metal}` })
    event.recipes.gtceu.assembler(`kubejs:electric_motor_lv_${metal}`)
      .itemInputs('2x gtceu:tin_single_cable', `2x ${rod}`, magnet, '4x gtceu:copper_single_wire', mechanism)
      .itemOutputs('gtceu:lv_electric_motor')
      .duration(100)
      .EUt(30)
  }
  motor('iron')
  motor('steel')

  // No blaze burner before the LV Mechanism: it is what heats mixers and fires the steam engines.
  event.remove({ id: 'create:crafting/kinetics/empty_blaze_burner' })
  event.shaped('create:empty_blaze_burner', [' I ', 'IAI', ' IX'], {
    I: '#forge:plates/iron', A: '#forge:netherrack', X: mechanism
  }).id('kubejs:shaped/empty_blaze_burner')
})
