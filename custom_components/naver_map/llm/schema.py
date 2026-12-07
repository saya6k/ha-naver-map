"""Shared voluptuous schema pieces for naver_map LLM tool parameters.

Distinct from ``services.POINT_INPUT``: the HA location *selector* accepts a
bare ``dict`` (whatever shape the frontend UI supplies), but an LLM
function-calling schema needs explicit property names so the model knows to
send ``latitude``/``longitude``.
"""

from __future__ import annotations

import voluptuous as vol
from homeassistant.helpers import config_validation as cv

# address and place_id points are resolved by services.async_resolve_named_point,
# so the model needs no separate lookup call first.
POINT_INPUT = vol.Any(
    cv.entity_id,
    vol.Schema(
        {
            vol.Required("latitude"): vol.Coerce(float),
            vol.Required("longitude"): vol.Coerce(float),
        }
    ),
    vol.Schema({vol.Required("address"): cv.string}),
    vol.Schema({vol.Required("place_id"): cv.string}),
)

# How tool descriptions name a POINT_INPUT value.
POINT_HELP = (
    'an entity_id (zone/person/device_tracker), {"latitude", "longitude"}, '
    '{"address": "..."} (a street address or a place/landmark name such as 강남역), '
    'or {"place_id": "..."}'
)
