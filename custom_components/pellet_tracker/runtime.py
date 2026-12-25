"""Read the stove's operating time since its last counter reset."""

from math import isfinite


def runtime_hours(hass, settings):
    entity_id = settings.get("cleaning_hours_entity")
    state = hass.states.get(entity_id) if entity_id else None
    if state is None:
        return None
    unit = state.attributes.get("unit_of_measurement")
    factor = {None: 1, "h": 1, "min": 1 / 60, "s": 1 / 3600, "d": 24}.get(unit)
    if factor is None:
        return None
    try:
        hours = float(state.state) * factor
    except (ValueError, TypeError):
        return None
    return hours if isfinite(hours) and hours >= 0 else None
