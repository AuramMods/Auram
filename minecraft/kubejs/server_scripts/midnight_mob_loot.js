LootJS.modifiers(event => {
    const drops = [
        ['minecraft:glowstone_dust', 0.10],
        ['enderio:grains_of_infinity', 0.05],
        ['minecraft:quartz', 0.10],
        ['ae2:certus_quartz_crystal', 0.05],
        ['ae2:charged_certus_quartz_crystal', 0.05]
    ]

    const midnightLoot = event.addLootTypeModifier(LootType.ENTITY)
        .anyDimension('midnight:the_midnight')

    drops.forEach(([item, chance]) => {
        midnightLoot.group(roll => roll.randomChance(chance).addLoot(item))
    })
})
