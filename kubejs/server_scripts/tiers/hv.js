// Superheating doubles what a steam engine boiler can give (9 to 18), so Create cannot max out ahead of GregTech.
ServerEvents.recipes(event => {
  // shortcut: stainless steel stands for HV; ask for the HV Mechanism's parts once that exists.
  // A nugget, not a plate: this is paid for every cake. Not dust: an MV mixer already makes that.
  event.remove({ id: 'create:compacting/blaze_cake' })
  event.recipes.create.compacting('create:blaze_cake_base',
    ['#forge:eggs', 'minecraft:sugar', '#forge:dusts/netherrack', '#forge:nuggets/stainless_steel'])
    .id('kubejs:compacting/blaze_cake_base')
})
