import unittest

from psse_sld_color.topology import get_influence_buses


class FakePSSE(object):
    def __init__(self, branches, initialization_error=0):
        self.branches = branches
        self.initialization_error = initialization_error
        self.current_bus = None
        self.position = 0

    def inibrn(self, bus, flag):
        if self.initialization_error:
            return self.initialization_error
        self.current_bus = bus
        self.position = 0
        return 0

    def nxtbrn3(self, bus):
        neighbors = self.branches.get(bus, [])
        if self.position >= len(neighbors):
            return 1, 0, 0, ""
        jbus, kbus = neighbors[self.position]
        self.position += 1
        return 0, jbus, kbus, "1"


class GetInfluenceBusesTests(unittest.TestCase):
    def test_walks_unique_neighbors_to_requested_depth(self):
        psse = FakePSSE(
            {
                1: [(2, 0), (3, 0)],
                2: [(1, 0), (3, 0), (4, 0)],
                3: [(1, 0), (2, 0)],
                4: [(2, 0), (5, 0)],
            }
        )

        self.assertEqual(
            get_influence_buses([1, 1], 2, psspy_module=psse),
            [1, 2, 3, 4],
        )

    def test_zero_levels_returns_unique_starting_buses(self):
        self.assertEqual(
            get_influence_buses([5, 5, 6], 0, psspy_module=FakePSSE({})),
            [5, 6],
        )

    def test_rejects_negative_levels_and_psse_initialization_errors(self):
        with self.assertRaises(ValueError):
            get_influence_buses([1], -1, psspy_module=FakePSSE({}))
        with self.assertRaises(RuntimeError):
            get_influence_buses(
                [1], 1, psspy_module=FakePSSE({}, initialization_error=2)
            )


if __name__ == "__main__":
    unittest.main()
