"""Constants for the naver_map LLM API tools."""

from __future__ import annotations

SOURCE = "naver_map"

API_PROMPT = (
    "You can use these tools to search places and get directions in Korea via "
    "Naver Map. Use naver_map__search_place for a keyword search, ranked "
    "around near (default home; pass the user's person when they ask for "
    "something near them). Use naver_map__search_nearby to search around a "
    "specific center point, passing exactly one of category or query. Use "
    "naver_map__geocode_address to convert an address string to coordinates. "
    "Use naver_map__get_directions for a route between an origin and "
    "destination, with optional waypoints in order; pick mode 'car', "
    "'transit' (public transit), 'walk', or 'bicycle'. A point (origin, "
    "destination, waypoint, center, near) is an entity_id, a "
    'latitude/longitude, {"address": "..."} for a street address or a '
    'place/landmark name, or {"place_id": "..."}; pass named places as an '
    "address directly instead of searching for them first. If the user gave "
    "no origin or destination and you can't tell it from context, ask. "
    '"How far is A from B?" goes from B to A. Routes leave now; '
    "duration/distance/arrival_time may be null when the best-effort route "
    "lookup fails — the route_url link is still valid; when nothing came "
    "back, say so instead of guessing. Report only what the tools return: "
    "don't invent turns, lines, stations, or transfers. For a transit route, "
    "naver_map__get_transit_arrivals gives realtime arrivals at a ride's "
    "boarding stop. "
    'When the user refers to one of their own places ("my favorite cafe", '
    "a folder name), call naver_map__get_saved_places first and use its "
    "coordinates or entity_id. Use naver_map__get_place_details (by place_id, "
    "or query near a point) for opening status, reviews, and photos. "
    "Cards are already shown for search/nearby results, so keep narration "
    "brief."
)
