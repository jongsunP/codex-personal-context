# 치과 웹 픽업 생성 확인 팝업 · DL-17727

## 2026-12-03 조사 완료 · 구현 승인 대기

- [FE DL-17727](https://innovaid.atlassian.net/browse/DL-17727)과 [BE DL-17726](https://innovaid.atlassian.net/browse/DL-17726)은 [상위 DL-17705](https://innovaid.atlassian.net/browse/DL-17705)의 하위 작업이다. FE·BE 카드 상태는 모두 해야 할 일이다.
- 사무실 Mac 작업 폴더의 전담 채팅 `01a23a74-d477-7ca0-ab92-a5acf7c2f1a7`. 채팅에 저장된 cwd, 연결된 워크트리, Git 최상위 경로와 등록 경로가 모두 `/Users/parkjongsun/Repository/dentlink-client-dl-17727/dentlink-client`로 일치한다. 브랜치 `feat/DL-17727`, 최신 `origin/master`와 HEAD `63be5b99e88a2bf51127d7b488b72a9184e79452` 일치. 원본의 로컬 env 6개를 계승했다.
- 사용자가 확인한 치과 웹 `/pickup/create`는 날짜와 주문을 선택한 뒤 Create를 누르면 비용 대상이 있을 때만 확인 창을 연다. 대상이 없으면 즉시 예약을 생성한다. 요구사항은 항상 납기 변경 가능성을 안내하고 선택한 주문 중 한 건이라도 비용 대상일 때만 해당 주문당 PVS 비용을 함께 표시하는 것이다. Cancel은 선택을 유지하고 닫는다. 확인할 때만 생성 요청을 보내고 성공 시 목록으로 이동한다.
- `clinic/src/pages/pickup/create.tsx` → `PickupUICreateForm` → `usePickupCreate`에서 확인했다. 통화·금액은 기존 치과 통화와 PVS 요금 조회값을 사용한다. 현재 비용 판정은 검색·필터로 화면에 남은 행만 검사하는데 제출 대상은 전체 선택 ID다. 구현 시 이미 조회하는 전체 주문 목록을 활용해 검색 후에도 혼합 선택의 비용 안내가 누락되지 않게 검증한다.
- Jira 설명 변경 이력상 12월 3일 13:59판에는 New Pickup·Reschedule의 Create·Done에 공통으로 `Confirm Pickup`과 `Cancel / Confirm`을 쓰는 표가 있었다. 14:46 수정에서 표를 삭제했다. 현재 To-be에는 `Create Pickup?`과 `Cancel / Create`가 남았다. 상위 댓글 1건은 담당자 호출이며 두 하위 카드에는 추가 설명이나 댓글이 없다. 표 삭제 의도는 기록에서 확정할 수 없다.
- `/pickup`의 Reschedule은 별도 `PickupUIReschedulePickupsModal`에서 Done을 누르면 날짜 변경 요청을 바로 보낸다. 현재 예약 상세 타입에는 주문별 비용 부과 여부가 없다. `PickupUIAddOrder`는 오늘·예정 픽업 및 관리자 인바운드의 Add Orders다. 관리자도 공용 일정 변경 모달을 사용한다. 이들 경로에 신규 생성 요구를 일괄 적용하지 않는다.
- 치과앱 `origin/main`의 내비게이션·WebView 호출에는 별도 New Pickup/Reschedule 진입이 없고 주문 4단계에서 네이티브 날짜 선택과 주문별 예약 API를 사용한다. 이번 FE 대상은 치과 웹 신규 생성이다. 기공소·관리자·주문 4단계를 확대하지 않는다. 픽업 기준 재계산 결과가 기존 납기보다 늦을 때만 연장하는 처리는 BE 범위다. FE에서 변경 날짜나 주문 수를 계산하지 않는다.
- **재개** — 최신 본문 문구로 신규 생성만 구현할지 사용자에게 승인 요청. 일정 변경도 포함해야 한다는 답이면 PM·BE에 일정 변경 시 비용 부과 여부와 판정 근거를 확인한다. 신규만 진행 시 난이도 낮음. Jira·코드 정적 조사까지 완료했으며 제품 파일 편집, 화면 재현, Jira 변경, PR·배포는 진행하지 않았다.
