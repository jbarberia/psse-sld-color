from .map_strings import SUPPORTED_COMPONENT_TYPES, parse_map_string
from .psse import _get_slider


class SLDColorer(object):
    """Color components in the active PSSE SLD document."""

    def __init__(self, slider_module=None):
        if slider_module is None:
            slider_module = _get_slider()
        self._slider = slider_module

    def _components(self):
        document = self._slider.GetActiveDocument()
        return document.GetDiagram().GetComponents()

    def list_sld_components(self, component_type=None, color=None):
        """List parsed SLD equipment, optionally filtered by PSSE type and color."""
        selected_type = None
        if component_type is not None:
            selected_type = str(component_type).upper()
            if selected_type not in SUPPORTED_COMPONENT_TYPES:
                raise ValueError("Unsupported equipment type: %s" % selected_type)

        equipment_list = []
        for component in self._components():
            equipment = parse_map_string(component.GetMapString())
            if equipment is None:
                continue
            if selected_type is None or equipment.component_type == selected_type:
                if color is None or component.GetColor() == self._slider.RGB(*color):
                    equipment_list.append(equipment)
        return equipment_list

    def _set_component_color(self, component, color):
        component.SetColor(color)
        component.Update()

        if hasattr(component, "GetLinks"):
            for link in component.GetLinks():
                link.SetColor(color)
                link.Update()

    def color_by_buses(self, buses, color=(255, 0, 0), equipment_types=None):
        """Color components touching any bus, optionally limited to PSSE type codes."""
        selected_buses = set(int(bus) for bus in buses)
        selected_types = None
        if equipment_types is not None:
            selected_types = set(str(kind).upper() for kind in equipment_types)
            unsupported = selected_types.difference(SUPPORTED_COMPONENT_TYPES)
            if unsupported:
                raise ValueError(
                    "Unsupported equipment type(s): %s"
                    % ", ".join(sorted(unsupported))
                )

        psse_color = self._slider.RGB(*color)
        colored = 0
        for component in self._components():
            equipment = parse_map_string(component.GetMapString())
            if equipment is None:
                continue
            if selected_types is not None and equipment.component_type not in selected_types:
                continue
            if selected_buses.intersection(equipment.buses):
                self._set_component_color(component, psse_color)
                colored += 1
        return colored

    def color_component(self, map_string, color=(255, 0, 0)):
        """Color exactly one component identified by its complete map string."""
        target = parse_map_string(map_string)
        if target is None:
            raise ValueError("Unsupported or empty component map string")

        matches = []
        for component in self._components():
            equipment = parse_map_string(component.GetMapString())
            if equipment is not None and equipment.map_string == target.map_string:
                matches.append(component)

        if not matches:
            raise LookupError("No SLD component matches %r" % target.map_string)
        if len(matches) > 1:
            raise RuntimeError(
                "Map string %r matches multiple SLD components" % target.map_string
            )

        self._set_component_color(matches[0], self._slider.RGB(*color))
        return 1
