# DL-17674 치과 피드백 알림 설정

## 2026-12-07 병합 및 채팅 보관

Jira 완료. [웹 PR #5003](https://github.com/Innvoaid/dentlink-client/pull/5003)은 `release/v1.96.0`, [치과앱 PR #374](https://github.com/Innvoaid/dentlink-app/pull/374)는 `release/v2.2.7`에 병합됐다. 앱 변경은 회귀 테스트다.

## 2026-12-03 CodeRabbit 리뷰 결과

[웹 #5003 리뷰](https://github.com/Innvoaid/dentlink-client/pull/5003#issuecomment-7366371720)와 [치과앱 #374 리뷰](https://github.com/Innvoaid/dentlink-app/pull/374#issuecomment-7366379452) 모두 수정 요청과 미해결 스레드가 0건이었다. 웹에는 기존 master의 .coderabbit.yml에서 reviews.guidelines 키가 무시된다는 저장소 설정 경고가 있었다. 두 제품의 추가 커밋 없이 리뷰 확인을 마치고 대기한다.

## 2026-12-03 DL-17674 FE 검증 마무리 · 대기

- 치과 웹·치과앱의 기존 알림 설정은 서버가 내려준 employee/user 목록과 순서를 따라 항목을 표시한다. 토글 변경 시 최신 설정에서 해당 영역의 값을 바꿔 저장 요청을 만든다. 기존 형식의 항목 이동·순서 변경에는 FE 추가 작업이 필요 없다. 새 표시명이나 조작 UI가 필요하면 별도 FE 작업이다.
- 제품 코드 변경 없이 테스트만 추가했다. 웹 58개·앱 44개 통과, 치과 웹 PC·모바일과 iOS·Android에서 모의 설정 조회·저장을 검증했다. [웹 Draft PR #5003](https://github.com/Innvoaid/dentlink-client/pull/5003)은 master, [치과앱 일반 PR #374](https://github.com/Innvoaid/dentlink-app/pull/374)는 release/v2.2.7 대상으로 열려 있다. DL-17674는 Ready for Deploy이며 검증 결과는 [하위 카드 댓글](https://innovaid.atlassian.net/browse/DL-17674?focusedCommentId=45461)에 있다.
- BE 반영 후 기존 수신 거부의 이관, 같은 사용자의 치과 전환 후 설정 유지, 실제 주간 발송을 확인한다. 전용 Metro와 iOS 시뮬레이터를 종료했고 Android 에뮬레이터도 종료 상태였다. PR 후속 작업을 위해 두 워크트리를 보존하고 사용자 요청까지 대기한다.

## 2026-12-03 PR 생성 및 리뷰 요청

웹은 `master` 대상 [Draft PR #5003](https://github.com/Innvoaid/dentlink-client/pull/5003), 치과앱은 최신 `release/v2.2.7` 대상 [일반 PR #374](https://github.com/Innvoaid/dentlink-app/pull/374)를 열었다. 양쪽 모두 기존 피드백 알림 회귀 테스트 파일 한 개만 포함한다. 웹 E2E 가드는 영향 없음으로 통과했다. 웹은 수동 요청, 앱은 자동으로 CodeRabbit 리뷰 시작을 확인했다.

Frankie 담당 하위 카드 DL-17674를 개발 완료 단계인 Ready for Deploy로 옮기고, 두 PR과 모의 검증 결과 및 실제 연동 확인 항목을 [Jira 댓글 45461](https://innovaid.atlassian.net/browse/DL-17674?focusedCommentId=45461)에 기록했다.

## 2026-12-03 실시간 기기 시연

- 사용자 요청으로 Device Hub의 iPhone 17 Pro(iOS 26.5)와 Android Emulator의 Dentlink_API_36에서 치과앱을 다시 검증했다. 두 기기에서 모의 설정으로 User의 Feedback·App Push가 ON/ON → ON/OFF → OFF/OFF로 바뀌었고, 재조회와 탭 왕복 후 상태도 확인했다. 실제 계정 설정은 변경하지 않았다.
- 시연 종료 시 두 기기는 User 탭에 두었고 치과앱 DEV Metro(8081)는 외부 Terminal에서 실행 중이었다. Reactotron에 양 기기가 연결됐다. 모의 설정은 이 시연용 Metro에서만 적용된다.

## 2026-12-03 FE 작업 및 검증

- 치과 웹과 치과앱의 기존 화면이 서버가 내려주는 직원·사용자 목록에 따라 표시와 저장을 처리한다. 제품 동작은 유지했고, 양쪽에 사용자 단위 피드백의 회귀 테스트를 1건씩 추가했다. 기존 직원 단위 응답 테스트도 유지했다. 예상 FE 난이도는 낮다. 기공소 웹·앱, 어드민은 범위 밖이다.
- DEV 전용 치과 계정으로 설정을 조회했다. 응답은 200·0000, 직원 영역에 ORDERS / FEEDBACK이 있고 사용자 영역에는 CREDITS만 있었다. 현재 사용자 영역 이관은 이 계정의 DEV 응답에 적용되기 전이다.
- PC(1365px)·모바일(390px) Chromium에서 DEV 치과 웹에 로그인하고 설정 API에서만 사용자 FEEDBACK 응답과 저장을 모의 처리했다. User 탭에 단독 토글이 보이고 PUSH 하위 토글은 숨겨지며, 부모 토글을 바꾼 뒤 GET·PUT·재조회 값이 맞았다. 웹 관련 테스트 58개 통과.
- 다른 활성 채팅과 부팅 기기·Metro를 확인한 뒤 비어 있던 Android API 36 에뮬레이터에서 치과앱을 실행했다. DEV Debug 바이너리(2.2.4)에 앱 main 기준 JS를 전용 Metro로 연결했다. 알림 종 → 설정 → User의 Feedback 및 App Push를 조작했다. 앱푸시만 OFF, Feedback 전체 OFF, 탭 왕복 후 유지, 모의 PUT·재조회를 확인했다. 앱 관련 테스트 44개 통과. 실행 중 앱 프로세스의 Android 치명 오류 로그 0건. 이번 기기 검증은 Android에서 수행했다. 테스트용 API 처리는 실제 계정 설정을 변경하지 않았다. 임시 모듈과 Metro·에뮬레이터를 정리했다.
- 후속 요청으로 iPhone 17 Pro(iOS 26.5)에서도 확인했다. 알림 종에서 설정에 진입해 Office와 User 탭을 비교했다. 모의 응답에서 Feedback과 App Push가 ON/ON으로 표시되고 푸시를 끄면 PUT·GET이 ON/OFF, 상위 토글까지 끄면 OFF/OFF였다. 탭을 왕복해도 OFF를 유지했다. 양 기기를 창 없이 실행하고 검증 후 종료했다. [iOS 확인 화면](/Users/parkjongsun/.local/share/codex-test-sessions/dentlink/development/feedback-notification-dl-17674/ios-feedback.png)
- 양 저장소 모두 `feat/DL-17674` 커밋·푸시 완료, PR·배포 없음. [웹 8ce02f4](https://github.com/Innvoaid/dentlink-client/commit/8ce02f4d70ef316d8465e176bd85ea7507ad5587), [치과앱 68c3666](https://github.com/Innvoaid/dentlink-app/commit/68c3666f6c4ca46e240326ce49af20e15c93c863). 앱 전용 워크트리는 `/Users/parkjongsun/Repository/dentlink-app-dl-17674/dentlink-app`이고 채팅 기본 경로는 웹 워크트리로 복귀했다.
- 남은 일은 DL-17675 반영 후 기존 수신 거부의 이관 기준과 여러 치과에 소속된 실제 계정의 설정 유지 확인이다. 주간 발송은 BE·QA 범위다.

## 2026-12-03 조사

- [상위 DL-17672](https://innovaid.atlassian.net/browse/DL-17672) 목표는 직원별 알림 발송과 사용자별 피드백 기록의 단위 차이로 생긴 주간 누락 해소다. [FE DL-17674](https://innovaid.atlassian.net/browse/DL-17674)는 Frankie 담당·해야 할 일, DL-17673 디자인 완료, [BE DL-17675](https://innovaid.atlassian.net/browse/DL-17675) 진행 중, QA DL-17676 해야 할 일이다. 상위 목표는 웹 v1.96.0(12/7), FE 카드에 앱 목표 버전은 없다. 월요일 발송 추가는 연관 카드 DL-17652다.
- [웹 디자인](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4/?node-id=637-28890)과 [앱 디자인](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4/?node-id=626-28483)에 User Credit 다음 독립 Feedback 토글이 있고 앱에는 App Push가 있다. [알림 시트](https://docs.google.com/spreadsheets/d/1w1xwwEWRE0KgiJsOvldxIFbtNgWguohurf5kemIrW_g/edit?gid=1771100006#gid=1771100006&range=A38:J41) 38~41행은 USERS / Feedback, OFFICE, 첫·반복 요청, NOTIFICATION·PUSH, Order Scope 제외, 수정 예정이다. 탭명이 ‘기본 알림(사용자 수신 설정X)’로 남아 있으나 실제 노출 정책은 Jira·디자인에 명시돼 있다. 전체 알림(PM) 123~124행의 LAB 알림은 피드백 제출 후 기공소가 받는 별도 이벤트다.
- 치과 웹(PC/모바일웹)은 Clinic 진입점과 공통 NotificationCenter, 치과앱은 별도 React Native NotificationCenterScreen/NotificationSettings를 쓴다. 양쪽 모두 GET·PUT `/office/notifications/settings`를 호출한다. 조회한 employee/user 목록, 권한·플랫폼, domain을 따라 그룹을 만들고 최신 전체 설정에 토글 변경만 적용해 저장한다. 기공소·어드민 변경 근거는 없다.
- DEV Swagger는 기존 DTO와 GET/PUT을 제공한다. [BE develop 카테고리 정의](https://github.com/Innvoaid/dentlink-backend/blob/33de7dc96869632b2fe731725598fc2dfb74bc4d/src/main/java/com/innovaid/dentlink/common/model/enums/NotificationCategoryType.java#L77)에는 OFFICE FEEDBACK이 ORDERS, [첫·반복 발송 이벤트](https://github.com/Innvoaid/dentlink-backend/blob/33de7dc96869632b2fe731725598fc2dfb74bc4d/src/main/java/com/innovaid/dentlink/common/model/enums/GeneralNotificationEventType.java#L347)는 EMPLOYEE였다. DL-17675 본문·댓글에 변경 후 응답 예시는 없다.
- 웹 master, 치과앱 main 및 release/v2.2.7의 실제 설정 그룹화·저장 함수를 메모리에서 실행했다. 모의 `user.categories`에 USERS / FEEDBACK, NOTIFICATION(WEB·APP)·PUSH(APP)를 넣으면 User에 단독 표시되고 웹은 PUSH를 숨기며 앱은 App Push를 노출한다. 전체 토글 OFF가 두 채널에 저장되고 기존 직원 주문 설정은 보존됐다. 대상 환경 응답·실계정·기기 QA·실발송은 검증 전이다. 앱 v2.2.7은 비교 브랜치이며 배포 대상으로 확정된 버전은 아니다.
- 다음은 BE 반영 환경에서 employee에서 제거된 FEEDBACK이 user에 한 번만 내려오는지, 기존 수신 거부의 이관 기준, 한 사용자로 병원을 바꿔도 저장값이 유지되는지 확인하는 것이다. 주간 발송 대상 선정·중복/누락 검증은 BE·QA 범위다. 위 계약대로라면 FE 제품 수정·별도 앱 배포 필요성은 현재 확인되지 않는다.

## 전용 세션

- 사무실 Mac local, 프로젝트 `4a13e754-960d-4ca3-b716-8f7a19311b64`, 채팅 `01a239a1-158c-79b3-8e99-0c2579548312`. 웹 워크트리 `/Users/parkjongsun/Repository/dentlink-client-dl-17674/dentlink-client`, detached `023057ab6109e54d263079a6c64c139407f02a6b` = 조회한 최신 origin/master. ignored env 6개 상속·동일성 확인, 제품 변경 없음.
- 12/3 관리형 워크트리의 원래 위치를 복원하고 채팅에 저장된 경로와 실제 Git 워크트리가 일치하는 것을 확인했다.
