# 네이버 지도 — Home Assistant 통합

> Home Assistant **2027.1.0b0** 이상이 필요합니다.

[![Built with Claude Code](https://img.shields.io/badge/Built%20with%20Claude%20Code-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/code)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-41BDF5?style=for-the-badge&logo=homeassistant&logoColor=white)](https://www.home-assistant.io/)
[![HACS](https://img.shields.io/badge/HACS-Default-41BDF5?style=for-the-badge&logo=homeassistantcommunitystore&logoColor=white)](https://hacs.xyz/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Shell](https://img.shields.io/badge/Shell-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)](https://www.gnu.org/software/bash/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/saya6k)

NAVER Cloud Platform Maps와 네이버 지도의 웹·내부 API를 기반으로 **장소 검색**, **주변 검색**, **주소 좌표 변환**, **길찾기**(네이버 지도 링크 및 소요시간)를 제공하는 Home Assistant 통합 구성요소입니다. 한국 사용자용으로 제작되었습니다.

> **지도 타일 교체는 지원하지 않습니다.** 경로 패널은 Home Assistant 기본 지도(OpenStreetMap 타일) 위에 그리며, 타일을 교체하거나 HA 프런트엔드 지도를 패치하지 않습니다.

## 기능

- **`search_place`** — 키워드로 장소를 검색해 좌표, 주소, 지도 링크가 포함된 상위 5건의 결과를 반환합니다.
- **`search_nearby`** — 중심 지점(엔티티 또는 좌표) 주변을 카테고리 또는 키워드로 검색해 거리순으로 정렬하며, 각 결과에 `distance` 필드(가능한 경우 네이버 플레이스 `place_id` 포함)를 제공합니다.
- **`geocode_address`** — 주소를 WGS84 좌표로 변환해 가장 일치하는 결과의 지번·도로명 주소, 우편번호, 지도 링크를 반환합니다.
- **`get_place_details`** — 장소의 네이버 플레이스 요약을 제공합니다: 영업 상태, 리뷰 수, 사진, 예약·주문 가능 여부, 장소 링크.
- **`get_transit_arrivals`** — 버스 정류장이나 지하철역의 실시간 도착 정보를 제공합니다(노선별 다음 차량, 남은 시간 및 정류장 수).
- **`get_directions`** — 자동차, 대중교통, 도보, 자전거의 네이버 지도 경로 링크 + 구간별 지점 + 소요시간/도착 예정 시각을 반환합니다. 지점은 엔티티(person / device_tracker / zone / …) 또는 좌표입니다.
- **경로 패널** — 장소를 검색하고 Home Assistant 기본 지도 위에 경로선을 그리며 소요시간, 거리, (대중교통) 환승·요금을 보여 주는 **네이버 지도** 패널입니다.
- **Assist / AI 도구 지원** — 동일한 기능을 AI 기반 대화 에이전트용 LLM 도구 API로도 노출하며, 결과 카드를 시각적으로 표시합니다.
- **한국어·영어** UI 번역을 지원합니다.

<!-- ha-marketplace:exclude-start -->
## 설치 (HACS)

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=saya6k&repository=ha-naver-map&category=integration)

1. HACS → **Naver Map**을 검색합니다.
2. 설치합니다.
3. Home Assistant를 재시작합니다.

## 수동 설치

`custom_components/naver_map/`을 HA 설정 폴더의 `custom_components/`에 복사한 뒤 재시작합니다.
<!-- ha-marketplace:exclude-end -->

## 설정

1. 설정 → 기기 및 서비스 → **통합 구성요소 추가** → "Naver Map"을 검색합니다.
2. 두 종류의 인증 정보를 입력합니다([설정](#설정) 참고). 각 쌍은 1회 호출로 검증합니다.

구성 흐름에서는 NAVER Cloud Platform의 키 한 쌍을 입력받습니다. 항목은 하나만 등록할 수 있으며, 키는 나중에 **재구성**에서 변경할 수 있습니다.

| 인증 정보 | 발급처 | 용도 |
|---|---|---|
| **API Key ID / API Key** | [NAVER Cloud Platform](https://console.ncloud.com/maps/application) → Maps → Application, **Geocoding**과 **Directions 5** 활성화 | `geocode_address`, `get_directions` (자동차) |

그 밖의 기능은 키가 필요 없습니다. 키워드·주변 검색, 대중교통·도보·자전거 길찾기, 플레이스 상세 정보, 실시간 도착은 네이버 지도의 웹(비공식) 엔드포인트를 사용하므로 네이버가 이를 변경하거나 차단하면 동작하지 않을 수 있습니다. 설정 화면에도 동일한 안내와 NCP 콘솔 링크가 표시됩니다.

NCP Maps는 월 무료 제공량이 있는 유료 서비스입니다(작성 시점 기준 예: Directions 5 월 60,000회, Geocoding 월 3,000,000회). 최신 요금은 NCP 콘솔에서 확인하시기 바랍니다. 자동차 길찾기나 주소 변환이 실패하면 [NCP 서비스 상태](https://www.ncloud.com/serviceStatus/)를 확인하시기 바랍니다.

## 경로 패널

통합 구성요소 페이지(**설정** > **기기 및 서비스** > **Naver Map**)의 **네이버 지도 설정** 버튼으로 패널을 엽니다. 각 사용자가 직접 추가하기 전까지는 누구의 사이드바에도 나타나지 않습니다. 관리자뿐 아니라 모든 사용자가 패널의 **설정** 탭에서 **네이버 지도를 내 사이드바에 고정**을 켜거나 Home Assistant의 **사이드바 편집**을 사용해 **네이버 지도** 항목(시스템 언어가 한국어가 아닌 경우 **Naver Map**)을 추가할 수 있습니다. 패널이 열려 있는 동안에는 Home Assistant 사이드바가 접히며, 패널 탭 줄 아래쪽(휴대폰에서는 오른쪽 위)의 Home Assistant 아이콘으로 열 수 있습니다. 탭은 세 개이며 **설정** 탭이 별도로 있습니다.

<table>
  <tr>
    <th>장소 검색</th>
    <th>길찾기</th>
  </tr>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/saya6k/ha-naver-map/main/docs/images/panel-place.png" alt="장소 검색 탭: 경복궁 검색 결과와 선택한 장소의 사진, 영업 상태, 리뷰 수, 출발/도착/저장 버튼이 지도에 표시된 화면"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/saya6k/ha-naver-map/main/docs/images/panel-transit.png" alt="길찾기 탭: 집에서 경복궁까지의 대중교통 경로와 소요시간, 요금, 노선 색상 막대, 실시간 도착 정보 및 지도에 그려진 경로선"></td>
  </tr>
</table>

패널은 지도만 보이는 상태로 열립니다. 탭을 누르면 열리고, 열린 탭을 다시 누르면 접힙니다(경로선 등 지도에 표시된 내용은 유지됩니다). 휴대폰 폭에서는 탭이 조작부만 들어갈 높이의 하단 시트로 열리고, 결과가 나오면 높아지며, 끌어서 더 키우거나 아래로 내려 접을 수 있습니다. 태블릿과 데스크톱에서는 지도 옆에 사이드 패널로 열립니다.

**장소 검색** — 장소를 검색하거나 카테고리(음식점, 카페, 편의점, 약국 등)를 누르면 내 위치(내 person 위치, 없으면 집) 반경 1 km 안의 장소를 나열합니다. 모든 결과는 거리와 함께 지도에 표시됩니다. 결과를 선택하면 해당 위치로 확대하고 네이버 플레이스 요약(사진, 영업 상태, 리뷰 수, 예약·주문 가능 여부)을 보여 주며, 네이버 지도에서 열거나 **출발** / **도착**으로 **길찾기** 탭에 보낼 수 있습니다.

**저장** — Home Assistant 사용자별로 따로 보관되는 개인 즐겨찾기입니다(기기 간 동기화되며 관리자 권한이 필요 없습니다). 검색 결과에서 **저장**을 누르고, 즐겨찾기를 눌러 네이버 플레이스 요약을 보거나 출발지·도착지로 사용할 수 있습니다(길찾기 탭의 지점 선택 목록에도 즐겨찾기가 표시됩니다). Home Assistant 구역(zone)도 같은 목록에 나타납니다. **편집**을 눌러 폴더를 만들고, ≡를 끌어 폴더에 넣거나 순서를 바꾸며, 폴더 메뉴로 이동하고, 이름을 바꾸거나 삭제할 수 있습니다. 구역의 이름 변경 또는 삭제는 모든 사용자에게 적용되므로 관리자만 가능하며, 관리자는 즐겨찾기를 자동화와 `get_directions`에 사용할 수 있는 수동(passive) 구역(재실 감지에서는 무시됨)으로 전환할 수도 있습니다.

**길찾기**

1. **출발**과 **도착**을 지정합니다: 장소를 검색해 결과를 고르거나, person / zone / device_tracker 엔티티를 선택하거나, **지도에서 선택**을 누른 뒤 지도를 클릭합니다. 바꾸기 버튼으로 출발과 도착을 맞바꿀 수 있습니다.
2. **자동차**, **대중교통**, **도보**, **자전거** 중 하나를 선택합니다.
3. 지도에 경로선이 그려지고 소요시간, 거리, 도착 예정 시각(대중교통의 경우 환승과 요금 포함)이 표시되며, 링크를 통해 네이버 지도에서 동일한 경로를 열 수 있습니다. 마커를 끌어 지점을 조정하면 잠시 후 경로를 다시 조회합니다.
4. **대중교통**은 네이버가 제안하는 모든 경로를 **최적**, **최소시간**, **최소환승**, **최소도보** 표시와 함께 나열하며, 버스/지하철 필터, 정렬, 시각, 환승 횟수, 도보 시간, 요금, 노선 색 막대를 제공합니다. 선택한 경로는 지도에 그려지고 각 승차 구간(노선, 방면, 승·하차 정류장, 정류장 수, 시각, 새로고침 버튼이 있는 승차 정류장의 **실시간 도착**)과 도보 구간을 보여 줍니다.
5. **자동차**는 최적, 최소시간, 무료도로 경로를 제공하며(Directions 5 1회 호출) 각각 통행료와 유류비가 표시됩니다. 선택한 경로는 지도에 그려지고 회전 안내 단계가 표시됩니다. 도보와 자전거의 **상세 경로**에서도 회전 안내 단계를 확인할 수 있습니다.

지도는 브라우저가 위치를 공유하면 현재 위치(파란 점)에서 열립니다. 이를 위해서는 Home Assistant가 HTTPS로 연결되어 있어야 하고 위치 권한이 필요하며, Android 컴패니언 앱의 웹뷰에서는 위치를 공유하지 않습니다. 그렇지 않으면 내 person 위치에서, 그마저 없으면 집에서 열립니다. 위치 버튼으로 지도를 다시 가운데로 맞추며, 카테고리 바로가기도 같은 지점을 기준으로 검색합니다.

휴대폰과 태블릿(Home Assistant 컴패니언 앱 포함)에서는 네이버 지도 링크가 네이버 지도 앱으로 열리며, Android에서 앱이 설치되어 있지 않으면 Play 스토어가 열립니다. 데스크톱에서는 map.naver.com이 열립니다.

경로선을 읽을 수 없는 경우 패널은 지점 사이를 직선으로 연결합니다. 패널 문구는 사용자 언어(한국어 또는 영어)를 따릅니다.

## 서비스

모든 서비스는 응답을 반환하므로 `response_variable`로 받으시기 바랍니다.

### `naver_map.search_place`

네이버 지도 앱과 마찬가지로 `near`(엔티티 또는 좌표, 기본값: 집) 근처의 장소가 먼저 나옵니다.

```yaml
action: naver_map.search_place
data:
  query: 네이버 그린팩토리
  near: person.me                   # 선택 사항; 기본값은 집
response_variable: found
# found.results[]: place_name / latitude / longitude / distance(m) / address /
#                  road_address / map_url / category_name / place_id 또는 place_url
```

### `naver_map.search_nearby`

중심 지점 주변을 카테고리 **또는** 키워드(둘 중 정확히 하나)로 검색합니다. 각 결과에는 `distance`(미터)가 포함됩니다.

```yaml
# 집 반경 1 km 안의 카페
action: naver_map.search_nearby
data:
  center: zone.home
  category: cafe       # 아래 목록에서 선택
  radius: 1000
response_variable: cafes
```

```yaml
# 좌표 주변 키워드 검색
action: naver_map.search_nearby
data:
  center:
    latitude: 37.5665
    longitude: 126.978
  query: 스타벅스
  radius: 500
response_variable: nearby
```

카테고리(총 18종): `cafe`, `restaurant`, `convenience_store`, `supermarket`, `hospital`, `pharmacy`, `subway_station`, `bank`, `gas_station`, `parking`, `academy`, `school`, `daycare`, `cultural_facility`, `real_estate`, `public_institution`, `tourist_attraction`, `accommodation`. UI에서는 현지화된 이름(카페, 맛집, …)으로 표시되며, 각각 한국어 키워드로 검색됩니다.

동작 방식: 네이버 지도의 (비공개) 자동완성에 중심 좌표 주변의 키워드를 질의해 `place_id`가 있는 장소를 **최대 10건** 받아오고, `radius` 밖의 결과는 제외합니다. 조회가 실패(예: 차단)하면 오류가 발생합니다.

### `naver_map.geocode_address`

주소를 좌표로 변환합니다. 가장 일치하는 단일 결과를 반환하며, 주소를 찾지 못하면 오류가 발생합니다.

```yaml
action: naver_map.geocode_address
data:
  query: 경기도 성남시 분당구 불정로 6
response_variable: geo
# geo: latitude / longitude / address(지번) / road_address / zone_no / map_url
```

### `naver_map.get_place_details`

장소 이름(올바른 지점을 고르기 위한 기준 지점과 함께) 또는 장소 ID로 네이버 플레이스 요약을 조회합니다. 네이버 지도의 비공개 웹 API를 사용하는 최선 노력(best effort) 기능입니다.

```yaml
action: naver_map.get_place_details
data:
  query: 스타벅스 강남R점            # … 또는 place_id: "1086067689"
  near:                             # 선택 사항; 기본값은 집
    latitude: 37.4979
    longitude: 127.0276
response_variable: place
# place: place_id / place_name / category / address / road_address / latitude / longitude /
#        business_hours (영업 상태) / visitor_review_count / blog_review_count / images[] /
#        booking / order / delivery / naver_pay / place_url
```

### `naver_map.get_transit_arrivals`

버스 정류장 또는 지하철역(역 ID는 노선별)의 실시간 도착 정보를 조회합니다. ID는 `get_directions` 대중교통 단계(`stop_id`, `route_ids`, `way`)에서 가져옵니다. 네이버 지도의 비공개 웹 API를 사용하는 최선 노력(best effort) 기능입니다.

```yaml
action: naver_map.get_transit_arrivals
data:
  type: bus                         # bus | subway
  stop_id: "106041"
  route_ids: ["6025"]               # 선택 사항: 이 노선만 표시
  # direction: up                   # 지하철 전용: up | down
response_variable: realtime
# realtime.arrivals[]: route_id / line / color / direction / running / (지하철) way /
#   vehicles[]: arrival_time / remaining_time(초) / (버스) remaining_stops / congestion /
#               low_floor / (지하철) headsign / express / last
```

### `naver_map.get_directions`

```yaml
action: naver_map.get_directions
data:
  origin: person.me                 # 엔티티 …
  destination:                      # … 또는 좌표
    latitude: 37.3595
    longitude: 127.1052
  waypoints:                        # 선택 사항, 최대 5개
    - zone.office
  mode: car                         # car | transit | walk | bicycle
  include_geometry: false           # true면 경로선을 geometry로 추가
  include_steps: false              # true면 회전 안내 / 승차 구간을 steps로 추가
  include_alternatives: false       # 자동차/대중교통: true면 제안된 모든 경로를 나열
response_variable: route
# route: route_url / mode / duration(초) / distance(m) / arrival_time / legs[]
#        (include_geometry 시 + geometry: [[latitude, longitude], …] 또는 null)
#        (include_steps 시 + steps: [{instruction, distance, duration, …}] 또는 null;
#         대중교통 단계는 type, lines, color, headsign, from, to, stops, times 및
#         get_transit_arrivals용 stop_id / route_ids / way 추가)
#        (include_alternatives 시 + alternatives — 자동차: [{duration, distance, arrival_time,
#         toll_fare, fuel_price, labels (best/minimum_duration/toll_free), …}], 대중교통:
#         [{duration, distance, transfers, fare, walking_duration, departure_time,
#         arrival_time, vehicle_types, labels, …}])
```

전체 필드는 `custom_components/naver_map/services.yaml`을 참고하시기 바랍니다.

## Assist 지원

동일한 기능이 LLM 도구 API(`naver_map__search_place`, `naver_map__search_nearby`, `naver_map__geocode_address`, `naver_map__get_directions`, `naver_map__get_place_details`, 대중교통 승차 정류장의 실시간 도착 정보를 제공하는 `naver_map__get_transit_arrivals`, 요청한 사용자가 패널에 저장한 장소를 조회하는 `naver_map__get_saved_places` — "자주 가는 카페까지 얼마나 걸려?" 같은 질문 가능)로도 등록되어 있어 AI 기반 Assist 파이프라인(예: Google Generative AI Conversation, OpenAI Conversation)이 자연어로 호출할 수 있습니다. 대화 에이전트 옵션의 노출된 LLM API에서 **Naver Map**을 선택해 활성화하시기 바랍니다. 결과(장소, 주변 장소, 장소 상세, 주소, 경로, 저장된 장소)는 카드를 지원하는 Assist 화면(예: 음성 위성 대시보드)에서 시각 카드로도 렌더링됩니다.

액션과 달리 LLM 도구는 지점(출발지, 도착지, 경유지, 주변 검색 중심, `near`)을 `{"address": "..."}`(도로명 주소 또는 강남역 같은 장소 이름으로, 지오코딩하거나 실패 시 집 주변에서 일치하는 장소를 찾음) 또는 `{"place_id": "..."}` 형태로도 받을 수 있어 에이전트가 먼저 별도의 조회를 할 필요가 없습니다. `naver_map__get_directions`는 요청 시 대안 경로를 나열할 수 있으며, 대중교통의 경우 각 승차 구간의 노선과 승차 정류장 이름을 안내합니다.

저장된 장소는 Home Assistant 사용자별로 관리되므로 음성 위성과 같이 로그인한 사용자가 없는 요청에서는 `naver_map__get_saved_places`가 아무것도 반환하지 않습니다. 구역(zone)은 엔티티이므로 이러한 환경에서도 그대로 사용할 수 있습니다.

MCP 클라이언트는 대화 에이전트에 설정된 API 목록과 무관하게 `/api/mcp/naver_map`(관리자 범위 토큰 필요)을 통해 API에 직접 접근할 수도 있습니다.

## 참고 및 제한 사항

- **자동차 소요시간**은 NCP Directions 5(공식)에서 가져옵니다. **대중교통, 도보, 자전거** 소요시간은 네이버 지도의 비공개 내부 경로 API에서 가져오며 변경되거나 차단될 수 있습니다. 실패 시 `duration` / `distance` / `arrival_time`은 `null`로 대체되지만 경로 링크(`route_url`)는 항상 반환됩니다.
- **장소 상세 정보**는 네이버 지도의 비공개 웹 API에서 가져옵니다(전체 장소 검색은 CAPTCHA로 보호되어 사용하지 않습니다). 네이버가 연속 요청을 제한하므로 요약은 1시간 동안 캐시되며, 메뉴, 전체 영업시간, 전화번호, 리뷰 본문은 제공되지 않습니다.
- **`mode: transit`**은 경유지를 지원하지 않으며 응답에 `transfers`와 `fare`가 추가됩니다.
- **경유지가 있는 `mode: bicycle`**은 링크만 제공합니다(소요시간 `null`).
- **경로선과 세부 단계**는 소요시간과 동일한 조회에서 가져오므로 같은 제한 사항을 공유하며 각각 독립적으로 `null`이 될 수 있습니다.
- **경로 패널**: 자동차 모드에서 경로가 바뀔 때마다 유료 NCP API인 Directions 5를 호출합니다. 마커 드래그는 디바운스 처리되며 자동으로 반복 조회하지 않습니다. 패널 URL을 직접 열면 프런트엔드 내부 기능을 통해 Home Assistant의 지도 구성요소를 불러오므로 프런트엔드 업데이트로 동작이 깨질 수 있으며, 이 경우 지도 대신 안내 문구를 표시합니다.
- **지도 타일 교체 없음** — 상단의 안내를 참고하시기 바랍니다.

<!-- ha-marketplace:exclude-start -->
## 개발

실제 Home Assistant 설치 환경에서 테스트할 수 있는 devcontainer가 제공됩니다. Dev Containers 확장이 설치된 VS Code에서 폴더를 열고 다음을 실행합니다:

```bash
scripts/develop
```

HA는 컨테이너 내부에서 8123 포트를 바인딩하며, 호스트 네트워크에서 실행 중인 운영 HA와 구분되도록 컨테이너 호스트명은 `ha-naver-map-dev`로 설정되어 있습니다. 린트 및 테스트 모음은 `scripts/test`로 실행합니다.
<!-- ha-marketplace:exclude-end -->

## 라이선스

[MIT](LICENSE)
