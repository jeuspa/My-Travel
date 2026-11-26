# 나의 여행 Planner

버킷리스트 "한달살기 세계여행"을 위한 개인 여행 플래너입니다. claude.ai 아티팩트로 게시되어 있고, 이 저장소는 그 소스를 보관합니다.

- `travel-planner/index.html` — 앱 화면 (홈 · 여정 · 최저가 · 맛집 · 더보기)
- `travel-planner/bucket-list.txt` — 구글 지도 리스트 원본
- `travel-planner/photo-fetch/` — 여행지 사진(Wikimedia Commons) 수집 스크립트

## 단계
1. 여행 계획 + 예상 경비
2. 다음 여행지 항공권·한 달 숙소 최저가
3. 현지 맛집 지도 (관광객 덜 몰리는 로컬 맛집, 담기, Claude 추가 추천)
4. 휴대폰용 다듬기

맛집 데이터는 아티팩트 DB의 `food` 컬렉션(`<여행지id>__<이름>`), 지도 섬 윤곽은 `maps/<여행지id>`(geoBoundaries, CC BY 4.0)에 있습니다.
