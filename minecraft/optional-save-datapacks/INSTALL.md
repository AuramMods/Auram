# Enable a planet in an Auram save

Auram includes Cubism for Forge 1.20.1. Add a datapack to a save when you want a cube planet. Each pack adds a separate destination alongside the ordinary Overworld, Nether and End.

1. Back up the save and its Voxy data with the installed mod and shader versions. Stop the world or server before editing the save.
2. Choose `auram-cubism` for the small flat planet or `auram-noise-planet` for the generated planet. Copy the chosen folder into the save's `datapacks` directory. For a new single-player world, use **More → Data Packs** to select the pack before creating the world.
3. Start the world. An operator can run `/cubism enter auram:planet` for the flat planet or `/cubism enter auram:noise_folded` for the generated planet. After entry, `/cubism return` takes the player back to their saved departure point.

Keep the datapack and its generator settings with any save that has generated a planet. To revert a pack update, return players home, stop the world, and restore the matching pre-update save, Voxy cache, mods and shader backup together. Keep an archival copy of the upgraded world and its Voxy data.

The source manifest and MIT license for Cubism are in this directory.
