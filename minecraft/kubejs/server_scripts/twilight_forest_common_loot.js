// Keep the supplies in sync with the Botania and Thaumaturge Common FTB Quests reward tables.
ServerEvents.chestLootTables(event => {
    const explorationChests = [
        'aurora_cache', 'aurora_room', 'basement', 'darktower_cache',
        'fancy_well', 'foundation_basement', 'graveyard', 'hedge_maze',
        'hill_1', 'hill_2', 'hill_3', 'labyrinth_dead_end', 'labyrinth_room',
        'labyrinth_vault', 'labyrinth_vault_jackpot', 'stronghold_cache',
        'stronghold_room', 'tower_library', 'tower_room', 'tree_cache',
        'troll_garden', 'troll_vault', 'troll_vault_with_lamp', 'well'
    ]

    explorationChests.forEach(chest => {
        // The chest loot event adds the chests/ prefix.
        event.modify('twilightforest:' + chest, table => {
            table.addPool(pool => {
                pool.addCondition({
                    condition: 'minecraft:location_check',
                    predicate: {dimension: 'twilightforest:twilight_forest'}
                })
                pool.addLootTable('auram:chests/twilight_forest_common_supplies')
            })
        })
    })
})
