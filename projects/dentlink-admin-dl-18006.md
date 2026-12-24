# DL-18006 어드민 웹알림 발송 이력

## 2026-12-24 확정 범위 로컬 구현 완료 · 필터 확인 대기

[하위 카드와 Leo 댓글 45956](https://innovaid.atlassian.net/browse/DL-18006?focusedCommentId=45956), [DEV Admin Swagger](https://dev-api.dentlink.io/v3/api-docs/Admin%20API)를 재확인했다. 사용자 승인으로 어드민 웹만 수정했다. 상위 DL-17543 메일 보드는 제외했다.

- 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-18006`
- 브랜치 `feat/DL-18006` · `origin/master@867da7245` 기반. Git 등록·환경 파일 6개 상속 확인. 제품 4개 파일 미커밋. PR·배포·Jira 변경·Slack 발송 없음.
- `useMessageNotificationFields`에서 서비스 필터와 알림·서비스 구분 열을 제거했다. DLOS 표와 현재 페이지 CSV에 함께 반영된다. `pages/notifications/web/index.tsx`에서 이전 URL의 `notificationServiceType`을 요청·캐시 키에서 제외했다. `CrmNotificationTimeline`의 제목 대체값·상세에서 삭제된 필드 참조를 걷어내고 기존 제목·본문·읽음 표시를 유지했다. `recipientServiceType`은 수신처이므로 대체하지 않았다.
- `shared/models/src/message/message.types.ts`에서 웹알림 도메인 타입만 갱신했다. DEV 조회 조건 10개·응답 15개·템플릿 코드 102개 일치와 개편 전 `templateType`·`eventType`·`deliveryId` null 지원을 검사했다. 어드민 타입·DLOS 가드·변경 파일 ESLint·Prettier·diff 검사 통과. 모의 응답으로 DLOS 표·CRM 서버 렌더링, 구형 링크, 빈 목록, CSV 생성, CRM 30일 요청 확인. 실제 브라우저·DEV 연동 미검증.
- 사용자가 Leo에게 두 코드 필터 노출, 이벤트 코드 직접 입력 또는 유효 목록 제공 여부를 확인한 뒤 이어간다. 기존 메일 선택지는 23개가 빠져 있다. 알림 템플릿 목록 명세에는 이벤트 코드가 없고 잘못된 코드는 조회 오류다. 새 열·필터는 보류했다. 기존 3개월 선택이 최대 90일을 넘길 수 있는 문제도 이번에 바꾸지 않았다.
