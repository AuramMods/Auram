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

## Survey district work orders

The Journal lives in
`minecraft/config/ftbquests/quests/chapters/imperium.snbt`.
Alteration is `auram:alteration`, with the Roh Wand icon and a lapis-blue
`#77C2FA` skill color. The survey uses blue order headings and copper site notes.

Hold the Imperium guide directly or in the Book of Holding's selected form,
or craft a starter component such as a Wand, Core, Pylon or Tap. Deliberately
held hardware also catches up returning players. The Journal verifies the
exact Patchouli ID, and the skill and the enrollment receipt remain personal.
FTB teams share work order completion and each player claims their own XP,
Knowledge and Power. Books and standard building materials on their own leave
the course hidden.

The center route follows the first bound network and a paid pad. The left
branch provisions storage, funding sources and hardware upgrades. Shapes,
curves, connectivity and a field experiment run down the right branch.
The clipboard runs from a sketch through a material report, a reusable paste,
and a prepaid Matter Pod. The charter requires a real pad, wall, replant,
Connection Wand route, paste and pod deployment. Shared storage integrations,
alternative energy sources, a cross-dimension experiment, separate salvage,
and Echo are elective study. The stock route uses a single dimension and
a small series of ordinary survival worksites.

## Gameplay XP and adaptations

Imperium 1.0.20 publishes native receipts through its optional server
integration in `RohProgress`. The reported actor comes from the captured
owner. The receipt uses a direct command, Connection Wand route, or
Matter Plan application and the strictly positive number of committed
positions. Echo playback and canceled, simulated or empty jobs earn no work
receipt. Native paid pods report funding, deployment and decomposition.
AdventureProgression tracks personal receipts. Adapt handles Knowledge and
rank purchases. The editing powers use Imperium's native job and cost APIs.

Discovery pays 15 XP. Each crafted native hardware type pays 10 XP once.
The first complete job of a command pays 10 XP, with one additional 10 XP
for the first geometry, field and routing proofs. Repeated paid edits award
`2 + min(16, floor(sqrt(applied blocks)))` XP per edit up to 140 per
five-minute window. Undo earns the first proof. Native pod operations pay
16 XP each on first success. Deployments additionally pay
`3 + min(12, floor(sqrt(applied blocks)))`, capped at 70 per five minutes.
The fixture and server exclude creative, spectator, fake-player and offline
credits. Prior paid work must be repeated once if it predates receipt tracking.

Earn each unlock yourself, even with the Journal closed. A prior personal unlock counts for the same save key. Ranks add to one another and cost 3, 3 and 4 Knowledge before modifiers. Each power uses 1 Power in total. The old bonuses no longer apply.

Press Adapt for the action shown. Alt + Adapt cycles choices. Ctrl + Adapt mutes the prompt. Sneaking changes specific actions. Unless stated otherwise, powers add no cooldown. Tips: `minecraft/kubejs/assets/auram/tips/imperium/`.

Link your tool to a Roh Core. With an active portable core, use your personal Wand selection instead. Stay within 48 blocks and keep the chunks loaded. Jobs use Imperium’s normal Roh, material and tool bills. Use `/roh abort` to stop an order. Project at most 512 blocks at once.

**Aristocrat:** Finish a real `/roh set` job first. Walk the Plan spends scan Roh but adds no work or travel credit. To circle the site, dry Peyote and take flight. Use Survey Flight II with a feather, then switch back to your Wand. Watch your saturation.

