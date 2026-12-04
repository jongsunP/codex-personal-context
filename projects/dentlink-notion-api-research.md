# DL-17765 관리자 VOC 등록

## 2026-12-04 인계

제품 커밋 [`c96db3376`](https://github.com/Innvoaid/dentlink-client/commit/c96db3376167d323c6b05868468945a45d0eb265)을 `origin/feat/DL-17765`에 푸시하고 원격 HEAD 일치를 확인했다. PR·배포 전이며 이 지점에서 작업을 마감했다.

- 작업 브랜치는 `feat/DL-17765`, 기준 커밋은 `63be5b99e`이다. 사무실 Mac 워크트리는 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-17765/dentlink-client`, 작업 대화는 `01a24052-ec82-7011-8e21-6896946b7c1e`다.
- 1차 구현은 Admin에서 외부 링크의 `notionPageId`로 VOC 원문을 조회하는 테스트 폼이다. 리렌더·창 포커스·재연결로 같은 조회를 자동 반복하지 않는다. [작업 카드](https://innovaid.atlassian.net/browse/DL-17765)
- 브라우저가 같은 출처의 `POST /api/feedbacks/notion-page`를 호출하면 서버가 관리자 `ORDER` 읽기 권한을 확인한다. Notion 페이지가 ‘고객의 소리’ 데이터 소스에 속하는지 확인한 뒤 해당 페이지의 본문만 조회한다. 서버 전용 변수는 `NOTION_API_TOKEN`이다. 기존 `NOTION_API_KEY`는 다른 용도로 유지한다.
- 응답에는 기존 페이지 속성과 본문 `blocks` 배열이 함께 들어간다. 문단, 이미지 URL과 캡션, 블록 순서를 보존한다. 긴 목록은 다음 커서로 이어 읽고 중첩 블록은 `children`에 담는다. 별도 하위 페이지·데이터베이스의 내용은 펼치지 않는다. [Notion 본문 블록 조회](https://developers.notion.com/reference/get-block-children)

## 검증

- 사용자가 로컬 Admin에서 대상 페이지의 **속성 JSON 조회 성공**을 확인했다. 블록 조회를 추가한 뒤 실제 페이지 본문·이미지까지 표시됐는지는 다음 확인 항목이다.
- Admin 타입 검사, 변경 파일 ESLint와 DLOS 가드를 통과했다. 페이지 조회 단계에서 모의 API 12건 및 React의 중복 자동 요청 방지를 확인했다. 본문 추가 후 모의 API 8건으로 본문 순서, 중첩 이미지, 페이지네이션, 빈 본문, 권한, 오류와 잘못된 커서 처리를 확인했다.
- 커밋·푸시 훅에서 Clinic·Lab·Admin 타입 검사와 린트, Admin DLOS 가드, 공유 패키지 커버리지 검사를 통과했다. 공유 패키지 테스트는 115건과 92건이 통과했다. 검사에 필요한 Husky, Git 제외 Next.js 타입 선언과 커버리지 기준 파일은 로컬 워크트리에 준비했다.

## 재개 순서

1. 같은 워크트리에서 [로컬 Admin 테스트 페이지](http://localhost:3002/feedbacks/create?notionPageId=422ce072e82f815aa214ce26b7a513a3)를 열어 `blocks`의 글·이미지·순서를 원문과 대조한다.
2. 백엔드에 넘길 필드와 호출 시점, 중복 등록 방지 방식을 확인한다. Notion에 업로드한 이미지 URL은 1시간 유효하므로 영구 보관이 필요하면 파일 저장 주체와 시점을 정한다. [Notion 파일 문서](https://developers.notion.com/reference/file-object)
3. 합의된 계약을 기준으로 폼 자동 채움, 관리자 수정·확정 흐름을 이어간다. 현재 범위는 조회까지다.

변경 파일은 `admin/src/pages/feedbacks/create.tsx`, `admin/src/pages/api/feedbacks/notion-page.ts`, `admin/.env.example`이다.
