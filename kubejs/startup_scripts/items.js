// New items. Recipes live in server_scripts/tiers/.
StartupEvents.registry('item', event => {
  // Quest and loot money; the shop only sells building blocks and comfort items.
  event.create('coin').displayName('Coin')
  event.create('steam_mechanism').displayName('Steam Mechanism')
  event.create('lv_mechanism').displayName('LV Mechanism')
  event.create('incomplete_lv_mechanism', 'create:sequenced_assembly').displayName('Incomplete LV Mechanism')
})
