# Dentlink Office App — 현재 체크포인트와 작업 기준

> **11/23 당시 로컬:** 기본 checkout의 `main@8d620786`만 남아 있고 원격과 일치·clean입니다. 이번 릴리즈 작업 branch/worktree와 로컬 release는 정리했습니다. [메인 정리](dentlink-fe.md) · [11/16 과거 정리 이력](dentlink-local-cleanup-20261116.md).

> **팀 PR 규칙(2026-11-10, 다니엘 요청):** PR 제목은 `[DL-xxxxx] 제목`, 티켓 없는 release 수정은 `[QA] 제목`; 스쿼시 머지는 PR 제목으로; release 대상 네이티브 PR은 머지 전 PR 브랜치 `yarn install` 재설치→Android 빌드→실기기 확인. 정본 [DEVELOPMENT_STYLE.md](../DEVELOPMENT_STYLE.md).

이 문서는 **치과 앱 `Innvoaid/dentlink-app`**의 개인 체크포인트다.
기공소 앱은 [별도 정본](dentlink-lab-app.md)을 따른다. 아래 날짜별 관찰은 당시 이력이다.
재개 전 정확한 저장소·branch·HEAD·worktree와 최신 사용자 지시를 확인한다.

## 현재 상태와 재개점

**2026-12-24 치과앱 미사용 원격 브랜치 정리**

