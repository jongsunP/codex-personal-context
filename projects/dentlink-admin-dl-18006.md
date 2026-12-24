# DL-18006 어드민 웹알림 발송 이력

**12/24 마감** · [#5131](https://github.com/Innvoaid/dentlink-client/pull/5131)이 최종 `release/v1.97.1@d06299522`에 병합됐다. [어드민 상용 배포](https://github.com/Innvoaid/dentlink-client/actions/runs/51551738332)와 1.98.0 통합, Jira 완료 확인. 전용 작업본과 로컬 브랜치를 제거하고 웹 원격은 보존했다. [최종 정리](dentlink-clinic-dl-17014.md).

## 2026-12-24 DEV 연동 확인, PR 생성 및 CodeRabbit 리뷰 확인

[Leo 답변](https://innovaid.atlassian.net/browse/DL-18006?focusedCommentId=45959) 기준으로 구현했다. Frankie 담당 하위 카드의 [FE] 표기를 유지하고 제목과 설명에 어드민 범위를 반영했다. [구현 기록](https://innovaid.atlassian.net/browse/DL-18006?focusedCommentId=45964)과 Ready for Deploy 전환을 확인했다. 상위 DL-17543 메일 보드는 제외했다.

- 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-18006`
- 브랜치 `feat/DL-18006` · `origin/master@867da7245` 기반. 환경 파일 6개 상속 확인. `7e647778d` 푸시, [PR #5131](https://github.com/Innvoaid/dentlink-client/pull/5131) → `release/v1.98.0` (리뷰 가능, 커밋 1개, 6개 파일, 생성 시 충돌 없음).
- `useMessageNotificationFields`에서 기존 서비스 구분 필터와 알림·서비스 구분 열을 제거했다. Leo 추천 A안을 적용했다. 이벤트 코드는 DLOS TextField에 직접 입력하고, Filters를 펼쳐 DLOS Select에서 템플릿 코드를 검색·선택한다. 함께 검색하면 AND 조건이다. 현재 페이지 표와 CSV에 이벤트 코드 옆 템플릿 열을 추가했다. 개편 전 값은 표에서 `-`, CSV에서 빈 칸이다.
- `DataFilters`·`DataFilterItems`의 `syncWithFilters`는 새 두 필터에만 적용했다. 검색 전 접기·펼치기에서 선택값이 사라지는 문제와 조건 없는 URL 복원 시 입력값이 남는 문제를 모의 재현해 수정했다. 잘못된 이벤트 코드는 기존 공통 400 오류 안내를 이용한다.
- `pages/notifications/web/index.tsx`에서 예전 URL의 서비스 구분을 요청·캐시 키에서 제외했다. `CrmNotificationTimeline`은 삭제된 참조를 제거하고 제목·본문·읽음 상태를 유지했다. `recipientServiceType`은 수신처다. `shared/models/src/message/message.types.ts`의 조회 조건 10개·응답 15개·템플릿 102개를 [DEV 명세](https://dev-api.dentlink.io/v3/api-docs/Admin%20API)에 맞추고 선택지와 타입의 원본을 하나로 뒀다.
- 사용자가 로그인한 인앱 브라우저의 로컬 Admin(18006)에서 실제 DEV API 검증. 단독·조합 검색 4건, 서로 맞지 않는 코드 0건, 선택 유지, 페이지 이동, 잘못된 코드의 `Unknown eventType` 안내와 수정·초기화 확인. 내려받은 CSV 12열·4건의 코드가 일치했고 CRM 웹알림 제목·본문·읽음 상태도 대조했다. 검증 CSV는 휴지통으로 옮기고 전용 서버를 종료했다.
- Clinic·Lab은 `next typegen`으로 누락된 로컬 선언을 생성했다. 세 서비스 타입·린트, DLOS 가드, 공유 테스트·커버리지 명령, Prettier·diff 검사 통과. 린트 오류 0, 변경 파일 기존 경고 7. 미변경 shared/configs 함수 커버리지는 4월 기준보다 3.2%p 낮음. E2E 영향 가드는 NO_IMPACT로 등록 시나리오 실행 생략. URL 복원, 400(1007), CRM 30일 조회, 기존 이메일 선택은 모의 검증도 완료했다.
- [CodeRabbit](https://github.com/Innvoaid/dentlink-client/pull/5131#issuecomment-8021384079)이 최신 `7e647778d`까지 리뷰 완료했다. 수정 요청·스레드 0건으로 추가 코드 변경은 없었다. 공통 `.coderabbit.yml`의 `reviews.guidelines` 미인식 경고는 범위 밖으로 유지했다.
- 기존 3개월 선택이 최대 90일을 넘길 수 있는 별개 문제는 유지했다.
