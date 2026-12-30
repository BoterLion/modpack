// LV: the LV Mechanism, and the four LV motor recipes that require it.
ServerEvents.recipes(event => {
  const mechanism = 'kubejs:lv_mechanism'
  const incomplete = 'kubejs:incomplete_lv_mechanism'

  event.recipes.create.sequenced_assembly([mechanism], '#forge:plates/steel', [
    event.recipes.create.deploying(incomplete, [incomplete, 'create:shaft']),
    event.recipes.create.deploying(incomplete, [incomplete, 'create:cogwheel']),
    event.recipes.create.pressing(incomplete, incomplete)
  ]).transitionalItem(incomplete).loops(1).id(mechanism)

  // Standard GregTech cost plus the Mechanism. The crafting grid is full, so there it takes the place of one rod.
  const motor = metal => {
    const rod = `#forge:rods/${metal}`
    const magnet = `#forge:rods/magnetic_${metal}`

    event.remove({ id: `gtceu:shaped/electric_motor_lv_${metal}` })
    event.shaped('gtceu:lv_electric_motor', ['CWR', 'WMW', 'XWC'], {
      C: 'gtceu:tin_single_cable', W: 'gtceu:copper_single_wire', R: rod, M: magnet, X: mechanism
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
})
