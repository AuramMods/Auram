# Enable a planet in an Auram save

The default pack uses the released AuramCore and Neo-Voxy builds. The planet profile includes Cubism and matched builds of both mods for Forge 47.4.10 and Minecraft 1.20.1. Both profiles use the same AuramBliss shaders and lighting companion.

1. Copy the Auram instance in PrismLauncher and close the copy before editing it. Keep the original saves, Voxy data and mod versions together for rollback.
2. In the copy, move the installed AuramCore and Neo-Voxy jars out of `minecraft/mods`, then copy the three jars from `optional/planet/mods` into `minecraft/mods`. Forge must load one jar each for AuramCore, Neo-Voxy, and Cubism. A newer AuramCore filename can remain beside the bundled planet version if you only copy the files over. Use the pack's existing AuramBliss shaders and lighting companion. The planet profile's SHA-256 hashes are in `sources.json` beside this guide.
3. Choose `auram-cubism` for the small flat planet or `auram-noise-planet` for the generated planet. Copy the chosen directory into the save's `datapacks` directory. For a new world, use **More → Data Packs** during world creation.
4. Start the copied instance. An operator can run `/cubism enter auram:planet` or `/cubism enter auram:noise_folded`. Use `/cubism return` to return to the departure point.

Keep the chosen datapack with any save that has generated a planet. To roll back, reopen the original instance with its matching saves and Voxy data.
