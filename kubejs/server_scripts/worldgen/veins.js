// The Nether is optional: copies of GregTech's two Nether veins that rubber and the deployer need, in overworld stone.
// Only new chunks get them.
GTCEuServerEvents.oreVeins(event => {
  const vein = (id, indicator, heights, layers) => event.add(`kubejs:${id}`, definition => {
    definition.weight(60).clusterSize(36).density(0.2).discardChanceOnAirExposure(0)
      .layer(GTWorldGenLayers.STONE).dimensions('minecraft:overworld').biomes('#minecraft:is_overworld')
      .heightRangeUniform(heights[0], heights[1])
      .layeredVeinGenerator(generator => generator.buildLayerPattern(pattern => layers.forEach(([material, weight, min, max]) =>
        pattern.layer(layer => layer.weight(weight).mat(material).size(min, max)))))
      // Pebbles on the ground show where to dig.
      .surfaceIndicatorGenerator(generator => generator.surfaceRock(indicator).placement('above'))
  })

  vein('overworld_sulfur_vein', GTMaterials.Sulfur, [10, 50],
    [[GTMaterials.Sulfur, 3, 2, 4], [GTMaterials.Pyrite, 2, 1, 1], [GTMaterials.Sphalerite, 1, 1, 1]])
  vein('overworld_quartz_vein', GTMaterials.NetherQuartz, [20, 60],
    [[GTMaterials.NetherQuartz, 3, 2, 4], [GTMaterials.Quartzite, 1, 1, 1]])
})
