# DL-17674 치과 피드백 알림 설정

## 2026-12-03 조사

- [상위 DL-17672](https://innovaid.atlassian.net/browse/DL-17672) 목표는 직원별 알림 발송과 사용자별 피드백 기록의 단위 차이로 생긴 주간 누락 해소다. [FE DL-17674](https://innovaid.atlassian.net/browse/DL-17674)는 Frankie 담당·해야 할 일, DL-17673 디자인 완료, [BE DL-17675](https://innovaid.atlassian.net/browse/DL-17675) 진행 중, QA DL-17676 해야 할 일이다. 상위 목표는 웹 v1.96.0(12/7), FE 카드에 앱 목표 버전은 없다. 월요일 발송 추가는 연관 카드 DL-17652다.
- [웹 디자인](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4/?node-id=637-28890)과 [앱 디자인](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4/?node-id=626-28483)에 User Credit 다음 독립 Feedback 토글이 있고 앱에는 App Push가 있다. [알림 시트](https://docs.google.com/spreadsheets/d/1w1xwwEWRE0KgiJsOvldxIFbtNgWguohurf5kemIrW_g/edit?gid=1771100006#gid=1771100006&range=A38:J41) 38~41행은 USERS / Feedback, OFFICE, 첫·반복 요청, NOTIFICATION·PUSH, Order Scope 제외, 수정 예정이다. 탭명이 ‘기본 알림(사용자 수신 설정X)’로 남아 있으나 실제 노출 정책은 Jira·디자인에 명시돼 있다. 전체 알림(PM) 123~124행의 LAB 알림은 피드백 제출 후 기공소가 받는 별도 이벤트다.
- 치과 웹(PC/모바일웹)은 Clinic 진입점과 공통 NotificationCenter, 치과앱은 별도 React Native NotificationCenterScreen/NotificationSettings를 쓴다. 양쪽 모두 GET·PUT `/office/notifications/settings`를 호출한다. 조회한 employee/user 목록, 권한·플랫폼, domain을 따라 그룹을 만들고 최신 전체 설정에 토글 변경만 적용해 저장한다. 기공소·어드민 변경 근거는 없다.
- DEV Swagger는 기존 DTO와 GET/PUT을 제공한다. [BE develop 카테고리 정의](https://github.com/Innvoaid/dentlink-backend/blob/33de7dc96869632b2fe731725598fc2dfb74bc4d/src/main/java/com/innovaid/dentlink/common/model/enums/NotificationCategoryType.java#L77)에는 OFFICE FEEDBACK이 ORDERS, [첫·반복 발송 이벤트](https://github.com/Innvoaid/dentlink-backend/blob/33de7dc96869632b2fe731725598fc2dfb74bc4d/src/main/java/com/innovaid/dentlink/common/model/enums/GeneralNotificationEventType.java#L347)는 EMPLOYEE였다. DL-17675 본문·댓글에 변경 후 응답 예시는 없다.
- 웹 master, 치과앱 main 및 release/v2.2.7의 실제 설정 그룹화·저장 함수를 메모리에서 실행했다. 모의 `user.categories`에 USERS / FEEDBACK, NOTIFICATION(WEB·APP)·PUSH(APP)를 넣으면 User에 단독 표시되고 웹은 PUSH를 숨기며 앱은 App Push를 노출한다. 전체 토글 OFF가 두 채널에 저장되고 기존 직원 주문 설정은 보존됐다. 대상 환경 응답·실계정·기기 QA·실발송은 검증 전이다. 앱 v2.2.7은 비교 브랜치이며 배포 대상으로 확정된 버전은 아니다.
- 다음은 BE 반영 환경에서 employee에서 제거된 FEEDBACK이 user에 한 번만 내려오는지, 기존 수신 거부의 이관 기준, 한 사용자로 병원을 바꿔도 저장값이 유지되는지 확인하는 것이다. 주간 발송 대상 선정·중복/누락 검증은 BE·QA 범위다. 위 계약대로라면 FE 제품 수정·별도 앱 배포 필요성은 현재 확인되지 않는다.

## 전용 세션

- 사무실 Mac local, 프로젝트 `4a13e754-960d-4ca3-b716-8f7a19311b64`, 채팅 `01a239a1-158c-79b3-8e99-0c2579548312`. 웹 워크트리 `/Users/parkjongsun/Repository/dentlink-client-dl-17674`, detached `023057ab6109e54d263079a6c64c139407f02a6b` = 조회한 최신 origin/master. ignored env 6개 상속·동일성 확인, 제품 변경 없음.
- 지정 경로로 Git 이전 후 Codex가 관리형 워크트리로 인식하지 않아 attach_worktree가 거절됐다. 채팅의 저장 cwd는 이전 하위 경로를 가리킨다. 지정 경로 유지 또는 기존 관리형 배치 복귀 선택을 이 채팅에서 요청했다.
