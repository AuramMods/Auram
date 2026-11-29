// Keep Atum's original pools and roll one Create supply table as an occasional bonus.
ServerEvents.chestLootTables(event => {
    const chests = ['crate', 'crate_bonus', 'girafi_tomb', 'lighthouse', 'pharaoh', 'pyramid_chest', 'tomb', 'village_crate']
    chests.forEach(chest => {
        event.modify('atum:' + chest, table => {
            table.addPool(pool => {
                pool.setBinomialRolls(1, 0.25)
                pool.addCondition({condition: 'minecraft:location_check', predicate: {dimension: 'atum:atum'}})
                pool.addLootTable('auram:chests/atum_create_supplies')
            })
        })
    })
})
