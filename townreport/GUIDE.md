# 동네성적표(townreport) 매일 제작 가이드

인스타 계정 동네성적표(@townreport): 서울·경기 행정동 하나를 골라 교통·학군·생활·자연·개발 5과목 성적표를 8장으로 만들어 음악을 입힌 릴스로 올린다.

## 준비
1. 이 저장소의 `townreport/tools/*` 를 `/home/claude/dongne/` 에 복사하고 `mkdir -p /home/claude/dongne/{data,build,out,episodes}`.
2. 행정동 경계: `curl -sSL -o /home/claude/dongne/data/dong.json https://raw.githubusercontent.com/vuski/admdongkor/master/ver20230701/HangJeongDong_ver20230701.geojson` (약 35MB). 새 동(옥정2동 등)이 없으면 `ver20250701` 판을 data/dong2025.json 으로 받고 `DONG_JSON=/home/claude/dongne/data/dong2025.json` 을 붙여 렌더링한다.
3. 한글 폰트는 `/usr/share/fonts/opentype/noto/NotoSansCJK-*.ttc` (없으면 `apt-get install -y fonts-noto-cjk`). Python 패키지: Pillow, numpy.
4. 지도는 OpenStreetMap 타일(tile.openstreetmap.org)을 basemap.py 가 받아 캐시한다. 역 좌표는 `python3 geocode.py 역이름` (Nominatim). 결과의 display_name 에 해당 동/구가 들어 있는지 확인한다.

## 동네 고르기 (사용자가 2026-11-09 에 정한 규칙)
제작 당일 가장 이슈가 되는 곳 위주로 고르고, 지역은 섞는다.
1. 이슈 찾기: WebSearch 로 최근 2주 안의 서울·경기 동네 뉴스를 먼저 찾는다(재개발·재건축, GTX·지하철 개통, 대형 청약, 신도시, 대형 시설 개장 등 3~5번). 실제로 연 기사에 있는 이슈만 인정하고, 후보를 이슈가 큰 순서로 적는다. 사고·범죄·재난으로 화제가 된 곳은 고르지 않는다.
2. 섞기: 같은 구/시는 used.txt 최근 10줄에 있으면 고르지 않는다. 같은 동 재사용은 언제나 금지. 서울과 경기를 번갈아 고른다(used.txt 마지막 줄의 반대 지역부터, a 와 b 도 서로 다른 지역). 경기는 시를 넓게 돌린다(수원, 시흥, 평택, 김포, 파주처럼).
3. 이슈 후보 중 2번을 통과한 가장 큰 곳을 고른다. 없으면 많이 검색되는 동네(역세권, 신도시, 재개발, 학군지)로 채운다.
4. 1장 문구(hook)와 캡션 둘째 줄에 그 이슈를 넣되, 기사로 확인한 사실만 쓴다. 미확정이면 "추진", "검토"로 정확히 쓴다.
- 이름은 dong.json 의 adm_nm 과 정확히 같아야 한다(예: "서울특별시 동작구 흑석동", "경기도 구리시 갈매동"). 경계가 너무 넓거나(수 km) 산·하천만 있는 동은 피한다.
- 다음 EP 번호 = used.txt 의 가장 큰 번호 + 1.

## 리서치 규칙
- WebSearch/WebFetch 로 6~10번 찾아본다(교통, 학교, 생활시설, 공원, 개발계획, 단점). 실제로 연 자료에 있는 사실만 쓰고, 출처를 기록한다.
- 아파트 시세, 가격, "오른다/사라" 같은 투자 권유 표현은 쓰지 않는다. 개발 호재는 확정/추진/검토 단계를 정확히 구분하고, 미확정이면 "단, 아직 확정 아님"을 넣는다.
- 행정동 경계 밖 시설은 "인근"으로 쓴다. 확실하지 않으면 빼거나 일반 표현으로 쓴다.
- 등급: A+ A A- B+ B B- C 중에서. 매번 다 높게 주지 말고 단점이 있으면 깎는다. 감점 요인 2개는 꼭 쓴다.

## 에피소드 파일
`tools/episodes/ep01_gongdeok.json` 형식을 그대로 따른다. 각 과목 lines 3줄(한 줄 22자 안팎, 세 번째 줄은 아쉬운 점이면 "단, " 으로 시작), sub 한 줄 평 18자 안팎. pins 에 대표 역 1개.

