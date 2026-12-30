// New items. Recipes live in server_scripts/tiers/.
StartupEvents.registry('item', event => {
  event.create('lv_mechanism').displayName('LV Mechanism')
  event.create('incomplete_lv_mechanism', 'create:sequenced_assembly').displayName('Incomplete LV Mechanism')
})
