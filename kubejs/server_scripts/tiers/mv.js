// MV: from here on Create may keep stock on its own. Aluminium needs MV power, so it sets the tier.
ServerEvents.recipes(event => {
  event.remove({ id: 'create:crafting/logistics/factory_gauge' })
  event.shapeless('2x create:factory_gauge',
    ['create:stock_link', 'create:precision_mechanism', 'kubejs:lv_mechanism', '#forge:plates/aluminium'])
    .id('kubejs:factory_gauge')
})
