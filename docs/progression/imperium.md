# Imperium progression in Auram

Auram ships Imperium 1.0.11 for Forge 1.20.1. The installed jar matches
the v1.0.11 release byte for byte at SHA-256
`44c84f244c0efc9c9490aaafa4c77904217d2273d52277e728bf4be0b5c17dc6`.
The matching source is `4f651096eac659946375c667cc43009e86d4ffbc`.

## Research before authoring

The installed Patchouli guide is `imperium:imperium`. The English book
contains 81 entries across command references, flags, Roh networks, and
cross-mod interactions. Its server-fed macros show active configuration,
resource costs, upgrade limits, and the reader's access. Its illustrations
and active recipes cover the network components and wands. The jar includes
18 recipes and 42 already-localized Imperium tips. Auram's `scripts/tome.zs`
selects the exact Patchouli ID in the Book of Holding. The Forge recipe
uses a Book surrounded by eight Lapis Lazuli.

| Native system | Source-backed evidence |
| --- | --- |
| Identity, selection, and entry | The Wand crafts from three Lapis Lazuli. The Core uses six Obsidian, two Lapis Blocks, and an Ender Pearl. Sneak-right-click links a wand or device item to the placed Core's UUID. Holding a specific Patchouli book or deliberately obtaining a first network component gives independent discovery. The native guide has no advancement chapter trigger. See `networks/getting_started`, `networks/wand`, `networks/roh_core`, and the installed recipes. |
| Energy and storage | An Energy Tap uses eight Copper Ingots and a Matter Pylon. Link it as an item and place it beside an FE provider. Power converts on demand. The optional Pylon connects to adjacent storage; item and tool payments check pylons before main inventory. Wear, bucket returns, container draining and full output storage are accounted for during actual work. At stock config, the FE buffer is 1,000,000, the conversion tax is 5%, and the base radius is 64 per axis. See `networks/energy_tap`, `networks/matter_pylon`, `RohPlacementResources`, and `minecraft/config/imperium-common.toml`. |
| Accepted operations | Select P1 and P2 with a linked Wand, carry materials, and schedule `/roh set minecraft:stone` on a small empty area. Preparing checks actual geometry, permissions and supplies. Accumulation reserves Roh before Applying. Native `RohPlacementJob` knows the UUID and exact count of applied positions and resolves success before sending the final result. Zero-change jobs, rejections, simulations and canceled edits have distinct paths. `RohCommandAccess` records the canonical command in the job's captured `RuleActor.Lease`. See `commands/set`, `commands/status`, `networks/feedback`, and `RohJobLifecycle`. |
| Safety and exact costs | Checked pack rates are 0.1 Roh per scanned position, 0.25 per placement, 1 base per removal plus a tool-dependent charge. `--force` skips ineligible removals. `--partial` can clear a position if an intended placement costs missing stock. `--naive` uses queue order without the structural retry strategy. `--silk` restricts available tools. `--hydrophobic` leaves fluid positions alone. The `-a` paste flag omits original clipboard air. The pack protects ore-tagged find targets in replace. See the installed flag entries and `networks/roh_costs`. |
| Shape and selection subsystem | The regular Wand is the source of cuboid selection. `p1`, `p2`, `measure`, `shift`, `expand`, `contract`, and `center` configure or inspect it. The construction commands include filled and hollow cylinders, spheres, ellipses and pyramids, plus wall, overlay and spline line. The Spline Wand records world control points separately. Stock shape input cap is 256. See `commands/line`, `commands/wall`, and the individual shape references. |
| Field work and fluids | Separate scheduler modes handle till, sow, reap and replant. Farm work uses eligible tools, seeds, drops space and optional paid bonemeal. Ordinary edits can directly displace standalone fluid with a solid placement. Removing a source into air uses an empty bucket, and placing a source consumes a filled bucket and returns its container. `--hydrophobic` skips fluid operations. The pod has different fluid rules. See `commands/fluids`, `commands/replant`, and `RohFluidTransfer`. |
| Clipboard and material plans | Copy and cut populate a clipboard. Rotate, mirror and stack transform or repeat it. `/roh save <name> [-a]` captures a reusable Matter Plan and `/roh load <name>` restores one. `/roh missing [name]` provides a nonconsuming material report. Normal paste checks availability before queueing. The clipboard preserves block states and excludes container inventories. A linked Matter Plan can invoke paste from a crouch-use action. Undo is a fresh paid, permission-checked restoration of applicable history. See `networks/matter_plan`, `commands/missing`, `commands/undo`, and `RohClipboardNbt`. |
| Prepaid construction | `/roh pod <plan name> [count]` pays the full bill and seals one to 64 deployments per request. An unused pod refunds its recorded bill minus the current tax with `/roh unpod`. Crouch-use deploys using the player's block position and the saved offset. Deployment consumes one accepted pod, works without the network, and uses an effective diamond-level harvest policy and its own fluid rules. Native `RohPodPlacement` separately counts actual applied positions. See `networks/matter_pod`, `commands/pod`, and `commands/unpod`. |
| Connection and Echo Wands | The Connection Wand records the source block and places a route to a clicked face. Default, Sticky, Manhattan and the configured Burrow mode change path choice. The Echo Wand has its own P1/P2 selection and captures a mirror axis for split, quad or eighths. Echo execution keeps its creator's authorization and pauses when that owner is unavailable. See both wand entries and `commands/echo`. Echo playback is automated rather than direct player construction. |
| Upgrade economics | Offline or out-of-range components contribute nothing. The pack gives a regular Amplifier an additional base radius and 4× affected-block cap, with a +200% work-fee surcharge. An online Multiversal unit enables remote dimensions and costs +500% of the work fee. An Accelerator adds four times the starting application rate and +100% work fee subject to the scheduler limits. Enhancers subtract ten percentage points per online unit up to 50%. The pack uses a 20-block-per-tick hard ceiling, 100,000 base affected blocks, and a 10,000 minimum floor. See the four upgrade entries and the common config. |
| Optional integrations | Mana Taps accept Botania supply and allow an online tap to include the request owner's carried mana. The Vis Tap preserves aura reserves, the Blood Tap has altar and explicitly owned orb routes, and the Starlight Tap accepts Astral Sorcery beams. Pylons expose supported AE2, Refined Storage, and Tom's Simple Storage routes. AE2 and RS can request autocrafting. The installed pack ships all named integration families. See the matching tap and interactions entries and the live guide for current server limits. |

Imperium takes its progression policy from Forge config and optional
CraftTweaker/GameStages rules. Auram currently supplies the common config
and the transformed guide. The tracked pack scripts define no Imperium recipe
or stage override. The stock command and flag paths needed for the introductory
course are enabled. Any authored milestone must report the actual owner's
committed work and keep Imperium's stage, claim, rollback, and resource
decisions authoritative.
