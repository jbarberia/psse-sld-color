import unittest

from psse_sld_color.map_strings import parse_map_string


class ParseMapStringTests(unittest.TestCase):
    def test_parses_bus_and_equipment_category(self):
        bus = parse_map_string("BU 2272")
        line = parse_map_string("LII 2272 2356 1")

        self.assertEqual(bus.buses, (2272,))
        self.assertEqual(bus.category, "bus")
        self.assertEqual(line.buses, (2272, 2356))
        self.assertEqual(line.category, "line")

    def test_ignores_blank_and_unsupported_components(self):
        self.assertIsNone(parse_map_string(""))
        self.assertIsNone(parse_map_string("UNKNOWN 10 20"))

    def test_rejects_malformed_supported_component(self):
        with self.assertRaises(ValueError):
            parse_map_string("LII 10 not-a-bus 1")
        with self.assertRaises(ValueError):
            parse_map_string("BU not-a-bus")


if __name__ == "__main__":
    unittest.main()