- **Walk the Plan** (`auram:alteration/survey_prism`): Finish a Set job. Press Adapt with a linked Matter Plan or a Wand selection and block offhand. Walk through the projection for 30 seconds. Each projection spends scan Roh. II colors removals red, replacements amber, additions green and skips blue. III lets you aim at a teammate and press Adapt. They press Adapt on a block to move your preview once, at your expense.
- **Restoration Order** (`auram:alteration/paced_form`): Build a Roh shape. Press Adapt with a Matter Plan to repair missing blocks at the saved offset. II repairs cracked masonry and changed states of the same block, leaving additions alone. III lets you aim at a trigger block with redstone dust offhand. The next rising signal orders one repair. Repeat before the pulse to cancel.
- **Crop Calendar** (`auram:alteration/field_hand`): Complete a field order. Select a flat row of farmland and press Adapt with seeds offhand. Repeat with different rows, up to 128 plots. Press with an empty offhand to sow them together. II lets you add the next crop to a row with Sneak + Adapt before sowing. Harvest ripe crops to leave space. III rotates through up to six seeds per row. Sneak + Adapt with empty offhand clears the calendar.
- **Road Crew** (`auram:alteration/line_runner`): Finish a spline or wand route. Set 2–16 points on a Spline Wand and hold a road block offhand. Adapt lays a three-wide road with raised edges. II adds center piers across gaps up to 12 blocks deep. III cuts and lines three-high tunnels through obstacles. Use Alt + Adapt to choose a section.
- **Remnant Yard** (`auram:alteration/salvage_ledger`): Dismantle a spare pod. Use Adapt on another pod to return its bill at normal tax. Press Adapt with a Matter Plan to project a build using returned blocks on empty sites. II replaces the block you hold offhand with the first recovered block type. III lets you sneak to fit a smaller plan to available stock. Projection costs scan Roh. Empty your offhand and press Adapt again to pay for the actual build.

## Site supply schedules

| Tier and issuing order | Draws with relative weights |
| --- | --- |
| Lapis-Side Field Supplies (`7AAD00000000F001`) after Complete the Test Pad | Wand ×1 (4), Lapis Lazuli ×9 (6), Copper Ingot ×8 (5). Each result replenishes material or tools used on the test pad. |
| Roh Yard Stores (`7AAD00000000F002`) after Keep Spare Network Parts | Matter Pylon ×2 (5), Roh Enhancer ×1 (4), Roh Amplifier ×1 (3), Roh Accelerator ×1 (3). The prerequisites have introduced all four devices. |
| District Commissioning Stock (`7AAD00000000F003`) after Sign Off the Survey District | Roh Core ×2 (4), Roh Enhancer ×2 (5), Roh Accelerator ×2 (4), Roh Amplifier ×2 (4). These are usable spare components for a second district. |

All draws require an explicit claim. The charter also pays one permanent
Adapt Power, a Roh Core and two Matter Pylons. The native 42 tips remain
available. Twelve additional survey notices live in
`minecraft/kubejs/assets/auram/tips/imperium/`.
## Rendered Journal

Forge 47.4.10 rendered the stock chapter in a muted background instance with
the narrator prompt disabled. The selected Book of Holding form opened the
actual Imperium Patchouli guide and revealed the welcome. The pending charter
remained hidden on a fresh profile. With the route staged, the detail view
showed the Roh Wand as the task and reward icon, the localized Alteration
name, and the instructions below the tasks. The tips loader found all
twelve new notices, 42 native Imperium tips, and 81 other tips. Forge logged
its config exception during integrated-world teardown after the world saved.

The initial overview had seven strict dependency-line crossings. The
revised map places supplies on the left, plan work in the center, and
geometry and farming on the right, with separate lines into the charter.
A final spacing pass separated the plan rotation and accelerator nodes.

- [District admission](imperium/welcome.jpg)
- [District overview at fit-to-view](imperium/overview.jpg)
- [First paid pad at playing zoom](imperium/pad.jpg)
- [Survey order details](imperium/detail.jpg)

## Earlier server verification

The release passed 180 Imperium tests and 126 AuramCore tests. A private Forge
47.4.10 server verified independent discovery by guide, first craft, and
historical hardware. It canceled an unfunded job and then supplied a linked
Energy Tap with real Forge Energy. The release tested the former rank bonuses.

Actual tilling and replanting, Connection Wand paths, a paid Matter Plan
paste, six funded pods, an off-site deployment, and five native pod refunds
exercised the native operations. The fixture staged preceding Journal
orders and used only live work receipts to complete the charter. It claimed
each reward tier, rejected an unassigned teammate's XP claim, verified the
personal claim after that teammate enrolled, and checked for duplicate
Knowledge payouts. Restarting preserved the claimed Power, purchased
rank and deliberate unassignment.

