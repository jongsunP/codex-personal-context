# 치과 웹 픽업 생성 확인 팝업 · DL-17727

## 2026-12-07 병합 및 채팅 보관

Jira 완료. [웹 PR #5009](https://github.com/Innvoaid/dentlink-client/pull/5009)와 [후속 #5013](https://github.com/Innvoaid/dentlink-client/pull/5013)이 `release/v1.96.0`에 병합됐다.

## 2026-12-03 배포 후 QA 대기

- [후속 PR #5013](https://github.com/Innvoaid/dentlink-client/pull/5013)이 18:27 KST에 `release/v1.96.0`으로 병합됐다(`70d5defa8`). 사용자가 배포를 완료했다고 전달했다. 배포 환경은 명시되지 않았다.
- 사용자가 변경한 [DL-17727](https://innovaid.atlassian.net/browse/DL-17727)의 상태는 `READY FOR QA`로 확인했다. 다음 단계는 배포된 치과 웹의 신규 픽업에서 비용 대상 유무에 따른 안내 문구 QA다.

## 후속 문구 변경 · 2026-12-03

- [PR #5009](https://github.com/Innvoaid/dentlink-client/pull/5009)는 웹 `release/v1.96.0`에 `d4512d195`로 병합됐다. [기획 댓글 45479](https://innovaid.atlassian.net/browse/DL-17727?focusedCommentId=45479)에 따라 같은 워크트리에서 이 릴리스 기준으로 `feat/DL-17727-pickup-copy`를 만들었다. 이전 브랜치도 보존했다.
- 커밋 `5b0bbd9e8`과 [후속 PR #5013](https://github.com/Innvoaid/dentlink-client/pull/5013)은 치과 웹 신규 픽업 팝업의 영문 납기 및 PVS 안내 두 문장을 변경한다. 로컬 모의 API로 비용 대상 없음과 혼합 선택에서 본문과 줄바꿈, 제목과 버튼을 확인했다. 세 웹 타입 검사와 push 훅 통과, E2E 영향 없음. 실제 환경 QA는 남아 있다.
- 담당 카드의 본문을 확정된 납기 안내에 맞게 수정했다. Ready for Deploy로 이동하고 [검증 및 PR 댓글](https://innovaid.atlassian.net/browse/DL-17727?focusedCommentId=45480)을 남겼다. 재개 지점은 후속 PR 리뷰 및 병합이다.

## CodeRabbit 리뷰 반영 · 2026-12-03

- 신규 픽업 확인 팝업에 대화상자 역할과 포커스 관리를 활성화한 `5b3c7f628`을 PR #5009에 푸시했다. [CodeRabbit 지적 1건에 답변하고 해결했다.](https://github.com/Innvoaid/dentlink-client/pull/5009#discussion_r4780863236) 최종 확인 시 미해결 스레드 0건, PR 승인 대기.
- 로컬 모의 화면에서 팝업의 접근성 이름·설명 연결, Cancel의 첫 포커스, Tab·Shift+Tab 순환, Escape·Cancel 후 원래 버튼으로 복귀, 최종 Create의 예약 요청 1회와 목록 복귀를 검증했다. 타입 검사·push 훅 통과, E2E 가드 NO_IMPACT. CodeRabbit Verify의 두 시나리오는 인증된 치과 세션과 주문을 준비하지 못해 차단됐다. 실제 환경 QA는 남아 있다.

## 구현 및 PR · 2026-12-03

- 치과 웹 New Pickup에서 유효한 날짜와 주문을 선택하고 Create를 누르면 납기 안내를 항상 표시한다. 비용 대상 주문이 하나라도 있으면 기존 통화·단가로 주문당 PVS 비용을 추가한다. 검색으로 가려진 선택 주문도 비용 판단에 포함한다. Cancel은 선택을 유지하고 최종 Create에서 예약한다. 이번 FE 변경에 필요한 BE 요청은 없다.
- 웹 `feat/DL-17727` 커밋 `40af40e74`을 푸시하고 [PR #5009](https://github.com/Innvoaid/dentlink-client/pull/5009)를 `release/v1.96.0` 대상으로 열었다. 치과 페이지와 신규 생성 폼 두 파일만 변경했다.
- 로컬 치과 웹 `/pickup/create`에서 모의 API로 비용 대상 없음·단독·혼합, 검색으로 숨은 대상, 취소 후 선택 유지, 최종 확인 시 두 주문에 대해 생성 요청 한 번 및 목록 복귀를 확인했다. 실서비스 예약과 DEV/STG 통합 QA는 미실행이다.
- 세 웹 서비스 타입 검사와 push 훅을 통과했다. 서비스 lint는 경고만 있었고 shared/configs·hooks 커버리지 변화는 없었다. E2E 가드 NO_IMPACT. 기존 주문 4단계·기공소 픽업 시나리오는 이 화면을 사용하지 않는다.
- 사용자 요청에 따라 [FE 카드](https://innovaid.atlassian.net/browse/DL-17727)의 제목·본문을 보완했다. Ready for Deploy로 이동하고 [검증·PR 댓글](https://innovaid.atlassian.net/browse/DL-17727?focusedCommentId=45475)을 남겼다. 재개 시 PR 리뷰·병합과 배포 후 실제 환경 QA 상태를 확인한다.

## 초기 조사 · 2026-12-03

- [FE DL-17727](https://innovaid.atlassian.net/browse/DL-17727)과 [BE DL-17726](https://innovaid.atlassian.net/browse/DL-17726)은 [상위 DL-17705](https://innovaid.atlassian.net/browse/DL-17705)의 하위 작업이다. FE·BE 카드 상태는 모두 해야 할 일이다.
- 사무실 Mac 작업 폴더의 전담 채팅 `01a23a74-d477-7ca0-ab92-a5acf7c2f1a7`. 채팅에 저장된 cwd, 연결된 워크트리, Git 최상위 경로와 등록 경로가 모두 `/Users/parkjongsun/Repository/dentlink-client-dl-17727/dentlink-client`로 일치한다. 브랜치 `feat/DL-17727`, 최신 `origin/master`와 HEAD `63be5b99e88a2bf51127d7b488b72a9184e79452` 일치. 원본의 로컬 env 6개를 계승했다.
- 사용자가 확인한 치과 웹 `/pickup/create`는 날짜와 주문을 선택한 뒤 Create를 누르면 비용 대상이 있을 때만 확인 창을 연다. 대상이 없으면 즉시 예약을 생성한다. 요구사항은 항상 납기 변경 가능성을 안내하고 선택한 주문 중 한 건이라도 비용 대상일 때만 해당 주문당 PVS 비용을 함께 표시하는 것이다. Cancel은 선택을 유지하고 닫는다. 확인할 때만 생성 요청을 보내고 성공 시 목록으로 이동한다.
- `clinic/src/pages/pickup/create.tsx` → `PickupUICreateForm` → `usePickupCreate`에서 확인했다. 통화·금액은 기존 치과 통화와 PVS 요금 조회값을 사용한다. 현재 비용 판정은 검색·필터로 화면에 남은 행만 검사하는데 제출 대상은 전체 선택 ID다. 구현 시 이미 조회하는 전체 주문 목록을 활용해 검색 후에도 혼합 선택의 비용 안내가 누락되지 않게 검증한다.
- Jira 설명 변경 이력상 12월 3일 13:59판에는 New Pickup·Reschedule의 Create·Done에 공통으로 `Confirm Pickup`과 `Cancel / Confirm`을 쓰는 표가 있었다. 14:46 수정에서 표를 삭제했다. 현재 To-be에는 `Create Pickup?`과 `Cancel / Create`가 남았다. 상위 댓글 1건은 담당자 호출이며 두 하위 카드에는 추가 설명이나 댓글이 없다. 표 삭제 의도는 기록에서 확정할 수 없다.
- `/pickup`의 Reschedule은 별도 `PickupUIReschedulePickupsModal`에서 Done을 누르면 날짜 변경 요청을 바로 보낸다. 현재 예약 상세 타입에는 주문별 비용 부과 여부가 없다. `PickupUIAddOrder`는 오늘·예정 픽업 및 관리자 인바운드의 Add Orders다. 관리자도 공용 일정 변경 모달을 사용한다. 이들 경로에 신규 생성 요구를 일괄 적용하지 않는다.
- 치과앱 `origin/main`의 내비게이션·WebView 호출에는 별도 New Pickup/Reschedule 진입이 없고 주문 4단계에서 네이티브 날짜 선택과 주문별 예약 API를 사용한다. 이번 FE 대상은 치과 웹 신규 생성이다. 기공소·관리자·주문 4단계를 확대하지 않는다. 픽업 기준 재계산 결과가 기존 납기보다 늦을 때만 연장하는 처리는 BE 범위다. FE에서 변경 날짜나 주문 수를 계산하지 않는다.
- 추가 재검토에서 BE develop `33de7dc9`를 확인했다. 신규 생성과 Add Orders는 선택 주문을 픽업에 연결하고, Reschedule은 미수거 예약의 기존 주문을 새 날짜로 옮긴다. 세 경로 모두 주문별 픽업 처리인 `pickups`를 호출한다. 이 처리에서 PVS 비용을 판단하며 기존 PVS 비용이 있으면 다시 부과하지 않는다. [예약 처리](https://github.com/Innvoaid/dentlink-backend/blob/33de7dc96869632b2fe731725598fc2dfb74bc4d/src/main/java/com/innovaid/dentlink/shipment/application/service/pickup/PickupReservationService.java#L226) · [비용 조건](https://github.com/Innvoaid/dentlink-backend/blob/33de7dc96869632b2fe731725598fc2dfb74bc4d/src/main/java/com/innovaid/dentlink/order/domain/Order.java#L3526)
- **판단과 재개** — 현재 Jira로 확정 가능한 FE 구현은 치과 웹 New Pickup의 Create 팝업이다. 다른 경로의 안내 필요성은 DL-17726에서 실제 납기 재계산을 적용하는 동작에 달려 있다. 특히 기존 예약에 Scan 주문을 추가하는 Add Orders도 주문 접수 후 픽업을 붙이는 사례다. BE에 Add Orders·Reschedule에서도 납기가 연장될 수 있는지만 확인할 근거가 있으며, 해당하면 경로에 맞는 납기 안내를 PM과 합의한다. 신규 생성은 독립적으로 구현 가능하며 난이도는 낮다. 구현 승인 대기. 정적 조사만 수행했다.
