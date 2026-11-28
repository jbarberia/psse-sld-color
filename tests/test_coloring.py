import unittest

from psse_sld_color.coloring import SLDColorer


class FakeComponent(object):
    def __init__(self, map_string, links=None):
        self.map_string = map_string
        self.links = list(links or [])
        self.color = None
        self.update_count = 0

    def GetMapString(self):
        return self.map_string

    def GetLinks(self):
        return self.links

    def SetColor(self, color):
        self.color = color

    def Update(self):
        self.update_count += 1


class FakeDiagram(object):
    def __init__(self, components):
        self.components = components

    def GetComponents(self):
        return self.components


class FakeDocument(object):
    def __init__(self, diagram):
        self.diagram = diagram

    def GetDiagram(self):
        return self.diagram


class FakeSlider(object):
    def __init__(self, components):
        self.document = FakeDocument(FakeDiagram(components))

    def GetActiveDocument(self):
        return self.document

    @staticmethod
    def RGB(red, green, blue):
        return red, green, blue


class SLDColorerTests(unittest.TestCase):
    def test_lists_sld_components_filtered_by_type(self):
        generator_a = FakeComponent("ME 10 1")
        line = FakeComponent("LII 10 20 1")
        generator_b = FakeComponent("ME 30 1")
        colorer = SLDColorer(
            FakeSlider([generator_a, line, generator_b, FakeComponent("UNKNOWN")])
        )

        generators = colorer.list_sld_components(component_type="ME")

        self.assertEqual(
            [generator.map_string for generator in generators],
            ["ME 10 1", "ME 30 1"],
        )
        self.assertEqual([generator.buses for generator in generators], [(10,), (30,)])
        self.assertEqual([generator.category for generator in generators], ["generator"] * 2)

    def test_lists_all_supported_components_without_filter(self):
        colorer = SLDColorer(
            FakeSlider([FakeComponent("ME 10 1"), FakeComponent("BU 20")])
        )

        equipment = colorer.list_sld_components()

        self.assertEqual([item.component_type for item in equipment], ["ME", "BU"])

    def test_lists_sld_components_filtered_by_color(self):
        # FakeComponent doesn't implement GetColor in its base, add it locally
        class ColorableComponent(FakeComponent):
            def __init__(self, map_string, color):
                super(ColorableComponent, self).__init__(map_string)
                self.color = color

            def GetColor(self):
                return self.color

        red = (255, 0, 0)
        blue = (0, 0, 255)
        colorer = SLDColorer(
            FakeSlider(
                [
                    ColorableComponent("ME 10 1", red),
                    ColorableComponent("BU 20", blue),
                ]
            )
        )

        red_items = colorer.list_sld_components(color=red)
        self.assertEqual([i.component_type for i in red_items], ["ME"])

        all_items = colorer.list_sld_components()
        self.assertEqual(len(all_items), 2)

    def test_rejects_unknown_component_type_in_list(self):
        colorer = SLDColorer(FakeSlider([]))

        with self.assertRaises(ValueError):
            colorer.list_sld_components(component_type="UNKNOWN")

    def test_filters_by_equipment_type_and_colors_linked_objects(self):
        link = FakeComponent("link")
        line = FakeComponent("LII 10 20 1", [link])
        transformer = FakeComponent("TR 20 30 1")
        colorer = SLDColorer(FakeSlider([line, transformer]))

        count = colorer.color_by_buses(
            [10], color=(1, 2, 3), equipment_types=("LII",)
        )

        self.assertEqual(count, 1)
        self.assertEqual(line.color, (1, 2, 3))
        self.assertEqual(link.color, (1, 2, 3))
        self.assertIsNone(transformer.color)

    def test_colors_only_the_exact_map_string(self):
        first = FakeComponent("LII 10 20 1")
        second = FakeComponent("LII 10 20 2")
        colorer = SLDColorer(FakeSlider([first, second]))

        count = colorer.color_component("LII 10 20 2", (4, 5, 6))

        self.assertEqual(count, 1)
        self.assertIsNone(first.color)
        self.assertEqual(second.color, (4, 5, 6))

    def test_rejects_ambiguous_exact_selection(self):
        components = [FakeComponent("LII 10 20 1") for unused in range(2)]
        colorer = SLDColorer(FakeSlider(components))

        with self.assertRaises(RuntimeError):
            colorer.color_component("LII 10 20 1")

    def test_rejects_unknown_equipment_filter(self):
        colorer = SLDColorer(FakeSlider([]))

        with self.assertRaises(ValueError):
            colorer.color_by_buses([10], equipment_types=("UNKNOWN",))


if __name__ == "__main__":
    unittest.main()
