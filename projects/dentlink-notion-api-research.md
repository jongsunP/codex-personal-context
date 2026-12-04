# DL-17765 관리자 VOC 등록

## 2026-12-04 FE 초안 편집 인계

- `feat/DL-17765`에 공용 생성폼의 선택적 Notion 조회와 늦은 응답 병합까지 커밋·푸시했다. 원격 HEAD는 `ad15d4944`이며 PR·배포 전이다. 구현 검토와 백엔드 연동이 남아 Jira는 진행 중이다. [제품 커밋](https://github.com/Innvoaid/dentlink-client/commit/ad15d4944461e9c859f816718f1c9cd69d03e169) · [Jira 진행 댓글](https://innovaid.atlassian.net/browse/DL-17765?focusedCommentId=45500)
- 사무실 Mac 워크트리는 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-17765/dentlink-client`, 작업 대화는 `01a24052-ec82-7011-8e21-6896946b7c1e`다.
- 이 워크트리에서 `pnpm --filter dentlink-admin-web dev`로 시작해 로그인 후 [예시 페이지로 VOC 초안 열기](http://localhost:3002/feedbacks/create?notionPageId=422ce072e82f815aa214ce26b7a513a3). 마감 시 3002 포트 서버는 꺼져 있었다.

## 화면과 구현 범위

- 공용 생성폼은 쿼리가 없거나 비면 바로 열리고, 값이 있으면 형식으로 걸러내지 않고 자동 조회를 한 번 시도한다. 관리자 권한과 데이터 소스 범위는 서버에서 확인한다. 오류 응답에는 안내와 함께 직접 작성을 제공한다. 본문의 텍스트와 이미지를 순서대로 옮기고 중첩 블록은 부모 다음에 배치한다. 이미지 캡션은 별도 텍스트 항목이다. 제목·페이지 속성은 원본 JSON에서 볼 수 있다.
- 초기 대기는 최대 5초다. 그 뒤에도 조회 중이면 직접 작성할 수 있고, 같은 화면의 응답이 도착하면 기존 글·이미지 뒤에 한 번만 이어 붙인다. 브라우저의 조회 요청 제한은 60초다. 로딩과 안내는 DLOS, 원본 JSON 접기는 공용 Admin 폼을 사용한다.
- 관리자는 글을 편집·추가·삭제하고 이미지를 미리 보거나 교체·추가·삭제할 수 있다. 새 파일은 브라우저 메모리에 업로드 대기로 보관한다. 원본 JSON은 공용 Admin 폼의 접기 기능을 사용한다. 편집 내용은 현재 화면에서만 유지되며 다시 진입하면 원문부터 시작한다.
- `feedbackDraft.ts`에서 본문을 초안 항목으로 변환하고, `FeedbackDraftForm.tsx`에서 편집 상태를 관리한다. 예시 페이지 ID나 필드 개수를 고정하지 않았다. ID 없이 등록 페이지를 열면 빈 초안에서 시작한다.

## 검증과 다음 작업

- Notion 커넥터로 지정한 실제 원문의 글·콜아웃·이미지 구성을 확인했다. 이전 단계에서 사용자가 실제 Admin의 페이지 조회 성공을 확인했다. 이번 편집 화면의 실제 토큰을 통한 실페이지 대조는 보류 중이다.
- 실제 화면 컴포넌트를 사용한 모의 DOM 검증에서 StrictMode의 진입당 요청 1회, 5초 뒤 직접 작성과 늦은 응답 병합, 본문 순서와 중첩·캡션, 글과 이미지 편집, 업로드 대기 파일의 미리보기 해제, 원본 JSON 보존, 빈 응답·오류·페이지 변경 중 늦은 응답을 확인했다. 별도 모의 데이터로 외부 이미지와 긴 목록 추출을 확인했다. Clinic·Lab·Admin 타입 검사와 린트, DLOS 가드, 공유 패키지 테스트 207건을 통과했다.
- 잘못된 ID 전달, 실패·시간 초과 뒤 작성 유지, 전달값 없는 진입, 원본 보존과 재조회 방지를 모의 DOM으로 확인했다. 서버 경로는 특수문자를 포함한 ID 전달, Notion 오류 응답, 관리자 권한과 데이터 소스 제한을 포함해 모의 9건을 검증했다. [빈 생성폼](http://localhost:3002/feedbacks/create) · [잘못된 ID 예시](http://localhost:3002/feedbacks/create?notionPageId=invalid-id)
- 재개 시 예시 페이지로 실제 원문과 초안을 대조하고 PM의 폼 수정 사항을 반영한다. 이후 등록 시 남은 이미지를 기존 파일 업로드로 처리하고 파일 ID와 텍스트 N개를 전송한다. 필드·순서 표현·중복 등록 방지 계약과 만료되는 Notion 이미지 URL의 파일 확보 시점은 백엔드와 정한다.

## 이전 조회 단계

`63be5b99e`에서 시작해 `c96db3376`에 서버 조회 경로를 구현했다. 브라우저가 같은 출처의 `POST /api/feedbacks/notion-page`를 호출하며 서버가 관리자 `ORDER` 읽기 권한과 ‘고객의 소리’ 데이터 소스 소속을 확인한다. 서버 전용 변수는 `NOTION_API_TOKEN`이며 기존 `NOTION_API_KEY`는 별도 용도다. 페이지 속성과 본문 `blocks`를 함께 반환한다. 하위 페이지·데이터베이스는 항목만 표시한다. [Notion 블록 조회](https://developers.notion.com/reference/get-block-children) · [Notion 파일](https://developers.notion.com/reference/file-object)
