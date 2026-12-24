# Dentlink Lab App

## 2026-12-24 기공소 주문 상세 1.1.1.26 배포 및 정리 완료

- 상용 양 OS v26 활성, [main 반영 및 1.1.2 통합 기록](dentlink-clinic-dl-17014.md). [#96](https://github.com/Innvoaid/dentlink-lab-app/pull/96) 병합 후 `main`과 `v1.1.1.26`은 `be12c3b5`다.
- 승인 1회로 Android 개발 v63·62, 스테이징 v98·97, iOS 개발 v64·63, 스테이징 v99·98을 삭제했다. 최신본과 기반은 Android 개발 v64·56, 스테이징 v99·86, iOS 개발 v65·57, 스테이징 v100·86이다. 8개 모두 해시·버전·활성·필수·배포 비율 유지 확인. 상용과 치과앱은 정리 대상에서 제외했다.
- 원격과 로컬에서 #90 `feat/DL-18099@4520e514`, #93 `feat/v1.1.1-qa-6@898f391d`, #95 `feat/v1.1.1-qa-7@e2aede16`을 정리했다. 나머지 원격 11개는 동일하다. 이전에 보존한 로컬 #70 `feat/DL-17718@12f9f6b4`와 원격과 같은 로컬 `release/v1.1.1@b9493189`도 정리했다. 아래 기록은 배포 전 이력이다.

## 2026-12-24 기공소앱 미사용 원격 브랜치 정리

- [Daniel의 요청](https://innovaidhq.slack.com/archives/C09613TBE5A/p1797916357243339)에 따라 종선님 브랜치 중 PR 최종 커밋이 일치하고 `v1.1.1.25`에 들어간 7개를 삭제했다. `feat/DL-17718@12f9f6b4` #70, `feat/DL-17718-assignee-copy@423821ce` #71, `feat/v1.1.1-qa@a373fa6d` #72, `feat/v1.1.1-qa-2@5f65f4ad` #74, `feat/v1.1.1-qa-3@5cf5280d` #80, `feat/v1.1.1-qa-4@87404ef0` #81, `feat/v1.1.1-qa-5@3fbcd1f4` #83.
- 원격 21개에서 14개로 줄었고 나머지 커밋은 동일하다. [#90](https://github.com/Innvoaid/dentlink-lab-app/pull/90)은 `release/v1.1.1`에 병합됐으나 아직 배포 진행 건이라 `feat/DL-18099@4520e514`을 보존했다. 다음 요청 때 배포·후속 작업 여부를 다시 확인한다. 공용·릴리스·타인 브랜치와 로컬 작업본은 그대로다.

## 2026-12-21 기공소앱 RevoPush 개발·스테이징 정리 완료

- 개발 Android v61, iOS v62 삭제. Android v62와 기반 v56, iOS v63과 기반 v57을 보존했다. 스테이징은 Android v97과 기반 v86, iOS v98과 기반 v86으로 정리할 대상이 없었다. 4개 환경의 보존본 8개 모두 CLI 재조회 결과 해시·대상·배포 설정이 이전과 같다. 상용 변경 없음. [치과앱 결과와 다음 요청 시 로그인 복구 절차](dentlink-app.md)

## 2026-12-17 기공소앱 Revopush 개발·스테이징 정리

- 사용자가 최종 지정한 기공소앱 개발·스테이징만 정리했다. 4개 환경 28개 중 20개를 개별 삭제하고 CLI로 다시 조회했다. 최신본과 해당 기반 릴리스 8개의 해시·대상 버전·활성 상태·필수 여부·배포 비율이 작업 전과 같다. 치과앱·상용 변경, 새 배포, Git 태그 변경 없음.
- 개발 iOS v55~56·v58~61 삭제, v57→v62 보존. Android v54~55·v57~60 삭제, v56→v61 보존. 개발 1.1.0용 이력은 남지 않는다.
- 스테이징 iOS v91~94 삭제, v86→v95 보존. Android v90~93 삭제, v86→v94 보존. 네 환경의 최신 배포본은 1.1.1 주문 상세 4차 QA 반영본이다.
- iOS 개발 v58의 상세 화면이 열리는 도중 Promote 창이 떠서 취소했다. 이후에는 대상 앱·환경·라벨·버전을 확인하고 버튼에 직접 키보드 입력을 보내 개별 삭제 확인 문구와 실제 잔여 목록을 대조했다.

## 2026-12-17 DL-18000 · 기공소앱 Android 필터 검색 키보드 유지

- **착수 보류.** 사용자 요청으로 재개 정보만 저장했다. 주문 상세(DL-17718)와 분리한 전용 채팅 `01a28335-ada0-7933-820c-984933815567`에서 다음 지시까지 대기한다.
- [DL-18000 사용자 댓글 45849](https://innovaid.atlassian.net/browse/DL-18000?focusedCommentId=45849)과 [하위 DL-18001](https://innovaid.atlassian.net/browse/DL-18001)은 인계 당시 모두 Frankie 담당·해야 할 일. 이번에 Jira 조회·변경, 워크트리 생성, 앱 조사·수정·테스트는 하지 않았다.
- **실기기 제보.** 사용자가 기공소앱 주문 목록과 링크톡 목록의 필터 검색에서 Android 키보드가 남는 현상을 확인했다. 입력 포커스가 빠지면 키보드가 자연스럽게 닫히길 원한다. 공용 입력 문제인지 필터별 문제인지, 다른 화면에도 영향이 있는지는 미확정이다.
- **이전 모의 확인.** 사용자 댓글 전 기공소 DEV 셸(RN 0.87.1, Android 16 API 36, Gboard)에서 모의 주문과 기공소 `release/v1.1.1@1b27a0f`·치과 `origin/release/v2.2.7@cc236be8`의 JS를 각각 사용했다.
  - 주문 검색 입력 직후 필터를 열면 치과 JS에서만 키보드와 포커스가 남아 뒤 화면 검색어가 바뀌었다. 기공소의 같은 동작은 미재현, 링크톡은 미확인이다. 각 앱 배포본이나 실기기 검증이 아니므로 제보를 배제할 근거가 없다.
  - 당시 기공소 `src/features/orderList/components/OrderFilterBottomSheet.tsx`의 `syncAndPresent`에는 DL-17686의 `Keyboard.dismiss()`가 있었다. 당시 모의 자료는 `~/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-18000/{lab,office}`에 남겼다.
- **재개 지시 후** 사용자 최신 댓글과 기공소앱 현행 코드를 대조하고 두 목록에서 필터를 여는 순간과 필터 안에서 입력 후 포커스가 빠지는 순간을 구분해 확인한다. 공용 입력까지 살펴볼 필요가 있는지 판단하고 입력 간 이동·여러 줄 입력 동작을 보존한다.
- **범위.** 치과앱은 별도 범위 확정 전 제외한다. 주문 상세의 기기 승인·작업 폴더·QA PR을 이어 쓰지 않는다. 준비 승인 시 기공소앱 작업 예정 경로는 `/Users/parkjongsun/Repository/worktrees/dentlink-lab-app-dl-18000`이다.

> **11/23 당시 로컬:** 기본 checkout의 `main@12cd290`만 남아 있고 원격과 일치·clean입니다. 이번 릴리즈 작업 branch/worktree와 로컬 release는 정리했습니다. [메인 정리](dentlink-fe.md) · [11/16 과거 정리 이력](dentlink-local-cleanup-20261116.md).

> **2026-11-11 지침 변경:** 번역 시트는 더 이상 동기화하지 않고 그대로 둔다. 문구 작업은 코드의 ko/en 리소스만 반영·검증한다(모든 에이전트 공통). 아래 시트 동기화 절차는 이력이며, 기존 스크립트·코드는 지우지 않는다. 정본: [SESSION_WORKFLOW의 Lab 번역 절](../SESSION_WORKFLOW.md#dentlink-lab-translation-work).

> **팀 PR 규칙(2026-11-10, 다니엘 요청):** PR 제목은 `[DL-xxxxx] 제목`, 티켓 없는 release 수정은 `[QA] 제목`; 스쿼시 머지는 PR 제목으로; release 대상 네이티브 PR은 머지 전 PR 브랜치 `yarn install` 재설치→Android 빌드→실기기 확인. 정본 [DEVELOPMENT_STYLE.md](../DEVELOPMENT_STYLE.md).

## 2026-11-30 기공소앱 배포 완료

사용자가 앱 개발자의 이번 1.1.0 상용 배포 완료를 전달했다. 플랫폼별 CodePush 라벨과 스토어 상태는 별도로 조회하지 않았다. 메인세션의 후속 작업은 없다.

## 2026-11-23 배포 기록

- Production **1.0.6 / CodePush iOS·Android v22** 게시·활성·100% 완료 기록. PR54 release→main 병합, 사용자 iOS 적용 확인 완료. 스토어 새 바이너리 출시나 전체 단말 QA 완료를 뜻하지 않는다.
- 이번 알림센터 기능 세션은 보관했고 로컬 작업 정리도 완료했다. 상세 검증·배포·기존 보류는 [알림센터 정본](dentlink-unified-notification-center.md)을 따른다. 새 요청 시 최신 origin/main에서 시작한다.

> 이하 날짜별 내용은 진행 이력이다. 예전 PR41 머지 대기·작업 경로·배포 라벨을 현재 상태로 사용하지 않는다.

## iOS 푸시 탭 직후 상단 배너 재표시 — 2026-11-10

> **현재 상태(2026-11-10 19:00 KST):** 원인 조사·JS 수정 완료, **사용자 iOS 실기기(CodePush v142/v40) 확인 완료 — 해결.** iOS 알림 탭을 Notifee가 최상위 delegate로 먼저 받아, Firebase 탭 경로만 처리한 1차 수정(v141/v39)이 효과가 없었다. 2차로 Notifee PRESS·`notifee.getInitialNotification` 경로에서도 `remote.messageId`를 기록해 같은 푸시의 재표시를 막았다(`feature/DL-17060@e9108b8`, Development 1.0.5 v40). Draft PR 본문·상태 불변. Android는 이 경로가 아니라 미확인이며 수정 대상이 아니다. 상세는 [통합알림센터 정본](dentlink-unified-notification-center.md) 상단.

- 사용자 확인: iOS 기공소 앱에서도 푸시 탭 직후 상단 배너가 한 번 더 나타나며 랜딩은 정상이다. Android는 미확인이다. 원인 조사 대기 상태이며 재개 시 [치과·기공소 공통 관찰 및 재개점](dentlink-app.md#ios-푸시-탭-직후-상단-배너-재표시-관찰--2026-11-10)을 참고해 기공소 앱의 수신·표시 경로를 확인한다.

## 자동 Git 태그 번호 보완 PR41 — 2026-11-09

- **사용자 최종 지시:** 머지는 나중에 직접 하겠다고 하고 정리·메모리·대기를 요청했다. PR41과 task branch는 보존하며 마감에서 추가 외부 조회·리뷰·병합·태그 변경·배포를 하지 않았다. 새 요청이 오면 해당 PR의 최신 상태를 필요한 범위만 확인한다.
- 사용자 승인: 치과앱 PR345와 같은 보완을 기공소에도 적용해 **커밋·푸시·PR까지만, 머지 금지**. 실제 Git 태그 추가/삭제·CodePush·스토어 배포는 하지 않는다.
- 최신 `origin/main@a3f5a06366b7ea86b461a5ef05355abdd5660017`에서 `feat/v1.0.5-codepush-tag`를 만들고 **e910945ca8b51010df741f97f877ea2118805575**를 커밋·푸시했다. 커밋은 `fix: 기본 태그 없는 CodePush 후속 번호 계산 보완`, 변경은 `.github/workflows/tag-production-codepush.yml` 한 파일이다.
- 숫자 suffix가 있으면 base 태그 유무와 관계없이 최대+1, suffix 없이 base만 있으면 .1, 둘 다 없으면 base를 선택한다. .0과 없음도 구분한다. 치과앱 PR345 계산 블록과 동일하며 Lab의 hotfix/ 처리·trigger·checkout·태그 push·GitHub Release 생성은 모두 유지했다.
- 현재 원격에는 base `v1.0.5`와 후속 `v1.0.5.19`가 모두 있어 기존 정상 경로는 유지된다. 기본 태그 누락에 대비한 자동화 보완이며, 기존 태그 하나의 누락을 앱 배포/실행 문제나 필수 재배포 사유로 해석하지 않는다.
- **검증:** 실제 YAML next_tag shell을 임시 Git 저장소에서8조건 실행·통과했다. base 없음+.19의 기존 결과 v1.0.5를 재현하고 보완 후 v1.0.5.20 확인. 태그 없음/base만/base+.19/.0/숫자 정렬/다른 버전 및 부적합 suffix 제외 검증. YAML 파싱·Bash 문법·Prettier·diff check 통과, 계산 외 workflow 전체 동일성 확인. 별도 자동화 검토에서 feat/ PR의 자동 retarget·태그생성·배포 trigger 없음 확인. 앱 runtime 변경이 없어 앱 재실행/네이티브 빌드는 하지 않았고 새 테스트 파일도 추가하지 않았다. 임시 증거 `/var/folders/42/51l4h0fx28d2_q1448z695dw0000gn/T/dentlink-lab-tag-check-fRrsQp/results.json`.
- **[PR41](https://github.com/Innvoaid/dentlink-lab-app/pull/41)** 생성·채팅 첨부 후 실제 base main, head feat/v1.0.5-codepush-tag@e910945, OPEN·일반 PR·변경1파일·라벨없음을1회 재확인했다. 머지/태그/배포는 수행하지 않았다. 사용자 PR 검토·병합을 기다리며 자동 CodeRabbit/Actions/기기 폴링은 하지 않는다.
- 재사용한 `/Users/parkjongsun/.codex/worktrees/order-status-lab/dentlink-lab-app`은 원래 `feat/DL-17310@49b997d5e2fb746707a2a1977fd828931c07c2e3`로 복귀했고 clean·upstream 동일이다. 새 task branch는 로컬/원격 보존. 기본 checkout의 통합알림센터 작업과 기존 worktree는 유지했다. Jira·Slack·앱 배포 상태는 변경하지 않았다.

## 운영 반영 확인·원본 작업 보존 — 2026-10-25

- 권한관리 담당 세션의 배포 후 정리에서 **읽기 전용으로** 확인했다. PR19/21/23은 release/v1.0.5에 병합 완료, PR27로 release→main이 반영됐다. 원격 **main/develop/release/v1.0.5 모두51441039751b63a08c82a1be9695c805c8af1539**이며 우리 수정5파일은 이전통합b175d5f3와 blob이 같아 누락/되돌림이 없다. 현재 열린 PR은 없다. 기본checkout의 로컬/remote-tracking refs가 오래됐어도 실제원격은 ls-remote/GitHub API로 확인했으며 이번에는 pull/fetch/checkout하지 않았다.
- 양OS **Production v17 / target1.0.5 / 활성 / mandatory / rollout100%** 확인. iOS10/25 19:30:36, Android19:31:22 KST 게시이고 각OS packageHash는 **Stagingv47**과 동일하다. iOS `afa2c06b5e233e621e7e5dd9b829c3dcdd853713c6272d83dabf130987e085a5`, Android `1bebd0ef211ea588ff32a1fc7f2b72e7060ea15d7e005b02af9465f098fea2d4`. description/originalLabel/originalDeployment가 없어 **OTA 패키지→정확한 Git SHA 직접 대응은 미확인**이다. 기기 전체 적용·기능 QA·스토어 배포 증거로 확대하지 않으며 이번 세션은 OTA 변경을 하지 않았다.
- 실제 작업 위치는 `/Users/parkjongsun/Repository/dentlink-lab-app`이라는 **기본checkout**이다. `QA/DL-16917@06e8dfde967502a4830e9a93c018ce150702dc7c` clean·원격동일, 기존 `QA/DL-16881@cd46b7cd2a4710d8690251620a40d773009475a0`와 `QA/DL-16907@093cc67c4721b637a766387f5cbc6f5dc752c88e`를 포함한 세 QA브랜치의 로컬·원격 및 모든 기본/protected refs를 보존했다. env/인증값을 읽지 않았고 기본checkout·Watchman watch도 정리하지 않았다.
- Jira16881/16904/16907/16917은 모두 이미 Done이므로 상태/댓글을 변경하지 않았다. 기존 사용자 수정 확인은 유지한다. **과거 전체타입11진단은 이후 해결 기록을 확인하지 못한 검증 한계**이며 현재도 그대로 발생한다고 단정하거나 권한 QA를 미완료로 되돌리지 않는다. Lab웹 번역2키 Sheet보류는 앱 미완료로 분류하지 않는다. 새 QA/명시 지시 전 추가 수정·배포 없이 보존하며 웹 정리는 [권한관리 정본](dentlink-permission-management.md)을 따른다.

## DL-16917 전달·사용자 확인 완료 — 2026-10-22 Staging v42

- **사용자 확인/마감:** Staging v42 전달 후 사용자가 “기공소앱은 처리된 것 확인했음”이라고 수정 결과 확인을 직접 전달했다. 이 건의 사용자 확인까지 완료로 정리하며 추가 필수 조치는 없다. 이는 사용자의 확인이며 에이전트가 전체 기기 QA를 수행했다는 뜻은 아니다. 후속 치과 작업 접수 시 Jira DL-16917의 완료 상태도 확인했다. 아래 병합·전달 당시의 QA 대기 기록은 이 확인으로 갱신하며, 추가 요청/문제 제보 전 대기한다.

- **승인/병합:** 사용자가 PR23 스쿼시 병합·Lab1.0.5 스테이징 CodePush·Jira Ready for QA·기록 정리를 명시 요청했다. PR23의 release/v1.0.5 대상/검증 head06e8dfd/1파일+4/-1, MERGEABLE·CLEAN·미해결 리뷰 없음 확인 후 14:41:09 KST squash 병합했다. 통합 release SHA는 **b175d5f3f79ca370e3fb2ee770d6cb8713661c79**이며, 검증한 QA head와 전체 tree가 동일하다.
- **배포 전 검증:** package/Android/Xcode 버전1.0.5 일치, 이전 release e4b6277 대비 공통 다운로드 hook1파일만 변경, native/package/yarn.lock/entry 변경0. 기존 테스트37개·독립리뷰 결과를 유지하며 동일 tree에 불필요한 재설치/재검사를 하지 않았다. 전체 타입11진단·해당파일lint1error/29warnings의 기존 한계는 아래 구현 기록과 동일하다.
- **CodePush 확정:** 통합 release를 detached checkout하여 직접 CLI로 Android→iOS 순차 게시했다(entryFile index.js, mandatory, Staging, targetBinaryVersion1.0.5, rollout100, force). Slack 알림 wrapper는 쓰지 않았다. Android **v42/14:42:24 KST**, iOS **v42/14:43:02 KST** 업로드 성공. 양OS history 재조회에서 appVersion1.0.5/isDisabled=false/isMandatory=true/rollout100, description의 source b175d5f/PR23 일치를 확인했다. 게시 전 양OS 최신은 v41이었으며 기존 라벨 비활성화/롤백은 하지 않았다.
- **범위:** 사용자가 이번 문제가 권한 기능이 아닌 Android 파일명# 다운로드 문제이며 앱만 배포하는지 확인했고 그렇다고 답했다. iOS 다운로드 로직은 그대로며 양OS 같은 릴리즈 소스를 게시했다. 웹/Office 배포·코드 변경, main/develop 동기화·태그·스토어 배포는 없다.
- **마감/다음:** Jira **DL-16917 READY FOR QA** 상태만 변경(댓글/본문/Slack 쓰기 없음). `/Users/parkjongsun/Repository/dentlink-lab-app`는 **QA/DL-16917@06e8dfd**로 복귀, clean·origin 동일이며 기존 브랜치/워크트리를 보존했다. 개인 기록 commit/push 후 대기한다. 다음은 실제 Android1.0.5 앱의 v42 수신/재시작 후 주문7000012231→LinkTalk→디자인 컨펌→이미지 확대→다운로드 재QA다. OTA 게시/활성 확인은 기기 적용 또는 기능 QA 통과를 의미하지 않는다. 추가 BE 정책 질문은 없으며 새 요청 전 임의 재배포/모니터링은 하지 않는다.

## DL-16917 Android 다운로드 수정·PR 완료 — 2026-10-22

- **요청/범위:** 사용자가 조사·확정 원인 수정·검증·커밋·푸시·PR까지 승인했다. Android, 주문7000012231/승인2038, LinkTalk → 디자인 컨펌 요청 → 이미지 확대 → 다운로드 실패 토스트라는 재현 정보를 제공했다. 추가 BE 정책 질의가 필요한 상태는 아니다. 병합·배포·CodePush는 이번 승인 범위 밖이다.
- **실제 증거:** 기존 Chrome 로그인으로 제보 승인 페이지를 조회해 `JB+Crown+Insert+#18.jpg`(30.9KB), 이미지 원본 표시 성공(complete=true, naturalWidth562)을 확인했다. 제보자 본인 계정·실제 Android 기기에서 다운로드를 재현한 것은 아니다. 최신 Jira 본문에도 동일 계정/주문의 웹 다운로드는 가능하다고 추가됐다.
- **원인:** 다운로드 권한 차단이 아니라 Android 저장 파일명 문제다. 설치된 react-native-blob-util0.22.0은 `Uri.parse("file://" + path)`를 DownloadManager 목적지로 설정하고 완료 후 원본 customPath의 파일 존재를 검사한다. 기존 파일명 정규화가 #를 남겨 URI fragment 이후와 검사 경로가 달라졌다. % 인코딩 문자열도 같은 경로 불일치를 일으킨다. 이력/LinkTalk 일반 승인 모두 같은 네이티브 다운로드이며 DESIGN+AUTO만 별도 WebView 미리보기 경로다.
- **수정/전달:** 최신 release/v1.0.5 `e4b6277018e237d7ef981eba6266a7f01749866a` 기반 `/Users/parkjongsun/Repository/dentlink-lab-app`의 `QA/DL-16917`. `src/hooks/useFileDownload.ts` Android 전용 getUniqueFileName에서 #/%를 기존 sanitize 이전에 `_`로 변환하고 원인 주석 추가(1파일 +4/-1). commit **06e8dfde967502a4830e9a93c018ce150702dc7c**, origin 동일·clean. [PR23](https://github.com/Innvoaid/dentlink-lab-app/pull/23) **release/v1.0.5** 대상 OPEN, 세션에 연결했다. 기존 QA/DL-16907/16881 및 동료 코드 보존.
- **영향 범위:** Lab Android의 공통 다운로드 파일명 처리만 바뀐다. 일반 이름/+와 확장자, 기존 동명 파일 -1/-2 회피, iOS 저장 로직, API/사용자 권한, 네이티브/의존성은 유지한다. 제품 새 파일·테스트·스토리/생성모델 변경은 없다. 임의 권한 완화·새 경고문구 추가도 없다.
- **검증:** 기존 관련 media/appServiceIsolation/OrderDetailScreen **3 suites/37 tests** 통과, git diff 검사 통과, 독립 리뷰 추가 결함0. 제보 파일/# 및 %20 파일의 file URI 계산에서 기존 경로 불일치→수정 후 일치 확인(실기기 검증과 구분). 전체 tsc 출력은 `/tmp/dl16907-merged-typecheck.log`와 완전히 동일한 기존11진단, 변경 파일 ESLint도 전후 기존1error(no-promise-executor-return)/29warnings로 동일하다. 전체 타입/린트 통과라고 보고하지 않는다. PR 제목/본문 자동화 완료 후에도 base release/v1.0.5와 head06e8dfd, 본문 검증 경계가 유지됨을 재확인했다.
- **Jira/재개:** DL-16917 상태만 **Ready for Deploy**로 변경, 댓글·본문/Slack 쓰기 없음. 개인 기록 commit/push 후 마감. 다음은 사용자 PR 검토·병합·배포 후 Android 해당 주문/이미지 다운로드 QA다. 제품 병합·CodePush·웹 수정/배포는 하지 않았으며 현재 PR 수정은 아직 스테이징에 전달되지 않았다.

## 전달 완료 — 2026-10-22 PR21 스쿼시 병합·1.0.5 Staging v41

- **승인:** 사용자가 메시지 간격4px이 맞다고 확인했고 추가 수정 없이 PR 병합·스테이징 CodePush·Jira 상태 정리·마감을 요청했다. feature 병합 방식은 스쿼시로 명시했다. 4px은 이제 사용자 확인된 값이며 이전의 라이브 코드 수치 미확인과 구분한다. Office 앱 변경/배포와 Slack 쓰기는 없다.
- **최신 소스 보존:** 병합 전 release가 v39 소스 c240548에서 동료 PR22 생산 목록 보완 `5a47dca739c26b616eb01ee87be57e5101480a83`로 전진한 것을 확인했다. PR22의37파일과 우리 채팅2파일은 겹침이 없고 package/yarn.lock/ios/android 변경0이다. 12:16:38 KST [PR21](https://github.com/Innvoaid/dentlink-lab-app/pull/21)을 `release/v1.0.5`로 squash 병합, 통합 SHA는 `e4b6277018e237d7ef981eba6266a7f01749866a`다. 통합release의 우리2파일은 검증한 PR head093cc67과 동일하며 동료22도 포함된다.
- **검증:** 통합release를 detached checkout해 버전1.0.5(package/Android/Xcode) 일치, 기존5suites/56tests 통과. v39 이후 의존성/native 변경0이고 당일 Yarn/Pods 설치가 이미 성공했으므로 재설치는 생략했다. 양OS Metro/Hermes 번들·업로드가 성공했다. 실제 기기 수신/기능 QA는 하지 않았다.
- **타입 검사 경계:** 전체 tsc는 기존5→11진단으로 실패한다. 신규6개는 PR22 생성모델과 기존밀링소비코드 참조 불일치이며 PR21 무관이다. `FindDetails1Data`가 입고→발주 타입으로 바뀌고 입고는 `FindDetails2Data`가 되어 status/locationId/lotNo 관련5진단이 생겼다. 실제 GET은 기존 material-inbounds/details 그대로라 타입별칭 수정 후속이다. `handoverDifference` 모델삭제1진단은 기존선택필터의 계약 의미 정리 대상으로 기록한다. 즉시 부팅/native/OTA차단 확정위험은 발견되지 않았지만 전체 타입통과·밀링QA완료로 설명하지 않는다. 동료코드를 임의 수정하거나 별도카드/댓글을 만들지 않았다.
- **OTA 확정:** 배포 직전 양OS 최신 Staging은 동료 v40(대상1.0.5, 설명빈값)였다. source SHA를 추정해 단정하지 않았다. Slack wrapper 없이 동일 통합release로 직접 `revopush release-react`를 순차 실행(entryFile index.js, mandatory, Staging, target1.0.5, force). iOS **v41/12:19:01 KST**, Android **v41/12:20:28 KST** 게시. history 재조회에서 대상1.0.5/isDisabled=false/isMandatory=true/rollout100, description의 source e4b6277/PR21+22 일치. 기존v38/v39/v40을 수동 비활성화·rollback하지 않았다.
- **정리:** Jira DL-16904·16907을 상태만 **READY FOR QA**로 변경했다. 기존16881도 QA대기 유지, 댓글/본문/Slack 쓰기 없음. `/Users/parkjongsun/Repository/dentlink-lab-app`는 원래 `QA/DL-16907@093cc67`으로 복귀해 clean·origin동일, 브랜치/워크트리 보존. 추가 제품코드/커밋/태그/스토어배포/main·develop동기화 없음.
- **다음:** 실제1.0.5 설치본의 v41 수신·재시작 후4px간격, 타기공소조회전용/로그인유지, 내기공소정상읽음·빠른나가기 QA. 동료밀링타입참조 후속과 기능QA는 별도이며 새지시없이 모니터링/수정/재배포하지 않는다. 이번 웹 배포는 [권한관리 기록](dentlink-permission-management.md) 참조.

## 최신 마감 — 2026-10-22 QA PR21 완료 (미병합·미배포)

- 사용자가 최신 Jira 요청까지 확인해 처리하되 코드 작업은 PR까지만, 병합·배포는 직접 진행한다고 명시했다. `QA/DL-16907`의 기존2파일을 건별 커밋·푸시했다: `04df3b0`(16907 타 기공소 LinkTalk 입력/읽음 제한), `093cc67`(16904 템플릿 간격4px). [PR21](https://github.com/Innvoaid/dentlink-lab-app/pull/21) base는 **release/v1.0.5**, 기준 `c240548`. 자동화 후 실제base/head/2파일 확인, checkout clean·원격 동일. 기존 QA/DL-16881 보존.
- 기존4suites/33tests·변경파일ESLint0경고·diff검사 통과. 독립 리뷰에서 새 확정 결함 없음. 전체 타입은 기존5개 오류 그대로이며 변경파일0. 새 테스트/파일/native/API모델/번역/의존성 변경 없음. 실기기 재현·CodePush는 하지 않았다.
- 최신16904 댓글44590의 “라이브 간격 그대로”와 main@bb619010/v1.0.4 태그의 템플릿10/0px를 대조해4px은라이브확정값이아니라고설명했다. 사용자가 **4px 보완을 PR에 유지하고 배포 후 QA**하는 방향을 명시 승인했다. 일반 메시지4px재사용이라는 근거와승인·QA범위를PR에기록했다.
- Jira16904/16907 **Ready for Deploy**, 기존16881 **READY FOR QA** 유지. 이후새FE요구는없음. 현재Stagingv39는c240548이며 PR21의후속수정은아직미배포다. 다음은사용자PR검토·병합·배포후타기공소로그인유지/조회전용·내기공소읽음/빠른나가기·4px간격QA. 상세Jira점검과웹PR4759는 [권한관리](dentlink-permission-management.md) 최상단참조.

## 최신 로컬 보완 — 2026-10-22 DL-16907·DL-16904 (미커밋/미배포)

- 사용자 요청으로 QA/실기기 확인을 제외한 코드 보완과 기존검증을 진행했다. 최신 release/v1.0.5 c240548에서 `QA/DL-16907`을 생성했고 원래 QA/DL-16881@cd46b7c는 보존했다. 현재 기본 checkout은 새 QA 브랜치이며 upstream 없음, 아래 v39 전달 후 원래branch복귀는 이전 상태다.
- DL-16907: `src/features/chat/screens/ChatDetailScreen.tsx`에서 소속 확인 전 입력/읽음처리/낙관적읽음캐시를 막고 타기공소 링크톡 GET은 유지한다. 소속 확인은 현재 orderId와 lab.id/employerId 일치이며 기존 웹정책과 같다. 빠른 뒤로가기는 기존 ORDER_INFO query key의 진행중 조회를 공유하고 소속 확인 뒤 기존 read fallback을 수행한다. 조회 이후 auth소속이 바뀌면 후속 요청/읽음반영 중단. 공통fetcher 변경 없음. 실제 로그아웃 응답이 이POST인지는 미검증이다.
- DL-16904: `src/features/chat/components/message/MessageTemplate.tsx` 한 줄, 그룹 안에서0px이던 간격을 기존 일반메시지4px로 맞췄다. 날짜/프로필10px 유지. 정확Figma수치/실기기시각QA는미확인, 기존값재사용 판단을 기록한다. Office 앱 변경 없음.
- 검증: 기존4suites30tests 모두통과, 변경파일ESLint오류/경고0·diff검사통과. 전체tsc는 동일source의 배포전로그와 byte동일한기존5진단이고 신규0. 전체lint는 기존12844errors/1420warnings로실패. 독립리뷰확정회귀없음, 실제기기/서버QA는요청에따라생략. 신규파일/테스트수정/native/의존성/i18n/API모델변경없음.
- **인계:** 현재2파일미커밋, 제품커밋/푸시/PR/배포·Jira/Slack변경없음. 이수정은 이미게시된Stagingv39에포함되지않는다. 다음승인시에각QA목적별제품커밋/PR을준비하고배포후타기공소조회전용/로그인유지·내기공소읽음/빠른뒤로가기·메시지간격을확인한다. 기존DL16881은v39전달완료·실기기QA대기. 상세4카드상태/웹보완은 [권한관리기록](dentlink-permission-management.md)최상단참조.

## 전달 완료 — 2026-10-22 Lab 1.0.5 Staging CodePush v39

- **사용자 승인:** 최신 `release/v1.0.5`에서 필요한 설치·검증 후 기공소 앱1.0.5 대상으로 Staging CodePush하고 메모리·결과 브리핑까지 진행하라고 명시했다. 양OS 전달을 실행했으며 Slack 쓰기 금지는 유지했다.
- **정확한 소스:** 개인·제품 Git pull 후 원격 release `c2405485045d1454816ae8fd2942b1e533e7d38a`를 detached checkout했다. 원격 SHA를 업로드 직전에 다시 확인했고 clean tree였다. 동료 PR20 최종 소스와 우리 PR19 두파일의 정확한 조합은 아래10/22 확인대로 유지된다. 새 코드/커밋/PR/병합/태그/스토어 배포는 없다.
- **설치 완료:** `yarn install --immutable` 성공(기존 peer dependency 경고), `yarn pod`는 최초 시스템 Ruby2.6/Bundler2.6.9 미발견으로 실패했다. `.tool-versions`의 기존설치 Ruby3.2.2를 `mise exec ruby@3.2.2 -- yarn pod`로 명시해 성공했다. Bundler2.6.9, CocoaPods1.16.2, Podfile126 dependencies/159 pods. package/yarn.lock/Podfile.lock/Xcode tracked diff0. Pods duplicate UUID·Hermes script 경고는 있었지만 설치 exit0이며 새 native 바이너리를 빌드/설치한 것은 아니다.
- **검증:** `yarn validate:versions`로 package/Android/Xcode1.0.5 일치. Jest 기본실행은 중복 config 지정 오류여서 파일 수정 없이 `--config jest.config.js`로 실행했다. OrderDetailScreen/appServiceIsolation/errorHandlers/dentlinkWebURL 기존4 suites·54 tests 모두 통과했다. `yarn typecheck`는 기존과 같은5진단(Icon2, Tooltip ref1, order OptionDto.priceType1, MessageText delayLongPress1)으로 실패한다. Tooltip의 다른 동료수정은 있지만 진단의 ref 사용은 기존에도 존재하며 우리2파일의 새진단은 없다. 전체타입검사 통과로 보고하지 않는다. 독립 배포경로 점검에서403/1018 한정 예외·WebView 공통메시지·Lab/native환경 분리 보존 및 새 차단이슈 없음 확인.
- **CodePush 실행:** Slack 알림 wrapper를 사용하지 않고 OS별 `revopush release-react`를 순차 실행했다. entryFile=index.js, deploymentName=Staging, targetBinaryVersion=1.0.5, mandatory, force. description은 `DL-16881 + DL-16833; release/v1.0.5; source c2405485045d1454816ae8fd2942b1e533e7d38a; PR #19 + #20`. iOS/Android 모두 Metro+Hermes 번들 생성 및 업로드 exit0.
- **서버 재조회 확정:** Dentlink-Lab-iOS Staging **v39**, 10:53:42 KST; Dentlink-Lab-Android Staging **v39**, 10:54:15 KST. 두 라벨 모두 appVersion1.0.5/isDisabled=false/isMandatory=true/rollout100, source description 일치. 기존v38의1.0.4/활성상태/소스/패키지/업로드시각은 유지했다. 새업로드 후 과거v38의history rollout 필드는100→null로 반환됐으나 수동 patch/disable/rollback은 하지 않았고 isDisabled=false는 그대로다. v38 메타데이터 전체불변이라고 표현하지 않는다.
- **마감 상태:** `/Users/parkjongsun/Repository/dentlink-lab-app`를 원래 `QA/DL-16881@cd46b7cd2a4710d8690251620a40d773009475a0`로 복귀했다. clean·origin동일이며 branch/worktree 보존. 현재 QA checkout은 배포 source c240548과 다르므로 다음 배포시 최신 release부터 준비한다. 제품 변경이 없어 새제품커밋/푸시 없음. 웹/Office 배포, Jira상태·본문·댓글, Slack 쓰기는 하지 않았다.
- **남은 일:** 실제1.0.5 기기에서 v39 수신·재시작, cut-off 제한 주문의 로그인유지/차단화면/LinkTalk숨김, 정상주문·채팅 및 동료밀링기능 QA. 사용자1.0.5실행확인은 이전 보고이고 이번OTA수신/기능QA 증거가 아니다. 기존1.0.4실행불가 원인도 별도미확인으로 유지한다. 새요청 없이 추가모니터링/배포/수정하지 않는다.
- **로컬 검증 기록:** `/tmp/dl16881-20261022-{yarn,pod,tests,typecheck}.log`, `*-ios-codepush.log`, `*-android-codepush.log`, OS별 `*-before.json`/`*-after.json`(선별한 metadata만 저장). 원격복원 근거는 위SHA/라벨/시간이며 임시로그 존재를 장기보존으로 간주하지 않는다.

## 재개 전 상태 확인 — 2026-10-22

- 사용자 요청은 “작업 재개하려고 하니 내용 확인”이다. 개인 컨텍스트와 현재 제품 checkout을 `git pull --ff-only`로 갱신하고 Slack 본문+댓글7개, GitHub PR19/20, 원격 소스·버전 및 Revopush history를 읽기 전용으로 확인했다. 설치·코드 변경·병합·CodePush·Jira/Slack 쓰기는 실행하지 않았다.
- **통합 확인 완료:** `origin/release/v1.0.5@c2405485045d1454816ae8fd2942b1e533e7d38a`. 우리 PR19(`b04be101`) 다음에 동료 PR20(`feature/DL-16833`)이 10/21 18:33:48 KST 병합됐다. PR20의 실제 최종 head는 `56128917db5e63865705b68b7097e1e7152a101e`이며 원격에 남은 이전 feature ref `41a57ad`만으로 판단하지 않았다. 최종 head 객체를 fetch해 release와 직접 비교한 차이는 우리 2파일(+84/-9)뿐이고, 두 파일은 PR19 병합 당시 blob과 동일하다. 동료 최종 작업 보존 및 우리 권한 수정 포함을 코드로 확인했으므로 이전 소스 누락 우려는 해소됐다.
- **버전/설치:** 최신 release의 package.json, Android versionName, iOS MARKETING_VERSION은 모두1.0.5다. 이전 배포 소스 대비 package/native 파일 변경은 있고 yarn.lock 변경은 없다. Daniel의 “배포 전 yarn && yarn pod” 안내는 유지한다. `yarn pod` 실제 스크립트는 `cd ios && bundle exec pod install && cd ..`다. 의존성 설치·Pods·통합 검증은 이번에 실행하지 않았고 설치 기기의 native source 일치나 기능 QA 통과를 의미하지 않는다.
- **OTA 현재 상태:** 조회 시점 양OS Staging 최신은 v38/대상1.0.4/active/mandatory100%, source b04be101 그대로다. 최신 통합 소스 c240548의1.0.5 대상 CodePush는 아직 없다. 사용자가 복구한 v38을 재비활성화하거나 metadata를 바꾸지 않았다. 기존1.0.4 실행불가의 정확한 원인은 별도 미확인이다.
- **checkout 보존:** `/Users/parkjongsun/Repository/dentlink-lab-app`는 `QA/DL-16881@cd46b7c`, clean·origin 동일이며 브랜치를 바꾸지 않았다. 최신 원격 release와 현재 작업 checkout은 구분한다.
- **다음 실행 순서:** 사용자의 실행 범위가 주어지면 보존된 QA 브랜치를 그대로 둔 채 최신 통합 release를 작업 기준으로 준비 → yarn/Pods와 필요한 검증 → 설치본 native 호환을 확인한1.0.5 대상 Staging 전달 → 권한/cut-off 기능 QA. 지금 확인 요청만으로 배포를 시작하지 않으며, 추가 cherry-pick/통합 PR은 현재 포함관계상 필요하지 않다.

## 이전 인계 확인·대기 — 2026-10-21 Slack 본문/댓글 확인

- **18:34 새 댓글 확인(기록만):** 사용자 요청으로 같은 Slack 스레드 본문+댓글7개 전체를 다시 읽었다. Daniel은18:34:35 KST(comment1792575275.313299)에 “작업 브랜치 릴리즈1.0.5에 머지해두었고, 만약 바로 스테이징 배포하시면, yarn && yarn pod 진행하고 해주십시오!”라고 알렸다. 이는 동료의 병합 완료 보고이며 이 턴에서 제품 원격fetch/HEAD/PR/포함관계는 재검증하지 않았다. 앞서18:25의 커밋예정 상태는 이 보고로 갱신한다.
- **다음 재개 첫 순서:** 사용자가 재개하라고 할 때 개인 컨텍스트와 제품 원격을 갱신하고, 최신 release/v1.0.5에 동료 작업과 우리 PR19가 모두 포함됐는지·실제앱버전/native/lock 변경을 확인한다. 이후 동료가 안내한 yarn && yarn pod를 해당 checkout에서 수행하고 당시 사용자 승인 범위의 검증/배포를 진행한다. 이 댓글 자체를 설치/병합/CodePush의 실행 승인으로 사용하지 않는다. 지금은 메모 commit/push만 하며 제품코드·의존성·배포·Jira/Slack 쓰기·모니터링 없음.
- **최신 사용자 지시:** 지금 답변을 기다리는 작업을 진행하지 말고 내용만 인지·기록한다. Slack 재조회/감시/자동 후속은 하지 않는다. 동료가 답변하거나 커밋하더라도 그 자체로 작업을 재개하지 않으며, 실제 후속은 사용자의 명시적 지시가 있을 때만 진행한다.
- **최종 이해/재개 기준:** 우리 권한 수정 자체를 앱1.0.5에 포함하는 데 확인된 문제는 없다. 지금 보류한 핵심은 동료 최신 작업이 빠진 기존 release의 JS 번들을 게시하면 설치 앱의 동료 기능을 이전 상태로 덮을 수 있다는 점이다(Git 코드 삭제가 아님). 동료 최신 작업과 우리 수정이 함께 들어간 소스·설치본에 맞는 대상 버전으로 전달해야 하며, 아직 기능 QA나1.0.4 실행불가 원인 해결을 완료했다고 보지 않는다.
- **마감 지시:** 사용자가 “메모리화·정리 후 대기, 후에 재개하라고 하면 그때”를 명시했다. 사용자 재개 지시 후에만 개인 컨텍스트/실제 원격 상태를 갱신하고, 동료 커밋·빌드 기준과 우리 PR19 포함관계를 확인하여 필요한 통합/배포 조치를 당시 승인 범위에서 진행한다. 그 전에는 Slack/원격/배포를 추적하거나 자동으로 변경하지 않는다.
- 사용자 요청은 아래 Slack 본문·댓글을 읽고 판단·기록만 하는 것이며, 여기서는 더 진행하지 않는 방향이다. [인계 스레드](https://innovaidhq.slack.com/archives/C09613TBE5A/p1792574567701379)의 본문과 댓글6개를 당시 전체 조회했고 더 이상 페이지 없음까지 확인했다(당시 마지막18:25:54 KST, 이후 새7번째댓글은 위에 별도기록). Slack/Jira/제품 코드·Git refs·배포 설정은 변경하지 않았다.
- 사용자는 우리 수정이 release/v1.0.5에 이미 병합됐으며, 별도 밀링센터 작업이 빠지지 않도록 배포 전에 두 작업을 합쳐야 한다는 내용을 Daniel에게 전달했다. Daniel은 현재 계속 개발 중이라고 답했고, 마지막으로 “곧 커밋하고 말씀드릴게요”라고 했다. 당시에는 커밋·통합·배포 완료 답이 아니었으며, 이후18:34 병합 보고는 위의 새댓글 기록을 따른다.
- 판단: 이 세션에서 추가 cherry-pick/병합/CodePush를 진행하지 않고 동료의 커밋 완료 안내 및 배포 전 통합 확인을 기다리는 것이 맞다. 동료의 개발 중 branch를 임의로 통합하거나 앞서 확인한 release를 다시게시하지 않는다. 새 사용자 요청이나 QA 결과 전까지 모니터링도 하지 않는다.
- 현재 기존 상태는 유지: PR19 릴리즈 병합, iOS/Android Staging v38(target1.0.4)은 사용자 요청으로 복구된 활성 상태다.1.0.5 대상으로 이번 세션이 CodePush한 적은 없다.
- 별도 미해결: 사용자가 보고한1.0.4 실행불가 증상은 이 Slack 스레드에 언급돼 있지 않다. 설치본/native/OTA 호환은 원인 후보일 뿐이며 해결·개발자 확인 완료로 표시하지 않는다. 개발자 진단 결과나 사용자 지시가 오면 재개한다. 현 스레드의 통합 인계와 crash 원인 확인을 혼동하지 않는다.

## 최종 중단·앱 개발자 인계 — 2026-10-21 실행 불가 제보

- 사용자가 “1.0.5는 실행되지만1.0.4는 설치 후 아예 실행되지 않는다”고 제보했다. 이어 “여기서 종료하고 대기, 다음은 앱 개발자와 진행”을 명시했으므로 진단을 중단한다. 플랫폼/첫 실행 또는 재실행 시점 질문은 미응답이며 후속 답변을 재촉하지 않는다.
- **현재 배포 상태는 유지:** 기공소 iOS/Android Staging v38, target1.0.4, active/mandatory100%. 앞서 비활성화했던 것은 사용자 요청으로 복구했으며 이번 실행 불가 제보 이후 다시 끄거나 롤백하지 않았다. PR19/release b04be101 및 동료 feature 브랜치·제품 코드·Jira 상태도 변경하지 않았다.
- 읽기 전용 재확인에서 release b04be101은 VisionCamera5.2.3/Nitro0.37.1/haptic3.0.0을 사용하고 App→RootNavigator→AllScreens→HomeLabScanScreen에서 초기 import된다. 기존main bb619010은 Camera4.7.3이며 Nitro/haptic 의존성이 없다. 따라서 구형 native1.0.4와 v38 JS의 호환 문제가 유력 후보지만 설치본의 실제native/source·기기 로그를 확보하지 않았으므로 **원인 확정 아님**이다. 권한 수정2파일 자체의 확정 결함으로 보고하지 않는다.
- 마지막 Revopush 조회에서 iOS v38 downloaded1/installed0/active0/failed0, v37 installed3/active2/failed0이었다. Android metrics는 응답에 없었다. 이 수치는 특정 사용자 기기의 crash 증명이나 실패없음 증명이 아니다. 추가 기기 QA·앱 재설치·자동 rollback/비활성화는 실행하지 않았다.
- 다음은 사용자가 앱 개발자와 설치본 빌드source·native 구성·시작 오류 및 올바른 OTA기준을 확인하는 단계다. 이번 세션은 개인 기록 commit/push 후 대기하고, 새 명시 요청 전 제품 변경·배포·코드푸시·Jira/Slack/Figma 쓰기·추가조사·모니터링을 하지 않는다.

## 최종 합의·대기 — 2026-10-21 현재 병합/배포 유지

- 사용자는 코드가 릴리즈에 합쳐진 현재 상태를 유지하고, 배포 관련만 앱 개발자와 직접 재확인하기로 했다. 앱 버전을 이유로 추가 코드 이동·병합·재배포를 자율 진행하지 않는다. 앞서 agent가 수동 비활성화했던 v38은 사용자 요청으로 원복됐으며 현재 양OS 활성이다.
- 완료 상태: 우리 권한 QA 수정2파일 PR19 → release/v1.0.5@b04be101 병합, 해당 소스로 기공소 iOS/Android Staging v38 게시. 적용 대상 앱 버전1.0.4/mandatory100%/active(isDisabled=false)를 재조회했다. 복구는 활성화 플래그만 변경했고 소스·패키지·대상 버전·기타 metadata는 유지했다. 동료 별도 feature/DL-16833은 건드리지 않았으며 그 미병합 작업까지 release에 모두 합쳐졌다는 뜻은 아니다.
- 앱 개발자에게 사용자가 확인할 항목: 현재 QA용 설치 앱을 어느 브랜치/커밋으로 빌드했는지, 현재 release 수정(PR19)을 QA하려면 게시된 Staging v38의 대상 앱 버전1.0.4가 맞는지 또는 설치본/배포 대상을 어떻게 맞춰야 하는지. 설치본 확인 결과에 따라 필요한 배포 후속을 사용자와 결정한다. 지금 임의로 source 변경/target 재지정하지 않는다.
- 기능 QA는 미실시다. 사용자 앱 실행 확인은 기능 검증과 구분한다. Jira16881 READY FOR QA는 유지하고 이번 마감에서는 Jira/Slack/Figma·제품 코드·PR·배포를 변경하지 않았다. 개인 기록 commit/push 후 질문 답변 또는 QA 결과가 오기 전까지 추가 작업·모니터링 없이 대기한다. 기존 branch/worktree는 유지한다.

## 현재 상태 정정 — 2026-10-21 v38 재활성화·추가 작업 중단

- 실제 소스는 release/v1.0.5@b04be101(우리 PR19 병합)이고, 해당 소스 package/native와 CodePush v38 대상은1.0.4다. 사용자는 별도로 설치한1.0.5 앱 실행만 확인했으며 우리 수정/OTA 수신은 미확인이다.
- 후속 live 조사에서 동료의 feature/DL-16833@41a57ad에 release 미포함25커밋과 package/Android/iOS1.0.5 변경(fd9d508)이 있음을 확인했다. 공통조상a32acb02, 동료 변경259파일, 우리 수정2파일은 동료branch에서 공통조상 대비 변경0이다. “릴리즈가 동료 최신 작업을 전부 포함”한다는 앞선 설명은 잘못됐다. 실제1.0.5 설치본의 빌드source는 사용자도 모르며 Slack Fastlane 공지에는1.0.5/배포시각만 있다. 미확인 source에 대상버전만1.0.5로 바꿔 배포하지 않는다.
- agent가 잘못된 대상 배포라고 판단해 양OS Staging v38만 수동 disabled=true로 바꿨고, 사용자가 중단을 지시했다. 이후 사용자가 “조치한 건 다시 복구”를 명시하여 **동일 v38을 양OS 모두 disabled=false로 재활성화 완료**했다. 서버 read-back에서1.0.4/mandatory/100% 활성 확인, label/appVersion/mandatory/rollout/description/packageHash/uploadTime 불변이다. 앱1.0.4 전체나 다른label/Production을 끈 것이 아니다.
- 현재: PR19는release에 병합 유지, Staging v38은 다시활성,1.0.5 대상 재배포없음. 동료branch/코드는 손대지 않았다. Jira16881은 기존READY FOR QA에서 추가변경하지 않았다. 사용자 중단 지시는 활성화 복구 외에는 유지한다. 앱 개발자에게1.0.5 실제빌드 브랜치/커밋·원격반영 여부를 확인받은 뒤 그 기준에 우리2파일만 추가하는경로를 논의한다. 자동추가병합/재배포/QA/모니터링 금지.

## 사용자 실행 확인·QA 대기 — 2026-10-21

- 사용자가 기공소 앱1.0.5를 준비해 배포 후 앱이 실행되는 것을 확인했다고 보고했다. 이번 권한/cut-off 기능 자체를 검수한 것은 아니라고 명확히 구분했고, QA가 나오면 다시 전달하겠다고 정리·대기를 요청했다.
- 설치본 준비/앱 실행 확인은 사용자 보고 기준으로 기록하며, 이를 추가 작업을 막는 확인 요청으로 반복하지 않는다. 기능 QA 통과나 양OS별 검수 완료로 확대하지 않는다.
- 이전에 직접 확인한 Staging CodePush v38의 targetBinaryVersion은1.0.4다. 사용자가 보고한1.0.5 실행을 v38 OTA 수신/적용 증거로 간주하지 않으며,1.0.5 바이너리의 내장 소스 SHA도 이 턴에서 확인하지 않았다. 자동으로 대상 버전 변경·재배포·추가 조사를 하지 않는다. 필요 시 후속 QA에서 실제 내장 소스/적용 라벨을 구분한다.
- 이번에는 개인 기록만 갱신한다. 제품 코드·PR·배포·Jira/Slack/Figma·모니터링은 변경하지 않고 사용자 QA 결과를 기다린다. 기존 브랜치/worktree는 보존한다.

## 최신 전달 완료 — 2026-10-21 PR19 병합·Staging v38

- 사용자가 “기기적 문제 말고 코드적이나 배포적 문제없으면, 실기기 앱 버전은 알아서 맞추겠다”고 명시했다. 앞서 승인한 안전 시 병합·Staging CodePush를 재개했으며, 설치본 확인을 반복 승인 조건으로 두지 않는다. 이 지시는 이번 전달 범위에 한정한다.
- 새로 pull/fetch한 PR19는 기존 HEAD cd46b7cd/base a32acb02 그대로 OPEN/CLEAN/MERGEABLE, 새 리뷰·코멘트·스레드0이다. 독립 검토에서도 코드·병합을 막을 확정 문제0, 두 파일(+84/-9) 외 동료 코드/의존성/native 설정 변경0을 재확인했다. 기존 테스트를 불필요하게 반복하지 않았고 `yarn validate:versions`는 package/Android/Xcode 모두1.0.4로 통과했다.
- 2026-10-21 17:18:48 KST PR19를 expected head 확인 후 squash 병합했다. 대상 release/v1.0.5, merge b04be10111e70f20ec3c6151c521907009edd5df. 원격release와 검증된 QA HEAD의 전체tree 동일을 확인했다. main/develop 동기화·버전 변경·태그·스토어 배포는 하지 않았다.
- 병합 커밋을 detached checkout하여 양OS `revopush release-react`를 순차 실행했다. index.js/mandatory/Staging/targetBinaryVersion1.0.4/force는 기존 프로젝트 명령과 동일하며, Slack 쓰기 금지 때문에 알림 wrapper를 사용하지 않았다. source 전체 SHA/PR19를 description에 기록했다. 양OS Metro/Hermes 번들·업로드가 성공했다.
- 서버 history 재조회: **Dentlink-Lab-iOS Staging v38**, **Dentlink-Lab-Android Staging v38**, 모두1.0.4/active(isDisabled=false)/mandatory/rollout100%, description의 source b04be101… 일치. 이 결과는 OTA 배포 완료이며 기기 수신·재실행·기능 QA 완료는 아니다. 실제 설치본 버전/네이티브 구성은 사용자가 맞추기로 했다.
- Jira DL-16881을 Ready for Deploy → READY FOR QA로 상태만 변경했다. 댓글·본문·Slack 쓰기 없음. 전달 후 원래 QA/DL-16881@cd46b7c로 복귀해 clean·원격동일 및 release 전체tree 동일을 확인했고 branch/worktree는 보존했다. 추가 코드 변경은 없어 제품 새 커밋/푸시는 없다.
- 다음은 사용자의 설치본 준비와 QA 결과다. 웹 재배포·추가 QA·모니터링 없이 대기한다. 웹 번역 Sheet의 기존 별도 보류와 이번 앱 CodePush 완료는 구분한다. 아래 설치본 미확인으로 PR/CodePush 보류한 기록은 이전 상태다.

## 이전 대기 확정 — 2026-10-21

- 사용자가 최종 보고 후 정리·대기를 요청했다. PR19/QA 브랜치는 보존하고 추가 병합·CodePush·QA를 진행하지 않는다. 최신 native 설치본 확인 또는 새 사용자 요청이 오면 아래 호환성 확인 지점에서 재개한다.

## 최종 정리 — 2026-10-21 PR19 검토 완료·설치본 호환 확인 대기

- 사용자가 이후 요청에서 “앱개발자 검토가 필요하면 PR 유지, 영향이 작아 안전하면 병합 후 최종 버전 Staging CodePush”를 승인했다. 따라서 아래 오전의 PR까지만 경계는 이 조건부 범위에서 대체된다. Jira는 상태만 변경하며 댓글/본문은 쓰지 않는다.
- PR19 HEAD cd46b7c, base release/v1.0.5 a32acb02, OPEN/MERGEABLE 및 리뷰/스레드0을 재확인했다. 독립 검토에서 두 파일의403/1018 처리·현재 주문 메시지 식별·기존 WebView 공통 핸들러 유지에 확정 결함이 없었고, 이번 diff가 동료 QR/밀링/native 작업을 바꾸지 않음을 확인했다. 기존22tests/계약8건·타입 진단5→5 기록은 같은HEAD에 해당한다.
- **병합 안전성과 OTA 호환은 별개다.** 기반 release의 VisionCamera5/Nitro/Bluetooth native와 구형 설치본의 호환이 확인되지 않았다. 같은1.0.4 표시만으로 판정할 수 없어 사용자에게 최근 native 포함 설치본인지 질문했다. 확인 전 PR19를 유지하고 CodePush를 실행하지 않는다. 전체release를 구형develop/main으로 임의 변경하거나 동료 코드를 빼서 배포하지 않는다.
- 웹 대응 PR4747과 영문 Figma 복원 PR4750은 release에 병합했고 최종 stage 전달 PR4751도 병합했다. Lab 웹 배포 run39555735124 SUCCESS 및 공개 번들의 PM 국문/접근 제한 연결을 확인했다. 국문은 PM 지정 그대로, 영문은 Figma 기존 문구다. Jira DL-16881은 진행 중으로만 변경했고 댓글/본문은 쓰지 않았다. 마감 시 PR19 OPEN/MERGEABLE, checkout clean·원격 동일이다. 설치본 확인 질문은 미응답이며 오늘 앱 병합·CodePush·기기 QA는 실행하지 않았다. 웹 배포/접수 감사 전체 결과는 [권한관리 체크포인트](dentlink-permission-management.md)의 최상단 기록을 따른다.

## 이전 확정 — 2026-10-21 최신 동료 작업 보존·PR까지만

- 사용자가 CodePush 요청을 철회하고 **최신 동료 작업을 유지한 채 필요한 코드만 추가하여 PR까지만** 하도록 명시했다. 앱 업데이트/배포는 사용자 진행이다. 업로드·활성화·실제 QA는 하지 않았고 기존 배포 승인을 재사용하지 않는다.
- 최신 동료 QR/태블릿/Bluetooth 작업은 develop56cba674보다 release/v1.0.5 a32acb02에 더 반영되어 있다. 원래 QA/DL-16881@cd46b7c·PR19→release/v1.0.5를 유지하며 PR은 OPEN/2파일(+84/-9)이다. 중간에 develop 기준으로 만든 임시 feature/DL-16881은 푸시/새PR 없이 정리하고 원래 checkout으로 복귀했다.
- release 이름은1.0.5지만 package/native 버전은1.0.4이고, 기존 main보다 새로운 Nitro/카메라/Bluetooth native를 포함한다. Staging은 양OS v37/1.0.4이며 설치본 native 포함 여부는 미확인이다. 사용자 배포 시 native 호환을 고려해야 하며 이 세션에서 새 바이너리/CodePush를 자동 진행하지 않는다.
- 상세 호환성 근거와 치과앱 PR331 develop 병합 확인은 [권한관리 체크포인트](dentlink-permission-management.md)의 최신 확정 기록을 따른다.

## 현재 QA 작업 — 2026-10-21 cut-off 주문 접근 제한 PR19

- 사용자가 권한관리 2차 QA를 **release에서 새 QA 브랜치 → FE 코드 수정 → 커밋·푸시·PR**까지 승인했으며 실제 서버/화면/기기 QA와 배포는 제외했다.
- 기본 checkout `/Users/parkjongsun/Repository/dentlink-lab-app`은 현재 `QA/DL-16881`이다. 기준 `release/v1.0.5@a32acb02eea73c7771efa803a99709cf06a5e5a7`, HEAD/원격 `cd46b7cd2a4710d8690251620a40d773009475a0`, clean. 아래 main 단일 checkout 기록은 10/16 당시 이력이다.
- [PR19](https://github.com/Innvoaid/dentlink-lab-app/pull/19)는 OPEN/비Draft, `release/v1.0.5` 대상으로 자동화 후 다시 확인했다. `ae7c787`/`cd46b7c`, 2파일만 수정했다. 일반 feature의 develop 정책을 바꾼 것이 아니라 사용자 명시 release QA 요청이다.
- `GET /lab/orders/{id}`의 HTTP403/code1018만 인증 만료와 분리하여 세션을 유지하고 차단 WebView에 진입한다. 현재 주문에 대한 네이티브/웹 접근 거절 시 LinkTalk를 숨긴다. 웹 대응은 [dentlink-client PR4747](https://github.com/Innvoaid/dentlink-client/pull/4747)의 ORDER_DETAIL_ACCESS 메시지이며 별도 Office 앱 변경은 없다.
- 기존 Jest22개·임시 계약 검증8개·변경 lint/포맷/diff는 통과했다. 전체 타입 진단은 release의 기존5개 그대로, 신규0이며 전체 타입 통과나 실제 QA 완료를 뜻하지 않는다. 새 파일/의존성/native 설정은 추가하지 않았다.
- 병합·CodePush·스토어 전달·실기기 QA·CodeRabbit 후속 검토는 이번에 진행하지 않았다. 다음은 사용자 리뷰/병합 이후 승인된 전달·연동 QA다. 상세 계약·제외 범위와 검증은 [권한관리 체크포인트](dentlink-permission-management.md)의 2026-10-21 구현 기록을 따른다.

## 현재 로컬 상태 — 2026-10-16 출시 후 정리

- 기본 checkout은 `main / bb619010b25419b724a5f6acded6f5760bb9af15`, origin/main과 동일·clean이다.
  로컬 브랜치와 등록 worktree는 기본 main checkout 하나씩만 남았다.
- 이미 운영 전달된 DL-16652·번역 지침의 원격 브랜치 6개, 잔여 로컬 브랜치 3개와
  문서용 `dentlink-lab-app-i18n-release` worktree를 삭제했다. main·develop·release는 보존했다.
- 삭제 전 검증한 Git bundle과 manifest는 공용 Git 디렉터리의
  `codex-closeout/released-branch-cleanup-20261016/`에 있다. 자세한 삭제·보존 기준은
  [FE 정리 기록](dentlink-fe.md)을 따른다. 아래 날짜별 보존 상태는 당시 이력이다.

## 역할과 저장소 — 2026-10-06 사용자 확정

- 기공소 네이티브 앱의 정본이다. Office 앱은 별도 `dentlink-app`과
  [Office 체크포인트](dentlink-app.md)를 사용한다.
- 원격: https://github.com/Innvoaid/dentlink-lab-app
- 기본 checkout: `/Users/parkjongsun/Repository/dentlink-lab-app`, `main`.
- React Native·TypeScript Lab 전용 저장소다. `src/configs/constants/environment.ts`의
  `APP_SERVICE_TYPE=LAB`, 환자목록은 `/lab/patients/consolidate`를 호출한다.
- 신규 작업은 정확한 앱을 먼저 구분하고 제품별 branch·worktree·API·runtime·release를 확인한다.
  웹의 `origin/master` 전략이나 Office 설정을 그대로 적용하지 않는다.

## 앱 공통 작업 정책 — 2026-10-29 갱신

- [앱 온보딩·작업·배포 정본](dentlink-app-onboarding.md)을 함께 읽는다.
  사용자 정정으로 Office·Lab 모두 최신 `origin/main`에서 feature를 만들고 release에 통합한 뒤 main으로 병합한다. develop은 운용하지 않으며 CodePush마다 release를 새로 만들지 않는다.
- 정책 조사 당시 `release/v1.0.4 / cb585775ca21e27949e67758a5933139cfc567d8`에 #2·#3이 향해 있었다.
  이 release는 분리 전 트리라 당시 PR에 다른 작업이 섞여 있었다. 분리 전체를 필수 기반으로 보았던
  판단은 수정했다. 당시 명시 승인된 release 전달 정리는 요청한 변경만 옮기고 전체 diff·실제 의존성을 검증했다.
  현재 일반 신규 feature는 최신 main 기준이며, 이 과거 release 전달 이력을 일반 시작 기준으로 재사용하지 않는다.
  단순 MERGEABLE/CLEAN이나 레이아웃 차이를 범위/필수 통합 증거로 쓰지 않는다.
- 최신 번역 지침 전달은 문서 전용 #5이며 [전달 기록](dentlink-lab-app-i18n.md)을 따른다.
  온보딩 최초 조사 당시 제품 변경은 없었으며 아래 후속 사용자 승인 작업과 구분한다.

## 최종 종결 — 2026-10-12 사용자 앱 확인 완료·세션 보관

- 사용자가 앱 확인 완료와 전체 작업 종결을 요청했다. Lab 양OS Productionv13/1.0.4/active/mandatory/100%와
  main→develop15 사용자병합/전체tree동일의 전달 근거를 보존하며 필요한 앱 업무는 모두 끝났다.
- 웹 배포는 사용자 진행 중이고 root의 추가 배포 조회·실기기 QA·브랜치 동기화는 요청되지 않았다.
  Jira 완료 상태/댓글44407과 개인 기능 기록을 최종 정리한다.
- 전용 로컬 작업 복사본을 정리하고 새 요청 전 작업을 재개하지 않는다.
  상세 정리 결과와 복구 위치는 [DL-16652 최종 정본](dentlink-patient-list-design.md)을 따른다.

## 이전 완료 — 2026-10-12 Production v13·main → develop 최종 동기화

- 사용자 명시 요청으로 main bb619010 소스에서 iOS·Android Production CodePush를 각각 **v13**으로 업로드 후 활성화했다.
  바이너리1.0.4·mandatory·rollout100%·isDisabled=false를 각 서버 history로 확인했고 양 bundle hash는 Staging v36과 같다.
  iOS upload18:20:25/활성확인18:21:31, Android upload18:21:05/활성확인18:22:06 KST다.
- [PR #15 main → develop](https://github.com/Innvoaid/dentlink-lab-app/pull/15)를 생성·연결하고 자동화 후 base/diff를 확인했다.
  전체 diff1파일-21·merge-tree충돌0이며, 사용자 jongsunP 병합18:22:23 KST/56cba67454ea9f7c1ff028231c26df1568a87928을 확인했다.
  live main/develop의 전체 tree8bd4226ce43b5dc8108ba0762327e20fa443adbd가 동일·최종diff0이다. root가 병합하지 않았다.
- 요청된 운영 전달·동기화는 완료했다. 코드/native/API/번역/새binary 수정은 없고 제품 작업 복사본은 clean detachedbb619010이다.
  실제 운영 기기의 OTA 적용·재실행·화면/운영 건강은 별도 미검증이며 웹은 사용자 직접 배포다.
  이번 명시 요청을 공통 전달 정책 변경으로 확대하지 않는다. Jira44407/완료 상태와 [기능 정본](dentlink-patient-list-design.md)을 정리했다.

## 이전 완료 — 2026-10-12 총 주문 수 숨김·main Staging v36

- 사용자 요청으로 총수label/number/뒤구분선만 제거한1파일-21을 QA branch e6c4f89로 commit/push/PR13 전달했다.
  사용자병합으로release8eeac898, 이어 main PR14=bb619010으로 반영됐다. 우리Lab count/API/i18n은 보존했다.
- 사용자의 명시 요청대로 main bb619010의 검증QA동일tree·1.0.4/native/deps/entry보존을 확인하고
  양플랫폼 Staging CodePush를 실행했다. iOS **v36/18:03:16**, Android **v36/18:03:48** KST,
  CLIexit0+서버history에서1.0.4·active·mandatory·rollout100%·description/hash변경을 검증했다.
- 사용자가 앱 배포를 확인했다고 보고했다. root 실기기 OTA 적용/총수제거 화면 QA는 별도 미검증이다.
  worktree는 clean detachedmain이며 QA/source refs를 보존했다. Production/native/store/tag/main→develop추가작업은 없다.
- 앱 개발자 전달 흐름은 최신 온보딩의 참고·합의 대기 자료로 구분하며 이번 main배포 명시 권한과 혼용하지 않는다.
  웹은 최신사용자보고상배포진행중, 요청된 앱업무는 완료하고 새 요청 전 대기한다. [기능 정본](dentlink-patient-list-design.md).

## 이전 release → develop 동기화 — 2026-10-08

- 사용자 승인으로 [PR #9](https://github.com/Innvoaid/dentlink-lab-app/pull/9)을 생성했다.
  `release/v1.0.4 / 59e6a56cd39981c5c8e69166680794f8bf0f4593` → `develop`이며
  생성 당시 develop `96cc94a0` 대비 3커밋·22파일(+661/-153), native·package·lock 변경은 없다.
  기존 문서 #5·환자목록 #6·아이콘 QA #8의 release 반영 내용을 개발 기준으로 동기화한다.
- GitHub에서 `jongsunP`의 병합을 확인했다: 16:07:37 KST,
  merge commit `e6fec379adbac1e1753834caa436dc006866e760`.
  메인 세션은 PR 생성까지만 실행했으며 병합·추가 배포는 실행하지 않았다.
- 이후 작업은 별도 세션에서 진행한다는 사용자 지시에 따라 메인에서는 지침 정리만 마무리한다.
  이 동기화 준비에서 새 기능 QA·네이티브 빌드는 실행하지 않았으며 아래 Staging 배포·실기기 QA와 구분한다.

## DL-16652 현재 확인 — 2026-10-08 아이콘 수정 Staging v32 배포

- PR8은 사용자 병합으로 release/v1.0.4@59e6a56c에 반영됐다(15:59:08 KST).
  전체tree가 검증한 bb2df333과 동일하고 native/deps/버전1.0.4는 보존됐다.
- 승인된 양 플랫폼 Staging CodePush 재배포 완료: iOS **v32/16:01:35**, Android **v32/16:02:26** KST.
  서버 history에서 기존v31→v32·packageHash 변경·59e6a56 description·1.0.4·active·mandatory·100%를 확인했다.
- 기존 patient-list worktree는 clean detached59e6a56이며 QA branch/원격 source는 보존했다.
  Jira44342/READY FOR QA와 개인기록을 정리했고 Clinic/Production/native/store/tag·메인메시지는 추가 실행하지 않았다.
- 실제 Staging 앱의 v32 적용·재실행/NEW 회색14px 치아 표시는 아직 별도 확인이 필요하다.
  다음 시작점과 packageHash 근거는 [DL-16652 정본](dentlink-patient-list-design.md)을 따른다.

## 이전 확인 — 2026-10-08 검토 중 아이콘 수정 PR8

- 사용자 승인으로 Lab 카드 NEW에 최종 Figma 원본14px/#959595 치아를 적용했다.
  전용 SVG·export·NEW 매핑3파일(+11/-1)이며 공용 white teeth/기존 주문목록·native·deps는 보존했다.
- 최신 release/v1.0.4@f000ae2c에서 QA/lab/DL-16652-review-icon@bb2df333으로 준비·push했다.
  [PR8](https://github.com/Innvoaid/dentlink-lab-app/pull/8)은 같은 release 대상 OPEN/non-Draft/CLEAN/MERGEABLE,
  미해결리뷰0·사람승인0·autoMerge=null이다. PR 자동화 후 실제 base와 전체diff를 재확인했다.
- lint/format/export/버전·양플랫폼 배포용JS bundle·실제SVG transform과bundle색/치수 PASS,
  full typecheck는 전후기존오류5개 byte동일/신규0이다. 독립검토 blocker0·실제화면픽셀은미검증이다.
- Jira44342/READY FOR QA를 정리했다. PR병합·추가CodePush·새native/store·메인메시지는없다.
  현재 Staging v31은수정전이며 다음은 PR8 반영 후1.0.4 양플랫폼 Staging 재배포/실제NEW표시QA다.
  자세한 Figma/검증/전달 근거는 [DL-16652 정본](dentlink-patient-list-design.md)을 따른다.

## 이전 확인 — 2026-10-08 검토 중 아이콘 결함 조사

- 사용자 iOS Staging 실물 제보의 ‘검토 중’ NEW 아이콘 누락은 환자 카드의 흰 배경과
  SvgTeethFilled path 고정 white가 원인이다. root color를 SVG 변환/native renderer가 덮어쓰지 않는다.
  같은 카드 코드의 Android도 영향을 받는다. 다른 상태 SVG12개 확인에서 같은 white 대비 원인은 없다.
- Lab/Office 일반 주문목록은 보라색 원 위 white라 같은 문제가 없고 Office #318은 Remake만 변경했다.
  실제 양 제품 기기 화면은 사용자 확인과 구분한다. 이전 QA에서 NEW 실색 확인을 놓쳤다.
- 제품 수정/PR/배포/Jira는 아직 하지 않았다. Staging v31은 배포 완료지만 이 결함은 미수정이다.
  공용 teeth를 보존하고 Lab 환자 카드 범위에 한정해 앱 Figma 근거대로 보정하는 것이 다음 시작점이다.
  정본은 [DL-16652](dentlink-patient-list-design.md)다.

## 이전 확인 — 2026-10-08 Staging CodePush 양 플랫폼 배포

- 사용자 병합 #5=768814e1/15:21:32·#6=f000ae2c/15:22:06 KST를 확인했다.
  최신 release/v1.0.4@f000ae2c의 tree31a50be7은 기존 모의통합과 동일하며 소스 새 변경은 없다.
- 기존 patient-list worktree를 clean **detached f000ae2c**로 바꿔 사용자 승인 Staging 배포를 실행했다.
  feature55bc143·문서9e04b395·source/원격branches는 보존했다. 다음 코드작업 전 checkout을 다시 확인한다.
- **Dentlink-Lab-iOS Staging v31(15:25:36)**, **Dentlink-Lab-Android Staging v31(15:26:36)** 업로드 성공이다.
  서버 history로 대상1.0.4·활성·mandatory·rollout100%·description f000ae2c를 각각 검증했다.
  index.js·Hermes release bundle·플랫폼별 Staging 명령을 사용했고 Slack/Production/Development 호출은 없다.
- Jira44342/READY FOR QA 유지와 개인기록을 정리했다. 실제 Staging 설치본의 v31 OTA 적용/재실행·기능QA는
  아직 미검증이다. 상세 hash·확인경계·다음 시작점은 [DL-16652](dentlink-patient-list-design.md) 정본을 따른다.

## 이전 확인 — 2026-10-08 최신 릴리스 충돌 해결

- 밀링센터 #7 반영 후 release/v1.0.4@96cc94a0가 src 단독 구조로 바뀌었다. 사용자 승인으로
  기존 #6을 동기화한 HEAD55bc14377104b294a424d30a5fe135c946e2655d를 일반 push했다.
  최종 diff18파일(+579/-150)·behind0·clean/원격0/0이며 MERGEABLE/CLEAN이다.
- 승인14949c6의 카드/탭/조회/번역을 연결했고 최신 생성API·밀링·인증·캐시·navigation은 보존했다.
  밀링 Lab SVG2개를 유지하고 환자 전용 SvgPatientLabFilled를 추가했다. native/설정/deps/버전 변경0이다.
- 기존13테스트·scope lint/format·버전1.0.4·diff PASS, 양 플랫폼 index.js 배포용JS bundle 성공이다.
  최신release/feature fulltsc5오류·3228bytes 로그 byte 동일/신규0이며 전체통과가 아니다.
  이전 카드9개는 변경 전 icon mock이라 이번 재실행 제외다. 새 기기/native/OTA 검증은 하지 않았다.
- 문서 #5도9e04b395로 동기화해3파일(+72/-3)·CLEAN이다. 함께 모의통합 충돌0/21파일이며 순서독립이다.
  두PR의 미해결0·검사pending0·사람승인0, 실제merge/태그/CodePush/메인보고는없다.
  이전20파일/apps-lab 진입점은 당시 이력이며 최신 정본은 [DL-16652](dentlink-patient-list-design.md)다.

## 이전 확인 — 2026-10-08 분리 전 릴리스에서 기능만 전달

- [기능 PR #6](https://github.com/Innvoaid/dentlink-lab-app/pull/6)은 `release/v1.0.4 / cb585775`에서 직접
  시작한 `feature/lab/DL-16652-release / e3bf33567c5fde6e526e38b237d2b21f416b4476`이다.
  기존 환자목록 worktree를 재사용했고 source/origin clean·0/0, behind0/ahead1·20파일(+1037/-19)이다.
  분리·다른 기능·native·의존성·버전·설정 변경 없이 요청한 카드/API/번역/SVG/Remake만 옮겼다.
- 이 릴리스의 `apps/lab`·`shared` 구조와 Office 기존 환자 화면을 보존한다. Lab 전용 typed query·
  새 탭을 분기하고 최신 DEV Swagger에서 필요한 DTO/endpoint만 별도 생성했다.
  배포용 JS entry는 **`apps/lab/index.js`**이며 modern split `index.js` 증거와 혼용하지 않는다.
- renderer10·연결 흐름4·버전/immutable install/diff/변경 lint·format PASS, iOS/Android release-mode
  JS bundle 성공. 전체 Lab/Office 타입검사 각각 baseline/final6진단 동일·신규0이며 full pass가 아니다.
  독립 코드 리뷰 결함0·release/#5 모의통합 충돌0이다. 새 포트의 실제 기기·native build·OTA는 미실행이다.
- #6·독립 문서 #5는 OPEN/non-Draft/MERGEABLE/CLEAN, 올바른release·전체diff·자동화 완료·미해결0이다.
  대체된 #2·#3·#4는 CLOSED/미병합이다. foundation 병합은 불필요하며 옛 source branch는 보존했다.
  Jira44342와 PR본문을 최신 결과로 갱신했다. 실제 PR merge·태그·CodePush·메인 보고는 하지 않았다.
- 전체 정본·검증 한계·다음 시작점은 [DL-16652](dentlink-patient-list-design.md), 앱 전달 원칙은
  [SESSION_WORKFLOW](../SESSION_WORKFLOW.md#dentlink-app-release-and-delivery-policy)다.
  아래 실제 기기 결과는 이전14949c6에 대한 이력이며 새e3bf335 기기검증으로 계산하지 않는다.

## 이전 확인 — 2026-10-08 기반 통합 준비·기기 QA

- 리뷰전최종점검에서19파일전체코드/호출부추가검토·새확정결함0, 현재실행할준비잔여0을확인했다.
  merge-tree순차통합은충돌0·최종tree14949c6와동일이며실제refs/PR은미병합이다.
  PR#4/#2본문의검증/한계와Jira44342를갱신했고메인세션에는보고하지않았다.
- 최신 사용자 지시는 Lab 앱만 **리뷰 가능한 미병합 상태까지 완료**, 웹·Office 추가 처리와 메인세션 보고 제외다.
  이번 기능은 기존1.0.4 호환 CodePush 작업이며 새 release/버전/심사를 만들지 않는다.
- [기반 #4](https://github.com/Innvoaid/dentlink-lab-app/pull/4)는 기존분리 f332833 그대로6커밋·981파일→release/v1.0.4,
  [기능 #2](https://github.com/Innvoaid/dentlink-lab-app/pull/2)는 그 기반branch를 임시base로4커밋·19파일이다.
  둘다OPEN/non-Draft/MERGEABLE/CLEAN이며 실제merge·태그·OTA업로드/활성화는 하지 않았다.
  기반Merge commit→기능base를release로변경→19파일재확인 순서를 각 PR과 [작업 정본](dentlink-patient-list-design.md)에 기록했다.
- 새 버전 검사/두diff검사/기존 서비스·주문상세9테스트 통과. source14949c6 clean/원격동일·네이티브/의존성변경0이다.
  실제Release설치본OTA QA는 이후배포단계이며 Debug/Metro결과와 구분한다. Jira44342에 Lab 준비를 기록했다.

- PR #2는 OPEN/non-Draft/MERGEABLE/CLEAN, HEAD `14949c6afd`는 소스·원격 동일하며 새 제품 수정은 없다.
- DeviceHub 정상 입력이 회복돼 정식 cached Debug 앱 1.0.4(151)+최신 Metro를 own SE3/iOS 26.5에서
  확인했다. 실제 DEV 로그인·환자 770명/첫 페이지 10명·이름 검색 1명·recentOrderId 기반 상세 이동,
  WebView mounted/loading=false/errorPage=false까지 정상이다. 웹 상세 내부 조작은 별도다.
- 별도 iOS 합성 KO/EN에서 카드 343×248pt·목록 간격 14pt·내부 12pt·두 9자리 주문 수 보존,
  긴 라벨·생일 없음·Remake primary600·6개 상태를 확인했다. iOS pressed·지정 QA 그룹 ID 대조·
  실물 기기·배포 바이너리·최종 Android APK 재빌드는 미검증이며 이전 Android 증거와 구분한다.
- 공식 Sheet connector의 신규 6키/en·ko 12값은 현재 생성 파일과 모두 일치했다.
  CLI 403은 10월 6일 결과이며 오늘 CLI는 재실행하지 않았다. DEV는 새 API, STG는 이전 API다.
- PR 본문에 새 iOS 결과와 STG 선배포 조건을 반영했다. 전체 정본과 다음 시작점은
  [DL-16652](dentlink-patient-list-design.md)에 둔다. fixture/언어·own sim/Metro8088을 정리했고 .env 부재·
  Git clean/원격 동일·본문 readback/자동 검사 SUCCESS를 확인했다. 아래 DeviceHub 실패는 이전 확인 이력이다.

## DL-16652 최종 디자인 전달 — 2026-10-06~07 이력

- [PR #2](https://github.com/Innvoaid/dentlink-lab-app/pull/2), feature/DL-16652→develop,
  OPEN/non-draft/MERGEABLE/CLEAN 및 자동 제목/본문/라벨 검사 성공 확인.
- worktree `/Users/parkjongsun/Repository/dentlink-lab-app-patient-list`, base f33283339,
  Remake `0b7a94a288bcc1bdfbc26c1be3a2c4f9fff9cd8e` + 환자/API/i18n
  `5debbe0d3edd692fa96022db568b338e5fe08efb` + 최종 색상 `4f4e9c1` + 주문수 한줄 보정
  `14949c6afd77530852c166b317a667f4b30dd049`,4커밋·19파일. HEAD/원격 일치·clean·0/0 확인.
- 최종 카드의3정보줄·두 주문 수·생일 숨김·header Remake·상태/카테고리/의사·내부12px,
  실제 SVG 원본과 전역 Remake 배지3사용처를 반영했다. DEV 배포12필드와 최근 주문 이동을 연결했다.
- 23시 최신 Figma에서 문구/icon primary600을 확인해 공용 Remake를 최소 보정했다.
  실제375dp 기기에서 주문 수 라벨 두줄/긴EN 잘림을 발견해 환자 화면 전용으로 보정했다.
  한국어14px 한줄·343×248 카드/목록gap14를 유지하며 긴EN은 라벨만 말줄임하고 두9자리 숫자를 보존한다.
- 앱 번역 시트 양 영역314~319행에 신규6문구를 등록해 en/ko/registry를 생성했다.
  기존313행과 PM 이름/요청 상태를 보존했다. connector readback 및 승인 liveCSV283문구 검사 통과.
  CLI live check는 ADC scope403으로 실패했으며 시트 등록 실패와 구분한다.
- renderer10·변경 lint/Prettier/diff·최신 Android Metro bundle 통과. type4오류는 baseline/final SHA동일·신규0.
  fresh Android36 AVD와 기존 development APK+최신Metro에서 이전 system timeout을 재현하지 않았고
  정상 로그인·DEV763건 중10행 카드·검색1행·recentOrderId 기반 실제 주문 상세 이동/로딩을 확인했다.
  한국어 기본 실데이터와 긴문구/EN/9자리/Remake 기기 합성 fixture를 구분한다.
  최종 native APK 재빌드나 STG 통합 QA 완료로 표현하지 않는다. STG 실제 응답은10월7일00:36에도 이전 계약이다.
- 10월7일 잠금 버전 immutable deps·Ruby3.4.10/Bundler2.6.9/CocoaPods1.16.2와 독립 공식 index/cache로
  canonical deployment Pods를 설치했다(124dependencies/163Pods·lock byte동일·설정 hash 불변).
  정식 DentlinkLabDevelopment Debug simulator 빌드1.0.4(151) 성공 후 신규 SE3/iOS26.5에서 정상 설치·실행·
  Metro8088 연결·미인증 KO 알림 안내 렌더(375×667pt)를 확인했다. 제품 코드 수정은 필요하지 않았다.
- Xcode27 DeviceHub의 자동 제어 연결 실패/공식 simctl 입력 기능 부재로 iOS 실제 환자·검색·이동과
  합성 카드 UI는 미검증이다. 기존 Android 실제/합성 확인 결과와 구분하며 실제 기기도 연결0대다.
  비공식 입력/SDK/인증 우회 없이 own sim·Metro·본인 생성 root.env를 정리했고14949c6 clean/원격 동일하다.
  PR2 본문 검증 결과 갱신/readback·자동 검사 SUCCESS·artifact 연결까지 확인했다.
- 사용자 후속 승인으로 앱 PR까지 생성했다. merge/배포는 제외한다. 전체 정본은
  [DL-16652](dentlink-patient-list-design.md)이며 아래 초기 준비/번역 절차는 당시에 확인한 이력이다.

## 초기 로컬 준비 — 2026-10-06 (전달 전 이력)

- DL-16652 웹·기공소 앱 작업 요청으로 원격을 새로 clone했다. 기본 `main`은
  `f33283339d339b3c6d39fe2735a8420f2c1a5ae1`, `origin/main`과 동기화·clean이다.
- 조회 당시 `origin/develop`도 동일 HEAD다. 기존 앱 기능 기준에 맞춰 DL-16652를
  `origin/develop`에서 준비했으며 이후 기능 시작/전달 시 최신 base와 실제 PR 대상을 재확인한다.
- 작업 worktree: `/Users/parkjongsun/Repository/dentlink-lab-app-patient-list`.
  branch `feature/DL-16652`, 기준 대비 0/0·clean, upstream·원격 feature·PR 없음.
  기본 main과 기존 Office·권한관리 checkout을 변경하지 않았다.
- 의존성 설치·Metro·네이티브 빌드·시뮬레이터·실기기·테스트·배포는 아직 수행하지 않았다.
  Office 앱의 설치 앱·빌드 증거를 Lab 앱 검증으로 대체하지 않는다.

## 번역과 스프레드시트 작업 — 2026-10-06

- 승인된 Lab 앱 기능 구현에서 정적 UI 문구가 바뀌면 i18n과 운영 스프레드시트까지
  기본 작업 범위에 포함한다. 공통 정본은
  [SESSION_WORKFLOW.md](../SESSION_WORKFLOW.md#dentlink-lab-translation-work)다.
- 실제 절차는 저장소 `README.md`의 번역 동기화 (Lab), `package.json`,
  `scripts/sync-lab-i18n.js`, `scripts/lab-i18n-code-scanner.js`를 확인한다.
- 앱 시트는 `src/configs/i18n/index.ts`의 `LAB_I18N_SPREADSHEET_ID`를 따른다.
  확인 당시 기본값은 [기공소 앱 번역 시트](https://docs.google.com/spreadsheets/d/1ZnPl5a3P3dKtxDTadLX56aTmuJ58TrpZiRcXDexdLbw)이며
  `개발자 영역`·`비개발자 영역`을 함께 관리한다. 웹 Lab 번역 시트와 혼용하지 않는다.
- 신규 문구 절차: 실제 변경 문구·기존 key 대조 → `yarn i18n-google-sheet:dry-run`
  → 누락·충돌 확인 후 `yarn i18n-google-sheet`로 시트 반영 → PM 문구 확인
  → `yarn i18n`으로 `src/configs/i18n/locales/{en,ko}.ts`·`textRegistry.ts` 생성
  → `yarn i18n:check`와 변경 문구·화면 검증. 기존 문구 수정은 대응하는 시트 행과
  PM 검토 절차를 확인하며, 삭제는 다른 사용처가 없는지 먼저 대조한다.
- 새 문구 스캐너는 미커밋·미추적 `src` 변경의 일부 literal만 수집한다.
  `t(key, { defaultValue })` 또는 변수·Map 문구가 누락될 수 있으므로 실제 diff와
  시트 행을 직접 대조해 보완한다. 스캐너가 0개를 찾았다고 번역 완료로 판단하지 않는다.
- 생성은 `PM 확인여부=확인`인 행만 포함한다. 미확인 문구를 임의 승인하지 않으며
  새 key가 제외되어도 `i18n:check`가 성공할 수 있으므로 대상 문구의 생성 여부를 별도로 확인한다.
- iOS·Android 실행 명령의 자동 `i18n` 호출은 시트에서 리소스를 생성하는 단계다.
  코드의 신규 문구를 시트에 등록하거나 PM 확인을 대신하는 자동화는 아니다.
- 시트 편집 인증, PM 검토 또는 충돌 해결이 필요하면 해당 단계는 미완료로 남긴다.
  `yarn i18n`은 인증이 있을 때 시트의 정리·검수 상태도 갱신할 수 있으므로 결과를 확인한다.
  생성 리소스만 수동 변경한 상태를 시트 동기화 완료로 보고하지 않는다.
- 이번 확인에서는 제품 파일·시트를 수정하거나 번역 명령을 실행하지 않았다.

## 규칙과 다음 시작점

- 작업 checkout의 `AGENTS.md`를 읽고 선택한 release의 실제 구조와 Styled Components 규칙을 따른다.
  main/develop의 `src`와 이번 #6 release의 `apps/lab`·`shared`를 혼용하거나 구조 변경을 자동 포함하지 않는다.
- 작업 branch의 생성 모델은 직접 수정하지 않고 확인된 Swagger로 생성한다.
  #6의 Lab DTO는 `shared/models/LabPatientApi.ts`이며 기존 공통 모델 재생성으로 범위를 넓히지 않는다.
  백엔드 미완성 상태와 예정 계약·실제 연동 완료를 구분한다.
- 환경·서명·CodePush·스토어 배포는 별도 사용자 지시를 따른다.
- 환자목록의 첫 작업은 [DL-16652 정본](dentlink-patient-list-design.md)에서 이어간다.
  현재 #6 API 경로는 `shared/services/lab.service.ts`, query는 `shared/queries/useLabQueries.ts`,
  화면은 `shared/features/orderList/tabs/OrderLabPatientTabScreen.tsx`와
  `shared/features/orderList/components/OrderLabPatientListItem.tsx`다. 원래 Office 탭은 공통 wrapper가 유지한다.
