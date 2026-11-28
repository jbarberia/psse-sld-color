from psse_sld_color import SLDColorer, get_influence_buses

colorer = SLDColorer()

# paint generators red
generators = colorer.list_sld_components(component_type="ME")
for generator in generators:    
    colorer.color_component(
        generator.map_string,
        color=(255, 0, 0)
    )

# filter by type or color
components = colorer.list_sld_components(component_type="ME")
components = colorer.list_sld_components(color=(255, 0, 0))

# color by bus influence
seed_buses = [2272, 2356, 2228, 2298]
influence_buses = get_influence_buses(seed_buses, levels=2)

colorer.color_by_buses(
    influence_buses,
    color=(255, 0, 0),
    equipment_types=("BU", "LII", "TR", "T3"),
)

# color individual components by map string
colorer.color_component("BU 10", color=(0, 255, 0))
colorer.color_component("T3   2050   2410   2861 1", color=(0, 255, 0))

colorer.color_by_buses(
    [10],
    color=(255, 0, 0),
    equipment_types=("BU", "LII", "TR", "T3"),
)
