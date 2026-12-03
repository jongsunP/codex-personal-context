# Dentlink 관리자 Urgent 조회 조건 · DL-17713

## 2026-12-03 조사 결과

- [상위 DL-17707의 최종 댓글](https://innovaid.atlassian.net/browse/DL-17707?focusedCommentId=45445)은 관리자 주문 목록에서 기공소 예상출고일이 오늘부터 이틀 뒤인 날까지 포함되도록 요청한다. 이미 지난 날짜도 유지한다. 나머지 세 댓글은 운영 확인·담당자 배정이며, [Frankie 담당 하위 카드](https://innovaid.atlassian.net/browse/DL-17713)는 본문과 댓글이 비어 있다.
- 관리자 화면의 예상 출고일은 `progressEndDate`, 희망 배송일은 `officeDeliveryRequestAt`이다. FE는 현지 자정에 24시간을 더해 ISO 시각을 만들고, Urgent 버튼·활성 판정·대시보드 바로가기와 Delay가 이 값을 공유한다. 주문 목록은 `POST /admin/orders/search` 본문의 `progressEndAt`, 건수는 `GET /admin/orders/issue-count`의 `progressEndDate`를 사용한다.
- [BE 목록 조건](https://github.com/Innvoaid/dentlink-backend/blob/33de7dc96869632b2fe731725598fc2dfb74bc4d/src/main/java/com/innovaid/dentlink/order/adapter/out/persistence/OrderRepositoryImpl.java#L1126-L1147)과 [Urgent 집계](https://github.com/Innvoaid/dentlink-backend/blob/33de7dc96869632b2fe731725598fc2dfb74bc4d/src/main/java/com/innovaid/dentlink/order/adapter/out/persistence/OrderRepositoryImpl.java#L719-L734)는 예상출고일이 있고 상한보다 이른 주문을 대상으로 한다. 날짜 조건에 연결된 상태는 `NEW`, `IN_PROGRESS`, `PENDING_ORDER`, `OFFICE_APPROVAL_PENDING`이다. 집계 서비스는 `progressEndDate`를 Urgent에만 넘긴다.
- 구현 승인 후 관리자 FE에서 Urgent 전용 상한을 현지 달력 기준 오늘 +3일 0시로 계산해 목록·활성 표시·대시보드 진입·건수에 적용한다. Delay와 희망배송일 기준은 유지한다. 11월 30일에는 12월 2일 말까지 포함하고 12월 3일 0시부터 제외한다. 근거는 FE·BE 소스와 월말 날짜 계산이며 실제 API·화면 QA는 후속이다.

## 세션과 작업 위치

- 사무실 Mac 전용 채팅 `01a239a2-3f62-7792-9ddb-1c646ff2056c`. 조회 당시 FE `origin/master`는 `023057ab6109e54d263079a6c64c139407f02a6b`, BE `master`는 `33de7dc96869632b2fe731725598fc2dfb74bc4d`이다. 제품 코드·Jira·PR·배포 변경 없이 조사했다.
- Git이 등록한 실제 전용 워크트리는 `/Users/parkjongsun/Repository/dentlink-client-dl-17713`이며 detached HEAD다. 메인 워크트리에서 ignored env 6개를 값 노출 없이 상속하고 동일성을 확인했다. 직접 경로를 Codex가 관리 워크트리로 인식하지 않아 채팅의 저장된 작업 경로 연결은 보류 중이다.