- [Daniel의 요청](https://innovaidhq.slack.com/archives/C09613TBE5A/p1797916357243339)에 따라 종선님 브랜치 중 PR 최종 커밋이 일치하고 릴리스에 들어간 5개를 삭제했다. `feat/DL-17535@a1d1f3f9` #385, `feat/DL-17674@68c3666f` #374, `feat/DL-18045@299d9ef1` #395, `feat/DL-18052@6b759d27` #397, `feat/feedback-comment-placeholder@49c1cbb2` #377. #377은 릴리스 병합본 `f70e0fb4`와 main의 `a29d84bc` 패치가 같다. 모두 `v2.2.7.92`에 반영됐다.
- 최초 5개 삭제 후 사용자가 별도로 지정한 `feat/DL-17535-hold-edit@a6916856`도 추가 삭제했다. 미병합 종료한 [#389](https://github.com/Innvoaid/dentlink-app/pull/389)와 최종 커밋이 같고, 삭제 후 원격 브랜치 부재와 PR 참조 유지를 확인했다. 치과앱 6개와 [기공소앱 7개](dentlink-lab-app.md)로 총 13개다. 공용·릴리스·타인 브랜치와 로컬 작업본은 그대로다.

**2026-12-21 RevoPush 개발·스테이징 정리 완료**

- 승인된 10개 중 치과 8개를 개별 삭제했다. 개발은 양 OS v163 삭제, v164와 기반 v159 보존. 스테이징은 Android v366·365·364, iOS v367·366·365 삭제. Android v368과 기반 v367, iOS v369와 기반 v368을 보존했다. 스테이징은 2.2.7용만 남았고 최신 등록본은 비활성, 기반 버전은 활성인 상태를 유지했다. [기공소 2개](dentlink-lab-app.md)와 합쳐 8개 환경 16개 보존본의 해시·대상·배포 설정 일치, 추가 삭제 후보 없음. 상용 변경 없음.
- 사용자가 로그인한 뒤 삭제했다. [스킬](../skills/revopush-cleanup/SKILL.md)의 Owner 대조, 다른 계정 거부, 삭제 전후 대조를 검증했다. 이후 사용자 요청으로 내장 브라우저에서 RevoPush만 로그아웃해 Applications 접근이 차단되는 것을 확인했다. 기존 Google 세션에서 CLI Owner를 선택해 비밀번호·추가 인증 없이 재로그인했다. 인증 직후 404에서 Back Home으로 이동해 Profile의 동일 계정과 앱 4개를 확인했다. Google 세션 만료나 비밀번호 자동 완성은 검증하지 않았다.

**2026-12-03 치과 앱 태그·RevoPush 조사** · 채팅 `01a23a89-9d0f-7380-be6a-5f8857fb0379`, 작업 위치 `~/Repository`.

- 12/3 사용자 지시로 치과·기공소 앱의 종선님 원격 작업 브랜치를 정리했다. 치과 앱 24개(최초 feat 16개와 추가 8개), 기공소 앱 10개 삭제 후 원격에서 확인했다. 열려 있는 PR, 작업 중인 브랜치, 공용·릴리스 및 동료 브랜치는 보존했다. 종선님 작업 브랜치는 치과 `feat/DL-17535`(작업 폴더), `feat/DL-17674`(열린 PR #374) 두 개이고 기공소는 0개다. #370 되돌림은 `release/v2.2.7`에 병합된 것을 확인했다.
- 사용자가 치과 앱 RevoPush 정리를 직접 마친 뒤 브랜치와 RevoPush 두 건을 완료로 정리했다. 최종 서버 조회에서 개발은 양 OS 모두 v163과 기반 v159, 스테이징은 Android v365와 기반 v364, iOS v366과 기반 v365가 남았다. 최신 배포의 `basePackage.label`에서 이 관계를 확인했다. 상용은 양 OS 모두 v82·v89·v90이 남았다.
- 12/3 사용자 요청으로 11/30 배포 커밋 `1a5e6b46`에 상용 CodePush v90과 일치하는 annotated tag `v2.2.6.90`을 생성했다. [기존 GitHub Release](https://github.com/Innvoaid/dentlink-app/releases/tag/v2.2.6.90)의 ID `463158539`를 유지하며 연결 태그·제목·Full Changelog 링크를 정정했다. 새 태그와 Release의 연결을 확인한 뒤 기존 `v2.2.6.1`을 삭제했고, 원격에서 새 태그의 배포 커밋과 기존 태그 삭제를 검증했다. 앱 재배포 없이 세 요청을 마감했다.

아래는 정리 전 조사 기록이다.

- 실행 경로 확인(12/3). GitHub 쓰기 권한과 RevoPush 치과 iOS·Android 두 앱의 현재 CLI 계정 Owner 권한을 확인했다. [팀 가이드](https://app.notion.com/p/23ace072e82f80a88079fd00af3f1548)에 따르면 버전별 삭제는 Owner 웹 화면에서 한다. 웹 로그인 상태는 미검증이다. 대상 확정·승인 후 Git 정리와 RevoPush 웹 처리를 위임할 수 있고 Slack 게시와 필요한 본인 인증은 종선님이 한다.
- 11/30 PR #372 병합 커밋 `1a5e6b46`의 GitHub Release는 `v2.2.6.1`, 치과 앱 iOS·Android Production은 2.2.6용 `v90` 활성이다. [실행 로그](https://github.com/Innvoaid/dentlink-app/actions/runs/46392722153)에서 2.2.6의 기존 Git 후속 번호를 0으로 취급해 `.1`을 생성했다. [태그 수정 PR #345](https://github.com/Innvoaid/dentlink-app/pull/345)는 이미 main에 병합됐고 이 로직은 RevoPush 라벨을 조회하지 않는다. Daniel에게 이번 수동 정정명이 `v2.2.6.90`인지, 별도로 지칭한 Actions 수정이 있는지 확인한다.
- [Daniel의 요청과 답글](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1796278152397349)에서 release 브랜치 보존, 완료·병합된 원격 feat 브랜치 정리, 치과 앱만 Development·Staging·Production 구버전 정리를 요청했다. Joy는 본인 브랜치 정리 완료, Frankie는 RevoPush 이전 정리를 보고했다. Frankie의 [PR #371](https://github.com/Innvoaid/dentlink-app/pull/371)은 병합됐고 원격 `feat/DL-17688` HEAD가 PR 최종 커밋과 같아 정리 후보다.
- RevoPush 조회 시 OS별로 Development 5개, Staging 7개, Production 5개다. Production 라벨은 양 OS 모두 v82·v87·v88·v89·v90이며 최신 포함 3개는 v88~v90이다. v88은 비활성이고 v87은 2.2.4용 마지막 활성 배포다. 실행 전 Daniel에게 개발·스테이징 보존 수와 2.2.4용 v87 보존 필요 여부를 확인한다. 조사만 완료했고 제품·배포 이력은 변경하지 않았다.

| 항목 | 마지막으로 확인·기록한 상태 | 다음 시작점 |
| --- | --- | --- |
| Production 2.2.6 / CodePush v90 | 11/30 iOS·Android 모두 활성·필수·100%. 스테이징 iOS v366·Android v365와 동일한 릴리즈 소스 `7dcfcaf1` | [PR #372](https://github.com/Innvoaid/dentlink-app/pull/372) main 병합, Git 태그 v2.2.6.1 확인. 실기기 전체 적용이나 운영 무크래시는 미확인. |
| Staging·Development 2.2.6 (11/30) | #369와 #371 병합. 스테이징 iOS v366·Android v365, 개발 양 OS v163. | [릴리즈 기록](dentlink-fe.md) |
| Production 2.2.5 / CodePush v89 | 11/23 iOS·Android v89 게시·활성·100% 완료 기록. PR361 main 병합. 사용자는 iOS 재설치 후 적용 확인 | 이번 릴리즈 마감·세션 보관. [알림센터 정본](dentlink-unified-notification-center.md). 기존 설치 미적용 원인은 미확정이며 재발/새 요청 시에만 조사 |
| LinkTalk 운영 iOS SIGSEGV | 10/27 확보 가능한 범위 조사 마감. dSYM 누락으로 정확 원인 미확정 | 일치하는 archive/dSYM 또는 새 재현 증거와 별도 재개 요청이 있을 때 [조사 정본](dentlink-app-linktalk-sigsegv-investigation.md)부터 확인 |
| DL-17038 디자인 컨펌 Render Error | 수정 전 재현, PR338 수정 포함 main의 제한된 실화면 확인 완료. 테스트용 branch·실행 환경 정리 완료 | 새 결함/요청 없으면 대기. 아래 검증 범위를 전체 앱 QA로 확대하지 않음 |
| 권한관리 및 후속 QA | 10/25 Office PR329/331/332/333의 운영 Git 반영 확인. 10/26 전용 worktree 제거 | 새 요청 시 [권한관리 정본](dentlink-permission-management.md)과 기본 checkout 확인 |
| 피드백 DL-15828 / DL-16061 | PR286의 9/11 develop squash 병합·동일 tree 확인은 완료된 이력 | [피드백 정본](dentlink-client-order-feedback.md) 및 아래 이력. 과거 PR286 리뷰·BE 대기 문구를 현재 미완료로 재사용하지 않음 |

> 이하 날짜별 내용은 진행 이력입니다. 예전 PR345 머지 대기·작업 경로·배포 라벨을 현재 상태로 사용하지 않습니다.

## 11/30 치과앱 2.2.6 상용 CodePush 및 릴리즈 PR

- [PR #372](https://github.com/Innvoaid/dentlink-app/pull/372) 헤드 `7dcfcaf168530020c3c32612f27905dd136193cf`에서 상용 환경으로 플랫폼별 번들을 생성했다. 이전 main 대비 두 커밋·JS/TS와 테스트 10파일, 네이티브 변경 없음. 소스맵에서 양 OS 모두 변경된 앱 소스 6개가 릴리즈와 일치했다. 비활성 업로드 후 특정 v90 라벨을 활성화했고, Revopush 서버에서 필수·100% 및 해시를 다시 확인했다.
- Production 해시: iOS `3f5b9c3b6dbee469050c11c8024f80423adc635ff54974ae6ed13afb5ccc7f44`, Android `00e3921de3ef3853a8ccfa77b6230fe0e6188eba56ce73334a7112971ed25147`. 후속으로 사용자가 18:40 KST에 PR #372를 병합했다. main의 병합 커밋과 Git 태그 v2.2.6.1의 대상은 모두 `1a5e6b46`이다.
- #372 CodeRabbit 3건에 기존 결정과 코드 근거를 각각 답변하고 Resolve했다. 병합 전 GitHub에서 답글 3개, 미해결 0건과 기존 HEAD 유지를 확인했다. [날짜 선택](https://github.com/Innvoaid/dentlink-app/pull/372#discussion_r4737273339) · [재시도](https://github.com/Innvoaid/dentlink-app/pull/372#discussion_r4737274050) · [피드백 권한](https://github.com/Innvoaid/dentlink-app/pull/372#discussion_r4737274742). 납기 시트 완료와 재조회가 겹치면 선택을 저장하지 않는 조건이 있다. 포커스 복귀만으로 발생하거나 운영에서 재현된 것은 확인되지 않았다. 납기 조회 실패의 화면 내 Retry는 [#368](https://github.com/Innvoaid/dentlink-app/pull/368)에서 보류한 항목이다. 피드백 저장의 담당자 불일치는 BE release/261130에서 403/2005를 반환하고 앱은 로그인을 유지한다. 비대상 주문은 400/4901이다. 알려진 업무 거절 경로에서 로그아웃 회귀 근거는 없다. [BE 권한 검사](https://github.com/Innvoaid/dentlink-backend/blob/33de7dc96869632b2fe731725598fc2dfb74bc4d/src/main/java/com/innovaid/dentlink/order/domain/feedback/ReviewableOrder.java#L45)

## iOS 푸시 탭 직후 상단 배너 재표시 관찰 — 2026-11-10

> **현재 상태(2026-11-10 19:00 KST):** 원인 조사·JS 수정 완료, **사용자 iOS 실기기(CodePush v142/v40) 확인 완료 — 해결.** iOS 알림 탭을 Notifee가 최상위 delegate로 먼저 받아, Firebase 탭 경로만 처리한 1차 수정(v141/v39)이 효과가 없었다. 2차로 Notifee PRESS·`notifee.getInitialNotification` 경로에서도 `remote.messageId`를 기록해 같은 푸시의 재표시를 막았다(`feature/DL-17059@d4de608`, Development 2.2.4 v142). Draft PR 본문·상태 불변. Android는 이 경로가 아니라 미확인이며 수정 대상이 아니다. 상세는 [통합알림센터 정본](dentlink-unified-notification-center.md) 상단.

- 사용자 확인 범위: **iOS 치과 앱과 기공소 앱 모두** 홈 화면에서 기존 푸시를 누르면 앱이 열리고 상단에 배너가 한 번 더 나타난 뒤 랜딩 URL의 목적지로 정상 이동했다. **Android는 두 앱 모두 미확인**이다. 배너가 동일 푸시인지, 앱 버전·환경 및 재현 조건은 미확인이다.
- 당시 Office main `fd77549` 코드에서 알림 탭은 딥링크 이동으로, 포그라운드 푸시 수신은 Notifee의 로컬 배너 표시로 이어지는 별도 경로였다. 이미 받은 푸시를 눌렀다는 이유로 같은 알림을 새 배너로 표시하는 것은 iOS 기본 동작이 아니다. [Apple 알림 이벤트 문서](https://developer.apple.com/documentation/usernotifications/unusernotificationcenterdelegate)
- 재개 요청 시 앱 버전·환경과 당시 푸시를 먼저 확인한다. 백그라운드와 완전 종료 상태에서 단일 푸시를 눌러 재현하고, 알림 ID·수신 시각을 기준으로 탭 콜백, FCM `onMessage`, Notifee `displayNotification`을 대조해 같은 메시지 재표시와 별도 푸시 수신을 구분한다. 현재는 기록만 했으며 원인 조사와 수정은 대기한다.

## Production 2.2.4.87 전달·main PR — 2026-11-09

- 사용자가 Staging 확인 완료 후 상용 CodePush와 main 대상 PR 생성을 승인했다. 범위를 질문해 **치과 앱만 배포, 기공소 앱은 다른 담당자가 배포**한다고 확인했다. PR 병합·Git 태그 변경·스토어 출시는 승인 범위에 포함하지 않는다.
- 배포 소스는 `release/v2.2.4@caa7ed685743665f596e175afbadbf98d5e47bd9`다. 사용자 확인 Staging iOSv345/Androidv344와 동일 소스이며 PR340/342/343의 지연 라벨·주 상태 표시 변경을 포함한다. package/Android/Xcode 버전은 모두2.2.4로 일치하고 `yarn validate:versions`가 통과했다. 이전 상용 main 대비 native/lock/entry/config 변경은 없다.
- **상용 배포 완료:** Office iOS·Android 모두 Production **v87**, target **2.2.4**, **enabled·mandatory·rollout100%**를 활성화 후 각각 재조회했다(18:29:56~57 KST). 이는 전체 대상 배포 설정이며 모든 기기의 설치 완료나 앱스토어 새 버전 출시를 뜻하지 않는다.
- 패키지 해시: iOS `4c5c301de3e2212250f94c2806ec3f4c283ce1c33f5dfe6396deea754b460bad`, Android `1a3059e7710e3c320c66ef952b7f8c0025e25fcf61d65565074a1976e88e7d2a`. 제품·OS별 임시 경로를 격리하고 Production 환경으로 새 번들 생성 → disabled 업로드 → 소스 검증 → 활성화 순서로 처리했다. 양쪽 source map의 App.tsx/OrderProgressStatus/OrderStatusBadge가 배포 SHA 파일과 일치했다.
- 첫 활성화 patch는 실패했고 iOS 신규v87이 여전히 disabled임을 확인했다. 이후 특정v87의 disabled만 false로 바꾸는 patch가 양OS에서 성공했고 기존 mandatory/rollout100이 유지됐다. 추가 업로드나 라벨 증가 없이 완료했으며 최초 실패 원인은 확정하지 않는다.
- **검증 범위:** 기존 양OS 홈·Orders 최종 코드 검증과 사용자가 이번 배포 전에 확인한 Staging QA를 재사용했다. 상태 blob `66ab1b92b22059db00d8f34cd258bd55c571828e`, 배지 blob `3b812a65c517ff3b6e463fa8477e35dafe09898b`가 검증 코드와 일치한다. 확인 범위에서 새 크래시/회귀 문제는 발견하지 못했으나 운영 전 기기 무결함을 보장하지 않는다. 배포 후 기기 수신·오류 지표를 자동 추적하지 않았다. 사용자가 이미 확인한 화면을 다시 필수 QA로 요구하지 않는다.
- **[PR344](https://github.com/Innvoaid/dentlink-app/pull/344)** 생성 후 실제 base `main`, head `release/v2.2.4@caa7ed6`, OPEN·일반 PR·미병합·mergeable을 확인했다. 기존 main `7f586790e0bbd7b288458e29f00654d38ba68da2`와의 예상 병합 tree는 release tree `421fab8080748f1baca8d7f06d984fa41a3db445`와 같다. 현재 main 대비 실제 화면 코드 차이는 상태/배지2파일이며 commit 이력의 ISV는 현재 main과 화면 코드 차이가 없다.
- **배포 직후 남았던 사항:** 기본 태그 부재 때문에 PR344 병합 시 v2.2.4.87 대신 v2.2.4가 만들어지는 조건을 발견했다. 이후 사용자 승인으로 자동화 수정 PR345까지 준비했으나, 작업 중 PR344가 먼저 병합됐다. 현재 병합·태그 상태와 다음 행동은 아래 후속 기록을 따른다. 상용 CodePush 활성화 완료 여부와 Git 후속을 구분한다.
- Jira Office DL-17248·DL-17303은 이미 `app office-v2.2.4.87`(15333)에 포함돼 있어 유지했다. 다른 제품의 누락4건 수정은 [FE 조율 기록](dentlink-fe.md)을 따른다. Jira 상태·댓글·버전 released 표시는 변경하지 않았다.
- 배포에 재사용한 `/Users/parkjongsun/.codex/worktrees/order-status-office/dentlink-app`은 detached 배포 SHA에서 원래 `feat/DL-17303@5d3daf702d49417767856fff23803ab8b57455ce`로 복귀했고 clean·upstream 동일을 확인했다. 기본 checkout과 다른 세션의 작업, 기존 branch/worktree는 보존했다. 제품 코드/환경 값 변경·새 제품 커밋·Slack 전송은 없다.
- 로컬 실행 증거: `/var/folders/42/51l4h0fx28d2_q1448z695dw0000gn/T/dentlink-office-production-20261109-_prz2h64/report.json` 및 각OS release/activate 로그·source map. 임시 파일은 다른 디바이스에 복구되는 정본이 아니며, 핵심 배포 사실은 이 기록에 보존한다.

## 자동 Git 태그 후속 수정 PR345 — 2026-11-09

- **사용자 최종 지시:** 두 앱의 수정 PR은 나중에 직접 머지할 예정이므로 정리·기록 후 대기한다. 이 마감에서 PR 상태나 배포를 다시 조회하지 않았다. 새 지시 전 리뷰 처리·병합·태그 복구·재배포·자동 감시를 하지 않는다. 태그 하나의 누락은 이미 배포된 앱의 동작에 영향을 주지 않는 이력상의 문제이며 긴급 필수 후속으로 다루지 않는다.
- 사용자는 자동 태그 설정의 코드 수정·검증·커밋·푸시·PR까지만 승인했고 직접 머지하겠다고 했다. 최신 origin/main `7f586790`에서 `feat/v2.2.4-codepush-tag`를 만들고 **57b8eabb713ec019f49fc7614a960b35302ef29f**를 푸시했다. 변경은 `.github/workflows/tag-production-codepush.yml` 한 파일이다.
- 유효한 숫자 suffix를 기본 태그 검사 전에 계산한다. suffix가 있으면 최대+1, 없고 base가 있으면 .1, 둘 다 없으면 base를 생성한다. suffix .0과 없음도 구분한다. trigger·checkout·태그 push·GitHub Release 생성·배포 라벨 조건은 변경하지 않았다. Revopush 실제 라벨을 조회해 동기화하는 기능은 아니다.
- **검증:** 실제 YAML의 next_tag shell을 추출해 임시 Git 저장소에서8조건 통과. 기본 태그 없음+.86에서 수정 전 v2.2.4를 재현했고 수정 후 v2.2.4.87 확인. 태그 없음/base만/base+.86/.0/숫자 정렬/다른 버전 및 부적합 suffix 제외도 확인했다. YAML 파싱·Bash 문법·Prettier·diff check 통과, 독립 diff 검토에서 새 결함 없음. 앱 runtime 변경이 없어 앱 재실행은 하지 않았다. 임시 증거 `/var/folders/42/51l4h0fx28d2_q1448z695dw0000gn/T/dentlink-office-tag-check-Tt4dH9/results.json`.
- **[PR345](https://github.com/Innvoaid/dentlink-app/pull/345)** 생성 후 실제 base main, head feat/v2.2.4-codepush-tag@57b8eab, 일반 PR·OPEN·미병합, 변경1파일, 라벨없음을 확인했다. 이번 feat/ branch는 태그 job 대상이 아니고 Deploy:CodePush 라벨도 없어 수정 PR 자체가 태그나 재배포를 시작하지 않는다.
- **동시 변경 확인:** 최종 PR 메타데이터 확인 중 PR344가 **18:45:30 KST**에 main으로 병합된 사실을 확인했다. merge SHA **fd775498f20e38a642b317f9d7713f66c005423a**, 원격 main도 동일하다. 원격 기본 태그 **v2.2.4**가 이 커밋을 가리키며, 확인 시점 **v2.2.4.87은 없다**. 사용자가 직접 머지하겠다고 했고 이 세션은 merge 명령을 실행하지 않았다.
- 처음 계획했던 PR345→PR344 순서는 현재 적용할 수 없어 PR345 본문을 실제 상황으로 갱신했다. **PR345를 머지해도 이번 v2.2.4.87 태그는 소급 생성되지 않는다.** 현재 CodePush와 Git 릴리즈 기록을 맞추려면 배포 코드의 PR344 병합 커밋에 별도 태그 정리가 필요하다. PR까지만 승인된 범위이므로 태그 추가/삭제·GitHub Release 변경·workflow 재실행·CodePush 재배포는 하지 않았다. PR345 검토/머지는 사용자에게 남긴다.
- 기존 order-status-office worktree는 원래 feat/DL-17303@5d3daf7로 복귀·clean·upstream 동일 확인. 신규 branch는 원격과 로컬에 보존했다. 기본 checkout/다른 작업·Lab·Jira는 변경하지 않았다. PR 전달 후 자동 리뷰·Actions·배포 결과 폴링 없이 마감한다.

## 저장소·업무 경계

- 저장소: [Innvoaid/dentlink-app](https://github.com/Innvoaid/dentlink-app)
- 기본 checkout: `/Users/parkjongsun/Repository/dentlink-app`, 기본 branch `main`.
- **10/29 사용자 변경:** 일반 feature는 최신 `origin/main`에서 시작하고 해당 release를 PR 대상으로 한다. release는 main으로 병합하며 develop은 운용하지 않는다. 실제 준비 시
  [앱 배포 정책](../SESSION_WORKFLOW.md#dentlink-app-release-and-delivery-policy)과
  [앱 온보딩](dentlink-app-onboarding.md)의 현재 지침을 먼저 읽는다.
  앱 개발자의 10/12 전달 흐름 중 다른 부분은 과거 참고이며, 현재 전략이나 배포 승인으로 재사용하지 않는다.
- Office/Lab은 9/30 저장소 분리 이후 별도 제품이다. 이 저장소의 `APP_SERVICE_TYPE=OFFICE`,
  `/office/patients/consolidate` 확인은 10/06 기록이다. 과거 공용 Lab 빌드·경로를 현재
  기공소 앱 작업 위치로 사용하지 않는다.
- 신규 작업의 세션·worktree 선택은 [공통 접수 규칙](../SESSION_WORKFLOW.md#new-work-intake-and-session-routing)을
  따른다. 완료한 `feature/DL-16061`을 신규 작업에 재사용하거나 옛 전용 worktree를
  그대로 복원하지 않는다. 제품 commit/push/PR/배포 권한도 현재 요청 범위에서 확인한다.
- 통합알림센터는 [별도 기능 정본](dentlink-unified-notification-center.md)이 담당한다.
  관련 요청일 때 최신 계약·공통 파일 소유권을 확인하며, 옛 피드백 세션의 지시를
  통합알림센터 구현 승인으로 취급하지 않는다.

## 운영 iOS LinkTalk SIGSEGV 조사 — 2026-10-27

- [Slack 알림](https://innovaidhq.slack.com/archives/C0CC6EDL78T/p1793086505051709)의 실제 이벤트는
  Office iOS Production 2.2.4(1)·CodePush v86·iOS27.0.1에서 15:26:12 KST 발생한
  LinkTalk 화면 전환 크래시다. 조사 시점 동일 issue는 사용자1명·세션1개·1건이다.
  메시지 전송/조회는200이며 main thread의 화면 그리기 경로에서 SIGSEGV가 발생했다.
- **정확 원인은 미확정이다.** Datadog UI가 운영 앱 dSYM UUID
  `04104800-AA3D-383D-837F-765EA917D131` 누락을 명시하며 최상위 앱12프레임을 해석할 수 없다.
  오전 디자인 컨펌 JS Render Error 및 별도 v84 Hermes native crash와 동일 원인으로 판단하지 않는다.
- Git main의 PR338 수정 포함과 v86 기기 적용은 확인했지만 OTA bundle→exact SHA 매핑은
  미확인이다. 이 한 기기의 관찰을 양OS 전체 적용·기능 QA로 확대하지 않는다.
- 사용자는 dSYM 위치를 모르며 확보 가능한 범위까지만 조사를 요청했다. 제품 수정·PR·댓글·배포·
  시뮬레이터 재실행 없이 마감했다. 상세 근거와 재개 조건은 [전용 조사 기록](dentlink-app-linktalk-sigsegv-investigation.md)을 따른다.

## DL-17038 디자인 컨펌 검증·마감 — 2026-10-27

- **수정 전 재현:** 사용자가 임시 `feature/DL-17038-crash-repro@6b0c6e3`에서 실행한
  `DesignConfirmationScreen`에 `Maximum update depth exceeded` Render Error가 나타났다.
  이 확인 자체는 네이티브 프로세스 강제 종료의 증거가 아니다.
- **유입 이력:** 권한관리 원본 `5c9e57e1dbaa1d81490291676a40edb723d38106`(10/15),
  PR329 squash `43f787909d29f4899a04fad04d3f452d98b53cad`(10/19).
  `useOrderConfirm`의 빈 승인값이 안정된 useState 참조에서 매 렌더 `?? {}`로 바뀌어,
  tracking memo → Zustand 동기화 effect → 재렌더가 로딩 중 반복됐다.
- **검증 공백:** 화면 테스트가 hook을 안정된 완료 데이터로, store setter를 mock으로
  대체해 실제 조합의 순환을 놓쳤다. hook 단독 검사에는 화면 effect가 없었다.
  당시 실제 Member 검증은 홈·결제 배너·주문 필터 중심이며 디자인 컨펌 실진입 완료 근거는
  찾지 못했다. 모든 사람이 전혀 테스트하지 않았다는 의미는 아니다.
- **동료 수정:** PR338 `40b879e`는 빈 객체를 `useRef`로 유지하고 실제 hook/store의
  로딩→데이터 도착→이탈 회귀 테스트를 추가했다. 검증한 main은 후속 ISV PR339까지 포함한
  `7f586790e0bbd7b288458e29f00654d38ba68da2`다. 수정 전 버전과 native/package/lock 변경은 없었다.

| 검증 | 확인한 결과 | 확인하지 않은 범위 |
| --- | --- | --- |
| 코드 검사 | DesignConfirmationScreen/useOrderConfirm 2 suites·36 tests PASS | 전체 프로젝트 테스트·모든 화면 QA |
| 실제 iOS 화면 | iPhone17 Pro/iOS26.5, Office Development2.2.4(151), main의 Metro, Member 계정. Planning Approval(동일 DesignConfirmationScreen) 진입·첨부·Approve/Reject 표시와 조회 성공 | 승인/반려 전송, 사용자 최초 재현의 정확한 주문/approval 일치, 다른 역할·Android·실기기·운영 OTA QA |
| 네이티브 실행 조건 | 설치된 호환 DEV 앱 + 현재 main의 Metro 사용 | 설치 바이너리 exact source SHA, 신규 네이티브 빌드 |

검증 명령은 `yarn test --config jest.config.js --runInBand --watch=false`에
`__tests__/features/designConfirm/screens/DesignConfirmationScreen.test.tsx`와
`__tests__/libs/useOrderConfirm.test.tsx`를 지정했다. package.json의 오래된 별도 Jest 설정은
사용하지 않았다. 로컬 화면·로그 `/tmp/dentlink-office-screen-check-20261027.png`,
`/tmp/dentlink-office-main-confirm-loaded.png`, `/tmp/dentlink-office-confirm-regression.log`는
임시 증거이며 다른 PC에 자동 복구되지 않는다.

### 최종 정리 상태

- 테스트용 `feature/DL-17038-crash-repro`의 정확한 SHA는
  `6b0c6e337871b2daf96d5afc88cee6a1e952db89`다. main 조상임을 확인해 로컬만 `git branch -d`로
  삭제했으며 고유 커밋 손실·원격 삭제는 없다. 제품 소스 수정·새 제품 커밋/푸시·PR·배포도 없다.
- 마지막 관찰의 기본 checkout은 main `7f58679`·origin/main과0/0·clean,
  기존 다른 feature4개와 worktree1개다. 이 값은 10/27 정리 시점의 기록이며 재개 시 다시 확인한다.
- iPhone17 Pro `5C0E7639-2345-4B3F-9979-56AFDDA1C708`는 Shutdown,
  Device Hub GUI·Office Metro·Reactotron 종료,8081/9090 listener없음을 확인했다.
  앱 데이터·설치 앱·의존성·env·공용 CoreSimulator/Watchman·다른 작업은 유지했다.
- 임시 inspector 도우미와 테스트 설정은 제거했다. 추가 필수 정리 없이 대기하며,
  아래 영향 목록을 확인하려고 실행 환경을 자동으로 다시 켜지 않는다.

## 앱 작업의 필수 실검증

[App Screen Runtime Verification Before Merge](../DEVELOPMENT_STYLE.md#app-screen-runtime-verification-before-merge)가 정본이다.
**영향 화면·진입 경로·권한·행동·기대 결과 특정 → 에이전트가 최종 코드를
시뮬레이터/에뮬레이터에서 검증 → 결과와 사용자 확인 목록 전달 → 사람의 최종 QA** 순서다.
공통 코드의 간접 영향도 포함하고 후속 코드 수정 후 해당 범위를 재검증한다.
자동 검사나 사용자 QA는 에이전트 검증을 대체하지 않으며 미검증은 최종 QA 인계·머지 준비를 막는다.

이번 권한관리의 영향 목록은 다음과 같다. **이 목록 전체를 실행 완료했다는 의미는 아니다.**
각 새 작업의 최종 diff·진입 경로에 맞춰 구체화한다.

| 영향 화면 | 권한·조건별 주요 확인 |
| --- | --- |
| 홈 | Action Required 진입, Admin/Billing Manager 결제 영역 허용과 다른 역할 제한 |
| 주문·환자 목록, 검색/필터 | Member 본인 담당 범위·의사 선택 제한, 다른 역할 기존 기능 |
| 주문 상세·WebView | 본인/타의사 주문 열람·수정, 접근 거절, 네이티브 화면 이동 |
| 신규 주문·Case·Draft 재개 | 담당자 고정, 본인/타의사/미지정 Draft, 첨부와 다음 단계 |
| ISV 주문 작성 | 담당자·환자 선택과 저장, Member/비Member 차이 |
| 디자인·플래닝 컨펌 | 최초 로딩·진입·첨부·복귀, 본인/타의사 승인·반려 허용/제한 |
| LinkTalk 목록·대화·지원 대화 | 조회 범위, 읽기/쓰기·첨부·템플릿 이동, 권한 변경 |
| 피드백 상세 | 열람·저장·첨부 권한, 담당/직원 전환 및 저장 중 권한 변경 |

역할은 Admin(OWNER) / Billing Manager(PAYMENT_MANAGER) / Manager(EDITOR) / Member(MEMBER)다.
Member 본인/타의사 담당과 전환·로딩·거절 상태, 영향 있는 각 플랫폼을 분리한다.

## 로컬 개발·설명 방식

- 사용자는 React/TypeScript 웹·앱 FE를 담당한다. 앱을 부차적 업무로 빼거나 React 기초부터
  설명하지 않는다. 생소한 모바일 개념은 웹과의 차이·실무 영향 중심으로 간결하게 설명한다.
- JS만의 변경인지 네이티브 변경인지, 플랫폼 공통/전용인지, Metro 갱신/새 빌드가 필요한지,
  시뮬레이터/실기기 대상인지 먼저 나눈다. 서명·스토어·깊은 네이티브 영역의 협업 경계도 구분한다.
- 앱 세션의 `Chrome control`은 문맥상 앱 직접 조작 요청이면 시뮬레이터/에뮬레이터로 해석한다.
  Chrome 자체 또는 Figma·기획·Swagger 웹 자료 확인은 실제 브라우저를 사용한다.
- 현재 실행 절차는 [개발 가이드](dentlink-app-development-guideline.md),
  정확한 도구·명령·경로는 [로컬 실행 가이드](dentlink-app-local-development.md)를 따른다.
  일반 JS/TS 공통 작업의 빠른 반복은 iOS, 플랫폼 전용 문제는 해당 플랫폼부터 진행한다.
  실행 방식은 [Local Development And User Preview](../SESSION_WORKFLOW.md#local-development-and-user-preview)를 따른다.
  Codex 단독 개발은 내부 실행을 허용하고, 사용자 직접 확인은 정확한 IDE checkout의 하단 서비스 터미널과 외부 화면을 사용한다. 명시적 앱 내부 실행 예외와 사용자 배치를 보존하며, 두 방식의 앱 런타임·크래시 검증 기준은 동일하다.
- 10/27에는 Xcode27.1의 DeviceHub와 기존 DEV 설치 앱+Metro를 사용했다.
  의존성은 `yarn install --immutable`로 lock에 맞췄다. 설치 바이너리 재사용 가능성은 새 작업의
  native/package 차이를 확인해 판단한다. 과거 MLImage Simulator 아키텍처 제약을 해결 완료로
  기록하지 않으며 신규 네이티브 빌드가 필요할 때 해당 상태를 다시 확인한다.
- 구현 미완료와 일반 QA·승인·병합·배포 단계를 구분해 보고한다. 과거 피드백 기록의 BE 대기나
  일반 업로드 개선을 새 미완료 과제로 자동 재등록하지 않고 실제 신규 요구사항·결함을 기준으로 한다.

## 운영 전달·복구 자료의 마지막 기록

- 10/25 PR329/331/332/333, PR335의 운영 Git 포함과 main `49031ad`·release/v2.2.4 tree 동일성을
  확인했다. 양OS Productionv84/target2.2.4/mandatory100% 활성 및 각OS Stagingv341과 패키지 일치를
  확인했지만 OTA package→exact Git SHA·전 기기 QA·스토어 출시를 확인한 것은 아니다.
  10/27의 iOSv86 단일 이벤트 관찰과 서로 다른 시점·범위다.
- 10/26 `dentlink-app-permission` worktree는 제거했다. 기존 feature4개 refs는 보존했다.
  당시 env9개·debug keystore1개는
  `/Users/parkjongsun/.local/share/codex-closeout/20261026-permission-folders/files/office-permission/`에
  rename 보존하고 manifest에 경로를 남겼다. 실제 값·백업은 이 Git 문서로 다른 PC에 복사되지 않는다.
  이 기록만으로 오래된 경로나 refs를 복구·삭제하지 않는다.
- 세부 이력은 [정리 전 전체 기록](archive/dentlink-app-history-through-2026-10-27.md)에
  원문 보존했다. 과거 `Current branch`, `Next Starting Point`, 실행 유지 지시는 작성 당시의
  이력이며 현재 작업 지시가 아니다. PR286 피드백 전달·후속 QA·기존 환경 설치 증거가 필요할 때만 읽는다.

## 다음 요청 시

1. 개인 컨텍스트와 필요한 정본을 갱신하고 Office/Lab/웹 범위·담당 세션을 특정한다.
2. 정확한 checkout·live Git·현재 작업 소유권을 확인한다. 과거 SHA를 새 base로 자동 사용하지 않는다.
3. 승인된 범위의 실제 코드·API·디자인과 최종 영향 화면/권한 목록을 확인한다.
4. 필요한 실행 환경을 준비하고 위 실검증 순서로 진행한다. 새 요청 전에는 구현·QA·서버·배포를 재개하지 않는다.
