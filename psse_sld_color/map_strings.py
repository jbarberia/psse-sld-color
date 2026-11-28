from collections import namedtuple


COMPONENT_CATEGORIES = {
    "BU": "bus",
    "FXS": "facts",
    "LII": "line",
    "LO": "load",
    "ME": "generator",
    "SWS": "switch",
    "SYS": "system",
    "T3": "transformer",
    "TR": "transformer",
}
BUS_COMPONENT_TYPES = ("BU", "SWS")
SUPPORTED_COMPONENT_TYPES = tuple(COMPONENT_CATEGORIES.keys())

Equipment = namedtuple(
    "Equipment",
    ("map_string", "component_type", "buses", "category"),
)


def parse_map_string(map_string):
    """Parse a supported PSSE SLD map string, or return None if unsupported."""
    tokens = map_string.split()
    if not tokens:
        return None

    component_type = tokens[0].upper()
    if component_type not in COMPONENT_CATEGORIES:
        return None

    if component_type in BUS_COMPONENT_TYPES:
        if len(tokens) < 2:
            raise ValueError("Map string for %s has no bus number" % component_type)
        bus_tokens = tokens[1:2]
    else:
        if len(tokens) < 3:
            raise ValueError("Map string for %s has no bus fields" % component_type)
        bus_tokens = tokens[1:-1]

    try:
        buses = tuple(int(token) for token in bus_tokens)
    except ValueError:
        raise ValueError("Map string for %s contains a non-integer bus" % component_type)

    if not buses:
        raise ValueError("Map string for %s has no bus fields" % component_type)

    return Equipment(
        " ".join(tokens),
        component_type,
        buses,
        COMPONENT_CATEGORIES[component_type],
    )
