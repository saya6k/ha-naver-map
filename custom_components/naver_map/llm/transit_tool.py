"""get_transit_arrivals LLM tool."""

from __future__ import annotations

from typing import Any

import voluptuous as vol
from homeassistant.core import HomeAssistant
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers import llm

from custom_components.naver_map.services import (
    ATTR_DIRECTION,
    ATTR_ROUTE_IDS,
    ATTR_STOP_ID,
    ATTR_TYPE,
    TRANSIT_BUS,
    TRANSIT_SUBWAY,
    async_get_transit_arrivals,
)

from .base_tool import BaseNaverTool
from .render import svg_table

_ARRIVALS_ACCENT = "#386de8"


class GetTransitArrivalsTool(BaseNaverTool):
    """Realtime arrivals at the boarding stop of a transit ride."""

    name = "naver_map__get_transit_arrivals"
    title = "Get transit arrivals"
    description = (
        "Get realtime arrivals at a bus stop or subway station. Take type, "
        "stop_id, route_ids, and way (as direction) from a ride in a "
        "naver_map__get_directions transit result; route_ids keeps only those "
        "lines and direction only that way. Each line lists its next vehicles "
        "with remaining_time in seconds; running is false once it has stopped "
        "for the day."
    )
    parameters = vol.Schema(
        {
            vol.Required("type"): vol.In([TRANSIT_BUS, TRANSIT_SUBWAY]),
            vol.Required("stop_id"): cv.string,
            vol.Optional("route_ids"): [cv.string],
            vol.Optional("direction"): vol.In(["up", "down"]),
        }
    )

    async def async_call(
        self,
        hass: HomeAssistant,
        tool_input: llm.ToolInput,
        llm_context: llm.LLMContext,
    ) -> llm.ToolResult:
        args = tool_input.tool_args
        response = await async_get_transit_arrivals(
            self.clients,
            {
                ATTR_TYPE: args["type"],
                ATTR_STOP_ID: args["stop_id"],
                ATTR_ROUTE_IDS: args.get("route_ids"),
                ATTR_DIRECTION: args.get("direction"),
            },
        )
        return self.envelope(
            **response,
            featured_image=_arrivals_card(response["arrivals"]),
            instruction=(
                "A card with the arrivals is already shown. Say briefly when the "
                "next vehicle of the line the user needs arrives."
            ),
        )


def _next_arrival(entry: dict[str, Any]) -> str:
    if not entry["running"]:
        return "운행 종료"
    if not entry["vehicles"]:
        return "정보 없음"
    minutes = entry["vehicles"][0]["remaining_time"] // 60
    return f"{minutes}분 후" if minutes else "곧 도착"


def _arrivals_card(arrivals: list[dict[str, Any]]) -> str:
    """An SVG table of each line's next arrival."""
    return svg_table(
        "실시간 도착",
        ["노선", "방면", "도착"],
        [
            [entry["line"], entry.get("direction") or "-", _next_arrival(entry)]
            for entry in arrivals
        ],
        accent=_ARRIVALS_ACCENT,
        empty_message="도착 정보 없음",
    )