## 렌더링과 확인
- `cd /home/claude/dongne && python3 carousel.py episodes/epNN_이름.json out/epNN` → 01~08.jpg (1080x1350).
- 8장을 축소 합본으로 만들어 직접 보고 글자 넘침, 지도 경계 잘림, 핀 위치를 확인하고 고친다.

## 형식: 릴스 (음악)
사용자가 2026-11-09 저녁에, 팔로워가 적은 초기에 노출이 더 나오는 릴스로 바꾸기로 했다(2026-11-10 부터, 점심 a·저녁 b 모두). 이전의 "사진 캐러셀만" 결정을 대체한다.
8장을 렌더링한 뒤 `cd /home/claude/dongne && python3 slideshow.py out/epNN out/epNN_reel.mp4 <EP 번호>` 로 1080x1920 슬라이드 영상(약 27초)을 만든다. bgm.py 오리지널 배경음악이 들어가며 시드(EP 번호)마다 조성, 빠르기, 코드, 멜로디가 달라진다. 유행곡·기존 노래는 저작권 때문에 넣지 않는다.

## 캡션
`tools/episodes/ep01_gongdeok_caption.txt` 형식. 해시태그 8개: #동네이름 #구/시 #동네성적표 #입지분석 + 그 동네에 맞는 4개(편마다 다르게). 끝에 "※ 공개 자료 기반 정보 제공 목적이며 투자 권유가 아닙니다." 와 "※ 지도 © OpenStreetMap contributors" 를 넣는다. 2,200자 이하.

## 대기열 (하루 2편)
사용자가 2026-11-09 에 트래픽 많은 시간대에 하루 두 번 올리기로 정했다. 매일 2편을 만들어 점심(a)과 저녁(b) 슬롯에 넣는다. 두 편은 위 "동네 고르기" 규칙대로 지역을 섞는다.
- `townreport/queue/<YYYY-MM-DD>/a/` 와 `/b/` 에 각각 `01.jpg ~ 08.jpg`, `reel.mp4`, `caption.txt`, `meta.json` ({"ep":N,"adm_nm":"...","title":"...","posted":false,"media_id":null}).
- EP 번호는 used.txt 줄 수 + 1 부터 차례로(a 가 먼저). EP 번호는 used.txt 의 가장 큰 번호 다음으로 한다.
- 에피소드 json 과 캡션을 `townreport/tools/episodes/` 에도 보관하고, used.txt 에 `EP.NN <adm_nm> <날짜>` 를 추가한다.
- 7일보다 오래된 queue 날짜 폴더는 git rm 한다. 저장소의 다른 폴더(videos/ 등 미스테리툰 파일)는 건드리지 않는다.

## 랭킹·비교형 (사용자가 2026-11-23 에 바꾸기로 함)
첫 3초 이탈이 커서 '동네 하나 성적표' 대신 a=랭킹형(TOP5), b=비교(VS)형으로 만든다. 첫 장은 질문 한 줄 큰 글씨(EP 번호·계정명 없음).
- 에피소드 json 에 "type":"rank" 또는 "vs". 예: tools/episodes/ep33_kids_top5.json, ep34_sangam_vs_magok.json. carousel.py 가 type 을 보고 그린다(랭킹: 질문→기준→5위..1위→요약, 비교: 질문→두 지도→라운드별 승패→최종 스코어→결론).
- 순위·비교 기준은 실제로 확인한 자료로 정하고 화면에 적는다. 확인 못 한 항목은 뺀다.
- used.txt 는 한 편에 한 줄: 첫 동네가 1위·주인공(구/시 반복 금지 판단 기준), 뒤에 '함께:' 로 나머지 동네.
- 캡션 첫 줄은 그 편 질문, 둘째 줄 검색 키워드, 셋째 줄 댓글 유도. "📝 동네성적표 EP.xx | …" 줄은 그 뒤.

## 훅·결론 끝·짧게 (사용자가 2026-12-01 에 바꾸기로 함)
- 첫 장 0초부터 "사는 사람의 고민 + 질문" 한 줄(15자 안팎, 질문형). 캡션 첫 줄도 같은 문장.
- 랭킹 TOP3(3위→2위→1위), 비교 3라운드 이하. 1위·최종 승자는 cta 바로 앞 장에서만. 결론 직전 장에 "tease"(예: "1위는 다음 장 →") 필드를 넣으면 carousel.py 가 빨간 알약으로 그린다(랭킹은 item, 비교는 round).
- slideshow.py: 첫 장 1.8초, 이후 2.6초, 마지막 3.2초 → 6장 15.4초, 7장 18초. 렌더 후 ffprobe 로 25초 이하 확인.
