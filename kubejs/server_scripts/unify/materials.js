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
  })
})