## Quest ledger

| Survey order | Prerequisites | Evidence | XP / Knowledge / Power | Parts and roll | Guide entry |
| --- | --- | --- | --- | --- | --- |
| Register a New Worksite (`7AAD000000000100`) | — | `discovery` | 0 / 0 / 0 | — | `networks/getting_started` |
| Cut a Lapis Wand (`7AAD000000000200`) | Register a New Worksite | `imperium:wand` | 8 / 2 / 0 | minecraft:lapis_lazuli ×3 | `networks/wand` |
| Give the Network a Name (`7AAD000000000300`) | Register a New Worksite | `imperium:roh_core` | 10 / 3 / 0 | — | `networks/roh_core` |
| Put a Tap on the Supply (`7AAD000000000400`) | Give the Network a Name | `imperium:roh_energy_tap` | 11 / 3 / 0 | — | `networks/energy_tap` |
| Complete the Test Pad (`7AAD000000000500`) | Cut a Lapis Wand, Put a Tap on the Supply | `edit/set` | 14 / 4 / 0 | Common roll | `commands/set` |
| Mark the Ground Before Moving It (`7AAD000000000600`) | Complete the Test Pad | `imperium:wand` | 8 / 2 / 0 | — | `commands/measure` |
| Stop, Inspect, Restart (`7AAD000000000700`) | Mark the Ground Before Moving It | `imperium:roh_core` | 8 / 2 / 0 | — | `commands/abort` |
| Stock the Pylon (`7AAD000000000800`) | Complete the Test Pad | `imperium:matter_pylon` | 10 / 3 / 0 | — | `networks/matter_pylon` |
| Change the Source, Keep the Core (`7AAD000000000900`) | Stock the Pylon | `imperium:roh_mana_tap` | 11 / 3 / 0 | — | `networks/mana_tap` |
| Survey Local Aura (`7AAD000000000A00`) | Change the Source, Keep the Core | `imperium:roh_vis_tap` | 12 / 3 / 0 | — | `networks/vis_tap` |
| Draw from the Altar Ledger (`7AAD000000000B00`) | Change the Source, Keep the Core | `imperium:roh_blood_tap` | 12 / 3 / 0 | — | `networks/blood_tap` |
| Set the Night Shift (`7AAD000000000C00`) | Change the Source, Keep the Core | `imperium:roh_starlight_tap` | 12 / 3 / 0 | — | `networks/starlight_tap` |
| Bring a Network Inventory Online (`7AAD000000000D00`) | Stock the Pylon | `imperium:matter_pylon` | 12 / 3 / 0 | — | `interactions/ae2` |
| Lower a Real Work Quote (`7AAD000000000E00`) | Stock the Pylon | `imperium:roh_enhancer` | 12 / 4 / 0 | — | `networks/roh_enhancer` |
| Schedule a Faster Front (`7AAD000000000F00`) | Lower a Real Work Quote | `imperium:roh_accelerator` | 13 / 4 / 0 | — | `networks/roh_accelerator` |
| Move the Worksite Boundary (`7AAD000000001000`) | Lower a Real Work Quote | `imperium:roh_amplifier` | 13 / 4 / 0 | — | `networks/roh_amplifier` |
| Keep Spare Network Parts (`7AAD000000001100`) | Schedule a Faster Front, Move the Worksite Boundary | `imperium:roh_enhancer`, `imperium:roh_accelerator`, `imperium:roh_amplifier` | 14 / 4 / 0 | Rare roll | `networks/configuration` |
| Extend the Survey Across Dimensions (`7AAD000000001200`) | Move the Worksite Boundary | `imperium:roh_multiversal_amplifier` | 20 / 5 / 0 | — | `networks/roh_multiversal_amplifier` |
| Pour a Plain Form (`7AAD000000001300`) | Complete the Test Pad | `shape` | 12 / 4 / 0 | — | `commands/cyl` |
| Draw a Hollow Section (`7AAD000000001400`) | Pour a Plain Form | `edit/hcyl` | 13 / 4 / 0 | — | `commands/hcyl` |
| Run a Second Shape Family (`7AAD000000001500`) | Pour a Plain Form | `edit/pyramid` | 13 / 3 / 0 | — | `commands/pyramid` |
| Skin a Worksite (`7AAD000000001600`) | Draw a Hollow Section | `edit/overlay`, `edit/wall` | 15 / 4 / 0 | — | `commands/overlay` |
| Lay a Curve from Three Points (`7AAD000000001700`) | Pour a Plain Form | `imperium:spline_wand`, `edit/line` | 16 / 5 / 0 | — | `commands/line` |
| Route Around the Pier (`7AAD000000001800`) | Lay a Curve from Three Points | `imperium:connection_wand`, `edit/connect` | 17 / 5 / 0 | — | `networks/connection_wand` |
| Let an Echo Mirror the Test (`7AAD000000001900`) | Route Around the Pier | `imperium:echo_wand` | 15 / 4 / 0 | — | `networks/echo_wand` |
| Account for What Comes Out (`7AAD000000001A00`) | Keep Spare Network Parts | `edit/replace` | 13 / 4 / 0 | — | `commands/replace` |
| Clear a Source with a Bucket (`7AAD000000001B00`) | Account for What Comes Out | `minecraft:water_bucket` | 10 / 3 / 0 | — | `commands/fluids` |
| Till a Survey Row (`7AAD000000001C00`) | Draw a Hollow Section | `edit/till` | 11 / 3 / 0 | — | `commands/till` |
| Sow Something You Can Replant (`7AAD000000001D00`) | Till a Survey Row | `edit/sow` | 12 / 3 / 0 | — | `commands/sow` |
| Reap, Then Restore the Row (`7AAD000000001E00`) | Sow Something You Can Replant | `edit/reap`, `edit/replant` | 17 / 5 / 0 | — | `commands/replant` |
| Lift a Pattern into the Clipboard (`7AAD000000001F00`) | Complete the Test Pad | `imperium:plan` | 10 / 3 / 0 | — | `networks/matter_plan` |
| Turn a Pattern Before You Pay (`7AAD000000002000`) | Lift a Pattern into the Clipboard | `imperium:plan` | 11 / 3 / 0 | — | `commands/mirror` |
| Run the Missing Materials Report (`7AAD000000002100`) | Lift a Pattern into the Clipboard | `imperium:plan` | 10 / 3 / 0 | — | `commands/missing` |
| Build from Your Own Plan (`7AAD000000002200`) | Run the Missing Materials Report | `edit/paste` | 18 / 5 / 0 | — | `commands/paste` |
| Put the Last Change Back (`7AAD000000002300`) | Build from Your Own Plan | `edit/undo` | 15 / 4 / 0 | — | `commands/undo` |
| Make and Unlink a Plan Copy (`7AAD000000002400`) | Run the Missing Materials Report | `imperium:plan` | 9 / 3 / 0 | — | `networks/matter_plan` |
| Prepay a Deployment (`7AAD000000002500`) | Build from Your Own Plan | `pod/funded` | 20 / 5 / 0 | — | `commands/pod` |
| Build Where the Core Cannot Reach (`7AAD000000002600`) | Prepay a Deployment | `pod/deployed` | 21 / 5 / 0 | — | `networks/matter_pod` |
| Reclaim an Unspent Bill (`7AAD000000002700`) | Prepay a Deployment | `pod/decomposed` | 15 / 4 / 0 | — | `commands/unpod` |
| Sign Off the Survey District (`7AAD000000002800`) | Account for What Comes Out, Skin a Worksite, Reap, Then Restore the Row, Route Around the Pier, Build Where the Core Cannot Reach | `edit/set`, `edit/wall`, `edit/replant`, `edit/connect`, `edit/paste`, `pod/deployed` | 34 / 8 / 1 | Roh Core ×1, Matter Pylon ×2, Epic roll | `networks/feedback` |

- Charter and standard fieldwork awards 365 Alteration XP, 102 Knowledge and 1 permanent Power.
- Electives awards 162 Alteration XP, 43 Knowledge and 0 permanent Power.
