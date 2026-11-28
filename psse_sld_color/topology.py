from .psse import _get_psspy


def get_influence_buses(buses, levels, psspy_module=None):
    """Return unique buses reachable within ``levels`` PSSE branch steps."""
    if levels < 0:
        raise ValueError("levels must be non-negative")
    if psspy_module is None:
        psspy_module = _get_psspy()

    roots = []
    seen = set()
    for bus in buses:
        bus = int(bus)
        if bus not in seen:
            roots.append(bus)
            seen.add(bus)

    result = list(roots)
    frontier = list(roots)

    for unused_level in range(levels):
        next_frontier = []
        for bus in frontier:
            ierr = psspy_module.inibrn(bus, 2)
            if ierr != 0:
                raise RuntimeError(
                    "PSSE inibrn failed for bus %s (ierr=%s)" % (bus, ierr)
                )

            while True:
                ierr, jbus, kbus, circuit_id = psspy_module.nxtbrn3(bus)
                if ierr != 0:
                    break
                for neighbor in (jbus, kbus):
                    neighbor = int(neighbor)
                    if neighbor != 0 and neighbor not in seen:
                        seen.add(neighbor)
                        result.append(neighbor)
                        next_frontier.append(neighbor)
        frontier = next_frontier
        if not frontier:
            break

    return result
