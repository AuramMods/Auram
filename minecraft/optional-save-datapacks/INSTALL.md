# Enable a planet in an Auram save

The default pack uses the released AuramCore and Neo-Voxy builds. The planet profile includes Cubism and matched builds of both mods for Forge 47.4.10 and Minecraft 1.20.1. Both profiles use the same AuramBliss shaders and lighting companion.

1. Copy the Auram instance in PrismLauncher and close the copy before editing it. Keep the original saves, Voxy data and mod versions together for rollback.
2. In the copy, take the three jars from `optional/planet/mods` at the instance root and copy them into `minecraft/mods`. Replace the matching AuramCore and Neo-Voxy files even though their filenames are identical. The SHA-256 hashes for the planet profile are in `sources.json` beside this guide.
3. Choose `auram-cubism` for the small flat planet or `auram-noise-planet` for the generated planet. Copy the chosen directory into the save's `datapacks` directory. For a new world, use **More → Data Packs** during world creation.
4. Start the copied instance. An operator can run `/cubism enter auram:planet` or `/cubism enter auram:noise_folded`. Use `/cubism return` to return to the departure point.

Keep the chosen datapack with any save that has generated a planet. To roll back, reopen the original instance with its matching saves and Voxy data.
