# 치과 웹 리메이크 임시 주문 납기일 · DL-17014

2026-12-24 · [상위 요청](https://innovaid.atlassian.net/browse/DL-17013)과 [담당자 댓글 45934](https://innovaid.atlassian.net/browse/DL-17014?focusedCommentId=45934). 사용자 승인에 따라 치과 웹 임시 주문 재진입·Next만 로컬 구현했다. Done, 기존 주문 수정, 기공소·관리자 동작은 범위 밖이다.

- 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-17014`
- 브랜치 `feat/DL-17014` · `origin/master@867da7245` 기반, 미커밋. Git 등록·루트와 환경 파일 6개 상속 확인.
- `RemakeInfoUI`의 OFFICE·CREATE에서 조회 순서 및 사유 목록 reset으로 만료일이 복원되거나 재선택한 날짜가 덮이는 문제를 수정했다. 재진입 시 최신 상세를 기다리고, `remakeTurnaroundDate.ts`에서 DLDS 달력과 같은 현지 날짜·최소일·주말·휴일 기준을 사용한다.
- `clinic/src/pages/remakes/[order_id]/info`와 `useRemakeInfoCreate`에서 Next에 최소일과 휴일을 재조회한다. 불가일은 Not selected와 기존 필수 오류로 막고 조회 실패 시 선택값을 유지해 재시도할 수 있다. 픽업 처리 중에는 Next를 막는다.
- 재선택 보완 후 관련 테스트 41개 통과, RemakeInfoUI 15개는 LA 시간대에서도 통과. 치과 웹 타입 검사·diff 검사 통과, ESLint 기존 경고 11건 유지.
- 12/24 실제 로컬 치과 웹을 이 채팅의 앱 내 브라우저에서 확인했다. 로그인·주문·달력 API는 로컬 모의 응답(OWNER)이며 실계정·DEV 연동은 미확인. 재진입 시 과거 날짜는 Not selected로 바뀌고 사유는 유지됐다. 1/12 선택 후 최소일을 1/11에서 1/13으로 변경하자 Next에서 초기화·필수 경고·이동 차단. 1/13 재선택 후 Next에서만 PATCH 1회, Additional Info 이동·재진입 시 날짜 유지. Done 미클릭.
- 12/24 추가 승인으로 유효일을 다시 고르면 `RemakeInfoUI`가 납기일 오류만 즉시 해제하도록 수정했다. 같은 로컬 화면에서 날짜 미선택과 Next 시 최소일 변경 두 경우 모두 재선택 직후 빨간 테두리·경고가 사라졌다. 조치 내용이 비면 해당 테두리와 공통 경고는 유지됐다. 유효일로 Next 후 재진입까지 재확인했다.
- Jira 변경, 제품 커밋·푸시·PR·배포 없음. 이후 승인 시 같은 워크트리에서 새 파일 3개를 포함해 확인한다. 치과앱 `origin/main@8d203e53`에는 동일 접수 경로가 확인되지 않았다.
