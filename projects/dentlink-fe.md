# Dentlink Frontend Coordination

## 2026-12-24 DL-18006 어드민 웹알림 발송 이력 조사

[Leo의 요청](https://innovaid.atlassian.net/browse/DL-18006?focusedCommentId=45956)에 따라 DEV 알림 API와 어드민 조회 필터·표·CSV·CRM 타임라인을 대조한다. 상위 DL-17543 메일 보드 구축은 제외한다. 작업 폴더의 전담 세션 `01a2a64a-cf01-7741-9372-32e747dc6270`이 메인과 동일한 모델·추론·실행 권한으로 시작했다. `origin/master`(접수 시 `867da7245`) 기준으로 `worktrees/dentlink-client-dl-18006`에 조사용 워크트리 준비와 검증을 맡겼다. 전담 세션에서 사용자에게 먼저 보고하고 구현·Jira 변경은 승인 전까지 보류한다.

## 2026-12-24 치과 웹 주문 관련 조사 2건

접수 당시 안내 · 사용자 승인 범위는 전용 워크트리 준비와 조사까지다. 사무실 Mac의 작업 폴더에서 각각 시작했다. 두 세션 모두 메인과 같은 모델·추론·실행 권한을 확인했다. 각 세션이 `dentlink-client`의 최신 `origin/master`(접수 시 `867da7245`)에서 브랜치 없이 아래 경로로 워크트리를 준비하고, Git 등록·로컬 환경 파일 상속 확인 후 사용자에게 직접 조사 결과를 보고한다. 구현과 Jira 변경은 보류한다.

DL-17014는 이후 추가 승인으로 구현·배포와 정리까지 마쳤다. [최종 기록](dentlink-clinic-dl-17014.md).

| 담당 카드 | 확인할 내용 | 전담 세션 | 지정 경로 (Repository 기준) |
|---|---|---|---|
| [DL-17014](https://innovaid.atlassian.net/browse/DL-17014?focusedCommentId=45934) · 상위 DL-17013 | 리메이크 임시 주문 재진입 및 Next에서 현재 선택 불가한 납기일 검증 | `01a2a615-2216-7551-8cb2-e5b114dd2943` | `worktrees/dentlink-client-dl-17014` 정리 완료 |
| [DL-17236](https://innovaid.atlassian.net/browse/DL-17236?focusedCommentId=45935) · 상위 DL-17103 | 결제수단 미등록·주문 제한 시 홈에서 진입한 주문 2단계의 카테고리 펼침과 기존 안내 노출 | `01a2a615-44f7-7873-96c3-22602227e1c3` | `worktrees/dentlink-client-dl-17236` |

## 2026-12-24 DL-18097 기공소 웹 리메이크 배송 정보

[전담 세션 인계](dentlink-remake-shipping-dl-18097.md) · 사용자가 하위 DL-18097을 직접 본인에게 배정했다. DL-18096은 상위 제보로만 두고 실제 조사·브랜치·기록은 DL-18097에 맞췄다. 기공소앱 DL-18099까지 웹·앱 모두 상용 반영됐다. [주문 상세 후속 및 정리](dentlink-clinic-dl-17014.md).

## 2026-12-21 DL-18051 · 치과앱 Case Preference 소개 화면 수정 마감

[DL-18052 상세 기록](dentlink-case-preference-dl-18052.md) · #397 릴리즈 병합과 스테이징 배포 완료. 양 OS 실기기 직접 진입 정상, 푸시 탭 미확인. PM이 상태를 변경하도록 READY FOR QA 유지. 상용 반영 미확인. 전용 작업본과 로컬 브랜치는 사용자 요청으로 삭제했고 원격은 유지했다.

치과앱 `main@a29d84bc`와 `release/v2.2.7@fa9bf848`, 기공소앱 `main@797ccef`와 `release/v1.1.1@1b5a876`을 최신화하고 원격과 일치 확인. 기존 체크아웃은 치과앱 `release/v2.2.7`, 기공소앱 `release/v1.1.0@b1ece9e`을 유지했다. 두 곳 모두 clean이며 통합 QA 워크트리는 변경하지 않았다.

## 2026-12-21 배포 QA 전담 업무 마감

[12/21 QA 최종 기록](dentlink-release-qa-20261221.md) · 웹 #5117·#5118 릴리스 병합, DL-18048 완료·DL-18043 READY FOR QA. 사용자 확인으로 상용 외 배포 완료, 상용은 사용자 담당이며 미배포. 전용 워크트리 3개·로컬 QA 브랜치 4개 정리 완료. 이 전담 업무는 종료하고 신규 QA 요청 시 재개한다. 별도 보류 DL-18000·18001 유지.

## 2026-12-21 배포 전 로컬 정리 · QA 세션 생성 전

- 작업 폴더에서 DL-17717·17718·17765·17535·18044 대화 5개를 보관하고 메인세션만 활성으로 남겼다. 일반 폴더(DL-18000·18001 포함)는 변경하지 않았다. 사용자가 상용 배포를 담당하며, 배포와 QA 완료 여부는 별도로 확인한다.
- 담당 Jira 62건 중 61건 완료. [치과앱 DL-18045](https://innovaid.atlassian.net/browse/DL-18045)만 READY FOR QA. 웹 DL-18044, 메인에서 처리한 [DL-18035](dentlink-client-i18n.md), 배포 전 확인 DL-18046은 완료다. 사용자 답변과 기존 상태를 유지했다.
- 웹 v1.97.0 `60fa529d3`, 치과앱 v2.2.7 `d085483c`, 기공소앱 v1.1.1 `1b5a876`의 병합 이력을 대조했다. **기공소앱**은 로컬 릴리즈 `0c64eae` 이후 원격에 [#84](https://github.com/Innvoaid/dentlink-lab-app/pull/84) DL-18031 링크톡 문구 변경이 추가됐다. 배포 직전 실제 사용 경로와 커밋을 확인한다.
- 로컬에서 DL-17535와 DL-18044·18045의 웹·치과앱 워크트리 4개, 원격과 같은 파생 브랜치 20개(웹 12·치과앱 2·기공소앱 6)를 정리했다. DEV #5047의 마지막 수정은 #5052에 포함된 커밋과 패치가 같고, 치과앱 #389는 철회한 제안이다. 제품 원격·태그·stash 및 복구 참조는 유지했다.
- 원본 기능 브랜치 6개(웹 DL-17535·17717·17765·17896, 치과앱 DL-17535, 기공소앱 DL-17718)는 상용 전 보존했다. 세션 보관 후 웹 DL-17717·17765 작업본은 사라져 있었고, 남은 빈 상위 폴더와 빈 pnpm 캐시를 정리했다. VOC 전용 환경 파일의 별도 보존 여부는 미확인이다.
- 12/24 후속 · 상용 배포와 사용자 정리 요청을 확인하고 기존 보존 대상인 기공소앱 로컬 `feat/DL-17718`·`release/v1.1.1`과 웹 주문 상세 로컬 브랜치를 [정리했다](dentlink-clinic-dl-17014.md). 다른 작업은 유지했다.
- 오전 정리 직후 `Repository/`에는 원본 프로젝트 5개와 `worktrees/`가 있고 파생 워크트리는 0개다. [경로 규칙](../SESSION_WORKFLOW.md#git-repository-and-worktree-location)에 따라 새 작업은 `worktrees/<repo>-<task>/`가 곧 Git 루트다.
- 후속 QA는 [주문 상세](dentlink-lab-order-detail-dl-17717.md) · [관리자 VOC](dentlink-notion-api-research.md) · [보류 주문](dentlink-unified-notification-center.md) · [알림 설정](dentlink-notification-member-dl-18044.md) 기록에서 시작한다. 실제 배포 기준을 확인한 뒤 새 QA 브랜치를 사용한다.

## 12/21 오전 배포 전 확인 · FE 검토 완료

[DL-18036](https://innovaid.atlassian.net/browse/DL-18036) · 치과 웹 DL-18044·앱 DL-18045 권한별 FE 검토 완료. 정상 응답 기준 추가 개발 없음. 사용자가 앱 멤버 병원명 미노출을 확인했고 배포는 직접 진행한다. [DL-18046](https://innovaid.atlassian.net/browse/DL-18046)은 Jira 완료. 상용 반영 완료로 간주하지 않는다. [검토 근거](dentlink-notification-member-dl-18044.md)

- 사용자가 [ISV 배너](https://innovaidhq.slack.com/archives/C09613TBE5A/p1797580522397239)를 올렸다. CDN PNG 응답 200, 814004바이트(10:42 KST).
- [금요일 14:38 심사 준비 안내](https://innovaidhq.slack.com/archives/C09613TBE5A/p1797572334187149) 후 19:13 [#395](https://github.com/Innvoaid/dentlink-app/pull/395)가 병합됐다. 오늘 release/v2.2.7 d085483c의 직전 커밋은 cf6f8401. [10:22 STG](https://innovaidhq.slack.com/archives/C0CC487CPRQ/p1797816143325809)는 같은 릴리즈의 ISV QA(iOS v368·Android v367). 정확한 빌드 SHA가 없고 번들 조회는 403. 당시 양 OS 상용 OTA는 2.2.6 v91. 중복 배포가 필요하다는 근거는 없다. DL-18036에는 웹 버전만 지정됐고 앱 하위 수정 버전은 비어 있다.
- 웹 release/v1.97.0 60fa529d3과 stage b2dd00f4d 트리 동일. 치과·어드민 12/21, 기공소 12/18 STG Actions 성공. 기공소앱 release/v1.1.1 0c64eae STG iOS v97·Android v96, 양쪽 상용 v24. 오늘 세 버전 모두 Jira 미출시. [업무별 목록](work-todo-checkpoint.md).

## 12/18 DL-18036 · 치과 알림 설정 멤버 병원명 · 웹 STG 시작, 앱 병합 완료

[전용 세션 기록](dentlink-notification-member-dl-18044.md) · 작업 폴더 `01a2888c-e8df-7953-8225-02af693f6a57`. [웹 DL-18044](https://innovaid.atlassian.net/browse/DL-18044) [#5114](https://github.com/Innvoaid/dentlink-client/pull/5114) → v1.97.0, [앱 DL-18045](https://innovaid.atlassian.net/browse/DL-18045) [#395](https://github.com/Innvoaid/dentlink-app/pull/395) → v2.2.7. 두 PR 관리자 스쿼시 병합. 웹 [#5115](https://github.com/Innvoaid/dentlink-client/pull/5115) stage 일반 병합 후 세 서비스 배포 대기열 등록 확인. 앱은 사용자 지시로 CodePush 없이 병합만 완료했다. 하위 두 건 READY FOR QA. 배포 완료 추적 없이 대기.

DL-18044는 같은 Mac에서 첫 실행만 `workspace-write`·`on-request`로 시작했다. 설정 변경 후 두 차례 후속 실행에서 메인과 같은 `danger-full-access`·`never`를 확인했다. 새 채팅은 [생성 시 실행 권한 대조](../AI_WORKFLOW.md#new-session-permission-matching)를 적용한다.

## 2026-12-14 기공소 주문 상세 Amplitude 조사 인계

메인에서 [슬랙 요청](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1797218248265759)과 노션·코드를 대조해 기존 웹 DL-17717과 기공소앱 DL-17718 채팅에 [조사 결과와 확인 사항](dentlink-lab-order-detail-dl-17717.md)을 전달했다. 추가 구현은 사용자 지시 대기이며 앱은 명세 확정도 필요하다. 기획 문의는 사용자가 필요시 직접 진행한다.

## 2026-12-14 DL-17718 기공소앱 주문 상세 인계

기공소앱은 `작업 폴더`의 Codex 채팅 `DL-17718 기공소앱 주문 상세 개편 인수인계`(`01a272c6-d15c-7913-9406-bf76d60c7c51`)로 인계했다. 기존 `/Users/parkjongsun/Repository/worktrees/dentlink-lab-app-dl-17718`의 `feat/DL-17718@2ab153e`와 [PR #67](https://github.com/Innvoaid/dentlink-lab-app/pull/67)을 이어받는다. 첫 요청 범위는 이력·현재 상태 확인과 사용자 브리핑까지다. 웹 DL-17717은 기존 전담 채팅이 계속 맡는다.

메인은 이전 담당자가 남긴 PR 생성 기록 세 파일을 정리했다. 앱 채팅은 사용자 승인 후 기존 리뷰 결과와 판단 근거부터 확인하고 남은 범위를 이어간다. [앱 검증 기록과 재개 지점](dentlink-lab-order-detail-dl-17717.md)

## 2026-12-08 DL-17718 기공소앱 주문 상세 플래닝 인계 (사무실 Claude 메인)

- 사용자 결정: DL-17321 중 기공소앱 DL-17718만 따로 플래닝부터 한다. 웹 DL-17717은 다른 에이전트가 진행했고 API를 기다리는 중이다. 앱 디자인은 일부 초안이다([Figma 109:13089](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=109-13089), 수정될 수 있음).
- 메인이 전용 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-lab-app-dl-17718`(Git 최상위, `feat/DL-17718` ← `origin/main@7e58ef9`, upstream 없음, 로컬 env 복사)를 만들었다. Claude 작업 세션 `local_3f20a341-493d-4f8c-9d37-6e97f79d35e2`("DL-17718 기공소앱 주문 상세 개편 (작업 세션)", opus-5-5/high, top-level 분리)에 넘겼다.
- 범위: 파악과 플래닝만 한다. 확정 / 초안 / 대기를 나누고, 웹 기록과 API·정책을 대조한다. 구현은 사용자 지시 후에 한다. 보고는 그 세션에서 직접 하고, 메인은 추적하지 않는다.

## 2026-12-07 작업 폴더 정리

- DL-17588·DL-17594·DL-17674·DL-17713·DL-17727 채팅 5개를 보관하고, 전용 웹·치과앱 워크트리 6개와 로컬 작업 브랜치 8개를 정리했다. 치과앱 `release/v2.2.6`은 원격보다 두 커밋 뒤이고 고유 커밋이 없어 로컬 참조만 정리했다. 원격 릴리즈는 유지하며 CodePush는 사용자가 진행한다.
- 작업 폴더에는 메인과 DL-17321(웹 DL-17717·기공소앱 DL-17718), DL-17765, DL-17535를 유지한다. 일반 폴더의 LBX는 당시 별도로 유지했으며, 12월 8일 상용 배포 후 사용자 요청으로 마감했다. DL-17594는 `READY FOR QA`이고 나머지 정리 대상 네 건은 Jira 완료였다.

## 현재 Codex 프로젝트 배정 · 2026-11-30

- **작업 폴더**(이전 표시명 프로젝트 폴더)에는 메인세션과 메인이 배정하는 새 업무 세션을 둔다. 이 Mac의 데스크톱 프로젝트 ID는 `4a13e754-960d-4ca3-b716-8f7a19311b64`다.
- **일반 폴더**(이전 표시명 일반)는 사용자가 직접 필요한 세션이나 나중에 볼 대화를 모아두는 곳이다. 이 Mac의 데스크톱 프로젝트 ID는 `d330efea-adf4-4dd9-9516-c055f14531ce`다. 기본 경로는 두 프로젝트 모두 `~/Repository`이고 새 세션 배정과 정리는 프로젝트 소속으로 판단한다.
- 다른 기기에서 같은 세션을 계속 쓸 때는 기존 Mac에 원격으로 연결한다. 독립 기기에서는 이 기준으로 그 기기의 로컬 프로젝트를 구성할 수 있다. 아래 과거 기록의 폴더명·소속표는 기록 당시의 상태다.

## 2026-12-07 신규 워크트리 배치와 채팅 기본 경로

사무실 Mac의 Codex Worktree root는 `/Users/parkjongsun/Repository/worktrees`다. 앞으로 메인은 세션에 `worktrees/<저장소명>-<작업명>`까지의 정확한 목적지를 지정한다. 채팅은 `작업 폴더`에 모은다. 담당 세션은 지정 경로와 Git 최상위·등록 경로가 일치하는지 확인하고 그 워크트리에서 파일·Git·테스트·서버를 다룬다. 채팅의 기본 경로는 기존 `Repository`여도 되며 사용자가 명시적으로 요청할 때만 맞춘다. 기존 워크트리(DL-17765 포함)는 현 위치에서 마무리한다. [공통 생성 지침](../SESSION_WORKFLOW.md#git-repository-and-worktree-location)

## 2026-12-04 · Notion 페이지 조회 사전조사 인계

Notion API로 기존 페이지를 조회하는 FE 사전조사를 작업 폴더의 전용 대화 `01a24052-ec82-7011-8e21-6896946b7c1e`에 인계했다. 웹 `origin/master@63be5b99` 기준 전용 워크트리 `worktrees/dentlink-client-notion-api-research/dentlink-client`와 대화 기본 경로가 일치한다. Jira·구현 단계 전이며 대상 Notion 페이지 주소와 필요한 내용을 해당 대화에서 확인한다.

## 2026-12-03 작업 세션 운영 정리

- [DL-17321 기공소 주문 상세](https://innovaid.atlassian.net/browse/DL-17321) 중 Frankie 담당 [웹 DL-17717](https://innovaid.atlassian.net/browse/DL-17717)·[기공소앱 DL-17718](https://innovaid.atlassian.net/browse/DL-17718)은 전담 세션 `01a23b6d-e06a-78f3-8fb3-203cb52d1506`이 소유한다. [구현 전 개발 가이드](dentlink-lab-order-detail-development-guide.md)에 디자인·댓글·현행 제품 대조와 미결정을 정리했다. 구현은 별도 승인 대기다.

- [Slack 문의](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1796278152397349) 확인은 작업 폴더의 조사 세션 `01a23a89-9d0f-7380-be6a-5f8857fb0379`에 인계했다. 담당 세션이 원문·답글 확인 후 사용자에게 보고한다.

- DL-17727 치과 웹 신규 픽업 및 확정 안내 문구 [후속 PR #5013](https://github.com/Innvoaid/dentlink-client/pull/5013)까지 웹 1.96.0에 병합됐다. 사용자 배포 완료 보고, Jira READY FOR QA 확인. [전담 세션·검증·재개 기록](dentlink-pickup-confirmation-dl-17727.md)

- **접수와 인계** — Jira 링크만 받으면 새 세션·전용 워크트리로 조사할지 먼저 확인한다. 같은 방식으로 해 달라는 요청은 바로 배정한다. 메인은 전달 후 대기하고, 요청받으면 담당 세션의 Git 기록으로 현황을 종합한다. [접수 기준](../SESSION_WORKFLOW.md#new-work-intake-and-session-routing)
- **워크트리** — 초기 세 세션에서 생성 경로를 한 단계 옮긴 탓에 채팅 경로가 어긋났고, 기존 워크트리를 원래 위치로 복구했다. 이후 신규 세팅에는 위 12/7 기준을 적용한다. [경로 기준](../SESSION_WORKFLOW.md#git-repository-and-worktree-location)
- **보고** — 첫 보고는 요청·조사 결론, 대상 서비스, 착수 가능 여부와 난이도를 짧게 전달한다. 확인이 필요하면 누구에게 무엇을 물을지 적고 개발 지시를 기다린다. 구현을 시작하면 주요 단계에 진행 상황을 알리고, 마무리 때 실제 커밋·푸시·PR 단계, 검증 환경과 결과, 남은 문제를 보고한다. [보고 기준](../SESSION_WORKFLOW.md#concise-status-briefings)
- **검증 화면** — 웹·앱의 실제 화면을 확인할 때는 세션에서 확인 항목과 같은 탭·주소 또는 기기 화면을 여는 방법을 안내한다. 사용자 화면의 포커스는 유지한다. 오늘 배정한 DL-17588, DL-17674, DL-17713, DL-17594 네 세션에 전달했다. 완료된 검증은 반복하지 않고 진행 중이거나 다음에 수행할 검증부터 적용한다. DL-17588 후속 인계에 따라 웹은 각 워크트리의 실제 프로젝트 주소를 전용 포트로 열고 해당 세션의 Codex 내부 탭에서 직접 검증한다. 모의 응답은 시작 전에 밝히고 DEV 연동 결과와 구분한다. [화면 확인 기준](../SESSION_WORKFLOW.md#local-development-and-user-preview)

## 11/30 배포 및 정리

- **Jira:** 담당 카드 DL-17582·17583·17604·17615·17625·17635·17644·17645·17650·17665·17671·17688 모두 완료. 실제 웹 릴리즈 PR과 대조해 DL-17582·17583·17604·17625·17665에 빠진 웹 v1.95.0만 추가했다. 치과앱의 Jira 2.2.6은 11/25 바이너리 출시 건이며 오늘 OTA용 별도 버전은 조회되지 않았다. [웹 릴리즈](https://innovaid.atlassian.net/projects/DL/versions/15340/tab/release-report-all-issues)
- **치과앱:** 2.2.6 iOS·Android 상용 CodePush v90 활성·필수·100%. 리뷰 3건 정리 후 사용자가 18:40 KST에 PR #372를 main에 병합했고 Git 태그 v2.2.6.1이 병합 커밋을 가리킨다. [배포·리뷰 근거](dentlink-app.md)
- **기공소앱:** 사용자가 앱 개발자의 1.1.0 상용 배포 완료를 전달했다. [기공소앱 기록](dentlink-lab-app.md)
- **웹:** release/v1.95.0의 `1faf06ff`에서 clinic·clinic-ohio·lab·admin 운영 태그를 생성했다. 기공소·어드민 배포 성공. 18:43 KST에 치과 웹은 빌드 성공, 서울·오하이오 배포 진행 중이었다. 이후 사용자가 웹·양앱 상용 배포와 로컬 정리 완료를 최종 확인했다. [치과](https://github.com/Innvoaid/dentlink-client/actions/runs/46390685108) · [기공소](https://github.com/Innvoaid/dentlink-client/actions/runs/46390864388) · [어드민](https://github.com/Innvoaid/dentlink-client/actions/runs/46390952820)
- **인계:** 웹 [PR #5001](https://github.com/Innvoaid/dentlink-client/pull/5001)은 release/v1.95.0 → master 충돌로 미병합이다. 사용자가 담당자에게 확인을 맡겼다. 운영 태그 배포는 독립적으로 진행되며 메인세션은 추가 요청까지 대기한다.
- **로컬:** 아래 기존 정리를 확인하고, 검사 결과가 기록된 치과앱 릴리즈 테스트 임시 폴더와 빈 병원 전환 조사 폴더를 제거했다. 9/7 웹 Playwright 실행 보고서(약 39 MB)는 휴지통으로 옮겼다. 제품 checkout은 clean, 로컬 env는 파일 존재·ignore만 확인했다. 개인 컨텍스트 정본은 Repository 바로 아래 main이다. 후속 요청으로 Orca가 11/27 만든 준비용 워크트리도 정리했다. 이 Mac의 생성 프로세스 종료, 열린 파일 없음, 미커밋·미추적·ignored 파일 없음, HEAD의 원격 main 포함을 확인한 뒤 잠금을 풀고 Git으로 제거했다. 개인 컨텍스트의 등록된 작업본은 Repository 바로 아래 main 하나다.
- **재개:** 완료된 FE 건은 새 QA나 변경 요청이 오면 상세 기록에서 재개한다. [미완료 업무 목록](work-todo-checkpoint.md)과 [LBX 최종 배포 기록](dentlink-client-lbx.md)를 따른다. 설치 앱의 ‘작업 폴더’와 ‘일반 폴더’는 앱 도구에 로컬 프로젝트로 등록돼 있다. ‘차량관리’는 이 Mac의 사용자 지정 섹션 설정에서 확인했다. [OpenAI 용어와 확인 범위](../SESSION_WORKFLOW.md#openai-대화프로젝트사이드바-용어)

## 11/30 FE 작업 종료 건 재개 기준

- **로컬 정리 완료** — FE 작업 세션 10개를 보관하고 워크트리 12개(웹 8·치과앱 3·기공소앱 1), 동일한 원격 커밋이 확인된 로컬 브랜치 21개(웹 13·치과앱 6·기공소앱 2)를 정리했다. E2E·병원 전환에서 먼저 정리된 것까지 포함해 비어 있던 관리 폴더도 제거했다. 현재 작업 폴더에는 메인세션만 있다. 일반 폴더의 기존 대화는 사용자가 관리하며, 제품 추가 워크트리는 LBX 하나다. 이전 세션·워크트리 정리 단계에서는 원격 브랜치·Jira·배포를 변경하지 않았다.
- 웹 로컬은 `master`와 LBX(`feature/DL-16387`) 브랜치·워크트리만 남겼다. `feat/DL-16140-history-followup`과 `feat/DL-17625`의 유일한 로컬 커밋은 각각 배포된 PR #4953·#4951과 패치가 일치해 정리했다. 원격과 동일한 로컬 `release/v1.95.0`도 삭제했다. 원격 릴리즈와 PR #5001은 담당자가 이어서 쓸 수 있다. 출력 작업의 기존 복구 stash `545ea5c86`는 별도다.
- 사용자가 오늘 배포 대상과 QA 대기 건도 현재 FE가 할 일을 끝냈으면 작업 세션을 보관하고 불필요한 로컬 작업본을 정리하도록 요청했다. 추가 수정은 메인에서 아래 기록과 원격 PR을 기준으로 접수한다. 이 정리는 운영 배포나 QA 완료 판정이 아니다.
- **치과앱 DL-17688**은 조사 후 구현까지 마쳤다. [PR #371](https://github.com/Innvoaid/dentlink-app/pull/371)이 앱 2.2.6에 병합됐고 스테이징 iOS v366·Android v365, 개발 양 OS v163에 반영됐다. 당시 QA 인계 항목은 다른 치과의 본인 담당 주문에서 로그인 유지·평가 저장·Reviewed 재조회다. [상세 기록](dentlink-client-order-feedback.md)
- **웹·앱 구현 건**은 아래 11/30 릴리즈 점검을 기준으로 한다. [주문 납기 재선택](dentlink-order-pvs-tat-dl-17665.md), [라벨 출력](dentlink-lab-batch-label-print.md), [배송 패널](dentlink-lab-shipment-panel-visibility.md), [관리자 앱 랜딩·읽음 표시](dentlink-admin-app-landing-url-dl-17643.md), [관리자 피드백 썸네일](dentlink-client-order-feedback.md), [알림 이력·푸시](dentlink-unified-notification-center.md), [주문 이벤트](dentlink-feedback-amplitude-audit.md)에서 재개한다.
- **조사 건**은 [해외 접속](dentlink-overseas-api-access-investigation.md), [앱 미지원 기능 우선순위](dentlink-mobile-web-app-parity.md), [병원 전환](dentlink-office-switch-dl-17683.md), [E2E 알림 정책](dentlink-e2e-workflow-dl-17636.md)에 남아 있다. LBX 운영 전환 보류와 상시 API 사용처 확인은 각각 기존 세션을 유지한다.

## 11/30 배포 전 Frankie 담당 범위 점검 당시 이력

- 웹 1.95.0 직접 PR 8개(#4945·4951·4952·4953·4969·4983·4987·4990), 치과앱 2.2.6의 세 변경(#369), 기공소앱 1.1.0 두 변경(#56·58)을 Jira·배포 공지·최종 릴리즈 코드와 대조했다. 해당 PR은 병합 및 GitHub 검사 성공, 미해결 리뷰 스레드 0개였다. 최종 코드의 양 앱 푸시 탭·주문 이벤트와 웹 관리자 읽음·배송 패널 분기를 확인했다. 릴리즈와 일치하는 기공소 웹 출력 테스트 31개가 통과했다.
- 담당 FE 구현과 요청받은 Jira 정리는 완료했다. DL-17644·17665·17671의 Jira 상태는 READY FOR QA다. DL-17654의 주문 작성 중 납기 재선택은 FE 완료이며, 기존 주문에 픽업만 추가할 때 납기를 자동 연장하는 것은 별도 BE 범위다. 출력 실물 QA는 별도이며 병원 전환 DL-17683은 기획이 백로그로 돌렸다.
- 배포 전 점검은 여기서 종료했다. 점검 당시 웹 3종은 스테이징까지 반영됐고 상용 태그 기준은 `release/v1.95.0@21eeae7e`였다. `stage`에는 LBX도 포함돼 있었다. 양 앱의 이번 상용 CodePush도 실행 전이었다. 사용자가 상용 배포를 직접 조율하므로 메인 세션은 다음 요청까지 대기한다.

- 후속 정리: DL-17644에 웹 v1.95.0, DL-17635·17645에 기공소앱 1.1.0 수정 버전을 연결했다. DL-17645의 웹 버전도 유지했다. 치과앱 DL-17671은 11/25 출시된 바이너리와 이번 OTA를 구분하여 [댓글 45411](https://innovaid.atlassian.net/browse/DL-17671?focusedCommentId=45411)에 2.2.6 스테이징·개발 반영을 기록했다. 개발 당시 양 OS에서 치과앱 신규 주문 납기 재선택과 양 앱 푸시 표식 진입을 확인했다. Android 보류 주문 Review Order는 기존 모바일 미지원 경로로 화면 검증하지 못했고, 기공소앱 이벤트는 코드 분기 검증까지다.

## 앱 릴리즈 대상 판단 · 2026-11-30

- 치과앱은 기존 상용 2.2.6용 CodePush가 목적이다. 대상 판단 당시 iOS 상용·양 플랫폼 스테이징 설치 빌드는 2.2.6, 스테이징 OTA는 2.2.7이었다.
- [2.2.6 반영 PR #369](https://github.com/Innvoaid/dentlink-app/pull/369)에 #366 푸시 알림센터 전체 탭, #367 주문 상세·컨펌 이벤트, #368 PVS·픽업 변경 시 납기 재선택을 옮겼다. 세 패치 일치, 관련 테스트 161개·픽업 검증 21개·이벤트 시나리오 11개 통과. TypeScript 기존 오류 7개 동일.
- [2.2.7 되돌림 PR #370](https://github.com/Innvoaid/dentlink-app/pull/370)은 세 건만 역순으로 되돌렸다. 최종 파일 전체가 동료의 네이티브 주문 상세 #365 직후와 일치한다. 테스트 129개 통과. 네이티브 주문 상세 스위트는 기존 Jest의 네이티브 의존성 로드 문제로 실행되지 않았다.
- 사용자가 두 PR을 머지했다. #369의 2.2.6 머지 커밋 `27581a1a`은 검증한 PR과 파일 전체가 일치하고, #370의 2.2.7 머지 커밋 `c8a3fd6e`도 #365 직후와 일치한다.
- 기공소앱은 [앱 담당자의 11/30 배포 공지](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1795654972291649)와 양 플랫폼 설치 빌드가 1.1.0으로 일치한다. 확인 당시 iOS 1.1.0은 수동 출시 대기였다. `release/v1.1.0`에 있는 #56·#58을 유지한다. 배포·Git·Jira 상태를 변경한 기록이 아니다.
- 11/30 치과앱 `release/v2.2.6@27581a1a`에서 스테이징(iOS v365·Android v364)부터 개발(양 OS v162)까지 배포했다. 네 건 모두 대상 2.2.6, 활성·필수·100%로 확인했다. 사용자가 iOS 스테이징 2.2.6.365에서 주문 상세 Amplitude 이벤트 중복 해소를 확인했다. 푸시 진입 시 전체 알림 표시와 PVS·픽업 변경 후 납기 재선택은 코드 반영·자동 검증 완료, 사용자 QA 미확인이다. 치과앱 상용 CodePush는 사용자가 별도로 요청할 때 진행한다.
- 기공소 두 변경은 스테이징 1.1.0(v78)으로 이미 배포했다. [기공소 담당자 공지](https://innovaidhq.slack.com/archives/C09613TBE5A/p1795686124863139)에 따르면 스토어 수동 출시 후 추가 CodePush 예정이며, 확인 시 양 플랫폼 상용 최신 OTA는 1.0.6(v22)이었다. 기공소 배포는 담당자 소관이다.

## 치과 웹 병원 전환 오류 조사 접수 · 2026-11-30

- [DL-17683](https://innovaid.atlassian.net/browse/DL-17683) 스테이징 `/office/managed`에서 병원 변경 시 새로고침 후 선택이 유지되지 않는다는 제보. 상위 Frankie 담당, [하위 DL-17684](https://innovaid.atlassian.net/browse/DL-17684)는 Tom 담당이다.
- 같은 프로젝트에 조사 세션 `01a22a86-3720-7cf0-8c40-08dc30afd893`을 만들고 제품 워크트리 준비와 첨부 로그·스크린샷·스테이징 배포 소스 대조를 인계했다. [담당 세션의 조사 기록](dentlink-office-switch-dl-17683.md)

## DL-17665 주문 PVS·픽업 변경과 TAT 요구 조사 인계 — 2026-11-27

- 사용자가 [DL-17665](https://innovaid.atlassian.net/browse/DL-17665)의 의미부터 이해하고 싶다며 별도 세션·worktree 조사만 요청했다. 대상 본문/댓글0개와 상위 DL-17654 본문/댓글1개를 읽었다. 하위는 주문4단계 PVS 추가·해제 시 기존 TAT를 초기화하고 서버의 가능한 가장 빠른 날짜를 선택할 UI를 요구한다.
- 제목의 픽업 날짜 수정, 본문의 PVS 추가·해제, 상위의 주문작성/주문수정/별도 픽업 추가 범위가 일치한다고 가정하지 않는다. 상위는 주문4단계를 정상으로 설명하지만 하위는 문제라고 적어 진입경로·현재 코드 대조가 필요하다. 상위의 별도 픽업 자동 납기 연장/+3·+5일/팝업 요구를 이번 하위 구현으로 자동 확대하지 않는다. 작성자의 과거 테스트 기억도 확인된 회귀 근거가 아니다.
- 같은 프로젝트 묶음에 **주문 PVS·픽업 변경 시 TAT 요구 조사 · DL-17665** (`01a21b8e-7123-75b0-9688-08e7c882c406`)를 생성하고 현재 메인 턴에서 확인한 `gpt-6-astra` / `xhigh`를 지정했다. 새 세션이 최신 origin/master 기준 Repository 아래 web detached worktree를 직접 준비한다. 주 checkout/메인 cwd/다른 작업은 변경하지 않는다.
- 확인 범위: 작성·수정4단계의 PVS/픽업일/TAT 상태와 API 호출, 웹 PC·모바일·앱 WebView 영향, 필요한 최소 이력 및 확정/미확정 요구 구분. 제품 수정·기능 브랜치·테스트 실행·Jira/PR·배포는 승인하지 않았다. 초기 전달 시점이므로 실제 worktree 준비와 조사 결과를 선행 완료로 적지 않는다.
- 담당 세션은 쉬운 예시로 요구의 뜻·현재 동작/범위·남은 질문을 사용자에게 직접 보고한다. 메인은 초기 등록·전달 확인 후 진행 폴링/중복 조사를 하지 않는다. 상세 기록은 담당 세션의 `projects/dentlink-order-pvs-tat-dl-17665.md`에 맡긴다.

## DL-17643 댓글 45364 — 관리자 appLandingUrl 표시 확인 인계, 2026-11-26

- [지정 댓글](https://innovaid.atlassian.net/browse/DL-17643?focusedCommentId=45364)을 읽었다. 관리자 `/notifications/web`에서 기존 랜딩 URL 외 **appLandingUrl도 표시**해 달라는 Leo의 제안이다. 상위 본문의 읽음 표시 개선·전체 알림센터·native 앱 변경은 이번 범위가 아니다.
- 같은 프로젝트 묶음에 **관리자 앱 랜딩 URL 표시 · DL-17643 후속** (`01a2169c-f4aa-7d40-a5cf-1141de706c9a`)을 생성했다. 이번 메인 턴에서 확인한 `gpt-6-astra` / `xhigh`를 지정했고, 초기 작업은 현재 데이터/타입·표시 구조와 최소 수정 범위 확인이다. 사용자가 먼저 확인을 요청했으므로 구현은 보고 후 다음 지시를 기다린다.
- 새 세션에 최신 `origin/master` 기준 별도 worktree를 Repository 아래에 직접 준비하고 **feat/DL-17643-app-landing-url** 브랜치를 만들도록 전달했다. 이름만 DL-17643으로 쓰지 말고 부수 범위를 드러내라는 사용자 요청을 반영했다. 원래 주 checkout은 clean master이나 원격 추적보다 뒤여서 새 세션에서 fetch 후 기준을 확인한다. 메인의 cwd·주 checkout·다른 작업은 바꾸지 않았다.
- 별도 DL-16140 어드민 후속 PR #4953과의 접점은 필요한 범위만 확인하며, 선행 변경이 부족해도 임의 통합하지 않는다. Jira 하위 DL-17644 [FE]가 있지만 이번 확인 요청으로 제목/본문/상태/댓글·PR·배포를 변경하지 않는다.
- 설정·조사 결과는 담당 세션에서 사용자에게 직접 보고한다. 메인은 초기 등록/전달을 확인하고 진행을 폴링하지 않는다. 상세 기록은 담당 세션의 `projects/dentlink-admin-app-landing-url-dl-17643.md`에 맡긴다. 이 항목은 최초 인계 기록으로, worktree 준비 완료와 실제 조사 결과를 선행 확정하지 않는다.

## 2026-11-25 일일 보고 저장·대기

- 사용자가 확인한 [오늘 요청·결과 표](dentlink-fe-daily-2026-11-25.md)를 보존했다. 완료 목록이 아니라 오늘 접수·후속 요청을 기준으로 업무·조사·환경 관리·지침을 짧게 정리한다. 앞으로도 같은 형식을 사용하며 상세 근거는 각 담당 체크포인트가 정본이다.
- DL-17636은 담당 기록에서 조사·worktree 준비 완료 및 사용자 지시로 저장 후 대기를 확인했다. 아래 최초 인계 시점의 준비 대기 표현보다 해당 최신 체크포인트를 우선한다. 메인은 새 조사나 세션 진행 폴링을 하지 않는다.
- 추가 확인: 실제 개인 컨텍스트는 `/Users/parkjongsun/Repository/codex-personal-context` 하나, 기존 remote는 `https://github.com/jongsunP/codex-personal-context.git`이다. Git worktree 등록도 원본 하나이고 `dentlink-fe-main-context`는 없다. 이번 기록 변경 전 로컬·원격 main은 `e9862fd`로 일치하고 clean이었다. 이후에도 이 원본 한 곳에 기록·commit/push한다.
- 다른 디바이스·에이전트는 같은 원격을 동기화하고 공통 지침·이 문서·상세 체크포인트를 읽어 요청/결과/재개 지점을 인계받는다. 채팅 자체나 로컬 실행 환경의 자동 복제를 뜻하지 않는다. 이번 저장 이후 메인세션은 보관하지 않고 추가 변경 없이 대기한다.

## DL-17636 E2E 실행·알림 정책 조사 인계 — 2026-11-25

- [DL-17636](https://innovaid.atlassian.net/browse/DL-17636) 본문 확인 후 같은 프로젝트 묶음에 **E2E 실행·알림 정책 조사 · DL-17636** (`01a2125e-41c6-7221-9255-7629c3a4b101`) 세션을 만들었다. 현재 메인과 같은 `gpt-6-astra` / `xhigh`를 지정했다.
- 범위는 웹 E2E의 DEV/STG/PR 실행 조건, 배포와 E2E 분리 상태, 실패 판정 및 Slack 알림 정책의 읽기 전용 조사다. STG만 발송 등의 본문 예시는 확정 정책이 아니며, 코드·workflow·Jira 변경이나 테스트 실행·PR·배포는 승인되지 않았다.
- 새 세션이 최신 `origin/master` 기반 detached worktree를 Repository 아래에 직접 준비하고 실제 경로·Git 등록·persisted cwd·로컬 env 상속을 확인하도록 전달했다. 초기 생성 cwd는 정상 존재하는 Repository이며, worktree 준비 완료 여부는 담당 세션의 설정 결과로 구분한다. 메인의 cwd와 제품 주 checkout은 전환하지 않는다.
- 조사 결과·권장안·필요한 결정은 담당 세션이 사용자에게 직접 보고한다. 상세 기록은 `projects/dentlink-e2e-workflow-dl-17636.md`에 맡기고 메인은 초기 전달 확인 후 조사 진행을 폴링하지 않는다.

## 문제 해결 접근 방식 정정 — 2026-11-25

- 사용자의 핵심 지적은 경고 현상 자체가 아니라 에이전트가 작은 경로 문제를 관리용 worktree·새 메인 생성으로 확대하고, 실패한 도구 경로와 검증되지 않은 해결 약속을 반복하여 불필요한 작업을 만든 접근 방식이다. 단순 앱 이슈로 축소해 기록하지 않는다.
- 공통 `SESSION_WORKFLOW.md`의 Proportionate Troubleshooting과 AGENTS에 기존 구조 보존·최소 변경·새 근거 없는 실패 경로 중단·임시 자원 필요성/회수 가능성 확인·역량 한계의 정확한 보고·검증 후 완료 판단을 반영했다. 에이전트 제안에 대한 사용자 승인을 잘못된 접근의 정당화로 사용하지 않는다.
- 환경 정리와 테스트는 아래와 같이 완료됐으며, 이번 지침 정리 때문에 추가 세션·폴더·제품 작업을 만들거나 기존 기능을 다시 점검하지 않는다.

## 신규 세션 테스트·최종 점검 완료 — 2026-11-25

- 같은 `프로젝트 폴더`에 만든 `세션 경로 확인 테스트`는 기본 pwd·저장된 cwd가 `/Users/parkjongsun/Repository`이고 현재 메인과 동일한 `gpt-6-astra` / `xhigh`로 정상 실행됐다. 사용자가 **경고 없음**을 직접 확인했고, 명시 삭제 요청에 따라 테스트 채팅 `01a2124f-7985-79f2-b222-07bf9d7ee584`는 영구 삭제 완료했다. 신규 제품 worktree 생성까지 시험한 것은 아니다.
- Repository 점검: 기본 저장소 5개(개인 컨텍스트·웹·Office·Lab·Studio)와 기존 기능용 웹 worktree 5개(DL-16140 후속·DL-17583·DL-17615·DL-17625·피드백 Amplitude)만 있다. 모두 clean이고 Git에 등록된 경로가 실제 존재한다. 제품 branch/코드·env·기능 세션은 변경하지 않았으며, clean만으로 작업 완료/삭제 가능을 판단하지 않는다.
- 중복 개인 컨텍스트·옛 등록·첨부는 이미 정리됐다. 복구 과정에서 생긴 후보 채팅은 보관 상태다. 추가로 보관돼 있던 `메인세션 (2)`·`메인세션 (3)`도 확인했으며 복원하거나 영구 삭제하지 않았다. 종료된 CLI 초기화·스키마 조사 임시 파일만 제거했다.
- 앱의 `프로젝트 폴더`와 `일반`은 둘 다 기존 Repository 경로를 가리키는 별도 묶음이며 물리적 저장소 복제본이 아니다. 기존 구분을 유지한다. 일부 기존 기능 채팅의 옛 cwd는 이전의 사용자 허용 범위로 남기고 자동 이동하지 않았다.
- 메인 역할·지침·정본/보조 메모리의 복구 대기 표현을 현재 상태에 맞췄다. 이 메인세션 유지가 최종이며, 새 메인 교체/복구를 자동 재개하지 않는다. 이번 정리에 남은 요청은 없다.

## 메인세션 유지·중복 폴더 정리 완료 — 2026-11-25

- 기존 **메인세션** `01a08f0c-2057-7852-ae8d-0cf950a91fd3`를 계속 사용한다. 새 메인 교체 계획과 기존 메인 보관 승인은 후속 대화로 철회됐다. 기존 메인 프로젝트 소속·이력을 유지한다.
- 사용자의 경로 변경·폴더 정리 후 실제 기본 `pwd`와 채팅의 저장된 cwd가 모두 `/Users/parkjongsun/Repository`임을 확인했다. `dentlink-fe-main-context` 및 그 안의 중복 checkout은 실제로 없어졌다. 에이전트는 남은 삭제된 worktree 첨부와 Git의 prunable 등록만 정리했다.
- 사용자 후속 관찰: 경고가 뜬 세션들을 다른 폴더로 옮겼다가 원래 프로젝트 폴더로 다시 옮기니 경고가 사라졌다. 이동 동작 자체와 내부 갱신 원인은 에이전트가 검증하지 않았으며 일반적인 해결 보장은 아니다. 재발 시 이 경험을 참고하되, 요청 없이 다른 세션을 이동하거나 점검하지 않는다.
- 개인 기록 정본은 `/Users/parkjongsun/Repository/codex-personal-context`의 `main` 하나다. Git worktree 등록도 이 원본 하나만 남았다. 메인세션 작업 경로와 개인 기록 저장소가 같을 필요는 없고, 기록 저장소를 추가 폴더로 감쌀 이유도 없다.
- 교체/CLI 복구 과정에서 생긴 후보 채팅들은 보관했다. 제품 코드·제품 worktree·기존 기능 세션은 변경하지 않았다. 새 세션 교체나 경로 복구를 자동 재개하지 않는다. [종료된 시도와 최종 결과](dentlink-fe-main-handoff-20261125.md).
- 기존 기능 세션 경고는 사용자의 이전 지시대로 각 작업 종료 때 정리한다. 신규 제품 worktree는 항상 기존 Repository/repository 아래에 두고 실제 폴더·Git 등록·채팅 cwd를 확인한다. 담당 기능 worktree를 메인에서 대신 생성하여 메인의 cwd를 바꾸지 않는다.

## 피드백 Amplitude 코드 조사 인계 — 2026-11-25

- Jira 없는 읽기 전용 조사를 새 세션 **피드백 Amplitude 이벤트 코드 조사** (`01a211d5-91e6-7a70-bfd6-a25bd4ed22dc`)에 전달했다. 웹·모바일웹·양앱 네이티브/WebView의 피드백 전체 이벤트 호출·속성·조건·누락/중복을 코드로만 조사한다. [조사 정본](dentlink-feedback-amplitude-audit.md).
- 전용 web worktree는 `Repository/dentlink-client-feedback-amplitude-audit`의 detached HEAD로 준비했다. 다른 세션이 작업 중인 앱들은 고정 main SHA를 읽는다. 화면/서버 실행·제품 수정·PR 없음. 실제 새 채팅 `gpt-6-astra`/`xhigh` 및 시작 확인 후 메인 폴링 종료.
- 사용자가 **이번 조사 한정**으로 정상 존재하는 기존 프로젝트 폴더를 채팅 cwd로 유지하고 제품 workdir를 명시하는 방식을 승인했다. 실제 persisted cwd 존재를 확인했다. 향후 세션의 기본 경로 설정 문제는 해결됐다고 주장하지 않으며 사용자의 속행 지시로 설정 조사를 보류했다.
- 인계 후 짧은 공식 문서 확인: [Worktrees FAQ](https://learn.chatgpt.com/docs/environments/git-worktrees)는 **Settings > Worktrees > Worktree root**에서 신규 managed worktree 생성 위치를 변경할 수 있다고 명시한다. 다음 설정 재개 시 이 값을 기존 `/Users/parkjongsun/Repository`로 맞추는 경로를 우선한다. 현재 설치 앱의 해당 항목 노출·실제 변경·신규 생성 검증은 하지 않았으며, 기존 채팅 cwd 복구와 별개다. CUA helper가 시작 실패하여 이 턴에 설정을 적용하지 않았다.

## Git 작업 위치 일원화 지침·현재 작업 이전 지시 — 2026-11-25

- 사용자 후속 전달: 이동 후 일부 채팅의 ‘현재 작업 디렉토리가 없습니다’ 조치는 사용자가 각 소유 세션에 직접 요청했다. 메인은 재요청·상태 폴링하지 않는다. 신규/이동 세션은 실제 폴더·Git 등록·채팅 persisted cwd 일치까지 setup 완료 조건으로 공통 지침에 명시했다. 이번 턴에서 각 오류 해소를 검증한 것은 아니다.
- 사용자 확정: 모든 디바이스·프로젝트에서 Git 저장소/clone/worktree는 생성·이동·정리 모두 디바이스의 기존 Repository/repository 루트 한곳에 물리적으로 모은다. 도구 기본값의 숨김 경로를 허용하지 않는다. AGENTS·SESSION_WORKFLOW·AI_WORKFLOW·PROFILE, Claude 메모리와 Codex 보조 메모리 지침에 반영했다. 정본 commit `3af90f8`.
- 숨김 경로 발생 이유: Codex managed worktree 도구의 기본 경로를 사용했으며 별도 숨김 속성을 설정한 것은 아니다. 이전 규칙의 sibling worktree/일반 Repository 선호는 있었지만 모든 Git 생성·정리에서 그 루트만 쓰도록 강제하는 명시 규칙이 없었고 메인이 도구 기본값을 허용 가능한 것으로 판단했다. 사용자가 중간에 숨김 경로 사용을 지시한 것은 아니다. 이번 지침으로 그 판단을 수정한다.
- 사용자 승인으로 아래 4개 소유 세션에 실제 이전 지시 전달 성공. HEAD/branch/index/미커밋·미추적·ignored/env 보존, 필요 프로세스만 조정, 실제 Git 경로 및 attach_worktree/cwd 갱신 후 기록하도록 했다. 메인은 다른 소유 세션의 파일을 직접 이동하지 않고 전달 후 폴링하지 않는다. **아래는 지정 목적지이며, 현재 이동 완료 증거는 각 담당 정본에서 확인해야 한다.**

  | 작업 | 지정된 실제 경로 |
  | --- | --- |
  | 알림 이력·푸시 후속 DL-16140 | `/Users/parkjongsun/Repository/dentlink-client-dl-16140-history-followup` |
  | 배송 패널 노출 DL-17625 | `/Users/parkjongsun/Repository/dentlink-client-dl-17625` |
  | 관리자 썸네일 DL-17615 | `/Users/parkjongsun/Repository/dentlink-client-dl-17615` |
  | 라벨·스티커 출력 DL-17583 | `/Users/parkjongsun/Repository/dentlink-client-dl-17583` |

- 출력 세션은 주 checkout 자체를 옮기는 것이 아니라 기존 작업 HEAD/변경을 새 linked worktree에 보존·검증한 다음 원본의 이관된 변경만 정리한다. 다른 변경은 보존한다. remote/PR/배포 변경 지시가 아니며 작업·검토/대기 상태를 유지한다. 기존 숨김 경로가 남은 이전 인계 기록은 생성 당시 이력이며 새 작업 위치 선택의 근거로 쓰지 않는다.

## 관리자 피드백 썸네일 QA 인계 — 2026-11-25

- 사용자 요청 DL-17615를 새 세션 `관리자 피드백 썸네일 수정 · DL-17615` (`01a2115e-9fc6-7062-9a3f-3f7d626a20e0`)에 전달했다. 메인 프로젝트 폴더/local, 현 메인 선택과 새 세션 실제 `gpt-6-astra`/`xhigh` 일치. 전용 worktree/`feat/DL-17615`에서 관리자 썸네일 원인을 첨부와 대조한 뒤 구현·검증한다. 원인은 아직 미확정, 기존 제품 공간은 보존한다.
- 최신 master 준비, 이 카드의 확정 release/제품 commit·push·PR·배포는 별도 확인 범위다. [피드백 정본](dentlink-client-order-feedback.md)의 DL-17615 항목에 인계 근거를 보존했고 이후 메인 폴링 없이 담당 세션에서 진행한다.

## 배송 업데이트 패널 노출 변경 인계 — 2026-11-25

- DL-17625를 새 세션 `기공소 배송 업데이트 패널 노출 · DL-17625` (`01a21141-e9b6-7ab0-becc-65412540bce1`)에 전달했다. 메인 프로젝트 폴더/local, 생성 시 메인 선택과 실제 새 세션 `gpt-6-astra`/`xhigh` 일치 확인. 기존 출력 및 알림 후속 작업 공간은 보존한다.
- 상위 DL-17624·Slack 최종 결정에 따라 기공소 웹 패널을 배송/픽업 페이지만 표시한다. 별도 managed worktree와 `feat/DL-17625`, base 최신 master, 예정 PR target release/v1.95.0. 구현·검증은 해당 세션, 제품 commit/push/PR/배포는 별도 승인 범위다. [상세 정본](dentlink-lab-shipment-panel-visibility.md). 인계 후 메인 폴링 없음.

## 알림 발송 이력·푸시 이동 후속 준비 인계 — 2026-11-25

- 새 기능 세션 `알림 발송 이력·푸시 이동 후속 · DL-16140` (`01a2113c-9a63-7b61-989f-9b142991effd`)를 메인 프로젝트 폴더에 등록했다. 생성 시 메인의 현재 `gpt-6-astra`/`xhigh`와 새 세션 실제 적용이 일치한다. BE 계약·PM 질문·기존 앱 동작·미검증/미확정 범위를 함께 전달했다.
- 출력 세션의 주 checkout을 보존하고 담당 세션이 웹 worktree·`feat/DL-16140-history-followup`를 최신 master에서 준비한다. 웹 PR 예정 대상 `release/v1.95.0`; 지금은 준비 범위이며 UI/앱 정책 구현·제품 commit/push/PR·배포는 하지 않는다. 정책 답변 이후 해당 세션에서 이어간다. 이전 알림센터 세션 보관 유지, 메인 추가 폴링 없음. [상세 정본](dentlink-unified-notification-center.md).

웹·관리자, 치과 앱, 기공소 앱의 공통 결정과 조율 상태를 관리합니다. 상세 구현·QA·배포 증거는 각 기능 정본을 따릅니다.

## 신규 조사 위임 — 2026-11-24

- DL-17549·DL-17565의 기공소 라벨/스티커 출력을 별도 한 채팅에 전달했다. Frankie 하위 카드는 DL-17582·DL-17583이며, 현재는 기본 파악 후 사용자와 하나씩 플래닝하는 단계다. 기존 메인 프로젝트에서 세션만 만들었고 모델/추론은 이번 요청의 실제 메인 설정 `gpt-6-astra / xhigh`와 동일 적용을 확인했다. [담당 세션·계획 정본](dentlink-lab-batch-label-print.md).
- DL-17604는 `Amplitude 이벤트 확인 · DL-17604` 별도 채팅에 전달했다. 웹·Office·Lab의 담당 이벤트 코드 존재·실제 호출 확인만 수행하며 Jira 본문의 Notion 상태변경도 아직 하지 않는다. 등록·초기 시작 확인과 개인 기록을 마친 뒤 메인은 자동 조회 없이 대기한다. [담당 세션·조사 정본](dentlink-amplitude-event-audit-dl17604.md).
- 이후 사용자 지침 수정: 앞으로 새 세션은 생성 시점의 메인 모델·추론 선택을 확인해 동일하게 맞춘다. 고정 최고 설정이나 확인 불가 시 최고값 대체는 폐기하며, 확인/적용 불가 시 질문한다. 이미 생성한 DL-17604 세션은 그대로 둔다. [공통 정본](../AI_WORKFLOW.md#new-session-model-and-reasoning-default).

## 릴리즈 정리 체크포인트 — 2026-11-23

- 사용자 확인: 이번 릴리즈 작업 완료. 웹 `release/v1.94.0`→master PR #4942, Office `release/v2.2.5`→main #361, Lab `release/v1.0.6`→main #54 병합 기록이 정본에 있다. 앱 상용은 Office 양OS **v89 / target 2.2.5**, Lab 양OS **v22 / target 1.0.6** 게시·활성 완료이며 스토어 새 바이너리 배포와 구분한다.
- 이번 메인 점검에서 세 저장소는 각각 기본 checkout 하나·웹 `master@96bdacda6`/Office `main@8d620786`/Lab `main@12cd290`만 남아 있고 실제 원격 기본 브랜치와 일치함을 확인했다. 추가 feature/QA/release 로컬 브랜치나 작업 worktree는 없다.
- `통합알림센터세션`(01a065e6-afb2-75a0-b465-61c3e488a894)과 `치과 마케팅 수신 동의 · DL-17208`(01a1d2b2-0d2f-7441-a68b-fa68affceafc)은 **보관 목록에서 확인**했다. FE 메인 및 이번 릴리즈와 무관한 세션은 유지한다.
- 남아 있던 웹 로컬 `lab/scripts/i18n/service-account.json`은 제거된 번역 시트 연동용이다. 사용자가 용도 판단 후 처리를 위임하여, 옛 `sheets-client.js`의 사용 경로·#4928 제거·현재 tracked 코드 참조 없음 확인 후 파일과 같은 폴더의 Finder 메타데이터·빈 폴더를 삭제했다. 비밀 내용 열람·백업·원격 인증 철회는 하지 않았다. **세 저장소 모두 clean**이다.
- 후속 env 대조: 이번 릴리즈는 웹 시트용 3개 키 제거이며 새 env 키/양앱 env 변경은 없다. 필요한 로컬 파일의 존재·ignore를 확인했고 실제 값은 미열람·미변경했다. [env 점검 기록](dentlink-client-env-management.md). 요청된 대청소의 문서/로컬/설정/세션 점검을 [공통 지침](../SESSION_WORKFLOW.md#post-release-housekeeping)에 보완했다.
- `dentlink-studio`, 원격 branch/tag/PR, 기본 실행 env/의존성, 기존 복구 자료와 Codex의 0B worktree 이름 메타데이터는 유지했다. 이번 메인 정리는 제품 추적 파일·배포·Jira/Notion을 변경하지 않았다.
- 다음 작업은 요청 시 웹 최신 `origin/master`, 앱 최신 `origin/main`부터 범위를 정한다. 알림센터의 기존 보류 DL-17535·DL-17469 및 치과 기존 설치의 OTA 미적용 원인 미확정은 [기능 정본](dentlink-unified-notification-center.md)에 남긴다. LBX 운영 홀드·별도 조사는 완료로 바꾸거나 자동 재개하지 않는다.

> 아래는 날짜별 진행 이력이다. 과거의 미머지·QA 대기·미보관·로컬 release 보존 문구는 당시 상태이며, 현재 상태는 위 요약을 따른다.

## 이력 — 이번 릴리즈 최종 로컬 정리 — 2026-11-23

- 사용자 release 병합 실제 확인: 웹 #4942→master96bdacda6, Office #361→main8d620786, Lab #54→main12cd290. 각 release와 대상 tree 동일 확인 후 로컬 release 브랜치3개 삭제. 세 저장소 기본 checkout1개·master/main만 남음. 원격 브랜치 유지, 기존 웹 미추적 인증 파일 보존.
- 알림센터 기능 세션 보관은 마지막에 진행하도록 정정했으며 아직 보관하지 않음. 일반 FE 메인/무관 세션 유지. 상용 Office v89/Lab v22 활성 완료. 상세·후속은 알림센터 정본 참조.

## 양앱 상용 CodePush 활성화 완료 — 2026-11-23

- 마감 사용자 확인: 기공소 iOS 적용, 치과 iOS는 기존 설치에서 2.2.5만 표기되다 삭제·재설치 후 적용. 원인은 미확정이며 재발 시 별도 조사, 추가 코드/배포 없음. release→main PR #361/#54 머지는 사용자가 직접 처리(에이전트 미실행·후속 자동 확인 없음). 로컬 checkout/브랜치 정리 재확인 완료.

- 치과 release/v2.2.5(b0f72945) Production iOS/Android v89, 기공소 release/v1.0.6(6e00a8d) 양쪽 v22 게시. 사용자 후속 요청으로 모두 활성·rollout100 재조회 확인. 치과 iOS는 이미 활성, 나머지 3건 활성화. 웹은 이번 배포 제외.
- release→main PR 치과 #361·기공소 #54 생성·Open·미머지. PR 설명에 배포 결과 기록. 소스 변경·DEV/STG 배포·스토어 출시 없음.
- 로컬 정리 재점검 완료: 세 저장소 메인 checkout만, main/master+현재 release만. 서버/기기 실행 없음. 기존 웹 미추적 인증 파일 보존. 상세 정본은 [알림센터 체크포인트](dentlink-unified-notification-center.md).

## 이번 릴리즈 로컬 정리·상용 배포 전환 — 2026-11-23

- 사용자: 이번 릴리즈(웹 release/v1.94.0, 치과앱 release/v2.2.5, 기공소앱 release/v1.0.6)는 상용 배포 단계, 로컬 작업 종료. 실행 중 서비스·기기 종료(Metro·에뮬레이터·Reactotron은 이미 종료, iOS 시뮬레이터 shutdown).
- 삭제(모두 PR 머지·로컬 head=원격/PR head 확인): 웹 worktree `~/Repository/dentlink-client-notification-center`, Codex worktree 3개(`~/.codex/worktrees/dl17208-office`·`dl17208-web`(DL-17423/17231 마케팅 수신 동의, 이번 릴리즈)·`dentlink-notification-dev`(DL-17058-develop)) — 사용자 지시로 정리. 로컬 브랜치: 웹 feat/DL-17542·feature/DL-16387·feature/DL-17058·feat/DL-17058-develop·feat/DL-17231, 앱 feature/DL-17059·feat/DL-17423, 기공소 feat/DL-17262·feat/DL-17262-api-cleanup·feat/DL-17310·feature/DL-17060·release/v1.0.5. 원격 브랜치는 유지.
- 현재 로컬: 세 저장소 모두 메인 checkout 하나(각 release 최신, clean) + main/master. `~/.codex/worktrees/*`에는 빈 표시 파일만 남음(0B, Codex 앱 메타라 유지). `dentlink-studio`는 별도 작업이라 유지. 웹 메인 checkout의 미추적 `lab/scripts/i18n/service-account.json`은 시트 연동 제거 후 미사용 개인 인증 파일 — 내용 미열람·미삭제(사용자 판단).
- 세션: 이번 릴리즈 작업 세션(DL-17548, 기공소 번역 시트 제거)은 이미 보관. 메인세션·디자인 캡처 조사 세션은 유지.

## 로컬 브랜치·worktree 정리 완료 — 2026-11-16

- 사용자 승인 후 네 저장소에서 로컬 브랜치 **28개**(웹15·Office8·Lab4·Studio1), 웹 worktree **4개**를 정리했다. 삭제 전 반영/소유/clean 확인과 검증된 Git bundle·manifest를 보존했다. [정리 목록과 복구 근거](dentlink-local-cleanup-20261116.md).
- 최종 사용자 지시에 따라 알림센터 임시 DEV와 진행 중인 다른 세션 소유를 유지했다. 현재 릴리즈·원본 알림센터·마케팅 동의·LBX·Studio PR62 및 배포 근거가 부족한 Lab4개도 보존했다.
- 제품 코드·원격·PR·태그·현재 checkout·사용자 세션은 변경하지 않았다. 이번 범위는 완료이며 추가 정리나 기능 재개는 요청 시 진행한다.

## 일반 조사 브라우저 표시 지침 점검 — 2026-11-13

- 사용자가 두 세션의 Chrome for Testing 창이 반복적으로 뜨고 닫히는 현상을 보고하고, 조사·필요 지침 수정·두 세션 전달을 승인했다. 외부 화면/실시간 관찰을 요청하지 않은 일반 조사·자동화는 가능한 인앱 또는 비표시 방식으로 진행하는 것이 의도다.
- 기존 문서는 단독 작업을 기본으로 하면서도 별도 절/AGENTS에 CfT 우선을 무조건적으로 적어 **브라우저 격리와 외부 화면 표시**의 구분이 모호했다. AGENTS·SESSION_WORKFLOW·AI_WORKFLOW를 일치시켰다. 반복 launch/close·포커스 변화 방지, 적합한 세션 재사용, 실제 visible 검증이 필요한 경우는 보존한다. DEVELOPMENT_STYLE와 E2E 스킬은 이번 변경으로 고칠 충돌이 없었다.
- 최초에 대상을 잘못 짚어 마케팅 동의·해외 API 조사 기록을 확인했다. 해외 API 조사에는 `cua.getBrowser` 후 `createBrowserTab(..., {visible:false})`로 Amplitude 로그인을 확인한 이력이 있고 마케팅 동의 부모 기록에서는 외부 browser launch를 직접 확인하지 못했다. **사용자가 뜻한 두 세션 모두의 실제 실행을 조사했거나 깜박임 원인을 확정한 것은 아니다.** 숨긴 탭 옵션만으로 브라우저 시작 시 OS 창/포커스 변화가 없다고 단정하지 않는다.
- **사용자 정정 후 전달 완료:** 실제 대상은 **통합알림센터세션 `01a065e6-afb2-75a0-b465-61c3e488a894`**과 **해외 사용자 포털 접속·API 실패 원인 조사 `01a1d352-b346-7872-b537-6fe5ffaf4f87`**다. 목록으로 정확한 ID와 활성 상태를 확인해 누락된 통합알림센터에 추가 전달했다. 이미 마케팅 동의 `01a1d2b2-0d2f-7441-a68b-fa68affceafc`에 보낸 메시지는 사용자 지시대로 유지했다. 진행 업무 범위/상태를 유지하며 표시 방식만 적용하도록 했고 회신·추가 폴링은 요청하지 않았다.

## 해외 사용자 포털 접속·API 실패 조사 세션 인계 — 2026-11-13

- 사용자 요청으로 조사 전용 세션 `01a1d352-b346-7872-b537-6fe5ffaf4f87`을 현재 메인 프로젝트에 생성했다. 메인과 동일한 `gpt-6-astra` / `ultra` 설정과 전달·시작을 확인했다.
- Slack·연결 자료·현재/사건 당시 코드를 바탕으로 원인 후보, 서버/FE 조치와 부작용, 관측 대안을 조사한다. “로그인 완료·토큰 보유·해외 차단”은 증거 확인 전 가설이다. 개발·branch/worktree·외부 변경·배포는 하지 않는다.
- [조사 정본](dentlink-overseas-api-access-investigation.md)에 사용자 의도와 근거 수준·범위를 기록했다. 메인은 인계 후 자동 추적·폴링 없이 대기한다.

## DL-17208 마케팅 수신 동의 별도 세션 인계 — 2026-11-13

- Jira 상위·하위5개·댓글과 웹/Office 관련 코드의 범위를 확인했다. 치과 웹 가입2단계 Email 동의(기본 미선택), 웹·Office Profile Marketing SMS/Email 설정이 대상이다. 기공소 요구는 확인되지 않았다.
- 알림센터와 별도 기능 세션이 적절하다는 사용자 의견에 동의한다. 앱 Profile 조립 파일 일부가 겹쳐 병합 조율은 필요하지만 알림함/알림 설정 구현 선행 의존은 확인되지 않았다. FE DL-17231·BE DL-17232는 해야 할 일, 디자인2건 완료이며 새 Email API 명세는 카드에 없다.
- 사용자 승인으로 메인 프로젝트에 웹·Office 공통 작업 세션 `01a1d2b2-0d2f-7441-a68b-fa68affceafc`를 생성했다. 현재 메인과 같은 `gpt-6-astra` / `ultra` 적용 및 프롬프트 전달·시작을 확인했다. 실제 디자인/API 확인부터 확정 범위 준비·구현과 미확정 부분 재개 관리를 맡겼다. 메인은 인계 후 폴링하지 않는다.
- 앱 프로필은 공통 변경 접점이다. 알림센터 변경 보존과 향후 합쳐진 최종 프로필 검증을 담당 세션에 명시했다. [상세 정본](dentlink-email-marketing-consent.md)에 등록·범위·승인 경계를 기록하고 Claude 로컬 메모리에도 반영한다. 메인에서는 제품 코드·Git·Jira를 변경하지 않았다.

## 집 Mac 작업환경 세팅·Claude Code 메인세션 지정 마감 — 2026-11-11

- **목적:** 특정 업무 재개가 아니라 집 Mac을 사무실 Mac과 같은 방식으로 일할 수 있게 만드는 세팅. 제품 코드·PR·Jira·배포는 변경하지 않았다.
- **완료:** 웹·Office·Lab·studio 저장소와 도구(Ruby3.4·JDK17·Android SDK/AVD·CocoaPods·Xcode 27.2·Colima·Reactotron·Chrome for Testing)를 갖췄다. 웹 env는 사용자 지시로 Git 직전본 값으로 채웠고 개인 토큰은 지침대로 비웠다. 작업 공간은 진행 중인 통합알림센터(웹 worktree `feature/DL-17058`, Office `feature/DL-17059`, Lab `feature/DL-17060`)와 LBX 보류 브랜치만 남겼다. Office·Lab 개발 앱을 Android·iOS에 설치했고, 웹·앱 테스트 로그인과 키체인 테스트 계정 4개(실제 로그인 검증 포함)를 준비했다. 핵심 지침을 정독하고 [Claude Code Mapping](../AI_WORKFLOW.md#claude-code-mapping)을 추가했다.
- **최종 결정(마감 시점):** Lab i18n은 코드 ko/en 리소스만 넣고 번역 시트는 채우지 않는다. CodePush Webhook 커밋은 팀 방식 그대로 둔다. env는 `dentlink-client/CLAUDE.md` 팀 규칙이 기준이며 오늘 env 작업은 1회성 사용자 지시였다. Revopush 로그인은 보류(CLI 설치됨). 남은 준비 항목은 Revopush 로그인뿐이다. 마감 재검토에서 studio `pnpm dev`(127.0.0.1:4100) 응답 200도 확인했다. 알려진 비차단 한계: e2e env의 GitHub 시크릿 전용 3키(BP 파트너 키·리퍼럴 그룹 코드·zone은 기본값)가 비어 해당 가입 시나리오는 로컬에서 건너뛴다(팀 규칙상 사람이 관리). 사무실 Mac의 Codex는 다음 사용 때 pull 후 `./setup-local-codex.sh`로 오늘 바뀐 지침을 반영해야 한다. GitHub 대조: 기록에 링크된 PR 131개 중 열린 것은 4개(웹 #4862, Office #346 Draft, Lab #42 Draft, studio #62)뿐이고 나머지는 병합·종료다. 사용자 본인의 열린 PR도 같은 4개이며, 집 Mac의 체크아웃(알림센터 3개 브랜치, studio `feat/DL-17046-gallery-examples`)과 일치한다.
- **결정:** 집 Mac의 Claude Code 세션 "Dentlink FE 메인세션"이 웹·앱 총괄 메인. 사무실 Codex 메인과는 따로 운영하고 이 저장소만 공유한다. env에 개인 토큰 금지, 개발 계정은 키체인 재사용. 사무실 Mac 미커밋 변경은 보고에서 언급하지 않는다. 실행 환경 안내 시 계속 켜 둘 탭과 닫아도 될 탭을 구분한다.
- **배운 점:** 기록상 "대기"는 GitHub로 재확인(태그 PR 2개는 이미 머지됨). 숨김 파일까지 확인(앱 env 오판). 16GB Mac은 iOS 빌드 직후 에뮬레이터가 멈출 수 있음. Xcode 27.2 이후 SDKROOT 우회 불필요. 사용자 "완료" 보고는 화면·쿠키 이름으로 확인 후 진행.
- **현재 상태:** 마감 시 사용자가 실행 중인 서버·기기·Metro를 직접 종료한다. 로그인 정보는 기기·전용 Chrome 프로필·키체인에 남는다. 저장소 4개와 개인 컨텍스트는 원격과 동일·변경 0으로 마감했다.
- **개발 준비 재점검(마감 후 사용자 질문):** 개발·로컬 실행·검증·commit/push/PR 단계는 준비됐다. 웹 husky 훅 연결(`core.hooksPath=.husky`), Git 작성자 `jongsunP <jongsun@dentlink.app>`(4개 저장소), gh 토큰 `repo·workflow` 권한을 확인했다(SSH 키는 없지만 HTTPS로 workflow 파일 push 가능). push 훅이 요구하는 ignored `coverage-baseline.json`은 4월 파일뿐이라 최신 master에서 `test:coverage:shared`(53 tests 통과) 후 `coverage-baseline.js`로 다시 만들고 알림센터 worktree에 상속했다. Revopush CLI `@revopush/code-push-cli@0.0.15`를 설치했다(`~/.npm-global/bin/revopush`). **남은 사용자 준비:** (1) Lab 번역 시트 쓰기 인증: 이 Mac에 `lab/scripts/i18n/service-account.json`도 gcloud ADC도 없다. 읽기·생성·미리보기는 가능하나 `export:i18n -- --write`는 불가. (2) `revopush login` 미로그인: 앱 CodePush 배포 불가. (3) 두 앱의 `scripts/.env.codepush.local`(Slack Webhook) 없음: 알림 있는 dev/staging CodePush 불가(`staging-mute`는 가능). 셋 다 비밀·계정 값이라 에이전트가 만들지 않는다.
- **남은 인증 정리(같은 날 사용자 결정):** 앱 배포 알림 설정 `scripts/.env.codepush.local`은 두 앱 저장소에 이미 **커밋된 상태**로 Webhook 값이 들어 있어 별도 준비가 필요 없었다(`codepush-force:staging --check`로 Office·Lab 알림 채널 확인, 배포·전송 없음). 팀 README 설명과 달리 저장소에 커밋돼 있지만, **사용자 결정으로 팀이 한 방식 그대로 둔다**(다시 문제 제기하지 않음). 이 Mac의 `.git/info/exclude` 추가는 커밋된 파일에는 영향이 없다. Revopush 로그인은 사용자가 나중으로 미뤘다(CLI만 설치). 웹 Lab 번역 시트 쓰기 인증은 준비하지 않았다(gcloud만 설치). **사용자 결정(같은 날): 앞으로 Lab 문구는 코드의 ko/en 리소스(JSON)만 넣고 번역 시트는 채우지 않는다.** 정본은 [SESSION_WORKFLOW의 Lab 번역 절](../SESSION_WORKFLOW.md#dentlink-lab-translation-work).
- **env 팀 규칙과의 충돌 기록:** 최신 master의 `dentlink-client/CLAUDE.md`는 에이전트가 실제 `.env*`를 읽거나 만들거나 고치지 않고 Git 이력·GitHub Variables로 값을 조회·복원하지 않도록 정한다. 오늘 오전 사용자 지시로 한 env 재구성·DEV Variables 대조는 이 팀 규칙에 어긋난다(당시 이전 버전 지침만 확인). 사용자에게 알렸고, 사용자가 **팀 규칙이 맞고 이번만 사용자가 시킨 것**이라고 확인했다. 앞으로 env 값은 팀 규칙대로 다루지 않는다. 기존 env 파일은 그대로 둔다.
- **다음 시작점:** 새 요청이 오면 메인세션에서 접수·분류 후 기능 세션으로 넘긴다. 실행 환경이 필요하면 [앱 로컬 개발 플레이북](dentlink-app-local-development.md)과 아래 Session Ownership의 복구 순서를 따른다. 통합알림센터를 재개할 때는 [정본](dentlink-unified-notification-center.md) 최신 항목부터 읽는다. 상세 경위는 아래 "다른 기기에서 이어가기"와 Session Ownership 항목에 있다.

## 앱 자동 태그 보완 PR 전달·사용자 머지 대기 — 2026-11-09

- **최종 마감 지시:** 사용자가 머지는 나중에 직접 하겠다고 하고 정리·메모리·대기를 요청했다. Office PR345·Lab PR41은 마지막 확인의 미병합 상태로 보존한다. 이후 GitHub/Actions/CodeRabbit/배포 상태를 다시 조회하지 않고, 새 요청 때 해당 PR의 최신 상태부터 필요한 범위만 확인한다. 메인 세션은 보관하지 않고 유지한다.
- 사용자 추가 승인에 따라 기공소에도 치과앱 PR345와 동일한 태그 계산 보완을 적용·검증·커밋·푸시하고 [Lab PR41](https://github.com/Innvoaid/dentlink-lab-app/pull/41) `feat/v1.0.5-codepush-tag → main`을 생성했다. 실제 대상/변경1파일/일반 PR/라벨없음 확인. 8조건 및 YAML/Bash/Prettier/diff 검사 통과. 상세·SHA·작업공간 복귀는 [Lab 정본](dentlink-lab-app.md)을 따른다.
- **머지하지 않았다.** 앱 재배포·실제 태그 추가/삭제도 없다. PR 검토·병합은 사용자에게 남기며 자동 리뷰/Actions 폴링 없이 마감한다.
- 사용자와 정리한 구분: 기존 태그 하나가 빠진 것은 이미 배포된 앱의 실행 문제가 아닌 Git 이력의 문제다. 누락 태그 복구를 급한 필수 배포 조치로 강조하지 않는다. 태그 유무에 관계없이 다음 번호를 올바르게 계산하는 코드 보완은 두 앱에 동일하게 준비했다.
- **태그 역할 정리:** 사용자는 앱 개발자에게 공유했다고 알렸고, 웹은 태그로 상용 배포 코드를 지정·배포 실행, 앱은 별도 CodePush의 소스·버전 이력을 Git 태그/GitHub Release로 표시·추적한다는 이해를 재확인했다. 현재 Dentlink 구성에서는 맞는 구분이다. 지속 기준은 [앱 온보딩의 웹·앱 태그 역할](dentlink-app-onboarding.md#웹과-앱의-git-태그-역할--2026-11-09-확인)에 정리했다. 이 마감은 개인 기록만 갱신하며 기존 PR 머지 대기·추가 외부 조회 없음 상태를 유지한다.

## Office 상용 배포·본인 작업 수정버전 정리 — 2026-11-09

- 사용자 Staging 확인 및 명시 승인에 따라 **Office iOS·Android Production 2.2.4.87(v87)** 발행·활성화와 mandatory/100% 설정을 확인했다. 배포 소스는 `release/v2.2.4@caa7ed6`; 상세 검증·한계는 [Office 정본](dentlink-app.md)을 따른다. 기공소 앱 상용 배포는 다른 담당자 범위이며 이번 작업에서 실행하지 않았다.
- [Office PR344](https://github.com/Innvoaid/dentlink-app/pull/344)는 후속 자동화 작업 중 main에 병합됐다(18:45:30 KST, fd775498). 기존 자동화가 v2.2.4 태그를 만들었으며 이번 v2.2.4.87 Git 태그는 확인 시점 없다. 상용 CodePush는 이미 완료된 별도 상태다.
- 사용자 작업 누락 **4건의 fixVersions만 추가·재확인**했다: Web **DL-17141·DL-17309 → v1.92.0(15296)**, Lab **DL-17262·DL-17163 → app lab-v1.0.5.19(15299)**. Office **DL-17248·DL-17303 → app office-v2.2.4.87(15333)**, Lab **DL-17162·DL-17310 → app lab-v1.0.5.19**는 이미 올바르게 포함되어 유지했다. DL-17163은 DL-17162의 본인 앱 하위 카드이며 추가 기능을 의미하지 않는다.
- 타인 담당 DL-17033은 제외했고, E2E 분리 PR4832는 대응 Jira 카드가 확인되지 않아 새 카드를 만들지 않았다. 기존 다른 수정버전은 유지했으며 카드 제목/본문/댓글/상태/담당자·상위 카드·버전 released 표시는 변경하지 않았다.
- 사용자 추가 승인으로 자동 태그 번호 계산을 보완한 [PR345](https://github.com/Innvoaid/dentlink-app/pull/345) `feat/v2.2.4-codepush-tag → main`을 생성했다. workflow1파일, 실제 shell8조건·YAML/Bash/Prettier 검사 통과. PR은 미병합이며 앱 재배포 없음. 상세는 [Office 정본](dentlink-app.md)을 따른다.
- Office 배포용 기존 worktree는 원래 feature로 복귀·clean 확인했다. 남은 필수 인계는 사용자 PR345 검토/머지이며, v2.2.4.87 Git 태그 복구는 별도 요청이 있을 때의 이력 정리다. PR344가 먼저 병합돼 PR345 머지만으로 .87 태그가 소급 생성되지 않음을 본문에 명시했지만 이미 완료된 앱 배포의 장애나 재배포 사유는 아니다. 실제 태그 추가/삭제·workflow 재실행은 하지 않았으며 기기/Actions/다른 세션을 자동 폴링하지 않는다.

## 주문 상태 표시 정합성 전달 완료·마감 대기 — 2026-11-09

- 담당은 `주문 상태 표시 정합성 · DL-17303` 세션(`01a1be36-dd23-7390-b373-27275f777d4b`)이다. 사용자가 세 제품 새 worktree 구현에 이어 commit/push/이번 release PR 생성을 승인했다. 기존 기본 checkout의 다른 작업은 보존했다.
- Web [PR4854](https://github.com/Innvoaid/dentlink-client/pull/4854) `feat/DL-17309 → release/v1.92.0`, Office [PR343](https://github.com/Innvoaid/dentlink-app/pull/343) `feat/DL-17303 → release/v2.2.4`, Lab [PR37](https://github.com/Innvoaid/dentlink-lab-app/pull/37) `feat/DL-17310 → release/v1.0.5`로 전달했다. 모두 일반 PR이며 Web2파일·Office1파일·Lab1파일의 상태 표시 변경만 포함한다.
- 웹 타입/린트·합성48조건 및 commit/push 필수 검사·E2E 영향없음 판정, 앱 각각 양OS 홈·Orders 관련13조건을 확인했다. 앱 전체 타입은 기준 코드와 동일한 기존 진단이다. 실제 STG 원주문 응답·서비스 통합·PR 병합·릴리즈 반영·배포는 별도다.
- 이후 사용자 병합 보고와 명시 배포 승인으로 **Office Staging iOSv345/Androidv344(target2.2.4), Lab 양OSv63(target1.0.5)** 전달·활성화를 확인했다. 앱 기기 OTA수신은 별도다. 초기 공용temp 문제 후 Office iOSv344만 disabled 처리하고 제품·OS별 격리 재번들로 교체한 경위를 정본에 기록했다.
- 이후 사용자가 스테이징 Office/Lab × iOS/Android 네 앱의 홈·주문리스트·환자리스트·프로필·링크톡리스트 진입에서 크래시가 없음을 직접 확인했다. 앱 영향 화면의 실행 확인은 충분하며, 모든 상태별 표시·웹 주문 상세 QA나 기기별 OTA라벨 확인으로 확대하지 않는다.
- 주문 상세(WebView) 진입도 사용자 확인했고 디자인 컨펌·다른 메뉴는 이번 변경 영향이 없어 추가 필수 점검을 요구하지 않는다. 사용자의 명시적인 작업 정리·메모리·대기 지시로 마감했으며 추가 구현·외부 변경·배포 결과 추적 없이 새 지시를 기다린다.
- 웹은 승인된 stage삭제·master기준재생성 후 [PR4855](https://github.com/Innvoaid/dentlink-client/pull/4855) 생성·머지 완료, stage`b4e51cd6`로 Clinic/Lab/Admin 배포가14:08:36 KST 시작됐다. 15분 후1회 확인은 Lab/Admin success·Clinic deploy 진행 중이며, 이후 사용자가 **앱CodePush·웹PR머지/Actions시작확인까지만 전달 완료, 배포결과는 직접 확인하니 대기/폴링 중지**를 상시 기본 지침으로 명시해 AGENTS/SESSION_WORKFLOW에 반영했다. DL-17303 제목 수정 및 세 하위 Jira **READY FOR QA** 전이·하위댓글 정리까지 완료했다. 상세는 [주문 상태 표시 정합성 정본](dentlink-order-status-display.md)을 따른다. 부모카드·메인채팅 메시지·Production은 변경하지 않았다. 추가조회 없이 마감한다.

## 배포·E2E 결과 분리 사용자 확인 — 2026-11-05

- 사용자가 Actions의 배포 성공·독립 E2E 실패 표시와 기존 Slack 알림 수신을 직접 확인했고, 의도한 동작이므로 현재 구성을 유지하도록 정리했다. 분리 작업의 목적 충족을 사용자 확인으로 기록하며 E2E 실패 자체가 해결됐다는 뜻은 아니다.
- 상세와 제공 알림 링크는 [E2E 정본](dentlink-client-e2e.md)에 저장했다. 추가 화면/Actions/Slack 조회, 코드·알림 설정 변경이나 실패 조사·재실행·폴링 없이 기록만 동기화하고 대기한다.
- 이후 사용자의 명시적 1회 조회 요청으로 Slack 최근 알림·Actions를 확인했다. stage aa01dd4의 Clinic/Lab/Admin 배포는 모두 success, 후속 독립 E2E41973156725는 failure이며 Slack이 성공 배포41970557142와 별도 E2E 리포트를 각각 연결한다. 분리 목적을 실조회로도 확인했다. 별도 PR의 packages_publish 실패는 다른 검사임을 구분했고 원인 조사·변경·폴링은 하지 않는다.
- **최종 마감:** 합의한 분리·알림 유지 작업은 완료이며 이 범위의 잔여 작업은 없다. 사용자 지시대로 현행 유지·개인 기록 저장 후 대기한다. 별도 실패 원인 조사나 담당 세션 조회를 자동으로 재개하지 않는다.

## DL-17138 치과 지연 라벨 담당 세션에 위임 — 2026-11-05

- **메인 마감/운영 수정:** 사용자가 “세션을 넘겼으면 각 세션에 맡기고 더 확인하거나 계속 폴링하지 말라”고 명시했고 앞으로의 공통 지침으로 지정했다. 메인은 진행 조회·대기 루프를 중단했다. 아래 상태는 마지막 확인 시점의 기록이며 후속 작업·QA·PR·사용자 보고는 각 담당 세션이 소유한다. 이곳에서 자동 종합·재검증하지 않으며 사용자 요청 시에만 다시 확인한다. 이 원칙을 공통 AGENTS/SESSION_WORKFLOW에 반영했다.
- **웹 전달 완료:** [PR #4835](https://github.com/Innvoaid/dentlink-client/pull/4835), `feat/DL-17141 → release/v1.92.0`, HEAD `488575e8f`. 메인에서 일반 PR·미병합·대상 release·변경 한 파일을 재조회했다. PC/모바일 로컬 화면 및 관련 검사 통과, 실제 Staging/운영 반영은 아직 없다. 웹 세션은 개인 기록 저장 후 사용자 검토 대기다.
- **앱 PR 준비/검증 진행:** [PR #340](https://github.com/Innvoaid/dentlink-app/pull/340), `feat/DL-17248 → release/v2.2.4`, HEAD `7f32589`. 일반 PR·미병합·배지 한 파일 8줄 변경을 메인에서 확인했다. 코드 검토용이며 모든 영향 화면·역할 검증 완료나 merge-ready 상태를 뜻하지 않는다. CodePush 보류는 아래 최신 사용자 지시를 따른다.
- **사용자 승인/최신 변경:** 아래 범위 구현을 승인했고 웹은 release/v1.92.0 대상 PR까지, 치과앱은 PR 및 iOS·Android **Staging CodePush**까지 요청했다. 이후 앱 세션에서 **“우선 PR을 검토할테니 코드푸쉬는 다시 승인하면 그때”**라고 직접 지시한 것을 메인에서 확인했다. 현재 앱 배포는 보류하며 재승인이 필요하다. PR merge·Production·스토어 출시는 포함하지 않는다. 다른 IDE/로컬 실행 환경은 이번 작업에서 제외한다.
- **추가 공통 지침:** 앱 세션에서 사용자가 첫 화면 제어 도구 실패 시 다른 조작법으로 계속하고 가능한 대안까지 실패한 경우에만 보류하라고 앞으로의 방향을 명시했다. 지정 Android 에뮬레이터 ADB 조작을 포함한 동일 승인 범위의 대안 사용을 `SESSION_WORKFLOW.md`의 Existing Windows And Layout과 앱 런타임 검증 규칙에 반영했다. 도구 변경만으로 반복 승인 질문을 하지 않으며 상위 도구 제한·대상 경계는 유지한다.
- **제품별 카드/세션:** 기존 [웹 DL-17141](https://innovaid.atlassian.net/browse/DL-17141)의 제목·본문을 정리하고 [치과앱 DL-17248](https://innovaid.atlassian.net/browse/DL-17248)을 같은 부모 아래 Frankie 담당 하위 카드로 생성했다. 부모 댓글은 작성하지 않았다. 같은 메인 프로젝트/local Mac에 웹 `01a1aa21-0ebc-75c0-9791-e5b21e524224`, 앱 `01a1aa21-103b-7e82-b530-9b203c18cfe9` 세션을 생성했으며 등록·초기 실행·실제 gpt-6-astra/ultra 설정을 확인했다. 웹은 기존 checkout의 feat/DL-17141, 앱은 main 기반 임시 worktree의 feat/DL-17248로 준비하도록 맡겼다. 실제 생성 결과·검증·PR·CodePush는 각 세션에서 확인 후 종합한다.

- [상위 DL-17138](https://innovaid.atlassian.net/browse/DL-17138), Frankie 담당 [하위 DL-17141](https://innovaid.atlassian.net/browse/DL-17141)의 본문 및 모든 댓글을 현재 Atlassian 연결로 읽었다. 확정 기준은 부모의 Frankie 댓글 **44831**: **치과 웹·앱에서 지연 true + 완료/취소 주문의 라벨을 숨긴다.** 실제 코드 필드/enum은 `isDelayed`, `COMPLETED`, `CANCELED`다. 기공소는 대상이 아니며 기존 정상/진행 중 표시나 날짜·상태값 자체를 바꾸지 않는다. 초기 접수 기록의 댓글44828 표기는 재조회하여 바로잡았다.
- 코드 대조: 웹 최신 master c5a4b5e37 및 release/v1.92.0 05243d50c의 PC/모바일 주문목록은 이미 완료·취소에서 badge를 표시하지 않는다. 공통 주문상세 `OrderDetailBoxDeliverySchedule`는 날짜 조건만으로 표시하므로 OFFICE에 한정해 요구 조건을 추가할 대상이다. Office 앱 main7f586790e/release/v2.2.4 ed1d03fa의 `OrderStatusBadge`는 완료 제외가 없어 홈 Track Your Order·주문목록이 영향 대상이다. 취소는 두 호출부에서 이미 제외된다. 앱 주문상세는 웹 `/orders/{id}` WebView로 웹 수정을 소비한다.
- 실제 배치: 웹 기존 checkout에 `feat/DL-17141`, 앱 도구 생성 `/Users/parkjongsun/.codex/worktrees/office-delayed-label/dentlink-app`에 `feat/DL-17248`를 준비했다. 앱 기본 checkout의 통합알림센터 `feature/DL-17059@09a777ad9`와 기존 Metro8081은 보존하며 전용8093을 사용한다. 세부 구현·QA·PR·배포 증거는 [웹 정본](dentlink-client-delayed-label.md)·[앱 정본](dentlink-app-delayed-label.md)에 둔다.
- 담당 세션의 다음 일: 최종 코드로 완료/취소/진행 중 × 지연/정상, 앱 홈/목록·상세 WebView 진입/복귀 및 영향 권한 검증을 마무리하고 해당 세션에서 보고한다. 앱은 에이전트 시뮬레이터/에뮬레이터 선검증 후 사용자 QA 목록을 전달한다. CodePush는 사용자 재승인까지 보류한다. 재개 시 기존 Staging v342 소스 입증이 필요하며 Git의 main/release src 동일성만으로 v342 소스를 단정하지 않는다. 메인은 후속 폴링 없이 대기한다.

## v1.92.0 스테이징 병합·사용자 배포 보고 후 마감 — 2026-11-05

- **완료:** 원격 stage 삭제 → 최신 master에서 재생성 → [PR #4833 release/v1.92.0 → stage](https://github.com/Innvoaid/dentlink-client/pull/4833) 준비 후 사용자가 직접 머지·배포했다고 보고하고 정리·대기를 지시했다. GitHub에서 13:53:20 KST merged:true, merge `aa01dd4d6bb354b8d8bab28daf62cb2f80a67b3d`를 확인했다. 준비 당시 실제 diff·서비스별 배포 조건·병합 결과=릴리즈 tree를 검증했다. 상세 SHA·복구 참조·가드 근거는 [E2E 정본](dentlink-client-e2e.md)에 기록한다.
- **현재 영향:** v1.92.0과 E2E 분리 변경의 stage 통합은 확인됐으며 배포는 사용자 완료 보고로 기록한다. 이번 마감에서는 Actions 최종 결과·실제 서빙 BUILD_ID·독립 E2E 실행/성공을 별도 조회하지 않았다. 사용자 배포 보고를 E2E 통과나 런타임 연결 검증 완료로 확대하지 않는다.
- **세션 마감:** `웹 배포·E2E 결과 분리` 담당 세션은 개인 정본을 5919c6f로 저장·푸시하고 마감했다. 메인이 `01a1a9c1-bd30-7de3-963d-b548000fa550`의 보관 완료를 도구 응답으로 확인했다. 메인세션은 유지하며 원본 작업 브랜치·checkout은 보존했다.
- **마감/재개점:** 개인 기록을 commit/push하고 메인세션은 보관하지 않은 채 대기한다. 이번 요청의 정리는 완료이며 추가 조회·수정·배포·브랜치 삭제·자동 감시를 시작하지 않는다. 추후 결과 확인 요청 시 위 merge SHA의 서비스별 배포와 부모 run/attempt·BUILD_ID에 연결된 독립 E2E 결과부터 대조한다. DEV 전파·운영 배포는 이번 완료 범위가 아니다.

## 웹 배포·E2E 결과 분리 master·v1.92.0 병합 완료 — 2026-11-05

- **완료:** 최종 소스 `feat/e2e-deploy-status@65dd71ddf`의 [PR #4831 → master](https://github.com/Innvoaid/dentlink-client/pull/4831), [PR #4832 → release/v1.92.0](https://github.com/Innvoaid/dentlink-client/pull/4832)를 사용자가 순서대로 머지했다. 메인에서 GitHub API의 merged:true 및 13:43:44 → 13:44:07 KST 순서를 확인했다.
- **현재 영향/검증:** 기본 브랜치의 독립 E2E 수신 workflow와 v1.92.0의 배포/E2E 분리 코드 통합이 완료됐다. 새 버전 반영 확인과 E2E 실패 판정은 유지한다. 기존 검증은 브라우저 없는 회귀 247/247, 후속 알림 보완 관련 14/14, 타입·actionlint·Prettier·정상 Git hook·독립 리뷰 통과다. 실제 배포·실계정 E2E·GitHub 자동 연결/부분 재실행은 미검증이다.
- **남은 일:** 승인된 release의 stage 전파·배포 후 독립 E2E 연결을 확인한다. DEV 적용은 develop 전파도 별도로 필요하다. 이번 병합 보고로 배포/테스트·브랜치 정리·추가 감시를 시작하지 않으며 기록만 갱신한다. 상세 merge SHA·증거·재개점은 [E2E 정본](dentlink-client-e2e.md)에 기록했다.

- [Slack 요청](https://innovaidhq.slack.com/archives/C09613TBE5A/p1793846894550259): 배포가 성공했는데 E2E 실패 때문에 배포 실행까지 실패로 보이는 혼동을 없앤다. [실행41950270234](https://github.com/Innvoaid/dentlink-client/actions/runs/41950270234)는 빌드·서울/오하이오 배포·롤백 방지·새 버전 반영 확인이 성공했고 E2E와 최종 gate만 실패했다. 기능 검증 성공으로 해석하지 않는다.
- 사용자 승인: 최신 `origin/master` 기반 신규 브랜치에서 구현·검증·커밋·푸시 후 **master 대상 PR**까지 진행한다. 별도 질문에 master 대상을 명시 확인했으며 merge·배포·실계정 테스트 재실행·CodeRabbit 대응은 포함하지 않는다.
- 같은 메인 프로젝트·기존 Mac에 **웹 배포·E2E 결과 분리** 세션 `01a1a9c1-bd30-7de3-963d-b548000fa550`을 생성했다. 프로젝트 등록·초기 작업 시작·실제 `gpt-6-astra / ultra` 적용을 확인했다. 새 폴더/worktree 없이 clean인 `/Users/parkjongsun/Repository/dentlink-client`를 맡겼으며 기존 `feature/DL-17125`는 보존했다. `feat/e2e-deploy-status`를 착수 기준 origin/master `5452871ea`에서 생성한 결과도 확인했다.
- 배포 성공과 독립 E2E 실패를 구분하며 기존 실패 판정·리포트·Slack·동시성 및 배포 SHA/BUILD_ID 검증을 보존했다. 메인세션은 코드 작성 없이 인계·독립 리뷰·최종 결과 확인을 맡았다.

## 브랜치명·스토리포인트 지침 갱신 — 2026-11-04

- Slack [브랜치 공지](https://innovaidhq.slack.com/archives/C09613TBE5A/p1793765529562549), [Frankie의 범위 질문](https://innovaidhq.slack.com/archives/C09613TBE5A/p1793765593806349), 채널 후속 [Tom의 확인](https://innovaidhq.slack.com/archives/C09613TBE5A/p1793765642512149)을 읽었다. 신규 작업 브랜치는 Dentlink Web/Admin·Office·Lab 모두 **`feat/<Jira>`**를 사용한다. PR 제목 prefix 변경은 아니며 기존 feature 브랜치/PR과 역사적 이름은 보존한다. 13:15의 “길어서요”는 브랜치명 축약 이유이지 스토리포인트 산정 비판의 근거가 아니다.
- [스토리포인트 피드백](https://innovaidhq.slack.com/archives/C09613TBE5A/p1793765218878199)은 AI 카드 생성 자체는 괜찮지만 점수 점검이 필요하다는 내용이다. 특정 업무·수치·과다 산정 이유는 언급하지 않았다. 통합알림센터일 가능성은 사용자 추측으로 구분한다.
- 공통 정본 `DEVELOPMENT_STYLE.md`의 명명/산정 규칙과 `AGENTS.md`, `SESSION_WORKFLOW.md`, `AI_WORKFLOW.md`, 앱 온보딩의 현행 예시를 맞췄다. **1SP=6시간 유지**, AI 점수는 초안, 카드별 실제 시간·재사용/완료분·중복 버퍼·AI 활용 근거 검토, 공수/병행 일정 구분, 사용자 검토 및 Jira 쓰기 권한을 명확히 한다. 카드 분할 시 합계 보존과 근거가 바뀐 재산정을 구분한다.
- 이후 사용자 요청으로 통합알림센터의 실제 Jira 13개·공통 설계·상위 일정 댓글과 과거 산정 과정을 읽기 전용 대조했다. 31SP 합산은 맞고 재사용도 반영됐지만, 1명+Codex의 13작업일로 연결하는 공수 단위·병행 근거, 카드별 시간의 검증 근거, QA 차감 후 필수 개발 검증 배분이 약했다. 이것이 Tom의 실제 의도이거나 31SP가 명백히 과다하다고 확정하지 않는다. 상세는 [통합알림센터 정본](dentlink-unified-notification-center.md)에 기록했다.
- **사용자 최종 지시/마감:** 원문과 기존 Jira 점수는 유지하고 오늘 확인한 내용을 앞으로의 공통 지침에 반영한다. SP/사람 투입시간/경과 일정의 단위 일치, 최장 제품 기간만 사용하는 병행 계산 금지 조건, 별도QA 제외 시 필수 개발 검증 공수 보존을 보완했다. 개인 기록 저장·동기화 후 메인세션은 보관하지 않고 대기하며, 기존 추정치 재작성·원문 수정·제품 변경·추가 조사나 재산정을 자동으로 시작하지 않는다.

## 알림센터·추가 앱 목록·이메일 범위 분리 — 2026-11-03

- 사용자 확정: [통합알림센터](dentlink-unified-notification-center.md)는 웹/앱 알림함·설정, 노티/푸시 클릭 처리와 합의한 추가 앱 목록(DL-17202)을 담당한다. 추가 목록은 전용 메뉴 없이 노티·푸시 진입만으로 진행하며 메뉴 개선은 후속이다.
- 이메일 CTA·설치 여부 연결·SES·이메일 분석은 DL-17183/17187과 [별도 이메일 정본](dentlink-email-cta-tracking.md)에 분리한다. 알림센터의 검토·개발·검증·완료 조건에 포함하지 않는다.
- 작업 개념별로 원 앱 미지원 조사·앱 추가 항목·이메일을 같은 상위 위치로 분류했다. 앱 추가 항목은 기존 단일 문서를 직접 두고 이메일은 대문 아래 자료 3개를 묶는다. 불필요한 중간 대문·획일적 규격을 만들지 않고 본문·공유 링크를 유지한다. 기존 공통 코드와 이메일 전용 변경이 같은 feature에 남아 있으므로 문서 정리를 제품 코드 분리/배포 완료로 해석하지 않는다. 상세 이력은 각 기능 정본을 따른다.

## v1.91.0 + LBX 스테이징 반영·Admin 배포 시작 — 2026-10-30

- **마감:** 사용자가 배포 진행과 기존 Admin 취소 → LBX만 스쿼시 머지 → 새 Admin 배포 순서를 확인하고 정리·대기를 지시했다. 개인 기록을 정리해 요청 처리를 마감한다. 추가 결과 조회·감시·QA·제품 변경 없이 메인세션을 보관하지 않고 대기하며, 최종 배포 성공을 확인한 것으로 기록하지 않는다.
- 아래 준비한 [PR #4810](https://github.com/Innvoaid/dentlink-client/pull/4810)은 사용자가 **16:41:47 KST 병합**했다. release/v1.91.0 코드가 stage에 반영됐고 서비스별 배포가 시작됐다. 이후 사용자가 **어드민 배포만 취소하고 LBX를 재추가한 코드로 어드민 배포**를 명시했다.
- 기존 Admin run `41021662707`은 `completed/cancelled` 확인 완료. LBX 원본을 그대로 사용한 [PR #4811](https://github.com/Innvoaid/dentlink-client/pull/4811)을 생성·검사 후 병합했다. 현재 stage `155acfbfe3c301727c4b5c25380e6ae05e9e0b99`는 **v1.91.0 + 기존 LBX만 포함**하며 예상 tree와 일치한다. release/master/LBX 원본은 유지하고 Clinic/Lab 배포는 취소·재실행하지 않았다.
- **Admin 새 배포:** [run 41022675810](https://github.com/Innvoaid/dentlink-client/actions/runs/41022675810), **16:51:42 KST 시작**, source SHA는 위 stage와 같다. 시작 시 `in_progress`이며 최종 성공·실제 서비스 반영·QA 완료는 아직 확인하지 않았다. 결과 확인 가능 시각은 17:06:42 KST 이후다.
- 상세 증거·배포 재개점은 [LBX 정본](dentlink-client-lbx.md)의 최신 체크포인트에 기록했다. LBX 추가분 가드는 `NO_IMPACT`지만 아래 릴리스 전체 `NEEDS_RUN`은 유지한다. LBX 운영 릴리스 홀드도 유지한다.

## 앞선 v1.91.0 스테이징 PR 준비 — 2026-10-30

- 사용자 목적은 **11월 2일 월요일 운영 배포 예정인 release/v1.91.0을 먼저 스테이징에 반영**하는 것이다. 이후 필요하면 LBX만 별도 추가한다. 마지막으로 사용자가 말한 배포 프로세스를 `원격 stage 삭제 → 최신 master에서 stage 재생성 → release PR`로 명확히 했으므로 이번 실행은 PR 준비에서 멈췄다.
- 원격 master `57bb759ca08e3752140ceffdae2a5421934ec242`, release/v1.91.0 `4dd8f4097bde14838c2fab5b8a706c0609d4fc84`, 이전 stage `dcc32cd5dc73cc32c8118ce5bf8729f0b4c7c9ba`를 실조회했다. stage 보호·유효 ruleset·열린 base/head PR은 없었다. 이전 stage를 로컬 `refs/recovery/stage-before-v1.91.0-20261030`에 보존하고 SHA lease로 삭제, nonexistence lease로 정확한 master에서 재생성했다. 원격 stage=master를 확인했으며 로컬 feature/DL-17125@e8e15ed66·clean은 유지했다.
- [PR #4810](https://github.com/Innvoaid/dentlink-client/pull/4810) **release/v1.91.0 → stage** 생성·세션 첨부 완료. 실제 base/head SHA와 6커밋·54파일(+2750/-83), 전체 경로 일치를 확인했다. 충돌 없이 예상 병합 트리 `6715064b3d96d24417b5dba281e35faab45dfb9c`가 release 트리와 같다. PR은 OPEN·일반 PR·미병합이며 생성 직후 CodeRabbit/add-reviews 성공, guard 진행 중으로 최종 CI 통과를 선언하지 않는다.
- 기존 stage의 master 대비 차이는 LBX PR4804였다. 이번 릴리스에는 해당 변경이 없고 사용자도 후속 별도 반영을 명확히 했다. LBX 원본 branch/worktree는 변경하지 않았으며 자동 재추가하지 않는다.
- 저장소 E2E 가드의 전체 릴리스 정적 판정은 **NEEDS_RUN**으로 기록하고 PR 생성 전 check를 통과했다. 확정 파손은 발견하지 못했으나 출고일 수정으로 `04_labShipment`의 첫 valid 날짜가 오늘로 바뀔 수 있어 실행 검증이 필요하다. 05 상태 전환·08 피드백도 공통 모달 회귀 후보다. 별도 E2E 실행/수정은 하지 않았다. 정상 push hook 성공은 현 checkout 검사이며 release 전체 런타임 검증과 구분한다.
- **남은 일:** 사용자 병합/배포 지시 후 최신 PR·release·stage를 재확인하고 Clinic/Lab/Admin 배포 및 전체 STG E2E·QA를 각각 확인한다. 서비스별 변경 경로는 이번 diff에 모두 포함됐고 workflow 변경은 없다. stage 재생성 직후 조회에는 새 push 배포 실행이 없었지만 이후 실행 여부·서비스 반영까지 확인한 것은 아니다. 이번 PR 병합·workflow dispatch·LBX 반영·배포 결과 감시는 수행하지 않았다.

## DL-17124 / DL-17125 출고 예정일 수정 인계 — 2026-10-30

- 사용자 승인: 상위 [DL-17124](https://innovaid.atlassian.net/browse/DL-17124)의 기존 Frankie 하위 [DL-17125](https://innovaid.atlassian.net/browse/DL-17125)를 재사용해 제목·본문을 정리하고 구현·검증한다. 접수 당시 하위 제목은 `[Bug] d`, 본문·댓글 없음이었다. 상위 댓글 4개를 확인했으며 과거 출고 예정일 선택은 의도된 동작이 아니고 FE 수정 대상이다. 제작 단계별 알림·치과 노출 정책 변경은 범위에 넣지 않는다.
- **DL-17125 기공소 출고 예정일 수정** 세션(`01a18af5-8028-71b1-a8ce-83ee0aadfee0`)을 메인 프로젝트 폴더·Mac local에 생성했다. 프로젝트 등록·초기 작업 시작·메인과 같은 `gpt-6-astra / ultra` 적용을 확인했다.
- 기공소 웹의 작은 수정으로 분류했다. 기본 `/Users/parkjongsun/Repository/dentlink-client`는 접수 시 master@57bb759ca·clean이며 다른 작업은 별도 worktree에 있다. 새 폴더/worktree 없이 이 checkout에서 최신 원격과 소유권을 재확인하고 `feature/DL-17125`로 준비하도록 인계했다. 아직 branch 준비·카드 수정·구현 완료의 증거는 아니다.
- 담당 세션은 첨부·입력 경로·날짜 제약을 확인해 하위 카드 정리 → 최소 수정 → 실제 화면 및 관련 검증을 진행한다. 로컬 env 상속은 공통 지침을 따른다. 결과는 해당 세션에서 사용자에게 보고하며 제품 commit/push/PR/merge/배포는 별도 지시를 기다린다.

## 공유기공소·밀링센터 세션 준비 — 2026-10-29

- **릴리스 병합·마감(2026-10-30):** 원본 `feature/DL-17101@a7aa540a2`의 [PR4817](https://github.com/Innvoaid/dentlink-client/pull/4817)이19:39:37 KST `release/v1.91.0`에 병합됐다(merge `1d99edfdeba28d9aaa23e3a904c3b1c43495a67d`, GitHub 조회 및 사용자 확인). 개발/스테이징으로의 릴리스 통합·배포는 사용자가 직접 진행한다. 에이전트의 추가 구현/PR/병합/배포/감시는 없고 이번 릴리스의 배포 결과는 미확인이다. 원본·기존 배포 브랜치/worktree를 보존하고 후속 피드백까지 대기한다. Jira는 이번 마감에 변경하지 않았다.
- **릴리스 전달 이력(2026-10-30):** 사용자가 개발배포용과 분리해 원본 기준 release/v1.91.0 PR을 요청했다. `feature/DL-17101@a7aa540a2` → `release/v1.91.0@ffd4f05c8` PR4817을 생성했다. 원본5커밋/32파일만 포함, merge결과 기능파일=원본, E2E NO_IMPACT mark/check 통과. 추가코드/브랜치/서버 없이 하위댓글44751을 남겼으며 상태 Ready for Deploy·Fix Version·상위는 변경하지 않았다. 이 준비 당시 미병합 상태는 위 병합 확인으로 대체됐다.
- **최종 배포 확인(2026-10-30):** PR4805 merge80411ee78의 Lab DEV [배포run40999077849](https://github.com/Innvoaid/dentlink-client/actions/runs/40999077849)가12:53:04 KST success, Docker build/push와 ECS deploy 단계도 success임을 사용자 요청으로 확인했다. 최종 패치 후 제품 변경/열린 관련PR이 없어 추가PR은 필요 없다. 실물 프린터/전체QA/staging·운영은 별도이며 사용자 요청대로 메모리 정리 후 추가작업·감시 없이 대기한다. 아래 배포미확인은 이 확인 이전 이력이다.
- **검토 종료(2026-10-30):** 모델 변경 후 최종 출력 구성을 읽기 전용 재검토했고 신규 회귀 finding 없음·120tests 재통과·원본/배포 패치동일을 확인했다. PR4805는12:44:42 KST develop 병합(80411ee78)을 실조회했으며 배포 성공은 미확인이다. 사용자는 기존 단건/일괄 수출코드 문구 차이도 그대로 두고 병합·배포를 직접 진행한다고 확정했다. 제품/Jira/PR 추가 변경 없이 기록 정리 후 대기한다. 두전용worktree clean·보존, 메인worktree의 다른3005서버는 종료하지 않았다.
- **최신 변경(2026-10-30):** 사용자가 최종 범위를 공통 라벨·스티커 + INTERNAL 부착용 추가로 바꾸고 구현·개발용PR을 승인했다. 신규 설정 패널/미리보기는 부착용에만 유지한다. 원본 `feature/DL-17101@a7aa540a2`와 별도 `feature/DL-17101-common-print-develop@46bb74fd6`를 푸시하고 [PR4805](https://github.com/Innvoaid/dentlink-client/pull/4805) 하나를 develop 대상 OPEN·미병합으로 준비했다. 양쪽120tests/타입/정상훅·원본Chrome 부착용2건2장/공통2건4장·상세스티커 확인, 하위설명/댓글44725 갱신·Ready for Deploy 유지·상위무변경. 검증서버/탭종료, 브랜치/worktree보존. 아래3종 분리/유지결정은 이전 이력이며 [전용 최신 체크포인트](dentlink-lab-shipping-print.md)가 우선한다.
- 후속 논의 종료(2026-10-30): 설정 패널·미리보기 공통 적용은 검토만 하고 보류했다. 일반적인 출력 UX 사례와 이번 요구를 대조한 뒤 사용자가 **추가 수정 없이 현재 구현 유지, 실제 프린터 확인 후 문제 전달**로 확정했다. 프리셋/고급 설정은 선택 후보이며 필수 후속 작업이 아니다. 실물 출력 검증은 미완료로 구분하고 추가 요청까지 대기한다. 제품/Jira/PR 변경 없이 [전용 체크포인트](dentlink-lab-shipping-print.md)에 근거·영향·재개점을 보존했다.
- 최종 정리(2026-10-30): DL-17101 사용자 로컬 확인 완료, PR #4802 develop 병합(61da80eae) 확인 후 작업 종료. 로컬3005 서버를 종료했고 원본/배포용 브랜치·worktree는 보존했다. 하위 Ready for Deploy 상태는 임의 변경 없이 사용자 확인/종료 댓글44710 추가. 배포 결과·실물 인쇄·번역 시트는 별도 후속이며 자동 재개/감시 없음.
- 사용자가 질문을 별도 세션에서 이어가기 위해 **공유기공소·밀링센터 세션**(`01a18682-0535-7aa3-9d30-9440b0b90a01`)을 요청했다. 기존 메인 프로젝트 폴더·Mac `local` 호스트에 정상 등록했으며 메인과 같은 `gpt-6-astra / ultra` 적용 및 초기 지침 읽기 시작을 확인했다.
- 기본 지침·제품 저장소 분리·검증 및 승인 경계·기공소 번역/i18n·개인 컨텍스트 관리 방법을 전달했다. 별도 프로젝트/worktree/branch는 만들지 않았다. 초기 등록 기록은 메인에서 저장하며 휴대폰 표시 자체를 확인한 것은 아니다.
- DL-17101 출력 분리 PR4801은 사용자 배포 전달을 받았다. 후속3종 독립 설정·용지·정렬·실시간 미리보기·새 창 확대는 원본 `feature/DL-17101@3132e836f`, 배포 `feature/DL-17101-print-settings-develop@9e64614a8`에 커밋·푸시했고 [PR #4802](https://github.com/Innvoaid/dentlink-client/pull/4802) 하나를 갱신한 뒤 사용자가 로컬 확인을 마쳤다. PR4802 develop 병합을 실조회하고 실행 작업을 종료했다. 형식별 저장/취소·회전·3종각1건1장/2건2장 native 미리보기, 타입/82tests/양쪽push훅 통과. 실물 인쇄·운영 번역 시트는 남았다. 하위 설명/댓글44709·44710만 갱신, 상위DL-17099 무변경. [전용 체크포인트](dentlink-lab-shipping-print.md)가 정본이다.
- 원본 워크트리 `/Users/parkjongsun/Repository/dentlink-client-dl-17101`과 원본 브랜치를 함께 유지한다. 메인은master clean, 기존배포브랜치도보존했다. 사용자 명시 승인으로 새세션/워크트리의 로컬준비는 메인의 해당서비스 env를 값조회 없이 그대로 상속하며, 이번Lab에 적용해3005서버를 원본경로에서 실행했으며 사용자 최종확인 후 종료했다.

## DL-14899 헬프센터 News 수정·스테이징 및 웹뷰 사용자 확인 완료·대기 — 2026-10-30

- **최종 판단/대기 지시:** 사용자가 스테이징 배포 후 모바일 모드·새로고침 조건에서 상용과 배포된 스테이징의 차이를 확인했다고 전달했고, 처리 완료로 정리·대기를 요청했다. 이어 사용자 관찰뿐 아니라 에이전트도 마감에 동의하는지 확인했다. 기존 운영 재현(CSS 누락과 화면 밖 카드), 한 줄 수정, Clinic·Lab 로컬 표시 확인, 이번 사용자 비교 결과가 일치하므로 **이번 News 미노출 수정 범위는 마감 가능**하다고 판단했다. 확인한 범위에 추가 수정이 필요한 문제는 발견되지 않았다. 아래 미검증 항목을 전체 QA 완료로 바꾸지는 않는다. 사용자 재개 지시 전 추가 구현·검증·리뷰 조회·병합·배포·브랜치 정리·감시를 자동 실행하지 않는다.
- **웹뷰 추가 확인:** 마감 중 사용자가 "내가 웹뷰도 방금 확인했어"라고 전달했다. 이번 News 미노출 건의 웹뷰 사용자 확인 완료로 반영하고 완료·대기 판단을 유지한다. 제품(Office/Lab), OS, 세부 조작은 특정하지 않았으므로 양쪽 앱·모든 OS·좌우 스와이프 전체 검증 완료로 확대하지 않는다. 아래 에이전트 검증 제한은 사용자 웹뷰 확인과 구분한 이력이다.
- **최신 전달 상태:** [PR #4806](https://github.com/Innvoaid/dentlink-client/pull/4806)은 GitHub 현재 커넥터 조회에서 **MERGED**, base `release/v1.91.0`, merge SHA `cd75b97a9a8aac8aff08f9854f14116b032d3c22`, 병합 시각 2026-10-30 16:19 KST를 확인했다. 갱신한 `origin/stage@155acfbfe`에도 `swiper/css` import가 포함돼 있다. 스테이징 배포와 수정 전후 차이는 사용자 확인이며, 에이전트가 스테이징 모바일 화면이나 배포 Actions 성공을 독립 검증했다는 뜻은 아니다. 상용 반영 완료는 주장하지 않는다. 아래 OPEN·PR 유지 기록은 이 병합 전 이력이다.
- **재현 조건 재확인:** 사용자가 처음에는 PC 브라우저 창 너비만 줄여 상용과 차이가 없다고 보았다. 현재 코드의 `react-device-detect.isMobile` 분기는 너비만으로 바뀌지 않으며, 모바일 기기 모드로 전환한 뒤 새로고침해야 모바일 슬라이더가 적용됨을 설명했다. 이후 사용자가 해당 조건에서 상용과 스테이징의 차이가 보인다고 확인했다. 이번 변경은 카드 디자인·내용 변경이 아니라 모바일 슬라이더 기본 CSS 누락 보완이다. 이번 후속 조사에서 제품 코드·PR·Jira를 변경하거나 로컬 서버를 재시작하지 않았다.
- **사용자 승인/완료 범위:** 10/29 사전조사·저장 후 대기에서, 10/30 사용자가 브랜치 생성·구현·커밋·푸시·PR과 대상 `release/v1.91.0`을 명시 승인했다. 이어 이번 작은 변경의 별도 화면 검증은 생략하고 본인이 확인하겠다고 명시했다. 이는 이번 작업의 검증 범위 조정이며 다른 앱 작업의 검증 원칙을 완화하는 일반 규칙은 아니다.
- **구현/전달:** 최신 `origin/master@57bb759ca`에서 `feature/DL-14899`를 생성하고 `/Users/parkjongsun/Repository/dentlink-client-dl-14899`에 분리했다. 메인 checkout의 다른 활성 세션 `feature/DL-17125`는 보존했다. `shared/ui/src/HelpCenterUI/Main/ThumbnailListSwiper.tsx`에 `import "swiper/css";` 한 줄 추가. 커밋 `6996623ddfe7d558c479aae1cde61bfd1de11da2`, [PR #4806](https://github.com/Innvoaid/dentlink-client/pull/4806) OPEN/일반 PR, base `release/v1.91.0`, head `feature/DL-14899`, 변경 1파일/+1줄을 실조회했다. 로컬 clean·원격 0/0. 앱 네이티브·API·카드 동작은 변경하지 않았다.
- **검증/로컬 준비:** Clinic·Lab·Admin 타입 및 커밋/푸시 훅 통과. 기존 lint warning은 남음. 훅의 Admin DLOS 9개, 공용 config 21개·hook 32개 테스트 통과. 새 worktree의 Next 타입 선언을 정상 생성했으며, 최초 push는 로컬 coverage baseline 부재로 중단되어 메인 worktree의 기존 ignored 기준 파일을 그대로 상속하고 재실행했다(기준 재작성·훅 우회 없음, 커버리지 개선 주장 아님). E2E 영향 가드 `NO_IMPACT`, 기존 결제·배너·팝업은 동일 CSS를 이미 로드함을 대조. E2E 파일 변경·실제 E2E 실행 없음.
- **10/30 추가 코드 점검:** 사용자가 수정 확인 후 다른 사용처의 import 누락 조사를 요청했다. web Clinic·Lab·Admin·shared 및 최신 master/release의 Swiper 직접 사용 5곳을 대조했다. 이번 ThumbnailListSwiper 외 공용 배너·팝업과 Clinic 결제 슬라이더 2곳에는 기본/필요 pagination CSS가 이미 있다. 추가 코드 수정 없음. 이는 CSS 누락 감사이며 모든 화면 기능의 무결함 선언은 아니다.
- **10/30 로컬 재검증:** 사용자가 이후 로컬 실행 확인을 명시 요청해 앞선 화면 검증 생략을 이번 범위에서 재개했다. 사용자 직접 로그인 후 exact SHA `6996623dd`의 Clinic 3210·Lab 3215에서 Chrome iPhone SE(375×667, 모바일 UA)로 `/help` 직접 진입·새로고침을 확인했다. News는 Clinic 4개, Lab 3개가 DOM에 있으며 두 `.swiper-wrapper` 모두 `display:flex`, 카드 영역 높이 191px로 실제 가운데 카드가 표시된다. Clinic `/help/articles/55`, Lab `/help/articles/44` 상세 연결도 관찰했다. 데스크톱 모드로 복귀·새로고침 후 목록 표시도 유지된다.
- **에이전트 검증 제한:** 좌우 스와이프는 자동 입력의 timeout/클릭 처리 때문에 실제 전환 증거를 확보하지 못했다. 제품 동작 이상 또는 정상 어느 쪽으로도 확정하지 않는다. 양쪽 DEV 계정의 Release Note 목록은 비어 있어 게시물이 있는 상태의 표시·스와이프 검증은 미완료. 실제 iOS/Android 앱 WebView는 에이전트의 로컬 브라우저 검증 범위가 아니며, 이후 사용자 웹뷰 확인은 위 최신 기록을 따른다. 검증 도중 사용자의 로그인 입력과 충돌해 즉시 조작 중지했고, 사용자가 재개를 지시한 뒤 이어갔다.
- **검증 산출물/실행 상태:** `/Users/parkjongsun/.codex/visualizations/2026/10/30/dl-14899/lab-news-mobile.jpg`, `clinic-article-mobile.jpg`, `lab-article-mobile.jpg`에 화면 증거가 있다. 임시 모바일 모드·추가 device type 옵션·DevTools는 복구/종료했다. 사용자 마감 지시에 따라 exact worktree cwd를 재확인한 Clinic 3210(PID 31823)·Lab 3215(PID 31791)를 종료했다. lsof의 두 포트 LISTEN 없음과 ps의 두 PID 없음으로 종료를 확인했고, 해당 localhost 검증 탭도 남아 있지 않다. 제품 코드 clean, PR/커밋 추가 변경 없음. 원본 branch/worktree와 ignored env는 보존한다. 이후 실행 시 포트/cwd를 다시 확인한다.
- **Jira 마지막 확인 상태:** [DL-14899](https://innovaid.atlassian.net/browse/DL-14899)는 Frankie 담당 하위 작업이다. 사용자의 상태만 변경 요청으로 허용된 workflow `해야 할 일 → 진행 중 → Ready for Deploy`를 적용했고, 당시 마감 재조회에서도 **Ready for Deploy(개발 완료·배포 대기)**를 확인했다. 이번 스테이징 확인 후에는 Jira를 재조회·변경하지 않았다. 본문·댓글은 추가/수정하지 않았고 상위 DL-14898도 변경하지 않았다. 카드 상태는 배포 완료를 뜻하지 않는다.
- [2026-05-25 Slack 원문](https://innovaidhq.slack.com/archives/C09613TBE5A/p1779715031187929)과 첨부 `F0B5TUUBCP5`를 실제로 읽었다. 카드의 ‘New’는 화면상 **News 게시물 목록**을 뜻한다. Order/Shipping·View More 아래 News 제목만 있고 회색 콘텐츠 영역이 비어 있다. 당시 앱 담당자는 웹뷰 영역이라고 설명했고 제보자는 모바일 웹에서도 동일 현상을 확인했다. 두 Jira 카드의 댓글 0개와 Slack 답글 7개는 별개다.
- 사용자 요청에 따라 같은 **메인 프로젝트 폴더**, 기존 Mac `local` 호스트에 **DL-14899 헬프센터 New 영역 조사** 세션(`01a18601-2719-77a3-8d2a-1962bc49e5b8`)을 생성했다. 프로젝트 연결과 초기 조사 턴, 메인과 같은 `gpt-6-astra / ultra` 적용을 확인했다. 실제 휴대폰 목록 노출은 별도 확인 대상이다.
- **10/29 운영 재현:** 로그인된 Chrome에서 `https://portal.dentlink.io/help` 직접 진입. 데스크톱에는 News 4개가 표시됐지만 DevTools iPhone SE(375×667, 모바일 UA)로 새로고침하면 원문과 같은 빈 News 영역이 재현됐다. Release Note도 동일했다. 이는 Chrome 기기 에뮬레이션 관찰이며 실제 iOS/Android 앱·실기기 검증은 아니다. 단순 viewport 축소는 UA 기반 분기를 타지 않아 이 재현을 대신하지 못한다. 임시 viewport·기기 모드·DevTools 필터는 조사 후 복구했다.
- **10/29 수정 전 원인 근거:** 모바일 전용 `shared/ui/src/HelpCenterUI/Main/ThumbnailListSwiper.tsx`는 `swiper/react`만 import하며 `swiper/css`가 없다. 운영 DOM에는 섹션별 카드 4개가 존재하고 관련 게시글 GET은 200이었다. `.swiper-wrapper`는 `display:block`, 높이 764px, translateX(-440px)이고 모든 카드의 x 범위가 -440~-205px로 화면 밖이었다. 부모 overflow:hidden으로 가려진다. 실제 로드된 v1.90.0 CSS(`435cb33a3ae9e4d0.css`)에도 swiper 규칙이 없고 inline에는 부분 스타일만 있다. **모바일 슬라이더 기본 CSS 누락으로 인한 레이아웃 문제**를 확인했다. 5월 당시 서버·브라우저 상태까지 같은 원인이었다고 소급 확정하지 않는다.
- **담당 범위:** 자체 Next `/help`와 `/office/contents/boards`·게시글 API이며 외부 헬프센터/iframe 설정이 아니다. Clinic·Lab의 `HelpCenterMainContents.tsx`가 `react-device-detect.isMobile`로 공용 Swiper를 선택한다. Office·Lab 앱은 각각 portal/lab의 `/auth/redirect?next=/help`를 WebView로 열고 모바일 UA에 `-DentlinkAppWebView-`를 붙인다. News 렌더링은 웹 소유다. 공용 웹 스타일 로드 보완이 작은 수정 후보이며 앱 네이티브 코드 변경 필요 근거는 없다.
- **10/29 조사 당시 코드 기준/보존:** web `origin/master@57bb759ca08e3752140ceffdae2a5421934ec242`; checkout `feature/DL-17011@9dcb644d566cee06fa0019c16b7f47cdf10e8d36` clean, 관련 파일은 master와 동일. Office `origin/main@7f586790e0bbd7b288458e29f00654d38ba68da2`, Lab `origin/main@51441039751b63a08c82a1be9695c805c8af1539`를 읽었다. 앱 checkout의 알림센터 작업 변경(`feature/DL-17059`, `feature/DL-17060`)은 보존했다. 필요한 fetch 외 제품 코드·checkout·branch·worktree·commit/push·PR·Jira 변경 없음.
- **남은 일/재개점:** 이번 News 미노출 수정에 추가 구현 예정은 없다. PR은 위 최신 기록대로 이미 병합되었으며 별도 PR 조작은 하지 않는다. 원본 `feature/DL-14899@6996623dd`와 `/Users/parkjongsun/Repository/dentlink-client-dl-14899`는 clean 상태로 보존하고, 종료한 로컬 3210·3215는 마지막 정리에서도 LISTEN 없음으로 확인했다. 사용자 요청까지 대기하며, 이후 요청이 오면 개인 컨텍스트와 PR/exact worktree 및 요청한 환경을 갱신하고 해당 범위만 재개한다. 상용 배포·추가 QA는 별도 요청 사항이다. 사용자 웹뷰 확인을 보존하되, 미검증인 실제 좌우 스와이프·게시물이 있는 Release Note·모든 제품/OS 조합까지 전체 QA 완료로 승격하지 않는다. 데이터 없는 상태 개선이나 UA 분기 재설계는 이번 범위가 아니다.

## 앱 공통 브랜치 전략 변경 — 2026-10-29

- 통합알림센터 세션에서 사용자가 **Office·Lab 앱 모두 `main → feature → release → main`** 전략으로 변경했다고 확정했다. 신규 `feature/<Jira>`는 최신 origin/main에서 시작하며 develop은 더 이상 운용하지 않는다. 남은 develop은 점진적 정리 대상이고 이번 지시만으로 삭제하지 않는다.
- 공통 AGENTS/SESSION_WORKFLOW와 [앱 온보딩 지침](dentlink-app-onboarding.md)에 반영했다. 과거 develop 기준·PR 대상·release→develop 동기화 기록은 현재 전략으로 사용하지 않는다. 구현 상세는 기능 정본에 유지한다.

## 웹 v1.90.0 배포 기준 확인 — 2026-10-27

- 사용자 요청으로 원격 refs와 실행 대상을 한 번 확인했다. `release/v1.90.0`과 `prd/clinic/v1.90.0`, `prd/clinic-ohio/v1.90.0`, `prd/lab/v1.90.0`, `prd/admin/v1.90.0`은 모두 **`4168fba5aad347e6958412057b4bf35d856f4473`**를 가리킨다. 릴리스 커밋에서 태그를 만들어 배포한다는 목적과 일치한다.
- 아래 Actions는 해당 태그 push로 시작했고 실행 `head_sha`도 모두 위 커밋이다. **18:06 KST 메타데이터 조회 당시 진행 중**이었으며 완료 결과는 재조회하지 않았다.

| 서비스 | 시작 시각 KST | 실행 |
| --- | --- | --- |
| Clinic | 18:02:09 | [40477752750](https://github.com/Innvoaid/dentlink-client/actions/runs/40477752750) |
| Lab | 18:03:13 | [40477879968](https://github.com/Innvoaid/dentlink-client/actions/runs/40477879968) |
| Admin | 18:03:48 | [40477951931](https://github.com/Innvoaid/dentlink-client/actions/runs/40477951931) |

- 같은 exact SHA의 PRD workflow·Dockerfile을 대조했다. 태그 커밋 checkout → 해당 소스 build context → `prd-${github.sha}` 이미지로 전달하며 다른 브랜치 재checkout은 없다. Clinic workflow 하나가 서울·Ohio 양쪽을 처리한다.
- 이번 확인은 **배포 기준/실행 대상 일치**다. 최종 성공·serving revision·서비스 안정화·사용자 QA의 증거는 아니다. 특히 Lab/Admin은 workflow에서 안정화를 기다리지 않으므로 성공 상태만으로 확대하지 않는다. 자동 후속 감시는 시작하지 않으며 결과 확인은 사용자 요청과 공통 배포 확인 주기를 따른다.
- 제품 코드·branch·tag·배포 설정은 변경하지 않았다. 기본 checkout은 `feature/DL-17011@9dcb644d5`·clean·upstream0/0 그대로이며 로컬 checkout과 원격 태그 배포 기준을 혼동하지 않는다.
- **마감:** 사용자가 기준 일치 설명을 확인했으며 이번 확인 요청은 완료했다. 기록을 정리하고 추가 변경·배포 결과 재조회 없이 대기한다. 최종 배포 성공은 확인 완료로 승격하지 않으며, 사용자가 별도로 결과 확인을 요청할 때 위 실행부터 대조한다.

## 과거 업무 색인 — 2026-10-27

현재 업무 단계는 [프로젝트 색인](../PROJECTS.md)과 각 정본 최상단을 따른다.

| 업무 | 담당 정본에 기록된 단계·재개 경계 | 상세 정본 |
| --- | --- | --- |
| 메인세션 | 상시 중앙 조율·개인 컨텍스트 관리. 보관하지 않고 유지 | 이 문서의 Session Ownership |
| LBX / DL-16387 | 원본 수정·별도 develop 전달 및 사용자 개발 배포 완료 기록. 원본 보존·운영 홀드 유지 | [LBX](dentlink-client-lbx.md) |
| 디자인시스템정비 | 원천/통합 운영 반영 완료. DL-17046 Studio 갤러리는 관련 동료 코드와 사용자 재개 지시 대기. 하네스는 별도 판단 | [DLDS](dentlink-fe-opportunities.md) |
| 통합알림센터 | 웹·앱 알림함/설정, 노티·푸시 처리, 추가 앱 목록. 이메일 제외·메뉴 후속 | [통합알림센터](dentlink-unified-notification-center.md) |
| 이메일 CTA / DL-17183·17187 | 별도 연결·분석·SES 검토. 알림센터 완료 조건에 포함하지 않음 | [이메일](dentlink-email-cta-tracking.md) |
| DL-17012 앱 미지원 기능 우선순위 | Notion 최종 표 정리·검토 완료, 추가 요청 대기. 제품 구현 아님 | [모바일웹·앱 비교](dentlink-mobile-web-app-parity.md) |
| 권한관리 / DL-16317 | 배포·정리 완료 기록. 이후 발견된 회귀·후속 QA는 개별 근거로 구분 | [권한관리](dentlink-permission-management.md) |
| 후속 QA / DL-17011 | 구현·PR 병합 후 10/27 사용자 배포 완료·추가 QA 없음 확인. 업무 종료·세션 보관 요청 기록 | [권한관리](dentlink-permission-management.md) |
| Office 컨펌 오류 / DL-17038 | 수정 전 Render Error 재현·수정본 한정 검증·임시 브랜치/런타임 정리 완료 | [Office 앱](dentlink-app.md) |
| Office LinkTalk SIGSEGV | 확보 가능한 범위 조사 마감. 일치 dSYM 부재로 정확 원인 미확정, 증거 확보와 별도 재개 요청 대기 | [전용 조사](dentlink-app-linktalk-sigsegv-investigation.md) |
| Billing Statement / DL-16796 | 운영 포함·정리 완료 기록, 추가 예정 작업 없음 | [Billing](dentlink-client-billing-statement.md) |
| 웹 env / DL-16821 | 운영 반영·기본 로컬 실행 준비·정리 완료 기록. 별도 보안/DEV 후속 자동 재개 금지 | [환경변수](dentlink-client-env-management.md) |

- 세션 보관 요청과 실제 앱 보관 상태, Git 병합과 서버 배포, 에이전트 검증과 사용자 QA를 구분합니다.
- 제품 저장소의 현재 branch/worktree/env·배포 상태는 필요할 때 live 확인합니다. 이 표에 변동 SHA나 개수를 중복 기록하지 않습니다.
- 담당 문서가 이후 갱신되면 그 최신 기록을 따르며, 이 색인의 오래된 단계로 되돌리지 않습니다.

## 담당 세션 식별자

기존 세션을 찾기 위한 기록입니다. 다른 PC에 프로젝트/대화를 자동 복원하거나 현재 실행·보관 상태를 보증하지 않습니다.

| 업무 | 기록된 세션 이름 | ID |
| --- | --- | --- |
| 메인 (사무실 Codex) | 메인세션 | `01a08f0c-2057-7852-ae8d-0cf950a91fd3` |
| 메인 (사무실 Claude) | Dentlink FE 메인세션 (사무실 Claude) | `local_322c0b9d-e807-4b1c-ad23-416fd7d5b025` |
| 메인 (집 Claude) | Dentlink FE 메인세션 | `local_ee66b909-c034-43a9-af56-066bf4ace9c5` |
| 통합알림센터 (사무실 Claude, 분리된 작업 세션) | Dentlink 알림센터 (작업 세션) | `local_62b33d4f-d04d-4faa-8d55-5db9ceefc994` |
| 디자인시스템 | 디자인시스템정비세션 | `01a0a2eb-da08-7131-aaaf-6c14f0cfc204` |
| DL-17012 | DL-17012 기공소 앱 미지원 기능 우선순위 | `01a17657-caad-70f1-9a40-dbde874a3d42` |
| DL-17011 | DL-17011 관리자 그룹 회원 권한 수정 이력 조사 | `01a17658-54e4-7b42-bd92-d0f790d7f2bd` |
| SIGSEGV | 앱 SIGSEGV 오류 원인 조사 | `01a17c4f-57cb-7592-8b7e-b8b937ee7d32` |
| API 조회 | API 사용처 확인 세션 | `01a17b41-6ead-7fc1-9387-42f68aaa86e2` |
| DL-14899 | DL-14899 헬프센터 New 영역 조사 | `01a18601-2719-77a3-8d2a-1962bc49e5b8` |
| 공유기공소·밀링센터 | 공유기공소·밀링센터 세션 | `01a18682-0535-7aa3-9d30-9440b0b90a01` |
| DL-17125 | DL-17125 기공소 출고 예정일 수정 | `01a18af5-8028-71b1-a8ce-83ee0aadfee0` |

## Scope

- Web/Admin repository: `/Users/parkjongsun/Repository/dentlink-client`
- Office app repository: `/Users/parkjongsun/Repository/dentlink-app`
- Lab app repository: `/Users/parkjongsun/Repository/dentlink-lab-app`
  (https://github.com/Innvoaid/dentlink-lab-app)
- 2026-10-06 사용자 확정: 앱은 최근 Office/Lab 저장소로 분리됐다. 앞으로 앱 업무는
  제품을 먼저 구분하고 [Office 앱](dentlink-app.md) 또는 [Lab 앱](dentlink-lab-app.md)의
  정본과 실제 Git을 확인한다. 웹 반응형과 네이티브 앱 적용도 구분한다.
- Durable context: `/Users/parkjongsun/Repository/codex-personal-context`
- Active AI workflow: Codex only. The remote `claude-personal-context`
  repository is retained only as an archive and is not loaded by default.
  (2026-11-11~12 갱신: Claude Code도 사용하며 에이전트별 메인세션 구조는 아래 Session Ownership을 따른다.)

## Session Ownership

현재 배정은 이 문서 맨 위 11/30 기록을 따른다.

- **2026-11-25 당시 Codex 프로젝트 배치:** `list_projects`와 보관되지 않은 `list_threads` 목록을 1회 대조했다. 아래는 앱 프로젝트 소속이며 제품 저장소/worktree나 기존 채팅의 실행 cwd를 뜻하지 않는다. 이 점검에서는 프로젝트/채팅/디스크 폴더 자체를 이동·삭제하거나 업무를 재개하지 않았다.
  - `메인 프로젝트 폴더`: `4a13e754-960d-4ca3-b716-8f7a19311b64`, `/Users/parkjongsun/Documents/ChatGPT/메인 프로젝트`, local.
  - `일반`: `d330efea-adf4-4dd9-9516-c055f14531ce`, `/Users/parkjongsun/Documents/ChatGPT/일반`, local.
  - 이전 별도 LBX·디자인시스템 프로젝트는 현재 프로젝트 목록에 없고, 해당 두 세션은 `일반` 소속이다. 세션 ID/이력 및 기존 cwd는 유지되어 있다. 프로젝트 목록에서 사라졌다는 사실만으로 디스크 폴더 삭제를 단정하지 않는다.

  | 현재 프로젝트 | 채팅 제목 | 세션 ID |
  | --- | --- | --- |
  | 메인 프로젝트 폴더 | 메인세션 | `01a08f0c-2057-7852-ae8d-0cf950a91fd3` |
  | 메인 프로젝트 폴더 | 기공소 라벨·스티커 출력 · DL-17549·DL-17565 | `01a20bee-0fb0-72b0-83df-9619645cb73a` |
  | 메인 프로젝트 폴더 | 알림 발송 이력·푸시 이동 후속 · DL-16140 | `01a2113c-9a63-7b61-989f-9b142991effd` |
  | 메인 프로젝트 폴더 | 기공소 배송 업데이트 패널 노출 · DL-17625 | `01a21141-e9b6-7ab0-becc-65412540bce1` |
  | 메인 프로젝트 폴더 | 관리자 피드백 썸네일 수정 · DL-17615 | `01a2115e-9fc6-7062-9a3f-3f7d626a20e0` |
  | 일반 | LBX세션 | `01a0c2c0-3e4d-7a42-867d-9c80f3fee241` |
  | 일반 | 디자인시스템정비세션 | `01a0a2eb-da08-7131-aaaf-6c14f0cfc204` |
  | 일반 | 의자조사세션 | `01a13d34-5408-7131-809a-16c56483421c` |
  | 일반 | 해외 사용자 포털 접속·API 실패 원인 조사 | `01a1d352-b346-7872-b537-6fe5ffaf4f87` |
  | 일반 | 앱 미지원 기능 우선순위 세션 | `01a17657-caad-70f1-9a40-dbde874a3d42` |
  | 일반 | API 사용처 확인 세션 | `01a17b41-6ead-7fc1-9387-42f68aaa86e2` |

- **11/23 마감 구분:** 이번 보관 확인은 사무실 Codex의 알림센터·마케팅 동의 채팅 대상이다. 아래 11/12 기능 세션 배정은 당시 운영 기록이며 다른 에이전트의 채팅 상태를 이번에 변경하거나 확인한 것은 아니다.

- **기능별 상시 하위 세션·메인 역할 — 2026-11-12 사용자 지시:** 사무실 Claude 메인은 특정 작업에 묶이지 않는 일반 메인으로 둔다(세션에 묶였던 PR #346 표시도 해제). 통합알림센터는 분리된 작업 세션 `local_62b33d4f-…`("Dentlink 알림센터 (작업 세션)", top-level)이 단건이 아닌 알림센터 전체 담당으로 이어받는다(설정·인박스·푸시·랜딩·이후 push/배포 준비 등, 보관하지 않음). 메인은 알림센터 요청을 이 세션으로 보내고, 넘긴 뒤에는 추적·폴링하지 않으며, 완료 알림이 오면 간단히 전달만 한다(사용자가 요청할 때만 재검증).
  알림센터 작업 세션은 사용자 지시로 메인 아래에서 분리(top-level)해 자동 완료 알림이 메인에 오지 않게 했고, 사용자가 시키지 않으면 메인에 보고·메시지를 보내지 않는다(2026-11-12).
  용어(사용자 2026-11-12): 메인 아래 연결된 것은 "하위 세션", 사용자가 말하는 "세션 분리"는 메인과 별개로 기능을 맡는 독립 top-level "작업 세션"이다. Claude Code에서는 `start_session` 직후 분리한다.
  메인은 작업 총괄 세션으로서 새 작업 접수·분류·배정과 작업 지침 업데이트 요청이 올 때 움직이고, 그 외에는 정리·기록 후 대기한다(사용자 재확인, 2026-11-12).
- **에이전트별 메인세션 구조 — 2026-11-12 사용자 확정 (아래 "두 메인세션 관계"를 대체):** 에이전트(사무실 Codex, 사무실 Claude Code, 집 Codex, 집 Claude Code, 이후 추가되는 에이전트)마다 **메인세션은 하나**이며 각자 따로 운영한다. 메인끼리 메시지를 주고받거나 서로 통제하지 않는다. 하위(기능) 세션은 각 메인이 자기 메인 폴더 아래 worktree로 만든다. 공통 기록(지침·결정·진행 상태)은 이 저장소에만 두고, 각 회사 저장소(OpenAI `~/.codex`, Claude `~/.claude`)에는 그 에이전트 실행에 필요한 것만 둔다. 이어받을 때는 pull 후 정본과 live Git·GitHub로 확인한다.

  | 에이전트 | 메인세션 | 메인 폴더 |
  | --- | --- | --- |
  | 사무실 Codex | 메인세션 `01a08f0c-2057-7852-ae8d-0cf950a91fd3` 유지 | 기존 메인 프로젝트 소속 · 실제 cwd `/Users/parkjongsun/Repository` |
  | 사무실 Claude Code | "Dentlink FE 메인세션 (사무실 Claude)" `local_322c0b9d-e807-4b1c-ad23-416fd7d5b025` (2026-11-12 지정, 원래 dentlink-app 폴더에서 옮김) | `/Users/parkjongsun/Repository` |
  | 집 Claude Code | "Dentlink FE 메인세션" `local_ee66b909-c034-43a9-af56-066bf4ace9c5` | `/Users/parkjongsun/repository` |
  | 집 Codex | 미지정(사용 시 같은 규칙으로 하나 지정) | — |

  macOS는 대소문자를 구분하지 않아 사무실 `Repository`와 집 `repository`는 같은 Claude 메모리 폴더 키(`~/.claude/projects/-Users-parkjongsun-repository/memory`)를 쓴다.
  메인은 메인 폴더 아래 모든 프로젝트를 직접 읽기·수정·Git·빌드·실행할 수 있다(구현은 기본 하위 세션, 수정 전 대상 repo·브랜치·worktree 확인, 각 repo 지침 적용). 사용자가 다른 에이전트에게 전하라는 지시는 [AGENT_INBOX.md](../AGENT_INBOX.md)에 남기고, 각 에이전트는 동기화 때 자기 항목을 처리한다.
- **Claude Code 메인세션 지정 — 2026-11-11 (사용자 지시):** 집 Mac의 Claude Code 세션 `local_ee66b909-c034-43a9-af56-066bf4ace9c5`(제목 "Dentlink FE 메인세션", 모델 claude-opus-5-5)을 웹·Office·Lab 전체를 총괄하는 Dentlink FE 메인세션으로 지정했다. 역할은 아래 기존 메인세션 규칙과 같다(접수·분류·조율·기록·마감, 구현은 기능별 하위 세션, 넘긴 뒤 폴링 금지, 메인 보관 금지). 세션 폴더는 원래 `dentlink-client`였으나 기록의 "제품 저장소가 아닌 조율 폴더"에 맞춰 `/Users/parkjongsun/repository`(저장소들이 모인 일반 폴더)로 옮긴다. Codex 고유 절차의 대응은 [AI_WORKFLOW의 Claude Code Mapping](../AI_WORKFLOW.md#claude-code-mapping). 사무실 Mac의 Codex 메인세션 `01a08f0c-…`는 보관하거나 바꾸지 않았다.
- **두 메인세션 관계 — 2026-11-11 사용자 결정 (2026-11-12 위 "에이전트별 메인세션 구조"로 확장됨):** 사무실 Mac의 Codex 메인세션과 집 Mac의 Claude Code 메인세션은 **각각 따로 운영하고, 이 저장소(codex-personal-context)만 공유 보관소로 쓴다.** 서로 메시지를 주고받거나 상대 세션을 통제하지 않는다. 한쪽에서 진행한 내용은 이 저장소 기록으로 넘어가며, 작업을 이어받을 때는 pull 후 해당 정본과 live Git·GitHub로 확인한다. 같은 제품 worktree에 두 메인 쪽이 동시에 쓰지 않도록, 진행 중인 작업의 소유는 각 기능 정본에 적힌 대로 따른다.
- **env 개인 토큰 — 2026-11-11 사용자 확인:** 지침대로 개인 토큰(Jira·OpenAI·Gemini·Notion·N8N 등)은 env에 넣지 않는다. 집 Mac env의 해당 키가 빈 값인 것이 올바른 상태다.
- **개발 계정 저장 — 2026-11-11 사용자 요구:** 개발용 테스트 계정(아이디·비밀번호)은 키체인 등에 저장돼 이후에도 계속 재사용할 수 있어야 한다. 집 Mac은 `~/.local/share/codex-test-sessions/dentlink/development/secure-login-entry/store-test-login.sh`(0700)로 사용자가 직접 입력한다. 비밀번호는 `/usr/bin/security add-generic-password -U -T /usr/bin/security -w`의 숨김 입력으로만 받아 로그인 키체인 service `codex.dentlink.development.{web-clinic|web-lab|app-office|app-lab}`에 저장하고, 같은 폴더 `keychain-references.json`(0600)에는 service·계정만 남긴다. 에이전트는 값을 출력하지 않고, 필요 시 `security find-generic-password -s <service> -w`로 로그인 입력에만 쓴다. 같은 날 사용자가 네 항목을 모두 저장했고, 에이전트가 값 출력 없이 확인창 없이 읽히는 것까지 확인했다. 스크립트는 `store-test-login.sh web-clinic`처럼 항목을 골라 다시 저장할 수 있고 기존 참조를 보존한다. Metro 등 사용자용 실행은 패널 탭 6개 제한에 걸리면 `~/.local/share/dentlink-local-runtime/*.command`(macOS 터미널 창)로 띄운다(현재 Lab Metro).
- **집 Mac 사용자 확인용 환경 준비 — 2026-11-11:** 커넥터는 Claude 계정 연결 Figma(본인 계정, DentLink Team Dev seat)와 Atlassian MCP(`innovaid.atlassian.net` cloudId e167280a…, Jira/Confluence read-write)가 실제 조회로 동작함을 확인했다. 11/10 "Atlassian 사이트 승인 대기"는 해소된 상태다. 인증 필요로 표시되는 `atlassian`·`figma`는 `dentlink-client`의 팀 `.mcp.json`, `plugin:figma:figma`는 플러그인 중복이라 손대지 않았다. Xcode 라이선스 미동의를 발견해 사용자 터미널 탭에 `sudo xcodebuild -license accept`를 띄웠다(사용자 입력 대기). Podfile은 현재 시뮬레이터 arm64를 제외하지 않으므로 앱 플레이북의 "Apple Silicon 시뮬레이터 빌드 경계"는 재확인 대상이다. 사용자 로그인용으로 사용자 터미널 탭에서 Web Clinic3000·Lab3005(`dentlink-client` master)·Office Metro8081·Android 에뮬레이터를 실행했고, 기록과 같은 전용 프로필 `~/.local/share/codex-test-sessions/dentlink/development/browser-profile`(0700)로 Chrome for Testing(CDP 9233)에 두 로그인 화면을 열었다. Office 개발 앱은 에뮬레이터에 Metro 연결 상태로 떠 있고 Reactotron·키체인 접근 앱을 열었다. 테스트 비밀번호는 키체인 service `codex.dentlink.development.{web-clinic|web-lab|app-office|app-lab}` 이름으로 사용자가 직접 넣는다. Chrome "Apple Events의 JavaScript 허용"은 보안 설정이라 에이전트가 바꾸지 않고 사용자가 직접 켠다. 로그인·저장 완료는 아직 확인 전이다.
  - **이후 확인(같은 날):** 사용자가 Xcode 라이선스에 동의했고 Chrome Apple Events JavaScript 허용은 무해한 읽기로 확인했다. 테스트 Chrome의 Clinic·Lab 탭은 로그인 후 `localhost:3000/`·`localhost:3005/`로 이동했다(쿠키는 이름만 확인). Office 앱은 Android·iOS 모두 frankieDevOffice로, Lab 앱은 iOS에서 frankieDevLab으로 로그인 상태를 화면으로 확인했다. Android Lab도 Metro를 Lab으로 바꾼 뒤 frankieDevLab 로그인을 화면으로 확인했다(웹·Office·Lab 양 플랫폼 로그인 완료). Office·Lab 앱은 모두 8081 Metro로 빌드돼 동시에 하나만 연결되므로, 사용자 터미널의 Metro 탭을 제품에 맞게 바꿔 쓴다(현재 Lab Metro 8081). 키체인 테스트 비밀번호 항목은 아직 없다(선택 사항).
- **집 Mac 최종 점검 — 2026-11-11:** 키체인 테스트 계정 4개로 격리된 headless 컨텍스트에서 실제 로그인을 시도해 모두 로그인 API 200·로그인 후 화면 이동을 확인했다(Office 앱 계정은 Clinic 웹, Lab 앱 계정은 Lab 웹으로 같은 서버 로그인 확인, 값 미출력). 네 저장소·개인 컨텍스트 모두 원격과 동일·변경 0, 알림센터 세 브랜치 원격과 동일, 웹 env 5개 존재, Xcode 라이선스·첫 실행 정상, AVD·iOS 개발 앱 2개·Colima 프로필(Stopped)·Reactotron·Chrome for Testing 확인. `java`가 PATH에 없던 것을 `.zshrc`에 `$JAVA_HOME/bin` 추가로 고쳤다. 사용자가 패널 탭을 정리하며 Clinic 서버·에뮬레이터·iOS 시뮬레이터·Metro·테스트 Chrome이 꺼졌고, 검증용으로 Clinic 3000만 다시 켰다(Lab 3005는 유지). 기기 로그인 정보는 기기 저장소에 남는다.
- **실행 환경 복구·운영 지침 — 2026-11-11 사용자 확인:** 사용자가 패널 탭을 정리 대상으로 알고 모두 닫아 서비스·기기가 꺼졌다. Reactotron → iOS 시뮬레이터(Device Hub 창) → Android 에뮬레이터 → Office Metro 8081 → 테스트 Chrome(전용 프로필, 3000·3005) 순서로 다시 켰고, Android·iOS Office 앱과 웹 두 탭의 로그인이 그대로 유지됨을 화면으로 확인했다(Reactotron 연결 3). 앞으로 실행 환경을 띄워 둘 때는 계속 켜 둘 탭과 닫아도 되는 탭을 이름으로 나눠 안내한다. 사용자 지시로 사무실 Mac의 미커밋 변경은 별도로 관리되므로 보고에서 언급하지 않는다.
- 같은 날 이 세팅의 일부로 Claude 메모리를 메인 폴더 키(`~/.claude/projects/-Users-parkjongsun-repository/memory`)로 옮기고 웹 폴더 키에는 링크를 남겼다. 앱 설정은 브랜치 접두어 `claude`→`feat`, 새 세션 Remote Control 연결 켜기로 바꿨다. 새 세션 기본 모델 설정은 `claude-sonnet-4-6`이라, 하위 세션은 `model` 생략(메인 상속)으로 만든다.

- **원격화 구분(2026-10-27):** 기본 의미는 켜진 이 Mac의 기존 세션을 휴대폰에서 그대로 이어 쓰는 것이다. 다른 PC로 실행 환경을 옮겨 Git 기반 컨텍스트를 복구하는 경우와 구분하고, 각 세션에서 같은 의미를 다시 묻지 않는다. 신규 세션은 정상 등록·프로젝트·호스트·초기 턴 확인과 초기 개인 기록 저장/푸시를 기본으로 챙긴다. 연결 설정은 사용자가 관리한다. 사용자의 '메모리화 후 휴대폰에서 보였다'는 경험은 관찰로 기록하며 Git 저장이 모바일 표시를 유발한다는 인과나 현재 표시 완료를 단정하지 않는다. 정본은 [Phone Remote Continuity](../SESSION_WORKFLOW.md#phone-remote-continuity)이다.
- **메인세션 유지 규칙(2026-10-27, 2026-11-25 유지 재확인):** 이 최상위 메인세션 `01a08f0c-2057-7852-ae8d-0cf950a91fd3`는 보관하지 않고 계속 유지·대기한다. 같은 날의 교체·보관 계획은 철회됐다. 보관/영구 종료 요청이나 다른 작업 세션용으로 보이는 대상 불명확 마감 지시가 들어오면 사용자에게 대상을 먼저 되묻는다. 메인 자체가 대상임을 재확인하기 전에는 보관하지 않으며, 일반적인 기록 정리·대기는 그대로 수행한다. 이 추가 확인은 다른 기능 세션 전체에 적용하지 않는다. 정본은 [Dentlink FE Main Session Retention](../SESSION_WORKFLOW.md#dentlink-fe-main-session-retention)이다.
- 직전의 'QA 없이 배포 완료, 정리 후 세션 보관' 메시지는 사용자가 다른 세션에 쓸 내용을 잘못 보낸 것으로 철회했다. 그 메시지를 근거로 SIGSEGV 조사나 다른 업무의 배포/완료 상태를 변경하지 않는다.
- 2026-10-27 **API 사용처 확인 세션** (`01a17b41-6ead-7fc1-9387-42f68aaa86e2`,
  local·생성 당시 메인 프로젝트, 2026-11-25 현재 `일반`)은 단순 API 사용처 확인용으로 계속 유지한다.
  2026-11-10 사용자 지침: API 사용처 조사 범위를 벗어나는 요청이 들어오면
  착수 전에 “이 요청을 이 세션에서 진행하는 게 맞을까요?”라고 먼저 묻고 답을 기다린다.
  원격에서도 찾을 수 있도록 이름·ID·용도만 기록하며, 조회 과정과 개별 결과는
  매번 저장하지 않고 재사용할 결정이나 원칙만 필요할 때 짧게 남긴다.
  Git 원격의 이 기록은 Codex 모바일 목록 동기화 완료를 확인한 근거는 아니다.
- 메인세션은 항상 Dentlink FE 전체를 감독·조율하는 최상위 세션이다.
  신규 업무 접수, 웹·앱 영향 범위, 공통 결정·우선순위, 진행 상태,
  release·배포 단계, 구현 세션 인계와 마무리를 관리한다.
- Git-backed `codex-personal-context`를 관리하며 세션 간 결정·진행 기록을
  정제·동기화한다. 상세 이력은 기능별 문서에, 공통 결정과 조율 상태는 이 문서에 둔다.
  의미 있는 정리 시 개인 컨텍스트를 커밋·푸시한다.
- 필요한 경우 프로젝트 폴더와 세션의 설정·연결·이동·정리를 맡는다.
  실제 폴더, 앱의 표시 이름·연결 경로, 기존 세션 소속·실행 경로를 각각 확인하고
  기존 세션 이력과 진행 중인 제품 작업을 보존한다.
- 메인세션과 새 업무 세션의 앱 프로젝트 소속은 `작업 폴더`다.
  2026-11-25 최종 지침은 개인 컨텍스트 checkout 하나만 유지하는 것이다.
  메인 프로젝트에 속한 기능 세션은 필요한 제품 worktree를 Repository 아래
  둘 수 있다. 앱 그룹과 실제 경로를 혼동하지 않으며, 복구용 임시 관리
  worktree의 연결·정리 상태는 최상단 체크포인트를 따른다.
- **세션 배정:** 작은 작업도 메인과 분리하는 것이 우선이다. 범위가 명확한 단일 제품의 아주 간단한 건만 메인에서 직접 처리할 수 있다. 웹·앱 등 여러 제품에 걸친 동일 기능·버그는 별도 요청이 없어도 작업 세션 하나에 맡긴다. 후속은 기존 담당 세션에서 잇는다. 목적·일정·책임이 독립적일 때만 제품별로 세션을 나누며 저장소·검증·PR·배포·Jira는 제품별로 구분한다. [업무 접수·세션 배정 지침](../SESSION_WORKFLOW.md#new-work-intake-and-session-routing)
- 기존 치과 웹·앱 완료/취소 주문 지연 라벨 두 세션은 사용자 지시대로 유지한다. 이번 지침 보완으로 기존 세션을 병합·재생성·보관하거나 완료 상태를 재조회하지 않는다.
- Every code or Git mutation must still name and confirm the exact product
  repository, branch, and worktree. A shared feature scope does not combine Git
  histories or permit writing from an ambiguous directory.
- 2026-12-03 신규 Jira 접수 기본은 작업 폴더의 새 세션과 전용 워크트리다. 링크만 받으면 먼저 확인하고, 이미 같은 방식으로 요청했으면 바로 준비한다. 담당 세션은 전용 워크트리의 실제 Git 최상위·등록 경로를 확인하고 조사 결과부터 사용자에게 보고한 뒤 다음 지시를 기다린다. [신규 업무 접수 지침](../SESSION_WORKFLOW.md#new-work-intake-and-session-routing)
- 새 작업 세션은 별도 지정이 없으면 생성 시점 메인의
  [모델·추론](../AI_WORKFLOW.md#new-session-model-and-reasoning-default)과
  [실행 권한·승인 정책](../AI_WORKFLOW.md#new-session-permission-matching)을 맞추고 실제 적용값을 확인한다.
- Keep one active writing session per worktree. Repository main-checkout
  sessions are optional helpers for branch/worktree/release administration,
  not permanent web-versus-app session boundaries.
- Shared repository mutations still require the user's explicit authorization.
- 웹 신규 작업의 기준은 최신 `origin/master`로 확정돼 있다. Jira 예정 릴리즈나
  현재 checkout이 release라는 이유로 master 기준을 다시 묻지 않는다. 해당 release에
  이미 반영한 작업의 후속 수정·QA만 release 기반 예외이며, 상세 정본은
  [브랜치 전략](../SESSION_WORKFLOW.md#dentlink-release-train-branch-strategy)을 따른다.

## Top-Level Session Start

1. Pull `codex-personal-context` and read the common guidance plus this file.
2. Read the relevant web and app checkpoints before relying on prior chat.
3. Fetch/pull the relevant product repositories only as required by the current task,
   then verify exact path, branch, HEAD, upstream, dirty state, and worktree.
4. Classify each new request as web, app, or shared before deciding the owning
   implementation session and release target.
5. Follow **New Work Intake And Session Routing**. Confirm a bare Jira link,
   then hand off investigation to its dedicated session and worktree. Continue
   same-task follow-ups with the existing owner.
6. Reconcile Jira, Notion, Figma, Swagger, and live code when the new request
   depends on them; do not re-fetch every external source without a task-driven
   reason.

## 상시 작업 지침의 정본

- 앱의 최종 코드·영향 화면·권한별 에이전트 실행 검증 → 결과/확인표 전달 → 사람의 최종 QA: [앱 검증 지침](../DEVELOPMENT_STYLE.md#app-screen-runtime-verification-before-merge).
- 앱 PR·release·CodePush·스토어 경계와 개발자 참고 흐름: [앱 온보딩](dentlink-app-onboarding.md), [공통 앱 전달 정책](../SESSION_WORKFLOW.md#dentlink-app-release-and-delivery-policy). 참고 흐름으로 확정 정책을 조용히 바꾸지 않습니다.
- 제품별 Jira 카드·상위 댓글 제한: [AI_WORKFLOW](../AI_WORKFLOW.md#jira-work-updates).
- 기공소 정적 문구 변경 시 i18n(코드 ko/en)·검증, 시트는 2026-11-11부터 동기화하지 않음: [공통 기준](../SESSION_WORKFLOW.md#dentlink-lab-translation-work), [웹](dentlink-client-i18n.md), [Lab 앱](dentlink-lab-app-i18n.md).
- 완료 브랜치 정리 시 현재 진행 중 release 원본 보존: [브랜치 정리 이력과 기준](dentlink-branch-cleanup-20261016.md). 제품 Git 정리는 별도 승인과 live 근거가 필요합니다.

## 다른 기기에서 이어가기

- 현재 업무는 이 문서 최상단과 각 기능 정본의 최종 상태부터 읽는다. 아래 날짜별 기기 세팅·복원 목록은 당시 이력이며 삭제한 완료 작업의 로컬 브랜치/worktree를 자동 복원하지 않는다.

- **휴대폰 또는 다른 PC에서 같은 Mac에 원격 접속:** 기존 세션·프로젝트·코드 환경을 그대로 사용합니다. [Phone Remote Continuity](../SESSION_WORKFLOW.md#phone-remote-continuity)를 따르며 다른 PC로 실행 환경을 옮기는 경우와 혼동하지 않습니다.
- **2026-11-04 연결 완료:** 현재 Mac의 설정 → 연결 → 이 Mac 제어 → 추가 → 컴퓨터 화면에서 임시 PIN을 확인해 전달했고, 사용자가 다른 PC 연결 완료를 확인했습니다. 실행 호스트는 기존 Mac으로 유지하며 PIN·QR 값은 저장하지 않습니다. 제품 변경이나 작업 재개 없이 메인세션은 보관하지 않고 대기합니다.
- **다른 PC로 실행 환경 변경:** 개인 컨텍스트 clone/pull → [BOOTSTRAP](../BOOTSTRAP.md#read-order) → 이 색인에서 해당 정본을 읽고 목적·결정·남은 일·재개 조건을 복구합니다.
- 기존 대화 전체·앱의 프로젝트 등록·인증·env·의존성·서버·임시 증거는 개인 컨텍스트 pull만으로 복원되지 않습니다. 절대 경로는 당시 기기 기록이며 실제 대상 경로를 확인합니다.
- 문서 복구만으로 구현·QA·서버 실행·배포·보류 해제가 승인되지 않습니다. 실제 재개 시 제품 Git과 작업 소유권을 다시 확인합니다.
- 여러 세션이 개인 컨텍스트 checkout을 공유하면 수정 파일을 나누고 stage/commit/push는 조율합니다. 다른 세션 변경을 임의로 포함하지 않습니다.
- **집 Mac(보조) 작업환경 맞춤 — 2026-11-11, Claude Code:** 사용자 목적은 특정 업무 재개 전에 사무실 Mac과 작업환경을 최대한 같게 만드는 것이다. 실행 호스트는 계속 사무실 Mac이며 업무 상태·세션·worktree는 옮기지 않았다. 경로는 `/Users/parkjongsun/repository/`(소문자). 
  - 저장소: `dentlink-client` master를 `bafb0b1b6`(Release/v1.92.0)로 fast-forward, `pnpm install --frozen-lockfile`·`pnpm build:packages` 성공. `dentlink-app`·`dentlink-lab-app`·`dentlink-studio`는 새로 clone(main), 앱은 `yarn install`·`bundle install`·`pod install`, studio는 `pnpm install`·`pnpm access:setup`(project 모드) 완료. 네 저장소 모두 clean.
  - 도구: Cursor·Chrome·Android Studio·Reactotron 설치 확인, Xcode 26.6 + iOS 26.5 iPhone 17 Pro 시뮬레이터, AVD `Dentlink_API_36`(API 36, arm64) 생성. 자동화 브라우저는 Playwright Chromium 캐시가 있으며 Chrome for Testing 앱은 없다. 상세 설치 함정은 [앱 로컬 개발 플레이북](dentlink-app-local-development.md#집-mac보조-준비--2026-11-11).
  - **웹 env(사용자 지시로 Git에서 채움):** pull 전 구형 추적 env9개를 값 열람 없이 `~/.local/share/dentlink-closeout/20261111-web-env-before-pull/`(0700)에 백업. 사용자가 "example에 필요한 키, 값은 Git에 있다"며 채우도록 지시해 서비스 `.env.development`3개를 최신 `.env.example` 구조로 다시 만들고 값은 Git에서 제거되기 직전본(`2fb2fdc50^`)을 썼다. 이 값은 GitHub `*-dev` 환경 Variables와 전부 일치(차이0)했다. 빈 값으로 둔 키: STG/PRD에만 있는 Amplitude 도메인·Ohio prefix·ChannelTalk, 이후 커밋에서 의도적으로 비운 GA4 마케팅·Meta Pixel·N8N 로그 URL, 빌드 옵션(`NEXT_DIST_DIR`·`ANALYZE`·`NEXT_DISABLE_PWA`), Git 어디에도 없는 개인/외부 토큰(Jira·OpenAI·Gemini·Notion·N8N 등), 시트 인증 키. Clinic 구형 E2E 키는 사무실처럼 빼고 `e2e/.env.development`·`.env.staging`을 e2e example 기준으로 생성(49키 중 46키, 나머지3은 GitHub 시크릿 전용 또는 코드 기본값). `lab/.env.local`은 현재 README상 테스트 시트용 선택 값이라 만들지 않았다. Clinic3000·Lab3005·Admin3002가 `.env.development`를 읽고 `/auth/signin` 200을 확인한 뒤 종료했다.
  - **앱 env 정정:** Office·Lab `env/.env.{development,staging,production}`은 Git 추적 파일이라 clone으로 이미 있다(처음 "없음"으로 적은 것은 숨김 파일을 빼고 본 확인 실수). 루트 `.env`는 2025-09 Datadog 작업에서 팀이 삭제했고 `@env` import가 0건이라 필요 없다.
  - **작업 공간(사무실 기록의 현재 상태로 복원):** 기록 SHA를 원격과 대조한 뒤 만들었고 모두 clean이다. 미커밋 변경(Office 기본 checkout `notificationSettings.ts`, 웹 알림센터 worktree `useNotificationCopy.ts`)은 Git에 없어 재현하지 못했다.
    - 웹 기본 checkout `feat/DL-17141-delay-cleanup@a4f70d33c`; worktree `dentlink-client-notification-center`(feature/DL-17058@bad9e697c), `~/.codex/worktrees/order-status-web/dentlink-client`(feat/DL-17309), `dentlink-client-dlds`(detached c597f1fb3), `dentlink-client-dl-17101`, `dentlink-client-dl-17101-develop`, `dentlink-client-dl-14899`. 보존 브랜치 DL-16387·DL-16387-stage-20261103·DL-17125·e2e-deploy-status·DL-17141·DL-17141-delay-label(기록 3d3344fef, 원격은 이후 0b01b1427로 진행)·DL-17101-print-settings-develop. 각 worktree에 env5개 상속, 의존성·패키지 빌드 완료. recovery ref는 만들지 않았다.
    - Office 기본 checkout `feature/DL-17059@b50a8d5`; worktree `~/.codex/worktrees/order-status-office`(feat/DL-17303), `office-delayed-label`(feat/DL-17248-delay-cleanup). 보존 feat/DL-17248, feat/v2.2.4-codepush-tag. 이름이 기록되지 않은 옛 feature4개는 제외.
    - Lab 기본 checkout `feature/DL-17060@0a8245d`; worktree `order-status-lab`(feat/DL-17310), `lab-delayed-api`(release/v1.0.5@907832d, 원격은 이후 a3f5a0636). 보존 feat/v1.0.5-codepush-tag, QA/DL-16917·16881·16907, feat/DL-17262.
    - studio `feat/DL-17046-gallery-examples@c804254bd`, 보존 feat/dlds-gallery(로컬 39069b9).
  - **웹 정리(같은 날 사용자 지시):** 진행 중인 작업은 통합알림센터뿐임을 확인한 뒤, studio·개인 컨텍스트 저장소는 그대로 두고 웹에서 완료된 작업만 정리했다. 위 복원 목록 중 worktree 5개(order-status-web, dlds, dl-17101, dl-17101-develop, dl-14899)를 변경 0 확인 후 제거하고, 기본 checkout을 최신 `master@bafb0b1b6`로 옮겨 재설치했다(env5개 유지). 완료 로컬 브랜치 10개(DL-17141 계열3, DL-17309, DL-17101 계열3, DL-14899, DL-17125, e2e-deploy-status)는 각각 원격에 포함됨을 확인한 뒤 로컬만 삭제했다(원격 무변경). 웹에 남은 것: 기본 checkout `master`, 알림센터 worktree `dentlink-client-notification-center`(feature/DL-17058), LBX 보류 원본 `feature/DL-16387`·`feature/DL-16387-stage-20261103`. 이 정리는 집 Mac 한정이며 사무실 Mac은 바꾸지 않았다. 이어 앱도 정리했다: `~/.codex/worktrees`의 완료 worktree4개(order-status-office, office-delayed-label, order-status-lab, lab-delayed-api)를 변경0 확인 후 제거, 완료 로컬 브랜치(Office feat/DL-17303·DL-17248·DL-17248-delay-cleanup, Lab feat/DL-17310·release/v1.0.5·feat/DL-17262·QA/DL-16917·16881·16907)를 원격 포함 확인 후 삭제. 집 Mac 앱에 남은 것은 각 `main`과 알림센터 브랜치뿐이다.
  - **GitHub 실조회(2026-11-11, 사용자 요청):** 위 11/09 기록의 "PR345·PR41 사용자 머지 대기"는 지난 상태다. [Office PR345](https://github.com/Innvoaid/dentlink-app/pull/345)는 2026-11-10 15:35 KST, [Lab PR41](https://github.com/Innvoaid/dentlink-lab-app/pull/41)은 15:34 KST에 `main`으로 스쿼시 머지됐다. 그래서 두 태그 보완 로컬 브랜치도 원격 동일 SHA 확인 후 삭제했다. 통합알림센터 PR 현황: 웹 [PR4862](https://github.com/Innvoaid/dentlink-client/pull/4862) `feature/DL-17058 → release/v1.94.0` OPEN(일반 PR), 같은 브랜치의 develop PR4863·4864·4865는 11/10 머지 완료, Office [PR346](https://github.com/Innvoaid/dentlink-app/pull/346)·Lab [PR42](https://github.com/Innvoaid/dentlink-lab-app/pull/42)는 `→ main` Draft OPEN이다. 세 브랜치의 원격 최신 커밋은 모두 11/10 19:06 KST "알림 설정을 서버 응답 순서대로 모두 표시"(웹 bad9e697c, Office b50a8d5, Lab 0a8245d)다. LBX 브랜치에는 열린 PR이 없고 마지막은 11/03 stage 병합이다(운영 보류 유지).
  - **도구 추가:** Colima/Docker 격리 프로필 `dentlink-env-check`(6CPU·8GiB·60GiB, `/private/tmp/dentlink-env-check` 마운트, 격리 DOCKER_CONFIG에 컨텍스트 등록, hello-world 확인 후 Stopped, 기본 컨텍스트 불변), Chrome for Testing 157(`~/.local/share/chrome-for-testing`). Office·Lab Android Development Debug APK를 빌드해 `Dentlink_API_36`에 설치했다. 16GB Mac에서는 빌드 후 남은 Gradle/Kotlin 데몬과 Spotlight 색인 때문에 에뮬레이터가 멈출 수 있어 `./gradlew --stop` 후 재부팅했다. iOS 시뮬레이터용 개발 앱 빌드는 플레이북의 arm64 제외·MLImage 경계 때문에 시도하지 않았다.

## 과거 조율 이력

[2026-10-27 정리 전 전체 이력](archive/dentlink-fe-history-through-2026-10-27.md)에 이전 세션 배정, 브랜치·폴더·env 정리, 피드백/E2E·release 전환, 웹/앱 초기 인계와 상세 PR 기록을 보존했습니다.
보관본의 '현재·대기·다음 시작점'은 당시 상태이며 위 최신 색인이나 담당 정본을 대체하지 않습니다. 정확한 과거 경위가 필요할 때만 읽습니다.
