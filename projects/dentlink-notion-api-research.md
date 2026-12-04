# DL-17765 관리자 VOC 등록

## 2026-12-04 현재 상태

[DL-17765](https://innovaid.atlassian.net/browse/DL-17765)와 연결된 와이어프레임에서 ‘VOC 등록 (관리자) · 진입 · 모두 불러옴’을 확인했다. 피드백 정보를 자동으로 채우고 관리자가 확인·수정 후 확정하는 화면이다. 사용자가 설명한 진입점은 외부 링크의 `notionPageId`이며, 조회·전달이 반복되지 않아야 한다. 조회 직후 호출할 백엔드 API의 계약과 최종 등록 시점은 미확정이다.

사무실 Mac의 기존 대화 `01a24052-ec82-7011-8e21-6896946b7c1e`의 이름은 `[DL-17765] 관리자 VOC 등록`, 워크트리는 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-17765/dentlink-client`이다. 기존 체크아웃을 옮겨 로컬 env를 보존했다. 로컬 브랜치 `feat/DL-17765`의 HEAD는 `63be5b99e`다. 워크트리를 정리한 시점은 구현 착수 전이었다.

## 2026-12-04 Admin 조회 테스트 구현

DL-17765를 진행 중으로 전환했다. `feat/DL-17765`의 미커밋 변경은 Admin의 생성 테스트 페이지, 조회 라우트, 값 없는 `.env.example`이다. 테스트 진입 주소는 `http://127.0.0.1:37765/feedbacks/create?notionPageId=422ce072e82f815aa214ce26b7a513a3`이다. 관리자 주문 읽기 권한과 ‘고객의 소리’ 데이터 소스 소속을 확인한 뒤, 서버 전용 `NOTION_API_TOKEN`으로 Notion의 페이지 속성 JSON을 조회한다. 백엔드 등록은 후속 범위다.

Admin 타입, 변경 파일 ESLint, DLOS 가드, 모의 API 12개 케이스, React StrictMode·리렌더·창 포커스·재연결에서 자동 요청 1회를 확인했다. 로컬 서버에서 미인증 API 401과 원래 링크를 보존한 로그인 화면까지 확인했다. 실제 Admin 토큰을 사용한 결과는 사용자 로그인 후 화면에서 확인해야 한다.

사용자가 Admin 로그인 후 테스트 링크로 진입했다. 화면에 “Admin 서버에 NOTION_API_TOKEN이 설정되어 있지 않습니다.”가 표시돼 Notion 호출 전 중단됐다. 현재 워크트리의 admin/.env.development에 담당자가 같은 이름으로 값을 설정한 뒤 재조회한다. 실제 값·다른 서비스의 env는 열어보지 않았다.

## 조사 세션 개설 당시

2026-12-04 사무실 Mac에서 조사 전용 대화 `01a24052-ec82-7011-8e21-6896946b7c1e`를 등록했다. 웹 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-client-notion-api-research/dentlink-client`와 대화의 기본 경로가 일치한다. 기준은 `origin/master`의 `63be5b99e`이며 detached HEAD다. 로컬 env 6개를 상속하고 일치를 확인했다.

다음 단계는 사용자가 대상 페이지 URL과 조회할 내용을 알려주면 공식 API의 본문 조회 방법, 페이지 공유·읽기 권한, 브라우저와 앱에 키를 노출하지 않는 서버 연동 방식을 검토하는 것이다. 적용 서비스·Jira·구현 일정은 미정이며 실제 연동 및 제품 변경은 별도 승인 대상이다.

## 2026-12-04 사전조사

회사 워크스페이스의 정해진 페이지 본문은 `GET /v1/pages/{page_id}/markdown`으로 조회할 수 있다. 페이지 링크의 ID, 내부 연결 토큰, 연결의 Read content 권한과 해당 페이지에 대한 접근 권한이 필요하다. 워크스페이스 소유자가 내부 연결을 만들 수 있다. [본문 조회](https://developers.notion.com/reference/retrieve-page-markdown) · [인증과 페이지 공유](https://developers.notion.com/guides/authorization/overview)

Clinic·Lab·Admin 모두 `src/pages/api`를 사용하고, Clinic의 `qa-users.ts`는 서버 설정으로 외부 Jira 조회를 수행한다. FE 소유의 Next.js API 라우트에 서버 전용 토큰과 대상 페이지 매핑을 두고, 공개 범위에 맞게 사용자 권한을 확인한 뒤 필요한 내용만 전달하는 방식이 가능하다. 문서·저장소 기준 검토이며 대상 페이지, 실제 API 응답 및 운영 권한은 미확인이다.

## 2026-12-04 본문 블록 조회

사용자가 localhost:3002에서 기존 페이지 속성 조회 성공을 확인했다. 같은 페이지의 글과 이미지를 백엔드에서 구분해 사용할 수 있도록 Admin 조회 API 응답에 `blocks`를 추가했다. 문단·이미지 원본 필드와 순서를 보존하고, 페이지네이션과 중첩 블록을 처리한다. 별도 하위 페이지와 데이터베이스는 항목 정보만 포함한다. Notion 업로드 이미지 URL은 임시 주소다.

Admin 타입 검사, 변경 경로 ESLint, 모의 라우트 8건을 통과했다. 실제 본문과 이미지 표시 확인은 사용자 로컬 조회에 남아 있다. 제품 변경은 미커밋 상태이며 백엔드 등록 계약은 미확정이다.
