import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ADVANCEMENT = ROOT / "minecraft/kubejs/data/auram/advancements/dimensions/earthling/village.json"

ORIGINAL_VANILLA = {
    "minecraft:village_plains",
    "minecraft:village_desert",
    "minecraft:village_savanna",
    "minecraft:village_snowy",
    "minecraft:village_taiga",
}

# These keys are the inhabited members recorded by the Phase 3 census. They
# are structure keys, rather than the #minecraft:village tag, because the
# location predicate accepts one concrete structure key at a time.
EVIDENCED_INHABITED = {
    "integrated_villages:airship_village",
    "integrated_villages:tavern_village",
    "integrated_villages:pirate_village",
    "integrated_villages:mediterranean_village",
    "integrated_villages:kutcha_village",
    "integrated_villages:oasis_village",
    "integrated_villages:mossy_mounds",
    "integrated_villages:cabin_village",
    "integrated_villages:quark/minka_village",
    "integrated_villages:marketstead_village",
    "integrated_villages:clockwork_village",
    "integrated_villages:sunken_village",
    "trek:village/plains",
    "trek:village/desert",
    "trek:village/savanna",
    "trek:village/snowy",
    "trek:village/taiga",
    "trek:village/swamp_vanilla",
    "trek:village/cherry",
    "trek:overworld/medium/igloo_village",
    "trek:overworld/rare/island_village_1",
    "trek:overworld/rare/villager_island",
    "trek:overworld/medium/buried_village",
    "atmospheric:village_scrubland",
    "biomeswevegone:village/skyris",
    "biomeswevegone:village/salem",
    "biomeswevegone:village/red_rock",
    "biomeswevegone:village/swamp",
    "mmv:village_swamp",
    "mmv:village_jungle",
    "underground_villages:underground_village",
}

# These are present in the wider census or pack resources but are deliberately
# not accepted. The missing IV swamp key is not a registered structure, BYG's
# forgotten and pumpkin entries are empty sites, and the Trek ruins/manor are
# unrelated structures.
NEGATIVE_CONTROLS = {
    "integrated_villages:swamp_village",
    "biomeswevegone:village/forgotten",
    "biomeswevegone:village/pumpkin_patch",
    "trek:overworld/common/small_swamp_ruins",
    "trek:overworld/rare/wooden_manor",
}


class VillageAdvancementTests(unittest.TestCase):
    def load(self):
        return json.loads(ADVANCEMENT.read_text())

    def structures(self):
        data = self.load()
        return {
            criterion["conditions"]["player"]["location"]["structure"]
            for criterion in data["criteria"].values()
        }

    def test_preserves_original_witnesses_and_single_or_row(self):
        data = self.load()
        structures = self.structures()
        self.assertTrue(ORIGINAL_VANILLA <= structures)
        self.assertEqual(len(data["requirements"]), 1)
        self.assertEqual(data["requirements"][0], list(data["criteria"]))
        self.assertEqual(set(data["requirements"][0]), set(data["criteria"]))
        self.assertEqual(
            {criterion["trigger"] for criterion in data["criteria"].values()},
            {"minecraft:location"},
        )
        self.assertTrue(
            all(
                criterion["conditions"]["player"]["location"]["dimension"]
                == "minecraft:overworld"
                for criterion in data["criteria"].values()
            )
        )

    def test_added_keys_are_exact_census_backed_set_members(self):
        added = self.structures() - ORIGINAL_VANILLA
        self.assertEqual(added, EVIDENCED_INHABITED)
        self.assertTrue(added.isdisjoint(NEGATIVE_CONTROLS))
        self.assertEqual(len(added), 31)
        for key in added:
            self.assertRegex(key, re.compile(r"^[a-z0-9_.-]+:[a-z0-9_./-]+$"))

    def test_no_tag_or_unrelated_structure_can_satisfy_roofs(self):
        data = self.load()
        encoded = json.dumps(data)
        self.assertNotIn('"structure": "#minecraft:village"', encoded)
        self.assertNotIn("minecraft:pillager_outpost", encoded)
        self.assertNotIn("wooden_manor", encoded)
        self.assertTrue(NEGATIVE_CONTROLS.isdisjoint(self.structures()))


if __name__ == "__main__":
    unittest.main()
