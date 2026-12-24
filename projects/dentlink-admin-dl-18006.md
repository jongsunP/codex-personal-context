# DL-18006 어드민 웹알림 발송 이력

## 2026-12-24 FE 로컬 구현 완료

[사용자가 제목을 수정한 FE 하위 카드와 Leo 답변](https://innovaid.atlassian.net/browse/DL-18006?focusedCommentId=45959) 기준으로 구현했다. Frankie 담당, Jira 진행 중 유지. 상위 DL-17543 메일 보드는 제외했다.

- 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-18006`
- 브랜치 `feat/DL-18006` · `origin/master@867da7245` 기반. 환경 파일 6개 상속 확인. 제품 6개 파일 미커밋. 푸시·PR·배포·Jira 변경·Slack 발송 없음.
- `useMessageNotificationFields`에서 기존 서비스 구분 필터와 알림·서비스 구분 열을 제거했다. Leo 추천 A안을 적용했다. 이벤트 코드는 DLOS TextField에 직접 입력하고, Filters를 펼쳐 DLOS Select에서 템플릿 코드를 검색·선택한다. 함께 검색하면 AND 조건이다. 현재 페이지 표와 CSV에 이벤트 코드 옆 템플릿 열을 추가했다. 개편 전 값은 표에서 `-`, CSV에서 빈 칸이다.
- `DataFilters`·`DataFilterItems`의 `syncWithFilters`는 새 두 필터에만 적용했다. 검색 전 접기·펼치기에서 선택값이 사라지는 문제와 조건 없는 URL 복원 시 입력값이 남는 문제를 모의 재현해 수정했다. 잘못된 이벤트 코드는 기존 공통 400 오류 안내를 이용한다.
- `pages/notifications/web/index.tsx`에서 예전 URL의 서비스 구분을 요청·캐시 키에서 제외했다. `CrmNotificationTimeline`은 삭제된 참조를 제거하고 제목·본문·읽음 상태를 유지했다. `recipientServiceType`은 수신처다. `shared/models/src/message/message.types.ts`의 조회 조건 10개·응답 15개·템플릿 102개를 [DEV 명세](https://dev-api.dentlink.io/v3/api-docs/Admin%20API)에 맞추고 선택지와 타입의 원본을 하나로 뒀다.
- 타입·DLOS 가드·Prettier·diff 검사 통과. ESLint 오류 0, 기존 경고 7. 모의 DOM과 서버 렌더링으로 단독·조합 검색, 선택 유지, URL 이동, 400(1007) 후 수정·초기화, 표·CSV·CRM 30일 조회와 기존 이메일 선택 확인. 브라우저·실제 DEV 연동은 미확인. 기존 3개월 선택이 최대 90일을 넘길 수 있는 별개 문제는 유지했다.
- 다음은 요청 시 실제 DEV 검증 또는 제품 커밋·PR 준비다. Jira 제목과 사용자·Leo 댓글을 보존한다.
