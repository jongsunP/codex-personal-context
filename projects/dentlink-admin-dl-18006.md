# DL-18006 어드민 웹알림 발송 이력

## 2026-12-24 조사 완료 · 구현 승인 대기

[하위 카드와 Leo 댓글 45956](https://innovaid.atlassian.net/browse/DL-18006?focusedCommentId=45956) 기준으로 Frankie 담당 FE 대응만 조사했다. 상위 DL-17543 메일 보드는 제외했다. 제품·Jira 변경과 실화면·실응답 확인은 하지 않았다.

- 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-18006`
- 브랜치 없음. `origin/master@867da7245` detached HEAD. Git 등록과 로컬 환경 파일 6개 상속·동일성·무시 확인.
- [DEV Admin Swagger](https://dev-api.dentlink.io/v3/api-docs/Admin%20API)와 코드 대조. `findNotificationList`에서 `notificationType`·`notificationServiceType`이 사라졌다. `useMessageNotificationFields`의 두 열은 현재 페이지 CSV에도 쓰인다. 서비스 필터와 기존 URL의 구식 조건, `CrmNotificationTimeline`의 제목 대체값·상세 참조를 정리해야 한다. `recipientServiceType`은 수신처로 알림 분류를 대체하지 않는다.
- `shared/models/src/message/message.types.ts`의 실제 요청·응답 타입을 맞춘다. 자동 생성 파일은 직접 수정하지 않는다. 제목·내용·수신 ID·페이징과 날짜는 유지 가능하다. 기존 기본·최대 90일에 CRM은 30일씩 조회한다. 목록의 3개월 선택은 90일을 넘길 수 있어 별도 검토한다.
- `templateType`·`eventType` 필터 노출 및 이벤트 코드 입력 방식은 Leo에게 확인할 점이다. 메일 선택지에는 일부 템플릿이 빠져 있고 잘못된 이벤트 코드는 요청 오류다. 이벤트 코드 열과 읽음·랜딩 표시는 이미 있다. 개편 전 두 코드와 `deliveryId`는 null 가능하다. 새 열이나 CRM 대체 표시는 별도 합의 전 추가하지 않는다.
