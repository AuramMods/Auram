# Auram Adapt redesign proposal

Give each skill three powers worth spending a slot on. Start with **Fallout Survey**. Take a Geiger reading, buy rank I and see harmful radiation on the map and minimap. When the wind turns, you can decide whether to move the caravan, start a scrubber or risk the crossing. A second reactor cannot do that for you.

[Shortlist](#shortlist) · [Adventure](#adventure) · [Magic](#magic) · [Technology](#technology) · [Dimensions](#dimensions) · [Origins](#origins) · [Radiation and smoke](#radiation-and-smoke) · [Crossovers](#crossovers) · [First playtest](#first-playtest)

This is a proposal. [The inventory](adapt-skills.txt) records what players have today. The tables cover all 47 mod skills and 8 dimension skills. Every old adaptation has a candidate, including the ones I'd leave out of the first release.

| What you buy today | What I'd buy instead |
| --- | --- |
| Pan Hand cuts skillet cooking time by 16% at rank I. | Pan Parry lets you bat an arrow away with a hot skillet. At rank II you can aim it back. |
| Printer Cadence cuts Schematicannon shot delay by 20%. | Railhead builds straight from a freight car. At rank III your train lays the track ahead of it. |
| Quiet Soles gives each footstep a 45% chance to go unheard. | Stolen Sound lets you save a footstep. Throw it down a side passage to draw a Warden away. |
| Pump Technique cuts pumping exhaustion by 20%. | Compressed Vent clears a lane through smoke. Brace at rank III and hold it open for a rescue. |
| Cinder Economy cuts Ember use on two tools by 12%. | Ash Memory remembers failed Tablet attempts and rules out bad mixtures. You still learn by trying. |

## What earns a slot

In the current pack, 213 of 295 adaptations use a percentage in at least one rank. Fifty-five use the same 20%, 40%, 60% progression. The problem is the choice. One full three-rank purchase costs 10 Knowledge before modifiers. It occupies one Power at any rank. At master level 25 the [base allowance](../minecraft/config/adapt/adapt.toml#L67) is eight Power. At level 100 it's sixteen. Would you keep a faster skillet in one of those slots once you had two campfires?

Stock Adapt gives us a better test. [Worldsplitter](../minecraft/config/adapt/languages/en_US.toml#L896) turns your axe into a returning projectile that smashes the ground. [Frozen Moment](../minecraft/config/adapt/languages/en_US.toml#L933) lets you throw a stasis field. [Living Wall](../minecraft/config/adapt/languages/en_US.toml#L1033) lets you plant your shield to shelter other players. [Smart Shape](../minecraft/config/adapt/languages/en_US.toml#L5337) just turns a block in place. That last one is small enough to explain in five words and useful every time you build.

Ask what the player can do at rank I, even if they already have ten machines. If the answer is just "wait less," cut it or fold it into a power that changes how they play. If the mod already does it with a tool or a toggle, name what the adaptation adds. A builder who can spot the one crossed signal in a factory has a reason to keep that slot.

## Council decision

All three reviewers wanted a useful first rank and powers tied to the work that earns XP. They differed on how much to keep.

- Astra favored keeping the 55 skills and tracing replacements back to existing IDs. That gives every purchase an answer and every player a way to compare old and new.
- Opus favored about 175 strong choices, usually three or four per mod. Opus also suggested moving small efficiency perks into cheap Masteries. I'd cut those perks unless players miss them. A cheaper wait-time reduction still loses to a second machine.
- Neon favored four or five per mod, three per dimension and a signature Masterwork for each skill. That gives specialists more to chase, but assumes they can spare the Power. Test the existing Mastery bundles before adding a separate Power pool or designing 55 more rewards.

My recommendation is **165 first picks and 130 alternatives**. Cover every old slot on paper. Prototype seven powers before building the rest. Promote a fourth choice only if players with the same tools choose it over one of the three for a different job. If everyone takes the same two perks together, try selling them together. The [playtest](#first-playtest) spells out how to tell.

## How to read the tables

Replace 273 adaptations, rework 21 and keep 1. That's the full comparison, not a release quota. Bold names are first picks. Plain names are alternatives. *Keep* preserves the mechanic. *Rework* keeps the useful part and changes how it plays. An unmarked name replaces the old effect. Click a current name for its original wording, ranks and ID.

**Unlock** is the action that makes rank I available to buy. It belongs on its own line in the menu. These are proposed milestones. Where they differ from the old ones, use the new action. Ranks build on one another. A new value replaces the old one. The last two columns say only what changes. Thaumic Sense still has two ranks.

Write the effect first. Put the control, cost and cooldown beside it. Keep the server's ownership checks out of the sentence. If a perk really does make a machine 15% faster, write "Runs 15% faster." If it cuts a 20-second job to 17 seconds, write "Takes 15% less time." Those numbers mean different things.

## Shortlist

Pick a mod to jump to all its candidates. The first column uses the same codes as the inventory. The first choice is the one I'd try in a demo, not a prerequisite.

| Skill | Try this first | What you get at rank I | Two more picks |
| --- | --- | --- | --- |
| [A01 Apotheosis](#a01-apotheosis--apotheology) | Heirloom | Salvage one affix and move it to matching gear instead of taking scrap. | Keeper's Bell, Trick Fletching |
| [A02 Aquaculture](#a02-aquaculture--fishing) | Rescue Reel | Hook a swimmer and tow them to shore. | Read the Rise, Undertow |
| [A03 Butchery](#a03-butchery--butcher) | Salt Circle | Lay salt across a doorway to stop undead crossing. | Borrowed Hide, Bloodhound |
| [A04 Fancy Trinkets](#a04-fancy-trinkets--trinkster) | Ward Reversal | Knock an attacker back with the force your trinket blocked. | Second Opinion, Pearl Tether |
| [A05 Farmer's Delight](#a05-farmers-delight--chef) | Pan Parry | Bat an arrow away with a hot skillet. | Mise en Place, Second Course |
| [A06 Imperium](#a06-imperium--alteration) | Walk the Plan | Walk through a full-size ghost of your planned edit. | Restoration Order, Road Crew |
| [A07 Mystical Agriculture](#a07-mystical-agriculture--mysticism) | Jarbound | Call a harmless scout from a filled soul jar. | Seed Mandala, Four Seasons |
| [A08 Nomadic Tents](#a08-nomadic-tents--nomadic) | Hanging Camp | Pitch a tent against a cliff on a canvas platform. | Camp Porter, Pass Through |
| [A09 Psychedelicraft](#a09-psychedelicraft--drugs) | Bottled Rift | Spend Rift Jar reserve to replay your last 10 seconds as a ghost. | Survey Flight, Sour Switch |
| [A10 Terramity](#a10-terramity--adventuring) | Duet | Leave your Ocarina song playing where you cast it. | Dash Cancel, Fault Line |
| [M01 Arcane Archives](#m01-arcane-archives--archival) | Requisition Slip | Save a supply list in the Manifest and pull it at a Brazier. | Splinter Key, Bucket Brigade |
| [M02 Ars Magica](#m02-ars-magica--archmage) | Burnout Nova | Vent half your Burnout in a blast that knocks enemies away. | Spell Catcher, Guardian's Lesson |
| [M03 Ars Nouveau](#m03-ars-nouveau--nouveoua) | Living Margins | Write a second spell that fires when the first misses. | Overdraw, Familiar Relay |
| [M04 Astral Sorcery](#m04-astral-sorcery--astrosorcerer) | Star Calendar | See tonight's known constellations and when each returns. | Sky Surveyor, Star Ferry |
| [M05 Bewitchment](#m05-bewitchment--wicked) | Forked Fortune | See a fortune before you accept it. Refusal spends the reading. | Bitter Bottle, Fine Print |
| [M06 Blood Magic](#m06-blood-magic--demonic) | Blood Debt | Spend 25,000 LP to survive a lethal hit with 1 heart. | Will Hunt, Muscle Memory |
| [M07 Botania](#m07-botania--elven) | Bifrost Runner | Spend mana to run across a rainbow bridge in midair. | Garden Choir, Mana Steward |
| [M08 Embers Rekindled](#m08-embers-rekindled--pyrosmith) | Smoke Screen | Spend Ember to vanish from monsters in a cloud of ash for 3 seconds. | Clockwork Claw, Ash Memory |
| [M09 Forbidden & Arcanus](#m09-forbidden--arcanus--arcane) | Soul Lantern | Light a lantern with an extracted soul to reveal invisible monsters. | Forge Echo, Borrowed Wings |
| [M10 Hexerei](#m10-hexerei--wicken) | Broom Rescue | Whistle for your broom to catch you in midair. | Cloud in a Bottle, Sagewind |
| [M11 Malum](#m11-malum--malyk) | Reaper's Hook | Throw your scythe to sweep loose spirits back to you. | Ward Break, Palimpsest |
| [M12 Nature's Aura](#m12-natures-aura--naturist) | Aura Atlas | Map the Aura around Natural Altars you've visited. | Second Spring, Greenhouse Pact |
| [M13 Occultism](#m13-occultism--occult) | Chalk Stamp | Sweep your chalk across a projected pentacle to fill matching marks. | Crusher's Lunch, Relief Shift |
| [M14 Roots Classic](#m14-roots-classic--druid) | Grove Walk | Slip through leaves with a piece of matching bark. | Rootbound, Willow Bandage |
| [M15 Thaumcraft](#m15-thaumcraft--thaumaturge) | Thaumic Sense | See what Goggles of Revealing show without wearing them. | Flux Siphon, Golem Foreman |
| [M16 Theurgy](#m16-theurgy--theurgy) | Prospector's Bargain | See which sulfur swaps your Reformation Array can afford. | Assay Map, Mother Culture |
| [M17 Witchery](#m17-witchery--witchery) | Moon Hunt | Change form to follow the scent of the last creature you wounded. | Bottle Trap, Heartbeat |
| [T01 Applied Energistics 2](#t01-applied-energistics-2--networking) | Work Order | Point your Wireless Terminal at a build to order its missing parts. | Impact Survey, Craft Rescue |
| [T02 Create](#t02-create--creationist) | Railhead | Build a schematic straight from a docked freight car. | Kickstart, Backtank Brake |
| [T03 Draconic Evolution](#t03-draconic-evolution--draconic) | Impact Battery | Store a shielded hit and spend OP to blast it back. | Dragon's Eye, Return Rift |
| [T04 Ender IO](#t04-ender-io--enderneering) | Obelisk Front | Make the Weather Obelisk change just the weather over your base. | Conduit Lens, Long Shot |
| [T05 Extreme Reactors](#t05-extreme-reactors--extremism) | Control Room | Read fuel, waste and rising heat through the casing. | Island Grid, Freewheel |
| [T06 Immersive Engineering](#t06-immersive-engineering--engineer) | Core Survey | Pin each Core Sample and its deposit on your map. | Line Crew, Storm Railgun |
| [T07 Industrial Foregoing](#t07-industrial-foregoing--industrialist) | Tunnel Stride | Set an Infinity Drill to stop one block short of a fluid pocket. | Rubber Patch, Rescue Capsule |
| [T08 Integrated Dynamics](#t08-integrated-dynamics--integrator) | Circuit Survey | Inspect a cable to see its parts, update rates and upkeep. | Foot Switch, Batch Promise |
| [T09 Mekanism](#t09-mekanism--mekanist) | Infusion Tap | Drain leftover infusion material into a compatible cartridge. | Miner's Stencil, Chemical Lock |
| [T10 NuclearCraft · Overhauled](#t10-nuclearcraft--overhauled--nuclear) | Fallout Survey | See harmful radiation on your map and minimap. | Field Medic, Clean Room |
| [T11 PneumaticCraft](#t11-pneumaticcraft--pneumatics) | Compressed Vent | Fire a jet of compressed air to cut a clear lane through smoke. | Air Chisel, Rescue Drone |
| [T12 Project Red](#t12-project-red--electrician) | Live Bypass | Bridge a gate with your screwdriver while you work on it. | Grid Surveyor, Test Bench |
| [T13 ProjectE](#t13-projecte--equivalence) | Matter Bond | Reserve EMC to replace a learned block if it breaks in a blast. | Heat Sink, Matter Palette |
| [T14 Psi](#t14-psi--psionic) | Ghost Cast | Preview a spell's path and target without firing it. | Moving Geometry, Orbit |
| [T15 qCraft Reimagined](#t15-qcraft-reimagined--quantum) | Twin Witness | See which of two entangled blocks someone is watching. | Schrödinger's Workshop, Freight Shadow |
| [T16 Refined Storage](#t16-refined-storage--storagous) | Loadout Disk | Save a hotbar and swap it with supplies on the Grid. | Rain Check, Network Magnet |
| [T17 Satiscraftory](#t17-satiscraftory--optimization) | Belt Rider | Hop on a conveyor and ride beside its cargo. | Smoke Signals, Traffic Control |
| [T18 Thermal Series](#t18-thermal-series--thermodynamics) | Air Line | Breathe from a parked Underwater Minecart through a diving hose. | Heat Exchange, Rain Rail |
| [T19 Tinkers' Construct](#t19-tinkers-construct--forging) | Molten Edge | Dip a tool in molten metal to smelt the next 16 blocks it mines. | Spare Head, Slime Sling |
| [T20 Tom's Simple Storage](#t20-toms-simple-storage--accounting) | Stock Clerk | Give a Basic Inventory Hopper a list of supplies for one crate. | Network Survey, Steady Signal |
| [D01 The Aether](#d01-the-aether--heavenly) | Cloudstep | Jump during a fall to plant a cloud under your feet for 3 seconds. | Crosswind, Valkyrie Dive |
| [D02 Atum](#d02-atum--arid) | Sandsight | See 16 blocks ahead through blowing sand and spot solid cover. | Dune Surf, Scarab Guard |
| [D03 The End](#d03-the-end--alien) | Pearl Brake | Recall a thrown pearl before it lands to cancel the jump. | Levitation Pilot, Void Anchor |
| [D04 The Midnight](#d04-the-midnight--umbral) | Gloam Sight | See nearby silhouettes through Midnight smoke and ordinary haze. | Rockshroom Veil, Shadow Hunt |
| [D05 The Nether](#d05-the-nether--hellscape) | Cinder Stomach | Spend saturation to absorb a fire hit and put yourself out. | Ash Walker, Wither Crown |
| [D06 The Otherside](#d06-the-otherside--soul) | Stolen Sound | Catch the vibration of your next step, splash or landing. | Sound Barrier, Echo Map |
| [D07 The Overworld](#d07-the-overworld--earthling) | Storm Sense | Hear a warning and see where nearby lightning will strike. | Sounding Pick, Hold the Door |
| [D08 Twilight Forest](#d08-twilight-forest--nightowl) | Serpent's Wake | Dash along a curving path that parts forest smoke as you go. | Yeti Mantle, Lich's Last Trick |

## Adventure

### A01 Apotheosis · Apotheology

Build the gear you meant to make. Give spawner rooms an off switch and archers a reason to visit the fletching table.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Economical Inscription](adapt-skills.txt#L124 "auram:apotheology/economical_inscription") | Held Offer | Enchant at the table. | Pin an enchantment offer while you change shelves. | See which shelf changes would invalidate it. | Move the offer to another compatible item and pay its new cost. |
| [Reclaimer’s Eye](adapt-skills.txt#L128 "auram:apotheology/reclaimers_eye") | **Heirloom** | Salvage rarity material. | Salvage one affix and move it to matching gear instead of taking scrap. | Lock that affix through your next reforge. | Trade a second donor's affix for one on the reforged item. |
| [Gemcutter’s Hand](adapt-skills.txt#L133 "auram:apotheology/gemcutters_hand") | Split Setting | Cut a gem. | Cut a gem into two switchable facets for one socket. | Switch facets when you draw a weapon or raise a shield. | Flip every linked socket with one gesture. |
| [Spawner Handling](adapt-skills.txt#L137 "auram:apotheology/spawner_handling") | **Keeper's Bell** | Silk Touch a spawner. | Ring a bell to put a nearby spawner to sleep. | Give it a mob limit and let it wake itself. | Conduct a wave fight across linked spawners in the order you choose. |
| [Measured Draught](adapt-skills.txt#L141 "auram:apotheology/measured_draught") | Potion Reflex | Use a Potion Charm. | Set a charm to fire when you catch fire, fall or lose health. | Spend a charge to protect a nearby friend instead. | Fire a second charm when the first effect ends. |
| [Fletcher’s Batch](adapt-skills.txt#L145 "auram:apotheology/fletchers_batch") | **Trick Fletching** | Fletch arrows. | Fletch rope arrows that leave a climbable line. | Pin a monster to the floor with a barbed arrow. | Run a zipline between two embedded arrows. |

### A02 Aquaculture · Fishing

Catch a missing species, work a shore with friends or haul a diver out of trouble. Leave bonus loot to stock Seaborne.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Patient Float](adapt-skills.txt#L153 "auram:fishing/patient_float") | **Read the Rise** | Land a fish. | See the fish on your line before you reel it in. | Release it without ending the cast. | Set the float to ring only for catches on your list. |
| [Bait Keeper](adapt-skills.txt#L157 "auram:fishing/bait_keeper") | Chum Line | Catch one with bait. | Bait a patch of water to draw local fish to the surface. | Use a sample to lure its species where it lives. | Lead the school into a net pen for other anglers. |
| [Sturdy Ferrule](adapt-skills.txt#L161 "auram:fishing/sturdy_ferrule") | **Rescue Reel** | Land a catch with a Hook. | Hook a swimmer and tow them to shore. | Anchor the line and reel yourself to the hook. | Winch a crewed boat up a ledge. |
| [Worm Cultivator](adapt-skills.txt#L165 "auram:fishing/worm_cultivator") | Live Tackle | Collect a farmed Worm. | Clip a worm tin to your rod to feed it from your tackle box. | Pair each hook with a bait and swap both on the line. | Hang the box on a pier to supply every rod in the party. |
| [Dockside Cook](adapt-skills.txt#L169 "auram:fishing/dockside_cook") | Catch of the Day | Prepare Sushi or Turtle Soup. | Turn fresh catches into sushi on the deck of a boat. | Pack turtle soup that gives divers an emergency breath. | Serve a boat feast that lets the crew breathe underwater for 5 minutes. |
| [Current Rider](adapt-skills.txt#L173 "auram:fishing/current_rider") | **Undertow** | Dive in Neptunium gear. | Kick off the seabed in Neptunium boots to launch out of the water. | Dive back in to send a current where you aim. | Leave a stream that carries swimmers and boats up waterfalls. |

### A03 Butchery · Butcher

Use the whole carcass. Bring a hide on a hunt, set bait, then feed a camp with the roast.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Careful Curing](adapt-skills.txt#L181 "auram:butcher/careful_curing") | **Borrowed Hide** | Cure a hide. | Wear a cured hide to walk among that species until you attack. | Mimic its call to draw a herd. | Lead the herd through a gate and settle it there. |
| [Steady Crank](adapt-skills.txt#L185 "auram:butcher/steady_crank") | Bait Grinder | Grind meat. | Grind scraps into bait that draws predators off you. | Add a trophy to lure only its species. | Stuff a decoy carcass that holds the pack's attention while you escape. |
| [Salt Keeper](adapt-skills.txt#L190 "auram:butcher/salt_keeper") | **Salt Circle** | Evaporate salt. | Lay salt across a doorway to stop undead crossing. | Connect lines into a ward around camp. | Break the circle to drive trapped undead out. |
| [Even Heat](adapt-skills.txt#L194 "auram:butcher/even_heat") | Carving Station | Carve a roast. | Carve a roast straight onto waiting plates before it burns. | Let hungry guests serve themselves from the spit. | Ring the dinner bell to feed nearby allies and their pets. |
| [Careful Cleanup](adapt-skills.txt#L198 "auram:butcher/careful_cleanup") | **Bloodhound** | Clean up blood. | Wipe up blood to identify the animal it came from. | Give the rag to a wolf to track others of its kind. | Send the wolf to fetch a matching dropped carcass. |

### A04 Fancy Trinkets · Trinkster

Let one set of Curios answer several situations without giving away extra slots.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Essence Eye](adapt-skills.txt#L206 "auram:trinkster/essence_eye") | Essence Hunt | Loot an essence. | Hold an essence to identify creatures that can drop it. | Mark the right prey for your party. | Spend one essence to call a nearby matching creature out of hiding. |
| [Reforge Recovery](adapt-skills.txt#L210 "auram:trinkster/reforge_recovery") | **Second Opinion** | Reforge a trinket. | Choose between the old and new quality after a reforge. | Roll two new qualities and pick one. | Move a quality to a matching trinket by swapping the two rolls. |
| [Ward Polish](adapt-skills.txt#L214 "auram:trinkster/ward_polish") | **Ward Reversal** | Ward off a hit. | Knock an attacker back with the force your trinket blocked. | Store the force and release it as a shockwave instead. | Give the stored block to an ally facing the same danger. |
| [Warp Attunement](adapt-skills.txt#L218 "auram:trinkster/warp_attunement") | **Pearl Tether** | Jump with a Warp Pearl. | Use the Warp Pearl again within 5 seconds to jump back. | Leave the tether in place until you land. | Bring a willing passenger on the return trip. |
| [Growth Tending](adapt-skills.txt#L222 "auram:trinkster/growth_tending") | Walking Orchard | Grow a crop with a charm. | Pick which crop your Growth Charm tends. | Store growth while you travel and release it into a chosen row. | Leave the charm on a scarecrow to tend that plot in your place. |

### A05 Farmer's Delight · Chef

Cook for an expedition. A good meal should change what the party can survive, and a skillet should earn a hotbar slot.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Knife Care](adapt-skills.txt#L230 "auram:chef/knife_care") | **Mise en Place** | Cut an ingredient. | Pin a meal and cut only what the recipe needs. | Send each cut straight to its pot. | Prepare a whole dinner order across several pots without mixing dishes. |
| [Stockpot Rhythm](adapt-skills.txt#L234 "auram:chef/stockpot_rhythm") | Soup Run | Serve a pot meal. | Carry a full cooking pot without spilling it. | Serve bowls straight from the carried pot. | Ladle soup over a campfire to share its effects with the party. |
| [Pan Hand](adapt-skills.txt#L238 "auram:chef/pan_hand") | **Pan Parry** | Cook in a handheld Skillet. | Bat an arrow away with a hot skillet. | Aim it back at the shooter. | Smack a fireball into the ground to light a ring of fire. |
| [Kitchen Garden](adapt-skills.txt#L242 "auram:chef/kitchen_garden") | Seed to Supper | Harvest a ripe crop. | Hold a recipe to find ripe ingredients in your garden. | Harvest one meal's worth into a basket. | Give the basket to a bound Harvester golem to fill for dinner. |
| [Sustaining Table](adapt-skills.txt#L246 "auram:chef/sustaining_table") | **Second Course** | Eat a dish with Comfort or Nourishment. | Save a meal's Comfort for your next injury. | Bank Nourishment separately for the next time you go hungry. | Set a feast that gives each guest their own reserve. |

### A06 Imperium · Alteration

Imperium already copies, rotates and undoes builds. Spend Roh to compare a plan with the world and repair only what changed.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Survey Prism](adapt-skills.txt#L254 "auram:alteration/survey_prism") | **Walk the Plan** | Finish a Set job. | Walk through a full-size ghost of your planned edit. | Color the blocks it would remove, replace or skip. | Invite a teammate to move the preview while you inspect it. |
| [Paced Form](adapt-skills.txt#L258 "auram:alteration/paced_form") | **Restoration Order** | Build a Roh shape. | Rebuild missing blocks from a saved Matter Plan. | Replace damage without touching later additions. | Mark a repair zone and let a redstone pulse order the work. |
| [Field Hand](adapt-skills.txt#L262 "auram:alteration/field_hand") | Crop Calendar | Finish a field order. | Paint rows of different seeds in a single field order. | Tell each row what to plant after harvest. | Rotate the field through saved planting plans as crops ripen. |
| [Line Runner](adapt-skills.txt#L266 "auram:alteration/line_runner") | **Road Crew** | Finish a spline or wand route. | Sweep a road cross section along a spline. | Add piers only where the road crosses a gap. | Cut tunnels and lay their lining on the same route. |
| [Salvage Ledger](adapt-skills.txt#L270 "auram:alteration/salvage_ledger") | Remnant Yard | Dismantle a spare Matter Pod. | Send leftovers from a Matter Pod into the next build. | Substitute spare blocks for a chosen material in the preview. | Fit a smaller version of the plan to the stock you have. |

### A07 Mystical Agriculture · Mysticism

Turn a field into a working stockroom. The altar, soul jars and elemental vessels still determine what the farm can make.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Patient Watering](adapt-skills.txt#L279 "auram:mysticism/patient_watering") | Rain Stitch | Water an essence crop. | Draw an irrigation path with a watering can. | Route captured rain along that path while you work elsewhere. | Cast a moving raincloud that follows the rows through a drought. |
| [Seed Steward](adapt-skills.txt#L283 "auram:mysticism/seed_steward") | Nursery | Harvest on Essence Farmland. | Lift a growing essence crop without losing its growth. | Move a row to suitable farmland with one sweep. | Swap two planted rows without resetting either crop. |
| [Focused Infusion](adapt-skills.txt#L287 "auram:mysticism/focused_infusion") | **Seed Mandala** | Infuse a seed. | Choose a seed and lay out its ingredients on the pedestals. | Request missing ingredients from a linked chest. | Chain different seed recipes from a planting list. |
| [Soul Resonance](adapt-skills.txt#L291 "auram:mysticism/soul_resonance") | **Jarbound** | Fill a Soul Jar with a Soulium Dagger. | Call a harmless scout from a filled soul jar. | See through its eyes until you recall it. | Spend souls to let the scout fight beside you for 30 seconds. |
| [Reprocessor Calibration](adapt-skills.txt#L295 "auram:mysticism/reprocessor_calibration") | Seed Bank | Reprocess a seed. | Protect the last plantable seed of each type from reprocessing. | Keep a separate planting reserve for each field. | Replant empty spots from the reserve before grinding the surplus. |
| [Elemental Conservation](adapt-skills.txt#L299 "auram:mysticism/elemental_conservation") | **Four Seasons** | Finish an Awakening recipe. | Feed Fire Essence to awakened gear to melt a path through ice. | Use Earth to raise cover or Water to put out a blaze. | Spend Air to lift the cover and hurl it at enemies. |

### A08 Nomadic Tents · Nomadic

Make a tent a base for an expedition. Every route leads back to the same room, even after a move.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Sure Pegs](adapt-skills.txt#L307 "auram:nomadic/sure_pegs") | **Hanging Camp** | Finish a tent frame. | Pitch a tent against a cliff on a canvas platform. | Float it on deep water. | Hang it under an overhang and lower a rope ladder. |
| [Mallet Steward](adapt-skills.txt#L311 "auram:nomadic/mallet_steward") | **Camp Porter** | Pitch a tent. | Call a pack animal to carry your packed tent. | Have it pitch the tent at a spot you point to. | Whistle to pack an empty camp and bring it back. |
| [Trail Legs](adapt-skills.txt#L315 "auram:nomadic/trail_legs") | Porch Light | Walk out of a tent. | Look through the tent door before stepping outside. | Choose which side of the tent to exit. | Pull a willing camper in from the doorstep without opening the door. |
| [Braced Joinery](adapt-skills.txt#L319 "auram:nomadic/braced_joinery") | **Pass Through** | Upgrade a room with Crossbeams. | Link an indoor supply hatch to a chest by the door. | Pass fluids through a second hatch. | Connect a power cable through the wall to run a workshop inside. |
| [Careful Excavation](adapt-skills.txt#L323 "auram:nomadic/careful_excavation") | Cellar Lift | Craft a Layer Upgrade. | Ride a trapdoor down to a purchased basement layer. | Call the lift from any purchased floor. | Take a loaded cart or a mount with you. |

### A09 Psychedelicraft · Drugs

Save a brew before it turns to vinegar, then put the cellar's oddest batches to work in the field.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Careful Shearing](adapt-skills.txt#L331 "auram:drugs/careful_shearing") | Agave Lens | Shear Agave. | Press a leaf into a lens that reveals hidden Reality Rift edges. | See which way a rift is moving. | Project its outline on the ground for everyone nearby. |
| [Dry Bench](adapt-skills.txt#L335 "auram:drugs/dry_bench") | **Survey Flight** | Dry Peyote and take flight. | Hold a steady height during Peyote Flight while you lay blocks. | Circle a marked build while you edit it from above. | Trace a flight path and ride it again with both hands free. |
| [Open Vat](adapt-skills.txt#L339 "auram:drugs/open_vat") | **Sour Switch** | Ferment a batch. | Seal a tub at the fermentation stage you pick. | Draw some off and let the rest turn to vinegar. | Divert each stage into a different receiver. |
| [Cellar Keeper](adapt-skills.txt#L343 "auram:drugs/cellar_keeper") | Vintage | Age a barrel. | Tap a sample without interrupting the barrel's aging. | Seal a chosen vintage for the road. | Blend two finished vintages into a drink that alternates their effects. |
| [Heat Control](adapt-skills.txt#L347 "auram:drugs/heat_control") | Second Sight | Distill a batch. | Distill a drink that outlines creatures in smoke. | Bottle the effect as a mist for nearby allies. | Throw the bottle to expose invisible monsters in the mist. |
| [Glass Anchor](adapt-skills.txt#L351 "auram:drugs/glass_anchor") | **Bottled Rift** | Catch a Reality Rift in a jar. | Spend Rift Jar reserve to replay your last 10 seconds as a ghost. | Send the ghost ahead to distract monsters. | Make the ghost solid enough to trip a pressure plate or a tripwire. |

### A10 Terramity · Adventuring

Turn a dash, a song and a fairy into a rescue kit. Give marksmen and Perish Staff users new ways to aim.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Prospector's Edge](adapt-skills.txt#L359 "auram:adventuring/prospectors_edge") | Sniffer's Spoils | Mine Terramity ore. | Give a Sniffer an ore sample to track the nearest exposed vein. | Have it dig up a loose sample and bring it back. | A Super Sniffer can dig down to the first buried vein. |
| [Short Step](adapt-skills.txt#L363 "auram:adventuring/short_step") | **Dash Cancel** | Dash with a Curio. | Dash out of a reload without losing your place. | Dash into a wall to kick off it. | Dodge a hit at the last instant to earn a second dash. |
| [Steady Mark](adapt-skills.txt#L367 "auram:adventuring/steady_mark") | Bank Shot | Shoot a hostile mob. | See the first bounce of a Terramity round before firing. | Bank shots off stone and metal. | Tag a target to steer the ricochet around its shield. |
| [Lasting Encore](adapt-skills.txt#L371 "auram:adventuring/lasting_encore") | **Duet** | Play a support song. | Leave your Ocarina song playing where you cast it. | Move the song with a teammate who picks up the tune. | Overlap two different songs to pulse both effects across the gap. |
| [Fairy Keeper](adapt-skills.txt#L375 "auram:adventuring/fairy_keeper") | Fairy Medic | Heal with a Pink Fairy. | Send a bottled Pink Fairy to heal a friend at range. | Post it beside a wounded ally to catch a lethal hit. | Let it carry that ally back to you when it saves them. |
| [Patient Decay](adapt-skills.txt#L379 "auram:adventuring/patient_decay") | **Fault Line** | Decay bedrock or Black Matter Ore. | Trace which blocks the Perish Staff can decay before you fire. | Bend a cast around a corner along the traced seam. | Spend one charge per block to peel the whole seam in one cast. |

## Magic

### M01 Arcane Archives · Archival

Build an archive you can lend out. A Manifest already finds items. A signed slip should put them in someone's hands.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Resonant Meter](adapt-skills.txt#L391 "auram:archival/resonant_meter") | Crystal Chime | Grow a Radiant cluster. | Tune two crystals so a tap on one rings the other. | Send a different note for each bin that runs dry. | Play the notes back to request a refill at the matching bins. |
| [Splinter Tray](adapt-skills.txt#L396 "auram:archival/splinter_tray") | **Splinter Key** | Shatter quartz into Slivers. | Break a Sliver to open one drawer of a linked Archive. | Give someone a key that can only deposit items. | Cut a loan key for one item that expires on use. |
| [Dust Sieve](adapt-skills.txt#L401 "auram:archival/dust_sieve") | Dust Print | Grind Radiant Dust. | Dust a chest to see what went in or out last. | Follow the trail to the destination chest. | Reverse the last transfer if the goods are still there. |
| [Stacks Runner](adapt-skills.txt#L405 "auram:archival/stacks_runner") | **Requisition Slip** | Deposit at a Brazier. | Save a supply list in the Manifest and pull it at a Brazier. | Fill just the gaps in a half-packed kit. | Sign the slip to let a visitor borrow and return that kit. |
| [Amphora Current](adapt-skills.txt#L410 "auram:archival/amphora_current") | **Bucket Brigade** | Move fluid with an Amphora. | Splash water from a linked Amphora to put out fires. | Catch a spreading spill and send it back to storage. | Join two Amphorae with a stream that carries boats uphill. |

### M02 Ars Magica · Archmage

Fight with your affinities. A dangerous cast builds Burnout you can turn against the next attacker.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Mana Discipline](adapt-skills.txt#L419 "auram:archmage/mana_discipline") | Held Spell | Cast a spell. | Pay for a spell now and release it while your hands are full. | Set it to fire when you land or block. | Hold two spells and pick one to release. The other stays ready. |
| [Cool Casting](adapt-skills.txt#L423 "auram:archmage/cool_casting") | **Burnout Nova** | Reach magic level 10. | Vent half your Burnout in a blast that knocks enemies away. | Aim the blast down to launch yourself. | Pour it into a spell to give the blast your dominant element. |
| [True Aim](adapt-skills.txt#L427 "auram:archmage/true_aim") | Bent Light | Land a projectile spell. | Steer a spell projectile while it flies. | Hold it still in midair until you release it. | Keep three shots circling you and fire them as a volley. |
| [Restorative Weave](adapt-skills.txt#L431 "auram:archmage/restorative_weave") | Life Thread | Heal an injury. | Link your Heal spell to a distant ally before they run into danger. | Keep healing through cover until the thread breaks. | Split each heal between the two most injured allies on the thread. |
| [Aegis Layer](adapt-skills.txt#L435 "auram:archmage/aegis_layer") | **Spell Catcher** | Cast Shield. | Catch a hostile spell on your Shield to block its damage. | Add the captured element to your next hit. | Crack the Shield to release a wave of the captured element. |
| [Elemental Instinct](adapt-skills.txt#L439 "auram:archmage/elemental_instinct") | **Guardian's Lesson** | Defeat a Guardian. | Spend mana to cast a signature attack from a Guardian you defeated. | Infuse the attack with your own affinity. | Combine two learned attacks, such as a blizzard inside a whirlwind. |

### M03 Ars Nouveau · Nouveoua

Write spells that react to the fight. The book still needs the glyphs, mana and spell tier for every cast.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Economy of Form](adapt-skills.txt#L447 "auram:nouveoua/economy_of_form") | **Overdraw** | Cast from a spellbook. | Pay 1 heart per 50 missing mana. Stop at 1 heart. | Set a health floor that Overdraw cannot cross. | Take the cost out of a prepared Source jar before spending hearts. |
| [Living Margin](adapt-skills.txt#L451 "auram:nouveoua/living_margin") | **Living Margins** | Memorize a glyph. | Write a second spell that fires when the first misses. | Add a separate spell for a hit. | Let the follow-up pick a different target, such as a hurt ally. |
| [First Light](adapt-skills.txt#L455 "auram:nouveoua/first_light") | Pocket Sunrise | Complete Sunrise. | Carry sunlight from a Sunrise ritual as a floating lamp. | Open the book to burn sun-sensitive mobs in a cone. | Hang the sun over a field to light it and wake daylight sensors. |
| [Quickened Ring](adapt-skills.txt#L459 "auram:nouveoua/quickened_ring") | Pedestal Chorus | Finish an Apparatus recipe. | Set out an Apparatus recipe from the book in one cast. | Have a familiar fetch the missing ingredients from a chest. | Give it a list of recipes to run as Source becomes available. |
| [Keen Stroke](adapt-skills.txt#L463 "auram:nouveoua/keen_stroke") | **Familiar Relay** | Hit a hostile mob with a spell. | Cast a spell from your familiar's position. | Send the familiar to a spot and aim through its eyes. | Trade places with it as the spell lands. |

### M04 Astral Sorcery · Astrosorcerer

Plan the night before hauling crystals up a mountain. Keep the telescope useful by showing only constellations you know.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Sky Surveyor](adapt-skills.txt#L472 "auram:astrosorcerer/sky_surveyor") | **Sky Surveyor** *Rework* | Reach Illumination. | See the exact altar blocks that are missing or block the sky. | Trace a weak beam back to its first bad link. | Turn a marked lens from the altar and watch the beam move. |
| [Night Reader](adapt-skills.txt#L478 "auram:astrosorcerer/night_reader") | **Star Calendar** *Rework* | Trace a constellation. | See tonight's known constellations and when each returns. | Pin a ritual to get a reminder on the right night. | Save one alignment in a crystal for a single ritual on a cloudy night. |
| [Precision Infusion](adapt-skills.txt#L485 "auram:astrosorcerer/precision_infusion") | Moonwell | Finish an infusion. | Drain a stalled Infuser back into its chalices. | Mark a reserve of liquid starlight for the next craft. | Let a moonrise refill the Infuser from that reserve and start it. |
| [Facet Keeper](adapt-skills.txt#L489 "auram:astrosorcerer/facet_keeper") | Prism Cut | Obtain a Rock Crystal. | Cut a crystal tool to catch a beam and point it by hand. | Split the beam between two receivers. | Set the tool in a stand to track a moving receiver. |
| [Gateway Stride](adapt-skills.txt#L494 "auram:astrosorcerer/gateway_stride") | **Star Ferry** | Travel by Gateway. | Look through a known Gateway before you travel. | Guide your mount through with you. | Hold the passage for your party as long as both gates stay lit. |
| [Astral Momentum](adapt-skills.txt#L499 "auram:astrosorcerer/astral_momentum") | Second Sky | Attune to a constellation. | Save 30 seconds of your constellation's power for daylight. | Recharge it under a clear night sky without visiting the altar. | Lend that echo to a friend while you keep your own attunement. |

### M05 Bewitchment · Wicked

Make bargains with consequences. Choose a future, move a curse or get a familiar to spy on the result.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Bark Reader](adapt-skills.txt#L509 "auram:wicked/bark_reader") | Witness Tree | Strip bark with an Athame. | Ask a stripped tree which creature last passed it. | See the last few seconds through the tree's eyes. | Pass the view to your familiar and follow the trail on foot. |
| [Bottle Keeper](adapt-skills.txt#L513 "auram:wicked/bottle_keeper") | **Bitter Bottle** | Bottle a cauldron brew. | Bottle a harmful effect from yourself in a Witch Cauldron. | Draw it from a willing companion instead. | Break the bottle to inflict the effect on a monster. |
| [Circle Economy](adapt-skills.txt#L517 "auram:wicked/circle_economy") | Circle of Appeal | Complete a glyph rite. | Pause a rite before payment and see who it will affect. | Strike a willing guest off the target list. | Name a willing stand-in to take the rite in your place. |
| [Sigil Engraving](adapt-skills.txt#L521 "auram:wicked/sigil_engraving") | Walking Sigil | Apply a sigil. | Wear a finite sigil on a shield and trigger it on a block. | Plant the shield to guard a doorway. | Call the sigil back with its unused charges. |
| [Quick Omen](adapt-skills.txt#L525 "auram:wicked/quick_omen") | **Forked Fortune** | Receive a fortune. | See a fortune before you accept it. Refusal spends the reading. | Pick one of two futures at the same reading. | Give that future to a willing friend instead. |
| [Long Incense](adapt-skills.txt#L529 "auram:wicked/long_incense") | Dream Watch | Wake with an incense effect. | Burn incense to let your familiar guard you while you sleep. | Watch the room through its eyes. | Wake on a threat and send the familiar after the intruder. |
| [Lasting Pact](adapt-skills.txt#L533 "auram:wicked/lasting_pact") | **Fine Print** | Sign a demon contract. | Trade a day of your contract for an immediate second use. | Suspend the bargain and its benefits until the next sunset. | Buy out the remaining term with a final offering to the demon. |

### M06 Blood Magic · Demonic

Put a price on survival. The Soul Network can pay for a rescue or keep a sigil ready while you fight.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Crimson Yield](adapt-skills.txt#L541 "auram:demonic/crimson_yield") | **Blood Debt** | Feed the altar with your knife. | Spend 25,000 LP to survive a lethal hit with 1 heart. | Reserve that LP so other sigils cannot spend it. | Name an ally who can use the same rescue in your place. |
| [Swift Brewing](adapt-skills.txt#L546 "auram:demonic/swift_brewing") | Blood Type | Brew with a bound orb. | Link a flask to your orb and drink it through the link. | Set it to fire when you bleed or catch fire. | Send a dose straight to a willing ally bound to the orb. |
| [Sigil Frugality](adapt-skills.txt#L551 "auram:demonic/sigil_frugality") | Reflex Array | Complete an Alchemy Array. | Bind one sigil to fire when your shield breaks. | Add a different sigil for a fall or a dive. | Lay the trigger on the ground for the next ally who steps on it. |
| [Sentient Edge](adapt-skills.txt#L555 "auram:demonic/sentient_edge") | **Will Hunt** | Kill with a Sentient Sword. | Mark a monster with your Sentient Sword for sacrifice. | Spend Will to pull it toward your altar. | Finish the marked prey at range when it enters the altar's reach. |
| [Living Study](adapt-skills.txt#L559 "auram:demonic/living_study") | **Muscle Memory** | Train Living Armour. | Save your Living Armour training as a fighting stance. | Swap two trained stances at a Blood Altar. | Switch stances in a fight by spending LP. |
| [Realm Ward](adapt-skills.txt#L563 "auram:demonic/realm_ward") | Demon Seal | Kill a demon in the Demon Realm. | Seal a cleared Demon Realm doorway against reinforcements. | Trigger the seal to trap a pursuing pack between two doors. | Take one seal home to bar a gate against invading monsters. |

### M07 Botania · Elven

Make mana go where the garden needs it. Keep the garden relevant when you head into the forest or fight Gaia.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Petal Keeper](adapt-skills.txt#L572 "auram:elven/petal_keeper") | **Garden Choir** | Use the Petal Apothecary. | Ask a flower why it stopped working. | See which flowers compete for the same food or space. | Give them turns, so one flower cannot starve the rest. |
| [Mana Steward](adapt-skills.txt#L577 "auram:elven/mana_steward") | **Mana Steward** *Rework* | Obtain a Runic Altar. | Read a pool's exact mana and see which bursts reach it. | Trace wasted bursts to the block that stopped them. | Bend a stream around the blockage with the Wand of the Forest. |
| [Runescribe](adapt-skills.txt#L583 "auram:elven/runescribe") | Rune Circle | Craft a rune. | Draw a rune in petals to tell a spreader where to fire. | Switch destinations when the first pool fills. | Split one burst across a ring of pools according to need. |
| [Living Armorer](adapt-skills.txt#L589 "auram:elven/living_armorer") | Petal Guard | Obtain Terrasteel. | Spend armor mana to grow a thorn wall where you block. | Root attackers that strike it. | Release the thorns as a volley when you drop your guard. |
| [Canopy Step](adapt-skills.txt#L593 "auram:elven/canopy_step") | **Bifrost Runner** | Open the Alfheim portal. | Spend mana to run across a rainbow bridge in midair. | Bank into a turn or climb by looking up. | Leave the bridge behind for your companions to cross. |
| [Gaia Resolve](adapt-skills.txt#L598 "auram:elven/gaia_resolve") | Mirror Garden | Defeat Gaia. | Plant a decoy that draws the next volley of Gaia missiles. | Step through the flower to dodge the volley. | Bloom a ring of decoys that can also draw ordinary monsters. |

### M08 Embers Rekindled · Pyrosmith

Read what the ash tells you. In a fight, use Ember to turn the same ash into cover.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Golem Ward](adapt-skills.txt#L606 "auram:pyrosmith/golem_ward") | Cinder Catch | Defeat an Ancient Golem. | Catch a golem fireball in an Ember-powered tool. | Feed the captured heat into a nearby machine. | Throw it back as a rolling ball of fire. |
| [Clockwork Economy](adapt-skills.txt#L610 "auram:pyrosmith/clockwork_economy") | **Clockwork Claw** | Use a Clockwork tool. | Spend Ember to pull a loose item into your Clockwork tool. | Hook a high ledge and pull yourself up. | Winch a block of cargo onto the ledge behind you. |
| [Cinder Economy](adapt-skills.txt#L614 "auram:pyrosmith/cinder_economy") | **Ash Memory** | Test a Tablet recipe. | Record ash counts and Slate clues after a Tablet attempt. | Cross out combinations your failed tests ruled out. | Fill the pedestals when your notes leave just one solution. |
| [Tyrfing Edge](adapt-skills.txt#L618 "auram:pyrosmith/tyrfing_edge") | Armor Tax | Kill with Tyrfing. | Strike an armored mob with Tyrfing to loosen a plate. | Hit the same spot to break its guard for everyone. | Turn the loose plate into a shield for your next lunge. |
| [Ashen Insulation](adapt-skills.txt#L622 "auram:pyrosmith/ashen_insulation") | **Smoke Screen** | Collect a transmutation result. | Spend Ember to vanish from monsters in a cloud of ash for 3 seconds. | See movement in your cloud and cover nearby allies. | Ignite the cloud with the Cinder Staff as you leave. |

### M09 Forbidden & Arcanus · Arcane

Give the forge a job outside the workshop. Carry a soul as a lantern, a guardian or a way to get a friend home.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Soulkeeper](adapt-skills.txt#L631 "auram:arcane/soulkeeper") | **Soul Lantern** | Extract a Soul. | Light a lantern with an extracted soul to reveal invisible monsters. | Hang it to keep them visible for everyone. | Release the soul to chase and bind a fleeing monster. |
| [Sanguine Collection](adapt-skills.txt#L635 "auram:arcane/sanguine_collection") | Blood Double | Fill a Test Tube. | Use a filled Test Tube to grow a decoy of the donor. | Send it running in a chosen direction. | Make the double take one hit meant for the donor. |
| [Clibano Keeper](adapt-skills.txt#L639 "auram:arcane/clibano_keeper") | Forged in Smoke | Smelt in the Clibano. | Throw bottled Clibano exhaust to drive monsters out of a room. | Shape the smoke into a wall that pushes the pack where you aim. | Draw the cloud back into the Clibano with loose items caught in it. |
| [Obelisk Attunement](adapt-skills.txt#L643 "auram:arcane/obelisk_attunement") | Crystal Beacon | Power a forge by Obelisk. | Call a beam from an Obelisk to light the block you aim at. | Bend it through a placed crystal to light a cave. | Focus both beams on a monster to hold it still. |
| [Ritual Reclamation](adapt-skills.txt#L647 "auram:arcane/ritual_reclamation") | **Forge Echo** | Finish a forge ritual. | Save a successful ritual as a pattern on the Hephaestus Forge. | Project missing items over their pedestals. | Pull a matching set from nearby racks and offer it in one gesture. |
| [Aerial Reservoir](adapt-skills.txt#L651 "auram:arcane/aerial_reservoir") | **Borrowed Wings** | Fly with the Orb. | Spend Orb flight time to catch a falling friend or pet. | Carry the passenger while you fly. | Give them 20 seconds of your flight time to fly on their own. |

### M10 Hexerei · Wicken

Work from a broom. Lay a trail the party can follow, sweep smoke aside or deliver a brew over a wall.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Stirring Rhythm](adapt-skills.txt#L659 "auram:wicken/stirring_rhythm") | **Cloud in a Bottle** | Mix a cauldron batch. | Bottle steam from a brew and throw it to spread its effect. | Trail the mist behind a flying broom. | Have the cloud follow a marked creature for 10 seconds. |
| [Airing Rack](adapt-skills.txt#L663 "auram:wicken/airing_rack") | Herb Kite | Dry an ingredient. | Fly dried herbs over a patch to draw out matching wild plants. | A crow gathers the ripe plants you point out. | Send the crow home to hang the harvest on free racks. |
| [Steady Pestle](adapt-skills.txt#L667 "auram:wicken/steady_pestle") | Witch's Chalk | Grind a mixture. | Grind herbs into powder that sticks to invisible creatures. | Dust a path to reveal fresh tracks. | Scatter the powder from your broom to expose a whole patrol. |
| [Candlecraft](adapt-skills.txt#L671 "auram:wicken/candlecraft") | Window Candles | Dip a candle. | Pair dipped candles so lighting one lights the other. | Blow one out to hear the room around its twin. | Look through the flame until either candle goes out. |
| [Brushkeeper](adapt-skills.txt#L675 "auram:wicken/brushkeeper") | **Broom Rescue** | Fly a broom. | Whistle for your broom to catch you in midair. | Swoop down and pick up a falling friend. | Send the broom to fetch a stranded companion on its own. |
| [Slow-Burning Sage](adapt-skills.txt#L679 "auram:wicken/slow_burning_sage") | **Sagewind** | Light a Sage Burning Plate. | Carry a burning sage ward that stops nearby monster spawns. | Sweep smoke out of its circle with a broom. | Leave the broom circling camp to turn incoming arrows aside. |

### M11 Malum · Malyk

A spirit can power an altar or fight at your side. Decide which to spend before the scythe comes back.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Scythecraft](adapt-skills.txt#L687 "auram:malyk/scythecraft") | **Reaper's Hook** | Kill with a scythe. | Throw your scythe to sweep loose spirits back to you. | Hook a monster and drag it along on the return. | Spend a spirit to send the blade through a second pack. |
| [Infusion Rhythm](adapt-skills.txt#L691 "auram:malyk/infusion_rhythm") | Soul Chorus | Complete a Spirit Altar recipe. | Call the spirits a recipe needs out of your Spirit Pouch. | Let the altar catch matching spirits from your next hunt. | Bind the finished item to the hunter and send it back along the link. |
| [Steady Focus](adapt-skills.txt#L695 "auram:malyk/steady_focus") | Borrowed Impetus | Focus an impetus. | Use a focused impetus to cast back the last spell that struck you. | Store the spell in a staff for later. | Set the impetus in a trap that answers the next hostile cast. |
| [Wardweaver](adapt-skills.txt#L699 "auram:malyk/wardweaver") | **Ward Break** | Block a hit with Soul Ward. | A broken Soul Ward blows nearby attackers back. | Catch their projectiles in the broken ward. | Rebuild the ward to launch the volley back at them. |
| [Careful Etching](adapt-skills.txt#L703 "auram:malyk/careful_etching") | **Palimpsest** | Etch a rune. | Etch a second rune on the back of a rune and flip between them. | Flip on a Soul Ward break. | Link several runes to flip together when the ward returns. |
| [Void Temper](adapt-skills.txt#L708 "auram:malyk/void_temper") | Well of Tears | Use a Weeping Well. | Pour a Weeping Well offering to open a pool that swallows spells. | Drink the pool to refill Soul Ward. | Turn the pool inside out to rain the captured magic on enemies. |

### M12 Nature's Aura · Naturist

See a grove losing Aura before the trees suffer. Move the surplus to a damaged patch or spend it on a greenhouse.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Deft Grafting](adapt-skills.txt#L716 "auram:naturist/deft_grafting") | Golden Trail | Harvest mature Golden Leaves. | Graft a golden leaf that points toward richer Aura. | Follow a line of leaves back to the nearest drained patch. | Grow a living border where the two patches meet. |
| [Ritual Rhythm](adapt-skills.txt#L720 "auram:naturist/ritual_rhythm") | **Second Spring** | Complete the Forest ritual. | Spend Aura to restore dead grass and bare ground after a fight. | Regrow native trees on the scar. | Mark a sanctuary that heals new scars using only surplus Aura. |
| [Measured Infusion](adapt-skills.txt#L724 "auram:naturist/measured_infusion") | **Aura Atlas** | Craft at a Natural Altar. | Map the Aura around Natural Altars you've visited. | See where levels are falling and which active device draws most. | Set a floor that pauses nearby drains before the grove runs dry. |
| [Cache Conduit](adapt-skills.txt#L728 "auram:naturist/cache_conduit") | Rainy Day Fund | Charge a portable Aura container. | Pour stored Aura into a depleted patch by hand. | Plant a cache to release its charge when the patch runs low. | Link caches so a healthy grove can support a struggling one. |
| [Tender Birthing](adapt-skills.txt#L732 "auram:naturist/tender_birthing") | Home Range | Use the Altar of Birthing. | Give a newborn animal a pasture it will return to at dusk. | Call the herd to shelter when a storm starts. | Move the pasture by leading a single animal to its new home. |
| [Green Current](adapt-skills.txt#L736 "auram:naturist/green_current") | **Greenhouse Pact** | Generate FE with Aura. | Set an Aura Forge to run only on surplus Aura. | Send that surplus to a mana pool instead of the power grid. | Let a low pool and a low battery take turns drawing the surplus. |

### M13 Occultism · Occult

Give spirits orders they can finish together. Let the player draw a pentacle once, then spend the right chalk to lay it again.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Ember Reader](adapt-skills.txt#L744 "auram:occult/ember_reader") | Spirit Fire Trail | Convert an item in Spirit Fire. | Light a path of cold flames that only you and your spirits see. | Call a stranded spirit along the trail. | Turn the path into a delivery route between two inventories. |
| [Chalk Keeper](adapt-skills.txt#L748 "auram:occult/chalk_keeper") | **Chalk Stamp** | Draw a pentacle mark. | Sweep your chalk across a projected pentacle to fill matching marks. | Draw all colors from your satchel in one pass. | Swap between two saved circles on the same floor using fresh chalk. |
| [Well-Timed Rites](adapt-skills.txt#L752 "auram:occult/well_timed_rites") | Ritual Bailiff | Complete a ritual. | Name a bound spirit to keep loose items out of a ritual. | Have it fetch missing offerings before you begin. | Let it sound a bell and contain a hostile summon in the circle. |
| [Crusher Rapport](adapt-skills.txt#L756 "auram:occult/crusher_rapport") | **Crusher's Lunch** | Have a crusher process ore. | Hand a crusher a list of ores to take straight from your pack. | Have it return the dust to a marked furnace. | Chain the job through another spirit that hauls the ingots home. |
| [Lamp Steward](adapt-skills.txt#L760 "auram:occult/lamp_steward") | Night Shift | Mine with a spirit lamp. | Let a miner park a lamp before it wears out. | Assign a second lamp to take over when the first rests. | Pick the next miner by which resources your workshop lacks. |
| [Spirit Tender](adapt-skills.txt#L764 "auram:occult/spirit_tender") | **Relief Shift** | Heal a spirit. | Call an injured worker home to a stocked healing post. | Send a free spirit of the same trade to finish the job. | Let workers trade routes and rest as a crew until everyone heals. |

### M14 Roots Classic · Druid

Turn a forest into paths, casting points and shelter. Spend Terra to grow what the terrain lacks.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Steady Peeling](adapt-skills.txt#L772 "auram:druid/steady_peeling") | **Grove Walk** | Cut bark. | Slip through leaves with a piece of matching bark. | Hide from monsters while you stand in the canopy. | Open a leafy passage behind you for the party. |
| [Staffwright](adapt-skills.txt#L776 "auram:druid/staffwright") | Hollow Staff | Imbue a wooden staff. | Plant a staff in a tree and cast from the trunk. | Aim a cast from a branch you can see. | Pick which of your planted trees fires the next spell. |
| [Terra Thrift](adapt-skills.txt#L780 "auram:druid/terra_thrift") | **Rootbound** | Cast with Terra. | Grow a climbable root up a cliff with Terra. | Stretch the root across a ravine. | Coil it into a hollow shelter with a door on each side. |
| [Steady Circle](adapt-skills.txt#L784 "auram:druid/steady_circle") | Ring of Seasons | Complete an Altar ritual. | Hold a finished ritual in the Altar until you ring a bell. | Tell it to wait for rain or nightfall. | Pass its effect to a second prepared circle when you light the braziers. |
| [Herbal Care](adapt-skills.txt#L788 "auram:druid/herbal_care") | **Willow Bandage** | Treat an injury with a poultice. | Throw a Healing Poultice to treat a friend or wounded pet. | Stick one to a shield to treat its bearer on the next injury. | Hang a bundle in a tree to tend injured travelers below. |
| [Long Incense](adapt-skills.txt#L792 "auram:druid/long_incense") | Walking Grove | Complete a tier II ritual. | Carry a lit ritual brazier to repel hostile vines and thorns. | Raise a briar hedge when you put it down. | Move the hedge with the smoke to herd monsters away from camp. |

### M15 Thaumcraft · Thaumaturge

Keep Thaumic Sense. Give the other instruments a next step when they tell you something has gone wrong.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Thaumic Sense](adapt-skills.txt#L800 "auram:thaumaturge/thaumic_sense") | **Thaumic Sense** *Keep* | Find a vis crystal. | See what Goggles of Revealing show without wearing them. | See Flux on both maps. Scan new finds and 60% of the backlog each minute. | N/A |
| [Deep Fortitude](adapt-skills.txt#L808 "auram:thaumaturge/deep_fortitude") | Warp Vessel *Rework* | Experience Warp. | Catch temporary Warp in a warded jar before it reaches you. | Draw on the jar to ward off your next Warp event. | Break it to send a wave of panic through nearby monsters. |
| [Steady Hand](adapt-skills.txt#L815 "auram:thaumaturge/steady_hand") | Matrix Brake | Complete an infusion. | See which pedestals threaten an infusion's stability. | Spend vis to pause the infusion while you fix the layout. | Anchor a spare ingredient to replace one the Matrix knocks loose. |
| [Essentia Accountant](adapt-skills.txt#L820 "auram:thaumaturge/essentia_accountant") | Essentia Accountant *Rework* | Research Warded Jars and Labels. | Pin an aspect to count it across nearby labeled jars. | Pin an infusion to highlight every shortfall at once. | Order a golem to bring the missing jars from storage. |
| [Primal Conservation](adapt-skills.txt#L825 "auram:thaumaturge/primal_conservation") | **Flux Siphon** | Build a Recharge Pedestal. | Spend wand vis to pull local Flux into a sealed vessel. | Place the vessel on a Recharge Pedestal to draw from nearby chunks. | Fire the captured Flux as a bolt that weakens a monster's magic. |
| [Golem Foreman](adapt-skills.txt#L832 "auram:thaumaturge/golem_foreman") | **Golem Foreman** *Rework* | Finish Golem Logistics. | Ring the bell to see where a golem got stuck and why. | Show it a detour and watch it try again. | Teach the detour to every golem on that route. |
| [Rift Cartographer](adapt-skills.txt#L837 "auram:thaumaturge/rift_cartographer") | Rift Cartographer *Rework* | Return from the Outer Lands. | Follow a bearing back to a flux rift you scanned. | See whether each surveyed rift grew or shrank since your last visit. | Set a ward that rings and marks the rift when it starts to grow. |

### M16 Theurgy · Theurgy

Dowsing finds the material. The lab decides what it can become. Mercury Flux pays for reformation and has nothing to do with Thaumcraft pollution.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Steady Dowsing](adapt-skills.txt#L848 "auram:theurgy/steady_dowsing") | **Assay Map** | Survey with a Divination Rod. | Pin a Divination Rod survey and its ore count to your map. | Compare scans to sketch the vein between them. | Stake the vein and mark where to dig the shortest shaft. |
| [Banked Embers](adapt-skills.txt#L852 "auram:theurgy/banked_embers") | Fire Carrier | Fuel a Brazier. | Lift a Brazier's remaining burn time into a portable coal. | Set it under a field apparatus to finish a recipe on the road. | Divide its heat among several apparatuses at a campsite. |
| [Solvent Steward](adapt-skills.txt#L856 "auram:theurgy/solvent_steward") | Field Separation | Liquefy a material. | Pack a cauldron charge to turn raw ore into sulfur at the vein. | Bottle each kind of sulfur separately as you mine. | Send filled bottles back through a linked lab receiver. |
| [Measured Vats](adapt-skills.txt#L860 "auram:theurgy/measured_vats") | **Mother Culture** | Ferment or digest a batch. | Use the last Vat batch as a starter to repeat the recipe. | Feed the next batch into a sealed Vat without opening it. | Pass the product straight into a second Vat for digestion. |
| [Flux Economy](adapt-skills.txt#L864 "auram:theurgy/flux_economy") | **Prospector's Bargain** | Reform sulfur. | See which sulfur swaps your Reformation Array can afford. | Order one exchange at the vein using supplies from the array. | Mark a whole seam for the same exchange and see the total cost first. |
| [Patient Recombination](adapt-skills.txt#L868 "auram:theurgy/patient_recombination") | Sample Cabinet | Finish an Incubator recipe. | Keep one sample aside when an Incubator fills a supply order. | Use the sample to request its salt, sulfur and mercury. | Feed the Incubator a build list to grow each missing material in turn. |

### M17 Witchery · Witchery

Keep daylight dangerous for vampires and give wolves a reason to hunt in a pack. Let human witches prepare a brew for either fight.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Hedge Harvester](adapt-skills.txt#L877 "auram:witchery/hedge_harvester") | Witch's Hedge | Harvest with a Boline. | Plant a Boline cutting to grow a gate only you can pass. | Teach the hedge to admit your coven and pets. | Command it to close around a pursuing monster. |
| [Kettle Craft](adapt-skills.txt#L881 "auram:witchery/kettle_craft") | Coven Supper | Bottle a Kettle recipe. | Serve a Kettle brew by the bowl, one dose per guest. | Let a coven member claim their dose through a paired Mirror. | Toast together to share the brew with every guest at the table. |
| [Measured Cauldron](adapt-skills.txt#L885 "auram:witchery/measured_cauldron") | **Bottle Trap** | Make a custom brew. | Seal a custom brew under a floor tile to splash an intruder. | Choose a trigger, such as a sprint or a drawn bow. | Join the tiles into a circle that floods with the brew when crossed. |
| [Reservoir Hand](adapt-skills.txt#L889 "auram:witchery/reservoir_hand") | Mirror Reserve | Use an infusion power. | Bank an infusion charge in a working Witchery Mirror. | Spend the charge to cast from the other side. | Leave a charged reflection to repeat your last power on command. |
| [Thrifty Night](adapt-skills.txt#L893 "auram:witchery/thrifty_night") | **Heartbeat** | Reach vampire rank 4. | Hear nearby prey and tell which creature is wounded. | Spend blood to see heartbeats through a thin wall. | Turn to mist and follow a heartbeat through a narrow gap. |
| [Moonkeeper](adapt-skills.txt#L897 "auram:witchery/moonkeeper") | **Moon Hunt** | Shift with a Moon Charm. | Change form to follow the scent of the last creature you wounded. | Pounce along the trail to cut off fleeing prey. | Call nearby wolves and willing packmates into the chase. |

## Technology

### T01 Applied Energistics 2 · Networking

Give the ME network a job site. Auram already allows infinite channels, so help the player find parts, recover stalled jobs and supply a build.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Charge Control](adapt-skills.txt#L909 "auram:networking/charge_control") | **Impact Survey** | Charge a compass. | Use a Meteorite Compass to mark a bearing on the map. | Combine two bearings to narrow the search area. | Mark a looted crater and skip it on future searches. |
| [Inscriber Efficiency](adapt-skills.txt#L913 "auram:networking/inscriber_efficiency") | Print Run | Run an Inscriber. | Feed an Inscriber a processor order and see the missing prints. | Send each print to the right press on the grid. | Return completed sets to the first free assembly line. |
| [Bus Scheduling](adapt-skills.txt#L917 "auram:networking/bus_scheduling") | Priority Freight | Move stock with an ME Bus. | Reserve a stack on the ME grid for a marked export bus. | Let urgent jobs borrow it and queue a replacement. | Reserve mana or Source for a ritual through the matching ME cells. |
| [Cell Migration](adapt-skills.txt#L921 "auram:networking/cell_migration") | Cold Storage | Transfer a cell at an IO Port. | Preview exactly which items will not fit before you empty a cell. | Move only the types you pick between cells. | Empty a whole drive into spares without stopping the grid. |
| [Assembler Tuning](adapt-skills.txt#L925 "auram:networking/assembler_tuning") | **Craft Rescue** | Autocraft a part. | Trace a stuck ME craft to the missing input or blocked machine. | Supply the missing part straight from your inventory. | Send unfinished work to another provider with the same pattern. |
| [Signal Reach](adapt-skills.txt#L929 "auram:networking/signal_reach") | **Work Order** | Open a linked Wireless Terminal. | Point your Wireless Terminal at a build to order its missing parts. | Have the grid deliver them to a marked work chest. | Let a Schematicannon or an altar request its next batch as it works. |

### T02 Create · Creationist

Use rotation as a tool, then take the workshop on the road. A construction train should be able to lay the track it needs next.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Millstone Clock](adapt-skills.txt#L937 "auram:creationist/millstone_clock") | **Kickstart** | Run a Millstone. | Wind a crank to store enough rotation to start a stalled shaft. | Discharge it backward to clear a jam. | Couple two shafts for a timed handoff without stopping either line. |
| [Mixer Dwell](adapt-skills.txt#L941 "auram:creationist/mixer_dwell") | Test Kitchen | Mix a Basin recipe. | See which recipe a Basin will make before you lower the Mixer. | Lock the Basin to that recipe and send wrong items back. | Teach a line of Basins to take turns making a multi-step recipe. |
| [Spout Metering](adapt-skills.txt#L946 "auram:creationist/spout_metering") | Spray Bar | Fill an item at a Spout. | Swing a Spout by hand to coat a row of items in one pass. | Spray water across a moving contraption to fight a fire. | Mount the bar on a train to water crops beside the track. |
| [Dispatch Clock](adapt-skills.txt#L950 "auram:creationist/dispatch_clock") | Return Address | Pack a parcel. | Turn an empty package into a prepaid return parcel. | Pack a broken tool with a request for a replacement. | Return the repaired original to the sender's next station. |
| [Air Metering](adapt-skills.txt#L954 "auram:creationist/air_metering") | **Backtank Brake** | Use Backtank air. | Vent your Backtank to stop a fall or a runaway glide. | Aim the jet to match a moving contraption and grab on. | Kick away from it and carry its speed into your next jump. |
| [Rail Stoker](adapt-skills.txt#L958 "auram:creationist/rail_stoker") | Flag Stop | Run a fueled train. | Signal an approaching train to stop for you at a station. | Call an idle train to your platform. | Send a fueled rescue train to the last reachable stop before a break. |
| [Printer Cadence](adapt-skills.txt#L962 "auram:creationist/printer_cadence") | **Railhead** | Build with a Schematicannon. | Build a schematic straight from a docked freight car. | Call the train back for missing blocks as the Schematicannon runs. | Lay the next stretch of track from the lead car as the train advances. |

### T03 Draconic Evolution · Draconic

Turn stored OP into a weapon or a rescue. Position matters more than the size of the battery.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Fusion Timing](adapt-skills.txt#L970 "auram:draconic/fusion_timing") | Fusion Memory | Finish a fusion. | Record an injector layout and relight the slots for your next craft. | Route each ingredient to an injector of the right tier. | Switch the core between saved jobs as each fusion ends. |
| [Efficient Link](adapt-skills.txt#L974 "auram:draconic/efficient_link") | Lifeline | Charge gear over a link. | Beam OP from a linked tool into a stranded machine. | Keep the beam on a moving ally to charge their gear. | Set up a temporary charging field around your landing site. |
| [Efficient Release](adapt-skills.txt#L979 "auram:draconic/efficient_release") | **Dragon's Eye** | Fire a modular bow. | Hang an arrow in the air to strike the next monster that passes. | Mark a target to fire at it from the arrow's position. | Set a line of arrows to fire together as a monster crosses it. |
| [Shield Recovery](adapt-skills.txt#L983 "auram:draconic/shield_recovery") | **Impact Battery** | Recover after a shield hit. | Store a shielded hit and spend OP to blast it back. | Feed the impact into a modular bow shot instead. | Plant a dome that spends the charge blocking shots for everyone inside. |
| [Pearl Reserve](adapt-skills.txt#L988 "auram:draconic/pearl_reserve") | **Return Rift** | Blink with an Advanced Dislocator. | Leave a return rift for 5 seconds after a Dislocator blink. | Reach through to fetch the item you left behind. | Spend another pearl to hold it open for a companion. |

### T04 Ender IO · Enderneering

Work inside a packed conduit bundle without tearing it out. Outside, use the Weather Obelisk to put rain where you need it.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Furnace Draft](adapt-skills.txt#L996 "auram:enderneering/furnace_draft") | Black Start | Run a Stirling Generator. | Use a Stirling Generator to wake one branch of a dead conduit grid. | Keep a startup charge aside for that branch. | Restart the remaining branches one at a time as power returns. |
| [Crucible Control](adapt-skills.txt#L1001 "auram:enderneering/crucible_control") | Alloy Lock | Smelt an alloy. | Hold an alloy to see which input is ruining the mix. | Return stray metals through the conduit they came from. | Split a mixed delivery between smelters by the alloys they need. |
| [Balanced Rotor](adapt-skills.txt#L1005 "auram:enderneering/balanced_rotor") | **Conduit Lens** | Process ore in a SAG Mill. | Pick a SAG Mill output and light its path through a bundle. | See the first filter, color or full chest that stops it. | Edit that connection through the lens without removing the facade. |
| [Culture Clock](adapt-skills.txt#L1009 "auram:enderneering/culture_clock") | Field Distillery | Ferment in a VAT. | Tap a VAT batch into a portable fuel can. | Pour compatible fuel straight into a stalled generator or engine. | Leave the can as a reserve that opens when the main tank runs dry. |
| [Soul Impedance](adapt-skills.txt#L1013 "auram:enderneering/soul_impedance") | **Long Shot** | Use the Soul Binder. | Throw a Soul Vial to catch a creature at range. | Recall the filled vial to your hand. | Throw it again to release the captive exactly where it lands. |
| [Storm Timing](adapt-skills.txt#L1017 "auram:enderneering/storm_timing") | **Obelisk Front** | Change the weather by Obelisk. | Make the Weather Obelisk change just the weather over your base. | Pin a local shower over a farm or clear the sky above an altar. | Steer the front toward a marked wind farm for 5 minutes. |

### T05 Extreme Reactors · Extremism

Run a reactor during a blackout. A good operator can shut down a hot core, keep coolant moving and restart the grid in order.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Metered Fission](adapt-skills.txt#L1026 "auram:extremism/metered_fission") | **Control Room** | Generate reactor power. | Read fuel, waste and rising heat through the casing. | Set a heat alarm you can hear away from the reactor. | Shut the reactor down from the alarm and confirm the rods moved. |
| [Generator Winding](adapt-skills.txt#L1030 "auram:extremism/generator_winding") | **Island Grid** | Power a Reinforced Reactor. | Mark a critical feed to keep powered during a brownout. | Shed nonessential loads before the coolant pumps stall. | Restore the grid in the order you choose as power returns. |
| [Induction Trim](adapt-skills.txt#L1034 "auram:extremism/induction_trim") | **Freewheel** | Run a steam turbine. | Coast a turbine through a steam outage and see how long it has. | Draw on its spin for one emergency power burst. | Divert incoming steam between turbines to steady the grid. |
| [Recovery Circuit](adapt-skills.txt#L1038 "auram:extremism/recovery_circuit") | Closed Fuel Cycle | Reprocess Cyanite. | Follow a batch of Cyanite to its reprocessor. | Divert overflow into a marked waste store before a port backs up. | Send reclaimed fuel to the reactor that needs it most. |
| [Mixer Calibration](adapt-skills.txt#L1042 "auram:extremism/mixer_calibration") | Coolant Reserve | Mix a Fluidizer batch. | Lock away one Fluidizer batch for an emergency. | Open the reserve when a linked coolant tank runs low. | Isolate a leaking branch and feed the intact line first. |

### T06 Immersive Engineering · Engineer

Survey deposits with actual core samples, rig wires across ravines and put a storm to work.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Line Surveyor](adapt-skills.txt#L1050 "auram:engineer/line_surveyor") | **Line Crew** *Rework* | String a wire. | Preview sag, obstructions and the longest span your coil can reach. | Run a wire through several marked relays in one pull. | Hang a cargo trolley that takes crates across the span. |
| [Coking Practice](adapt-skills.txt#L1054 "auram:engineer/coking_practice") | Creosote Trail | Produce Coal Coke. | Brush creosote on a post to light a long-burning signal fire. | Lay a fuse between posts and light it from either end. | Set the fires to chase along the route to a shelter in bad weather. |
| [Glasshouse Timing](adapt-skills.txt#L1058 "auram:engineer/glasshouse_timing") | Seed Library | Harvest a Cloche crop. | Save a Cloche's seed and soil as a planting pair. | Swap the pair with one from a supply chest after harvest. | Change crops when the pantry runs low on a chosen ingredient. |
| [Survey Drill Economy](adapt-skills.txt#L1062 "auram:engineer/survey_drill_economy") | **Core Survey** | Take a Core Sample. | Pin each Core Sample and its deposit on your map. | Sketch likely deposit edges between samples. | Place a ghost Excavator and see how much of the deposit it can reach. |
| [Charge Controller](adapt-skills.txt#L1066 "auram:engineer/charge_controller") | **Storm Railgun** | Use a Charging Station. | Load a lightning strike into a Railgun round at the Charging Station. | Arc the shot between armored targets. | Plant a metal round as a lightning rod for the next strike. |
| [Diesel Metering](adapt-skills.txt#L1070 "auram:engineer/diesel_metering") | Tow Motor | Supply a load with diesel. | Use diesel to winch a stranded minecart up a slope. | Tow a line of loaded carts across an unpowered rail. | Mount the winch on a platform and haul a load up a mine shaft. |

### T07 Industrial Foregoing · Industrialist

Take factory equipment into the field. Keep the laser base, capture tool and Infinity tools useful after the first automated line.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Rubber Recovery](adapt-skills.txt#L1078 "auram:industrialist/rubber_recovery") | **Rubber Patch** | Make Tiny Dry Rubber. | Spray latex into a breach to stop a flood. | Seal a whole leaking face with one sheet. | Peel the patch away to open a watertight passage you can close again. |
| [Chamber Timing](adapt-skills.txt#L1083 "auram:industrialist/chamber_timing") | **Rescue Capsule** | Capture an animal. | Put an injured animal in stasis with a Mob Imprisonment Tool. | Send the capsule to a prepared recovery pen. | Have the pen treat the animal and send it back when it recovers. |
| [Waterwise Beds](adapt-skills.txt#L1087 "auram:industrialist/waterwise_beds") | Floating Farm | Grow a hydroponic crop. | Lift a working Hydroponic Bed into a tray with its crop and fluid. | Dock the tray on a boat or cart to keep growing in transit. | Unfold a row of trays on the water and feed them from one tank. |
| [Laser Economy](adapt-skills.txt#L1091 "auram:industrialist/laser_economy") | Laser Prospectus | Drill for ore with a laser. | See which ores a lens can reach at this depth and biome. | Compare a second lens before you swap it in. | Order the base to switch lenses when a stock target is met. |
| [Diverse Brew](adapt-skills.txt#L1095 "auram:industrialist/diverse_brew") | Field Refinery | Make mixed Biofuel. | Pack a Biofuel charge into a canister that powers a tool on the go. | Clip the canister to a stranded machine for an emergency run. | Feed it different crops to run a field workshop away from the grid. |
| [Freight Batching](adapt-skills.txt#L1099 "auram:industrialist/freight_batching") | House Call | Deliver an item by Transporter. | Call a supply crate from a linked Item Transporter. | Send the crate back with your harvest or mining haul. | Swap full and empty crates automatically when you put one down. |
| [Charge Recovery](adapt-skills.txt#L1103 "auram:industrialist/charge_recovery") | **Tunnel Stride** | Mine with an Infinity tool. | Set an Infinity Drill to stop one block short of a fluid pocket. | Spend blocks from your pack to line the floor and bridge holes. | Turn and climb to cut stairs while the drill seals exposed fluids. |

### T08 Integrated Dynamics · Integrator

Find out why a machine started with an empty input. Replay the decision without firing the machine again.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Press Momentum](adapt-skills.txt#L1114 "auram:integrator/press_momentum") | **Foot Switch** | Land on a working Squeezer. | Teach a Squeezer to send a different signal for a jump and a fall. | Record a sequence of landings as a combination lock. | Play the sequence on any wired plate to operate the lock. |
| [Resin Tempering](adapt-skills.txt#L1118 "auram:integrator/resin_tempering") | Amber Snapshot | Cast Menril resin. | Set a live card value in crystallized Menril to compare it later. | Freeze every input when an expression fails. | Step backward through the last 10 changes in the record. |
| [Frugal Drives](adapt-skills.txt#L1122 "auram:integrator/frugal_drives") | Variable Lens | Run a Mechanical Squeezer. | Pin a live variable card beside the machine it controls. | See which ingredient or energy check stopped the next cycle. | Jump to the reader that supplied the bad value. |
| [Timed Strokes](adapt-skills.txt#L1126 "auram:integrator/timed_strokes") | **Batch Promise** | Finish a Mechanical Drying Basin batch. | Make a card that fires once when a Drying Basin finishes a batch. | Wait for a set of machines to finish before firing. | Restart just the unfinished part of a job after a power cut. |
| [Circuit Survey](adapt-skills.txt#L1130 "auram:integrator/circuit_survey") | **Circuit Survey** *Rework* | Make an operator card and add a Reader. | Inspect a cable to see its parts, update rates and upkeep. | Follow a card back to the first expression that failed. | Try replacement inputs in a replay that cannot touch the live grid. |

### T09 Mekanism · Mekanist

Manage a chemical line without dumping the tanks. Give the Digital Miner a shape more precise than a radius.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Low-Loss Winding](adapt-skills.txt#L1138 "auram:mekanist/low_loss_winding") | **Infusion Tap** | Infuse metal. | Drain leftover infusion material into a compatible cartridge. | Swap cartridges with the recipe instead of dumping the buffer. | Give each lane of a factory a different stored infusion. |
| [Screened Feed](adapt-skills.txt#L1143 "auram:mekanist/screened_feed") | Ore Passport | Run an Enrichment Chamber. | Trace one ore through the machines a processing route needs. | See where a missing gas or full output stops the route. | Divert the batch to a shorter working route until the line recovers. |
| [Parallel Manifold](adapt-skills.txt#L1147 "auram:mekanist/parallel_manifold") | Gas Bank | Separate a fluid. | Send surplus gas from a Separator to a portable reserve. | Clip a compatible tank to a tool or breathing rig for a refill. | Return unused gas through the same line when you dock. |
| [Survey Return](adapt-skills.txt#L1152 "auram:mekanist/survey_return") | **Miner's Stencil** | Collect Digital Miner output. | Draw a boundary the Digital Miner must stay inside. | Cut out rooms, tunnels and supports you want to keep. | Queue several shapes and supply a different filler for each. |
| [Service Lamp](adapt-skills.txt#L1156 "auram:mekanist/service_lamp") | **Chemical Lock** | Inspect a side with a Configurator. | Aim a Configurator at a pipe to find what is blocking it. | Clamp the affected stretch without stopping the rest of the line. | Drain the trapped contents into matching tanks and reopen the pipe. |

### T10 NuclearCraft · Overhauled · Nuclear

Proposed skill text: "Run nuclear machinery, track fallout and treat radiation exposure." This replaces the copied Pneumatics description.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Processor Calibration](adapt-skills.txt#L1166 "auram:nuclear/processor_calibration") | Reactor Blueprint | Craft a fission controller. | Hold a controller to preview the missing parts of a fission reactor. | Trace neutron paths and spot cooling gaps before loading fuel. | Compare two layouts with the same fuel in a dry run. |
| [Sustained Heat](adapt-skills.txt#L1170 "auram:nuclear/sustained_heat") | Hot Brick | Smelt in a Nuclear Furnace. | Bank a Nuclear Furnace's remaining burn in a heat brick. | Use it to smelt a stack in the field without placing a furnace. | Crack it to thaw a frozen path and melt incoming snowballs. |
| [Shield Fit](adapt-skills.txt#L1174 "auram:nuclear/shield_fit") | **Fallout Survey** | Take a Geiger reading. | See harmful radiation on your map and minimap. | See where the plume is moving and hear a warning as you approach. | Mark a destination to plot a route through lower readings. |
| [Field Medicine](adapt-skills.txt#L1178 "auram:nuclear/field_medicine") | **Field Medic** | Treat a dose with RadAway. | Give RadAway to a companion without dropping the dose. | Load an injector to treat yourself at a dose you choose. | Stock a treatment post that offers a dose to exposed travelers. |
| [Filter Tuning](adapt-skills.txt#L1182 "auram:nuclear/filter_tuning") | **Clean Room** | Run a Radiation Scrubber. | See the footprint of a running Scrubber and where fallout gets in. | Aim its cleaning at the upwind edge of the room. | Link Scrubbers to move the clean zone as the wind shifts. |
| [Wasteland Surefoot](adapt-skills.txt#L1186 "auram:nuclear/wasteland_surefoot") | Survey Line | Enter the Wasteland. | Plant a beacon and follow its signal home through fallout. | Chain the beacons into a marked trail back to the portal. | Send a distress pulse that guides rescuers along the same trail. |

### T11 PneumaticCraft · Pneumatics

Use compressed air for more than flight. Clear a smoky room, move falling rubble or call a drone when the air runs out.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Pump Technique](adapt-skills.txt#L1194 "auram:pneumatics/pump_technique") | **Compressed Vent** | Pump a full compressor cycle. | Fire a jet of compressed air to cut a clear lane through smoke. | Sweep loose items and incoming arrows aside with the jet. | Brace to hold a clear corridor open for the crew as long as you vent. |
| [Photolithography](adapt-skills.txt#L1198 "auram:pneumatics/photolithography") | Pressure Print | Expose a circuit board. | Expose a board that lights up where a pressure line leaks. | Lay the board on a valve to trip it when pressure spikes. | Link boards to vent the threatened branch before a tube bursts. |
| [Charge Coupler](adapt-skills.txt#L1202 "auram:pneumatics/charge_coupler") | Buddy Hose | Charge a pneumatic tool. | Feed air from your tank to a nearby tool or suit. | Clip the hose to a moving teammate or a drone. | Set a reserve so the hose can refill a stranded pilot automatically. |
| [Efficient Drill](adapt-skills.txt#L1206 "auram:pneumatics/efficient_drill") | **Air Chisel** | Mine with a Jackhammer. | Use the Jackhammer to lift a block intact on a cushion of air. | Slide the block sideways and set it down without breaking it. | Lift a strip of falling gravel while you build supports below. |
| [Boot Regulation](adapt-skills.txt#L1210 "auram:pneumatics/boot_regulation") | Jet Turn | Fly with Jet Boots. | Brake in midair and hover on your Jet Boots. | Kick sideways without turning away from your target. | Catch a gust and ride it until you steer out of the wind. |
| [Propeller Trim](adapt-skills.txt#L1214 "auram:pneumatics/propeller_trim") | **Rescue Drone** | Deliver cargo by drone. | Send a drone to deliver an air cartridge to a map pin. | Have it dock and refill a stranded suit. | Order it to tow a falling pilot to the nearest solid ledge. |

### T12 Project Red · Electrician

Work on timing and wiring. T08 explains why a rule fired. Project Red should show which wire fired first.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Tool Service](adapt-skills.txt#L1222 "auram:electrician/tool_service") | **Live Bypass** | Adjust a gate. | Bridge a gate with your screwdriver while you work on it. | Hold its last output steady when you lift the gate. | Swap in a replacement and reconnect on the next quiet tick. |
| [Grid Surveyor](adapt-skills.txt#L1226 "auram:electrician/grid_surveyor") | **Grid Surveyor** *Rework* | Probe a wired circuit. | Read every bundled signal, wire direction and power draw at once. | Follow one color through a tangled run to its source. | Freeze the trace on a pulse and see which branch arrived late. |
| [Charger Tuning](adapt-skills.txt#L1230 "auram:electrician/charger_tuning") | Pocket Remote | Charge a battery or screwdriver. | Spend battery charge to flip a linked lever at range. | Pulse a chosen color on a bundled cable. | Record a sequence and play it back from the remote. |
| [Plotter Calibration](adapt-skills.txt#L1234 "auram:electrician/plotter_calibration") | Mask Overlay | Plot a photomask. | Project a photomask over an installed circuit to compare layouts. | Highlight crossed traces and missing gates. | Turn the matching section into a parts list for a replacement. |
| [Wafer Quality](adapt-skills.txt#L1238 "auram:electrician/wafer_quality") | **Test Bench** | Make a working die. | Feed a die a recorded input pulse and see its outputs. | Replay an entire sequence at single-tick steps. | Keep a passing result as a test for every new revision. |
| [Packaging Rhythm](adapt-skills.txt#L1242 "auram:electrician/packaging_rhythm") | Socket Board | Package a Fabricated Gate. | Clip a spare Fabricated Gate next to a live one to compare outputs. | Switch between them without moving the wires. | Let the spare take over when the first gate fails a saved test. |

### T13 ProjectE · Equivalence

Spend EMC on a promise, such as rebuilding a room after a blast. Keep every price, learned-item restriction and heat cost.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Ledger Scholar](adapt-skills.txt#L1250 "auram:equivalence/ledger_scholar") | **Matter Bond** | Burn an item for EMC. | Reserve EMC to replace a learned block if it breaks in a blast. | Bond a wall and preview the full rebuild cost. | Spend EMC to rebuild a saved room of ordinary blocks at once. |
| [Deep Divining](adapt-skills.txt#L1254 "auram:equivalence/deep_divining") | Diviner's Cut | Scan with a Divining Rod. | Mark the richest direction in a Divining Rod sweep. | Compare bearings to narrow the dig to a seam. | Trade a connected vein for a learned block and settle the EMC difference. |
| [Klein Calibration](adapt-skills.txt#L1258 "auram:equivalence/klein_calibration") | Star Wallet | Charge a Klein Star. | Seal a Klein Star with an EMC spending limit for a trip. | Lend it with a list of items it can buy. | Split the allowance among a crew and return unspent EMC to the star. |
| [Refined Heat](adapt-skills.txt#L1262 "auram:equivalence/refined_heat") | **Heat Sink** | Smelt in a Matter Furnace. | Draw waste heat from a hot EMC machine into a Matter Furnace. | Carry that heat in a Thermal reservoir instead. | Trip a cutoff when every heat sink is full. |
| [Stepped Condensation](adapt-skills.txt#L1266 "auram:equivalence/stepped_condensation") | **Matter Palette** | Condense an item. | Bind a building block to a Condenser and refill it as you place it. | Switch blocks without opening your inventory. | Paint an existing wall with the palette and reclaim its old blocks. |
| [Careful Repair](adapt-skills.txt#L1270 "auram:equivalence/careful_repair") | Last Thread | Repair gear with a talisman. | A Repair Talisman catches a tool just before it breaks. | Draw a matching spare while the first tool mends. | Send the restored tool back to your hand when the spare wears out. |

### T14 Psi · Psionic

Let a player program the circumstances of a spell. The CAD still limits complexity, bandwidth and cost.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Efficient Focus](adapt-skills.txt#L1278 "auram:psionic/efficient_focus") | **Ghost Cast** | Cast from a CAD. | Preview a spell's path and target without firing it. | Freeze the preview and inspect each spell piece's result. | Move a ghost target to see where the spell would miss or fail. |
| [Reserve Tuning](adapt-skills.txt#L1282 "auram:psionic/reserve_tuning") | Emergency Bullet | Spend battery reserve. | Reserve enough of your CAD battery for one chosen spell. | Arm the spell to fire if you fall or catch fire. | Switch to a second prepared spell when the first has no target. |
| [Lingering Constructs](adapt-skills.txt#L1286 "auram:psionic/lingering_constructs") | **Moving Geometry** | Conjure a block or light. | Attach a conjured light to a moving creature. | Slide a conjured platform along the direction you point. | Link the platform to the light and ride it like a lift. |
| [Psimetal Tempering](adapt-skills.txt#L1290 "auram:psionic/psimetal_tempering") | Tool Memory | Trigger a Psimetal tool. | Keep the last block your Psimetal tool hit as a spell target. | Save a second hit to define a line. | Cast along the line. Spend Psi for each block you affect. |
| [Sensor Capacitor](adapt-skills.txt#L1294 "auram:psionic/sensor_capacitor") | Event Horizon | Trigger an Exosuit spell. | Record what your Exosuit sensed when a spell fired. | Replay that event against a dummy without spending a live cast. | Require two sensors to agree, such as heat and low light. |
| [Loop Stabilizer](adapt-skills.txt#L1298 "auram:psionic/loop_stabilizer") | **Orbit** | Finish a Loopcast. | Anchor a Loopcast to a spot instead of your hand. | Move it along a path between two marks. | Tie the loop to a moving cart while you ride beside it. |

### T15 qCraft Reimagined · Quantum

Choose what to observe and when to let go. Keep station freight separate from player travel and never override another observer.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Luminous Prospecting](adapt-skills.txt#L1306 "auram:quantum/luminous_prospecting") | Blind Spot | Mine Quantum Ore. | See which nearby qBlocks your gaze would change before you turn. | Mark the viewing angle that opens a hidden door. | Trace a route that keeps the right faces in view as you walk. |
| [Imprint Recovery](adapt-skills.txt#L1310 "auram:quantum/imprint_recovery") | **Schrödinger's Workshop** | Program a block. | Read a programmed face without collapsing the block. | Hold your observation for 10 seconds after looking away. | Release a row of held faces at the same instant. |
| [Resonant Pairing](adapt-skills.txt#L1314 "auram:quantum/resonant_pairing") | **Twin Witness** | Make an entangled pair. | See which of two entangled blocks someone is watching. | Send a bell pulse when both ends are clear. | Queue an observation that fires the moment both observers let go. |
| [Ice Salvage](adapt-skills.txt#L1318 "auram:quantum/ice_salvage") | Cold Chain | Refill a Coolant Cell. | Clip a Blue Ice reserve to a station to refill its Coolant Cell. | Save the last charge for a return shipment. | Warn the far station and hold departures if a return would be stranded. |
| [Cryogenic Recovery](adapt-skills.txt#L1322 "auram:quantum/cryogenic_recovery") | **Freight Shadow** | Exchange cargo at paired stations. | Preview both cargo loads side by side before a swap. | Mark a load and refuse the swap if anything changed. | Schedule a return once the receiving platform is empty. |

### T16 Refined Storage · Storagous

Pack for an expedition at the Grid. On the way home, sort the haul without letting the network swallow your gear.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Bus Calibration](adapt-skills.txt#L1330 "auram:storagous/bus_calibration") | Sorting Pouch | Move stock through a bus. | Tag fresh pickups to go to a linked importer when you dock. | Send different tags to different processing lines. | Route a full pouch through a charged Wireless Grid in range. |
| [Disk Service](adapt-skills.txt#L1334 "auram:storagous/disk_service") | **Loadout Disk** | Move stock with a Disk Manipulator. | Save a hotbar and swap it with supplies on the Grid. | Include armor, food and charged tools in the swap. | Ask the Crafter to replace missing supplies before you leave. |
| [Crafter Timing](adapt-skills.txt#L1338 "auram:storagous/crafter_timing") | **Rain Check** | Autocraft an item. | Keep a crafting request open while parts are missing. | See exactly which delivery will let it start. | Reserve arrivals and start the job when the final ingredient lands. |
| [Signal Tuning](adapt-skills.txt#L1342 "auram:storagous/signal_tuning") | Signal Trail | Open a Wireless Grid. | See the edge of wireless coverage before you walk out of it. | Follow a bearing back to the nearest working transmitter. | Preview the coverage a new transmitter would add at your feet. |
| [Wireless Efficiency](adapt-skills.txt#L1346 "auram:storagous/wireless_efficiency") | **Network Magnet** | Spend wireless charge. | Send selected pickups straight to the Grid as you collect them. | Keep a stack on hand before sending the rest. | Pull replacements as you use food, arrows or blocks in range. |

### T17 Satiscraftory · Optimization

Keep cargo moving on real belts. Ride the line to a jam, divert traffic and rebuild the blocked section without spilling the load.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Thermal Tuning](adapt-skills.txt#L1354 "auram:optimization/thermal_tuning") | **Smoke Signals** | Smelt an item on the line. | A Smelter puffs twice for blocked output and hisses when out of power. | Follow the smoke to the first machine that stopped the line. | Have a fault send a matching signal to a lamp at your control desk. |
| [Efficient Assembly](adapt-skills.txt#L1358 "auram:optimization/efficient_assembly") | Line Change | Finish a crafter job. | Save the recipes of a connected production line as one order. | Drain the old parts before switching the whole line to a new order. | Switch back after making the count you requested. |
| [Production Staging](adapt-skills.txt#L1362 "auram:optimization/production_staging") | Production Staging *Rework* | Run an Assembler or Manufacturer. | Reserve full ingredient sets so one part cannot fill the whole buffer. | Keep the next recipe's parts separate from the current batch. | Share staged parts between machines to finish the oldest order first. |
| [Cargo Salvager](adapt-skills.txt#L1366 "auram:optimization/cargo_salvager") | **Belt Rider** | Pick up moving cargo. | Hop on a conveyor and ride beside its cargo. | Steer through a splitter without changing its filters. | Grab a parcel as you pass and carry it onto another line. |
| [Quick Release](adapt-skills.txt#L1370 "auram:optimization/quick_release") | Pit Stop | Dismantle a belt. | Lift a loaded belt span with its cargo still in order. | Set it down around an obstacle and reconnect both ends. | Splice in a temporary bypass while you rebuild the old span. |
| [Routing Readout](adapt-skills.txt#L1374 "auram:optimization/routing_readout") | **Traffic Control** *Rework* | Route an item through a Smart Splitter. | Follow one item through Smart Splitters to its first blockage. | Divert the queue through an existing overflow route. | Coordinate several splitters to keep a production mix you choose. |

### T18 Thermal Series · Thermodynamics

Move heat, power and water between the workshop and the field. Take an Underwater Minecart on a dive without losing the way back.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Calibrated Process](adapt-skills.txt#L1382 "auram:thermodynamics/calibrated_process") | Cold Snap | Run a Blast Chiller. | Carry a charge from a chilled machine to freeze a rushing leak. | Make a temporary stairway up a waterfall. | Shatter the ice into a wave that pushes monsters downstream. |
| [Heat Recovery](adapt-skills.txt#L1386 "auram:thermodynamics/heat_recovery") | **Heat Exchange** | Run a Dynamo. | Bank Dynamo exhaust in a thermal reservoir and cook on the road. | Feed the heat into a boiler or drying rack. | Release it all as a blast of steam that launches a loaded cart uphill. |
| [Lean Drive](adapt-skills.txt#L1390 "auram:thermodynamics/lean_drive") | Flux Arc | Mine with an RF tool. | Discharge an RF tool into an ore seam to light its exposed faces. | Arc between armored monsters instead. | Ground the arc in a nearby battery to give a dead machine a jump-start. |
| [Water Steward](adapt-skills.txt#L1394 "auram:thermodynamics/water_steward") | **Rain Rail** | Water a Thermal crop. | Mark a strip of crops to water from a passing Fluid Tank Minecart. | Pick different stops for different fields. | Skip wet soil and send the cart home to refill before a dry spell. |
| [Pump Tuning](adapt-skills.txt#L1398 "auram:thermodynamics/pump_tuning") | Reversible Flow | Move fluid through a Servo. | Reverse a Servo to drain a machine back into its supply tank. | Flush a length of Fluiduct into a marked drum. | Switch the line to a second fluid once the first is out. |
| [Submerged Reserve](adapt-skills.txt#L1402 "auram:thermodynamics/submerged_reserve") | **Air Line** | Breathe in an Underwater Minecart. | Breathe from a parked Underwater Minecart through a diving hose. | Reel yourself back to the cart in murky water. | Share the cart's air with another diver and recover both divers at once. |

### T19 Tinkers' Construct · Forging

Build gear you can change in the field. The parts, molten metal and modifiers still come from the workshop.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Hammer Cadence](adapt-skills.txt#L1410 "auram:forging/hammer_cadence") | Cut to Shape | Mine with a Tinker tool. | Trace a stair cut with a Tinker tool and mine it in one swing. | Carve an arch or a circular shaft instead. | Save your own cut and turn it to fit the next wall. |
| [Heat Treat](adapt-skills.txt#L1415 "auram:forging/heat_treat") | **Molten Edge** | Cast a metal part. | Dip a tool in molten metal to smelt the next 16 blocks it mines. | Choose a second coating that strips armor on hit. | Spend the remaining coat in one swing to cast a wall of hot metal. |
| [Field Patch](adapt-skills.txt#L1420 "auram:forging/field_patch") | **Spare Head** | Repair a tool. | Fit a prepared replacement head without returning to a Station. | Carry a second head on the tool and flip between them. | Swap a full set of compatible parts in one motion. |
| [True Draw](adapt-skills.txt#L1425 "auram:forging/true_draw") | Bowyer's Knot | Hit a monster with a bow or crossbow. | Tie a cord to a Tinker arrow to trip the first monster it crosses. | Fire a second arrow to stretch the cord between two walls. | Snap the cord to fling trapped enemies away from the doorway. |
| [Plate Temper](adapt-skills.txt#L1430 "auram:forging/plate_temper") | Breakaway Plate | Make Plate armor. | Shed a plate to escape a grab, web or patch of powder snow. | Throw the plate as a shield that pins a monster to a wall. | Recall it to your armor, knocking down enemies on the way back. |
| [Slime Tread](adapt-skills.txt#L1435 "auram:forging/slime_tread") | **Slime Sling** | Land a fall in travel or slime boots. | Aim a bounce sideways with Traveler's Boots or Slime Boots. | Bounce off a wall and keep your speed. | Spend the bounce on landing to launch the whole pack of enemies. |

### T20 Tom's Simple Storage · Accounting

Keep physical chests useful. Find where a stack went, reverse a bad deposit and tell a hopper when to stop.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Posting Slip](adapt-skills.txt#L1443 "auram:accounting/posting_slip") | Posting Slip *Rework* | Deposit through a terminal. | See what you deposited, how much and in which chest. | Undo the deposit if the stack is still there. | Turn a receipt into a delivery list for a second storeroom. |
| [Network Survey](adapt-skills.txt#L1450 "auram:accounting/network_survey") | **Network Survey** *Rework* | Read an Inventory Connector. | Select an item to light up the chests holding it and show free space. | Find stock stranded behind a filter or disconnected cable. | Choose a destination and move the stranded stock once the route opens. |
| [Scheduled Dispatch](adapt-skills.txt#L1457 "auram:accounting/scheduled_dispatch") | **Stock Clerk** | Move stock with a hopper. | Give a Basic Inventory Hopper a list of supplies for one crate. | Pack only what's missing from a half-full order. | Send the next order to a docked Create contraption before it leaves. |
| [Steady Signal](adapt-skills.txt#L1462 "auram:accounting/steady_signal") | **Steady Signal** *Rework* | Trigger a Level Emitter. | Set separate stock counts for turning an emitter on and off. | Keep a moving cart's departure from triggering a false shortage. | Run a refill order until the upper count is met, then reset it. |
| [Portable Desk](adapt-skills.txt#L1469 "auram:accounting/portable_desk") | Stock Watch | Use a Wireless Terminal. | Pin live item counts and low-stock warnings to the Wireless Terminal. | Pull a bookmarked stack without opening the storage screen. | Send a refill list to a hopper without leaving the building site. |

## Dimensions

### D01 The Aether · Heavenly

Start with a Skyroot Log and a place to put your feet. Later, a fall becomes a way to cross a gap or start a fight.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Cloudstep](adapt-skills.txt#L1485 "auram:heavenly/cloudstep") | **Cloudstep** *Rework* | Gather a Skyroot Log. | Jump during a fall to plant a cloud under your feet for 3 seconds. | Run off the edge to lay a short path of clouds. | Leave the path behind for friends and mounts to cross. |
| [Crosswind](adapt-skills.txt#L1489 "auram:heavenly/crosswind") | **Crosswind** | Defeat a Slider. | Catch a gust under your wings or cloak and ride it sideways. | Turn into the wind to gain altitude. | Leave a rising current that lifts the next glider or jet pilot. |
| [Sky Vanguard](adapt-skills.txt#L1493 "auram:heavenly/sky_vanguard") | **Valkyrie Dive** | Defeat a Valkyrie Queen. | Aim a dive at a monster to land without harm and break its guard. | Kick off the stunned target for a second dive. | Land with your shield raised to fling nearby monsters into the air. |

### D02 Atum · Arid

Learn to read blowing sand at an oasis. In a fight, use the storm as cover or make your own.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Caravan Rations](adapt-skills.txt#L1502 "auram:arid/caravan_rations") | **Sandsight** | Find an oasis. | See 16 blocks ahead through blowing sand and spot solid cover. | Read the wind to find the sheltered side of a dune or wall. | Raise a moving windbreak that keeps the caravan in sight. |
| [Sun-Tempered](adapt-skills.txt#L1506 "auram:arid/sun_tempered") | **Dune Surf** | Defeat a bandit. | Slide down sand and gravel without sinking or losing speed. | Carry the slide uphill on a gust. | Kick up a dust trail that breaks a pursuing mob's line of sight. |
| [Pharaoh's Guard](adapt-skills.txt#L1510 "auram:arid/pharaohs_guard") | **Scarab Guard** | Defeat a Pharaoh. | Block at the last moment to blind the attacker with sand. | Leave a sand double that draws the next hit. | Break the double into scarabs that chase the attacker behind cover. |

### D03 The End · Alien

Make pearl travel deliberate. Keep the Dragon's rescue for when a bridge, glide or teleport goes wrong.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Pearl Skin](adapt-skills.txt#L1519 "auram:alien/pearl_skin") | **Pearl Brake** | Defeat an Enderman. | Recall a thrown pearl before it lands to cancel the jump. | Suspend the pearl in midair and choose when to let it fall. | Set it to wait for solid ground or return instead of taking you into danger. |
| [Still Air](adapt-skills.txt#L1523 "auram:alien/still_air") | **Levitation Pilot** | Defeat a Shulker. | Steer Levitation sideways or hold your height. | Dive on command and land without fall damage. | Store the rest of the lift in a Shulker Shell for your next climb. |
| [Void Anchor](adapt-skills.txt#L1527 "auram:alien/void_anchor") | **Void Anchor** *Rework* | Defeat the Ender Dragon. | Escape the void to your last safe footing every 180 seconds. | Bring your mount and its cargo back with you every 120 seconds. | Catch a falling companion too. The rescue recharges in 75 seconds. |

### D04 The Midnight · Umbral

Keep the Midnight dark. Raise a lantern to cut through the smoke or send a fallen monster's shadow ahead to hunt.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Gloam Sight](adapt-skills.txt#L1537 "auram:umbral/gloam_sight") | **Gloam Sight** *Rework* | Reach a cavern biome. | See nearby silhouettes through Midnight smoke and ordinary haze. | Raise a lantern to cut a narrow viewing lane through the smoke. | Hang it to give everyone at camp the same clear view. |
| [Night Skin](adapt-skills.txt#L1541 "auram:umbral/night_skin") | **Rockshroom Veil** | Gather Rockshroom. | Grow a patch of shade with a Rockshroom and hide from distant mobs. | Carry the shade with you while you crouch. | Stretch it between two mushrooms to hide a whole crossing. |
| [Shadow Feed](adapt-skills.txt#L1545 "auram:umbral/shadow_feed") | **Shadow Hunt** | Defeat a Hunter. | Claim a slain monster's shadow to scout the dark ahead. | Lunge to the shadow when it reaches an enemy. | Send it after the next monster as soon as you land the kill. |

### D05 The Nether · Hellscape

Spend hunger to catch fire, then decide how to use the heat. Take the same trick home to a smoky foundry.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Cinder Stomach](adapt-skills.txt#L1555 "auram:hellscape/cinder_stomach") | **Cinder Stomach** *Rework* | Defeat a blaze. | Spend saturation to absorb a fire hit and put yourself out. | Breathe the stored fire in a cone that clears smoke. | Feed the heat to a furnace or forge instead. |
| [Ashen Edge](adapt-skills.txt#L1560 "auram:hellscape/ashen_edge") | **Ash Walker** | Defeat a wither skeleton. | Kick off magma to launch over a lava channel. | Crust the lava where you land to make a temporary island. | Run across the surface and leave a cooling path for your party. |
| [Withering Resolve](adapt-skills.txt#L1564 "auram:hellscape/withering_resolve") | **Wither Crown** | Recover ancient debris. | Catch a Wither effect in a crown of ash before it hurts you. | Pass it to a monster with your next strike. | Spend it to shatter an incoming skull and stun enemies in the blast. |

### D06 The Otherside · Soul

Treat sound as something you can move. A stolen footstep can get you past a shrieker or lure a threat away from a friend.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Quiet Soles](adapt-skills.txt#L1573 "auram:soul/quiet_soles") | **Stolen Sound** *Rework* | Reach the Echoing Forest. | Catch the vibration of your next step, splash or landing. | Throw the sound at a spot you choose. | Record a whole crossing and replay it down a different passage. |
| [Sonic Ward](adapt-skills.txt#L1577 "auram:soul/sonic_ward") | **Sound Barrier** | Find an Ancient Temple. | Time a block to split a sonic boom around you. | Shelter anyone standing directly behind you. | Send the split wave sideways to knock back a flanking pack. |
| [Soul Insulation](adapt-skills.txt#L1581 "auram:soul/soul_insulation") | **Echo Map** | Recover a Reinforced Echo Shard. | Tap an Echo Shard to sketch openings in the dark by sound. | See moving creatures as ripples even during Darkness. | Use the last noise you heard to map the room without making a sound. |

### D07 The Overworld · Earthling

Give Overworld travelers a way to plan a journey, take a calculated risk underground and protect the room they built.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Trail Rations](adapt-skills.txt#L1590 "auram:earthling/trail_rations") | **Storm Sense** | Reach a village. | Hear a warning and see where nearby lightning will strike. | Find the nearest roof that will shelter you. | Ground the strike in a lightning rod you point to. |
| [Deep Delver](adapt-skills.txt#L1594 "auram:earthling/deep_delver") | **Sounding Pick** | Recover a diamond. | Tap stone to hear the nearest open space below. | Tell water, lava and an empty cavern apart. | Trace the cavern roof to plan a shaft that misses the lava. |
| [Blast Cover](adapt-skills.txt#L1598 "auram:earthling/blast_cover") | **Hold the Door** *Rework* | Defeat a creeper. | Brace against a creeper to shield the blocks behind you. | Brace a doorway against one blast while you fight elsewhere. | Mark a small occupied shelter to survive a blast on any side. |

### D08 Twilight Forest · Nightowl

Learn a trick from each defeated guardian. Keep the forest's progression barriers intact, even when you can see through the canopy haze.

| Current | Proposal | Unlock | Rank I | Rank II adds | Rank III adds |
| --- | --- | --- | --- | --- | --- |
| [Dusk Hunter](adapt-skills.txt#L1607 "auram:nightowl/dusk_hunter") | **Serpent's Wake** | Defeat a Naga. | Dash along a curving path that parts forest smoke as you go. | Steer around trunks and leave a clear trail for friends. | Raise a wall of spectral scales along the path to stop a pursuit. |
| [Winter Hide](adapt-skills.txt#L1611 "auram:nightowl/winter_hide") | **Yeti Mantle** | Defeat an Alpha Yeti. | Catch freezing cold in your mantle instead of freezing solid. | Slam the ground to send a ridge of ice toward a target. | Grab a chilled monster and throw it into the ridge to shatter it. |
| [Twilight Recovery](adapt-skills.txt#L1615 "auram:nightowl/twilight_recovery") | **Lich's Last Trick** | Defeat a Lich. | At low health, leave a mirror image to draw the next attack. | Shatter the image to heal for the hit it took. | Raise three images and fire a reflected bolt from each one struck. |

## Origins

Keep the [existing routes](adapt-skills.txt#L11). An origin suggests what to try first. It doesn't grant a purchase, a second copy of a skill or a way around a travel gate. Earn a dimension power [in its home realm](progression/dimensions.md). Let players take it with them wherever the same conditions occur. Stolen Sound works around Overworld sculk. Cinder Stomach can clear a smoky foundry at home.

| Start | How the powers fit the trip |
| --- | --- |
| [Arcane](progression/origins/arcane.md) | In the Mushroom Forest, find a vis crystal for Thaumic Sense, M15. Use Mana Steward, M07, to find the burst that missed the pool. After the Naga, cut a path through the canopy haze with Serpent's Wake, D08. |
| [Aristocrat](progression/origins/aristocrat.md) | Walk the Plan, A06, before spending Roh on the manor. Circle it with Survey Flight, A09, while Peyote Flight still has saturation. Use Sounding Pick, D07, to plan the cellar. A preview earns no block credit. Keep the 8,000-change work gate and the 10,000-placement or 10,000-removal travel gate. |
| [Cloud](progression/origins/cloud.md) | A Skyroot Log opens Cloudstep, D01. Launch off an island with Burnout Nova, M02, and catch yourself before the drop. Use Star Calendar, M04, to pick an attunement night. Falling out of the Aether is still fatal. |
| [Dune](progression/origins/dune.md) | Learn Sandsight at an oasis, D02. Use Core Survey, T06, to site an Excavator. Send a Create train with Railhead, T02, to build the outpost when the tracks reach it. |
| [Hell, named Hellscape in the Journal](progression/origins/hellscape.md) | After a blaze kill, use Cinder Stomach, D05, to cross a burning corridor. Save LP for Blood Debt, M06. Later, when you have a Perish Staff, trace a cut with Fault Line, A10. The origin doesn't give you the staff. |
| [Umbral](progression/origins/umbral.md) | Lift a lantern with Gloam Sight, D04. Use Impact Survey, T01, to triangulate a Midnight meteorite. Back at camp, trace the SAG Mill's output through a bundle with Conduit Lens, T04. |
| Kitchen Sink | Start with Earthling, D07. Follow any mod chapter. Keep free travel and skip the extra origin checklist. |
| Random | Use the route the player rolls, including its home realm and personal milestones. |

## Radiation and smoke

### Two different maps of danger

Keep [Thaumic Sense](adapt-skills.txt#L800) as the reference. A vis crystal opens rank I. Finish First Steps to buy rank II. New discoveries scan as they happen. Every minute, catch up on 60% of the remaining eligible backlog. Keep the Flux Radar toggle on the map and minimap. The perk grants sight, not equipment discounts. Flux Siphon needs a vessel with room and a real vis payment. Emptying it into a bolt spends the stored Flux once. It never turns pollution back into free vis.

For [NuclearCraft](progression/nuclearcraft.md), move the unlock forward. The first personal Geiger reading is when a player needs the map. Don't wait for them to find a suit or absorb a dose. Give Fallout Survey its own toggle, hatched contours and warning sound. Use a distinct symbol for Flux. Both overlays can be on at once. Turning off a warning never changes the dose.

| Rank | What the player sees | What the map can honestly tell them |
| --- | --- | --- |
| I | A hot patch appears on both maps as you approach a contaminated road. | Color harmful readings by intensity. Label missing or stale coverage as unknown. A blank patch never promises zero radiation. Keep the Geiger Counter for exact readings and personal dose. |
| II | The patch drifts toward your road. An arrow and a click warn you before you walk into it. | Compare recent samples with wind direction. Hide the arrow if the data cannot support it. Don't use the wind alone to claim that radiation has arrived. |
| III | Mark the depot. Compare the direct crossing with a detour through lower readings. | Use fresh cells only. Break the line at missing coverage. This is exposure guidance, not a path through solid terrain or a guarantee of safe travel. |

Opus would unlock the big map first and the minimap later. Astra would give both at once. I'd give both at rank I. A minimap matters most while the player is moving. Let the next rank help them decide which way to run.

The installed AuramAtmos 1.0.0 already sends a separate radiation field. `NuclearcraftWeather.effectiveRate` takes the higher of local and wind-carried radiation. `WeatherRadiation.Snapshot.visual` suppresses readings at or below the harm threshold and compresses the rest into a byte. `WeatherStreaming` delivers it through `WeatherNetwork.Tile.radiation()` and `WeatherClient.Frame.radiation()`. It isn't a spare bit in `WeatherCellEncoding`. Don't add a second stream before testing the one we have.

AuramAtlas 1.0.1 uses `WeatherRadarTexture` for both views. Add a radiation layer beside Flux in `WeatherRadarLayer`, gated like AuramCore's `ThaumicSightClient`. Check whether the Wasteland receives full frames or a `fluxOnly` path before promising coverage there. [AuramBliss radiation](../minecraft/shaderpacks/AuramBliss/shaders/lib/auram_radiation.glsl) already colors clouds and rain. A player with shaders off should see the same map. No map estimate should control a reactor or decide a hit.

### Smoke you can use

Make one encounter work both ways. An Embers player spends Ember to break pursuit in a cloud of ash. A PneumaticCraft player blasts a hole through it to reach a downed friend. The opening also lets pursuing monsters see through again. Holding the jet costs air, so the rescue has a deadline.

| Power | What changes | What stays dangerous |
| --- | --- | --- |
| Smoke Screen, M08 | Make a 3-second ash cloud. Break ordinary monster targeting across the cloud. Rank II shows motion inside it and covers nearby allies. | Attacks already in flight keep going. Bosses keep their fight rules. Ash does not hide a player from another player by force. |
| Compressed Vent, T11 | Spend suit or tank air to clear a short cone for everyone. Later, sweep arrows aside or brace to keep the lane open. | Smoke rolls back when the air runs out. A vent never removes radiation or cleans up Flux. |
| Sandsight, D02 | See the next 16 blocks in blowing sand. At rank III, put a moving windbreak between the caravan and the storm. | The storm still blows. Unprotected travelers outside the wake lose sight of you. |
| Gloam Sight, D04 | A lantern exposes motion in Midnight smoke. A hung lantern shares the lane with camp. | Dark rooms stay dark. The lantern shows nothing behind a wall. |
| Cinder Stomach, D05, and Serpent's Wake, D08 | Spend stored fire to clear a cone, or cut a winding trail through forest smoke as you dash. | Fire costs saturation. The dash stops at terrain, claims and Twilight progression barriers. |

Keep the player's ordinary visibility and accessibility settings free. Distinguish [local Vapor](../minecraft/shaderpacks/AuramBliss/shaders/lib/vapor.glsl) from [Midnight smoke](../minecraft/shaderpacks/AuramBliss/shaders/lib/midnight_smoke.glsl), [Twilight haze](../minecraft/shaderpacks/AuramBliss/shaders/lib/twilight_smoke.glsl), [Nether smoke](../minecraft/shaderpacks/AuramBliss/shaders/lib/nether_smoke.glsl) and [blowing sand](../minecraft/shaderpacks/AuramBliss/shaders/lib/auram_haboob_fog.glsl). Try `VaporClient.localGust` and `Vapor.pulse` for the jet. The other effects need their own local change in visibility. A gust in Vapor alone won't clear them.

Let the server decide which monsters lose sight, where the opening is and when the air runs out. Send its shape and expiry to nearby players. Use particles, a hiss, captions and visible edges without shaders. With shaders, cut only that shape out of the right effect. Respect solid walls and never suppress hazard warnings. If two clients disagree on the gap, fix that before adding more smoke powers.

## Crossovers

Start with things two players can do together. Each power must still be worth taking alone. These combinations don't require buying a third perk.

| Pair | Play it together | Limit |
| --- | --- | --- |
| Extreme Reactors T05 + NuclearCraft T10 | A scout sees a plume on Fallout Survey. The operator checks Control Room for a heat spike and shuts the linked reactor down. Clean Room directs scrubbers upwind. | Show the difference between a hot reactor and an unrelated plume. Use real controller state and real scrubber media. |
| AE2 T01 + Create T02 | Point Work Order at a bridge plan. The ME system fills the station chest. Railhead draws the cargo at the far end and lays the next section. | The train carries the blocks. An absent train or a broken route leaves an outstanding order, not a second stack. |
| Ender IO T04 + Create T02 or Immersive Engineering T06 | Steer an Obelisk Front toward the wind farm. Let the mill drive a rescue lift while a Line Crew trolley carries supplies across the ravine. | Use the pack's windmill weather response. Keep the Obelisk payment, a local radius and a 5-minute limit. Never change the whole server's weather. |
| Botania M07 + Thaumcraft M15 | Use Mana Steward to aim a burst into a lens on a Flux Siphon. Spend the burst to extend the siphon's reach toward a dirty chunk. | The vessel still fills and the wand still pays. The burst supplies reach, never an exchange rate between mana and vis. |
| Aether D01 + PneumaticCraft T11 | A glider leaves an updraft with Crosswind. A Jet Boots pilot catches it, turns back and sends a Rescue Drone to the ledge. | No flight without the gear. No drone beyond reachable, loaded terrain. |
| ProjectE T13 + Thermal T18 | Pull heat out of an EMC machine with Heat Sink. Carry it to the rail yard and launch a stalled cart with Heat Exchange. | Debit actual heat once. Reject a transfer into a full reservoir. Never mint EMC or loop heat back into the same source. |

Neon's alternative is to reward deep pairs with a Mutation, such as **Fission Warden** for T05 and T10. At level 15 in both skills, let the operator link a real heat alarm to a team evacuation signal and a preauthorized shutdown. Try this only if crews regularly run both systems. A player shouldn't have to commit their one Mutation partner just to see radiation.

## Controls, costs and existing saves

- Use the item that's already in hand. Raise the skillet to parry. Point the terminal at a plan. Tap a cable with the wrench. Keep ordinary item use intact. For conflicts, use one rebindable Adapt action and a small picker for the target. Show the chosen action, cost and cooldown before it fires. Let players mute each overlay separately.
- Keep the current rank prices of 3, 3 and 4 Knowledge for the trial. A rank upgrade uses no extra Power. Test [Masterwork](../minecraft/config/adapt/adapt.toml#L376) with these ranks. Never invent a rank IV action or grant a gated rank through a bonus level. If two narrow utilities always travel together, try one existing 20-Knowledge Mastery for one Power before changing the economy.
- Award unlocks for personal play. Ash Memory accepts the first real Tablet trial even if it fails. Fallout Survey accepts a genuine reading even if it's clean. Credit a commissioned job once when it completes. A preview, replay, automated refill or perk triggering itself earns no repeat XP. A teammate's quest completion cannot buy your rank.
- Keep the mod's inputs, recipes, permissions, range and travel rules. A preview touches nothing. Recheck at use. Move a stack, charge, creature or block once, or leave it where it was. A full destination, a changed claim or an unloaded chunk should stop the action without a loss. Never force-load a destination to make a perk work. Pair remote views and rescues with consent.
- Let normal death protection resolve first. If it fails, allow one custom rescue per incident and share a recovery timer across custom saves. Preview which rescue will pay. A lucky player with a fairy and a full Soul Network should never spend both on the same hit.
- Keep skill XP and earned milestones. Keep an ID for the same effect. When the effect changes, offer the replacement at the learned rank or a full refund of what the player spent. Refund a retired purchase and release its Power once. Retain the old unlock for returning players. Check existing Masteries and Mutations before moving their members. Update the menu, Journal and tips together.

## First playtest

Build these seven first. Play each scene once with stock tools and once with rank I. Keep the gear and Knowledge budget the same. Where a second machine could solve the problem, give them one. Then let them try the higher ranks. These are proposed tests, not results.

For Pan Parry, try three charges per hot skillet. Reheat it by cooking or holding it over a campfire. Keep the heat until you spend it, so you can take the skillet into a dungeon. Raise it within a quarter second of impact to parry. Spend one charge on a successful deflection. For Compressed Vent, try an 8-block jet on a tap. Hold at rank III to keep the lane open. Show the seconds of air left as you vent.

| Try | Set up the choice | Pass if |
| --- | --- | --- |
| T10 Fallout Survey | Cross a road downwind of a source. Turn the wind, cut data to one region and repeat in the Wasteland. Turn Flux on too. | Both maps agree with harmful sample locations. The player takes a different route. Unknown cells never look safe. A second player without the perk sees no layer. |
| M08 Smoke Screen + T11 Compressed Vent | Escape a pursuing pack, then clear a lane for a friend. Use one shader client and one without shaders. Stop venting midway. | Both players see the same opening. Mobs lose and regain sight at the right time. Air and Ember drain once. The wall beyond stays opaque. |
| A05 Pan Parry | Cook a meal, then face a skeleton with the hot skillet. Repeat with a cold pan, a late block and a second campfire. | A timed parry saves the cook. A bad one misses. Rank II lets the cook aim the return. Normal cooking still works. |
| T02 Railhead | Build a bridge from a docked freight car. Pull the train away during the build. Try rank III with one rail left and a protected block ahead. | The cannon stops when supplies leave. Reloading the chunk never duplicates cargo. The train stops before missing or forbidden track. |
| T08 Circuit Survey | Give a working factory a wrong input. Find the failing expression. Test a corrected value while the line stays live. | The player locates the cause without dismantling the line. Replay changes no live output. Compare with the native reader and wrench. |
| D02 Sandsight | Lead a second player into an Atum sandstorm. Find a wall and shelter on its lee side. Repeat outside Atum in blowing sand. | The first player finds cover without clearing the sky. The second gains visibility only inside the moving windbreak. |

Finish with a choice. Give each tester eight Power and their usual stock Adapt picks. Ask what they kept for the next trip, what they dropped and why. Count voluntary uses on a second trip. A power everyone unequips after the tutorial needs a new job. A power nobody can afford needs a price or bundle test. A power that makes every other choice pointless needs a narrower trigger. Keep the big payoff.
