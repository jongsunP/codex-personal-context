# DL-17765 관리자 VOC 등록

## 2026-12-04 FE 제출 미리보기 인계

- `feat/DL-17765`에 노션 본문을 편집하고 이미지 업로드 후 예상 제출 데이터를 확인하는 흐름까지 푸시했다. 원작업 브랜치에서 [개발 서버용 PR #5027](https://github.com/Innvoaid/dentlink-client/pull/5027)을 열었다. 대상은 `develop`이고 병합 전이며 Jira는 진행 중이다. [제품 커밋](https://github.com/Innvoaid/dentlink-client/commit/0bf1bcade317a0422ab42a152e8701f30567becc) · [Jira 진행 댓글](https://innovaid.atlassian.net/browse/DL-17765?focusedCommentId=45502)
- 사무실 Mac 워크트리는 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-17765/dentlink-client`, 작업 대화는 `01a24052-ec82-7011-8e21-6896946b7c1e`다.
- 해당 워크트리에서 `pnpm --filter dentlink-admin-web dev`를 실행하고 어드민에 로그인한다. [예시 노션으로 열기](http://localhost:3002/feedbacks/create?notionPageId=422ce072e82f815aa214ce26b7a513a3) · [빈 폼 열기](http://localhost:3002/feedbacks/create)

## 폼 동작

- 쿼리가 없거나 비면 즉시 직접 작성한다. 값이 있으면 형식을 사전 검사하지 않고 진입 시 한 번 조회한다. 5초가 지나면 직접 작성을 열고, 늦게 온 본문은 기존 입력 뒤에 한 번 추가한다. 오류나 60초 요청 제한 뒤에도 작성할 수 있다.
- 본문의 글과 이미지 캡션을 텍스트 항목으로, 이미지를 별도 첨부 영역으로 옮긴다. 각 영역에서 편집·추가·삭제할 수 있다. 하단의 ‘원본 JSON 보기’는 편집 전 페이지 정보와 본문 블록을 보여준다. 새로 진입하면 원문부터 시작한다.
- 노션 이미지는 브라우저에서 파일로 읽어 같은 바이트를 미리보기와 업로드에 사용한다. 지정된 Slack·Notion 파일 호스트는 어드민 권한을 확인하는 같은 출처의 이미지 경로를 거친다. 다른 원본은 브라우저에서 직접 읽으므로 해당 호스트의 CORS 허용이 필요하다. 사용자가 직접 선택한 이미지도 즉시 직원용 업로드를 시작한다. 다운로드 폴더 저장이나 브라우저 캐시 보관에 의존하지 않는다.
- 파일 업로드는 링크톡에서 사용하는 직원용 프리사인 → 조각 전송 → 완료 호출 순서다. 실패한 첨부는 재시도·교체·삭제할 수 있다. 제거·교체하거나 화면 내에서 이동할 때 미리보기 URL을 해제하고, 미완료 업로드 취소 또는 등록 전 업로드 사본 삭제를 시도한다. 브라우저 강제 종료 뒤 서버 자원 정리는 보장할 수 없다.
- 첨부가 완료되면 ‘제출하기’로 `{texts: string[], fileIds: number[]}`를 확인할 수 있다. 빈 텍스트를 제외하고 현재 항목 순서를 유지하며, 파일 ID는 업로드 완료 응답에서 가져온다. 팝업을 닫아도 편집 상태는 유지된다. 필드 이름은 예상 계약이고 VOC 등록 API 호출은 아직 없다.

## 검증과 남은 일

- 실제 예시 페이지의 PNG 596,491바이트가 새 이미지 경로를 통과하는 것을 확인했다. 이때 어드민 권한은 모의 응답을 사용했다. 실제 어드민의 노션 페이지 조회는 이전 단계에서 사용자가 확인했다.
- 실제 폼·DLOS 컴포넌트를 사용한 모의 DOM 테스트로 진입 1회, 늦은 응답 병합, 원본 JSON, 로컬·노션 첨부 자동 업로드, 순서대로 조각 전송, 삭제·교체 중 완료, 실패·재시도, 팝업의 최신 텍스트·파일 ID와 반복 제출 시 재업로드 방지를 검증했다. Clinic·Lab·Admin 타입 검사와 푸시 훅, DLOS 가드 및 커버리지 검사를 통과했다. 실제 Dentlink 파일 서버 쓰기는 미검증이다.
- PR 생성 시 Admin 변경 11개, 기능 커밋 4개, 충돌 없음과 Admin DEV 배포 경로 조건을 확인했다. 사용자 요청으로 E2E 가드를 생략했다. DEV 워크플로는 기존 `NOTION_API_KEY`를 전달한다. 예시 페이지 조회에 필요한 서버 런타임 `NOTION_API_TOKEN` 제공 여부는 확인이 필요하다.
- 어드민 로그인 상태에서 예시 페이지를 열고 파일 영역의 ‘업로드 완료’, ‘제출하기’의 파일 ID, 삭제·교체 후 변경된 값을 대조한다. 이후 백엔드가 확정한 DTO에 맞춰 실제 등록·성공 처리와 등록 완료 파일의 보존을 연결한다.

## 이전 단계

`63be5b99e`에서 시작해 `c96db3376`에 서버 측 Notion 조회, `11fcfcd1f`에 편집 초안, `ad15d4944`에 빈 폼과 늦은 조회 결과 병합을 구현했다. `POST /api/feedbacks/notion-page`는 관리자 `ORDER` 읽기 권한과 ‘고객의 소리’ 데이터 소스 소속을 확인한다. 서버 전용 변수는 `NOTION_API_TOKEN`이며 기존 `NOTION_API_KEY`는 별도 용도다. 하위 페이지·데이터베이스는 항목만 표시한다. [이전 진행 댓글](https://innovaid.atlassian.net/browse/DL-17765?focusedCommentId=45500) · [Notion 블록 조회](https://developers.notion.com/reference/get-block-children)
