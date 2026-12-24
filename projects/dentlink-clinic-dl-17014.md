# 치과 웹 리메이크 임시 주문 납기일 · DL-17014

2026-12-24 · [상위 요청](https://innovaid.atlassian.net/browse/DL-17013)과 [담당자 댓글 45934](https://innovaid.atlassian.net/browse/DL-17014?focusedCommentId=45934)을 대조했다. 조사 완료, 구현 승인 대기. 실화면 재현·제품 변경·Jira 변경 없음.

- 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-17014`
- 브랜치 없음 · `origin/master`의 `867da7245`에서 분리. Git 등록·루트와 환경 파일 6개 상속 확인.
- `shared/ui/src/RemakeUI/info/RemakeInfoUI.tsx`에서 최소일이 상세보다 먼저 오면 이전 최소일 참조 때문에 비교가 빠진다. 사유 목록 도착으로 폼이 재설정되면 지웠던 원본 날짜가 복원될 수 있다. `clinic/src/lib/Remake/info`의 Next는 날짜 필수 여부만 검증한다.
- 승인 후 치과 웹 임시 주문(OFFICE·CREATE) 재진입과 Next에서 기존 DLDS 달력 기준을 일치시킨다. 치과 시간대 기준 조회, 최소일 당일, 주말·지역 휴일, 픽업 변경 후 재조회와 새로 고른 유효일 보존을 확인한다. 기존 주문 수정·기공소·관리자 동작 유지. 치과앱 `origin/main@8d203e53`에 동일 접수 경로는 확인되지 않았다.
