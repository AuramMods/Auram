import json
from pathlib import Path
import unittest
from zipfile import ZipFile


MINECRAFT = Path(__file__).resolve().parents[1] / "minecraft"
DATA = MINECRAFT / "kubejs/data"
MANOR = "trek:overworld/rare/wooden_manor"


class WoodenManorTests(unittest.TestCase):
    def test_trek_overrides_only_move_and_expand_the_manor(self):
        rare = "trek/worldgen/structure_set/overworld/rare.json"
        manor = "trek/worldgen/structure/overworld/rare/wooden_manor.json"
        trek_zip, = (MINECRAFT / "config/paxi/datapacks").glob("Trek*.zip")
        with ZipFile(trek_zip) as trek:
            original_set = json.loads(trek.read("data/" + rare))
            original_manor = json.loads(trek.read("data/" + manor))

        original_set["structures"].remove({"structure": MANOR, "weight": 1})
        self.assertEqual(json.loads((DATA / rare).read_text()), original_set)

        biomes = DATA / "auram/tags/worldgen/biome/has_structure/wooden_manor.json"
        self.assertIn(original_manor["biomes"], json.loads(biomes.read_text())["values"])
        original_manor["biomes"] = "#auram:has_structure/wooden_manor"
        self.assertEqual(json.loads((DATA / manor).read_text()), original_manor)

    def test_manor_has_its_own_regional_roll(self):
        manor_set = json.loads((DATA / "auram/worldgen/structure_set/wooden_manors.json").read_text())
        self.assertEqual(manor_set["structures"], [{"structure": MANOR, "weight": 1}])
        placement = manor_set["placement"]
        self.assertEqual(placement["type"], "minecraft:random_spread")
        self.assertEqual(placement["spacing"], 32)
        self.assertEqual(placement["frequency"], 0.5)
        rare = json.loads((DATA / "trek/worldgen/structure_set/overworld/rare.json").read_text())
        self.assertEqual(placement["exclusion_zone"], rare["placement"]["exclusion_zone"])
