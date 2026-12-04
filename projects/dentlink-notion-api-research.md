# Dentlink FE 기존 Notion 페이지 조회 사전조사

2026-12-04 사무실 Mac에서 조사 전용 대화 `01a24052-ec82-7011-8e21-6896946b7c1e`를 등록했다. 웹 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-client-notion-api-research/dentlink-client`와 대화의 기본 경로가 일치한다. 기준은 `origin/master`의 `63be5b99e`이며 detached HEAD다. 로컬 env 6개를 상속하고 일치를 확인했다.

다음 단계는 사용자가 대상 페이지 URL과 조회할 내용을 알려주면 공식 API의 본문 조회 방법, 페이지 공유·읽기 권한, 브라우저와 앱에 키를 노출하지 않는 서버 연동 방식을 검토하는 것이다. 적용 서비스·Jira·구현 일정은 미정이며 실제 연동 및 제품 변경은 별도 승인 대상이다.

## 2026-12-04 사전조사

회사 워크스페이스의 정해진 페이지 본문은 `GET /v1/pages/{page_id}/markdown`으로 조회할 수 있다. 페이지 링크의 ID, 내부 연결 토큰, 연결의 Read content 권한과 해당 페이지에 대한 접근 권한이 필요하다. 워크스페이스 소유자가 내부 연결을 만들 수 있다. [본문 조회](https://developers.notion.com/reference/retrieve-page-markdown) · [인증과 페이지 공유](https://developers.notion.com/guides/authorization/overview)

Clinic·Lab·Admin 모두 `src/pages/api`를 사용하고, Clinic의 `qa-users.ts`는 서버 설정으로 외부 Jira 조회를 수행한다. FE 소유의 Next.js API 라우트에 서버 전용 토큰과 대상 페이지 매핑을 두고, 공개 범위에 맞게 사용자 권한을 확인한 뒤 필요한 내용만 전달하는 방식이 가능하다. 문서·저장소 기준 검토이며 대상 페이지, 실제 API 응답 및 운영 권한은 미확인이다.
