# Enable a planet in an Auram save

The default pack uses the released AuramCore and Neo-Voxy builds. The planet profile includes Cubism and matched builds of both mods for Forge 47.4.10 and Minecraft 1.20.1. Both profiles use the same AuramBliss shaders and lighting companion.

1. Copy the Auram instance in PrismLauncher and close the copy before editing it. Keep the original saves, Voxy data and mod versions together for rollback.
2. Get the three matched jars from `optional/planet/mods` in a source checkout, or use the downloads below. Compare their SHA-256 hashes with `sources.json` beside this guide.
3. In the copy, move the installed AuramCore and Neo-Voxy jars out of `minecraft/mods`, then copy in the three matched jars. Forge must load one jar each for AuramCore, Neo-Voxy, and Cubism. A newer AuramCore filename can remain beside the planet version if you only copy the files over. Use the pack's existing AuramBliss shaders and lighting companion.
4. Choose `auram-cubism` for the small flat planet or `auram-noise-planet` for the generated planet. Copy the chosen directory into the save's `datapacks` directory. For a new world, use **More → Data Packs** during world creation.
5. Start the copied instance. An operator can run `/cubism enter auram:planet` or `/cubism enter auram:noise_folded`. Use `/cubism return` to return to the departure point.

Keep the chosen datapack with any save that has generated a planet. To roll back, reopen the original instance with its matching saves and Voxy data.

## Optional jar downloads

Use these downloads if your launcher copy has no `optional/planet/mods` directory.

- [AuramCore-1.0.335.jar](https://raw.githubusercontent.com/AuramMods/Auram/e23229710a57deaee02ed661a68b314ad9456d1d/optional/planet/mods/AuramCore-1.0.335.jar)
- [neo-voxy-0.4.69-beta.1.jar](https://raw.githubusercontent.com/AuramMods/Auram/e23229710a57deaee02ed661a68b314ad9456d1d/optional/planet/mods/neo-voxy-0.4.69-beta.1.jar)
- [cubism-0.4.0-auram.1.jar](https://raw.githubusercontent.com/AuramMods/Auram/e23229710a57deaee02ed661a68b314ad9456d1d/optional/planet/mods/cubism-0.4.0-auram.1.jar)
