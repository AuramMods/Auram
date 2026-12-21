ServerEvents.recipes(event => {
  const backpacks = global.auramBannedBackpacks.filter(id => Item.exists(id))
  event.forEachRecipe({ output: Ingredient.of(backpacks) }, recipe => recipe.remove())
  // The recoloring recipe selects its output from the input, and the chamber uses a custom serializer.
  event.remove({ id: 'projectred_exploration:backpack_dye' })
  event.remove({ id: 'industrialforegoing:dissolution_chamber/infinity_backpack' })
})

LootJS.modifiers(event => {
  const backpacks = global.auramBannedBackpacks.filter(id => Item.exists(id))
  event.addLootTableModifier(/.*/).removeLoot(Ingredient.of(backpacks))
})

EntityEvents.spawned('minecraft:item', event => {
  const stack = event.entity.item
  if (stack && global.auramBannedBackpacks.includes(String(stack.id))) event.cancel()
})

PlayerEvents.inventoryOpened(event => {
  const slots = event.inventoryContainer.slots
  for (let i = 0; i < slots.size(); i++) {
    const slot = slots.get(i)
    const stack = slot.item
    if (!stack.empty && global.auramBannedBackpacks.includes(String(stack.id))) {
      slot.set(Item.of('minecraft:air'))
    }
  }
})

PlayerEvents.tick(event => {
  const menu = event.player.containerMenu
  const stack = menu.carried
  if (!stack.empty && global.auramBannedBackpacks.includes(String(stack.id))) {
    menu.setCarried(Item.of('minecraft:air'))
  }
})
