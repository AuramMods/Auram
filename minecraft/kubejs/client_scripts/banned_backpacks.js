JEIEvents.hideItems(event => {
  const backpacks = global.auramBannedBackpacks.filter(id => Item.exists(id))
  event.hide(Ingredient.of(backpacks))
})
