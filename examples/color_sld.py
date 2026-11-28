from psse_sld_color import SLDColorer, get_influence_buses




colorer = SLDColorer()
generators = colorer.list_sld_components(component_type="ME")
for generator in generators:
    print("{} | buses {}".format(generator.map_string, generator.buses))

seed_buses = [2272, 2356, 2228, 2298]
influence_buses = get_influence_buses(seed_buses, levels=2)

colorer.color_by_buses(
    influence_buses,
    color=(255, 0, 0),
    equipment_types=("BU", "LII", "TR", "T3"),
)

colorer.color_component("BU 2272", color=(0, 255, 0))
colorer.color_component("T3   2050   2410   2861 1", color=(0, 255, 0))
