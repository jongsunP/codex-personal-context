# Dentlink 통합알림센터 — 현재 체크포인트

**12/21 DL-17535 마감** · 웹 #5056·치과앱 #385 병합, Jira 완료. 두 로컬 워크트리를 정리했다. #389는 미병합으로 종료한 제안이다. 후속 QA는 [FE 정리 기록](dentlink-fe.md)에서 배포 기준을 확인한다.

## 2026-12-18 · DL-17535 치과앱 릴리즈 노트 전달 완료

- [치과앱 2.2.7](https://innovaid.atlassian.net/projects/DL/versions/15348/tab/release-report-all-issues) 설명은 Jira 관리자 권한이 필요해 직접 수정하지 못했다. 사용자가 [Daniel의 요청](https://innovaidhq.slack.com/archives/C09613TBE5A/p1797561370217299)에 맞춰 ‘기존 주문 수정 및 보류 주문 옵션 변경·재제출 기능 지원’ 추가를 요청하고 종결했다. 실제 반영 여부는 미확인이며 추가 추적하지 않는다. 기공소앱은 주문 상세 개편이 이미 기재돼 있었다.

## 2026-12-17 · DL-17535 완료 확인

- Jira에서 [DL-17535](https://innovaid.atlassian.net/browse/DL-17535)와 상위 [DL-17527](https://innovaid.atlassian.net/browse/DL-17527) 모두 17:45 KST 완료 확인. 16:49 하위 카드 안내 이후 두 카드에 추가 댓글 없음. 아래 PM 답변 대기 기록은 종료한다.
- 사용자가 머지 후 개발·스테이징 배포와 전달을 마쳤다고 알렸다. 재검증 여부는 별도로 추정하지 않는다. 사용자 기준에 따라 완료로 종결하며 추가 확인·연락·예약 작업은 없다. 새 이슈가 접수되면 그때 재개한다.

## 2026-12-17 · DL-17535 릴리즈 반영 확인 및 대기

- 19:30 KST 사용자 머지 완료 안내 후 GitHub와 원격 릴리즈를 대조했다. DL-17535는 [치과앱 #385](https://github.com/Innvoaid/dentlink-app/pull/385) 6c5ec5d3와 [치과웹 #5056](https://github.com/Innvoaid/dentlink-client/pull/5056) e142f008a가 각 release/v2.2.7과 release/v1.97.0에 포함돼 있다. 보류 상단 Edit를 추가하는 #389는 미머지 종료 상태다.
- 직전까지 열려 있던 Joy의 [치과앱 #383](https://github.com/Innvoaid/dentlink-app/pull/383)은 18:15 KST에 release/v2.2.7로 머지됐다(4c937a10). 이번 스테이징에서 임시 처리했던 Android worklets-core 빌드 참조 제거 및 Media3 1.9.0 호환용 react-native-video 6.20.0 적용을 릴리즈에서 확인했다. 앞서 배포한 9c0ff8c4 스테이징과 구분한다. 이번에 새로 빌드·배포하거나 실기기 검증하지 않았다.
- [DL-17535](https://innovaid.atlassian.net/browse/DL-17535)는 17:16에 READY FOR QA 전환 확인. 이후 Jira 변경 없음. 사용자 요청대로 자동 확인 없이 대기한다. PM 답변이 오면 사용자가 공유한 주문·권한·설치본으로 본문 Review Order 제보를 이어서 확인한다.

## 2026-12-17 · DL-17535 웹·앱 및 PM 제보 재검토

- [Yoonie의 13:57 Slack 답글](https://innovaidhq.slack.com/archives/C0C651ZAX2A/p1797483459302769?thread_ts=1797482081.911899&cid=C0C651ZAX2A)은 **본문 Review Order가 보이지 않는다**고 명시했다. 상단 Edit로 해석했던 판단을 정정한다. 상단 버튼을 추가하는 #389는 이 제보를 해결하지 않으며 미머지 종료를 유지한다. [16:49 Frankie의 하위 Jira 답글](https://innovaid.atlassian.net/browse/DL-17535?focusedCommentId=45837)에서 Yoonie에게 일반 주문 조건과 앱 리메이크 제외를 설명하고 주문번호나 화면을 요청했다. 상위 45829와 하위 45830은 당시 상단 Edit 추가를 전제로 한 과거 기록이다. 이후 PM의 제보 주문·기기·권한·설치본 확인은 남았다.
- [Frankie가 Yoonie·Leo·Oli에게 공유한 iOS 영상](https://innovaidhq.slack.com/archives/C0C651ZAX2A/p1797482081911899)은 일반 보류 주문 7000013060의 목록 진입 → 11초 Review Order → 옵션 → Save Changes → 17초대 In Review를 보여 준다. PM과 동일 주문인지, 실제 알림 탭, 옵션 값 변화, 저장 뒤 주문 번호, 첨부 보존 및 Android 실기기까지 입증하지는 않는다. 이전 DEV 단일 크라운 교차 확인과 별개다. 새 QA 카드는 확인되지 않았다.
- [치과앱 #385](https://github.com/Innvoaid/dentlink-app/pull/385) 스테이징 9c0ff8c4 및 [웹 #5056](https://github.com/Innvoaid/dentlink-client/pull/5056) 기준 관련 Jest 앱 112건·웹 108건 통과. 앱 로컬 작업 폴더에 남은 #389의 버튼과 테스트는 배포본 파일로 대체해 검사했다. 스테이징 서명본 iOS 2.2.7(2)·Android 2.2.7(137, 12/17 13:24) 양쪽 번들에서 Review Order 확인. 웹 [스테이징 #739](https://github.com/Innvoaid/dentlink-client/actions/runs/49778356431) 성공본에 포함됐고 이후 #740은 별개 배포다. 기능 자체의 추가 머지·CodePush 근거는 없다. 앱은 리메이크·ISV·권한 제한 시 수정 버튼과 안내를 숨긴다. 웹은 권한 제한 시에도 보류 안내 문구는 보일 수 있다.
- [FE 재빌드 예고](https://innovaidhq.slack.com/archives/C09613TBE5A/p1797480225191669)는 확인했다. 스테이징 빌드에서만 처리한 Android 문제 두 건은 Joy의 [#383](https://github.com/Innvoaid/dentlink-app/pull/383)에도 각각 수정이 있다(eee8f96e 영상 라이브러리 6.20.0, 7304f9e1 worklets-core 참조 제거). [Daniel에게 리뷰 요청](https://innovaidhq.slack.com/archives/C09613TBE5A/p1797399457606159)했고 현재 release/v2.2.7에는 미머지다. 이번 임시 빌드와 차이를 따로 인계했다는 근거는 확인하지 못했다. 다음 정식 빌드 전에 반영 여부와 영상·카메라 동작을 확인한다. 이번 검토에서 제품·PR·배포 변경이나 Slack 발송은 없다.
- 17:16 KST 사용자 요청으로 DL-17527 하위 Frankie 담당 [DL-17535](https://innovaid.atlassian.net/browse/DL-17535)만 Ready for Deploy → READY FOR QA로 전환하고 재조회했다. 댓글 추가와 상위 카드 변경은 없었다. PM 답변이 오면 사용자가 다시 알려 주기로 했다. 자동 확인 없이 대기한다.

## 2026-12-17 · DL-17535 PM 전달 확인 및 사용자 재개 대기

- 16:49 KST [Frankie의 Jira 답글 45837](https://innovaid.atlassian.net/browse/DL-17535?focusedCommentId=45837)을 확인했다. 일반 주문의 수정 조건, 앱 리메이크 생성·수정 미지원과 버튼 숨김을 설명하고 Yoonie에게 주문번호 또는 상세 화면을 요청했다. **이 답글이 현재 기준이다.** 이전 45830의 보류 상단 Edit 추가는 채택하지 않았다. 16:51 확인 당시 추가 답변은 없었고 하위 카드는 Ready for Deploy였다. Jira·Slack은 조회만 했다.
- 사용자가 치과웹 배포 완료를 확인했다. 환경은 따로 명시하지 않았다. 치과웹 #5056(e142f008a)은 기존 주문 수정 시 납기 시각 보존 및 전용 WebView 정리다. 치과앱은 #385(6c5ec5d3)를 포함한 12/17 스테이징 iOS 2.2.7(2)·Android 2.2.7(137, 13:24) 배포본을 유지한다. 사용자가 별도 CodePush를 하지 않았고 이 건의 추가 CodePush는 필요 없다. #389는 미머지 종료했다.
- **대기** · PM 답변이 오면 사용자가 알려준다. 자동 조회·후속 배포는 하지 않는다. 재개 시 실제 주문 상태·권한·유형과 설치 빌드를 먼저 확인한다. 지원되는 일반 주문은 Draft·In Review에서 상단 Edit, Pending Order에서 본문 Review Order만 제공한다. In Progress는 수정할 수 없다. 앱에서 리메이크의 수정 버튼과 수정 안내는 숨기고 사유 조회는 유지한다. 제보 주문의 기기 재현은 미확인이다.
- 현재 두 전용 작업 폴더 모두 미커밋 변경 없음. 웹은 feat/DL-17535@93c99531d, 앱은 종료된 제안 feat/DL-17535-hold-edit@a6916856에 있다. 앱 동작을 다시 볼 때는 닫힌 제안 대신 배포본 9c0ff8c4 또는 최신 release/v2.2.7을 기준으로 삼는다.

## 2026-12-17 · DL-17535 치과웹 기준 유지 · 치과앱 #389 미머지 종료

- **16:42 KST** · 웹과 앱의 수정 경로를 맞추라는 사용자 의도에 따라 [치과앱 #389](https://github.com/Innvoaid/dentlink-app/pull/389)의 단일 변경을 다시 확인하고 닫았다. GitHub closed, merged=false 확인. 2.2.7에 이미 반영한 #385는 유지하며 추가 배포·CodePush는 없다. 작업 폴더에 남은 feat/DL-17535-hold-edit@a6916856은 종료된 제안이며 릴리즈 기준으로 쓰지 않는다.
- [기존 Jira 댓글 45830](https://innovaid.atlassian.net/browse/DL-17535?focusedCommentId=45830)은 채택하지 않은 보류 상단 Edit 변경을 설명하므로 실제 배포 동작과 다르다. 사용자에게 정정과 주문 상태 확인을 담은 PM 전달용 문안을 제공했다. Jira·Slack에 게시하거나 사용자 답글을 바꾸지 않았다. 일반 보류는 Review Order만, 리메이크는 앱에서 생성·수정과 수정 안내를 숨긴다. 사용자 재개 요청 전까지 대기한다.


- 사용자 기준은 치과웹의 상단 Edit와 본문 Review Order를 각각 같은 조건으로 구현하는 것이다. 앞서 상위 카드의 상단 수정 언급을 보류에도 적용해 앱에 추가 버튼을 넣은 판단과 #389 머지를 다음 단계로 안내한 내용을 정정한다.
- 치과웹 stage 06a8b5ae0·release/v1.97.0 c7fb74e46의 OrderDetailBoxTitleDesktop, OrderDetailBoxRequest, useOrderDetail과 치과앱 배포본 9c0ff8c4·릴리즈 cc236be8을 대조했다. 수정 권한이 있고 앱에서 지원하는 일반 주문 기준, 초안은 상단 Edit로 저장 단계(스캐너는 프로필), NEW는 Edit로 4단계, PENDING_ORDER는 본문 Review Order만 3단계로 연다. #385까지 반영한 현 배포본이 이 기준에 맞는다. 기존 모바일 미지원 유형은 별도다.
- 리메이크 추가 확인. 웹은 Edit Remake 및 보류 Review Order가 현재 차수의 리메이크 정보로 연결된다. 앱 주문 상세는 리메이크 생성·수정 미지원이며 isRemake 또는 remakeCount > 0이면 상단 수정과 본문 Review Order 및 클릭 안내를 숨기고 보류 사유는 유지한다. 이 경로에서는 미지원 팝업 함수를 호출하지 않는다. 2.2.7 배포 코드에 모의 데이터를 넣어 일반 진입과 알림 진입 각 34건(총 68건)을 검증했다. 리메이크 플래그·차수·둘 다, 인스타스마일 비전, 신규·초안·보류 및 권한 조건을 포함한다. 실기기 확인과 구분한다.
- 이전의 보류 주문 상단 Edit 추가 판단을 철회했다. 초안·신규의 Edit나 일반 보류의 Review Order까지 보이지 않는 경우에는 실제 주문 상태·권한과 확인한 빌드를 파악한다. 자동 조사는 중지 상태다.

## 2026-12-17 · DL-17535 보류 주문 상단 Edit 추가 · Ready for Deploy

- **16:30 세션 정리** · 사용자 지시로 기존 조사 시각은 모두 무효다. Codex 로컬 및 ChatGPT 예약을 확인했으며 해제할 항목이 없었다. 별도 재개 요청 전까지 자동 조사나 추적을 하지 않는다. 오늘 요청한 FE 구현·검증과 PR까지 완료했다. #389는 미머지, CodeRabbit 추가 지적 없음, Jira는 Ready for Deploy다. 13시대에 배포한 두 설치본에 보류 상단 Edit는 포함되지 않았다. 이후 승인 시 머지·스테이징 반영·실기기 QA를 구분한다. Android 재빌드 시 아래 임시 보완 이력을 먼저 확인한다.
- 2.2.7 스테이징 등록 후 [상위 카드의 QA 제보와 답글](https://innovaid.atlassian.net/browse/DL-17527?focusedCommentId=45829)을 확인했다. 배포본은 초안·신규에만 상단 Edit를 표시하고 일반 보류 주문은 본문 Review Order만 열었다. 치과웹도 같은 조건이다. 제보한 실주문의 ID와 권한은 확인하지 못했다.
- 치과앱 전용 경로 `~/Repository/dentlink-app-dl-17535/dentlink-app`의 `feat/DL-17535@a1d1f3f9`에서 OrderDetailActionButtons, OrderDetailApprovalRequestBox 테스트와 docs/migration/order-detail.md만 수정했다. 일반 보류 주문은 두 버튼 모두 동일 orderId와 reviewOrder로 3단계 옵션 → 4단계 재제출에 진입한다. 초안·신규와 권한·리메이크·InstaSmile Vision 제한을 유지했다. 웹·기공소는 변경하지 않았다.
- 기존 코드에서 보류 Edit 누락을 테스트로 재현했다. 수정 후 관련 Jest 5개 묶음 110건, ESLint, diff 검사 통과. 확장 검사에서 기존 화면 테스트의 linear-gradient 로딩 실패와 환자 메모·리메이크 표시 기대값 불일치, 타입 오류 21건은 변경 전과 동일하다.
- [담당 하위 카드 기록](https://innovaid.atlassian.net/browse/DL-17535?focusedCommentId=45830)과 Ready for Deploy 상태를 확인했다. 상위 댓글은 유지했다. 일반 주문 상단 Edit는 네이티브 전환 전 제공되던 기능이다. 보류 주문은 웹에서 Review Order로 수정했고, 네이티브 전환 당시 앱은 해당 버튼에 미지원 안내를 연결했다. 이번에는 같은 상단 버튼을 재사용했다.
- 사용자 승인 범위는 PR까지다. 앞선 #385가 스쿼시 머지되어 이전 커밋 12개가 다시 표시되는 것을 피하려고 기존 폴더에서 `origin/release/v2.2.7@9c0ff8c4` 기반 `feat/DL-17535-hold-edit`로 QA 변경만 분리했다. 원래 브랜치는 보존했다. `a6916856` 커밋·푸시 후 [치과앱 #389](https://github.com/Innvoaid/dentlink-app/pull/389)을 Ready for review로 열었다. 자동화 후 대상 2.2.7, 커밋 1개, 위 3개 파일(+29/−11)과 로컬 diff 일치 확인. Jira 제목이 웹을 포함하나 이번 PR은 치과앱만이다. 릴리즈 기준 110건과 린트 통과, 타입 진단 21건 동일.
- 12/17 15:02 [QA 추가 멘션](https://innovaid.atlassian.net/browse/DL-17535?focusedCommentId=45832)은 앱에서 여전히 버튼이 보이지 않는다는 확인 요청이다. 16:23 기준 상위 카드 후속 댓글이나 같은 내용의 신규 작업은 찾지 못했다. #389는 열려 있고 CodeRabbit의 수정 요청이 없다. 최신 릴리즈 `cc236be8`의 #390은 리메이크 디자인 보기 관련이다. 보류 주문 상단 Edit는 아직 릴리즈에 없어 제보와 맞는다. 주문 상태·권한이 적혀 있지 않아 초안·신규 주문의 문제로 단정하지 않는다. 제보가 초안·신규라면 주문 번호와 권한을 구분해 재확인한다.
- 12/17 16:29 추가 조사. 사용자 요청대로 새 QA 제보가 있으면 승인 범위 내에서 원인과 처리 가능 여부까지 확인하고, 별도 이상이나 필요한 정보만 보고한다. 15:02 제보의 두 Jira 카드·첨부와 연결된 Slack 논의에 주문 번호·상태·직원 권한·실제 설치 빌드는 없다. 오늘 업로드한 iOS 2.2.7(2) IPA와 Android 2.2.7(137) APK의 Hermes 번들에서 상단은 edit만 허용하고 본문은 reviewOrder를 사용하는 것을 각각 확인했다. 실제 주문 상세·헤더·본문·권한 코드에 모의 주문/계정/탐색을 연결해 배포 코드와 #389를 기본 진입 및 알림의 치과 활성화 경로로 각각 14조건씩 비교했다(총 56건 통과). 지원되는 일반 보류 주문은 본문만 → 상단과 본문 모두 같은 주문 옵션 진입, 초안·신규 Edit는 양쪽에서 노출, 미지원·담당 제한 유지. 제보 기기에서의 재현은 아니다. 추가 결함은 발견되지 않았다. 하위 카드 45830에 해당 FE 변경이 이미 기록되어 댓글을 중복하지 않았다. 초안·신규의 Edit나 보류 본문 Review Order까지 누락되었다면 별도 확인 대상이다.
- 머지·배포·CodePush는 하지 않았다. 아래 12/17 스테이징 두 빌드에는 이번 수정이 없다. 이후 별도 요청 시 리뷰·릴리즈 반영·배포 및 양 OS 실기기에서 두 진입점과 재제출 확인이 남았다.

## 2026-12-17 · DL-17535 치과앱 2.2.7 스테이징 재빌드 및 READY FOR QA

- 최종 요청은 치과앱 스테이징 양 OS만이다. 개발은 다른 작업이 진행 중이라 제외했다. [치과앱 #385](https://github.com/Innvoaid/dentlink-app/pull/385) `6c5ec5d3`와 네이티브 변경 #378을 모두 포함한 `origin/release/v2.2.7@9c0ff8c4`에서 빌드했다. 12/2 설치본은 네이티브 변경 전이다. 같은 2.2.7을 쓰는 구형 설치본과 호환되지 않을 수 있으므로 이후 CodePush도 수신 범위를 다시 확인한다.
- **iOS** · `yarn fastlane-ios:staging`으로 TestFlight 2.2.7(2) 등록. 13:12 KST Apple 접수 후 VALID·IN_BETA_TESTING 확인. 자동 서명이 개발 프로필을 요구해 이번에 한해 승인받은 임시 xcconfig로 DentlinkStaging 타깃에 기존 Match App Store 배포 프로필을 지정했다. 팀·앱 ID·서명 인증서와 권한을 대조했고 Pods는 기존 설정을 유지했다.
- **Android** · `yarn fastlane-android:staging`으로 Firebase 2.2.7(137) 등록. **12/17 13:24 KST** 빌드다. 12/2 빌드와 번호가 같다. 서명 검증 및 Firebase에서 받은 95,108,250바이트 APK의 SHA-256이 로컬 서명본과 일치함을 확인했다.
- **Android 한정 임시 보완** · 릴리즈 단독 빌드는 삭제된 react-native-worklets-core의 prefab 작업을 참조하고, react-native-video 6.19.2가 Media3 1.9.0과 맞지 않아 실패했다. 승인 범위에서 격리한 Gradle 설정으로 해당 작업 의존성만 제외했다. Media3 1.8.0은 CameraX가 쓰는 MediaMuxerCompat가 없어 배포하지 않았다. 최종 런타임은 1.9.0을 유지하고 이번 빌드의 ReactExoplayerView.java에 로컬 재생용 버퍼 인수, LoadControl.Parameters와 playerId를 적용했다. 두 문제는 원본 코드에 남아 있어 다음 릴리즈 빌드 전에 정식 수정·영상 재생 및 카메라 검증이 필요하다.
- **확인** · 버전 일치, 주문 수정·CodePush 관련 Jest 5묶음 92건 통과. 양쪽 서명 설치 파일에서 스테이징 ID, Hermes 98과 DL-17535에서 추가된 reviewOrder·editingSavedOrder 확인. [DL-17535](https://innovaid.atlassian.net/browse/DL-17535)는 Frankie 담당 DL-17527 하위 작업 확인 후 CHECK REQUEST → 진행 중 → Ready for Deploy → READY FOR QA 전환 및 재조회 완료. 댓글·상위 변경 없음.
- **재개** · 스테이징 최신 설치 후 일반 보류 주문 Review Order → 3단계 옵션 변경 → 4단계 재제출, 동일 주문 번호와 기존 첨부·납기 유지 여부를 실제 QA에서 확인한다. 이번 기기 수신·실행·주문 변경은 미검증이다. 개발·상용·CodePush·웹·기공소앱 배포와 Slack 발송은 없었다. 제품 커밋·푸시 없이 전용 폴더 `~/Repository/dentlink-app-dl-17535/dentlink-app`을 `feat/DL-17535@a1d1f3f9`로 복귀했다. 임시 서명 설정·키 연결·Gradle 및 영상 라이브러리 보완은 제거했다. Xcode가 생성한 이 폴더의 ignored .env는 스테이징 상태다. 다음 실행 전 대상 환경을 확인한다.

## 2026-12-15 · DL-17535 치과앱 2.2.7 환경별 CodePush 호환성

- **최종 결정은 배포 보류다.** 사용자는 재빌드를 제외하고 다른 사용자의 앱에 영향이 없을 때만 반영하기를 원했다. 현재 치과앱 스크립트는 같은 환경·OS의 2.2.7에 필수 업데이트를 보내므로 본인 기기나 최신 빌드만 선택할 수 없다. 오늘 Android 개발용 빌드에는 이미 수정 코드가 있다. 개발·스테이징 모두 CodePush와 재빌드를 실행하지 않았고 추가 요청까지 대기한다.
- 치과앱 Staging과 Development는 별도 배포 대상이다. 배포 스크립트는 환경별로 iOS와 Android에 현재 앱 버전을 지정한다. #385 자체는 JS 변경이지만, [#378](https://github.com/Innvoaid/dentlink-app/pull/378)에서 RN 0.82.1 → 0.87.1, Hermes 및 Nitro 등 네이티브 의존성이 바뀌었다. 같은 2.2.7로 구분되는 이전 설치본에도 최신 번들을 보내면 실행 오류 위험이 있다.
- **스테이징**은 12/2 iOS TestFlight 2.2.7(1)·Android Firebase 2.2.7(137)이다. Android APK의 기존 번들은 0.82.1, Hermes 바이트코드 96이며 Nitro 라이브러리와 DL-17535 수정 코드가 없다. iOS는 업로드 일자와 릴리즈 의존성 차이를 확인했으며 설치 파일 내부는 확인하지 않았다. 양 OS 모두 최신 릴리즈를 포함해 다시 빌드·배포하는 것을 권장한다.
- **개발**은 12/15 Android 16:02 KST Firebase 2.2.7(137) APK에서 0.87.1·Hermes 바이트코드 98·Nitro 라이브러리와 DL-17535의 reviewOrder, editingSavedOrder 및 보류 해제 문구를 확인했다. 같은 137인 12/2 빌드와 구분한다. iOS 16:04 KST TestFlight 2.2.7(2)는 등록만 확인했고 변경 포함 여부는 미확인이다. 개발용 최신 CodePush는 양 OS 12/7의 2.2.6 대상 v164다.
- 등록된 빌드와 사용자 설치 여부는 별개다. 배포나 설정 변경은 하지 않았다. 재개 시 개발 iOS 빌드 출처와 기존 동버전 설치본 호환성을 먼저 확인한다.

## 2026-12-15 · DL-17535 치과앱 스테이징 미배포 확인

- [치과앱 #385](https://github.com/Innvoaid/dentlink-app/pull/385)는 12/14 17:36 KST에 `release/v2.2.7`에 머지됐다. `6c5ec5d3`은 조회 시점 릴리즈 최신 커밋 `199beeec`에 포함된다.
- Office Staging의 최신 Revopush는 12/7의 2.2.6 대상 iOS v367·Android v366이다. 최신 설치 빌드는 두 OS 모두 12/2의 2.2.7로 iOS TestFlight 빌드 1, Android Firebase 빌드 137이다. 양쪽 경로 모두 DL-17535 반영 전이다.
- 치과앱만 조회했다. 배포·기기 확인은 하지 않았다. 별도 요청 시 최신 릴리즈와 스테이징 이력, 설치 빌드 호환성을 다시 확인한다.

## 2026-12-14 · DL-17535 웹·치과앱 릴리즈 머지 완료 후 대기

- 사용자가 두 PR을 직접 머지했고 GitHub에서 모두 MERGED로 확인했다. [치과웹 #5056](https://github.com/Innvoaid/dentlink-client/pull/5056)은 `release/v1.97.0`에 `e142f008`, [치과앱 #385](https://github.com/Innvoaid/dentlink-app/pull/385)는 `release/v2.2.7`에 `6c5ec5d3`으로 반영됐다.
- 앱 최종 변경 `a1d1f3f9`까지 CodeRabbit 검토 완료. 기존 4건 모두 해결, 추가 지적 0건. 기공소앱은 별도 작업이다.
- 사용자의 대기 지시로 종료한다. 이번 머지로 실기기 QA 완료나 배포를 판단하지 않는다. QA 이슈나 배포 요청이 오면 해당 제품의 릴리즈 반영분부터 재개한다. 그전까지 추가 작업이나 모니터링은 하지 않는다.

## 2026-12-14 · DL-17535 치과앱 주문 수정 전 상태·담당자 확인

- [치과앱 #385](https://github.com/Innvoaid/dentlink-app/pull/385)에서 `f651c033` 리뷰의 [보류 상태 재조회](https://github.com/Innvoaid/dentlink-app/pull/385#discussion_r4909885123)와 [담당자 변경 시 조기 종료](https://github.com/Innvoaid/dentlink-app/pull/385#discussion_r4909885138)를 재현하고 `a1d1f3f9`로 수정·푸시했다. 주문 번호로 직접 연 보류 주문도 최신 응답을 기다리고, 보류 해제·미지원·조회 실패 시 편집을 막는다. 진입 후 권한 회수 시 종료와 링크에서 미리 조회한 초안 재사용은 유지한다.
- 실제 TanStack Query와 지연된 모의 응답으로 수정 전 4건 실패를 확인했다. 수정 후 관련 Jest 7개 묶음 140건, 변경 파일 ESLint 통과. 전체 타입 오류 21건은 수정 전과 동일하다. 실서버·기기 재검증은 하지 않았다.
- 기존 2건과 이번 2건 모두 답변·해결, 미해결 0건. 마감 시 `release/v2.2.7` 대상 OPEN, 최신 커밋 재리뷰 진행 중이며 동료 승인이 필요하다. 웹은 사용자가 머지했고 앱도 사용자가 직접 머지할 계획이다. 다음 요청 시 앱 최신 커밋 리뷰와 승인 상태부터 확인한다. 머지·배포는 실행하지 않았다.

## 2026-12-14 · DL-17535 CodeRabbit 후속 리뷰

- [치과웹 #5056](https://github.com/Innvoaid/dentlink-client/pull/5056)은 동료 승인 후 `release/v1.97.0`에 머지된 것을 GitHub에서 확인했다. CodeRabbit 지적 0건. 이번 작업에서 웹 코드 변경이나 머지·배포는 하지 않았다.
- [치과앱 #385](https://github.com/Innvoaid/dentlink-app/pull/385)에서 [후속 지적](https://github.com/Innvoaid/dentlink-app/pull/385#discussion_r4909651060)을 재현하고 `f651c033`으로 수정·푸시했다. 주문 번호만 전달된 보류 주문도 Review Order처럼 옵션(3단계)에서 열리고 추가정보(4단계)에서 뒤로 가면 옵션으로 돌아간다. 편집 중 보류 해제 시 종료하며 직접 진입 후 제출하면 같은 주문 상세로 이동한다. 기존 Edit·유형·권한 제한을 유지했다.
- 변경 전 직접 진입 테스트 3건 실패, 수정 후 관련 Jest 7개 묶음 133건 및 변경 파일 ESLint 통과. 전체 타입 오류 21건은 수정 전과 동일하다. 기기 재검증은 하지 않았다.
- 마감 시 두 PR 미해결 스레드 0건. 앱은 `release/v2.2.7` 대상 OPEN 상태로 기존 지적 2건 모두 해결했으며, CodeRabbit 검토 확인 범위는 `17c7280a`까지다. 다음 요청 시 앱 최신 커밋 리뷰와 동료 승인을 확인한다. 실기기 QA·앱 머지·배포는 별도다.

## 2026-12-14 · DL-17535 CodeRabbit 리뷰 처리

- [치과웹 #5056](https://github.com/Innvoaid/dentlink-client/pull/5056) → `release/v1.97.0`. `93c99531d`에서 CodeRabbit 수정 요청 0건, 동료 승인 확인. 웹 저장소의 기존 `reviews.guidelines` 설정 경고는 PR 변경 범위 밖이다.
- [치과앱 #385](https://github.com/Innvoaid/dentlink-app/pull/385) → `release/v2.2.7`. 주문 번호만 전달된 보류 주문도 상세와 같은 수정 유형·권한 검사를 거치도록 `OrderScreen`과 회귀 테스트를 수정해 `17c7280a`로 푸시했다. InstaSmile Vision 분류·상품명과 리메이크 여부·횟수 4건을 재현하고 수정 후 검증했다. 기존 정상 진입과 권한·탐색 포함 7개 묶음 131건 및 변경 파일 ESLint 통과. 전체 타입 오류 21건은 수정 전과 동일하다. 이번 확인은 자동 테스트와 코드 검토로 진행했다.
- [기존 앱 지적 1건](https://github.com/Innvoaid/dentlink-app/pull/385#discussion_r4909401965)은 CodeRabbit의 수정 반영 표시와 답변·해결을 확인했다. 마감 시 두 PR 모두 미해결 스레드 0건, OPEN·MERGEABLE. 앱 새 커밋의 재리뷰는 진행 중이었고 동료 승인이 필요했다. 실기기 QA와 머지·배포는 별도다. 사용자 후속 요청 시 해당 PR에서 재개한다.

## 2026-12-14 · DL-17535 릴리즈 PR 두 건 리뷰 대기

- 12/10에 기록한 릴리즈 머지 완료를 정정한다. GitHub에서 확인한 이전 Draft #5012·#375는 12/8 미병합 종료됐고 후속 구현은 로컬에 남아 있었다. 12/14 두 제품의 기존 `feat/DL-17535`에 커밋·푸시하고 아래 PR을 열었다. 자동 설정 이후에도 두 건 모두 일반 PR, OPEN·MERGEABLE이며 자동 머지는 꺼져 있다. [Jira 정정 댓글 45646](https://innovaid.atlassian.net/browse/DL-17535?focusedCommentId=45646) · Ready for Deploy.
- [치과웹 #5056](https://github.com/Innvoaid/dentlink-client/pull/5056) → `release/v1.97.0`. `0cc32e66b`에서 기존 납기 보존과 주문 전용 WebView 정리, `93c99531d`에서 린트가 지적한 모달 닫기 함수 초기값 수정. PR 20개 파일. 주문 관련 Jest 22개 묶음 257개 통과, 타입 및 푸시 훅 통과(린트 경고 있음). E2E 가드 NO_IMPACT, 실서버 E2E 미실행.
- [치과앱 #385](https://github.com/Innvoaid/dentlink-app/pull/385) → `release/v2.2.7`. 이 릴리즈에는 이미 네이티브 주문 상세가 있다. `70f13121`에서 Edit와 일반 보류 주문의 Review Order → 3단계 옵션 → 4단계 재제출을 복원했다. `1341dfd3`에서 릴리즈를 작업 브랜치에 통합하고 결제·도움말의 공통 WebView 타입을 보존했다. PR 15개 파일. 릴리즈 의존성으로 테스트 77개 통과, 변경 파일 ESLint 오류 0·경고 5. 전체 타입 오류 21건은 동일 의존성으로 릴리즈 원본을 대조해 진단 전문 일치를 확인했다.
- 원격과 로컬 HEAD 및 PR 파일 목록이 일치하고 두 작업본 모두 깨끗하다. 리뷰·실기기 QA, 각 릴리즈 머지와 배포는 남아 있다. QA에서는 iOS·Android 교차 재제출, 첨부·납기·PVS 픽업 및 복수 상품을 확인한다. 사용자 요청 시 해당 PR에서 재개한다.

## 2026-12-10 · DL-17535 FE 구현 종료, QA·배포 대기 (머지 기록은 12/14 정정)

- 치과앱과 치과웹은 합의한 수정 범위의 구현을 마쳤다. 사용자가 릴리즈 머지를 완료했고 개발 서버에서 직접 테스트 중이다. 현재 확인된 추가 FE 구현 항목은 없다.
- 치과앱은 수정 권한이 있는 일반 보류 주문에서만 지원 유형에 따라 Review Order를 표시한다. 리메이크 주문은 생성·수정을 지원하지 않으며 상세·이력은 조회할 수 있다. DEV iOS 보류 주문에서 수정 권한이 있고 리메이크 3회인 경우 버튼이 숨겨지는 것을 확인했다. 별도 개발 중인 기공소앱도 리메이크 생성·수정을 제공하지 않으며 보류 해제는 상태 변경에서 처리한다. [최종 Jira 댓글](https://innovaid.atlassian.net/browse/DL-17535?focusedCommentId=45582) · [Slack 원문](https://innovaidhq.slack.com/archives/C09613TBE5A/p1796871418820169)
- 전용 iPhone 17 Pro Max, Android Medium_Phone(5564), Metro 8135, 치과웹 3535 및 외부 Terminal 창 3개를 종료했다. 다른 세션의 기기·Terminal·Metro 8082는 계속 실행 중임을 확인했다.
- 재개는 사용자가 QA 이슈나 운영 배포를 요청할 때다. 최종 iOS·Android 실기기 교차 검증, PVS 픽업·복수 상품 케이스의 결과는 아직 보고되지 않았다.

## 2026-12-10 · DL-17535 릴리즈 머지 후 개발 서버 QA 진행 중

사용자가 릴리즈 머지를 완료했고, 개발 서버에 올라간 버전으로 직접 테스트 중이라고 공유했다. QA 결과는 확인 중이며 배포는 추후 사용자 결정에 따른다. 아래 로컬 브랜치·PR 상태는 머지 소식 이전 인계 시점의 기록이다.

## 2026-12-10 · DL-17535 치과앱·치과웹 구현 완료, 실기기 QA 대기

- **치과앱** — 기존 네이티브 주문폼을 재사용한다. 상단 Edit는 일반 초안의 저장 단계 또는 NEW의 추가정보(4단계)를 열고, 일반 보류 주문의 Review Order는 같은 주문의 옵션(3단계) → 추가정보(4단계) → 재제출로 연결한다. 최신 주문과 담당 권한을 확인하며 리메이크·InstaSmile Vision은 기존 모바일 제한을 적용한다.
- **치과웹** — 기존 웹 수정 경로를 유지하고, 일반 NEW·보류 주문에서 납기를 바꾸지 않았을 때 기존 치과 현지 시각을 보존한다. 앱·웹 모두 옛 주문 상세/폼 전용 WebView 처리를 정리했다. 결제·도움말의 공통 WebView와 기공소 제품은 별도다. 앱 팀 문서 `docs/migration/order-detail.md`의 OD-014·OD-060·Q9에 후속 동작을 반영했다.
- **확인한 범위** — 최종 핵심 Jest 치과앱 77개, 치과웹 101개 통과. 웹 타입 검사 통과. 앱 확대 검사에서 15/17개 묶음 통과. 헤더의 환자 메모·리메이크 표시 기대값과 상세 화면 테스트의 네이티브 의존성 로드 실패는 기준 main에도 동일했다. 앱 타입 진단 20건도 기준 main과 동일했다. 이전 DEV 교차 검증에서는 단일 디지털 크라운 9000010198·9000010199에서 웹·앱 재조회 시 기존 주문 번호, 변경 색상, 비교한 옵션·첨부·메모·납기 및 `NEW / REVISION_COMPLETED`를 확인했다. 이 결과는 최종 코드의 실기기 검증과 구별한다.
- **소스와 PR** — 기존 `feat/DL-17535` 두 워크트리에 후속 변경이 로컬로 있다. 앱 `/Users/parkjongsun/Repository/dentlink-app-dl-17535/dentlink-app`는 HEAD `0358e1ab`, 병합 중인 main `a29d84bc`다. 웹 `/Users/parkjongsun/Repository/dentlink-client-dl-17535/dentlink-client`는 HEAD `2fdc52167`, 병합 중인 master `d77c0b80d`다. 미해결 Git 충돌은 없다. 앱의 새 WebView 회귀 테스트는 아직 untracked다. 이전 [치과앱 #375](https://github.com/Innvoaid/dentlink-app/pull/375)·[치과웹 #5012](https://github.com/Innvoaid/dentlink-client/pull/5012)는 12/8 미병합 종료됐고 후속 변경을 담지 않는다.
- **Jira** — Frankie의 [DL-17535](https://innovaid.atlassian.net/browse/DL-17535)는 치과앱·치과웹 수정 범위로 제목·본문을 보완하고 개발 완료 전이 `Ready for Deploy`를 적용했다. 검증 범위와 남은 작업은 [댓글 45580](https://innovaid.atlassian.net/browse/DL-17535?focusedCommentId=45580)에 기록했다. 상위 DL-17527은 참고용이며 릴리즈 번호는 미지정이다.
- **직접 확인 환경** — 12/10 인계 시점에 macOS Terminal에서 치과앱 Metro 8135, Android Medium_Phone(5564), 치과웹 3535를 각각 실행했다. iPhone 17 Pro Max와 Android의 Metro 연결, Android의 기존 주문 9000010105 상세(In Review) 복귀를 확인했다. 외부 Terminal 소유를 확인했고 Codex 종료 시험은 수행하지 않았다. 사용자가 직접 확인한 뒤 재개를 요청할 때까지 대기한다.
- **재개 지점** — 최종 코드로 iOS·Android 실기기에서 Edit, 보류 알림 → Review Order → 옵션 한 개 수정 → 재제출 → 웹·앱 재조회를 확인한다. 같은 주문 번호·상태와 기존 옵션·첨부·메모·납기, PVS 픽업 유지/변경, 복수 상품·케이스를 대조한다. 이번 변경의 제품 커밋·푸시·PR과 다음 릴리즈 통합·배포는 사용자 결정 후 진행한다.

## 2026-12-04 · 푸시 수신 계정과 로그인 계정 불일치 검토 · 보류

- **현재 동작.** 치과앱·기공소앱은 푸시를 누르면 현재 로그인 계정으로 읽음 처리와 화면 이동을 시도한다. 푸시 수신자의 계정 ID를 대조하지 않아, 두 사용자가 그룹 B에 함께 속한 경우 사용자 2에게 온 푸시가 사용자 1의 로그인 상태에서 열릴 수 있다. 서버에 두 계정이 같은 기기로 등록됐는지, 실제 오수신이 있었는지는 미확인이다. [치과앱](https://github.com/Innvoaid/dentlink-app/blob/1a5e6b463213c9518a8b796c945b69780a25cc87/src/configs/utils/fcmHandler.ts#L825-L839) · [기공소앱](https://github.com/Innvoaid/dentlink-lab-app/blob/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/configs/utils/fcmHandler.ts#L848-L863)
- **추후 대응안.** BE가 푸시 데이터에 수신자 ID(예: `recipientUserId`)를 보내고 양앱이 읽음 처리·이동 전에 로그인 ID와 비교한다. 불일치하면 둘 다 건너뛴다. 구현 범위는 작은 편이며, 재개 시 기존 ID 없는 푸시의 호환성과 앱 실행·백그라운드·종료 상태를 확인한다. 기기에 알림이 도착하는 것 자체를 막으려면 서버의 기기·계정 등록 및 해제 정책도 별도로 확인한다.
- **결정.** 검토 내용만 보존한다. 구현과 후속 조사는 사용자 재개 요청까지 보류한다.

## 2026-12-04 · DL-17535 CodeRabbit 리뷰 처리 후 대기

- 12/4 최종 확인. 웹 `2fdc52167`과 치과앱 `0358e1ab` 모두 CodeRabbit의 검토 완료 커밋이 현재 PR head와 일치했다. 신규 수정 요청 및 미해결 의견은 양쪽 모두 0건이다. 치과앱의 기존 세 스레드는 모두 해결됐다. [웹 리뷰](https://github.com/Innvoaid/dentlink-client/pull/5012#issuecomment-7371911405) · [치과앱 재리뷰](https://github.com/Innvoaid/dentlink-app/pull/375#issuecomment-7399738938)
- 웹 [#5012](https://github.com/Innvoaid/dentlink-client/pull/5012)은 수정 지적 0건, master 기준 Draft이며 head는 `2fdc52167`이다.
- 치과앱 [#375](https://github.com/Innvoaid/dentlink-app/pull/375)은 지적 3건을 수정해 같은 브랜치에 푸시했다. `9d95f1d2`에서 선택된 분기의 누락된 필수 옵션만 복원한다. `0358e1ab`에서 옵션 편집 중 보류가 풀리면 상세로 복귀하고, 픽업 예약 변경·취소 후 추가정보로 재진입하면 납기를 다시 선택하게 했다. 각 스레드에 근거를 답변했고 최종 조회 시 미해결 0건, main 기준 Draft다.
- 주문 화면·옵션·권한 관련 Jest 62개 통과. 별도 컴포넌트 검사에서 API 응답을 모의해 픽업 유지·변경·취소 3개 시나리오를 통과했다. 변경 파일 ESLint 오류 0건, 앱 전체 타입 검사는 기존 7건으로 실패했다.
- 다음 릴리즈 전 iOS·Android 실기기에서 핵심 경로와 PVS 픽업·복수 상품/케이스 QA를 진행할 예정이다. 이번 리뷰에서 실기기나 DEV 주문 재제출은 실행하지 않았다. 두 PR은 코드 확인용으로 열어 두고 사용자 재개 지시를 기다린다.

## 2026-12-03 · DL-17535 보류 주문 수정 구현·DEV 검증

- **대기 결정(12/3)** 사용자가 재개를 요청할 때까지 코드 확인용 Draft PR을 유지한다. 현시점에 추가 코드 재검토·전수조사는 계획하지 않는다. 기공소는 DEV에서 주문을 보류하는 테스트 역할이다.
- **재개 지점** 단일 디지털 크라운 주문의 옵션 수정·재제출과 웹↔치과앱 재조회는 DEV에서 확인했다. 다음 릴리즈 전 iOS·Android 실기기로 핵심 경로를 확인하고, PVS 픽업과 복수 상품·케이스 주문에서 변경한 옵션과 기존 값 보존을 검증한다.

- 작업 채팅 `01a23a50-f4eb-7850-a2eb-8e9bbf7ba980`, 사무실 Mac. 다음 릴리즈 대상. 현재 PR은 코드 확인용 Draft이며 릴리즈 통합과 배포는 별도 결정.
- 양쪽 브랜치는 `feat/DL-17535`. 웹 `/Users/parkjongsun/Repository/dentlink-client-dl-17535/dentlink-client` (master `63be5b99e`), 치과앱 `/Users/parkjongsun/Repository/dentlink-app-dl-17535/dentlink-app` (main `1a5e6b46`). 두 checkout 연결, 채팅 기본 경로는 치과앱. 허용된 로컬 env 계승 확인.
- Frankie 하위 DL-17535 진행 중. 상위 DL-17527에는 변경 없음. 양쪽 제품 변경은 각 원격 작업 브랜치에 보관.
- 신버전 치과앱의 일반 보류 주문 Review Order는 기존 ID의 네이티브 옵션 단계로 진입한다. 최초 진입 때 최신 상세·담당 권한을 확인하고, 옵션 저장 후 상세를 재조회해 메모·파일 등 저장 응답에서 생략되는 값을 복원한다. 기존 치과 현지 납기와 저장 옵션을 유지한다. 일반 웹·구버전 앱의 기존 경로, 상단 Edit·리메이크와 미지원 정책을 보존.
- 실제 DEV에서 WEB 최초 제출 주문 9000010198(테스트 API 생성·첨부·제출) → 기공소 보류 → iPhone 17 Pro의 주문 상세 딥링크 → Review Order → 색상 A2→A3 → 재제출. 웹 계정 재조회에서 같은 ID, NEW / REVISION_COMPLETED, 재료·스테이닝·치아·첨부 22722·메모·치과 현지 납기(2027-01-11 21:00) 일치. 1차 QA에서 옵션 저장 응답의 메모 누락 발견, 수정 후 같은 데이터로 재검증.
- DEV Android Dentlink_API_36에서 9000010199(API로 작성한 초안)를 네이티브로 처음 제출 → 기공소 보류 → 홈 알림 → Review Order → 색상 A2→A3 → 재제출. 동일 ID, NEW / REVISION_COMPLETED, 기타 확인 필드 일치. 최초 환자·상품 입력은 API, 기공소 보류는 기공소 DEV 역할 API. 실물 기기 및 운영 배포 없이 시뮬레이터·에뮬레이터 검증. 웹 localhost:3535, 앱 Metro 8135, QA WebView 주소 임시 설정은 제품 소스에서 제거.
- 백엔드 develop 33de7dc9에서 orderClient는 DRAFT 최초 제출 시 설정하며 수정 제출에서 최초 채널 유지. DEV 조회 DTO에 해당 필드가 없어 채널 보존은 코드로 확인. 보류 재제출 상태 전환은 양 OS 모두 DEV 조회로 확인.
- 웹 관련 테스트 54개, 앱 70개 통과. 웹 타입 검사 통과. 앱 타입 검사는 기준 main 1a5e6b46과 같은 오류 7개(5개 파일). 권한·리메이크·ISV·상단 Edit·구버전 경로는 자동 테스트 범위. 테스트용 E.max 정산가 미설정으로 DEV 오류가 있어 기존 Zirconia에서 색상만 변경해 검증했다.
- 웹 교차 검증 완료. 9000010198의 일반 웹 상세에서 In Review, A3, Zirconia, Light, 치아 #4, 메모, 01/11/2027, Medit Link와 Files 탭의 DL17535-QA.png(68 B) 확인.
- 9000010199에서 일반 웹 Review Order → A3를 A1로 변경 → Save Changes → 웹 상세 및 Android 상세에서 A1 확인. 옵션만 바꿔도 기존 웹 저장이 치과 현지 납기를 12/23 정오에서 자정으로 바꾸는 문제를 발견했다. 일반 보류 주문의 기존 날짜·시각을 그대로 제출하도록 수정했다. 같은 DEV 주문을 정오 납기·보류 상태로 다시 준비하고 웹에서 A1을 A2로만 변경해 재제출했다. 웹과 Android(Dentlink_API_36) 상세에서 동일 ID, In Review, A2·Zirconia·Light·Carestream·12/23 확인. DEV 앱 계정 재조회에서 NEW / REVISION_COMPLETED, 치과 현지 2026-12-23 12:00 등 대조한 필드 모두 기대값과 일치. 테스트 코드는 기존 보류 납기와 변경한 날짜 및 초안의 저장 동작을 구분한다.
- 치과·기공소 DEV 테스트 계정은 기존 로컬 보안 저장소를 사용했다. 전용 브라우저는 사용자 로그인 후 같은 인증 세션에서 두 주문을 확인했다.
- Jira DL-17535에 DEV 검증 댓글 45474 기록. 사용자 요청으로 웹 2fdc52167(4파일, 보류 주문의 치과앱 수정 연결과 기존 납기 보존), 치과앱 ffc90f142(8파일, 치과앱 보류 주문 옵션 수정 및 재제출)을 각각 origin/feat/DL-17535에 푸시했다. 원격 SHA 일치와 양쪽 clean 확인. 웹 훅의 Next.js 타입 선언을 생성하고 같은 저장소의 기존 커버리지 기준을 재사용해 커밋·푸시 검사를 통과했다. 이후 사용자 요청으로 같은 브랜치에서 코드 확인용 Draft PR을 생성했다.
- 웹 [#5012](https://github.com/Innvoaid/dentlink-client/pull/5012/files)는 master 기준 1커밋·4파일, 치과앱 [#375](https://github.com/Innvoaid/dentlink-app/pull/375/files)는 main 기준 1커밋·8파일이다. 두 PR의 GitHub Draft 상태, [WIP] 제목, DRAFT 라벨, 원격 head SHA와 변경 파일 일치를 확인했다. 웹 E2E 가드는 기존 일반 웹 경로·저장 요청·상태 검증과 대조해 NO_IMPACT로 통과했다. 이번 PR 생성 때 추가 E2E 실행은 없었다.
- Frankie 하위 Jira DL-17535에 두 PR과 검증 근거를 댓글 45478로 연결했다. 코드 확인을 위해 열어 둔 상태로 다음 릴리즈 지시까지 대기. 릴리즈 버전·머지·배포는 별도 결정.

## 2026-12-03 · DL-17535 별도 후속 조사

11/19 치과앱 보류 주문 상세에서 상단 Edit는 앱 주문 수정으로 열리고 본문의 Review Order는 웹 수정 경로로 가는 기존 차이를 기록한 뒤 보류했다. 11/26 상위 카드 댓글에 v1.96·12/7 연결 계획이 있었으나, 12/3 사용자 기준은 이번 배포 제외·다음 릴리즈 목표다. 이번에는 이력과 웹 master·치과앱 main 코드만 확인했다. 후속 검토는 일반·리메이크 주문 분기와 기존 권한·모바일 제한을 보존하면서 앱의 OrderScreen 진입을 재사용하는 범위다. Jira 하위 카드는 해야 할 일이며 구현 및 기기 재현 전이다. [담당 카드](https://innovaid.atlassian.net/browse/DL-17535) · [이전 일정 논의](https://innovaid.atlassian.net/browse/DL-17527?focusedCommentId=45356)

추가 코드 대조(웹 master 023057ab6, 치과앱 main 1a5e6b46): 두 클라이언트는 동일 주문 ID의 조회·단계별 수정 API를 사용한다. 일반 보류 주문의 웹 Review Order는 옵션 단계로 가지만 치과앱 OrderScreen의 편집 허용 목록에는 PENDING_ORDER가 없어, 단순 연결 시 임시 주문 목록이나 환자 선택으로 빠질 수 있다. 앱은 허용된 비초안 주문도 기본적으로 추가정보 단계에서 연다. 최종 저장 시 orderClient는 웹 WEB·앱 APP을 보내며 서버가 최초 생성 경로를 유지하는지는 FE 코드로 확인되지 않는다. 후속 범위는 웹 진입과 치과앱 보류 주문 편집·저장이다. 웹/앱 각각에서 생성한 주문을 반대쪽에서 수정 후 재조회해 옵션·첨부·보류 상태를 확인한다. 실주문 수정·기기 재현은 미실시.

12/3 메인은 “진행”을 구현 승인으로 해석해 작업 폴더의 전담 세션 `01a23a50-f4eb-7850-a2eb-8e9bbf7ba980`에 인계했다. 웹 origin/master(인계 시 63be5b99e)와 치과앱 origin/main(1a5e6b46)에서 각각 전용 워크트리를 준비하도록 했다. 교차 수정 QA와 orderClient·보류 재제출 후 상태 확인을 포함한다. 사용자의 최초 의도는 세션·워크트리 준비 후 조사 보고였다. 구현 착수 사실을 확인한 뒤 사용자가 이번 건은 담당 세션에서 계속 진행하도록 승인했다. 이번 릴리즈 배포 제외, 다음 릴리즈 목표. 실제 작업·검증 결과는 담당 세션에서 기록한다.

## 2026-11-30 최종 상태

후속 DL-17645 완료. 웹 v1.95.0, 치과앱 2.2.6, 기공소앱 1.1.0에 병합됐다. [배포·로컬 정리 기록](dentlink-fe.md)

## 2026-11-26 FE 요청 범위 완료 확정 — 어드민 PR 병합 확인·대기

- 사용자가 앱 CodePush 완료를 근거로 FE 작업 완료 여부를 확인하고, 추가 사항이 있으면 바로 알리되 없으면 메모리 후 대기하도록 요청했다. **현재 확정 요구사항의 추가 FE 개발/수정 사항은 없으며 요청 범위 완료**로 정리한다. 사용자 측 필요한 작업 완료 전달도 앞선 기록대로 유지한다.
- 미확인으로 남았던 어드민 웹 PR [4953](https://github.com/Innvoaid/dentlink-client/pull/4953)을 이번에 GitHub API로 조회해 `closed/merged=true`, base `release/v1.95.0`, mergedAt `2026-11-26T02:00:26Z`(11:00:26 KST)를 확인했다. 따라서 과거 웹 PR 미병합/병합 대기 표기는 해소됐다. 앱은 바로 앞 기록의 Office2.2.7 iOSv363/Androidv362·Lab1.1.0 양OSv78 Staging CodePush 발행/활성화 완료 상태다.
- 완료 범위는 앱 STG 배포 및 어드민 release 통합까지이며, 어드민의 실제 환경 배포·전체 제품 QA·운영 출시 성공을 추가로 확인한 것은 아니다. 이전 검증 제한은 이력으로 보존하고 이미 마친 사용자 작업을 다시 요구하지 않는다. 새 결함/범위 요청이 없으면 FE 작업을 자동 재개하지 않는다.
- 개인/Claude/Codex 보조 메모리 정리 후 대기. 이번 조회 외 추가 PR/Actions/기기 모니터링, 제품 코드·Git·배포 변경 없음.

## 2026-11-26 사용자 측 작업 완료 전달 — 메모리 저장 후 대기

- Staging CodePush 완료 보고 후 사용자가 “이거 일단 내가 할껀 다 했어. 메모리하고 대기”라고 전달했다. **사용자 측 필요한 작업을 마쳤다는 확인**으로 기록하고, 추가 질문·QA 재요청·조사·모니터링 없이 대기한다.
- 에이전트 검증 정본은 아래 배포 기록: Office2.2.7 iOSv363/Androidv362, Lab1.1.0 양OSv78 Staging 발행·100% 활성화, 관련92개 테스트·양OS 번들 통과. 사용자의 이번 표현만으로 구체적인 푸시/서버 읽음/소속 전환/어드민 CSV 전 항목 통과나 운영 배포까지 완료됐다고 확대하지 않는다. 사용자 확인과 에이전트 관찰 범위를 구분해 보존한다.
- 이번 마감은 개인 Git 체크포인트·Claude 메모리·Codex 보조 메모리만 갱신한다. 제품 코드·브랜치·PR·배포·외부 댓글·프로세스 변경 또는 상태 재조회 없음. 다음 명시적 요청이 있을 때 필요한 현재 상태만 확인하고 재개한다.

## 2026-11-26 최신 양앱 릴리즈 Staging CodePush 완료

- 사용자 명시 요청: 치과앱·기공소앱 각각 가장 최신 릴리즈로 **스테이징만 CodePush**. 실제 origin release 전체 fetch/list 확인 후 Office `release/v2.2.7@0317f39ce85234c46826b2807dfc0ec41f250a7a`, Lab `release/v1.1.0@f06cd25b1b065d14dc566340311810a5aacabf56`를 배포했다. 이번 알림센터 변경은 이미 release의 Office4f95fb2f/Lab6f02626에 통합됐고 기능 경로와 feature diff도 동일했다. 최신 release 전체에는 기존 주문 상세/담당자 기능·라이브러리 및 DL-17635 수정도 포함된다. 이번 세션에서 PR 병합은 하지 않았다.
- **Staging 발행·활성화 확인:** Office iOS **v363**, Android **v362**, targetBinaryVersion **2.2.7**. Lab iOS/Android **v78**, targetBinaryVersion **1.1.0**. 네 앱 모두 Revopush 최신 history에서 `isDisabled=false`, `isMandatory=true`, `rollout=100`, 소스SHA 포함 description을 확인했다. 각각 별도 bundle/Hermes 컴파일·upload 성공(exit0). 운영/Development·스토어·태그·웹 배포는 실행하지 않았다.
- 패키지 hash: Office iOS `bcd81210e18de6d6fabd73e2beaf69018b496ffb2e9c838ada2c5d361b1f3b64`, Android `00629837fa84977d49d86c7378d5d6e927d2f0c802714085699502f88515df89`; Lab iOS `a5059b2ce4eb6346220d70b0e206aa09e7621474fae39c6f354cbacbed3630b3`, Android `5403898005f161f723cf6b0b4608a0d6942526f63c7bdf96f073de1cfb609fc9`.
- 실행은 팀의 `node scripts/codepush.js staging all --mute`로 **Office iOS→Android 완료 후 Lab iOS→Android 직렬** 처리했다. 공유 CodePush 임시 산출물 충돌을 피했고 사전 다른 실행 프로세스 없음 확인. Slack 쓰기 금지에 따라 mute 사용, 알림 전송 없음. 실제 env 값 열람·수정·복원 없이 기존 실행 설정을 사용했다.
- 기존 자기 checkout에서 이미 존재하는 원격 release의 로컬 tracking branch를 생성/checkout했다. 현재 Office `/Users/parkjongsun/Repository/dentlink-app`는 release/v2.2.7, Lab `/Users/parkjongsun/Repository/dentlink-lab-app`는 release/v1.1.0이며 둘 다 clean·origin 대비0/0. feature 브랜치/커밋은 그대로 보존, 타 세션 DL-17635 worktree와 브랜치·프로세스 무수정. 새 worktree/제품 커밋/원격 Git 쓰기는 없었다.
- Office RN0.82.1 의존성은 release와 일치했다. Lab release는 RN0.87.1로 변경돼 `yarn install --immutable`로 의존성을 맞춘 뒤 진행(성공, lock/package 변경 없음). 현재 Lab checkout·node_modules는 모두 release1.1.0 기준이므로 과거 feature/main으로 전환할 때 해당 의존성 재정렬 필요. 양앱 package/Android/Xcode version validator 통과. 최신 release의 관련 테스트 Office2 suites61개/Lab4 suites31개 통과; 로그 `/tmp/dl16140-office-staging-tests.log`, `/tmp/dl16140-lab-staging-tests.log`, Lab 설치 `/tmp/dl16140-lab-staging-install.log`.
- 양OS bundle/Hermes 생성·발행은 정상. Office 기존 ISV 동영상1.48MiB 자산 경고, Lab 기존 Watchman recrawl·RN 내부 export fallback 경고는 있었으나 실패하지 않았고 이번 요청에서 코드/환경을 변경하지 않았다. 기존 알림 동작 런타임 증거는 재사용했으며 **이번 최신 release 전체·RN업그레이드 네이티브 바이너리의 기기 수신/크래시 QA를 새로 수행한 것은 아니다.** 정확히 Office2.2.7/Lab1.1.0의 호환 Staging 바이너리에만 OTA가 적용되며 그 바이너리 설치·접근 여부를 이번에 확인하지 않았다.
- 사용자 확인은 해당 STG 앱에서 실제 푸시 탭→받은 소속 알림센터 전체 탭·읽음 기록과 일반 알림센터/수동 탭 유지. Lab 다른 소속 및 어드민 실제 표/CSV QA는 기존대로 별도다. 요청된 OTA 발행/활성화까지 완료했으므로 추가 기기/서버 실행·수신 추적·자동 폴링 없이 기록 저장 후 대기한다.

## 2026-11-25 후속 작업 정리·대기 — 개발/PR/요청 앱 리뷰 완료

- 사용자 요청: “해당 세션관련 업무는 다 된거로 봐도 될지? 맞으면 메모리하고 정리하고 대기”. **이번에 요청받은 정책·계약 정리, 개발, 검증, commit/push, 세 제품 PR 생성과 Office CodeRabbit/Lab 동등 경로 검토까지 완료**로 정리한다. 실제 연동 QA·병합·배포 완료를 뜻하지 않는다. 더 질문하거나 개발을 확대하지 않고 다음 명시적 지시를 기다린다.
- 범위 확정: 웹은 어드민 발송 이력의 읽음 정보/이벤트 표시·CSV만 변경했다. **치과·기공소 웹 알림센터 변경은 없다.** 앱은 센터 푸시 진입 시 전체 탭을 선택하며, BE의 `notifications?employerId=...` 계약과 기존 소속 전환을 사용한다. 모든 URL에 employerId 일괄 추가나 별도 data.employerId fallback은 없다.
- 보존 PR/브랜치: 웹 [4953](https://github.com/Innvoaid/dentlink-client/pull/4953) → release/v1.95.0, `feat/DL-16140-history-followup-release-v1.95.0@89297df248210ea05ce58bd5e889906d88e471b5`; Office [366](https://github.com/Innvoaid/dentlink-app/pull/366) → release/v2.2.7, `feat/DL-16140-history-followup@69a803b2fed5115ba1d83c7007c5170efd87b71e`; Lab [56](https://github.com/Innvoaid/dentlink-lab-app/pull/56) → release/v1.1.0, `feat/DL-16140-history-followup@5710b63caaef329c3e3dd9c34b7de41a574f0ca1`. 직전 PR 확인 시 모두 미병합. 이번 마감은 외부 PR/댓글을 다시 폴링하지 않았다.
- 실제 checkout은 각각 `/Users/parkjongsun/Repository/dentlink-client-dl-16140-history-followup`, `/Users/parkjongsun/Repository/dentlink-app`, `/Users/parkjongsun/Repository/dentlink-lab-app`. 마감 시 세 곳 모두 clean·로컬 HEAD와 추적 upstream 일치(0/0)를 확인했다. 미병합 PR 재개를 위해 작업 폴더/브랜치를 유지하고 삭제·archive·switch하지 않는다. 옛 채팅 cwd 경고는 사용자 중단 지시대로 재시도하지 않는다.
- 검증/리뷰 상세는 아래 기록을 유지한다. Office 리뷰1건은 호출 경로 혼동으로 근거 회신·resolve, 동일 소속 반복 푸시 회귀 테스트 추가·관련61개 통과. 제품 동작 코드 추가 수정 없이 Lab도 해당 지적 비해당 확인. 웹 PR 리뷰는 이번 요청 범위에 없어 수행하지 않았다. 전체 타입검사 기존 오류 Office7/Lab6과 실제 검증의 한계는 그대로 남긴다.
- 다음 실행 단계: 실제 최종 푸시 payload→대상 소속 전체 탭·서버 읽음 성공, Lab 다른 소속 전환, 어드민 실응답·표·CSV 연동 QA; 필요 시 팀 리뷰 후 사용자 승인에 따른 병합/배포. 시트68행 기록 동기화는 외부 쓰기 미실행이다. 서버/기기 재실행·자동 리뷰/Actions/Jira 추적·merge/배포 없이 **기록 저장 후 대기**한다.

## 2026-11-25 앱 CodeRabbit 1건 검토 완료 — 오탐 근거 회신·테스트 보강

- 사용자가 웹 알림센터는 추가 수정 없음을 확인한 뒤 Office PR366 CodeRabbit 리뷰만 요청했고, Lab에 같은 결함이 있으면 함께 처리하도록 승인했다. 어드민/웹 PR4953 리뷰로 확대하지 않았다.
- Office 스레드 `PRRT_kwDOLCkD4867zPVH` / comment4692347628은 같은 소속 알림센터에서 반복 푸시 시 `openState` 조기 반환으로 route.key가 유지되어 UNREAD로 남는다는 지적이었다. 실제 호출자를 따라가 **알림함 항목 클릭의 notificationRouteKey 경로와 외부 푸시 경로를 혼동한 오탐**으로 판정했다. Office·Lab 모두 FCM/Notifee initial/opened/foreground는 subscribe의 `navigateFromUrl`을 사용하고, 키 없는 새 state로 `navigationRef.reset`한다. 대기 푸시는 navigateToDeepLinkState에 두 번째 인자 없이 전달돼 reset한다. 해당 조기 반환은 notificationRouteKey가 있는 항목 랜딩에만 적용된다.
- Office 기존 hook 테스트에 현재 센터가 열린 동일 소속에서 등록된 푸시 콜백을 두 차례 호출해 각각 새 reset/landBy=push/route key 미재사용을 확인하는 테스트1건(32줄)을 보강했다. 기존 1.5초 중복 이벤트 구간 밖인 2초 간격을 사용했고, SDK 중복 이벤트 정책은 변경하지 않았다. 최초 시험의 단발성 root-state mock은 실제 변경 없는 root를 다르게 응답해 실패하여 withImplementation으로 안정적으로 고쳤다. 최종 관련2 suites/61 tests·변경 파일 ESLint·diff-check 통과. 설치된 실제 StackRouter를 두 번 실행해 새 key 생성도 확인했다. Lab의 동일 router 소스까지 대조했다.
- **Office `69a803b2`** (`test: 같은 소속의 알림센터 반복 푸시 진입 검증`) commit/push 완료, 변경은 `__tests__/libs/useNavigationConfig.test.tsx`만이다. 기존 제품 동작 코드·Lab 코드/테스트는 수정하지 않았다. 리뷰에 경로/검증 근거를 회신(comment4692643051)하고 해당 스레드를 resolve했다. 이는 실제 FCM/APNs 발송 검증 또는 리뷰어 승인과 구분한다.
- 앱 기기/Metro·전체QA 재실행, 웹 변경, merge/배포 없음. 실제 최종 payload·서버 읽음·어드민 연동 QA 범위는 이전 기록 그대로다. 종료 시 리뷰를 한 번 재확인해 전체1건 resolved·새 미해결0건, 실제 PR head `69a803b2fed5115ba1d83c7007c5170efd87b71e`·base release/v2.2.7·미병합·3파일 및 로컬/원격일치·clean을 확인했다. 자동 재리뷰 요청·폴링은 하지 않는다.

## 2026-11-25 양앱 최고 활성 릴리즈 대상 PR 완료 — Office #366 / Lab #56

- 사용자 요청으로 각 앱의 현재 원격 release 브랜치를 다시 fetch/list하고 최고 버전 **Office `release/v2.2.7`, Lab `release/v1.1.0`**을 확인했다. 아래 웹 PR 시점의 앱 미커밋·PR 미승인 상태는 이번 요청으로 해소됐다. 앱에 웹 v1.95.0을 적용하지 않았다.
- **Office [#366](https://github.com/Innvoaid/dentlink-app/pull/366)**: base `release/v2.2.7@dd9fc9a2812b1eb98866b97a5f38451e1a546fd5`, head `feat/DL-16140-history-followup@ede27477ad0ba396cf978e8f93b95ffbbe8b9702`. 화면 및 회귀 테스트 **1커밋·2파일/+53/-2**. 실제 checkout `/Users/parkjongsun/Repository/dentlink-app`.
- **Lab [#56](https://github.com/Innvoaid/dentlink-lab-app/pull/56)**: base `release/v1.1.0@771f7b0b12d3d733ae6bb90ba8b785a56735e569`, head `feat/DL-16140-history-followup@5710b63caaef329c3e3dd9c34b7de41a574f0ca1`. 화면만 **1커밋·1파일/+11/-2**, 테스트 파일 변경 없음. 실제 checkout `/Users/parkjongsun/Repository/dentlink-lab-app`.
- 양앱 커밋 제목은 `fix: 푸시로 알림센터 진입 시 전체 알림 표시`. 각 저장소 `commit-changes` skill에 따라 관련 파일만 stage/commit 후 정상 push했다. 현재 두 checkout 모두 clean·upstream/원격 HEAD 일치. 기능 원본은 각각 main의 dd9fc9a2/12cd290e에서 시작한 기존 브랜치를 유지했다.
- Office 대상 release와 원본은 동일 revision. Lab 대상은 원본보다 주문 담당자 변경 #55 한 커밋 앞서 있으나 알림센터·푸시·딥링크 경로 변경이 없고 PR 3-dot diff에는 이번 한 파일만 포함된다. 양앱 `git merge-tree --write-tree`로 충돌 없는 통합을 확인했다. release/main 자체를 변경하거나 새 전달 브랜치를 만들 필요가 없었다.
- 검증은 앞선 동일 소스의 Office 5 suites/119 tests, Lab 4 suites/31 tests, 변경 파일 lint 및 iOS·Android 실행 결과를 재사용했다. 전체 tsc는 기존 Office7/Lab6 오류가 남고 변경 파일의 새 진단은 없다. 이번 PR 준비는 diff/check 및 병합 시뮬레이션만 추가했고 기기·Metro·설치/빌드를 반복하지 않았다. Lab release 전체 통합본 runtime은 미검증임을 PR에 명시했다.
- 생성 후 실제 GitHub base/head/SHA·파일목록을 확인: 둘 다 Open·Draft=false·mergeable=true이며 요청 파일 수와 일치. PR 제목/본문은 저장소 템플릿을 적용했다. Office는 GitHub connector, Lab은 connector에서 저장소가 조회되지 않아 정상 인증된 gh를 사용했다. PR 자동화의 feat 브랜치 비매칭도 소스로 확인했고 최종 base는 위 대상 그대로다.
- **현재 웹 #4953·Office #366·Lab #56 모두 PR 준비 완료, merge/배포 없음.** 실제 최종 푸시 발송→대상 소속 전체 탭·서버 읽음 성공, Lab 다른 소속 전환, 어드민 실응답·표·CSV 연동 QA가 남는다. 시트68행 기록 동기화는 외부 쓰기 미실행. CodeRabbit/Actions 자동 추적이나 리뷰 대응으로 확대하지 않고 사용자 다음 지시를 기다린다.

## 2026-11-25 웹 커밋·push·release/v1.95.0 PR 완료 — #4953

- 사용자 요청: 작업 커밋·push 및 1.95.0 PR. 진행 중 원본과 작업 영역을 질문해, 웹/어드민은 master 기반 독립 worktree, Office/Lab은 각 main 기반 별도 저장소이며 이번 PR은 웹/어드민만 포함한다고 먼저 답했다. 앱 commit/push/PR/배포로 확대하지 않았다.
- **PR [#4953](https://github.com/Innvoaid/dentlink-client/pull/4953)**: `[DL-16140] 어드민 알림 발송 이력에 읽음 정보와 이벤트 코드 추가`. 실제 base `release/v1.95.0@17f25d3de36d784b608e76d15008a9545e474413`, head `feat/DL-16140-history-followup-release-v1.95.0@89297df248210ea05ce58bd5e889906d88e471b5`. Open·Draft=false·merged=false·mergeable=true, 1커밋/5파일/+75/-6을 생성 뒤 API로 확인했다. GitHub 실제 변경파일도 요청한 어드민 4파일+소비 모델1파일과 일치한다.
- 원본 웹은 `origin/master@9084878ea`에서 시작했으며, `feat/DL-16140-history-followup`에 기능 커밋 `8f9d5c751042d7f4343ede06907dd0e558abc3be`를 남겨 **로컬 보존**했다. 원본에서 바로 PR을 만들면 master 유래 Lab 밀링 접근/버전4파일도 포함돼, 지침의 clean delivery 절차에 따라 최신 release에서 위 PR용 브랜치를 만들고 기능 커밋만 cherry-pick했다. 원본 기능5파일 내용은 양 커밋에서 동일하다. release/master 자체를 merge·reset·push하지 않았다.
- 실제 작업 폴더는 계속 `/Users/parkjongsun/Repository/dentlink-client-dl-16140-history-followup`, 현재 checkout은 PR용 브랜치다. 로컬/원격 HEAD 일치·clean, upstream은 같은 원격 feature다. 원본 기능 브랜치는 원격 push하지 않았으며 기존 완료 DL-16140 브랜치를 재사용하지 않았다. Office/Lab은 각 저장소 `feat/DL-16140-history-followup`의 이전 **미커밋** 변경 그대로다.
- 검증: 원본 커밋 pre-commit Clinic/Lab/Admin tsc 통과, 최종 release 기반 Admin tsc 및 변경파일 ESLint·DLOS guard(60/60)·DLOS 회귀9개 통과. push hook 전체 Clinic/Lab/Admin lint는 오류0, 기존 warning226/180/396. shared/configs 9파일77테스트, shared/hooks 9파일92테스트 통과. release 원본17f25d3de에서 생성한 baseline 대비 공유 패키지 커버리지 변화0을 확인한 후 정상 push했다.
- 로컬 준비 누락 복구: 첫 commit은 `.husky/_/husky.sh` 부재, 다음은 Next 이미지 타입 부재로 실패했다. 기존 설치 Husky의 install 및 Next의 `writeAppTypeDeclarations`로 이 worktree의 ignored `next-env.d.ts` 3개를 생성하고 정상 훅을 재실행했다. 첫 push는 ignored coverage baseline 부재로 실패해, **자기 clean worktree만 잠시 release 원본 detached로 전환하여 실제 공유 테스트를 실행하고 baseline을 생성**, PR 브랜치로 복귀 후 훅 전체 재실행·비교·push 완료했다. 훅 우회·새 제품 파일 추가·실제 env 값 조회/변경 없음. 로그 `/tmp/dl16140-web-pr-push-retry.log`, `/tmp/dl16140-release-coverage-baseline.log`.
- 필수 `$e2e-guard`는 스킬 지시에 따른 읽기 전용 서브에이전트로 실제5파일 diff·DTO소비자·07_billing의 어드민 API 경계를 확인해 **NO_IMPACT**. 가드 mark를 남기고 PR 생성 직전 `scripts/e2e-guard/check.sh --base release/v1.95.0 --head feat/DL-16140-history-followup-release-v1.95.0` exit0 확인. E2E 변경·브라우저 실행 없음. PR은 저장소 템플릿/한글 제목·본문, 정상 Ready 상태로 생성했다.
- 남음: 웹 실제 어드민 응답·표·CSV 연동 QA, 앱 실제 최종 푸시/서버읽음 QA 및 앱별 후속 commit/PR 범위·release 확정. 시트68행 기록 동기화는 여전히 외부 쓰기 미실행. 이번 요청은 PR 생성까지 완료했으므로 CodeRabbit/Actions를 자동 확인·대응하거나 merge/배포하지 않는다. 별도 요청을 기다린다.

## 2026-11-25 BE 최종 계약 확정 — 전체51댓글 재검토, 추가 정책 질문 해소

- 사용자 요청으로 DL-16140 댓글 **51개 전체**를 0/20/40 페이지로 읽고 isLast/고유ID51개를 확인했다. 과거 완료 작업을 재개하거나 하위 완료 카드들을 수정하지 않았다. 현재 제품 diff와 확정 요구사항도 다시 대조했다.
- [BE45334](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45334)(16:40 작성,17:07 수정)은 **기공소 변경 시 랜딩 없는 푸시 app URL을 `${scheme}://notifications?employerId={employerId}`로 처리 완료**했다고 명시했다. 45331의 ID 없는 URL 제안과 앞선 계약 답변 대기 기록은 해소됐다. 본래 deeplink를 비우는 경우를 설명했던 45296을 현재 최종 정책으로 사용하지 않는다.
- [사용자45337](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45337)(17:13)은 전체 URL 일괄 employerId 추가 합의가 없었으며 기존 시트가 기준이고, 이번 대상 소속 센터에만 ID가 필요하다고 정리했다. 사용자 채팅에서 시트 scheme 오타/Office·Lab prefix 표기는 실제 DB에 그대로 쓰이지 않고 BE가 처리했다고 확인했으므로 **앞선6셀을 미해결 제품 결함/개발 차단으로 유지하지 않는다.** 현재 경로·파라미터 검토 결과는 유효하다.
- 확정 방식은 기존 `data.deeplink`에 대상 소속 센터 주소를 전달하는 것이다. 별도 `data.employerId` 필드, FE의 URL 생성 fallback, 모든 URL 변경, 읽음 API 변경이 필요하지 않다. 기존 deliveryId 읽음 흐름을 유지한다. 양앱 현재 라우터의 employerId 소속 전환과 이번 로컬 `landBy=push`→ALL 구현이 이 계약에 맞아 **새로운 제품 코드 변경은 필요하지 않았다.** 일반 진입/수동 필터/기존 상세 랜딩은 유지한다.
- 어드민 현재 변경도 PM45314/사용자45319 범위와 일치: 웹알림·푸시 읽음 여부/일시/이벤트 코드, 이메일 이벤트 코드, 각 표·CSV 연결과 null/과거 데이터 방어. 생성 DTO에 신규 필드 문서가 없어 사용한 optional unknown 방어 타입은 그대로이며, 실응답 자료형/requiredness와 화면·CSV 확인은 최종 연동 검증에서 대조한다. 신규 필터·이메일 읽음·기타 추가 필드 노출은 범위 밖이다.
- 시트 `전체 알림(PM)` C67:P68를 다시 읽었고 PUSH68행 APP(P열)은 여전히 공란이었다. **BE 완료 댓글이 최신 계약 정본이며 시트 한 행 동기화는 기록 정리 사항**이다. 이를 API 구현 대기로 되돌리거나 NOTIFICATION67행의 null 랜딩을 센터 자기 링크로 바꾸지 않는다. 시트/댓글은 아직 수정하지 않았다.
- 남은 실작업은 최종 BE payload로 푸시 탭→대상 소속 ALL·읽음 기록 확인과 관리자 실응답 표·CSV 연동 QA다. BE의 처리 완료 댓글만으로 환경 배포/실발송 성공까지 확인한 것으로 보고하지 않는다. 새 정책/소속 전달 방식 질문은 필요 없다. 기존 로컬 검증은 앞선 기록을 재사용했고 코드 변경이 없어 광범위 재시험/기기 실행을 반복하지 않았다.
- 제품은 세 저장소 `feat/DL-16140-history-followup`의 기존 미커밋 변경 그대로다. 신규 제품 commit/push/PR/merge/배포·Jira/시트 쓰기 없음. 웹 예정 release/v1.95.0, 앱 release는 별도. STG 공동 사용 조율은 PM45320 이후 별도 확정 답변이 없으며 실제 QA/배포 실행 승인으로 확대하지 않는다. 이번 확인 결과와 개인/Claude 기록만 반영했다.

## 2026-11-25 URL 전체 재검토 — 시트 수정 대상 6셀 확인, 외부 변경 없음

- 사용자는 크레딧 일부 확인이 아니라 시트 전체 URL/employerId 일관성과 앱·웹 주소 호환성을 요구했다. 앞선 답변 범위가 부족했음을 밝히고 재검토했다. 현 시트 `전체 알림(PM)` A1:P175, `기본 알림(사용자 수신 설정X)` A1:P109의 모든 기입 URL을 대조했다. 다른 탭은 header/설명 확인상 URL 정본이 아니다.
- 기입 APP 110셀(서로 다른 문자열20종), WEB 65셀(12종). 양앱의 실제 `getDeepLinkConfig`/`matchDeepLinkRoute`를 TypeScript transpile 후 메모리에서 실행하여 각 행의 수신 제품·대표 식별값으로 매칭하고, WEB은 해당 서비스의 Next pages 전체와 대조했다. 부가 동작은 Lab EXTRA_FEE 탭 WebView 전달, CasePreference literal flag, Office 배송추적/피드백 상세, 개인/병원 크레딧, Lab 밀링 orderNo 조회/전환 경로까지 확인했다. 서비스별 `${scheme}` 치환은 명세상 전제이며 BE 실제 치환/운영 발송 검증은 아니다.
- **시트 수정 대상:** `전체 알림(PM)` P132/P137/P139/P141의 `${schme}` → `${scheme}` 표기 오타 **4곳**. 이전 P141 한 곳만 언급한 답변은 전체 집계가 아니었다. P127/P128은 LAB 수신·추가예정 `FEEDBACK_SUBMITTED_REMINDER`인데 `dentlink://order/...`(Office)로 기입돼 있어 `dentlink-lab://order/...`로 맞춰야 하는 **2곳**이다. 기존 상용 장애로 단정하지 않는다.
- 위 6셀 외 기입 주소에서 추가 route/path·수신 제품 불일치는 찾지 못했다. 실제 발송 payload의 ID 제공 여부, 데이터/권한, 전체 화면 runtime 성공까지 검증한 것은 아니다. 비어 있는 MAIL/CHAT 경로, 공지성 NOTIFICATION, 밀링 월별청구 추가예정 행은 현재 유효 URL 오류와 구분한다. 기본 알림23/25의 APP 공란은 기존 미기입 범위이며 새 화면/랜딩 개발로 확대하지 않는다.
- 이번 공지 푸시68행 APP URL은 여전히 공란이다. PM의 수신 소속 센터 정책에 맞게 `dentlink-lab://notifications?employerId=${employerId}` 계약을 정리해야 한다. NOTIFICATION67행의 null appLandingUrl까지 센터 자기 링크로 바꾸자는 요청은 아니다. 모든 URL에 employerId 일괄 추가는 불필요하나, 이번 센터는 ID 없으면 현재 소속이 열려 대상 소속을 보장하지 못한다.
- 코드·시트·Jira 수정, 제품 commit/push/PR, 설치/서버/기기 실행 없음. 기존 로컬 구현 상태 보존. **시트 전체 이상 없음으로 회신하면 안 되며, 6셀 정리와 이번 푸시 URL 확정/반영이 남는다.** 사용자에게 요청한 3항 형식으로 사실대로 답변한다.

## 2026-11-25 최신 댓글·최종 기준 시트 재검토 — URL별 소속 의미 구분

- 사용자 요청은 내용 파악부터다. 최신 댓글20개(전체49개 중 이번 논의 포함), 실제 Google Sheets의 `전체 알림(PM)` A1:P175·`기본 알림(사용자 수신 설정X)` A1:P109 및 양앱 현 코드를 읽었다. 제품 코드·Jira·시트는 수정하지 않았다. 자동 폴링하지 않는다.
- [BE45331](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45331)은 모든 URL에 employerId를 넣기로 통일한 적은 없으며 기존 시트가 최종본이라 그 기준으로 마이그레이션했다고 설명했다. 이번 랜딩 없는 푸시는 `${scheme}://notifications`로 하겠다고 제안했다. 최신 [BE45333](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45333)은 FE에 시트 URL을 다시 정리해 달라고 요청하며 credit도 언급했다. 실제 서버 적용 완료나 PM의 대상 소속 정책 변경으로 단정하지 않는다.
- 현재 시트 [알림 현황 정리 26.09](https://docs.google.com/spreadsheets/d/1w1xwwEWRE0KgiJsOvldxIFbtNgWguohurf5kemIrW_g/edit?gid=614410508#gid=614410508): 개인 크레딧 P143:P144/P147:P148은 `dentlink://credit`, 병원 크레딧 P149:P152는 `dentlink://office/credit?employerId=${employerId}`다. Office 라우터/화면도 각각 USER/OFFICE로 구분하며 시트와 일치한다. 개인 크레딧까지 소속 ID를 일괄 추가할 근거가 없다. 주문 등은 이미 path에 employerId가 들어가는 경우도 있으므로 query 통일 작업으로 확대하지 않는다.
- 변경 전 기공소 안내 `ORDER_CHANGE_LAB_TO_BEFORE_LAB`의 현재67행 NOTIFICATION/68행 PUSH는 APP 랜딩(P열)이 모두 비어 있다. 67행 WEB(O열)은 `랜딩 없는 공지성 알림`이다. 새 알림센터 URL은 아직 이 시트에 반영되지 않았다. 다른 기공소/치과의 주문 상세 링크(69~72행)와 혼동하지 않는다. P141에는 `${schme}` 오타 후보도 관찰했으나 실제 서버 템플릿 오타나 장애로 단정하지 않는다.
- **범위 정정:** employerId는 모든 딥링크의 공통 필수값이 아니라 특정 소속 화면을 열기 위한 식별값이다. 양앱 notifications는 ID가 없으면 현재 활성 소속을 유지한다. Lab도 `useNotificationLabSwitch`/딥링크 소속 전환에 복수 소속 경로가 있어 “기공소라서 무조건 ID 불필요”라고 결론내릴 수 없다. PM45314의 ‘받은 푸시의 employer 알림센터’ 정책을 그대로 지키려면 이번 대상 URL에는 수신 소속 ID가 필요하다. BE의 ID 없는 URL은 현재 소속이 다른 경우 그 정책을 보장하지 못한다.
- 현재 ALL 탭 구현은 ID 포함 여부와 무관하게 센터 푸시 진입에 적용되므로 이번 재검토로 코드 수정은 하지 않았다. 다음 조치는 모든 URL 일괄 변경이 아니라 해당 공지 푸시의 소속 지정 계약과 시트 정리이며, 외부 쓰기는 사용자 승인 범위에서 진행한다. 기존 실제 발송/응답 연동 검증 한계는 유지한다.

## 2026-11-25 후속 구현·로컬 검증 — 센터 딥링크 계약 최종 답변 대기

- 사용자가 구현 진행을 승인했고, 질문과 병행하되 최종 BE 답변이 오면 그 차이만 재확인·반영하도록 지시했다. 제품 커밋·push·PR·merge·배포, Jira 쓰기는 승인하지 않았다. 아래 이전 준비/미구현 기록은 당시 이력이다. 질문이나 의견 요청에는 먼저 짧게 답하고 작업으로 대신하지 않는다.
- **최신 전달 계약:** BE45323은 `employerId`가 현재 딥링크에만 있다고 밝혔고, BE45325는 알림센터 URL을 딥링크로 전달하는 방식을 제안했다. 사용자 [45326](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45326)(16:15 KST)은 `notifications?employerId={employerId}`가 필요하다고 게시했다. 이 댓글까지 한 번 확인했으며 BE 최종 답변은 아직 없다. 자동 폴링하지 않는다. 현재 구현은 **센터 딥링크를 받는 방식 기준**이며, 딥링크가 비어 있을 때 별도 `data.employerId`로 센터를 만드는 fallback은 추가하지 않았다. 전송 방식이 바뀌면 이 경계만 재검토한다.
- 실제 주소는 Office `dentlink://notifications?employerId=...`, Lab `dentlink-lab://notifications?employerId=...`; DEV는 `dentlink-dev://`/`dentlink-lab-dev://`, STG는 `dentlink-staging://`/`dentlink-lab-staging://`. 대상은 안내를 받는 소속(재배정 안내라면 변경 전 A기공소). 기존 `data.deliveryId`는 유지하고 FCM 처리기가 기존대로 `landBy=push`를 붙인다. `employerId` 없는 센터 URL은 현재 활성 소속을 유지하므로 푸시 대상 소속을 보장하지 못한다. 별도 employerId 필드가 필수라는 이전 설명은 **딥링크 자체를 비우는 전제에 한정**한다.
- **작업 위치/브랜치:** 세 저장소 모두 `feat/DL-16140-history-followup`, upstream 없음, 제품 커밋 없이 로컬 변경만 있다. 웹 `/Users/parkjongsun/Repository/dentlink-client-dl-16140-history-followup`는 `origin/master@9084878eaa93ea4fe39df0f376afa4456c5fec55` 기반. Office `/Users/parkjongsun/Repository/dentlink-app`는 최신 `origin/main@dd9fc9a2812b1eb98866b97a5f38451e1a546fd5`, Lab `/Users/parkjongsun/Repository/dentlink-lab-app`는 `origin/main@12cd290e4344065ac030f6a64696df4426a8b59c`에서 clean·활성 프로세스 없음 확인 후 전용 브랜치를 만들었다. 두 앱은 적합한 기존 checkout을 재사용했고 main ref는 바꾸지 않았다. 다른 세션의 웹 주 checkout은 보존했다.
- 웹 예정 PR 대상은 `release/v1.95.0`이며 미뤄질 수 있다. 사용자에게 버전이 더 높아도 master를 모두 포함하지 않는다고 설명하고 **master 기반/PR만 release 대상**으로 계속 진행했다. fetch 기준 release `b0e04eafe00e86836f472bea114e5fce867b4cad`, master/release 3/3 분기, 이번 알림 관련 경로 차이 없음. 동기화/merge/rebase는 하지 않았다. 앱 release 대상은 별도 확인하며 웹 v1.95.0을 적용하지 않는다.
- **어드민 구현 5파일:** `shared/models/src/message/message.types.ts`, `admin/src/lib/Message/useMessage{Notification,Push,Email}Fields.tsx`, 새 `admin/src/lib/Message/messageHistory.utils.ts`. 웹알림 기존 읽음 여부+읽음 일시·이벤트 코드, 푸시 읽음 여부·읽음 일시·이벤트 코드, 이메일 이벤트 코드만 표와 기존 CSV 컬럼에 추가했다. null/미존재/형식 불일치는 표에서 `-`, `false`는 `안읽음`, 유효 날짜는 기존 어드민 형식. CSV는 기존 raw 값·빈 셀 규칙을 보존한다. 검색 필터/권한/페이지/이메일 미리보기/CRM 동작·기존 열 상대 순서를 바꾸지 않았다.
- **스키마 확인:** DEV/STG `/v3/api-docs/swagger-config`와 그룹 `/v3/api-docs/Admin%20API`는 HTTP200이나, 대상 세 DTO의 신규 필드는 아직 문서에 없다. STG 루트404를 API 미지원 증거로 취급하지 않는다. 실제 업무 API 배포 여부·정확한 requiredness/자료형은 미확인이다. 생성 파일을 손대지 않고 FE 소비 DTO에 신규 필드를 optional `unknown`으로 받아 표시 지점에서 boolean/string/date를 검증했다. 실제 계약 확정 후 생성/파생 타입 경계를 맞춘다.
- **앱 구현:** 양앱 `src/features/notifications/screens/NotificationCenterScreen.tsx`만 제품 수정. `landBy=push`로 센터에 진입하면 그 route 진입에서 한 번 ALL을 선택하며, 이후 수동 탭 선택·소속 변경의 기존 초기 규칙을 유지한다. Lab은 최초 조회도 ALL로 시작한다. Office `__tests__/features/notifications/NotificationCenterScreen.test.tsx`에 일반 진입/늦은 읽음 집계/수동 탭 유지/소속 변경/새 푸시 진입 5건 추가. Lab 지침에 따라 테스트 파일은 추가·변경하지 않았다. FCM·Notifee·읽음 대기열·소속 전환·기존 상세 딥링크 코드는 변경하지 않았다.
- **정적/표본 검증:** 어드민 tsc·변경 파일 ESLint·DLOS guard(60/60)·diff check 통과. 실제 열 정의/formatter/react-csv를 실행한 표본으로 null·과거 필드 누락·false·유효/무효 날짜·이벤트 코드와 기존 열/필터 보존을 확인했다(실제 관리자 브라우저/API 조회는 아님). Office 관련 5 suites/119 tests, Lab 기존 4 suites/31 tests 통과(`--config jest.config.js` 필요, package.json의 오래된 Jest 설정은 사용 불가). 양앱 변경 파일 lint·diff check 통과. 전체 tsc는 기존 진단 Office8/Lab6으로 HEAD source를 메모리에서 대입한 baseline과 같았고, Office `yarn install --immutable`로 누락된 기존 blur 의존성을 정렬한 뒤 Office7로 감소했다. 최종 변경 파일의 새 진단은 없다. lock/package/생성 파일 변경 없음.
- **실행 검증:** 같은 기존 로그인으로 iPhone17 Pro/iOS26.5와 Dentlink_API_36/Android16을 사용했다. DEV Debug 설치 바이너리+현재 브랜치 Metro(Office8081/Lab8082), 실제 cwd·연결·화면과 React runtime 상태를 확인했다. 양앱·양OS에서 일반 센터 URL→UNREAD, `landBy=push` 센터 URL→ALL, 이후 수동 UNREAD 선택 유지, 앱 종료 후 해당 URL로 열기→ALL을 확인했다. Office는 현재 소속86→다른 소속145 전환·대상 알림 조회·ALL 및 종료 후86 복귀까지 확인했다. Lab 테스트 계정은 소속85 하나여서 다른 기공소 전환 runtime은 검증하지 않았다. Android 탭은 기기 입력, iOS 탭은 실제 렌더된 콜백을 CDP로 호출했고 상태/서버 조회/화면을 확인했다. 인증 상태를 꾸미거나 mock 데이터로 앱을 실행하지 않았다.
- 검증 한계: OS URL 진입에 푸시 표식을 넣어 확인한 것으로 **신규 BE 실푸시/APNs/FCM 수신·탭·서버 읽음 성공 검증은 아니다**. 어드민 실제 추가 응답과 브라우저 표시/다운로드, 최종 payload 연동 확인이 남는다. 이 범위를 전체 회귀·상용 무크래시 보장으로 확대하지 않는다. 필요한 테스트 의존성은 웹에서 offline/frozen/ignore-scripts로 설치했고, 앱은 기존 설치 바이너리를 재사용해 네이티브 빌드·env 값 열람/변경 없이 확인했다.
- 마무리: 이번에 시작한 앱·Metro·시뮬레이터/에뮬레이터만 종료하여 처음 상태로 돌리고 로그인 데이터는 보존한다. 제품은 미커밋 상태로 유지한다. 개인 정본/Claude 기록만 commit·push한다. 다음은 BE 최종 전달 계약을 사용자 안내 시 재대조하고 실제 응답/발송 연동 검증; STG 사용 시점은 PM 공동 QA 조율 필요. 사용자 요청으로 중단한 채팅 cwd 경고 복구는 재개하지 않는다.

## 2026-11-25 최종 댓글 검토 — 정책 질문 종료, 구현 범위 확정

- 사용자 요청: DL-16140 댓글을 최종 검토하고 더 질문하지 않고 구현으로 넘어가도 되는지 판단. 현재 Atlassian 커넥터로 최신20개를 읽어 이번 후속의 11/25 댓글 전부와 연결 parent45306/45295를 대조했다. 전체39개 중 오래된 완료 작업의 나머지19개를 다시 조사하지 않았다. 제품 코드/외부 댓글은 변경하지 않았다.
- 사용자 [45319](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45319)(15:34,15:41 수정)는 이동 정책·어드민 표시 범위·11/27 STG/11/30 배포 가능 답변과 ALL 탭 질문을 게시했다. PM [45320](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45320)(15:47)는 긍정 답변 후 담당자 기능 QA 때문에 **STG 사용 가능한 시점은 다시 확인**해야 한다고 알렸다. 사용자 [45321](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45321)(15:50)는 랜딩 없는 푸시→알림센터 `ALL` 탭 방식을 “이대로 가겠습니다”로 명시 확정했다. 따라서 ALL 탭 승인 대기 기록은 해소됐다.
- 확정 구현 범위: Office/Lab 양OS에서 상세 랜딩 없는 푸시는 앱 사용 중/종료 후 모두 푸시 대상 소속의 알림센터 `ALL` 탭으로 진입한다. 상세 랜딩이 있으면 기존 해당 화면 이동 유지. 어드민 웹알림·앱푸시는 읽음 여부/읽음 일시/이벤트 코드, 이메일은 이벤트 코드만 표시하고 기존 CSV 경계를 따른다. 수신 목록/일반 종 아이콘 진입/기존 검색 필터/이메일 읽음/전체 앱 화면 랜딩 추가로 범위를 넓히지 않는다.
- 현재 범위에서 추가 PM 정책 질문은 없다. “기공소 변경 외 랜딩 없는 종류가 더 있나”는 BE 알림 설정·데이터의 사례 확인이며 API 개발 대기나 구현 착수 조건이 아니다. 대상 소속 식별에 필요한 실제 push payload와 어드민 필드의 자료형/null·환경 계약은 구현 중 확인할 기술 연동 사항이다. 댓글45301의 deliveryId-only 예시가 employer 식별을 보장한다고 추정하거나 현재 선택 소속으로 대체하지 않는다.
- 일정 해석: 금요일 STG 확인/월요일 배포를 가능하다고 답한 상태이나 PM의 최신 STG 공동 사용 조율이 남았다. 이 상태를 확정된 STG 점유 또는 merge/배포 실행 승인으로 해석하지 않는다. 다음은 위 범위의 구현이며, 이번 요청에서는 댓글 최종검토·기록까지만 완료했다. 새 Jira 작성/제품 커밋·push·PR·배포 및 중단된 채팅 cwd 복구를 임의 실행하지 않았다.

## 2026-11-25 채팅 기본 경로 경고 — 사용자 요청으로 추가 수정 중단

- 사용자가 “현재 작업 디렉토리가 없습니다” 경고 제거를 요청해 지원 도구/UI 및 설치된 Codex CLI의 app-server protocol을 확인했다. `thread/settings/update`에는 cwd 변경 기능이 있으나 별도 연결에서는 현재 채팅이 로드되지 않아 실패했고, `thread/resume`도 `already has an active writer`로 거절됐다. 보호를 우회하거나 writer를 종료하지 않았고 DB/세션 파일을 직접 수정하지 않았다. 실제 저장 cwd는 옛 경로로 남으며 경고 해소를 확인하지 못했다.
- 사용자가 “오래 걸리면 사용에 지장 없으면 이번 건 넘어가 달라”고 하여 추가 복구를 중단한다. 실제 코드 작업은 정상인 `/Users/parkjongsun/Repository/dentlink-client-dl-16140-history-followup`를 명시해 수행할 수 있다. 앱의 기본 cwd에 의존하는 모든 기능까지 정상이라고 보장하지 않는다. 다음 사용자 요청 없이 UI 조작/복구 재시도/경고 폴링을 하지 않는다. 제품 작업의 미구현·대기 상태는 유지한다.

## 2026-11-25 작업 위치 이전 — Repository 실경로 사용

- 사용자 승인 전달 및 개인 지침 `3af90f8`의 Git Repository And Worktree Location에 따라 본인 worktree만 `git worktree move`로 옮겼다. **현재 실경로는 `/Users/parkjongsun/Repository/dentlink-client-dl-16140-history-followup`**이며, 이후 모든 제품 명령에서 이 경로를 명시한다. 아래 날짜별 기록의 `~/.codex/worktrees/notification-history-followup/dentlink-client`는 이전 위치 이력이다.
- 보존 확인: branch `feat/DL-16140-history-followup`, HEAD `9084878eaa93ea4fe39df0f376afa4456c5fec55`, upstream 없음. 이동 전후 Git index bytes/entries 동일, staged·unstaged·untracked 변경 0. ignored env 6개는 값 열람/변경 없이 hash·inode·권한·크기·mtime·ignore 동일성을 확인했다. 대상 경로 충돌/열린 파일·cwd 프로세스 없음. 다른 세션의 checkout/브랜치/프로세스는 변경하지 않았다.
- Git 등록은 새 위치만 가리키고 옛 checkout은 없다. 옛 상위 디렉터리에는 도구 메타데이터 `.codex-worktree-name`만 남아 보존했으며 제품 작업본은 없다. 복제 작업본·symlink를 만들지 않았다. `attach_worktree`로 새 경로를 붙이고 `remove_attachment`로 옛 연결만 제거했으며, 이 채팅의 attachment는 새 경로 하나만 남았다(도구 payload `managed:false`). 새 위치에서 실제 명령 cwd/Git 상태를 확인했다.
- **도구 한계:** `read_thread(includeTurns:false)`의 채팅 기본 cwd 메타데이터는 attach 후에도 옛 경로를 반환한다. 현재 도구에는 직접 cwd 변경 기능이 없고, 지원 UI 확인도 CUA helper의 `No such file or directory` 오류로 시작하지 못했다. 런타임 DB를 직접 고치거나 옛 경로를 재생성하지 않았다. 파일·Git·attachment 이전은 완료했지만 채팅 기본 cwd 갱신은 미완료이므로 명령은 반드시 위 새 경로를 명시한다.
- 기존 업무 상태 유지: 제품 구현/커밋/push/PR/배포 지시 전 대기. PM 답변용 초안만 제공했으며 외부 게시하지 않았다. 남은 확인은 (1) 기공소 변경 안내 외 랜딩 없는 알림 종류의 사실 확인, (2) 해당 푸시→센터 진입 시 `ALL` 기본 탭 사용에 대한 PM 정책 확인이다. 소속 전달/API 세부 계약은 별도 개발 연동 확인이며 일정 답변 초안은 배포 실행 승인이 아니다. 위치 이전을 추가 구현/정책 확정으로 확대하지 않는다.

## 2026-11-25 개발 범위 조사 — 기존 소속별 알림센터 경로 재사용 가능, 미구현

- 사용자 요청: 일정 검토보다 개발 내용을 먼저 파악한다. PM 댓글45314와 BE 댓글45301을 기준으로 어드민 소비 타입/표/CSV, 양앱 푸시 읽음·소속 전환·알림센터 진입, 공개 Swagger를 읽었다. 제품 코드·Jira·PR·배포 변경, 서버/기기 실행, 테스트 실행은 하지 않았다. 아래 PM 답변 기록의 “양앱 후속 수정 필요”는 **기존 경로 재사용과 BE payload 선택에 따라 실제 수정 범위가 달라진다**는 이번 조사로 구체화한다.
- Git: 웹 전용 worktree/브랜치/HEAD는 아래 준비 기록 그대로 clean. Office 로컬 main은 `8d620786c984dab473b81bdb4a0701153a4616c4`, 이번 fetch의 최신 `origin/main`은 `dd9fc9a2812b1eb98866b97a5f38451e1a546fd5`이며 로컬 checkout을 pull/switch하지 않았다. 관련 알림 코드 차이는 없고 RootNavigator/AllScreens/navigation 타입 변화는 DemoScreen 추가임을 대조했다. Lab 로컬/원격 main은 `12cd290e4344065ac030f6a64696df4426a8b59c`. 구현 시작 시 각 앱 최신 main과 별도 release 대상을 다시 확인한다.
- 어드민 최소 범위: `shared/models/src/message/message.types.ts`의 실제 소비 DTO, `admin/src/lib/Message/useMessage{Notification,Push,Email}Fields.tsx` 세 파일. 웹알림은 기존 읽음 여부 유지+읽음 일시/이벤트, 앱푸시는 읽음 여부/일시/이벤트, 이메일은 이벤트만 추가 대상이다. `message.apis.admin.ts`/`useMessageSmsQueries.ts`는 그대로 응답을 전달하므로 표시만으로 wrapper/query 변경이 필요하지 않다. 새 필터·이메일 읽음·templateType/deliveryId/appLandingUrl 표시·CRM 화면 확대는 범위 밖이다.
- CSV/과거 데이터: 표의 render/isDate가 CSV에 적용되지 않고 raw data+field/csvKey를 사용한다. 웹알림/푸시는 표 columns를 공유하고 이메일은 별도 csvColumns를 쓴다. 기존 원시값 내보내기 방식을 보존하면서 승인된 열을 연결하고, 읽음 true/false와 null/미존재, 과거 eventType=null, readAt=null을 구분해야 한다. 화면 일반 빈값 `-` 및 기존 Admin 날짜 포맷 재사용을 우선한다. 문구·열 순서·CSV 표시값 변환은 확정하지 않았으며 전역 exporter 개편은 하지 않는다.
- 실제 명세 확인: 코드에 명시된 `https://dev-api.dentlink.io/v3/api-docs`는 HTTP200이나 세 어드민 DTO에 공지된 신규 필드가 아직 없다. 앱 생성 스크립트의 `https://stg-api.dentlink.io/v3/api-docs`는 HTTP404다. **DEV 명세 누락/STG 명세 URL 404는 업무 API 미지원·미배포 증거가 아니다.** 대상 환경 Swagger 또는 BE의 명시 계약으로 타입·requiredness·eventType 값/라벨·readAt 날짜 형식을 확인해야 한다. 생성 파일 수동 수정 금지, 확인된 계약으로 기존 FE 파생 타입/생성 workflow를 따른다. 실제 인증 업무 API/발송 payload는 조회하지 않았다.
- 양앱 재사용 경로: `src/configs/constants/deepLink.ts`에 `notifications?employerId=<대상 소속>` → 기존 `NotificationCenterScreen`이 있고, `src/libs/useNavigationConfig.ts`가 소속 조회/갱신·접근 가능 여부 확인·소속 전환 후 이동한다. Office는 `requiresEmployeeContext` 경로와 기존 소속별 inbox 진입 테스트가 있으며, Lab도 employerId를 읽어 employee 전환 후 화면을 연다. 로그인/초기 실행의 지연 이동 경로도 기존에 연결돼 있다. 새 알림센터 화면이나 별도 소속 전환 기능을 새로 만들 필요는 없다. 정적 코드 확인이며 실제 OS 동작 성공을 보장하지 않는다.
- 우선 협의안: 상세 랜딩이 없는 푸시에 BE가 **FCM data.deeplink로 기존 대상 소속 알림센터 경로**를 넣고 deliveryId/제목/본문을 유지하면 기존 이동 흐름을 재사용할 수 있다. 환경별 Office/Lab scheme은 기존 설정을 따른다. 이는 BE 합의 전 제안이며, 알림함 응답의 appLandingUrl=null을 알림센터 자기 링크로 바꾸자는 뜻이 아니다. deeplink를 계속 생략해야 한다면 payload에 employerId를 주거나 별도 확인된 조회 계약이 있어야 FE에서 기존 경로를 구성할 수 있다. 현재 선택 소속으로 임의 대체하지 않는다.
- deliveryId만으로 대상 소속 식별 불가: 확인한 DEV 명세/앱 서비스의 `PATCH /office/notifications/inbox/read/push`, `PATCH /lab/notifications/inbox/read/push`는 deliveryId를 받아 void 응답을 처리하며 employer 정보를 반환하는 계약이 없다. 공개 알림 경로에서 deliveryId→employer 조회도 찾지 못했다. InboxNotificationDto에도 deliveryId/employerId가 없고 조회 자체가 소속 헤더에 묶인다. deliveryId와 알림함 항목 id를 같다고 가정하거나 특정 항목 자동 스크롤을 구현하지 않는다.
- 추가 검토사항: 양앱 `src/features/notifications/screens/NotificationCenterScreen.tsx`는 미읽음이 남아 있으면 최초 `UNREAD` 탭을 고른다(Office 364~373, Lab 386~391). 푸시 탭은 먼저 해당 안내를 읽음 처리하므로 **다른 미읽음이 남아 있을 때 방금 누른 안내가 기본 목록에서 숨겨질 수 있다**. 코드 기반 위험이며 재현 검증은 하지 않았다. 이 푸시 진입에 한해 `ALL`로 여는 방식을 제안하되 PM/사용자 승인 전 정책으로 확정하지 않는다. 현재 landBy=push는 분석 entryPoint에만 쓰이며 기본 필터를 바꾸지 않는다. 일반 종 아이콘 진입은 기존대로 보존한다.
- 앱 최소 수정 후보: BE payload 선택에 따라 양앱 `src/configs/utils/fcmHandler.ts`의 공통 진입 처리, ALL 진입이 승인되면 NotificationCenterScreen/진입 타입. 기존 deepLink/useNavigationConfig의 소속 전환은 재사용한다. 읽음 대기열/로그인 계정 guard/재시도는 navigation과 독립 유지하고 ChannelTalk·기존 상세 deeplink·중복 이벤트 처리를 보존한다. 새 resolver가 합의되지 않은 상태에서 생성 API 파일이나 새 조회 API를 만들지 않는다.
- 다음 결정/검증: BE와 FCM 센터 링크 제공 또는 employerId 제공 방식 및 어드민 추가 필드 계약을 맞추고, 푸시→센터 진입의 ALL 기본 탭 제안을 확인한 뒤 구현 범위를 확정한다. 구현 후 어드민 null/과거 데이터/CSV·기존 검색/미리보기/권한, 양앱 양OS의 사용 중/복귀/종료/로그인 후 진입·같은/다른/접근 불가 소속·읽음 성공/실패·기존 상세 이동·다른 미읽음이 남은 경우를 영향 범위에서 검증한다. 이번에는 일정 약속·제품 구현·새 앱 worktree/빈 Jira 카드 없이 조사 완료한다.

## 2026-11-25 PM 답변45314 확인 — 정책 방향 확정, 구현 지시 대기

- 사용자 요청은 [Yoonie 댓글45314](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45314)을 읽고 이 채팅에서 설명하는 것. 현재 커넥터로 원문(11/25 15:09 KST, 45306의 답글)과 바로 앞 대화를 확인했다. 제품 코드·Jira 변경·배포 없이 설명/개인 기록만 진행한다.
- 앱: 상세 랜딩 없는 푸시는 다른 화면을 보던 중에도 알림센터로 이동하는 방향. 앱 종료 후에는 **받은 푸시의 employer에 해당하는 알림센터**를 열고, 랜딩이 있으면 해당 페이지를 연다. 질문의 대상은 Office/Lab 양앱·iOS/Android다. “앞으로 모든 화면 랜딩 추가 예정”은 향후 방향 설명이며 이번에 모든 앱 화면을 추가하라는 범위로 확대하지 않는다.
- 어드민: 읽음을 확인할 수 있는 채널에 `isRead`·`readAt`, 안내 종류를 나타내는 `eventType` 표시를 요청했다. 기존 BE 계약에 대조하면 웹알림은 기존 읽음 여부 유지+읽음 일시/이벤트, 앱푸시는 읽음 여부/일시/이벤트, 이메일은 이벤트만 대상이다. `templateType`·`deliveryId`·`appLandingUrl` 신규 표시나 신규 필터는 이번 PM 요청에 포함되지 않았다. 열 순서/명칭과 CSV 값 표현은 아직 명시되지 않았다.
- 남은 계약 확인: BE 댓글45301의 랜딩 없는 payload 예시는 `deliveryId`만 있다. 이 정보에서 어떤 employer의 알림센터를 열어야 하는지 식별할 계약/조회 경로는 아직 확인되지 않았다. `employerId`가 실제 payload에 있는지 또는 다른 확정 경로로 찾는지 확인해야 하며, 현재 선택된 소속으로 임의 대체하지 않는다. 소속 없음/접근 불가 예외도 이번 댓글에서 새로 정해진 것은 아니다.
- 영향: 앞서 확인한 앱 코드는 딥링크가 없으면 읽음 요청을 큐에 넣고 이동을 생략한다. 따라서 이번 알림센터 이동 정책에는 양앱 후속 수정이 필요하다. 기존 “FE 수정 불필요”는 payload 생략 호환성만 설명한 결론이며 새 정책 구현 완료를 뜻하지 않는다. 이번에는 앱 코드를 재조사하거나 실행하지 않았다.
- 일정: 앞 댓글45311의 12/7 제안 이후 최신45314는 **11/30(월) 배포 가능 여부, 늦어도 11/27(금) STG 확인 희망**을 질문했다. 일정 확정/FE 가능 약속/배포 승인이 아니다. 웹 예정 PR 대상 `release/v1.95.0` 유지, 앱 release는 별도 확인 대상.
- 다음: 사용자 구현 지시가 오면 위 범위와 employer 식별 계약을 바탕으로 후속 카드/양앱 작업 공간·검증 범위를 구체화한다. 현재는 준비된 웹 worktree를 유지하고 대기하며 자동 댓글 폴링·메인 재보고 없음. 아래 준비 기록의 “PM 정책 답변 대기”는 이 답변으로 갱신된다.

## 2026-11-25 후속 작업 준비 — 발송 이력·랜딩 없는 푸시

- 후속 세션 등록·인계 완료: `알림 발송 이력·푸시 이동 후속 · DL-16140`, ID `01a2113c-9a63-7b61-989f-9b142991effd`, host local, 메인 프로젝트 폴더. 현재 사용자 요청과 일치하는 메인 turn metadata의 `gpt-6-astra`/`xhigh`를 확인한 뒤 명시 생성했고 새 세션 실제 첫 turn에서도 동일 적용을 확인했다. 최초 응답에서 컨텍스트/계약 확인 및 전용 공간 준비 시작을 확인했다. worktree 실제 생성·준비 완료는 담당 세션이 이후 기록하며 메인은 추가 폴링하지 않는다.
- 사용자 요청: [정책 문의 댓글45306](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45306)을 전달했으므로 PM 답변 전에도 가능한 작업 준비를 진행한다. 웹의 예정 PR 대상은 `release/v1.95.0`이다. 새 기능 세션·필요한 worktree 생성은 승인됐으며, 기획 정책 확정/제품 커밋·push·PR 생성·merge·배포 지시로 확대하지 않는다.
- [BE 답변45307](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45307)은 랜딩 화면을 Yoonie·Frankie가 정해 달라는 답변이다. 랜딩 정책이나 어드민 표시 범위가 확정된 답변은 아직 없다. 답변 자동 폴링 없이 사용자가 전달하면 이어간다.
- 독립 후속 세션 하나가 어드민 웹 준비 및 향후 Office/Lab 공통 정책을 이어받는다. 기존 통합알림센터 세션의 보관 상태는 유지한다. 웹 주 checkout `feat/DL-17583`는 출력 세션이 사용 중이므로 새 웹 worktree를 분리하며, 별도 프로젝트 폴더나 앱 worktree는 지금 만들지 않는다.
- live 원격/fetch: `origin/master`=`9084878eaa93ea4fe39df0f376afa4456c5fec55`, `origin/release/v1.95.0`=`b0e04eafe00e86836f472bea114e5fce867b4cad`. 기본 규칙에 따라 최신 master에서 새 `feat/DL-16140-history-followup`를 준비한다. 기존 원격 feat/DL-16140 계열은 재사용/삭제하지 않는다. master와 release는 ancestry 3/3이며 해당 어드민·메시지 경로 diff는 없다. 향후 PR 시 전체 diff를 확인하고 관계없는 release 동기화는 임의 실행하지 않는다.
- 선행 준비: 생성 도구로 웹 worktree 생성·브랜치 검증, 동일 저장소 main의 eligible ignored/untracked `.env*` 불투명 복사·동일성 확인, 확정된 API 계약과 실제 소비 타입/화면/CSV 연결 대조, null/과거 데이터 및 기존 필드 보존 검증계획 정리. 아직 UI 표시 열·문구·필터·앱 기본 랜딩을 임의 구현하지 않는다. 생성 모델 파일 수동 편집 금지, 필요 타입 변경은 생성 워크플로와 FE 파생 타입 경계를 따른다.
- PM 질문은 개발 용어 없이 A기공소 주문→B기공소 변경→A에 안내 푸시가 도착하는 사례로 공유했다. 결정할 것은 (1) 앱 사용 중/종료 후 진입을 포함해 그대로 유지 또는 알림센터 등으로 이동, (2) 어드민 웹알림·앱푸시·이메일 이력에 필요한 표시 정보다. 이메일 읽음은 이번 계약에 없다. 치과/기공소 PC·모바일웹 알림함의 UI 변경은 현재 범위에 없다.
- 준비 완료: managed worktree `/Users/parkjongsun/.codex/worktrees/notification-history-followup/dentlink-client`, 실제 브랜치 `feat/DL-16140-history-followup`, HEAD `9084878eaa93ea4fe39df0f376afa4456c5fec55`. `create_worktree` 등록 성공 및 이 채팅의 cwd 연결을 확인했다. 주 checkout의 출력 작업은 그대로 두고 새 worktree만 사용한다. 제품 추적 파일 변경 0, 제품 commit/push/PR 없음.
- env 상속: 같은 저장소 주 worktree에서 eligible ignored/untracked 6개(`admin/.env.development`, `clinic/.env.development`, `e2e/.env.development`, `e2e/.env.staging`, `lab/.env.development`, `lab/.env.local`)를 내용 열람 없이 독립 복사했다. 파일별 byte equality·ignore·untracked·독립 inode·제한된 접근 권한을 확인했다. 서버/브라우저/앱/의존성 설치/테스트는 실행하지 않았다.
- 다음 시작: 사용자가 PM 답변을 전달하면 **어드민 표시/CSV 범위와 앱 사용 중·종료 후 푸시 진입 정책**을 확정하고, 필요한 BE 타입/대상 환경 계약을 확인한 뒤 구현 범위를 정한다. 준비는 완료했으며 이 채팅에서 대기한다. 자동 댓글 조회·메인 재보고·기존 보관 세션 재개 없음.

### 준비 결과 — 소비 타입·최소 변경안 (미구현)

- 타입 경로: `shared/models/index.ts`의 `MessageTypes`/`MessageApisAdmin` → `shared/models/src/message/message.types.ts`의 `NotificationListDto = NotificationListAdminDto`, `PushListDto = PushListAdminDto`; 이메일은 수기 `EmailListDto`. `message.apis.admin.ts`는 `ApiResponseDto<각 DTO[]>`를 그대로 반환하고 `admin/src/lib/Message/useMessageSmsQueries.ts`가 소비한다. 목록 API/query/cache 변경은 필드 표시만으로 필요하지 않다.
- 생성 경로: 루트 `pnpm generate:api-type` → `@dentlink/models`의 `swagger-typescript-api generate`, 기본 입력 `https://dev-api.dentlink.io/v3/api-docs`, 출력 `shared/models/src`. 현재 체크인 `data-contracts.ts`의 해당 DTO에는 신규 필드가 없다. 이번에는 생성 명령·live Swagger/실제 업무 API 조회를 하지 않았으며, 실제 환경 반영·정확한 자료형/enum/requiredness는 미확인이다. 신규 필드의 이름과 아래 BE null 조건만 확정 계약으로 유지한다.
- 최소 타입 변경 후보는 `shared/models/src/message/message.types.ts`다. 구현 승인 후 대상 환경의 Swagger 또는 BE 확정 계약에 맞춰 기존 생성 타입을 기반으로 FE 파생 타입을 확장한다. 재생성이 필요한 경우 생성 결과를 수동 보정하지 않고, nullable 차이는 기존 `notifications.types.ts`의 `Omit` 기반 파생 패턴처럼 FE 계층에서 처리한다. 다른 채널의 `MailTemplateType`을 푸시/웹알림 enum으로 임의 재사용하거나 `deliveryId`의 숫자/문자열 타입·날짜 형식을 추정하지 않는다. `shared/models/index.ts`의 기존 export 경계는 재사용한다.

| 파일 | 정책 확정 후 가능한 최소 변경 |
| --- | --- |
| `admin/src/lib/Message/useMessageNotificationFields.tsx` | 승인된 신규 웹알림 컬럼만 추가. 기존 `isRead`, 수신자·제목/내용·서비스·웹 랜딩·발송일 보존 |
| `admin/src/lib/Message/useMessagePushFields.tsx` | 승인된 읽음/추가 정보 컬럼만 추가. 발송 상태·OS·기존 deeplink 보존 |
| `admin/src/lib/Message/useMessageEmailFields.tsx` | 승인된 `eventType`을 `csvColumns`/이를 펼치는 표에 반영. 이메일 읽음 기능 추가 안 함 |
| `admin/src/pages/notifications/{web,app-push,email}/index.tsx` | 기존 query/페이지네이션/권한/미리보기 연결 유지. CSV용 표시값 변환이 별도 승인되는 경우에만 로컬 연결 변경 검토 |

- CSV 확인점: 웹알림·앱푸시 목록은 표와 같은 `columns`, 이메일은 별도 `csvColumns`를 넘긴다. `DataGrid/DataFunctions.tsx`는 원본 data와 `field/csvKey`를 `CSVLink`에 넘기며 `render`/`isDate`를 실행하지 않는다. 따라서 화면의 읽음 문구·날짜 포맷과 CSV 원시값은 별개다. 신규 CSV 열/값 형식/빈값 정책을 확인하고, 전역 exporter 변경으로 확대하지 않는다. 기존 다운로드는 현재 조회한 페이지의 data 기준이며 전체 다운로드로 바꾸지 않는다.
- 기존 화면의 일반 null/undefined/빈 셀은 `DataGrid/dataList.utils.ts`에서 `-`로 표시한다. 날짜는 공용 `formatDate`와 Admin 날짜 포맷을 사용한다. 현재 웹알림의 읽음 renderer는 `undefined`만 별도 처리하므로, 신규 푸시 읽음 값의 미존재/null을 false로 간주하지 않도록 계약 확인이 필요하다. 새로운 빈값 문구는 임의 확정하지 않는다.
- 공용 DTO를 쓰는 `admin/src/components/CRM/CrmNotificationTimeline.tsx`와 `admin/src/components/Notification/EmailPreviewModal.tsx`는 회귀 확인 대상이다. 이번 표시 요구가 이 화면까지 확정된 것은 아니므로 UI 확장 대상에 자동 포함하지 않는다. 기존 검색 필터와 `Find*ListQuery`도 그대로 유지한다.

### 후속 검증 계획·Jira 경계

- 계약: 대상 BE 환경의 세 GET 응답/명세에서 자료형·requiredness·enum·시간대 표현을 확인한다. `appLandingUrl=null`, 미읽음 `readAt=null`, 구 발송분 `templateType/eventType/deliveryId=null`, 폐기/테스트 템플릿의 `eventType=null`을 구분하고 새 필터 지원은 별도 계약 없이는 추가하지 않는다.
- 표시/CSV: 새 정상 데이터·미읽음 false·과거 null·필드 미존재·긴 값으로 표/CSV의 열·순서·원시값 또는 승인된 표시값을 확인한다. null 날짜를 epoch/현재 시각으로 만들거나 미확인을 안읽음으로 오인하지 않는지 확인한다. 기존 내용·랜딩 URL·사용자 링크·필터/페이지 이동·로딩/빈 목록·이메일 미리보기·MESSAGE READ 권한 및 공용 DTO 소비 화면의 기존 동작을 보존한다.
- 구현 후 검증은 변경 파일 lint, `pnpm --filter dentlink-admin-web type`, `pnpm check:admin-dlos`와 영향 범위 화면/CSV 확인을 기본으로 한다. 공용 타입의 실제 영향이 있으면 해당 소비 제품까지 타입 확인한다. PR 승인 시에만 저장소 E2E 영향 가드와 release 전체 diff를 확인한다. 이번 준비에서 실행 검증을 했다고 기록하지 않는다.
- 앱은 메인의 11/25 정적 조사 결과를 재사용했다. title/body 유지+data.deeplink 생략 호환성은 확인 범위이나 신규 payload 발송·양OS runtime·서버 읽음 성공은 미검증이다. PM이 이동 정책을 바꾸면 양앱 최신 main·별도 앱 release·현재 상태/종료/로그아웃 뒤 진입·기존 딥링크 회귀를 각각 확인한다. 지금 앱 worktree/빈 카드를 만들지 않는다.
- 현재 Atlassian 커넥터의 Innovaid 접근을 확인하고 DL-16140의 하위/연결 목록 및 열린 자식·관련 제목 검색을 읽었다. 확인 범위에서 이번 후속에 맞는 열린 제품 카드는 없었다(검색의 다른 발송/딥링크 카드는 별개 작업). 확정 후 어드민 작업 카드부터 구체화하고 앱 카드는 실제 이동 변경이 필요할 때 제품별로 준비한다. 이번 Jira 생성/수정/상위 댓글 게시 없음.

## 2026-11-25 추가 계약 안내 검토 — 댓글45301

- [Leo 댓글45301](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45301)은 어드민 발송 이력 조회 응답의 비파괴 필드 추가와 FCM `deeplink` 생략 계약을 안내한다. 구현 지시나 PM의 랜딩 정책 확정으로 해석하지 않는다.
- `/admin/messages/notifications`: `appLandingUrl`, `readAt`, `templateType`, `eventType`, `deliveryId` 추가, `isRead`는 기존 필드다. `/admin/messages/pushes`: `isRead`, `readAt`, `templateType`, `eventType`, `deliveryId` 추가. `/admin/messages/emails`: `eventType` 추가.
- BE 안내상 과거 발송분의 `templateType/eventType/deliveryId` 및 이벤트 미등록 템플릿의 `eventType`은 null 가능하다. 미읽음의 `readAt`, 랜딩 없는 `appLandingUrl`도 null이다. 실제 대상 환경 배포/응답은 이번에 확인하지 않았다.
- 현재 어드민 API는 응답을 그대로 반환하고 명시된 표 columns만 표시한다. 관련 `admin/src/lib/Message/useMessage*Fields.tsx`, `shared/models/src/message/message.types.ts`와 참조 `data-contracts.ts`에는 신규 필드 표시/타입 반영이 없다. 기존 필드 유지 조건에서 새 필드 추가만으로 기존 화면 수정이 필수인 것은 아니지만, 신규 정보를 어드민에서 보려면 타입·표·해당 CSV 및 null 표시를 반영해야 한다. 필터 지원은 이번 응답 필드 추가 공지만으로 추정하지 않는다.
- 웹 조사 위치는 타 세션 작업 중인 `feat/DL-17583@22379c5b9`이며 위 어드민/메시지 파일은 로컬 `origin/master`와 차이 없음. 제품 파일·브랜치를 변경하지 않았다. 양앱 main HEAD는 아래 검토와 동일하며 딥링크 없는 탭은 읽음 요청 후 이동을 생략한다.
- 이전의 'FE 수정 불필요'는 **딥링크 생략 호환성**에 대한 결론이다. PM이 알림센터 등 대체 랜딩을 결정하면 양앱 후속 구현이 필요하다. 현재 정책은 미확정이며, 코드·Jira 변경이나 런타임 테스트 없이 검토만 완료했다.

## 2026-11-25 후속 문의 검토 — deeplink 없는 공지성 푸시

- [DL-16140 댓글45295](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45295): Leo가 `data`에 `deliveryId`만 있고 `deeplink` 필드를 생략할 때 앱 동작을 질문했다. 메인에서 읽기 전용으로 확인했으며 보관된 기능 세션은 재개하지 않았다.
- Office main `8d620786c984dab473b81bdb4a0701153a4616c4`, Lab main `12cd290e4344065ac030f6a64696df4426a8b59c` clean·실조회 원격 main 동일. 양앱 Firebase 초기/복귀 및 Notifee 초기/foreground/background 탭 경로가 딥링크 검사 전에 `queuePushNotificationRead`를 호출한다. 이후 deeplink가 없으면 navigate/openURL을 실행하지 않으며 알림센터/상세로 자동 대체하지 않는다.
- 읽음은 유효한 deliveryId를 별도 대기열에 저장하고 로그인·앱 active·화면 준비 조건이 되면 Office `/office/notifications/inbox/read/push`, Lab `/lab/notifications/inbox/read/push`로 요청한다. 링크 부재로 읽음 요청이 생략되지는 않지만 네트워크/API 성공까지 보장하는 표현은 하지 않는다.
- 표시 코드 `notifee.ts:53`는 title/body와 OS 권한을 확인하며 deeplink가 필수는 아니다. 따라서 **기존 제목·본문을 유지하고 data.deeplink만 생략하는 경우 FE 수정 불필요**다. 전체 메시지가 문구 없이 deliveryId만 있다면 foreground 로컬 알림은 생성하지 않는 별개 조건이다.
- 코드 근거: Office `fcmHandler.ts:160,379,819,901,930`, Lab `fcmHandler.ts:124,402,842,927,957`; 이벤트 등록은 양앱 `useNavigationConfig.ts` 및 `index.js`, 읽음 대기열 실행은 `RootNavigator.tsx`에 연결되어 있다.
- 이번 범위는 코드 검토다. 실제 신규 payload 발송·OS별 실행/화면 QA·서버 읽음 성공은 미검증이며 제품/Jira/배포 변경 없음. 현재 답변 이후 자동 후속 확인이나 폴링하지 않는다.

## 당시 상태 — 2026-11-23 상용 반영·세션 보관 완료

- 사용자 확인으로 이번 릴리즈 작업을 마감했다. 웹 **v1.94.0**→master PR #4942(`96bdacda6`), Office **v2.2.5**→main #361(`8d620786`), Lab **v1.0.6**→main #54(`12cd290`) 병합 확인 이력은 아래에 보존한다.
- 앱 Production은 Office iOS/Android **v89**, Lab iOS/Android **v22** 게시·활성·100% 완료다. 사용자 iOS 적용 확인과 에이전트 검증 범위는 아래 상세와 구분한다. 치과 기존 설치에서 OTA가 바로 적용되지 않았던 원인은 미확정이며, 재설치 해결을 모든 사용자에게 필요한 조치로 일반화하지 않는다.
- DL-17533 결제 내역과 관련 QA까지 구현·병합·배포된 범위다. DL-17535·DL-17469 등의 기존 의도적 보류는 별도 요청 시에만 재개한다. Jira 개별 workflow 상태를 이번 정리로 임의 변경하지 않았다.
- 메인 점검에서 이 `통합알림센터세션`과 마케팅 동의 세션의 **보관 상태**를 실제 보관 목록으로 확인했다. 기록은 개인 컨텍스트에 유지하며 새 요청 시 메인 또는 새 작업 세션에서 읽는다. FE 메인은 보관하지 않는다.
- 로컬은 웹 master/양앱 main의 기본 checkout 각1개만, 원격 기본 브랜치와 일치·모두 clean이다. 미사용 번역 시트 인증 파일은 용도 확인 후 메인에서 삭제했다. 상세 로컬 정리·보존 경계는 [FE 메인 정본](dentlink-fe.md) 최상단을 따른다.
- 추가 구현·QA·배포·자동 폴링 없이 마감. 다음 작업은 웹 최신 origin/master, 앱 최신 origin/main에서 시작하며 삭제된 작업 경로를 그대로 재사용하지 않는다.

> 아래 날짜별 내용은 진행 이력이다. '미머지/미배포/현재 상태/QA 대기/아직 보관하지 않음'은 해당 단계의 관찰이며, 위 최종 상태를 되돌리는 지시가 아니다. 정책·API·제외 범위·검증 증거와 미확정 원인은 보존한다.

## 2026-11-23 최종 마감 — release 병합 확인·로컬 릴리즈 브랜치 삭제·세션 보관

- 사용자 요청: 완료된 릴리즈의 로컬 브랜치/worktree까지 정리한 뒤 이 알림센터 세션 보관. 원격 브랜치와 기본 저장소는 유지.
- 실제 GitHub 확인: 웹 #4942 release/v1.94.0→master `96bdacda626443fcdede93e0b6c82dcd8c8fe1cd`, Office #361 release/v2.2.5→main `8d620786c984dab473b81bdb4a0701153a4616c4`, Lab #54 release/v1.0.6→main `12cd290e4344065ac030f6a64696df4426a8b59c` 모두 MERGED. 사용자 머지이며 에이전트 머지 실행 없음.
- 각 로컬 release tree와 origin/master·main tree 동일(차이0) 확인 후 기본 checkout을 master/main으로 switch·fast-forward하고 로컬 release/v1.94.0·release/v2.2.5·release/v1.0.6 삭제. 현재 세 저장소 각 기본 checkout1개, 로컬 브랜치 웹 master·양앱 main만. 추가 작업 worktree 없음. 웹 기존 미추적 lab/scripts/i18n/ 개인 인증 파일 내용 미열람·미삭제 보존. 양앱 clean.
- 원격 branch·tag·PR 삭제 안 함. 추가 코드·배포·테스트 없음. 상용 CodePush Office v89/Lab v22 활성 완료 및 사용자 iOS 적용 확인은 위 기록 유지; 치과 기존 설치 미적용 원인 미확정.
- 개인 정본·FE 요약·Claude 메모리·로컬 Codex 메모리 갱신/정본 push 후 현재 알림센터 기능 세션을 보관하는 순서. FE 메인이나 무관한 세션은 보관하지 않음.
- 이후 재개 시 정리 전 worktree 경로는 사용하지 말고 기본 checkout 및 최신 원격 상태 확인. 보류 항목/새 QA는 새 사용자 지시 있을 때만. 자동 polling·배포·추가 정리 없음.

## 2026-11-23 마감 — 상용 적용 사용자 확인·정리 완료

- Production 게시·활성화 완료 유지: Office iOS/Android v89(target 2.2.5), Lab iOS/Android v22(target 1.0.6). 이번 배포 실행은 완료했으며 추가 배포 필요 없음.
- 사용자 실기기 확인: 기공소 iOS는 적용됨. 치과 iOS는 기존 설치에서 앱 버전이 `2.2.5`까지만 보였고, 앱 완전 삭제 후 재설치하니 적용됨. 사용자가 확인한 사실이며 에이전트 단말 재현/전체 QA 완료로 확대하지 않음.
- 조사한 범위: Office Production v89 enabled·100%·target2.2.5 및 저장소 production plist 배포키 일치. 실제 SDK update_check 경로 조회에서 Office v89/Lab v22 둘 다 HTTP200·is_available=true·mandatory=true·update_app_version=false 확인. 앱은 시작 시 확인하고 필수 업데이트는 다운로드 후 IMMEDIATE 적용. 단순 활성화 대기로 단정할 근거 없음.
- 기존 치과 설치에서 미적용 원인은 **미확정**. 단말 조회/다운로드/설치 실패·롤백 등을 특정하지 않음. 재설치가 해결됐다고 코드 수정 필요성이나 일반 사용자 재설치 필요를 단정하지 않음. 재발 시 단말 환경·설치 경로·적용 로그를 확보해 별도 조사. 이번 추가 코드 변경 없음.
- 사용자가 release→main PR 치과 #361·Lab #54를 직접 머지하기로 함. 에이전트는 머지하지 않고 이후 머지 결과 자동 조회/폴링하지 않음. 이전 기록의 Open은 생성/마지막 확인 시점 상태이며 현재 머지 완료로 추정하지 않음.
- 로컬 최종 재확인: 웹86d294600(release/v1.94.0)·Office b0f72945(release/v2.2.5)·Lab6e00a8d(release/v1.0.6), 각 checkout1개·main/master+release만. 양앱 clean. 웹의 기존 미추적 lab/scripts/i18n/ 인증 파일 보존·내용 미열람. 추가 삭제할 브랜치/worktree 없음. 새 서버/기기 실행하지 않음.
- 정리: 개인 정본·FE 요약·Claude 메모리와 로컬 Codex 메모리 갱신. 팀 PR 설명은 이미 공개 상태 반영; 추가 Jira/Notion 변경을 임의로 만들지 않음. 다음 사용자 QA/새 요청까지 대기.

## 2026-11-23 — 양앱 Production CodePush 활성화 완료·release→main PR

- 사용자 승인: 앱만 상용 CodePush 및 필요한 PR·문서/메모리/로컬 정리 점검. 최초 비활성 유지 지시 후 사용자가 **이번 비활성 패키지 모두 활성화**를 추가 승인. 치과 iOS v89는 당시 이미 활성(실행자 단정 안 함), 나머지 치과Android v89·Lab iOS/Android v22는 에이전트가 활성화. PR 머지·웹 배포·스토어 업로드/출시는 하지 않음.
- 소스: 치과 release/v2.2.5 `b0f72945c4b98aef44799d730eeb153ade1aa9c3`, 기공소 release/v1.0.6 `6e00a8ddeb704c56f455a2a6ae144bda17763b32`. 로컬/원격 일치·clean. main 및 기존 Production 태그(치과 v2.2.5.88, 기공소 v1.0.6.21) 대비 ios/android/package.json/yarn.lock/native patches 변화 없음. STG 검증·사용자 QA 이력 재사용, 기기/E2E 전수검사 반복 안 함. 스토어 공개 상태·상용 BE 반영까지 확인한 것은 아님.
- Production: 치과 iOS **v89**, Android **v89** (target 2.2.5); 기공소 iOS **v22**, Android **v22** (target 1.0.6). 네 건 모두 **mandatory·rollout100·isDisabled=false**로 대상 버전에 공개. 게시 후 label/target/hash 대조, 활성화 후 각 라벨 재조회 확인. 스토어 새 바이너리 배포와 구분. Office iOS 업로드 후 검토 요청으로 일시 중단, 재개 시 이미 게시된 v89는 건너뛰고 나머지 3건 완료. 앱/플랫폼별 TMPDIR 격리·순차 빌드, index.js 명시.
- PR 생성: [치과 #361](https://github.com/Innvoaid/dentlink-app/pull/361) release/v2.2.5→main, [기공소 #54](https://github.com/Innvoaid/dentlink-lab-app/pull/54) release/v1.0.6→main. 둘 다 Ready/Open·미머지, 배포 결과 본문 반영. Deploy 라벨 미부여: 해당 CI 실제 명령은 Development라 이번 Production CLI와 구분. PR 머지 시 태그/GitHubRelease 워크플로는 별도.
- 로컬 정리 재점검: 웹/양앱 checkout 각1개, 로컬 main(master)+현재 release만. 양앱 clean. 웹은 기존 보존 대상 lab/scripts/i18n/ 인증 파일만 미추적; 비밀 파일 내용 미열람·미삭제. Metro·Android emulator·Simulator 앱·Reactotron·웹 dev server 없음, 부팅 iOS기기/3000·3005·8081·8082 listener 없음. 추가 삭제할 작업 없음, 기존 세션 정리 상태 유지.
- 제품 소스 변경·DEV/STG 재배포 없음. 기존 QA Jira 상태를 비활성 업로드만으로 완료/공개 처리하지 않음. 개인 체크포인트·FE 요약·Claude 메모리 동시 갱신.
- 다음: 사용자가 Production 실기기 확인. release→main PR 머지는 별도 대기. 사용자 요청 전 추가 배포/머지/리뷰 폴링 없음. 앱 적용: useCodePush가 앱 시작 때 checkForUpdate, 필수 업데이트는 다운로드 후 IMMEDIATE 적용. 비활성→활성 전환 자체의 별도 대기 기간은 없고 단말의 확인/다운로드 시점은 다름. 완전 종료 후 실행 안내. 필요한 확인 화면: 알림 진입/설정·권한 안내·푸시 랜딩, 치과 결제 내역/청구서 View. 실제 Production 단말 적용·크래시 무발생을 에이전트가 검증한 것으로 쓰지 않음.

## 2026-11-23 저녁 — 이번 릴리즈 상용 배포 전환·로컬 정리 (당시 상태)

- 사용자: 이번 릴리즈 웹·앱은 상용 배포 단계, 로컬 작업 종료. 알림센터 포함 이번 릴리즈 worktree·로컬 브랜치 정리 완료(상세 dentlink-fe.md 2026-11-23). 이후 요청 대기.

## 2026-11-23 저녁 — DL-17533 QA 보완 PR·배포 완료 (이력)

- 사용자 QA 요청: 결제 내역 주문 번호 밑줄색(공용 Typography 기본 mono400 → information), 결제 내역·Billing Statements 탑 버튼(공용 ScrollTopButton·useListScroll), 검색·상태 필터를 ListHeaderComponent로 옮겨 함께 스크롤. 치과앱만.
- 브랜치 QA/DL-17533(머지된 feat/DL-17533 재사용 불가, 앱 PR 템플릿 QA 규칙), worktree `~/Repository/dentlink-app-dl17533-qa`, 8f7c8c7f. PR Innvoaid/dentlink-app#360 → release/v2.2.5. 테스트 17건·tsc 기존 7건·린트 통과, 로컬 DEV iOS·Android 확인(검색 입력 중 키보드 유지 포함). 확인용으로 메인 checkout에 잠시 적용한 패치는 되돌림. 머지·CodePush 전.
- 마감: 사용자 #360 머지(b0f72945). 치과앱 release/v2.2.5 CodePush STG iOS v362/Android v361, DEV iOS v160/Android v160(네이티브 변경 없음). Jira DL-17533 댓글. QA worktree·로컬 브랜치 삭제(PR head 동일), 치과앱 기본 checkout release/v2.2.5 clean. 사용자 QA·새 요청 대기.

## 2026-11-23 저녁 마감 — DL-17533·DL-17590 배포 완료 (이력)

- 웹 #4940·치과앱 #359(b882f649) 사용자 release 머지, 웹은 사용자 STG 재배포. 치과앱 release/v2.2.5 CodePush: STG iOS v361/Android v360, DEV v158/v158(네이티브 변경 없음). 기공소앱은 변경 없음(재배포 불필요). Jira DL-17533·17590 배포 댓글, 이후 사용자가 READY FOR QA로 이동(확인). DL-17557·DL-17548·DL-17202는 완료. DL-17202 제목 "[치과앱] 알림센터 연계 크레딧·청구서·결제 내역 목록 추가"·설명 추가 범위 반영.
- 로컬 정리: DL-17533 worktree·로컬 브랜치, 웹 feat/DL-17590 로컬 브랜치 삭제(머지 head와 동일). 치과앱 기본 checkout release/v2.2.5, 웹 알림센터 worktree origin/release/v1.94.0 detached. 확인용 Metro·에뮬레이터·시뮬레이터·Reactotron은 사용자가 닫으면 됨.
- 다음: 사용자 QA·새 요청 대기. 보류 DL-17535·17469 등은 지시 시만. BE 필드 삭제 후 Swagger 재생성.

## 2026-11-23 저녁 — DL-17533 결제 내역 앱 화면·DL-17590 마침표 통일 PR (이력, 이후 머지·배포됨)

- 범위(사용자 확정): 치과 앱만. 새 화면은 Payment History 하나(웹 모바일 디자인·API 그대로, 검색·상태 필터/개수·펼침 Order Date/Payment Method·주문 상세 이동·권한 OWNER/PAYMENT_MANAGER). 결제(체크박스·Pay Now)·웹뷰·PDF(Invoice/Receipt/Statement) 제외. Statements 카드에 View(청구서 번호 keyword로 결제 내역 이동, NO_CHARGE 비활성) 추가. 딥링크 `billing/payment-history?employerId=`(Statements와 동일 형태)·웹 URL 변환 추가.
- DL-17590(디자인QA): Retention Type 설명 끝 마침표를 웹 규칙(끝 마침표 없음)으로 통일. 앱 4개·웹 SCRP 2개. 문장 사이 마침표는 유지.
- PR: 치과 앱 Innvoaid/dentlink-app#359(feat/DL-17533 → release/v2.2.5, worktree `~/Repository/dentlink-app-dl17533`), 웹 Innvoaid/dentlink-client#4940(feat/DL-17590 → release/v1.94.0, E2E 가드 NO_IMPACT). 단위 테스트 추가·통과, tsc 기존 7건 외 추가 없음. App.test·useProfileMarketing 실패는 release 동일(기존). 기기 실행 검증 전, Jira 상태 변경·배포 없음.
- 후속(같은 날): 사용자 지시로 카드 펼침 토글 제거, Order Date·Payment Method 항상 표시(40ea2c39, PR 반영). Receipt·Invoice는 범위상 제외 유지. 로컬 DEV(iPhone 17 Pro·Android API 36, 메인 checkout을 feat 커밋으로 detach한 Metro)에서 목록·필터(Canceled/Refunded)·검색(서버 개수 일치)·주문 상세 이동·Statements View·딥링크 확인. Retention Type 문구는 설문 Next가 단계마다 저장해서 기기 확인 생략(코드 확인). 처음에 설치된 DEV 앱 대신 STG 빌드를 임의로 시작했던 실수 → 사용자 지시로 로컬 DEV 기본 규칙 추가.
- DL-17590 최종(사용자 재지시): 끝 마침표만 제거, 문장 사이 마침표("…with a screw. Ships as…")는 유지. 잠깐 쉼표로 바꿨던 커밋은 되돌림(웹 07b906cba #4940, 앱 487ce11b #359 push, PR 설명 복원). 웹·치과 앱 4개 문구 완전 동일.
- 마감(11/23 17시대): 웹 #4940 사용자 머지(86d294600). 앱 #359 CodeRabbit 2건: 토글 접근성은 토글 제거로 해소, 건수 조회 실패 시 (0) 표시는 건수 없이 표시로 수정(f5c56bad, 필터 테스트 추가), 답글·resolve 완료. Jira: DL-17533·DL-17590 → Ready for Deploy(전환명 "요구사항에 대해 개발 완료") + 결과 댓글, DL-17202 설명에 추가 범위(결제 내역·Statements View) 반영 + 댓글. 앱 #359 머지·CodePush 전.

## 2026-11-23 마감 — 이번 release 알림센터 FE 작업 종료 (당시 상태)

- 사용자가 Jira DL-17557·DL-17548을 READY FOR QA로 변경(확인). DL-17541·17542·17545·17556 완료. 사용자 판단: 이번 release(웹 v1.94.0·치과 v2.2.5·기공소 v1.0.6)에 지금까지 나온 FE 작업은 모두 완료. 앱은 STG·DEV CodePush 완료, 웹 배포는 사용자.
- 정리: DL-17548 세션(비실행, PR 머지)의 worktree `dentlink-client-dl17548`·`dentlink-app-dl17548`(clean, 머지 head와 동일)과 로컬 feat/DL-17548 삭제. ~/.codex 아래 Codex worktree는 손대지 않음.
- 다음: 사용자 QA 결과·새 요청 대기. BE 필드 삭제 후 Swagger 재생성, 보류 DL-17535·17533·17469는 지시 시만.

## 2026-11-23 저녁 — 앱 release CodePush 완료·로컬 정리 (당시 상태)

- 사용자 지시(웹은 사용자가 직접 배포, 앱만 STG·DEV, BE 상태 무관): 치과 release/v2.2.5(ebb4febf) STG iOS v360/Android v359·DEV v157/v157, 기공소 release/v1.0.6(6e00a8d) STG v76/v76·DEV iOS v54/Android v53 게시·활성. 포함: DL-17541 리뷰 후속·DL-17557·구 API/pushEnable 정리, 치과는 DL-17548(타 세션 머지분) 포함. 네이티브 변경 없음 확인. Jira DL-17557 배포 댓글(45249), 상태는 Ready for Deploy 유지.
- 웹 PR #4935·#4938 포함 release/v1.94.0 배포는 사용자가 진행. 로컬 정리: 머지된 feat/DL-16140·api-cleanup·DL-17541·DL-17557(양앱), feat/DL-16140·api-cleanup·pushenable-type-cleanup(웹) 로컬 브랜치 삭제(모두 원격 PR head와 동일). 양앱 기본 checkout은 각 release, 웹 알림센터 worktree는 origin/release/v1.94.0 detached. 원격 브랜치는 유지.
- 남음: BE 필드 삭제 후 Swagger 재생성, 의도적 보류 DL-17535·17533·17469(지시 시만).

## 2026-11-23 저녁 — FE 관리 타입 pushEnable 선언 정리 PR (당시 상태, 머지 620d0187e)

- 사용자 요청 "8곳 모두 정리": 웹 FE 관리 타입 user.types.ts(2)·employer.types.ts(1)·api.types.ts(5)의 pushEnable 선언 제거, pushEnable만 담던 미사용 DTO(UserPreferenceUpdateDto·UserPushPreferenceResponseDto·ApiResponseUserPushPreferenceResponseDto·UpdateUserPreferenceData)도 제거. 웹 PR #4938(feat/DL-16140-pushenable-type-cleanup 7cd525438 → release/v1.94.0), clinic·lab·admin tsc 통과, E2E 가드 NO_IMPACT. 실행 검증 생략(사용처 없음).
- 양앱(release/v2.2.5·v1.0.6)은 생성 models 밖 pushEnable 없음 → 대상 없음. 남은 pushEnable은 Swagger 생성 파일뿐(BE 삭제 후 재생성). 배포 없음.

## 2026-11-23 오후 — PR 머지 상태 확인 (당시 상태)

- GitHub 확인: DL-17557 치과 #356·기공소 #52, 구 API·pushEnable 정리 치과 #357·기공소 #53·웹 #4935 모두 MERGED(release/v2.2.5·v1.0.6·v1.94.0). 아래 기록의 "미머지"는 이 확인으로 대체.
- 배포는 별도: 이번 머지분(DL-17541 리뷰 반영·DL-17557·정리)의 앱 STG/DEV CodePush는 하지 않음. STG 앱은 여전히 feat/DL-17541 첫 커밋 기준(치과 v359/v358, 기공소 v75).
- Slack 관리자 웹알림 발신자 3필드 문의는 다른 세션이 확인(FE 수정 불필요, 1faed96).
- 남음: BE API·필드 삭제 후 Swagger 생성 파일 재생성. 의도적 보류 DL-17535·17533·17469.

## 2026-11-23 — 재개 동기화: 다른 에이전트 작업·실제 머지·Jira 상태 확인

- 요청: 사용자 부재 중이 아니라 이 세션 외에서 진행된 알림센터 작업 싱크/상황 파악만. 제품 코드·PR·Jira·배포 변경, 기기/E2E/전수검사 없음. 개인 컨텍스트 최신화 후 세 제품 현재 checkout `feat/DL-16140-api-cleanup` fetch/pull --ff-only 확인, 모두 clean·upstream 일치. 원격 release 최신화는 확인했지만 현재 feature에 별도 merge하지 않음. 다른 worktree의 사용자 변경은 건드리지 않음.
- 실제 GitHub 확인(이전 미머지 기록 대체): Office #355(DL-17541)→release/v2.2.5 abe5e933, Lab #51→release/v1.0.6 2e5704c는 11/20 머지. Office #356(DL-17557) b9386a60·#357(구 API/pushEnable 정리) 493166ee, Lab #52 b8627ec·#53 6e00a8d는 11/23 머지. Web #4935→release/v1.94.0 45423d6c도 11/23 15:27 KST 머지.
- DL-17557은 PM 답변 대기/미착수가 아님: OS 권한 OFF여도 서버에 저장된 PUSH 설정값의 기존 색을 유지하도록 양앱 반영. 권한 요청·배너·저장 정책 유지. 기존 테스트 및 Office 리뷰 fixture, Lab getProfile 인자 기대값 보완 포함. 현재 Jira Ready for Deploy.
- 구 API 정리: 실제 사용 안 하던 push-preferences/push-settings/구 messages notifications 코드 제거. 치과 목록 조회 필터는 기기 저장 유지. 현재 알림함·읽음·설정 API는 유지. pushEnable 소비자(양앱 Amplitude user_push, 웹 user_push/관리자CRM 푸시 상태/회원CSV) 제거도 위 PR에 포함. 생성 Swagger 타입은 BE 정리 후 정본 재생성 단계와 구분.
- 관리자 알림 senderServiceType/senderEmployerId/senderEmployerName 미사용 문의: 사용자 BE 답변 전달 완료. 생성 타입 선언 외 별도 복사 타입/렌더링/전송 사용 없어 추가 FE 리팩터링 불필요. API 자체는 사용 중이며 세 필드 제거만 해당.
- Jira 현재 조회: DL-17541·17542·17545·17556 완료. DL-17557 Ready for Deploy. BE DL-17560 구 코드 제거·DL-17559 템플릿 재마이그레이션 진행 중, DL-17558 관리자 일괄메시지 푸시 READY FOR QA. BE 리메이크 발송 DL-17538/17483·Lab 디자인컨펌 푸시17540·인보이스 문구17528 완료. 담당자/범위 구분, FE 작업으로 임의 전환하지 않음.
- 배포 경계: 머지 확인은 배포 확인이 아님. DL-17541 리뷰 후속·DL-17557·구 API 정리 추가분의 배포 완료는 현재 기록에서 확인되지 않음. 이번 배포 서비스 조회/CodePush 실행 없음. 다음 배포 요청 시 실제 대상 release/배포 라벨과 차이부터 확인. 기본 STG, DEV는 명시 지시 시만.
- 의도적 보류 DL-17535·17533·17469는 자동 재개 안 함. 이번 동기화만으로 새 FE 구현 항목을 추가하지 않음. 다음 사용자 요청에 맞춰 QA/배포/신규 이슈 중 필요한 범위만 진행.

## 2026-11-23 — BE 관리자 웹알림 발신자 3필드 제거 문의 확인

- Slack https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1795409904774179 (Leo 13:58 KST): GET /admin/messages/notifications data[]의 senderServiceType/senderEmployerId/senderEmployerName 제거 예정, 어드민 사용 여부 요청. 기존 pushEnable 제거 건과 별도. 신규 발송은 이미 null/“-”, 과거만 값 존재한다는 BE 설명.
- 읽기 전용 코드 대조: API-cleanup HEAD 057cb30ef와 원격 release/v1.94.0 dfc69f5780. 3필드는 생성 data-contracts.ts 선언 외 사용 없음. 실제 API caller(관리자 웹알림 목록·CRM 알림 타임라인) 및 컬럼/렌더링 대조, 수신자·내용·읽음 등만 사용. 두 브랜치의 해당 소비자 파일 diff 없음.
- 결론: 확인한 릴리즈/작업 코드 기준 3필드 제거 대응용 FE 화면 수정 불필요. API 자체는 계속 사용, 필드만 미사용. 생성 타입은 BE Swagger 정리 시 재생성 대상으로 구분. 이번 코드 수정·외부 답변 게시·배포 없음.

## 2026-11-23 — 삭제 예정 구 API 잔여 코드 정리 PR (당시 상태, 미머지)

- 근거: Slack C04T5SU6A2U p1794363519212339 (BE Leo가 10개 API 삭제 예정: push-preferences GET/POST/PATCH, push-settings PATCH, /messages/notifications 6개). 확인 결과 양앱·웹 모두 실제 호출 없음(치과 '내 주문만 보기'는 기기 저장 전환 완료) → 서버 삭제해도 동작 영향 없음.
- 정리(카드 없음 → 상위 DL-16140, 브랜치 feat/DL-16140-api-cleanup, 사용자 지정 release 타깃, 커밋·푸시·PR까지):
  - 치과 2c31d6be → PR #357(release/v2.2.5): PushType·REQUIRED_PUSH_TYPES, 번역 키 failedToUpdatePushPreferences, 화면에 없던 Push Settings Detox 시나리오 2건 제거.
  - 기공소 74f8a61 → PR #53(release/v1.0.6): 렌더링 안 되던 ProfileNotificationSection·ProfileNotificationSwitch·useProfileNotification, app.service 4함수·useAppQueries 5훅·QUERY_KEYS.PUSH_PREFERENCE·errorHandlers URL 예외, pushPreference 유틸·테스트, 타입·번역 키, Detox 2건 제거. 로그아웃 시 ASYNC_STORAGE_KEYS.PUSH_PREFERENCE 삭제는 기존 설치 정리용으로 유지.
  - 웹 43763ee99 → PR #4935(release/v1.94.0): clinic·lab useNotificationsPagination·NotificationsType·messages.query, shared messages.apis.clinic/lab 및 index export 제거. MessagesTypes는 shared/ui NotificationUI 사용 중이라 유지. E2E 가드 NO_IMPACT 기록.
- 검증: 사용처 코드 검색, 타입 검사만(치과 7·기공소 6 기존, 웹 clinic·lab 0). 실행 검증 생략(사용자: 사용처 없으면 검증 불필요).
- 추가(같은 브랜치·PR): BE가 프로필 응답 `pushEnable`·`userPreference.pushEnable` 삭제 예정(Slack p1795173568865849). PATCH 엔드포인트들은 계속 사용하지만 body에 pushEnable 없음. FE 읽기 4곳 제거 — 양앱 amplitude `user_push`(치과 cc7d9f8f, 기공소 0d67eda), 웹 shared utils `user_push`·관리자 CRM "푸시 상태"·회원 CSV 열(057cb30ef). 사용자: Amplitude 차트·CSV는 없어진 대로 대응. 타입 검사만(7/6/admin 0), PR 본문 갱신.
- 남음: Swagger 생성 파일(앱 models/Api.ts, 웹 shared/models App.ts·Messages.ts)은 BE 삭제 후 재생성 시 정리.

## 2026-11-23 — DL-17557 구현·PR, 미배포 (당시 상태)

- 근거: PM 답변(댓글 45229) "기기 푸시 꺼져 있어도 회색이 아닌 기존 색 유지".
- 변경: 권한 OFF 중 PUSH 스위치 회색(mono300)·채널 체크 꺼진색(mono500) 강제를 제거하고 실제 설정값의 기존 색으로 표시. 권한 없을 때 누르면 권한 요청, 안내 배너, 서버 저장 로직, 기기 권한/서버값 독립 정책은 유지. 치과 NotificationSettingSection, 기공소 NotificationSettingsGroup.
- 브랜치·PR(사용자 지정 타깃, 이미 머지한 릴리즈 기준): 치과 feat/DL-17557 9504a050 → PR #356(release/v2.2.5), 기공소 feat/DL-17557 80f17ec → PR #52(release/v1.0.6). 미머지, CodePush 안 함(사용자: 작업·PR까지만).
- 검증: 컴포넌트 테스트 3건씩, 치과 62 suites 중 60(기존 실패), 기공소 26 중 24(App.test, appServiceIsolation), tsc 기존(7/6), lint 0. E2E·기기 확인 제외(사용자).
- 기공소 `__tests__/services/appServiceIsolation.test.ts`(DL-17541 getProfile config 인자 여파로 release/v1.0.6에서 실패)는 사용자 지시로 기대값 한 줄 수정해 PR #52에 추가(bfde45a). 기공소 단위 26 suites 중 25 통과(App.test만 기존 실패). PR 본문 갱신.
- CodeRabbit(11/23 1회 확인): 치과 #356 Minor 1건(테스트 fixture 섹션 key 누락) fedf3335로 반영·답변·resolve, 기공소 #52 리뷰 없음.
- Jira DL-17557: 댓글 45240, 해야 할 일 → 진행 중 → Ready for Deploy. 주말 사이 Codex가 DL-17541 리뷰 처리 후 #355/#51 머지(release 기준 STG 재배포는 아직 아님).

## 2026-11-20 — DL-17557 PM 답변 확인, 구현은 미착수

- 요청 범위: 방금 추가된 댓글만 확인·기록. 코드/배포/Jira 수정 없음.
- 근거: https://innovaid.atlassian.net/browse/DL-17557?focusedCommentId=45229 (Yoonie, 2026-11-20 19:19:06 KST), 사용자 질문 45226의 대댓글. “네 맞아요! 그래서 기기에서 푸시 꺼져있어도 회색이 아닌 기존 색으로 유지되어야 해요”.
- 확정: OS 알림 권한 OFF와 앱 서버 푸시 설정값은 별도. 권한 OFF여도 앱 설정값 유지, 권한 ON 시 기존 ON 항목 수신. OS 권한 OFF라는 이유로 모든 푸시 설정을 회색/OFF처럼 표시하지 않고 실제 앱 설정값의 기존 색을 유지해야 함.
- 기존 ‘기획자 답변 대기’는 해소. 다음 요청 시 양앱의 OS 권한에 따른 강제 OFF/회색 표시를 실제 저장값 표시와 분리하는 수정 대상. 서버 설정값 일괄 변경을 뜻하지 않으며, 이번 답변에서 권한 요청/조작 동작을 새로 바꾸라는 결정까지 확대하지 않음.
- 이번은 읽기·기록만 완료. 구현·검증·배포는 하지 않았고 사용자 다음 요청 대기.

## 2026-11-20 — DL-17541 양앱 PR 머지 완료 (사용자 확인)

- 사용자가 리뷰 대응 후 머지했다고 직접 공유. 문맥상 치과앱 PR #355 → release/v2.2.5, 기공소앱 PR #51 → release/v1.0.6 머지 완료로 기록. 이번은 메모리만 요청되어 GitHub 재조회·제품 저장소 동기화는 하지 않음; merge SHA 미조회.
- 리뷰 대응 최종 작업 커밋: Office f75cf259, Lab 22b84c3. 위쪽 과거 기록의 미머지 상태는 이번 사용자 확인으로 대체.
- 머지와 배포는 별도. 이번 리뷰 수정의 CodePush 배포 완료는 전달받지 않았으며 추가 실행하지 않음. 다음 명시 요청 전까지 대기.

## 2026-11-20 — DL-17541 추가 리뷰 3건 처리 (Codex, 미배포)

- 사용자 요청: 코드레빗 다시 확인. Office #355에 신규 Minor 3건, Lab #51에는 없음. 기존 승인 범위대로 양앱 동일 경로만 처리, E2E/기기/전수 검사/배포 없음.
- 원인/수정: 첫 호출자 타임아웃이 공유 요청 인증 가드를 끄는 문제 및 이전 응답이 최신 프로필을 덮어쓰는 문제. 요청 자체가 5초 제한·세션 가드·revision을 소유하도록 변경. 뒤늦게 합류해도 최초 요청의 제한 시간 공유, 종료 후 새 조회 가능, 이전 응답은 새 프로필에 적용하지 않음. 첫 호출자 단독 scope에 공유 인증 복구를 묶지 않음.
- 로그인 상태·사용자·서비스 변경 시 양앱 기존 딥링크 토큰을 무효화. 같은 계정 재로그인 뒤 이전 링크의 실패 안내/이동 방지. 소속 변경 자체는 로그인 세대 변경으로 취급하지 않음.
- Office f75cf259, Lab 22b84c3 커밋/푸시, feat/DL-17541·기존 PR 유지. PR 설명 최신화. 관련 테스트 Office37/Lab9 및 변경 파일 lint·diff check 통과. Lab navigation은 같은 구독 코드 대조 및 lint, 새 기기 검증은 안 함.
- Office 리뷰 4640691377/4640691389/4640691395 수정근거 답변·resolve. 종료 시 한 번 확인하여 기존 포함 5건 resolve, 새 리뷰 완료/승인까지 주장하지 않음. 추가 폴링 없음.
- 머지/배포하지 않음. 사용자가 재개 요청할 때 이번 미배포 커밋과 당시 새 리뷰만 확인. DL-17557 등 정책 대기는 이번 범위 외.

## 2026-11-20 — DL-17541 CodeRabbit 대응 완료 (Codex, 미배포)

- 사용자 마감 지시: 메모리만 갱신하고 대기. 추가 코드 변경·리뷰 조회·머지·배포는 다음 요청 전까지 진행하지 않음.
- 범위: Office PR #355 현재 리뷰 2건 + Lab PR #51 동일 경로만. 사용자가 다른 에이전트의 미커밋 변경을 이어받도록 승인. 양앱 feat/DL-17541 원격 동기화 확인, base/release 병합 불필요. E2E·기기·전체 검수·배포 제외.
- 양앱: 소속 목록 재조회가 공유 USER query cache에 이전 로그인 응답을 기록하지 않도록 직접 조회로 분리. 동일 로그인 세션 동시 요청 합침, logout/계정·서비스 변경 시 응답·오류 처리 무효화, 같은 계정 재로그인 보호, 5초 초과 후 새 요청 허용. 기존 로그인/useUser는 유지. Lab getProfile에 기존 ScopedRequestConfig 선택 인자 전달 추가.
- Office: 명령형/Linking 진입 모두 소속 재조회 전 공유 순서 토큰 발급. 오래된 진입의 전환·실패 안내·후속 이동 차단. Lab은 기존 navigationRequestRef가 재조회 전부터 동일 보호하므로 navigation 수정 없음.
- 커밋/푸시: Office 7c7a259ff15ca60d9cd4900c2c986e439ad654c7, Lab f972c366d16a2691bc1234e3d97158027849af9c. 양앱 checkout clean, origin 일치. PR #355→release/v2.2.5, #51→release/v1.0.6 유지, 설명 최신화. 머지/CodePush 하지 않음.
- 검증: Office 관련 2 suites/34 tests, Lab helper 8 tests, 변경 파일 ESLint·diff check 통과. Jest는 두 설정 공존 때문에 --config jest.config.js 명시. 기기 실행/전수테스트/신규 타입 전체검사 없음.
- 리뷰: Office 4640337169/4640337182에 수정근거 답변하고 두 스레드 resolve. 종료 시 1회 확인으로 미해결 0; Lab 스레드 0. 새 봇 재리뷰 완료/승인까지 주장하지 않음, 추가 폴링 없음.
- 다음: 사용자 요청 시 새 리뷰/머지/배포 진행. 이번 수정은 미배포이며 기존 배포 라벨 유지. DL-17557 정책 답변 대기와 의도적으로 보류한 다른 QA는 이번 범위에 포함하지 않음.

## 2026-11-20 — DL-17557 검토, 기획자 답변 대기 (당시 상태)

- 제보(AOS): 알림 허용 시스템 팝업에서 허용하면 선택 항목만이 아니라 꺼져 있던 푸시가 모두 ON.
- 코드 확인: 허용 후 앱은 누른 항목 하나만 저장(치과 NotificationCenterScreen onGranted, 기공소 동일). 앱 시작/배너 권한 요청은 기기 토큰 등록(POST /app/users/own/devices)만. OS 권한 꺼짐 동안 PUSH 체크·스위치가 서버 값과 무관하게 회색(꺼진 것처럼) 표시(치과 NotificationSettingSection, 기공소 NotificationSettingsGroup). DEV 테스트 계정 서버 PUSH 전부 enabled:true. → 원래 ON이던 값이 권한 허용 후 실제대로 보이는 것. iOS·Android(12 이하는 설정 복귀 흐름)·양앱 동일 구조.
- 노션 기획서(11/17 수정, 권한·푸시 부분만 검색 확인): 앱 푸시 설정은 기기 권한과 독립 저장, 둘 다 ON일 때만 수신, 기기 권한 ON 시 앱 설정 ON 항목 즉시 수신, 권한 OFF 중 조작 불가(비활성)·값 유지·안내, 기기 권한 변경 시 서버값 변경 금지. TC: 가입 시 권한 거부 → 앱 설정 모두 ON 저장, 이후 권한 ON → ON 항목 모두 수신.
- 판단: 제보 동작은 기획된 동작이고 혼란은 표시 문제. 권장 1번 = 권한 OFF 중에도 실제 값 표시+비활성(양앱 화면 컴포넌트·테스트, 낮은 난이도, 디자인 색 확인). 2번(허용 시 나머지 서버에서 끄기)은 정책 위반·데이터 변경이라 비권장.
- 사용자가 기획자에게 1번/2번 질문 공유. 답변 오면 사용자가 알려줌. 수정은 아직 하지 않음(사용자 지시).

## 2026-11-20 — DL-17541 후속(소속 목록 재확인) PR·CodePush, 대기 (당시 상태)

- 원인 후보 확정 근거(BE 답변): PATCH /office/employee/activates는 시간만 갱신, 연속 호출로 400 없음. GET /office/users/own·/lab/users/own employee는 캐시 없이 활성 소속만(APPROVED·deactivatedAt/deletedAt null·employer 활성), 읽기 복제 지연 <1s. → 앱 저장 목록(persist)이 옛 값일 때 PATCH 없이 토스트(치과) / 무반응(기공소).
- 조치: 링크 병원·기공소가 저장 목록에 없을 때만 프로필 1회 재조회(fetchQuery [USER, serviceType], 5초 제한, 같은 사용자 로그인 시에만 setUser) 후 재판단. 정상 흐름 불변, 비활성 소속은 기존 안내 유지. 치과 `configs/utils/deepLinkAffiliation.ts` + useNavigationConfig 두 진입점, 기공소 같은 보조 함수 + prepareDeepLinkEmployee·알림함 복귀 비교 최신 목록.
- 브랜치·PR: feat/DL-17541(release 기준) 치과 73f4cde9 → PR #355(release/v2.2.5), 기공소 d9762cf → PR #51(release/v1.0.6). 미머지.
- 검증: 보조 함수 테스트 6건씩, 치과 딥링크 테스트 30건 통과(mock 추가), 전체 기존 실패만(치과 App·useProfileMarketing, 기공소 App), tsc 기존(7/6), lint 0. 기기 확인 없음.
- CodePush(작업 브랜치, STG→DEV): 치과 STG iOS v359·Android v358, DEV v156/v156 / 기공소 STG v75/v75, DEV iOS v53·Android v52. Jira DL-17541 댓글, 상태 READY FOR QA 유지.

## 2026-11-20 마감 — 브레이크포인트 2 (사용자 지정), FE 할 일 없음, 대기 (당시 상태)

- 머지: 치과 PR #354→release/v2.2.5, 기공소 PR #50→release/v1.0.6, 웹 PR #4927→release/v1.94.0(이전 #4903도 머지).
- 배포: 앱 release에서 STG(치과 iOS v358·Android v357, 기공소 v74/v74)와 DEV(치과 v155/v155, 기공소 iOS v52·Android v51). 웹 STG는 사용자가 직접.
- Jira(내 담당): DL-17545·17556 완료(사용자 실기기 확인), DL-17541·17542 READY FOR QA(사용자 댓글, 재발 시에만 재검토 — 내 할 일 아님). DL-17535·DL-17533·DL-17469는 사용자가 의도적으로 미룸, 지시 시에만. 최종 Jira 확인에서 이상 없음(나머지 미완료는 다른 담당자 카드).
- 리뷰: #354(4건)·#4927(2건) CodeRabbit 스레드 모두 해결 상태로 머지, #50 리뷰 없음. 마지막 리뷰 이후 추가 커밋은 재리뷰 없이 머지 — 사용자가 의도적으로 넘김(11/20).
- 이후 지침: 웹·앱 DEV는 신경 쓰지 않고 STG만(DEV는 지시 시). 다음 작업 지시까지 대기.

## 2026-11-20 — 웹 PR #4927 머지·STG는 사용자 직접, 이후 STG만 (당시 상태)

- 사용자: 웹 PR #4927(DL-17542) 머지 완료, 웹 STG는 release/v1.94.0로 사용자가 직접 배포 중.
- 사용자 지시(11/20): 이제 웹·앱 모두 개발서버(DEV)는 신경 쓰지 않음. 지금부터 배포·확인은 스테이징(STG)만.
- 이후 사용자 지시로 앱만 release 브랜치에서 DEV CodePush: 치과 DEV iOS v155·Android v155(release/v2.2.5), 기공소 DEV iOS v52·Android v51(release/v1.0.6). 웹 제외. 로컬은 feat/DL-16140 복귀.
- 카드(11/20 최종 Jira 확인): DL-17545·DL-17556 완료(둘 다 사용자 실기기 확인, 17545는 홈 상단 헤더 고정 확인), DL-17541·17542 READY FOR QA(사용자 댓글: 재현 안 됨/코드상 문제 없음, 방어 코드 추가, 재발 시 재검토).
- DL-17535(Review Order 앱 연동)·DL-17533(결제 내역 앱 화면)·DL-17469는 사용자가 의도적으로 하지 않은 것. 남은 일로 올리지 않고 지시가 있을 때만 착수.

## 2026-11-20 — 양앱 PR 머지 후 release 브랜치 STG CodePush (당시 상태)

- 사용자가 치과 PR #354 → release/v2.2.5(c3cea104), 기공소 PR #50 → release/v1.0.6(62b6d9f) 스쿼시 머지. release 트리 = feat/DL-16140 최종(치과 30631824, 기공소 b54cd7e)과 동일 확인.
- 사용자 지시 "양앱 릴리즈 브랜치로 스테이징만 배포": release 브랜치에서 STG만 CodePush — 치과 STG iOS v358·Android v357, 기공소 STG iOS v74·Android v74 (description 브랜치 release/*). DEV는 하지 않음(DEV 최신은 오후 치과 v154·기공소 iOS v51/Android v50, DL-17542·리뷰 반영분 미포함).
- 배포 후 로컬 작업 폴더는 feat/DL-16140로 되돌림(내용 동일). 웹 PR #4927(DL-17542)은 미머지·미배포.

## 2026-11-20 — DL-17542 보완·CodeRabbit 반영·웹 PR #4927 (당시 상태, 이번 분 미배포)

- DL-17542: 사용자 지시로 보완. 기존 재조회 흐름 유지 + React Query 낙관적 업데이트(모두 읽음 onMutate에서 Unread 0, onError 복원). 치과 fbead3ea(PR #354), 기공소 d485f19(PR #50), 웹 feat/DL-17542(release/v1.94.0 기준 새 브랜치) → PR #4927(기존 웹 PR #4903은 머지됨). 테스트 추가(치과2·기공소2·웹1). 서버 숫자 지연이면 재조회 때 잠깐 옛 숫자 가능(서버 미확인). Jira Ready for Deploy·댓글 45217.
- CodeRabbit(PR #354 미해결 4건, 11/20 기준·폴링 없음): 치과 4a821c24로 반영·답변·resolve — 수동 새로고침 cancelRefetch 기본값(자동 조회는 false 유지), ScreenSafeArea 마지막 배경 useEffect 기록, getActiveRouteName index 없으면 마지막 라우트, useProfileMarketing no-void. 기공소 동일 코드 fc18c7d로 맞춤(PR #50 리뷰 없음).
- 검증: 양앱 전체 단위 기존 실패만(치과 App.test·useProfileMarketing, 기공소 App.test), tsc 기존(7/6), lint 0. 웹 shared/hooks 17 tests·tsc 0·push 훅 타입검사 통과, E2E 가드 NO_IMPACT 기록.
- 웹 PR #4927 CodeRabbit 2건(11/20, 1회 확인): 모두 읽음 진행 중 화면/열기 갱신에서 현재 소속 unread 조회만 제외(createNotificationRefreshPredicate / readingAll), 이전 count 없을 때 실패하면 unread 재조회 → 웹 21b4dc33c·치과 30631824·기공소 b54cd7e, 답변·resolve. 사용자 지시: E2E는 넘어가고 결과 폴링·대기 금지.
- 현재 head: 치과 30631824, 기공소 b54cd7e, 웹 feat/DL-17542 21b4dc33c. 앱 PR 본문 갱신(이번 분 미배포 명시). 남은 일: 이번 분 CodePush·웹 배포는 사용자 지시 시, 웹 PR 리뷰.

## 2026-11-20 — DL-17545·17541·17556 구현·CodePush·PR 본문 갱신, DL-17542 정리 (당시 상태)

- 치과 feat/DL-16140(PR #354): a390a0e0 DL-17545 홈 헤더 스크롤 밖 고정(stickyHeaderIndices 제거, 섹션 노출 분석 viewportBottom에서 헤더 높이 빼 기존 기준 유지), 0deb3d87 DL-17541 딥링크 병원 변경 실패 토스트를 1.5초 뒤 여전히 실패·요청 최신일 때만 표시(`configs/utils/officeChangeNotice.ts`, 테스트 2건, 예방 조치·원인 미재현), cf078f94 DL-17556 `BOTTOM_SHEET_MAX_HEIGHT_RATIO=0.85`(CustomBottomSheetModal) → EmployeeSelectBottomSheet·NotificationOfficeSelectSheet·DesignConfirmVersionDropdown(80%→85%). head cf078f94.
- 기공소 feat/DL-16140(PR #50): e9b4655 DL-17545 홈 헤더 동일, f7cf609 DL-17556 공용 상수 + NotificationLabSelectSheet·HomeProfileBottomSheet·DesignConfirmVersionDropdown. head f7cf609.
- 검증: 변경 파일 lint 0, tsc 기존 진단만(치과 7·기공소 6), 치과 관련 4 suites/78 tests 통과, 기공소 unit 23 suites/234 tests 통과. 전체 실행 시 기존 실패만(치과 useProfileMarketing 8건·App.test, 기공소 App.test 네이티브 모듈) — 이번 변경 무관. 기기 실행 확인 안 함(홈 헤더 위치·새로고침·안전영역, 시트 높이). CodePush·PR 본문 갱신 안 함(사용자: 커밋·푸시까지만).
- CodePush(사용자 지시, STG·DEV): 치과 STG iOS v357·Android v356, DEV iOS v154·Android v154 / 기공소 STG iOS v73·Android v73, DEV iOS v51·Android v50. PR #354·#50 본문에 Changes·Issue·To Reviewers(배포 버전)·Validation 추가, 미머지. 실기기 확인은 사용자가 직접(홈 헤더 위치·벨 터치·새로고침, 시트 85% 배경 닫기).
- Jira(11/20 사용자 지시로 정리): DL-17545·17541·17556 → 진행 중/할 일 → Ready for Deploy → READY FOR QA("Staging 배포" 전환), 각 카드에 수정 내용·커밋·CodePush 버전 댓글(45212·45213·45214). DL-17542는 코드 변경·배포 없음이라 진행 중 유지(상태는 사용자 결정 대기). 실기기 확인 후 완료 처리는 사용자.
- DL-17542: Jira 댓글(45211)로 앱 코드 문제 없음·서버 숫자 지연 후보 정리, 코드 수정 없음.

## 2026-11-20 — DL-17556 병원 선택 시트 배경 터치 안 됨: 검토 완료, 구현 대기

- 원인: DL-17059(0a131041)에서 병원/기공소 선택 시트 최대 높이를 `height - topInset`(목록 max 450)로 키워 작은 화면·병원 많음(사용자 iPhone 12 mini)에서 시트가 거의 전체를 덮고 content pan도 꺼져 닫기 어려움. 배경 터치를 막는 코드는 없음(CustomBottomSheetModal backdrop pressBehavior close, FullWindowOverlay).
- 사용자 최종 결정(11/20): 치과·기공소 양앱의 "최대 높이" 지정 시트를 85%로 통일. 대상: 치과 EmployeeSelectBottomSheet·NotificationOfficeSelectSheet(height-topInset→85%), 기공소 NotificationLabSelectSheet(→85%), 기공소 HomeProfileBottomSheet(이미 85%), 양앱 DesignConfirmVersionDropdown의 10개 이상 상한 "80%"와 "최대 높이 80%로 제한" 주석→85%. 목록 availableContentHeight도 85%에 맞춤. 공용 CustomBottomSheetModal에 최대 높이 85% 통일 기준 주석(필요 시 공용 상수). 고정 snap point 시트(78/80/82/84%, 쉐이드 가이드 80→100% 확장 등)·밀링 시트는 유지.

## 2026-11-20 — DL-17541·17542 검토 완료, 재개 지시 대기(당시 상태)

- DL-17542(앱, Read All 후 Unread 탭 숫자 늦게 갱신): 치과(`useReadNotificationMutation` onSettled)·기공소(readMutation onSuccess)·웹(`useNotificationCenter` markAllRead) 모두 readAll 성공 후 목록·unread count를 서버에서 함께 재조회, count 별도 보관·덮어쓰기 없음 → 앱 코드 동기화 문제 없음. 후보: BE count 반영 지연(DEV API 미확인). 사용자 방향: 코드 문제 없으면 정리만.
- DL-17541(iOS 치과, 다른 병원 푸시 진입 시 이동 정상 + "Failed to change office" 토스트): 문구·조건 모두 FE 고정(`useNavigationConfig.ts` 332 소속 못 찾음, 481 activate 실패·취소 제외). 토스트는 실패 시 아직 원래 병원일 때만 뜸 → 첫 시도 실패(토스트) 후 두 번째 시도 성공(이동) 순서로 추정. 푸시 수신 경로 여러 개(FCM opened·Linking·Airbridge·notifee foreground·initial notification), 중복 방지는 경로+1.5초 창. 구체 경로는 코드로 미특정.
- 17541 재개 계획(사용자 선택: 원인 수정): ①재현(iOS 시뮬, DEV 두 병원 계정, 다른 병원 푸시. 실행 전 데이터 유무 질문) 로그로 첫 시도 실패 이유 확인 ②같은 병원 변경 진행 중이면 합류(single-flight)로 좁게 수정, 치과앱만(기공소앱은 이 흐름·토스트 없음) ③푸시 ID 기준 중복 방지는 구조 개선이라 별도 작업. 토스트만 막는 임시안 비권장. QA에 탭 시 앱 상태(종료/백그라운드/포그라운드) 확인하면 범위 축소.
- 17541 추가 확인(11/20): `PATCH /office/employee/activates`=소속 병원 전환 시 activatedAt 갱신(대상은 employer-id/employee-id 헤더). 홈·알림함 선택, 푸시(실행/백그라운드/종료)·포그라운드 배너·채널톡·Airbridge/Linking·지연 처리 링크·알림함 항목·주문상세 딥링크 모두 PATCH 거침(공통 prepareEmployeeContext 후 setEmployerId 실행). 예외: 로그인 초기값(정상), 미사용 추정 `casePreference/:employerId`. 같은 병원 PATCH 2회 자체는 무해 추정(서버 코드 미확인), 주문상세 자체 PATCH는 순차·토스트 없음이라 우선순위 낮음. 핵심은 앱 안 시도 겹침으로 실패 판단이 엇갈리는지. 최종 추천: 재현으로 원인 확인 후 `prepareEmployeeContext`만 좁게 수정(`handleChangeEmployee`는 수동 변경 공용이라 유지), 중복방지 구조·안드로이드 예외·기공소·BE 요청 없음, 테스트 추가.
- 17541 사용자 실기기 테스트(11/20 Jira 댓글): Android·iOS, DEV·STG, 링크톡·추가금·디자인컨펌, 포그라운드·백그라운드·완전종료, 1→2병원·2→1병원 모두 재현 안 됨. 재현 전 코드 수정 보류, 제보자 재현 조건(계정·병원 조합·푸시 종류·앱 상태·재현 빈도) 확인 우선.
- 지금 작업 안 함. 사용자 재개 지시 때 착수.

## 2026-11-20 — DL-17545 앱개발자 방향 승인, 구현 대기(미수정, 당시 상태)

- 원인 코드 확인(RN 0.82.1): sticky 헤더 이동은 네이티브에서 바로 적용(`ScrollView` attachNativeEvent)되지만, 버튼 누름 확인(`Pressability`)은 누를 때 잰 위치(Fabric shadow tree)로 손가락 이동 중 영역 안인지 다시 확인한다. 이 위치는 `ScrollViewStickyHeader`가 JS 리스너+지연(Android 15ms/iOS 64ms)으로 늦게 반영 → Android에서 영역 밖으로 보고 클릭 취소. iOS가 괜찮은 이유는 RN 주석 근거(누르는 중 움직임 처리 차이)이며 iOS 네이티브 코드는 미확인.
- 사용자가 Slack C09613TBE5A 스레드 1795145849.142299(앱 홈화면 헤더 관련)에 원인 4줄·수정 방향(홈 헤더를 스크롤과 분리해 위에 고정) 공유, 의견 요청 댓글 추가.
- 수정 시 공통 코드라 iOS·Android 모두 적용, 양앱 동일. 당겨서 새로고침·튕김 때 헤더 고정, 홈 섹션 노출 분석 위치 확인 필요. JS만.
- 11/20 앱개발자 의견: 정리한 방향(홈 헤더 스크롤 분리)대로 진행해도 됨. 구현은 아직 안 함, 사용자 재개 지시 때 착수.

## 2026-11-20 — DL-17545 안드로이드 홈 벨 클릭 안 됨: 에뮬 재현(미수정)

- 증상(카드·사용자 댓글): Android만, 치과·기공소 모두, 홈에서 스크롤이 맨 위가 아닐 때 벨을 누르면 깜박이기만 하고 알림함 진입 안 됨. iOS·다른 화면 정상.
- 구조: 양앱 `HomeScreen`이 상단 프로필(벨 포함)을 ScrollView 첫 항목 + `stickyHeaderIndices={[0]}`로 고정. 다른 화면 벨은 스크롤 밖 헤더. RN 0.82.1, newArch.
- 에뮬 재현(치과 DEV, Android API 36): 스크롤 내린 상태에서 정확한 짧은 탭은 진입됨, **0.35초 누름 또는 3~12px 움직이며 뗀 탭은 진입 안 됨**. 스크롤 맨 위에서는 같은 동작 모두 진입됨 → 간헐적·실기기 손가락에서 발생하는 이유와 일치. 원인 추정: 안드로이드 sticky 헤더가 transform으로 붙어 있어 버튼 눌림 판정 영역이 이동 전 위치로 계산돼 손 뗄 때 밖으로 판정(미확정, 코드 레벨 추가 확인 안 함).
- 수정 후보: 상단 프로필을 ScrollView 밖 고정 헤더로 이동(양앱). 당겨서 새로고침 위치·배경색·홈 섹션 노출 분석 영향 확인 필요. 사용자 결정 대기.

## 2026-11-20 — 디자인 reject capture & annotate 오류 제보 코드 조사(조치 전)

- 제보(Slack C063KNZEDBN, Thomas): NY DMD Sandra Low 원장, 디자인 reject의 capture & annotate에서 캡처 순간 exocad 화면이 날아가는 것으로 추정(Amplitude 리플레이). Tom이 Frankie에게 확인 요청.
- 코드(web origin/master `shared/ui/src/OrderApprovalUI`): `useOrderApprovalCapture.handleCaptureAnnotate`가 미리보기 종류별로 분기. 이미지=원본 다시 그림, 3D(stl/ply/obj/glb)=three canvas toDataURL(preserveDrawingBuffer true), **파일 html(iframe)=iframe DOM을 복제해 SVG foreignObject로 그림(`captureHtmlIframePreview`)**, URL 미리보기 등 나머지=getDisplayMedia 화면 공유 캡처(`captureViaScreenAPI`).
- 유력 원인(미확정): exocad HTML 내보내기를 파일로 올린 경우 html iframe 경로를 타는데, DOM 복제·SVG 방식은 `<canvas>`(WebGL 3D 모델) 내용을 담지 못해 캡처 이미지에서 모델이 빈 화면이 됨. 결과가 빈 문자열이 아니라 화면 공유 캡처로 넘어가지도 않음. URL 미리보기면 화면 공유 경로라 이 문제는 아님.
- 확인 필요: 해당 주문의 디자인이 html 파일인지 URL인지, 실제 캡처/첨부 이미지가 비었는지. Amplitude 리플레이는 canvas·교차출처 iframe을 녹화하지 못해 리플레이상 '날아감'이 녹화 한계일 수도 있음.

## 2026-11-19 작업 마감 (브레이크포인트 1, 11/20 오전 정리)

- 사용자 지시: 여기까지를 11/19 작업으로 본다. 다음은 11/20 작업 준비.
- 최종 상태: 치과 PR #354 head `e7bc78e1`, 기공소 PR #50 head `dca6220`(둘 다 미머지, 깨끗·원격 일치), 웹 PR #4903 머지·배포 완료. CodePush 치과 STG iOS v356/Android v355·DEV v153, 기공소 STG v72·DEV iOS v50/Android v49(마지막 주석 커밋은 동작 변경 없어 미배포).
- Jira(내 담당): Ready for Deploy DL-17524·17529·17537(이번 배포 반영), READY FOR QA DL-17488·17477, 미착수 DL-17535(검토 완료)·DL-17533(범위 정의부터), 백로그 DL-17469.
- 11/19 지침 추가: 방향 근거는 확인 범위만, 앱은 심사 필요 변경만 알림, 시뮬·에뮬 실행 전 확인, 앱 서버 저장 토글 체크리스트(DEVELOPMENT_STYLE). 기공소 스위치 4곳 확인 결과 지금 수정 필요 없음(알림설정은 재확인 이미 있음, 번역 툴팁은 증상 시 지침대로).

## 2026-11-19 밤 — 브레이크포인트: 양앱 CodePush·PR 본문 정리 (당시 상태)

- CodePush(사용자 지시): 치과 `348b7fe0`(DL-17524·17529·17537) STG iOS v356/Android v355, DEV v153/v153. 기공소 `116f77f`(DL-17529·17537) STG v72/v72, DEV iOS v50/Android v49. 8건 활성·필수·100%. 웹은 PR4903 머지 후 15시 DEV·STG 배포에 최종 수정 포함, 이후 변경 없음 → 웹 배포 불필요.
- 이후 주석만 추가(동작 변경 없음, 미배포): FloatingActionButton 측정 영역 width 1000px 이유 주석 — 기공소 dca6220, 치과 e7bc78e1. 코드상 문제 경로 없음(절대 위치·overflow hidden·opacity 0·pointerEvents none, 1000은 결과에 미포함), 실기기 폭 확인은 미실시.
- PR 본문 정리: 치과 #354에 DL-17496·17501·17506·17521·17524·17529·17537, 기공소 #50에 DL-17529·17537 Changes·Issue·Validation 추가, 배포 상태 문구 갱신. PR 미머지 유지.
- Jira(사용자 이동): DL-17524·17529·17537 Ready for Deploy(이번 배포로 반영됨), DL-17488·17477 READY FOR QA. 다음 작업(사용자가 재개 지시 시): DL-17535(DL-17527 하위, Review Order 앱 연동, 검토 기반 착수, 웹은 release에서 새 브랜치) → DL-17533(/billing/payment-history 앱 화면, 범위 정의부터).

## 2026-11-19 밤 — DL-17537(DL-17530 하위 FE) 주문상세 탭 랜딩 앱 전달(Lab 116f77f·Office 348b7fe0 푸시, 미배포)

- 카드: DL-17530 "[앱, 기공소] 추가금 승인 거절 시 랜딩" 하위 FE DL-17537. 랜딩 웹 `/orders/${orderId}?tab=EXTRA_FEE`, 앱 `dentlink-lab://order/${employerId}/${orderId}?tab=EXTRA_FEE`.
- 수정(Lab·Office feat/DL-16140, 미커밋, 치과는 사용자 요청으로 같은 개념 선적용): `OrderDetailScreen`이 route `tab`을 받아 웹뷰 주소 `next`를 `/orders/{id}?tab=...`로 만들고 next 전체를 encodeURIComponent. `navigation.ts` OrderDetailScreen params에 `tab?: string`. `DentlinkWebView.getOrderIdFromPath`가 next의 쿼리를 잘라 주문 번호 인식(안 하면 `1?tab=..`가 NaN → 같은 주문 재조회). 웹 수정 불필요(redirect가 decode된 next로 replace).
- 검증: 양앱 OrderDetailScreen 테스트에 탭 전달·주문 번호 인식·탭 없을 때 기본 주소 2건 추가(Lab 20, Office 26 통과). 전체 Lab 23/24·Office 57/59(기존 실패 동일), tsc Lab 6·Office 7 기존 그대로, ESLint 오류 0. Office `navigation.ts`는 원래 Prettier 미적용 파일이라 한 줄 외 손대지 않음. 기기 확인 안 함.

## 2026-11-19 밤 — 기공소 주문상세 탭 랜딩(EXTRA_FEE) 결정·검토(앱 미작업)

- 사용자 결정: 기공소만 해당. 랜딩 URL 웹 `/orders/${orderId}?tab=EXTRA_FEE`, 앱 `dentlink-lab://order/${employerId}/${orderId}?tab=EXTRA_FEE`(BE가 이렇게 내려줌).
- 검토: 웹은 `useOrderDetail`이 `router.query.tab`으로 첫 진입 탭 결정 → 바로 동작. `EXTRA_FEE`는 OrderDetailTabType 값과 정확히 일치(대소문자 포함). 앱 딥링크 `order/:employerId/:orderId` 패턴 존재, `matchDeepLinkRoute`가 쿼리를 params에 합쳐 OrderDetailScreen이 `tab`을 받음. 그러나 Lab `OrderDetailScreen`이 웹뷰 주소를 `/auth/redirect?next=/orders/${orderId}`로만 만들어 tab 누락 → 기본 탭으로 열림. 수정 필요(Lab OrderDetailScreen에서 tab을 next에 인코딩해 전달). 앱 스킴은 환경별(dentlink-lab://, -dev://, -staging://)이므로 BE가 환경 스킴 사용.

## 2026-11-19 밤 — 남은 작업 순서(사용자 확정)

- 내 담당 남은 것: DL-17524·DL-17529 코드 완료·푸시(미배포, 실기기 확인·상태 이동 남음), DL-17488·17477 READY FOR QA 대기.
- 이후 순서: QA 마무리 → DL-17533([앱] 신규 화면 `/billing/payment-history`, 새 랜딩 URL에 대응하는 앱 화면) → DL-17535(DL-17527 하위 FE, Review Order 앱 연동, 검토 기록 있음). DL-17469 백로그는 대상 아님.

## 2026-11-19 밤 — DL-17529 링크톡 플로팅 버튼 폭 가변(Lab 1d7e826·Office 6ea4e941 푸시, 미배포)

- 요청: Lab 앱 주문상세(웹뷰 위) 링크톡 플로팅 버튼이 `$width={120}` 고정이라 Android에서 글자 뒤 오른쪽 여백. 번역으로 문구가 바뀔 수 있으니 폭은 글자에 맞추고 디자인·패딩 유지.
- 수정(Lab feat/DL-16140, 미커밋): `src/components/app-ui/FloatingActionButton.tsx`에 버튼 안 보이지 않는 측정용 글자(폭 1000 컨테이너, opacity 0, 접근성 숨김)로 실제 글자 폭을 재서 펼친 폭=44(왼쪽 패딩16+아이콘22+간격6)+ceil(글자폭)+16. 측정 전에는 기존 `$width` 사용, 스크롤 접힘 애니메이션은 이 폭 기준. 사용처는 OrderDetailScreen 1곳. 
- 검증: 신규 `__tests__/components/FloatingActionButton.test.tsx` 3건(측정 전 120, 57.3→118, 긴 번역 150→210), OrderDetailScreen 테스트 포함 21건 통과, 전체 23/24(App.test 기존 실패), tsc 기존 6, ESLint·Prettier. 기기 화면 확인 안 함. 사용자 요청으로 Office 앱도 같은 방식 적용(디자인 유지), Office 테스트 3건 추가·OrderDetailScreen 포함 27건 통과, tsc 기존 7. 두 앱 커밋·푸시, CodePush 안 함.

## 2026-11-19 밤 — Review Order 앱 연동 사전 검토(작업 전)

- 사용자 결정안: 웹 주문 상세(웹뷰)의 Pending(PENDING_ORDER) 주문 Review Order 버튼을 Edit처럼 앱 주문 수정(OrderScreen)으로 연동. 근거: 웹·앱이 같은 주문 데이터.
- 코드 확인: Review Order는 shared/ui `OrderDetailBoxRequest`(OFFICE+PENDING_ORDER), 일반 주문은 `/orders/{id}/option`, 리메이크는 `/remakes/{id}/info`로 이동 — 앱 연동 없음. Edit은 `OrderDetailBoxTitleMobile`에서 앱이면 NAVIGATION OrderScreen{orderId}, 앱 OrderDetailScreen이 처리. Edit 버튼은 OFFICE에서 PENDING_ORDER에 안 보임(Review만 경로). 저장 API는 웹·앱 모두 PUT /office/orders/{id}/additional(같음 → 결정 근거 일부 확인).
- **가능 여부 검토(작업 대기, 사용자 지시로 보류):** 가능. 웹 Review 흐름=옵션(PUT /option)→추가정보(PUT /additional, Save Changes)로 보류 해제. 앱도 같은 API(product/option/additional) 보유, 3단계 `OrderOptionSection`은 DRAFT 제한 없이 PUT /option, 4단계는 비DRAFT 수정 처리 있음. 필요한 앱 변경: `OrderScreen` 수정 가능 상태에 PENDING_ORDER 추가, 보류 주문은 3단계(옵션)부터 시작(상태로 판단 → 웹 메시지는 Edit과 동일 NAVIGATION OrderScreen{orderId}), 수정 모드 뒤로가기(4→3, 3→나가기). 웹 변경: `OrderDetailBoxRequest` Review Order를 앱이면 OrderScreen 메시지로. 위험: 리메이크 보류 주문(웹은 /remakes/{id}/info, 앱에 리메이크 수정 화면 없음 → 이번 제외 권장), 3단계 기존 값 불러오기 실사용 미검증, DEV 보류 주문 데이터 필요(기공소/어드민이 보류 설정). 규모: 웹 1파일, 앱 1~2파일+테스트, CodePush 가능(심사 불필요). 정할 것: 리메이크 제외 여부, 브랜치(웹 release에서 새로, 앱 PR354 이어서?), 테스트 데이터.
- 주의: 앱 OrderScreen은 수정 가능 상태를 DRAFT/NEW/IN_PROGRESS/OFFICE_APPROVAL_PENDING으로 제한 → PENDING_ORDER는 지금 열리지 않음(앱 수정 필요). 웹 Review는 옵션 단계부터, 앱 수정은 ADDITIONAL(4단계)부터 진입. 리메이크 보류 주문의 앱 처리 미확인. 사용자 결정 타당성 추가 검토 요청 받음.

## 2026-11-19 밤 — DL-17524 원인 확정·수정(Office 93b36b6a·6967366d 푸시, CodePush 안 함, 당시 상태)

- **원인 1 (되돌아감, '가끔 튐'):** 저장(PATCH) 성공 직후 확인 GET이 가끔 이전 값을 돌려주고(DEV 에뮬 6탭 중 1회 재현, 로그로 확인), 그 값이 캐시를 덮어 토글이 되돌아감. 서버 저장 직후 읽기 지연은 알림 설정 때와 같은 특성(STG가 더 심하다는 사용자 체감과 부합, STG는 직접 측정 안 함). 2차 이전 invalidate 방식에도 같은 위험이 있었음.
- **원인 2 (My Only 연속 탭):** 주문목록 My Orders Only가 Android 디버그에서 반영 187~245ms, 그 사이 들어온 탭이 갱신 전 값(`!value`)으로 계산돼 최종 값 어긋남(재현). 환자 목록도 같은 코드.
- **후보 (첫 터치 씹힘):** 스위치 실제 터치 영역 40×24dp, hitSlop 없음(정상 프로필은 hitSlop 10). 에뮬에선 재현 안 됨 → 실기기 확인 필요. 원인 1로 '눌렀는데 바로 되돌아가 안 눌린 것처럼' 보였을 가능성도 있음(미확정).
- **수정(Office feat/DL-16140, 미커밋):** `useAutoCreditUsageToggle` 확인 GET이 방금 저장한 값과 다르면 바로 덮지 않고 0·200·500·1000ms 재확인, 끝까지 다를 때만 서버 값 반영, 새 입력 시 확인 중단(알림 설정 방식). Auto-apply·My Orders Only·My Patients Only 스위치 `hitSlop={10}`. `OrderSearchForm`·`OrderPatientListSection` 다음 값을 마지막 선택 기준으로 계산(화면 값이 따라오면 해제). 프로필은 손대지 않음(이미 hitSlop, 정상).
- **검증:** 에뮬 Auto-apply 12탭 되돌아감 0회·서버 값 일치·연속 3탭 정확, 가장자리(hitSlop 안) 입력 확인. My Orders Only 연속 3탭 최종 값 정확·가장자리 입력. iOS 시뮬 8~12ms·가장자리 입력·서버 일치. 단위 테스트(확인 GET 이전 값 1회 후 유지, My Only 연속 탭) 추가, 전체 56/58(기존 실패 2 동일), tsc 기존 7, ESLint·Prettier 통과. 임시 로그 전부 제거. 목록 재그리기 지연(디버그 ~250ms)은 그대로.

## 2026-11-19 밤 — Auto-apply 안드로이드 잔여·프로필 수정 폐기 (당시 상태)

- 사용자 실기기: Android 2.2.5.354(STG 최신)에서 유저 크레딧 Auto-apply 토글이 여전히 답답, iOS 정상, Android 프로필 토글은 괜찮음. 저장 로직은 프로필과 동일 방식(즉시 표시·마지막 선택 순차 저장·실패 복귀·확인 GET 비차단·계정 변경 무시). 코드상 차이는 화면 구성: ① `BalanceCard`(react-native-fast-shadow `ShadowedView`) 안·FlatList 머리 영역, ② 토글마다 감싼 영역 배경/테두리색 변경, ③ hitSlop 없음(체감 무관). 원인 미확정, Android 측정 필요(사용자가 DEV 데이터 세팅 후 에뮬레이터 측정 예정). 사용자가 이 건 Jira 카드 생성.
- **DL-17524 측정 결과(11-19, DEV·디버그 빌드, 임시 로그 후 원복):** iOS 시뮬 Auto-apply 누름→애니메이션 12ms. Android 에뮬 Auto-apply 35~60ms, 연속 탭도 마지막 선택 기준으로 정확히 번갈아 감, 살짝 미끄러지는 터치(최대 14px)도 모두 입력됨 → 실기기 '첫 터치 씹힘'은 에뮬에서 재현 안 됨. 스위치 실제 터치 영역 40×24dp(1080폭 105×63px), hitSlop 없음(정상인 프로필은 hitSlop 10 → 약 60×44dp). 주문목록 My Orders Only는 재현: 누름→반영 187~245ms, 연속 탭 시 2·3번째가 갱신 전 값(false)으로 계산돼 같은 값이 두 번 나감(최종 값 어긋남). 환자 목록 My Patients Only는 같은 `!value` 방식(코드 확인, 측정 미실시). 수정 제안·승인 대기.
- DL-17524 사용자 실기기 재확인(STG): iOS v355는 프로필·오피스/유저 크레딧 탭·Auto-apply 모두 정상. Android v354는 Auto-apply만 이상 — 첫 터치부터 씹힘, 연속 터치 시 돌아갔다 오는 느낌. 나머지(프로필·탭)는 정상. 측정 시 '터치가 스위치에 도달하는지'(입력 누락)와 'JS 처리 지연'을 분리해 확인할 것.
- DL-17524 추가 제보: Android에서 주문목록 My ~ Only(`OrderSearchForm`)·환자목록 My Patients Only(`OrderPatientListSection`, FlatList 머리) 토글도 답답(이번 작업에서 로컬 저장으로 바뀜) — 첫 터치는 비교적 괜찮고 연속 터치 시 버벅임이 Auto-apply보다 더 큼. Auto-apply는 첫 터치부터 씹힘·연속 시 돌아갔다 옴. 프로필은 정상. 측정 대상에 두 My Only를 비교군, 프로필을 정상 기준으로 포함. 공통 후보(미확인): 목록(FlatList) 안/옆의 Switch, 토글 후 목록 재조회·재렌더.
- DL-17524 진행 방침(사용자 합의): ① 실제 발생 중인 유저 크레딧 Auto-apply를 Android에서 먼저 측정해 원인 확정(사용자 DEV 데이터 세팅 알림 후 시작, 사용자 요청으로 iOS 시뮬레이터·Android 에뮬레이터 둘 다 확인) ② 확정된 원인이 프로필 토글에도 해당하는지 검토만, 프로필은 현재 정상이므로 해당 없으면 손대지 않음.
- 프로필 마케팅 토글 "마지막 선택 기준 계산" 수정은 사용자 지시로 폐기(커밋 전 원복). Office HEAD 7f43cd45 clean.
- 참고: `__tests__/libs/useProfileMarketing.test.tsx` 14개 중 11개는 11-17 `77a4c639`(채널 독립 저장) 이후 갱신 안 돼 원래부터 실패(기능 문제 아님, 정리 여부 미정).

## 2026-11-19 저녁 — DL-17501 3차: 유저 크레딧 Auto-apply 토글 프로필 방식 적용 (Office 7f43cd45 푸시, STG iOS v355/Android v354·DEV v152/v152 CodePush, 당시 상태)

- 사용자 제보: 탭 전환 튐은 해결, 토글 자체가 답답하고 값이 풀렸다 되는 것처럼 보임, Android가 더 답답. 지침 대조 결과 11-17 프로필 토글 지침(즉시 표시·같은 필드 최신 선택 보존·저장 중 입력 허용·양OS 첫/연속 클릭 확인)이 이 토글에 미적용이었고, 2차(dcfe7aa3)에서 연속 선택을 미룬 것이 원인 중 하나.
- 원인 확인: DEV 서버는 PATCH 직후 0ms부터 새 값(구값 반환 없음). Android 디버그 앱 로그로 탭 직후 화면 전체 재렌더로 JS가 ~170ms 막히고, 그 사이 들어온 탭은 갱신 전 값으로 `!value`를 계산해 같은 값이 두 번 나가는 것 확인.
- 수정(Office feat/DL-16140, 미커밋): `libs/useAutoCreditUsageToggle`(누르는 즉시 draft 표시, 저장 중 입력 허용, 같은 필드 마지막 선택 순차 저장, 실패 시 확인값 복귀, 계정 변경 시 옛 결과 무시, 확인 GET은 입력 비차단, 다음 값은 마지막 선택 기준 계산). `features/credit/components/AutoCreditUsageSection`으로 토글 영역 분리(탭 시 이 영역만 재렌더). `useUpdateAutoCreditUsageMutation`은 저장 요청만, `useOfficeFinanceScope` export. CreditScreen 당겨서 새로고침은 refetchQueries로.
- 검증: 신규 토글 테스트 5 + 조회 테스트 2 통과, 전체 56/58(기존 실패 App·useProfileMarketing 동일), 변경 파일 ESLint·Prettier, tsc 기존 7 외 0. 기기 전환 확인은 사용자가 "개발 데이터 없음, 실기기 CodePush 후 직접 확인"으로 중단 요청.
- 참고(범위 밖): 프로필 마케팅 토글도 Switch의 `!value` 계산이라 JS가 막힌 상태의 연속 탭에서 같은 문제가 잠재.

## 2026-11-19 오후 — DL-17521·DL-17501 2차 치과앱 STG·DEV CodePush (당시 상태)

- 기존 PR 브랜치 feat/DL-16140(PR354 미머지)에 이어서 작업, Office `dcfe7aa3`(ab89cdee DL-17521 청구서 목록 헤더 Billing Statements, dcfe7aa3 DL-17501 Auto-apply 스위치 animateOnMount=false·저장 중 disabled 제거). 직전 배포(8209ebec) 대비 JS 2파일만.
- **게시·활성:** Office2.2.5 Staging iOS **v354** / Android **v353**, Development iOS/Android **v151/v151**. 4건 mandatory=true, disabled=false, rollout100%, history 확인. `scripts/codepush.js <env> all --mute`를 expect로 실행(Slack 생략).
- Lab·웹 조치 없음: Lab은 직전 배포(bbf1d96) 이후 변경 0, 웹은 이번 두 카드와 무관(해당 화면 없음). 
- 남은 것: 사용자 QA. DL-17521은 사용자가 Jira 상태 이동. 연속 탭 최신값 저장(프로필식)은 미적용·필요 시 별도.

## 2026-11-19 QA 브랜치 양앱 Staging·Development CodePush 완료 (당시 상태)

- 사용자 지시: PR은 그대로 두고 QA `feat/DL-16140`로 배포. 웹은 사용자가 직접, 앱은 에이전트가 Staging 먼저 → Development.
- 소스: Office `8209ebec`(DL-17488 읽음 재시도 f72285e5, DL-17496 Payments 6a0d1c2c, DL-17501·17506 크레딧 8209ebec), Lab `bbf1d96`(DL-17488). 원격 일치·clean, 직전 배포 대비 src/__tests__만 변경(네이티브 0).
- **게시·활성:** Office2.2.5 Staging iOS **v353** / Android **v352**, Development **v150/v150**. Lab1.0.6 Staging **v71/v71**, Development iOS **v49** / Android **v48**. 8건 mandatory=true, disabled=false, rollout100%, history로 branch·변경사항 확인.
- 방법: `scripts/codepush.js <env> all --mute`(Slack 생략). 스크립트가 변경사항 입력에 TTY를 요구해 `expect`로 입력 전달. Office isv.mp4 용량 경고는 기존 --force로 성공.
- **11-19 후속(Office ab89cdee·dcfe7aa3 푸시, feat/DL-16140 = PR354 이어서, 미배포, 앱만):** 사용자 지시로 기존 PR 브랜치에서 이어 작업(PR354 미머지, 웹 QA 브랜치는 머지됨). DL-17521 `StatementListScreen` 헤더 "Billing Statements"(목록이라 복수, 사용자 확정). DL-17501 후속: 사용자 재확인 결과 오피스 크레딧 정상, 유저 크레딧은 ① 탭 이동 시 Auto-apply 토글이 꺼졌다 켜짐(FlatList key에 filter → 헤더 재생성, Switch animateOnMount 기본 true) ② 클릭 시 저장·확인 재조회 동안 disabled 색으로 바뀌었다 돌아와 답답함. 수정: 프로필·알림설정 토글과 같이 `animateOnMount={false}`, disabled는 권한없음·오류·데이터없음만(저장/재조회 중 제외, 중복 입력은 기존 핸들러 가드). 연속 탭 최신값 저장(프로필식 큐)은 미적용 — 저장 중 추가 탭은 이전처럼 무시. 검증: 변경 2파일 ESLint·Prettier, tsc 기존 7건 외 0, Switch·auto-credit 테스트 5/5. 기기 확인은 사용자 QA.
- Jira 정리(11-19 마감): 사용자 본인 카드 DL-17488/17496/17501/17506/17507은 사용자가 READY FOR QA로 이동, DL-17505는 웹 배포 후 이동(DL-17507은 BE 반영 사용자 확인). DL-17470/17477 기존 READY FOR QA. 미작업 카드 없음, QA 결과 대기만 남음. 백엔드·QA 담당 카드 제외.
- Web DL-17505(346741924)·DL-17496(0c22f659d) 등은 사용자가 배포. PR4903/354/50 유지, 머지·Jira 변경 없음. 다음: 사용자 QA. 디자인 QA 4건 코드 완료.

## 2026-11-19 디자인 QA 4건 사전 검토(작업 전, 조사만)

- DL-17488·DL-17507은 사용자 판단으로 더 챙기지 않음(Ready for Deploy). 남은 담당 카드: 디자인 QA 4건. Jira 첨부(이미지·영상)는 도구로 내용 확인 불가.
- **DL-17496 Payment→Payments(간단):** "Payment" 표기 3곳 — Office 앱 알림함 도메인 `src/configs/utils/notification.ts:15`, Office 앱 설정 `notificationSettings.ts:32`, 웹 치과 설정 `shared/ui/src/NotificationUI/useNotificationMessages.ts:74`(lab은 이미 Payments). 원래 본체 PR에서 의도적으로 치과만 Payment였던 것으로 보이며 카드 본문엔 위치 없음 → 3곳 모두 Payments 권장.
- **DL-17506 Learn More 밑줄(간단):** Office 앱 `src/features/credit/screens/CreditScreen.tsx:393` 중첩 Typography에 `textDecorationLine: underline`만 있고 밑줄색 미지정 → `textDecorationColor`(information 파랑) 지정. 유저/오피스 크레딧 화면 공용.
- **DL-17505 띠배너 조사(11-19, 미작업):** 앱 헤더는 네이티브(`DentlinkWebView`→`Layout` Header)이고 웹뷰는 그 아래 상자라 웹만으로 헤더 위 배치는 불가 → 앱이 그리기로. 앱에는 웹 GlobalBanner 같은 상단 전역 띠가 없음(홈 `HomePaymentReplacementBanner` 카드형만). 웹 GlobalBanner: 결제교체는 홈(`/`) 전용, 웹뷰에서 뜨는 건 웰컴크레딧(GET `/office/credits/own/welcome`, 24h 닫기 localStorage, 만료 카운트다운). 앱 생성모델에 같은 API 있음(서비스·쿼리 미사용) → BE 불필요. 전역 위치: Root·BottomTab·Notification 네비게이터가 공통 `ScreenSafeArea`(상단 inset)를 쓰므로 그 안 children 위에 두면 모든 화면 헤더 위에 한 곳에서 표시 가능. 웹은 `isDentlinkApp`이면 GlobalBanner 숨김 필요(이중 표시 방지). 결정 대기: 표시 화면 범위·제외 화면, 앱 닫기 규칙.
- **DL-17505 웹 여백안 구현(11-19, 커밋·푸시 Web 346741924, 미배포, feat/DL-16140):** `Layout.tsx` 사이드패널형 padding을 `resolveLayoutContentsPaddingTop(..., isHeaderHidden)`로 계산(헤더 숨김+배너면 44px). `layoutContentsPaddingTop.test.ts` 신규 3건, 주문상세 테스트 12건 통과, clinic tsc 0. 로컬 3000 모바일 폭+isDentlinkApp+브라우저 내 welcome 응답 대체로 확인: 배너 0~44px, 본문 44px부터 시작(겹침 없음), 닫으면 여백 0. 새로 열기 측정: welcome(360→403ms)이 주문(358→444ms)과 병렬로 먼저 끝나 밀림 가능성 낮음(1회·로컬 측정). 확인 후 localStorage·뷰포트 원복. 실제 앱 웹뷰는 DEV 배포 후 사용자 QA.
- **DL-17505 웹 여백안 검토(11-19, 미작업):** 겹침 원인 확정. 주문상세는 웹 Layout의 사이드패널형(`StyledHasSidePannelContainer`)을 쓰는데 `$isHeaderShow === false`(앱 웹뷰)면 배너 유무와 관계없이 padding-top 0. 기본형(`StyledContentsContainer`)은 `isHeaderHidden`+배너면 `globalBannerHeight`(44px)를 이미 줌. 웰컴 배너는 웹뷰 상단 `top:0` 고정이라, 사이드패널형도 헤더 숨김+배너일 때 44px 주면 앱 헤더 → 배너 → 본문 순서. 웹 1곳 조건 수정, 앱 작업 없음, 닫으면 여백도 사라짐. 주문상세 탭은 sticky 아님. 디자인 '헤더 위'와는 다름.
- **11-19 디자인QA 3건 수정(커밋·푸시 완료, 미배포: Office 6a0d1c2c·8209ebec, Web 0c22f659d, feat/DL-16140):** DL-17496 Office 앱 `notification.ts`·`notificationSettings.ts`·테스트와 웹 `useNotificationMessages.ts` 설정 문구를 Payments로 통일. DL-17506 `CreditScreen` Learn More에 `textDecorationColor=information`. DL-17501 `RefreshControl refreshing`을 로컬 `isPullRefreshing`(사용자 당김)만 반영. 검증: Office tsc 기존 7건 그대로, 변경 파일 ESLint 통과, Jest(`--config jest.config.js __tests__`) 55/57 통과. 실패 2건(App 네이티브 모듈, useProfileMarketing)은 변경과 무관. Web clinic/lab tsc 0. 기기 확인은 저위험이라 생략. DL-17505는 앱 네이티브 배너 vs 웹 오프셋 방향 결정 대기.
- **DL-17501 User credit 토글 시 화면 튐(11-19 영상 확인·원인 확정, 미작업):** 대상은 알림설정이 아니라 Office `CreditScreen` User Credits의 Auto-apply 토글. 토글 직후 목록 전체가 약 1초 아래로 밀렸다 복귀. 원인: mutation `onSettled` invalidate → `autoCreditQuery.isRefetching=true` → FlatList `RefreshControl refreshing`에 포함돼 iOS 당겨서 새로고침 공간이 열림. 수정안: refreshing은 사용자 당김 새로고침(로컬 상태)만 반영. 난이도 낮음, 화면 1개. 웹은 RefreshControl이 없어 무관.
- **DL-17505 앱 주문상세 띠배너 가림(검토 필요, 웹 코드):** 치과앱 주문상세는 WebView(`OrderDetailScreen`, UA `DentlinkAppWebView`)이고 웹은 앱에서 헤더 숨김(`headerShown: !isDentlinkApp`). `_app`의 GlobalBanner(웰컴 크레딧·결제수단 교체, `position: fixed`)는 앱 WebView에서도 그대로 떠서 페이지 상단을 덮는 구조로 보임. "헤더 위로 위치 배정"의 헤더가 앱 네이티브 헤더인지 웹 내부 고정 영역인지 스크린샷 확인 필요. 수정 위치는 웹(clinic GlobalBanner/Layout 오프셋) 가능성 높음.

## 2026-11-19 알림 스프레드시트 랜딩 URL 정리 후속

- 사용자가 크레딧 PUSH 4건(142·146·148·150)을 NOTIFICATION 행과 같게, 159행 MFG_ORDER_SUBMITTED APP 랜딩을 `dentlink-lab://milling/orders/${orderNo}`로 직접 수정(확인함). `${scheme}`은 BE가 서비스 타입별로 `dentlink`/`dentlink-lab`을 넣는 것으로 정리(앱은 푸시 딥링크를 JS에서 경로만 읽어 이동하므로 환경별 스킴 불필요).
- 사용자 요청으로 에이전트가 시트 직접 수정: P3·P4·P8·P9·P14·P15·P21·P22의 `dentlink://confirm/${officeId}/...` → `${employerId}`(앱 `confirm/:employerId/...`가 이 값으로 소속을 맞추고 사용자 소속 목록의 `employer.id`와 대조). 재조회로 `${officeId}` 잔존 0 확인. BE가 실제로 employerId와 같은 값을 넣는지는 미확인.
- 추가 발견(미수정): 치과 NOTIFICATION 행 중 WEB 랜딩이 빈 칸 3건 — 39(ORDER_DESIGN_REJECTED), 43(ORDER_PLANNING_APPROVED), 50(ORDER_PLANNING_REJECTED). 같은 이벤트 기공소 행은 `/orders/${orderId}`.

## 2026-11-19 알림 스프레드시트 랜딩 URL 검토(카드 없음, 조회만)

- 대상: 알림 정의 시트 `1w1xwwEWRE0KgiJsOvldxIFbtNgWguohurf5kemIrW_g` 탭 "전체 알림(PM)" O(WEB 랜딩)·P(APP 랜딩). 앱 실제 딥링크 패턴(`src/configs/constants/deepLink.ts`, Office `f72285e5`·Lab `bbf1d96`)과 대조. 시트·코드 변경 없음.
- **크레딧 PUSH 행 불일치(사용자 지적 맞음):** 142(USER_CREDIT_EXPIRE PUSH)·146(USER_CREDIT_ISSUED PUSH)이 `dentlink://notifications`, 148(OFFICE_CREDIT_EXPIRE PUSH)·150(OFFICE_CREDIT_ISSUED PUSH)이 `dentlink://notifications?employerId=`로 되어 있어 같은 이벤트의 NOTIFICATION 행(141·145 `dentlink://credit`, 147·149 `dentlink://office/credit?employerId=`)과 다름. 앱은 `credit`(CreditScreen USER)·`office/credit`(CreditScreen OFFICE) 두 경로를 구분하고 웹도 `/credit`·`/office/credit`로 구분 → 유저 크레딧은 `dentlink://credit`, 오피스 크레딧은 `dentlink://office/credit?employerId=`가 맞음(전부 office/credit 아님).
- 그 외 APP 랜딩은 앱 패턴과 모두 일치: confirm, order/:employerId/:orderId(+scanner-draft-received, +isCasePreferenceModalOpen는 Lab), shipment tracking(Office), feedback/:employerId(Office 전용 행), chat, contact, billing/statement, milling/orders/:orderNo(Lab), notifications.
- 표기만 다른 곳: 디자인 컨펌 일부 행 `${officeId}` vs 나머지 `${employerId}`(값이 소속 ID면 문제 없음), 주문 업데이트 행 `${scheme}` 자리표시자, 165행 MFG_ORDER_SUBMITTED NOTIFICATION의 APP 칸이 "밀링센터는 일단 보류" 문구(다음 행들은 `dentlink-lab://milling/orders/${orderNo}`). 실제 BE 발송값은 미확인(시트 기준).

## 2026-11-19 DL-17488 추가 점검 — 알림센터 안 클릭(웹·앱) 읽음·랜딩, 수정 불필요

- 사용자 의도 정정: 웹은 푸시가 아니라 "알림센터에서 알림 클릭 시 랜딩 URL·읽음 처리", 앱은 푸시 랜딩은 가볍게·읽음 처리 중심. 앞선 검토는 앱 푸시 경로만이라 클릭 경로를 추가 점검.
- **웹(QA `feat/DL-16140@cdf311cfc`):** 공용 `NotificationCenter.tsx` 클릭 시 안읽음이면 읽음 PATCH(`read/partial`)를 먼저 보내고(완료는 안 기다림) 랜딩 이동. 호스트 `useNotificationLanding`은 같은 사이트 경로면 `router.push` SPA 이동이라 페이지가 내려가지 않고, 알림센터는 헤더에 남아 요청이 끝까지 진행. 실패 시 오류 토스트, 성공 시 안읽음·목록 재조회. dev 실제 알림 55건(치과22·기공소33) `landingUrl` 모두 `/orders/...` 상대경로 확인(조회만). 이론상 다른 도메인 절대 URL이면 전체 페이지 이동으로 요청이 끊길 수 있으나 현재 데이터엔 없음 → 수정 안 함.
- **앱(Office `f72285e5`·Lab `bbf1d96`):** 알림함 클릭은 읽음 요청(5초 timeout)을 **기다린 뒤** 랜딩, 실패해도 랜딩은 진행, 중복 탭 차단, 완료 후 목록 재조회. 실패 표시: Lab은 화면 토스트, Office는 전역 mutation 오류 처리 토스트(네트워크·HTTP 오류). 사용자가 다시 누르면 재시도됨 → 수정 안 함.
- 결론: DL-17488 FE 조치는 앞선 앱 푸시 읽음 재시도 보완으로 충분. 코드·Jira·배포 변경 없음.

## 2026-11-19 DL-17488 보완 — QA 누적 브랜치 push, 미배포

- 사용자 승인: 같은 QA 누적 브랜치에서 작업만, 배포 없음. 구현 전 사용자 요청으로 "화면이 빨리 열리는 등 동작별 타이밍"을 한 번 더 검토: 탭 직후 랜딩이 먼저 일어나도 읽음 기록은 대기열에 남고, 처리 조건(로그인·CodePush 종료·화면 준비·앱 활성)이 갖춰지면 실행됨. 동작별로 기록이 사라지는 경로는 없고, 문제는 실패 후 재시도 시점과 알림함을 바로 열 때의 순서로 모임. 웹은 앱 푸시를 받지 않고 `deliveryId`/`read/push`/서비스워커 사용이 없어 관련 없음(작업 안 함).
- 구현(양앱 동일): `fcmHandler.ts`에 실패 시 3초·10초·30초 뒤 최대 3회 `pushReadRevision`을 올려 재처리 요청(RootNavigator 기존 조건으로 flush), 성공 시 재시도 기록 삭제, 계정 변경 시 예약 정리, `requestPushNotificationReadFlush` 공개. `NotificationCenterScreen` 포커스 때 남은 읽음 요청 먼저 처리 요청. 테스트: 재시도 횟수·간격·정리, 기존 실패 테스트는 fake timer로 예약 정리.
- 커밋·push: Office `feat/DL-16140@f72285e5`, Lab `feat/DL-16140@bbf1d96`. PR354/50 본문(Changes·Issue·Validation)에 DL-17488 추가. **배포·CodePush·머지 없음**, Jira 상태·댓글 변경 없음.
- 검증: Office 관련 27 suites/394 tests, Lab 17 suites/171 tests 통과, prettier·eslint 오류 0. **tsc 기준선 변경**: Office 7·Lab 6 — 직전 QA 커밋(22c3349/77881a6, 사용자 지시로 테스트 생략)의 RootNavigator `screenLayout` `navigation` possibly undefined 타입 경고 1건씩. 런타임은 항상 전달되고 STG에서 사용자 확인 완료라 이번 범위에서 수정 안 함(필요 시 별도). 실기기·실제 푸시 확인은 QA 몫.
- 남은 FE 범위 밖 확인: 푸시 payload의 deliveryId 유무, 빠른 탭 시 BE 발송 기록 커밋 타이밍, 서버 조회 지연(사용자 실기기 푸시 테스트 때 Reactotron으로 구분 가능).

## 2026-11-19 DL-17488 푸시 탭 후 읽음 간헐 미처리 — FE 코드 검토(조사만, 코드 변경 없음)

- 목적(사용자 카드 댓글 45126): 항상 안 되는 문제가 아니라 "간헐적"이라 로직상 FE가 손볼 곳이 있는지 점검. 기준 QA 브랜치 Office `22c3349`, Lab `77881a6` (`src/configs/utils/fcmHandler.ts` 읽음 대기열·flush, `RootNavigator` flush 조건, 서비스, 기존 테스트).
- **문제 없음:** 앱 상태별 탭 경로 5곳(포그라운드 notifee PRESS, 백그라운드 onNotificationOpenedApp, 종료 상태 getInitialNotification·notifee 초기 알림, Android notifee 백그라운드 PRESS) 모두 랜딩 전에 `deliveryId`를 AsyncStorage 대기열에 넣고, 랜딩 성공·중복 URL 처리와 무관. 앱 재시작·CodePush 재시작에도 남음. 읽음 API는 스웨거상 유저 기준이라 다른 치과/기공소 알림도 처리됨. 포그라운드 표시용 notifee 알림도 원본 data(deliveryId)를 그대로 복사. 성공 시 알림함·안읽음 쿼리 무효화(설정 제외). 두 앱 구조 동일.
- **FE 개선 후보(가장 유력):** 읽음 PATCH가 실패하면(5초 timeout, 네트워크, 0000/0001 외 응답, accountContext 없을 때 401) 항목은 보관되지만 **재시도는 다음 계기에만**(앱 백그라운드→복귀, 다음 푸시 탭, accessToken 변경; Lab은 소속 변경도). 앱 안에 계속 머무르면 그 알림이 안읽음으로 남아 "간헐적" 증상과 맞음. 또 랜딩 직후 알림함을 바로 열면 PATCH 완료 전 GET이 먼저 나가 잠깐 안읽음으로 보일 수 있음(성공 시 무효화로 자동 정정). 조치안: 실패 시 제한 횟수 자동 재시도 + 알림함 진입 시 대기열 flush. 작은 변경·양앱 동일.
- **드문 경우:** Office는 대기열 저장소 읽기 실패 시 새 항목을 저장하지 않고 버림(기존 기록 보호 의도, 테스트 존재). Lab은 경고만.
- **FE 범위 밖(확인 필요):** 모든 알림 푸시 payload에 `deliveryId`가 실리는지, 푸시가 BE 발송 기록 커밋 전에 나가 아주 빠른 탭에서 PATCH가 실패하는지, 서버 읽음 직후 조회 지연, FCM 전달. 사용자 실기기 푸시 테스트 때 payload의 deliveryId 유무와 탭 직후 PATCH 응답(Reactotron 네트워크)으로 구분 가능.
- **체감 요인:** 같은 문구의 알림이 여러 개 쌓이면(dev 데이터처럼) 누른 건은 읽음이어도 비슷한 다른 건이 안읽음으로 보일 수 있음.
- Jira 댓글/상태 변경 없음. 수정은 사용자 승인 시 QA 누적 브랜치 `feat/DL-16140`에서.

## 2026-11-19 사용자 현황 정리(사무실 Claude 알림센터 세션)

- BE 답변(DL-16140 45009, DL-17114 44994)은 댓글로는 안 달렸지만 사용자 판단으로 **BE 코드에 이미 적용**된 것으로 본다 → 더 이상 "BE 답변 대기"로 다루지 않는다.
- 실기기 푸시 테스트는 사용자가 QA와 함께 이미 진행 중이다(별도 잔여로 올리지 않음).
- 남은 것: (1) 신규 카드(DL-17488 등, 사용자 지시 시 착수) (2) 진행 중인 QA(누적 `feat/DL-16140`, PR 웹4903·Office354·Lab50) (3) QA 완료 후 머지·배포(사용자 지시).
- 현재 상태: 세 QA 브랜치 원격 일치·clean(웹cdf311cfc, Office22c3349, Lab77881a6), 11-17 이후 코드·배포 변경 없음.

## 2026-11-17 사용자 해결 확인 · 지침 보완 · 마감

- 사용자가 최신 Staging CodePush 후 “이제 처리되었음”으로 해결 확인. 앞선 프로필 반응/애니메이션 개선 확인과 함께 사용자 확인으로 기록하며, 에이전트가 모든 서비스·기기를 재테스트한 것으로 확대하지 않는다.
- DL-17470(배경색), DL-17482(스위치/프로필)는 Jira 실조회 시 이미 **READY FOR QA**. 사용자 요청 상태와 같아 불필요한 재전환 없이 유지. Done 변경, 새 댓글/본문 수정 없음. 신규DL17488은 별도 미착수 유지.
- 사용자 필수 지침: **앱 신규 스크린 추가 시 반드시** 노치/상태바·safe area·헤더·본문색과 inset, 진입/뒤로가기/홈·프로필 복귀를 처리. 탭/중첩스택 구분, 기존 화면 회귀 및 부가 크레딧/청구서 포함. DEVELOPMENT_STYLE 및 AGENTS 명시; 관련 변경도 적용. 위험 기반 검증 및 명시적 실행 생략 요청은 유지, 전체 검수 강제 아님.
- 프로필 학습: 독립 PATCH 채널은 상호 대기하지 않되 같은 필드 순서·최신 대기 선택·실패복구·오래된 응답/계정 보호·서버 재대조 유지. 전체 객체 PUT/결합 설정에는 일반화 금지. DEVELOPMENT_STYLE 및 Claude 지침 메모리 동기화.
- 현재 배포/코드: Office2.2.5 STG iOSv352/Androidv351(22c3349), Lab1.0.6 STG 양OSv70(77881a6). QA feat/DL-16140, PR354/50 미머지 유지. 웹/DEV/제품코드/추가 배포 변경 없음.
- Git 개인컨텍스트와 Claude 메모리·Codex 로컬 지침/메모리 기록 후 대기. 다음 사용자 QA/신규카드 요청 전 자동 조사·테스트·배포·폴링 없음.

## 2026-11-17 하단 탭 배경색 보완 Staging CodePush 완료

- 사용자 명시 승인: 테스트 제외, 앞서 수정한 QA 브랜치 양앱 STG CodePush. 추가 코드 변경 없이 Office22c33497124f0f5553bfee07e15045dfe5e4c32d / Lab77881a6393bdac297aaf8bb9e266da5d62152f85를 게시했다.
- 게시 및 활성화 완료: **Office2.2.5 iOSv352 / Androidv351**, **Lab1.0.6 iOSv70 / Androidv70**. history 각1회로 source/label/target/enabled 확인. 기존 scripts/codepush.js staging all --mute 제품별 직렬 실행. Office 기존 isv.mp4 크기 경고는 게시 성공을 막지 않음.
- 배포 번들링 외 테스트·lint·타입검사·시뮬/에뮬·실기기 실행은 사용자 지시대로 생략. 실기기 해결/무회귀를 확인한 것은 아님. 사용자가 홈·프로필 노치와 본문색 일치, 알림함↔설정 및 크레딧·청구서 진입복귀를 확인할 차례.
- QA feat/DL-16140 및 기존 PR354/50 미머지 유지. 웹·Development·Jira·native 바이너리 변경 없음. 이전에 개선됐다고 보고한 프로필 저장/스위치 로직도 이번에 추가 변경하지 않음. 신규DL17488 미착수 유지. 기록 후 사용자 QA 피드백 대기, 자동 추가 조사/폴링 없음.

## 2026-11-17 STG v351 이후 피드백 · 하단 탭 배경색 추가 수정 (미배포)

- 사용자 실기기 보고: 알림 화면 전환 개선, Office 프로필 반응·애니메이션 자연스러움. 그러나 홈/프로필 노치가 흰색이고 본문 회색으로 남는 회귀. 새 크레딧·청구서 목록도 같은 처리가 필요한지, 프로필 독립 저장 API 영향 질문.
- 양앱 RootNavigator에서 일반 BottomTabNavigator의 안전영역 감싸기를 제외하고 BottomTabNavigator screenLayout에서 탭별 확정 색상을 직접 사용. 상위에서 중첩 leaf 상태를 추정하던 경로 제거. Office Home/Profile mono200, 다른 탭 white; Lab Home mono200·Profile 기존 본문 white 유지. Lab 밀링 탭은 기존 루트 처리 유지(별도범위).
- Office **22c3349**, Lab **77881a6**, QA feat/DL-16140 commit/push. 기존 PR354/50 유지. **추가 CodePush는 하지 않음**; 현재 배포는 Office iOSv351/Androidv350, Lab 양OSv69 그대로. 웹·DEV·Jira 변경 없음.
- CreditScreen/StatementListScreen은 RootStack의 ScreenSafeArea가 이미 감싸며 Layout 기본 배경 white와 동일. 중첩 탭 예외와 무관하므로 별도 중복 inset/래퍼를 추가하지 않음. 이번에는 해당 화면 코드 변경 없음.
- 프로필 API 확인: SMS /office/users/own/sms/marketing, Email /office/users/own/email/marketing 각각 PATCH; 전체 프로필 PUT이 아님. UI 선반영, 같은 채널 순차 처리, 실패 복구, 모든 저장 후 확인 GET·새 입력/계정 변경 응답 보호 유지. 서버 확인을 없앤 구조가 아니며 사용자 체감 개선 확인에 따라 코드 유지. BE 내부 동시성 구현까지 검증한 것은 아님.
- 사용자 직전 실행검증 생략 요청을 이번 연속 보완에도 유지: 코드 확인/포맷/diff만, 테스트·기기 실행 없음. 회귀 해결 실기기 확인은 미완료. 다음 사용자 승인 시 추가 QA 커밋 Staging CodePush 후 홈/프로필 상단색 및 크레딧/청구서 진입복귀 확인. 신규17488 보류 유지.

## 2026-11-17 실기기 재제보 후 재보완 · 실행검증 생략 · Staging 게시 완료

- 사용자: Office iOS STG 2.2.5.350에서도 알림함→홈·설정→알림함 상단 노치색 지연 및 프로필 Texts/Email 첫 클릭·연속 클릭 지연 재현. 이전 테스트 통과를 해결 증거로 확대하지 않는다. 이번에는 사용자가 코드수정·QA브랜치 STG CodePush를 승인하면서 테스트/기기검증을 명시적으로 생략하도록 지시했다. 이 생략은 이번 작업에만 적용한다.
- 코드: Office `feat/DL-16140` **77a4c639e20bd44bd416d49bd4ba677052aff239**, Lab **31be3ad9267987f48778c2a4230d42fd9450447f**, 각각 commit/push 완료. 기존 PR354/50 유지·미머지. 웹 cdf311cfc 및 DEV 변경 없음.
- DL-17470: 기존 Home/Profile은 탭 전환, 알림은 중첩 native stack이고 safe-area는 바깥 전역색을 사용했다. 색상 갱신 타이밍 보정만으로 충분하지 않았으므로 양앱 ScreenSafeArea 추가, Root/NotificationNavigator screenLayout에서 화면별 top inset·배경을 함께 전환하도록 변경. 이전 NotificationSafeAreaBackground와 이동 직전/beforeRemove 색상 패치 제거. 루트 렌더 View의 -top margin으로 기존 외부 inset 중복을 상쇄하고 화면 안에서 한 번 적용. 기존 색상 매핑·애니메이션 및 DesignConfirmation의 동적 배경 유지. **루트 JS 화면 레이아웃에도 영향이 있으며 기존 화면 무회귀는 실행검증하지 않았다.** App.tsx·네이티브·의존성 변경 없음.
- DL-17482: 사용자 프로필 의견은 참고사항으로 취급. Office useProfileMarketing을 SMS/Email 채널별 독립 저장으로 변경, 같은 채널은 순차 처리·최신 대기 선택 유지. 선택 즉시 UI 반영, 성공 시 해당 채널 캐시만 갱신, 실패 복구 및 계정/새 입력 보호 유지. 모든 저장이 끝나면 확인 GET을 비동기로 수행하고 그 사이 새 입력이 있으면 오래된 응답을 버림. 프로필 Switch 터치영역 hitSlop10 추가, 이번에는 공통 Switch 애니메이션 변경 없음. Lab에 같은 프로필 기능은 없어 추가하지 않음. 알림설정 입력 차단 정책은 유지.
- 사용자 요청에 따라 테스트·lint·타입 검사·시뮬/에뮬 실행 모두 생략. 코드 읽기/편집/포맷·Git·배포 번들링만 수행. 기존 테스트는 수정/실행하지 않아 이전 저장 순서 기대값과의 정합성은 검증되지 않음. 수정 완료와 실기기 증상 해결은 구분한다.
- Staging 게시/활성화 완료: Office2.2.5 **iOS v351 / Android v350**, Lab1.0.6 **iOS v69 / Android v69**. 기존 `node scripts/codepush.js staging all --mute` 제품별 직렬 실행, history로 target/label/source 확인. Slack 쓰기·PR머지·DEV배포·웹변경·네이티브빌드 없음. Office 기존 isv.mp4 용량 경고는 게시 성공을 막지 않음.
- 사용자 확인: 새 OTA 적용 후 알림함↔설정, 알림함→홈/프로필의 상단색·인셋, Office 프로필 첫 클릭과 Texts/Email 빠른 번갈아 선택/저장 유지. 이번 루트 JS 레이아웃 변경으로 다른 기존 화면의 상단 여백 이상도 있으면 제보 필요. 실행검증이 없어 크래시/회귀 없음 또는 완전 해결을 보장하지 않는다.
- Jira 상태/댓글 변경 없음. 신규 DL-17488 및 실제 푸시 발송은 미착수 유지. 다음은 사용자 실기기 QA 피드백; 자동 추가 테스트/리뷰/배포/폴링 없음.

## 2026-11-17 마감 — 웹·양앱 스테이징 QA 대기

- 사용자가 QA 작업 브랜치 기준 웹 스테이징 재배포 완료를 보고했다. 앞선 release 정본 배포에는 DL-17471/17475 웹 수정이 빠졌으나, 이후 재배포 완료는 사용자 확인으로 기록한다. 에이전트가 재배포 이후 Actions/실화면을 다시 조회한 것은 아니다.
- 현재 QA 대상: 웹 Clinic·Lab 및 Office·Lab 앱 iOS/Android 모두 스테이징. 앱 게시 확인은 Office2.2.5 iOSv350/Androidv349(a099f6c6), Lab1.0.6 iOS/Androidv68(c153db1). 이제부터 Development는 그대로 두고 스테이징만 다룬다.
- 기존 QA DL-17470/17471/17472/17475/17477/17482는 해당 제품 구현·검증·푸시·STG배포 기준 Ready for QA에 해당한다. 최종 QA 통과를 뜻하지 않는다. 마지막 Jira 조회상 17470/17471/17482는 CHECK REQUEST, 17472/17475/17477은 READY FOR QA, 17474는 완료. 이번 마감에서는 상태/댓글을 변경하지 않았다. 사용자 요청 없이 모두 Done 또는 실제 상태가 이동됐다고 주장하지 않는다.
- 신규 DL-17488 [앱] 푸시 클릭으로 서비스 진입 시 알림 읽음 처리 안됨은 해야 할 일. 목록에서 존재/제목만 확인했으며 상세 조사·수정·배포하지 않았다. 사용자가 나중에 진행한다고 명시했으므로 보류.
- 기존 QA PR 웹4903·Office354·Lab50 유지. 추가 코드·배포·리뷰·폴링·기기 실행 없음. 사용자 스테이징 QA 및 실기기 배경색/스위치/프로필 연속 선택 피드백을 기다린다. 다음 재개는 사용자의 QA 결과나 신규 카드 처리 요청을 기준으로 한다.

## 2026-11-17 추가 QA 스테이징 CodePush 완료·웹 배포 포함 여부 정정

- 사용자 승인: 이제 Development는 그대로 두고 Staging만, PR 미머지 QA `feat/DL-16140` 기준 양앱 CodePush. Office a099f6c695ce149f4b1b134d67d605a8af28d8bf, Lab c153db1aaa201207209bec6a42732e2b18d954e1. 각각 원격 일치·clean, package/Android/Xcode 2.2.5/1.0.6 검증 및 이전 배포 대비 JS/TS만 확인.
- 게시·활성화 완료: Office 2.2.5 Staging iOS **v350**, Android **v349**; Lab 1.0.6 Staging iOS/Android **v68/v68**. 4건 mandatory=true, disabled=false, rollout100%, history 각 1회로 target/branch/SHA 확인. 기존 scripts/codepush.js staging all --mute 직렬 실행, Slack 쓰기 없음. Development·웹·PR·릴리즈·native 바이너리 변경 없음.
- DL-17470/17482 추가 수정 이제 Staging 포함. 직전 최종 코드 양OS 로컬 검증/테스트 재사용, 새 기기 실행 없음. 검증 범위 새 앱 크래시 미발견; 실기기 OTA 수신과 배경색/스위치/Office 프로필 연속입력 최종 체감은 사용자 확인. Office 기존 isv.mp4 크기 경고는 기존 force 옵션으로 게시 성공.
- 사용자 Jira 상태 확인 요청: DL17472는 사용자 승인에 따라 Ready for QA로 이동, 17475/17477은 조회 당시 이미 Ready for QA. 17470/17482는 작업·푸시 완료이며 미작업이 아니었음. 그 이후 사용자가 지라를 그대로 두고 의견만 요청해 추가 상태/댓글 변경 없음. 새로운 QA는 조회/작업하지 않음.
- **웹 정정:** 사용자가 웹 STG를 이미 배포했다고 하여 처음에 17471도 포함됐다고 답했으나 실제 대조 결과 미포함. origin/stage 56d96f97cb64cf46d858bea8ad40f1cd384914b2 (release/v1.94.0 -> stage PR4905)의 Clinic run44054600919·Lab run44054600971 성공. 그러나 해당 소스 USERS는 filters.user/User이며 QA의 catalog.general/General 변경 없음; 17475 otherEmployersLabel 수정도 없음. PR4903 OPEN·미머지. 웹 QA cdf311cfc는 별도 feat/DL-16140에 있음. 배포 성공과 QA 수정 포함 여부를 구분해야 함.
- 사용자에게 17471/17475는 앱 배포 완료·웹 배포 대기이므로 Ready for Deploy 의견 전달, 상태는 그대로 둠. 사용자가 웹 STG를 **QA 작업 브랜치 기준으로 다시 직접 배포**하겠다고 함. 이번 세션에서는 그 후 배포 완료를 확인하지 않았음.
- 다음: 사용자가 웹 QA 배포 확인 및 양앱 실기기 QA. PR354/50/4903 유지, 추가 리뷰/신규QA/배포 자동 진행 없음.

## 2026-11-17 추가 QA — 앱 스위치·프로필 응답·배경색 재보완 (미배포)

- 사용자 추가 제보: 웹 스위치는 해결된 것으로 보고 코드 흐름만 1회 확인 후 변경하지 않음. 앱 스위치 잔여 깜박임, 치과앱 프로필의 첫 클릭/연속 클릭 지연, DL-17470 알림함→설정 및 다른 화면 복귀의 상단색 지연을 다시 처리. 기존 QA 누적 PR 유지, 이번 추가 배포/머지 없음.
- Office `feat/DL-16140` **a099f6c6** (스위치·프로필 `5e76b3c`, 배경색 `a099f6c`), Lab **c153db1** (스위치 `e52efbb`, 배경색 `c153db1`). 모두 push·clean·origin 일치. PR354→release/v2.2.5, PR50→release/v1.0.6 본문 최신화, OPEN·미머지 유지. 웹 cdf311cfc 그대로.
- DL-17482: 양앱 Switch 기존 RN Animated를 유지하면서 위치/색상의 분리된 400/500ms 애니메이션을 단일 native progress 200ms로 통합. memoized interpolation, 기존 위치·크기·색상·초기 애니메이션 옵션 유지. 설치 RN의 NativeAnimatedAllowlist에서 color 지원 확인; 네이티브 파일·의존성 변경 없음.
- 치과앱 프로필: 기존 첫 클릭 draft는 즉시였으나 PATCH+확인GET/일반 isFetching 동안 다음 클릭을 버림. 사용자 추가 설명에 따라 입력은 즉시 받고 요청은 직렬화, 채널별 최신 대기 선택만 유지. 이전 완료/실패가 더 최근 선택을 지우지 않도록 보호. 확인GET, 실패복구, 사용자/서비스 변경 stale 보호 유지. Lab에 동일 marketing profile 화면은 없어 기능을 새로 만들지 않음. 알림설정 자체의 저장 중 입력차단은 유지.
- DL-17470: 기존 root navigationRef가 늦게 갱신될 수 있어 렌더 state 우선 및 내부 Notification navigator layout 연동. 이것만으로 Android 영상에서 약 1초 이상 지연이 남아, 기존 피드백 이력 c205fe07의 tabPress 선갱신 방식을 확인해 벨/설정 이동 및 beforeRemove 복귀에서 먼저 색상 갱신. 루트 색상 매핑·기존 전환 애니메이션 유지, App.tsx·전역 native/UI 구조 변경 없음.
- 사용자가 추가로 요청한 치과앱 크레딧/청구서 화면: 본문·헤더 흰색 유지, 홈/프로필 등으로 돌아가는 beforeRemove 경로 포함. 양OS `dentlink-dev://credit?employerId=86`, `dentlink-dev://billing/statement?employerId=86` 실제 진입·복귀 확인. 처음 production scheme으로 실행한 로컬 점검은 dev 앱에 연결되지 않아 수정한 테스트 경로로 재확인; 제품 랜딩 계약 변경 아님.
- 검증: Office 관련 Jest 2 suites/15 tests(지연·실패·연속 선택·계정 변경 포함) 통과, lint 오류0 기존 root 경고3씩. 타입 baseline/current Office6/6, Lab5/5 신규0. Office iOS/Android 프로필 두채널 변경·원상복구·화면복귀 후 값 유지, 양앱 알림함/설정/복귀 및 Lab LinkTalk off/on 복구 확인. Android 영상 /tmp/notification-color-final2.mp4·color-frames2.log에서 상단색이 늦게 따라오지 않고 이동 시작에 갱신됨 확인. 완벽한 실기기 체감 또는 실제 FCM QA로 확대하지 않음.
- 개발중 hook 구조 변경 Fast Refresh에서 render error가 있었고 앱 완전 재시작 후 최종 경로에 재발 없음. Android Lab은 스냅샷의 이전 실행이 남아 최초 화면 selector 실패, 해당 앱 종료·새 소스 연결 확인 후 양OS 검증 완료. 마지막 crash buffer에는 emulator Bluetooth 시스템 오류만 있으며 앱 native crash 미발견. 이 과정을 제품 크래시 해결 또는 실기기 무결함 보장으로 기록하지 않음.
- FCM 테스트 사용자 질문: 양앱 __tests__/utils/fcmHandler.test.ts는 알림센터 본체 Office0a131041/Labdfb3051에서 최초 추가, QA d77d8e5/db332cc에서 배너 대기분리 검증 보강. 사용자 기준에 따라 기존 변경 유지, 이번 추가 보완에서는 수정하지 않음.
- Jira 결과 댓글 DL-17470 **45124**, DL-17482 **45125** 추가. 상태/원본문 변경 없음. 이번 미배포 명시. 새 CodeRabbit 리뷰 조회/폴링 없음.
- 지침: 공유용은 결과+필요한 근거만 쉬운 말로 한 번에 복사; 불필요한 결론 반복 금지. 실제 연속입력 지연은 가상 트래픽 대비와 구분해 범위 내 대기 선택 처리 가능. 타이밍 QA는 최종 스크린샷만으로 완료 단정 금지. SESSION_WORKFLOW·DEVELOPMENT_STYLE 갱신 및 Claude 메모리 동기화.
- 다음: 이번 QA 커밋 배포는 사용자 승인 후에만. 새 버전 실기기에서 프로필 연속 선택·스위치 체감·알림함↔설정↔홈/프로필 배경색 전환 재확인. 현재 배포본은 Office75dd7fd6/Lab667dce2의 DEV/STG OTA 그대로. 이번에 연 검증용 Metro·기기는 종료하고 사용자 작업창/웹은 건드리지 않음.


## 2026-11-17 배포 후 사용자 QA 확인·결과 댓글 정리

- DL-17477: 사용자가 iOS·Android에서 팝업의 설정으로 가기→OS 허용 요청→허용 후 알림 설정 항목 생성/활성화를 확인했다고 보고. 해당 최초권한 경로 정상 처리로 판단. 사용자 직접 댓글용 문구만 제공, 이 카드에는 대신 게시/상태변경하지 않음. 어느 제품·OS버전까지 확인했는지는 추가 추정하지 않음.
- DL-17474: 제목을 [QA][치과·기공소앱] 포그라운드 푸시 배너 간헐적 미표시 점검·보완으로 변경. 원본문 유지. 댓글45121에 코드보완·DEV/STG배포 완료, 기존 채팅억제/중복방지 유지, 원래간헐증상 실푸시재현/중복수정과 연관성 미확인 명시.
- DL-17470: 원본문·제목 유지. 댓글45122에 상단배경색/수동새로고침 분리 수정·양OS로컬검증·DEV/STG배포 완료, 실기기최종확인은 별도라고 기록. 두카드 상태는 변경하지 않음.
- DL-17482: 사용자 실기기에서 스위치가 일부 개선됐으나 아직 완전히 해소됐다고 보기 어려운 추가 피드백. 1~3 정리부터 하고 세부증상은 다음에 알려주겠다는 지시로 **추가 조사·코드수정 보류**. 다음 요청에서 해당 QA 이어 검토, 완료로 단정하지 않음.
- 이번 작업은 Jira 제목/댓글 및 기록만. 코드·PR·배포 추가변경 없음.

## 2026-11-17 QA 브랜치 양앱 Development·Staging CodePush 완료

- 사용자 명시 승인: 릴리즈가 아닌 **QA feat/DL-16140**로 양앱 DEV/STG 모두 배포. 웹은 사용자가 배포할 예정이며 이번 실행에서 웹/PR/리뷰/머지는 변경하지 않았다.
- 소스: Office `75dd7fd69899e6bb9318352c196feceb0b7e03e5`, Lab `667dce2223fdae300dc7e4c0ad2028f93a92fd1b`. QA 수정6건 포함, clean·origin 일치. 릴리즈 이력 포함 확인(Office release/v2.2.5 대비0뒤/5앞, Lab release/v1.0.6 대비0뒤/5앞, Web release/v1.94.0 대비0뒤/2앞). 이 확인 이후 별도 최신 fetch/병합은 하지 않음.
- **게시·활성화:** Office2.2.5 Development iOS/Android **v149/v149**, Staging **v349/v348**. Lab1.0.6 Development **v48/v47**, Staging **v67/v67**. 8건 모두 mandatory=true/disabled=false/rollout100%, 해당 환경 history1회 조회로 branch+SHA+targetVersion 검증.
- 기존 scripts/codepush.js dev|staging all --mute를 OfficeDEV→OfficeSTG→LabDEV→LabSTG 순서로 직렬 실행. Slack 발송 없음. 제품/OS 공통 tmp 경합 방지. Office 기존 isv.mp4 용량경고는 기존 --force 옵션으로 게시 성공; 새 자산 변경 아님.
- 호환성: package/Android/Xcode 버전검증 통과. 직전QA 대비 native/package/lock/patch 변경0. 앞서 최종 코드로 완료한 양OS 설정·OS권한 검증과 관련 테스트 근거 재사용, 불필요한 반복 기기검증 없음. 게시 성공은 단말 OTA수신·실제푸시·최종QA 통과와 구분.
- 사용자 재확인: 새 OTA 적용 후 알림설정/프로필/MyOnly 스위치 떨림·색상, 최초OS권한 요청 및 설정복귀, 실제 foreground푸시 표시. 양앱 로컬검증에서 새앱크래시 미발견. 간헐푸시 원래증상 실제발송 재현은 아직 없음.
- PR4903/354/50 및 Jira 개발완료 상태 유지. 리뷰는 사용자가 나중에 처리할 예정이므로 이번조회/처리/폴링 없음. 네이티브 Fastlane·AppTester 업로드/스토어심사/운영배포 없음. 다음 사용자QA/리뷰/배포요청까지 대기.
- 별도 확인 질문: DL17208 가입체크박스는 폼값 즉시변경·가입제출시전송이므로 이번 switch애니메이션/저장중disabled색상과 별개. 앱프로필은 즉시draft·입력차단·실패복구이며 기존 관련테스트통과, 이번공통Switch수정 적용. 이 질문에서 추가 제품코드변경 없음.


## 2026-11-17 QA 6건 구현·PR 준비 완료 — 미배포

- 사용자 승인: 알림센터 QA(디자인 포함) 처리, 관련 범위 교차검토, 검증·커밋푸시·PR 완성. 배포/머지 금지. DL-17474는 코드 위험만 최소 보완, 실제 재현 없는 무한 조사 금지. DL-17482 및 Android STG 치과앱 설정 스위치 떨림 제보를 중간 추가. OS 권한 관련 테스트 보강 명시 허용.
- 코드/PR 모두 푸시·clean·remote 일치: Web `cdf311cfc` (92ade37da 포함) `feat/DL-16140` → release/v1.94.0 [PR4903](https://github.com/Innvoaid/dentlink-client/pull/4903) 신규. Office `75dd7fd6`(fa326d5,c57af4b,d77d8e5) 같은 QA브랜치 [PR354](https://github.com/Innvoaid/dentlink-app/pull/354) → release/v2.2.5. Lab `667dce2`(692355a,3e500b0,db332cc) [PR50](https://github.com/Innvoaid/dentlink-lab-app/pull/50) → release/v1.0.6. 세 PR OPEN/non-draft/MERGEABLE 확인; 리뷰 승인 또는 새 리뷰완료를 뜻하지 않음. 자동 리뷰 폴링 없음.
- DL-17471: 인박스 카드 USERS 분류 General/일반으로 웹·양앱 정정. 설정 User 탭과 별개. 크레딧/결제 특수분류 유지.
- DL-17472: 양앱 서포트 헤더 아이콘 mono600. Office 실제 홈 ChannelTalkButton까지 확인·수정(DentlinkSupportButton만 고치면 홈에 반영 안 됨). Lab 실제 홈 회색 확인.
- DL-17475: 치과 웹 배너가 모달 title을 쓰던 오류 수정, 웹·Office 배너 `Unread notifications at other offices.`; 모달 제목 유지.
- DL-17477: 양앱 공통 사용자 동작 시 최초 requestNotifications, 이미 거절/차단되면 기존 OS 설정 이동. Android12/13+ 구분, 최초 거절 뒤 불필요한 즉시 설정 이동 없음, native prompt AppState 변화 중복처리 방지. 권한만 허용한 banner/popup은 서버 수신값 자동변경 안 함, 선택 target이 있는 경우 그 항목만 반영. context/unmount stale callback 방지 유지. JS만 수정, native/dependency/build 변경 없음.
- DL-17474: fcmHandler foreground에서 pending/linkTalk summary invalidate 응답을 await하던 연결을 분리하고 실패 처리. 조회 지연/거절이 배너를 막지 않도록 테스트 확인. 현재 채팅 알림 억제, 이미 연 messageId 중복방지 유지. **실제 원격 푸시를 발송·간헐증상 재현한 것은 아님**; 실기기 FCM 재확인 필요.
- DL-17482: 양앱 공통 mid Switch는 OFF left3 / ON left0 변경과 native translate0→20이 겹쳐 켜질 때 3px 반대방향 점프. left3 고정·translate17로 최종 위치 유지, animateOnMount=false 초기값도 실제값 반영. Office 신규 회귀테스트가 기존 소스에서 실패·수정 후 통과. 해당 컴포넌트를 사용하는 My Only/프로필/알림설정 공통 적용. 웹 프로필 SMS/Email 저장 중 disabled 색상 변경을 제거하고 capture+기존 hook guard로 입력차단 유지. 웹 목록 URL필터 흐름은 유지; 모든 신고화면의 주관적 체감지연까지 실제 재현·완치 주장 금지.
- 검증: Office Jest8suite115tests, Lab6suite94tests, 웹Clinic22/Lab4tests 통과. 앱 변경lint 오류0(기존warning). 전체 앱타입은 baselineOffice6/Lab5 유지·추가0. 웹Clinic/Lab/Admin 타입 통과, 정상 push hook lint/단위검사 통과. shared UI 단독 root eslint는 기존 storybook plugin중복 한계. 실데이터 E2E 사용자 지시 제외 및 guardSKIPPED. 새 Storybook 없음, 번역Sheet/사용처메타 작업 없음.
- Runtime: 같은 QA source/Development로 제품별 iOS17Pro(iOS26.5)·AndroidAPI36 순차 검증. Office 양OS 설정 OFF→ON 복구, Android 최초허용창·배너제거 확인. Lab iOS 최초허용창→허용→배너제거, Android OS알림설정→권한허용복귀→배너제거 및 양OS 설정OFF→ON 복구. 저장계정/서버값 복구. 실제 STG 바이너리·OTA·원격FCM 검증으로 확대하지 않음. 테스트 도구 selector/한국어 버튼 선택 실패는 수정해 최종 flow통과; 앱 크래시로 보고하지 않음. Android crash버퍼는 Bluetooth시스템프로세스 기록뿐, 이번앱 crash확인 없음. 종료 시 이번 작업에서 시작한 Metro8081/8082·에뮬·시뮬만 종료.
- Jira 17471/17472/17475/17477/17474/17482 **Ready for Deploy(개발완료)**. 각 댓글45114~45119에 사용자 관점 결과·PR·미배포/검증한계 기록. 기존 원문/첨부/부모/SP 유지. Done/최종QA완료 아님. 기존17470은 앞선 배포 상태 유지.
- 현재 영향: 이번 추가6건은 모두 미배포. 기존 STG Office iOSv348/Androidv347, Labv66 및 Fastlane 바이너리 상태는 변경 안 함. 실기기에 아직 떨림이 보이는 것은 이번 수정 OTA 전 상태일 수 있음. 배포 요청 전까지 누적QA branch/PR만 유지.
- 다음: 사용자 검토/신규QA/명시 배포 요청 기다림. 배포하면 최초OS권한·설정복귀, 신고된 스위치화면의 체감과 실제foreground푸시를 재확인. 모든 제보화면 전수검수나 무한reviewpolling 없음. 밀링/기존카메라·사진 권한/본체외Home·email은 이번 QA 제외.


## 2026-11-17 DL-17477 OS 알림 설정 QA 등록 확인 — 구현 대기

- 사용자가 https://innovaid.atlassian.net/browse/DL-17477 을 이번 알림 권한 건의 카드로 지정. 이번 요청은 확인·검토·메모리만이며 카드/코드 수정 금지.
- Jira 실조회: 제목 `[앱 IOS 기공소] 기기 알림 설정 할 수 있는 화면으로 랜딩 안됨`, 하위 작업, 담당 Frankie, 상태 해야 할 일, 우선순위 Medium. 재현은 최초 실행→알림 ON 유도 팝업→앱 접근 권한 설정에 도착하지만 알림 항목 없음. 앞선 사용자 증상과 코드 검토 결과에 부합한다. 다만 카드에는 실제 OS 권한값이 없으므로 단말 NotDetermined 상태까지 측정된 것으로 주장하지 않는다.
- 카드의 신고 범위는 기공소 iOS. 코드상 같은 최초 요청 누락이 치과앱에도 있으며, 사용자 요청대로 향후 양앱의 팝업/배너/Push 토글 및 iOS·Android 분기를 함께 검증해야 함. Android의 알림설정 직행은 유효하므로 iOS와 동일한 결함으로 확정하지 않음. 기존 가입 안내·설정복귀 처리는 보존. 카메라·사진 기존 공통 권한 위험은 DL-17477과 별도이며 이번 카드에 섞지 않음.
- 다음 사용자 구현 승인 시 제품별 기존 QA 누적 feat/DL-16140 / Office PR354·Lab PR50에 수정분을 쌓는 기존 운영 원칙 적용. 이번 코드는 수정/커밋/배포하지 않았고 Jira 제목·본문·상태·댓글도 변경 없음. 현재 구현 승인 대기.

## 2026-11-17 QA 누적 작업 브랜치 → 양앱 Staging CodePush 완료

- 사용자 명시 승인으로 **릴리즈가 아닌 미머지 `feat/DL-16140`** 에서 Staging 배포. Office `5239f3beb0d1d6e8d58ed44671acc405b1bcadf6`, Lab `85e56f5023a6be8fe5ef0f9ecc208d165725c977`. PR354/50은 OPEN·미머지 유지, base release/v2.2.5·release/v1.0.6 그대로. 코드·PR·릴리즈 브랜치 변경 없음.
- 완료 라벨: **Office 2.2.5 iOS v348 / Android v347**, **Lab 1.0.6 iOS·Android v66**. 각 게시 성공 및 history 1회로 isDisabled=false, isMandatory=true, rollout=100, target version, 설명의 QA branch/SHA 확인. 이전 STG Office v347/v346·Lab v65를 대체했다. 웹·Development·Production 변경 없음.
- 양앱 버전 검증 통과(package/Android/Xcode), QA branch local/remote 동일·clean. 기존 STG release source 대비 각 3파일의 DL-17470 JS/TS 변경뿐이며 native/package/lock/patch 차이 없음. 기존 검증된 동일 커밋이므로 기기 전수검사 반복하지 않음. 제품·플랫폼 순차 `node scripts/codepush.js staging all --mute` 실행, Slack 쓰기 없음.
- 영향: 홈↔알림함↔알림설정의 Safe Area/노치 배경색 전환 보완, 자동 재조회와 사용자가 당겨서 하는 새로고침 표시 분리. 직전 양OS 검증 범위에서 새 크래시/동작 문제를 찾지 못함. 이번에는 게시·활성화까지만 확인했고 실기기 수신/OTA 적용/사용자 최종 QA는 아직 확인하지 않음.
- 사용자 확인: 업데이트 적용 후 양앱 홈→알림함→설정→뒤로 이동의 상단색 전환 및 당겨서 새로고침 표시. 자동 재조회 때 불필요한 뺑글이가 생기지 않는지. Office 기존 isv.mp4 1.48MiB 자산 경고는 기존 force 배포 옵션으로 게시 성공; 이번 추가 자산 아님.
- Jira DL-17470은 기존 건별 QA 카드 유지(이번 상태/댓글 변경 없음). 향후 알림센터 QA도 제품별 같은 누적 branch/PR에 쌓고 명시적 승인 때만 배포/머지. 이번 배포는 PR 머지 승인이 아니다. 다음: 사용자 실기기 QA 결과나 다음 요청까지 대기, 자동 모니터링/리뷰 폴링 없음.

## 2026-11-17 통합알림센터 QA 누적 운영 — 현재 적용 기준

- **이 프로젝트 한정 사용자 결정:** Jira는 QA 건별 카드로 유지하되, 수정 코드는 제품별 QA 누적 브랜치/PR 하나에 계속 쌓는다. 에이전트/세션이 바뀌어도 이 기준을 유지한다. 건마다 브랜치·PR을 새로 만들거나, 개별 카드 완료를 누적 PR 머지/배포 승인으로 해석하지 않는다.
- 브랜치 명명은 기존 feat/<Jira> 규칙에 맞춰 상위 알림센터 키를 사용한 `feat/DL-16140`. Office·Lab은 별도 저장소에서 각각 같은 이름 사용. 이후 알림센터 웹 QA도 처음 발생할 때 제품 저장소의 누적 QA 브랜치/PR을 준비하고 같은 방식으로 쌓는다. 지금 웹은 수정 사항이 없으므로 빈 브랜치/PR은 만들지 않음. 일반적인 다른 기능/프로젝트 전체의 QA 규칙을 변경한 것은 아니다.
- 앞으로 승인된 QA 수정은 해당 누적 브랜치에 커밋·푸시하고 PR의 포함 Jira/검증 내역을 갱신한다. 사용자가 QA 브랜치를 올리라고 명시하기 전에는 자동 머지·배포/CodePush하지 않는다. 이번 사용자는 다음에 **PR 미머지 상태의 작업 브랜치로 앱 CodePush**할 예정이며, 현재는 준비만 하고 대기하라고 명시했다. 배포 환경·대상 바이너리·정확한 SHA는 실제 배포 지시 때 확인한다.
- 현재 Office: `/Users/parkjongsun/Repository/dentlink-app`, `feat/DL-16140` → origin/feat/DL-16140, HEAD5239f3be, QA 누적 PR354 → release/v2.2.5. https://github.com/Innvoaid/dentlink-app/pull/354
- 현재 Lab: `/Users/parkjongsun/Repository/dentlink-lab-app`, `feat/DL-16140` → origin/feat/DL-16140, HEAD85e56f5, QA 누적 PR50 → release/v1.0.6. https://github.com/Innvoaid/dentlink-lab-app/pull/50
- 기존 `feat/DL-17470`을 로컬에서 이름 변경하고 새 원격으로 동일 커밋을 푸시했다. 새/구 원격 diff0 및 새 PR head/base/non-draft 확인 후 기존 Office PR353·Lab PR49를 대체 링크/이유와 함께 close(merge 아님), 구 원격 feat/DL-17470 삭제. 기존 리뷰 이력은 닫은 PR에 남고 새 PR References로 연결. 원래 알림센터 feature/DL-17059/17060은 보존. PR353/49가 현재라는 이전 기록은 이 단락으로 대체한다.
- 포함 QA: DL-17470 상단 배경색 전환·새로고침 표시 보완. Jira 상태/본문은 건별로 유지하고 결과 댓글45109의 링크를 누적 PR354/50으로 갱신. 본체/백로그 상위 카드 변경 없음.
- 이번 변경은 Git/PR 운영 정리뿐이며 제품 소스/커밋·검증 결과는 직전과 동일. 재빌드·기기 전수 테스트·리뷰 폴링 없음. 배포하지 않았고 기존 STG Office iOSv347/Androidv346, Labv65 및 웹은 유지.
- 다음: 새 QA 요청은 누적 PR에 추가하거나, 사용자 배포 요청 시 아직 머지하지 않은 해당 QA 브랜치의 확정 SHA로 지정 환경 CodePush. 현재 대기.

## 2026-11-17 DL-17470 알림 화면 전환 QA 보완 — PR까지 완료·미배포

- 사용자 승인: 새 Jira 카드를 사용해 지적한 Safe Area/노치 배경색 지연과 점검된 새로고침 표시를 수정·검증·커밋푸시·PR까지. 제목/본문 정리 허용, 배포 금지.
- Jira DL-17470 `[QA][치과·기공소앱] 알림 화면 전환 배경색·새로고침 표시 보완`으로 제목/본문 정리. 진행 중 → Ready for Deploy(개발완료), 결과 댓글45109. 부모 DL-16140/담당자/SP 유지. 이번은 QA 수정 카드이며 실제 사용자 재확인 완료·운영 완료로 Done 처리하지 않음.
- 브랜치: 두 기존 checkout 재사용, 각 배포된 릴리즈에서 `feat/DL-17470` 생성. Office origin/release/v2.2.5(0a131041), Lab origin/release/v1.0.6(dfb3051). 최신 main에는 다른 변경이 있으므로 이번 STG QA 범위로 가져오지 않음. 이전 feature/DL-17059·17060 보존.
- Office `/Users/parkjongsun/Repository/dentlink-app` 5239f3be push, PR353 → release/v2.2.5. Lab `/Users/parkjongsun/Repository/dentlink-lab-app` 85e56f5 push, PR49 → release/v1.0.6. 두 PR non-draft/open·실제 base/head 확인, 제품 checkout clean. Office는 GitHub connector, Lab은 connector404로 기존 gh 인증 사용.
- 수정: 각 3파일(NotificationSafeAreaBackground 신규, NotificationCenterScreen, RootNavigator). RootStack layout에서 실제 중첩 탭까지 포함한 root state를 읽고 알림 진입·설정·복귀 시 layout effect로 기존 안전 영역 색상을 선반영한다. 다른 화면의 전역 색상 기준/기존 onStateChange는 유지. Native 코어·FCM·API 계약·웹 변경 없음. API 자동 갱신과 별도로 수동 isRefreshing을 추적하며 소속 변경/해제 뒤 오래된 완료가 새 표시를 끄지 않도록 request ID 사용. 진행 중 동일 조회는 재시작하지 않는다.
- 검증: 양앱 Development Debug + iOS26.5 iPhone17Pro / Android16 API36에서 홈→알림함→설정→알림함→홈·수동 새로고침 성공. Office Android 및 Lab Android 시스템 뒤로가기, Lab iOS 가장자리 스와이프 취소/완료 성공. Office iOS 전환 녹화/스크린샷 및 두 앱 store의 색상 선반영 순서 확인. Lab 실행 중 자동 재조회4건 동안 목록 spinner false, 수동 refresh true→false 직접 관찰; Office도 수동 true→false 확인. 설정 저장/실제 FCM·새 전체 QA는 하지 않음.
- 기존 집중 테스트 Office26/Lab24=50개 통과. 변경파일 lint 오류0(기존 Root console 경고3개씩). 전체 tsc는 기존 오류로 통과하지 않는다. 원본 HEAD의 변경 전 소스를 compiler host에서 읽은 baseline과 현재 진단을 비교해 동일함 확인(Office8/Lab7 diagnostics, compiler API 전역 진단 포함). 기존 Icon/Tooltip/MessageText/OrderAddProduct 또는 order types 범위이며 이번 변경 오류 없음. 테스트 파일을 새로 만들거나 수정하지 않음.
- runtime 참고: Android crash buffer에는 기존/이번 부팅의 시스템 Bluetooth 프로세스 기록만 보였고 Dentlink 앱 크래시는 발견하지 않음. 실제 실기기·모든 전환의 무결함을 뜻하지 않는다. 사용한 기기·Metro는 작업 전 종료 상태로 정리. 영상/스크린샷/실행로그는 /tmp/dl17470-* 로컬 검증 자료(개인정보 업로드 없음).
- 배포: 이번 수정 머지·CodePush·웹배포 없음. 기존 STG Office iOSv347/Androidv346, Labv65와 웹은 그대로. 웹은 점검 결과 수정 필요 없어 PR 없음.
- 다음: PR353/49 리뷰·머지 및 배포는 사용자 지시 후. 배포 전에는 사용자의 기존 STG 화면에서 이번 수정이 보이지 않는다. 불필요한 새 리뷰 폴링/전수 QA 없이 대기.

## 2026-11-17 알림센터 공통 UI 연결부 한정 점검 — 수정 전

- 사용자 요청: Safe Area/노치 배경 전환 지연을 계기로 기존 UI 방식과 어긋난 연결부를 웹·Office·Lab에서 점검. 이번은 조사만이며 제품 코드·PR·Jira·배포는 변경하지 않았다.
- 우선 수정 대상: 양앱 App.tsx의 navigator 바깥 top SafeAreaView 색상을 RootNavigator.onStateChange에서 바꾸므로 native 화면 전환과 별도 타이밍이다. Office 기존 하단 탭은 tabPress에서 선반영한다. 사용자 관찰 증상과 맞는 코드 구조이며, 기존 전역 구조 자체는 알림센터 이전부터 존재하지만 새 알림 화면과의 전환 연결 검증이 부족했다. 해당 전환부터 기존 UX에 맞춰 보완하고 전역/네이티브를 광범위하게 바꾸지 않는 방향을 추천한다. 이번 턴 기기 재현은 하지 않았다.
- 추가 보완 후보: 양앱 NotificationCenterScreen의 inbox refreshing이 isRefetching 전체(다음 페이지 제외)에 연결되어 있다(Office443/Lab409). 따라서 focus/read 등 자동 재조회도 수동 pull-to-refresh 표시를 켤 수 있다. 기존 Home/LinkTalk는 수동 새로고침용 local isRefreshing을 사용한다. 자동 갱신은 유지하고 수동 표시 상태만 분리하는 것을 추천. 시각적 발생 정도는 런타임 미확인이며 실제 발견 크래시로 취급하지 않는다.
- 나머지 확인 범위: 공통 토스트 경로/위치, 웹 병원선택 공통모달·중첩 Escape/포커스, 앱 공통 bottom sheet/뒤로가기, 소속 전환 중 중복입력·blur 취소, 설정 저장 중 화면 유지. 확인한 범위에서 추가로 명확한 기존 UI 이탈/결함은 발견하지 않았다. 디자인에 근거한 스크롤 높이 차이는 임의 통일 대상이 아니다.
- 기존 집중 테스트: Office NotificationCenterScreen 26개, Lab useNotificationLabSwitch 24개, Web Clinic NotificationCenter 12개 = 62개 통과. 화면 전환 애니메이션/네이티브 시각적 품질을 증명하는 테스트는 아니다. 제품 Git은 기존 SHA 유지·clean.
- 다음: 사용자 구현 요청 시 두 앱의 전환/새로고침 표시를 좁게 보완하고 해당 동작만 시뮬·에뮬 확인. 현재 스테이징은 이전 배포 그대로다. 전체 재검수/폴링/재배포 없음.

## 2026-11-17 사용자 Jira 본체·백로그 분리 확인 및 QA 대기

- 실제 Jira 읽기 확인: DL-16140 `[치과/기공소] 알림센터`는 진행 중(PM 담당), 하위 Frankie 소유 FE 카드는 전부 완료. 전체 QA/운영 완료 선언과 구분한다.
- DL-17469 `알림센터 백로그`는 Frankie 담당·해야 할 일. 사용자 이동을 실제 확인한 하위 6건은 Home3(DL-17062/17065/17068), OS 배지 개선2(DL-17418/17419), E2E(DL-17426)이며 모두 해야 할 일. 과거 이 카드들이 DL-16140 하위라는 기록은 이 현재 구조로 대체한다.
- DL-17202 앱 크레딧·청구서 작업도 직전 Done 정리 완료. Development·Staging 배포 상태는 직전 체크포인트 유지.
- 이번 요청은 확인·기록만: Jira/Notion/코드/PR/배포 변경 없음. 사용자 QA 결과 전달 전까지 추가 조사·자동 리뷰 조회·폴링·백로그 구현 없이 대기한다. 재개 시 전달된 QA만 해당 제품/영향 범위로 대응하며, 기존 개발 카드를 다시 미완료로 묶지 않고 필요하면 별도 QA 카드로 관리한다.

## 2026-11-17 Staging 배포·지라 정리 브레이크포인트

- 사용자 상태 정리(2026-11-17): 알림센터 FE 개발 카드 중 Ready for Deploy에 있던 카드들을 사용자가 직접 Done으로 전환했다고 알림. 이 카드들은 FE 구현 업무를 추적하므로 개발 완료 후 닫고, 이후 발견되는 QA 이슈는 별도 QA 카드로 관리한다. 사용자 확인 기록이며 이번 턴 Jira 재조회/변경은 하지 않음. Done은 전체 QA·운영 배포 완료를 의미하지 않는다. 본체 외 미착수 후속은 그대로 별도 To Do이며 실제 QA 발견 전 빈 QA 카드를 만들지 않는다.
- 추가 정리(2026-11-17): DL-17202 치과앱 크레딧·청구서 목록은 이 세션 구현·검증 및 PR346 병합/STG 배포에 포함된 작업. 사용자 지시에 따라 본문 범위·구 Draft 링크를 정리하고 댓글45107 후 Done(완료) 전환. SP/담당자/부모 유지. 실제 푸시 통합 QA/운영배포, 메뉴·PDF·결제·상세 View 확장은 별도이며 이 카드의 FE 미완으로 두지 않음.
- 사용자 확인: 웹 Staging은 사용자가 직접 배포 완료. 에이전트는 웹 재배포/PR병합/운영 배포를 하지 않음.
- 앱 Staging CodePush 완료: Office 2.2.5 iOS **v347**, Android **v346** / Lab 1.0.6 iOS·Android **v65**. 네 건 모두 게시 성공 후 history 한 번으로 enabled·mandatory·rollout100·target 확인. source는 앞선 Development와 동일(Office8748a66d / Lab9455c27), 각 merged release와 tree diff 없음. 양앱 버전 검증 통과 및 main 대비 네이티브/패키지/패치 diff 없음. 직렬 빌드, Slack 쓰기 없음.
- 현재 효과: 새 설정 API·displayAuthorities·서버 순서·새 설정 디자인·OS 안내, 치과 WebView 상세 정본에 맞춘 알림 랜딩까지 릴리즈 병합 및 DEV/STG 반영. 확정 알림센터 본체의 알려진 독립 FE 미완 없음. 기존 검증을 재사용했으며 이번은 배포/활성화 확인으로 실기기 OTA 수신·실제 FCM·최종 QA 완료를 뜻하지 않음. 구 Office2.2.4/Lab1.0.5에는 이번 OTA 미적용.
- Jira: DL17415/17416/17417의 후속 표시·디자인 대기 문구를 현재 범위에 맞춰 정리하고 **Ready for Deploy(개발완료)** 전환. DL17436은 **Office 앱 릴리즈 주문 상세(WebView) 기준 알림 랜딩 정합성**으로 제목/본문 수정·개발완료 전환. 현재 자체 상세를 기다리는 카드가 아님. SP/담당자/부모 불변.
- 지라 결과 댓글: DL17058#45100(웹 사용자배포),17059#45101(Office),17060#45102(Lab),17415#45103,17416#45104,17417#45105,17436#45106. 기존 개발완료 본체 카드 상태 유지. 상위·BE·디자인·QA 타인 카드 변경 없음. 최종 QA/운영완료로 임의 전환하지 않음.
- 그대로 남는 본체 외/별도 후속: Home3(DL17062 웹 시스템 메시지,DL17065 Office 홈 필터·최초안내,DL17068 Lab 서포트 최근 메시지), OS배지 개선2(DL17418/17419), E2E(DL17426). 이메일/SES는 DL17183·FE17187의 별도 범위이며 이번 배포에서 변경하지 않음. 미정 디자인/정책 및 별도 착수 승인 뒤 진행.
- 문서: 개인 정본·주문 상세 후속 기록·Claude 메모리 동기화. 공유 정책/이벤트 명세 변경은 없어 Notion 내용을 임의 변경하지 않음. 중복 배포 문서를 새로 만들지 않고 현재 체크포인트에 통합.
- 다음: 사용자가 스테이징 웹·실기기 QA 후 문제를 알려주면 영향 범위만 대응. 치과 Office/User 설정 저장·재진입 및 알림→주문 상세/복귀, 기공소 설정·OS 안내가 이번 주요 확인 대상. 실제 푸시·OS권한 실기기 제한은 기존 QA 기록에서 챙김. 운영 배포는 별도 승인; 추가 폴링/코드변경 없이 대기.

## 2026-11-17 릴리즈 병합 확인·양앱 Development CodePush 완료

- 사용자 최종 대기 지시(2026-11-17): Development 배포 상태 유지. 웹 Staging은 사용자가 직접 배포하고, 치과·기공소앱 Staging CodePush는 사용자가 다음에 명시적으로 요청할 때 진행한다. 지금은 추가 배포·코드작업·리뷰 폴링 없이 대기한다.
- 사용자 요청: 각 PR 릴리즈 병합 후 양앱 Development만 CodePush. 웹 DEV는 사용자가 추가 배포했다고 알려줌(사용자 확인 기록); 웹 스테이징 PR과 양앱 Staging은 대기. 이번 턴 웹 배포/PR변경/병합/Slack 쓰기 없음.
- 실제 GitHub 확인: Web PR4862→release/v1.94.0 병합 cac11aa9, Office PR346→release/v2.2.5 병합 0a131041, Lab PR42→release/v1.0.6 병합 dfb3051c. 양앱 fetch 후 feature HEAD와 해당 병합 release의 tree diff 없음.
- Office source 8748a66d / target binary 2.2.5: Development iOS v148, Android v148 게시·활성화 완료.
- Lab source 9455c27 / target binary 1.0.6: Development iOS v47, Android v46 게시·활성화 완료.
- 4건 모두 mandatory=true, disabled=false, rollout=100을 배포 후 history 한 번으로 확인. Revopush release-react를 제품/OS별 직렬 실행하여 공통 임시 번들 경합 방지. 기존 릴리즈 스크립트와 같은 옵션 사용, Slack 발송 없음.
- 호환성: 양앱 package/Android/Xcode 버전 검증 통과. 최신 origin/main 대비 ios/android/package.json/patches 변경 없음. 이전 Office2.2.4/Lab1.0.5에는 이번 OTA가 적용되지 않음. 기존 Office 영상 isv.mp4 크기 경고는 기존 배포 옵션 --force로 완료됐으며 기능 실패 아님.
- 이번은 번들 생성·게시·활성화 검증. 앞선 설정 디자인/권한/내비게이션 테스트 근거 재사용; 실기기 OTA 수신·FCM·전체 QA를 이번에 했다고 주장하지 않음. 제품 코드 추가 수정 없음, 양앱 작업트리 clean.
- 다음: 사용자가 해당 버전 Development 앱에서 치과 Office/User 설정 탭·설정 변경, 알림→주문 WebView 상세→뒤로가기, 기공소 설정/OS 안내 배너를 확인. 새 문제/리뷰 발생 시 필요한 범위 대응. 스테이징·운영은 별도 승인까지 대기, 자동 폴링 없음.

## 2026-11-17 치과앱 주문 상세 WebView 롤백 통합 완료

- 사용자 추가 지시: release/v2.2.5의 주문 상세 롤백부터 반영하고 기록된 알림센터 본체 미완 개발만 확인. 검증된 롤백 자체의 전수검사/긴 기기검증은 반복하지 않음. 네이티브 상세에 대응하려고 추가한 보완은 WebView 기준으로 정리.
- Office release/v2.2.5 `dd587043`(#352)을 feature/DL-17059에 통합, 충돌6곳 해결. 네이티브 orderDetail 디렉터리·전용 타임라인 유틸/OfficeTimelineDto를 제거하고 queries/service/types는 릴리즈 정본 채택. SVG index 재생성으로 알림 에셋 유지. OrderDetailScreen 및 관련 기존 테스트는 릴리즈와 동일.
- 알림에서 병원 활성화를 끝낸 뒤에는 WebView 상세가 같은 활성화를 중복 호출하지 않도록 준비된 경로만 내부 employerId 전달을 생략. 실제 URL과 BE/시트 값은 그대로. 준비하지 않은 링크 파싱은 employerId 유지. 읽음/소속검증/인박스복귀/실패보호 공통 로직 유지.
- 관련 WebView 상세·내비게이션·딥링크 3suite82tests 통과, 변경 lint 오류0, 전체 타입은 기존6개 진단 유지. 이 검증을 실제 기기/FCM/전체 QA로 확대하지 않음. 추가 기기 테스트는 사용자 지시로 생략.
- Office `8748a66d` 커밋·푸시, PR346→release/v2.2.5 본문 현재 WebView 기준 최신화·mergeable 확인. Web127b9b4f7/Lab9455c27 변경 없음. 배포/PR병합/CodePush 없음.
- 남은 개발 대조: 최신 API/권한·알림함/설정·소속/읽음·URL/푸시 deliveryId·OS 설정·배지 현행유지·이벤트·새 디자인 반영 완료. 현재 확정된 본체의 독립 FE 미완 개발은 발견하지 못함. 리뷰대기/병합/배포/QA는 개발누락과 구분. Home3건(DL17062/17065/17068)·이메일·배지개선은 별도. 과거 native-detail 대기 기록은 이 상태로 대체.

## 2026-11-17 최신 웹 릴리즈 통합·새 설정 디자인 반영 완료, 미배포

- **사용자 승인 범위:** 웹 최신 release/v1.94.0 통합/충돌 해결, 확인한 새 Figma를 웹·양앱 반영, 검증·커밋푸시·기존 PR 최신화·메모리. 배포/PR병합/CodePush 금지. 밀링은 릴리즈 정본, 알림센터 기능 유지.
- **최종 코드:** Web `127b9b4f7`(병합 `b9ab8ae4c`, 디자인 `5e6177e4f`, 기존 번역키 보완 `127b9b4f7`), Office `b2bb0946`, Lab `9455c27`. 각 기존 feature/DL-17058·17059·17060과 PR4862→release/v1.94.0 / PR346→release/v2.2.5 / PR42→release/v1.0.6 유지. PR 설명은 현재 범위·검증·미배포 중심으로 정리.
- **웹 통합:** release/v1.94.0 `4248a9e469`(master e03a72700/1.93.0 포함)을 실제 fetch·merge. 밀링 Production/Operation/관련 타입은 릴리즈 정본 그대로, 공통 상세 헤더는 정본 레이아웃에 알림 진입만 유지. data-contracts의 과거 MfgParameterInputDto 중복 정의를 제거하고 릴리즈 union 정의 및 알림 설정 DTO 유지. 해당 밀링 전용 경로의 릴리즈 대비 diff 없음. 밀링 자체 재개발/별도 QA 소유는 아님.
- **새 디자인:** 치과 웹·앱 Office/User 탭(기본 Office), User 안내, 병원명 PC 숨김/모바일·앱 표시, 범위 선택 위치·회색 설명·Assigned Orders, User Credit/Payment 문구. 기공소는 기존 단일 설정 목록 유지. 양앱 OS 안내 배너를 26px 아이콘·한 본문·기존 CTA로 압축. Lab 한/영 로컬 리소스만 갱신, 번역 Sheet 작업 없음.
- **계약 유지:** 탭은 표시만 분리. categories/channels의 서버 배열 순서 유지(디자인 예시의 Payment/Office Credit 순서나 PM 예시를 하드코딩하지 않음). channels[0] 상위·platforms/displayAuthorities·전체 PUT·다른 범위 값 보존·상위 전체 ON/OFF·즉시 표시/저장 차단/실패복구/확인GET·OS복귀 동작 불변. Assigned Orders 설명으로 기존 서버 선택값을 초기화하지 않음.
- **Figma 근거:** web637:28890(User),637:29261(Office), app626:28455/626:28483, OS안내642:28528/606:39212. 댓글2010620506/2010622582/2010624441과 제목 유지 후속2010625389 반영. 구 node167:24944는 현시점 찾을 수 없어 실제 새 프레임으로 대조.
- **검증:** 웹 관련41tests, Clinic/Lab/Admin 타입 및 정상 커밋/푸시 훅 통과(config49/hooks89/Admin guard9, lint 오류0·기존경고). 임시 외부 Chromium 하네스로 Office/User 분리·정확한 변경 대상·PC/모바일 병원명·Lab 탭 없음 확인. 제품 Storybook/임시페이지 추가 없음. 실데이터 E2E는 기존 사용자 지시로 SKIPPED.
- **앱 검증:** Office 설정/화면 2suite66tests, Lab 설정18tests·변경 lint 통과. iOS/Android를 제품별 같은 소스로 순서대로 실행, Office 실제 DEV GET 화면에서 양탭·병원명·범위 표시 확인. Lab 양OS 실제 설정 진입, OS OFF 새 배너 및 기존 Push 차단 표시 확인. Android Lab OS권한은 테스트 후 원래 허용으로 복구. 실제 설정 PUT/FCM/OTA/전체 기능 QA는 이번에 하지 않음. 전체 앱 타입은 기존 Office6/Lab5만 남음; 잘못된 Jest 인자로 실행된 전체 suite의 기존 native mock 실패는 별도이며 전체검사 통과라고 주장하지 않음.
- **실행 정리:** 이번 검증용 Metro8081/8082·headless Android·iOS simulator·임시 하네스 서버 종료. 사용자 직접 preview 요청 아님. Windows/사용자 브라우저 변경 없음.
- **배포/다음:** 이번 작업은 PR에만 반영, DEV/실기기 배포는 이전 상태 그대로. 확인한 새 디자인 대기 항목은 해소. 현재 요청 범위의 추가 FE 미완 없음. 이후 사용자 승인 시 배포/QA, 실제 새 리뷰가 오면 최소 범위 대응. 별도 홈·이메일·OS배지 개선 및 실제 발송/실기기 검증은 별개. Swagger 상위OFF 설명 정합성은 기존 문서 확인사항이며 신규 구현/API 대기로 확대하지 않음. 자동 리뷰 폴링/강제 리뷰 요청 없음.


## 2026-11-17 Figma 새 설정 디자인·멘션 3건 확인(조사만)

- 본체 구현을 막는 BE/기획 대기는 현재 없음. channels/platforms/displayAuthorities 연결과 기존 PR 리뷰는 완료. Swagger 상위 OFF 설명 정합성은 기존 확정 전체ON/OFF 동작을 막는 신규 API 대기가 아님. 본체외 홈/이메일/배지 후속은 구분.
- Figma QLIzKYWzFFlptCYzN36Iq4 최신댓글20개와 해당 프레임/이미지·현재 코드 대조. 새 멘션 정확히3건: 2010620506(11/17 09:41 KST,642:28528) 치과앱 스크롤 이슈에 따른 OS알림배너 압축, 2010622582(09:44,637:29429) PC는 병원명 숨김/모바일 표시, 2010624441(09:47,부모2006939011,node606:39212) 기공소 배너 동일 확인.
- 배너는 기존 굵은 제목+설명 별도 줄에서 한 본문과 CTA로 변경, 아이콘26px. 치과 영문 Notifications are turned off. 삭제 제안은 후속 디자이너 답변2010625389에서 유지로 정리됨. 기공소 새 본문은 ‘알림이 꺼져있어요. 중요한 알림을 놓치지 마세요.’, CTA알림켜기. 기존 OS권한 동작 변경 요청으로 확대하지 않음.
- 기다리던 치과 설정 Office/User탭 디자인 실제 확인(웹167:24944,앱642:28528). 현재는 user/employee항목 연속 목록으로 탭 UI 미반영. PC/모바일 병원명 차이, 범위 위치, User탭 모든권한 노출 설명 확인. 기본범위 Assigned Orders 설명은 저장된 서버값을 덮으라는 의미로 적용하지 않으며 현재 계약 기준 유지.
- 추가 PM댓글2010663738(10:43,node97:29217): 화면별 순서불일치 지적. LinkTalk → Order(Design Confirm/Order Updates/Shipping/Feedback) → Office Credit → Payment 순서 제시. 실제 일부프레임은 Payment가먼저라 디자인/서버순서 대조시 챙길 것. FE임의 재정렬·BE신규요구 확정 없음.
- 결론: 더 기다리는 상태가 아니라 새 디자인 반영 범위가 확인된 상태. 이번은 확인 요청만이므로 제품코드·Figma·PR·배포 변경 없음. 웹 최신master(1.93.0) 통합은 앞선 별도 준비잔여.


## 2026-11-17 재개 동기화·PR 리뷰 일회 확인

- 사용자 범위: 동기화 후 웹·양앱 새 리뷰를 한 번만 조회하고 머지 전 남은 것 보고. 코드수정·머지·배포·폴링 없음.
- 개인 정본 및 세 feature pull --ff-only 완료. 모두 clean/추적원격0:0, head는 Web f6e1a86dc / Office f71ad0b0 / Lab 2f4c4f0 그대로.
- 세 PR 모두 정식/open/충돌 없음. 웹·치과앱 연결 도구, 기공소앱은 연결 도구404로 로컬 gh 인증을 사용하여 확인. 새 리뷰 없음, 미해결 스레드 Web0/Office0/Lab0. Web/Office CodeRabbit status success; Lab status rollup success이나 새 CodeRabbit 실행 증거로 해석하지 않음.
- 양앱 main 및 각 release 모두 포함. Web release/v1.94.0도 포함하지만 origin/master가 e03a72700(1.93.0 release merge)로 갱신되어 feature에 없는 커밋14개 존재. 다음 코드 작업은 웹 최신master 통합 및 영향범위 검증이며 이번에는 병합하지 않음. 밀링 기능 자체는 다른 소유자 범위.
- 기존 별도 잔여: 알림설정 새 디자인 대조·반영, 승인/병합 및 배포/QA. 최근 수정 미배포 상태 유지. 이번 새 리뷰 처리 작업은 없음.


## 2026-11-16 최종 마감·사용자 재개 대기

현재 구현분의 머지 전 FE 준비(기준브랜치통합/리뷰검토·수정·근거답변/resolve/검증/커밋푸시/기존PR본문정리)를 마쳤다. Webf6e1a86dc·Officef71ad0b0·Lab2f4c4f0 세 작업트리 clean, 원격추적대비0/0 확인. PR4862→release/v1.94.0, PR346→release/v2.2.5, PR42→release/v1.0.6 유지. 마지막 확인 기준 세PR미해결thread0(Web별도밀링은범위사유로닫은것이며코드해결주장아님). 최근 치과 리뷰영향10suite190tests통과, 실제기기전체QA/모든봇최종head승인으로확대하지않음.

사용자는 위범위가 준비되면 정리·브리핑후대기하도록 요청했다. 추가리뷰조회/자동폴링/코드수정/병합/배포/CodePush를 종료하고 새요청이 있을때만 재개한다. 최근 API·리뷰보완은 PR에만 있고 기존DEV배포는 그대로다. 다음 재개시 미배포분/새리뷰·기준브랜치변경 여부를 필요범위로 확인하며, 새설정디자인대조는 기존별도잔여로 유지한다. 사용자승인에따라머지·배포·QA를진행하고 자동진행하지않는다. 본체밖이메일/홈후속은별도.


## 2026-11-16 웹 별도 밀링 리뷰 범위 사유 답변·Resolve

사용자가 남아 있던 웹 PR4862의 별도 밀링 스레드도 이유를 남기고 Resolve하도록 명시 요청했다. PRRT_kwDOJnA7-8627lWn(원댓글4559061326)에 알림센터가 아닌 별도 밀링 작업/관련PR4866 범위이며 계약·실응답 확인사항은 기록을 유지한다는 댓글4585309703을 작성하고 Resolve=true를 확인했다. 코드수정·실제동작검증으로 결함이 해소된 것이라는 표현은 하지 않았다. 변경 전 웹 미해결은 이1건뿐이었으므로 처리 후 웹도 미해결0. 기존 치과/기공소 마지막 확인도0이나 두앱을 추가조회하지는 않았다. 제품코드/병합/배포/추가폴링없음. 이전의 ‘밀링1건 미해결유지’는 이사용자최종요청으로대체된다.


## 최신: 치과앱 리뷰 대응·제한된 회귀 재검토 마감 — 2026-11-16 20:43 KST

- **최종 사용자 범위:** Draft 해제 이후 리뷰 대응 코드를 기존 기능에 문제가 없도록 안전하게 정리. 이미 올린 대응분도 실제 사용 흐름으로 재검토하되 새 기능/정책/무한 개선·폴링은 제외. 타당한 리뷰는 최소수정, 미적용은 근거답변 후 resolve. 사용자 최종 마감 지시에 따라 다음15분조회 예약 취소, 상시자동화 없음.
- **Office 완료:** `f71ad0b0977be1497024fdcc9ed96d1373486606` 커밋·푸시/clean·원격일치. PR346→release/v2.2.5 유지·본문최신화. 마지막20:42조회에서 미해결reviewthread0, 새의견추가없음. 봇의최신head전체재검토완료나인간승인으로확대하지않음.
- **수정:** URL 후보/실제 주문상태 처리의 병원ID 일치, 초기/일반 중복링크 소속구분·쿼리생략재전달, 사용자변경후이전pendingURL반영차단, 저장소읽기실패의큐보존(Error/non-Error), OS복귀ref의커밋이후갱신. 기존OS OFF선택→설정안내정책은유지했고반대제안은근거답변후Bot철회. 신규native/새UX/새정책/주문상세본체변경없음. 공통asyncStorage.get은non-Error도errorHandler로전달하는1줄만수정.
- **누락과 재검토:** 중간매처수정에서후단의단독후보재해석을같이맞추지못한불일치가있었음. 실제구handler에서주문ID가병원ID로store에쓰이는실패를재현하고전체후보를공유하도록수정. 저장소예외도실제래퍼를통과시켜검증. 이기록은‘모든수정이처음부터완전했다’는설명이아님.
- **최종 검증:** Draft전환후현재까지리뷰영향경로(링크/소속전환·유지/계정변경/읽음큐/설정캐시·권한/OS안내/인박스)를묶어10suite190tests통과. 정상교차소속6종과읽음실패→재시도성공회귀추가. 화면테스트fixture2곳에이미확정된displayAuthorities가빠져있어5건실패하던것을데이터만최신계약으로정정;기대동작/제품UI는변경하지않음. 관련lint오류0(실소스기존경고),diff검사통과. 전체타입은기존범위밖6진단;최종코드전체타입통과라하지않음. 실제기기/FCM/APNs/전체QA는이번에반복하지않았으며이단위·통합hook검증을실기기증거로표현하지않음.
- **다른제품/배포:** 이번15분사이클은Office만. Webf6e1a86dc/PR4862→release/v1.94.0, Lab2f4c4f0/PR42→release/v1.0.6 유지(새조회/수정없음). 기존Web밀링1스레드는명시별도소유. 세PR병합·개발배포·CodePush없음. 최근준비코드는PR에만있고기존DEV배포그대로.
- **다음:** 현재달린치과리뷰는수정/근거답변및resolve완료로이번회차종료. 새설정디자인대조는기존별도잔여이며이번리뷰작업과합치지않음. 사용자의새요청/실제새리뷰가있을때해당범위만재개. 자동추적없이대기.


## 최신: 현재 달린 리뷰 처리 완료·추가 폴링 중단 — 2026-11-16 밤

- 사용자 최종 지시: CodeRabbit 리뷰가 없으면 굳이 기다리지 않고 넘어간다. 새로 달린 리뷰는 처리하되 봇 응답 부재를 PR 준비의 미완료 사유로 잡지 않는다. 예약 중이던 다음 10분 조회를 실제 취소했고 자동화/상시 모니터링은 만들지 않았다. Lab 연결 여부 질문도 더 이상 진행 차단 조건으로 삼지 않는다.
- **Web f6e1a86dc / PR4862→release/v1.94.0:** 최신 head 리뷰 완료 근거 확인. displayAuthorities 누락 시 숨기는 동작 지적은 실제 Swagger/권한 가드·PUT 값 보존·기존 테스트 근거로 답변하고 resolve. 알림센터 미해결 리뷰0. 기존 밀링 FILE START 미해결1건은 사용자 지정 별도 소유이므로 임의 수정·resolve하지 않았다.
- **Office d6856f3e / PR346→release/v2.2.5:** 초기 링크의 경로만 비교해 다른 병원 credit 링크까지 무시하던 문제를 cfc5fc66/d6856f3e에서 수정·푸시. 같은 병원 및 SDK가 쿼리를 생략한 중복 재전달 방지는 유지. 기존 코드에서 회귀 실패 재현 후 최종 관련2suite44tests/lint 통과. PR본문/리뷰 답변 갱신, 현재 미해결thread0. 최신 full review는 마지막20:02조회에서 진행 중이었고 최종head 검토완료로 표현하지 않는다. 새 리뷰가 실제 달렸을 때 대응한다.
- **Lab 2f4c4f0 / PR42→release/v1.0.6:** 기존 리뷰 처리 상태 유지. review/full review 요청에 봇 응답/실행 근거가 없어 새 리뷰 없음으로 기록한다. 봇 검토 완료/연동 해제라고 추정하지 않는다. 사용자 지시로 추가 확인·대기 없이 넘어간다.
- 최신master/main·각release는 이번 재개 시 이미 포함됨을 확인했다. 세 PR은 정식 상태/기존 target 유지, 제품변경은 Office 위 보완뿐. 네이티브변경·전체기기QA반복·PR병합·개발배포·CodePush 없음. 기존 DEV 배포는 그대로다.
- 현재 달린 알림센터 리뷰 대응은 완료. 리뷰 준비와 실제 승인/병합/배포는 구분한다. 기존 새설정디자인 대조·후속범위는 이번 리뷰 작업에 포함하지 않았고 완료로 확장하지 않는다. 재개 시 새로운 실제 리뷰나 사용자 요청만 필요한 범위로 처리한다.


## 최신: Swagger 권한 노출 후속 완료·미배포 — 2026-11-16 저녁

- **완료:** Web `f6e1a86dc` / Office `39b8629b` / Lab `2f4c4f0` 커밋·푸시, 각 작업 트리 clean·원격 동일. 기존 정식 PR4862→release/v1.94.0, PR346→release/v2.2.5, PR42→release/v1.0.6 유지·본문 최신화. Jira17415/16/17 본문을 실제 계약명으로 정리했으며 상태 해야 할 일·SP 불변(새 디자인 대조·반영 별도).
- **계약:** 최신 DEV Swagger의 실제 키는 category `displayAuthorities`이며 기존 협의명 configurableAuthorities가 아님. OWNER/PAYMENT_MANAGER/EDITOR/MEMBER와 현재 소속 프로필 권한을 대조해 노출/변경을 제한한다. 누락·빈 권한목록은 미노출, 손상메타는 응답실패. 숨긴 카테고리는 전체 PUT에 기존 값 보존, readonly 메타는 저장값에서 제외하고 낙관 표시에는 유지한다. 첫채널 상위·전체ON/OFF·OS안내·확인GET 등 기존흐름 불변.
- **검증:** Web 관련57 + 정상훅 config49/hooks89·Clinic/Lab/Admin타입·lint 통과. Office 관련61·lint, 실제DEV GET OWNER8항목/mapper일치 및 다른권한fixture 확인. Lab 관련50(타입보완후영향23 재통과)·lint. 앱 전체타입은 기존Office6/Lab5만 남음. 순수노출/저장가드 변경으로 전체화면·기기검증 반복 안 함. 실제모든권한계정·FCM·실기기QA로 확대하지 않음.
- **현재 영향:** 변경은 feature/기존PR에만 있고 배포·CodePush·PR병합 없음. 이전 DEV 배포 유지. 신규네이티브/라이브러리/불필요한테스트파일 추가 없음.
- **다음 재개:** 사용자는 새 자료 제공을 알렸으나 이번은 Swagger 우선범위. 새설정디자인 대조/반영은 별도. 내일 요청 시 새 CodeRabbit/개발자리뷰 대응; Office cold-start 다른병원credit링크 중복판정 추가의견1건도 포함. 새리뷰·Swagger자동조회/재요청/폴링 없이 오늘마감·대기. Swagger 하위값보존 문구와 사용자 전체ON/OFF 합의 차이는 기존확인사항으로 유지.


2026-11-16 사용자 최종 변경: 앱 코드 변경마다 시뮬/에뮬 검증을 필수로 반복하지 않는다. 최초 기능 개발·사용자 요청·크래시/랜딩/권한/네이티브 등 구체 위험이 있을 때 필요한 범위만 실행한다. 저위험 리뷰/타입/문구 정리는 관련 테스트·정적검사 중심이고 미변경 동작의 기존 근거를 재사용한다. 단순 SHA/PR base 변경만으로 기기 재검증하지 않는다. 기존 공통 지침의 일괄 필수 문구를 정본에서 교체했고 제품코드/배포 변경은 없다. 이번 준비는 마감, 추가 리뷰·BE 후속 대기.

## 최신: 릴리즈 추가분 통합·리뷰 보완 완료, 추가 리뷰/BE 대기 — 2026-11-16

- **완료:** Web `fed97af3f`(release/v1.94.0의 f0e180fe0 포함), Office `ef29e3e6`(main851c7889·release/v2.2.5 b1121e72 포함), Lab `916610e`(main/release/v1.0.6 a6e18282 포함) 커밋·푸시. 기존 정식 PR4862/346/42 대상 유지·본문 최신화. 사용자 추가 웹/Office 마케팅 수신 동의 통합, 기공소 최신 기준 포함. 릴리즈 PR 병합·배포·CodePush 없음.
- **리뷰 보완:** Office 새 inline6건 수정·답변·resolve. 실패 푸시 읽음 큐 보존, 읽음 후 settings 재조회 제외, 소속 전환 중 직원 조회 보존, 지연 주문조회 탐색 가드, 소속별 금융 랜딩 중복 구분, 크레딧 날짜 시간대 일치. Lab은 공통2건(읽음 실패 큐·설정 재조회)만 맞췄다. 주문상세 본체/기존 상세 테스트·밀링은 별개 소유로 유지.
- **검증:** 웹 알림59+정상훅(type/lint/config49/hooks75), Clinic PC/모바일 실제 프로필·알림 설정 공존 확인. Office 영향 기존60+외부35, Lab14 tests. Office2.2.5/Lab1.0.6 양OS 최종JS에서 관련 화면·랜딩·재시도 검증, LogBox0. 기존 타입오류 Office6/Lab5는 그대로이며 전체타입통과로 표현하지 않는다. 실제 FCM/APNs·OTA·전체 QA는 별도.
- **현재 리뷰 상태:** Web은 수동1회 요청 후 Review triggered, 결과 재조회하지 않음. Office 기존6건 해결 후 수동1회 요청은 Incremental review skipped(봇: 이미 검토한 커밋은 재검토하지 않으며 review 명령은 자동 리뷰 일시중지 때 적용); 최신 head의 별도 새 리뷰 완료로 단정하지 않음. Lab은 요청1회 후 봇응답 미확인. 요청/진행과 완료 구분, 무한 폴링 없음. Web 기존 밀링FILE 미해결1건은 범위 밖 유지.
- **다음:** 사용자는 추가 CodeRabbit 결과와 BE 후속이 남음을 알고 이번 준비를 마감하도록 했다. 재개 시 현재 head/리뷰를 한 번 확인해 유효한 새 지적만 처리하고, 사용자 전달 BE 명세·새 설정 디자인을 해당 범위에 반영한다. 현재 알려진 이유만으로 양앱 대규모 재수정/전수검수를 반복하지 않는다. configurableAuthorities는 사용자가 현 범위에서 제외했고 새명세 안내 후 대응. 본체외 Home·이메일·OS배지 개선은 별개. 자동 조회·병합·배포 없이 대기.

**2026-11-16 18:29 KST CodeRabbit 상태 확인(읽기 전용):** 사용자 질문은 진행 여부·확인 위치이며 새 리뷰 실행/설정 변경 승인이 아님. Web4862 최신558a36df0의 commit status는 success이나 description은 **Review paused**, 봇대표댓글6759115058도 최신커밋미검토로표시. 오늘11:14완료된수동증분review는a67e1e2대상이라최신검토로합치지않는다. Office346은대표댓글6759052807의 ‘Currently processing new changes’와851c7889~987dbdd3범위로최신head검토중확인(댓글18:17:42갱신); 완료submission은0. Lab42 최신dbcd1ad는CodeRabbit댓글/리뷰/status/check모두없어진행근거없음; combinedpending은statuses0이라실행중증거아님. GitHub목록초록체크는검토완료보장이아니며CodeRabbit댓글과status description을확인. **정식PR준비완료와봇리뷰완료를구분.** 웹은리뷰재요청,Lab은연동/실행여부확인이후속후보이나이번엔변경/댓글/폴링없이상태만보고했다.

**2026-11-16 웹·양앱 정식 PR 준비 완료(미배포):** 사용자 승인으로 [웹4862](https://github.com/Innvoaid/dentlink-client/pull/4862) → `release/v1.94.0`, [Office346](https://github.com/Innvoaid/dentlink-app/pull/346) → `release/v2.2.5`, [Lab42](https://github.com/Innvoaid/dentlink-lab-app/pull/42) → `release/v1.0.6` 모두 Draft 해제·DRAFT라벨/[WIP]제거·본문최신화했다. 새 기준 변경도 승인에 따라 반영: Web `558a36df0`(release3852aca7f통합), Office `987dbdd3`(main851c7889변경없음), Lab `dbcd1ad9`(새main/release a6e18282통합). 세 제품 clean·원격일치·PR충돌없음. Lab의 생성타입 충돌은 기검증 새설정DTO와 main밀링isRemake계약을 각각 보존해 해결했고, 양OS실제설정GET/렌더를 짧게 확인했다. Web관련59tests 및 정상훅의3서비스타입/lint/tests, Lab76tests/lint/기존TS5유지. 전체검수는반복하지않음. **정식리뷰준비와리뷰승인/병합/배포는별개이며이번병합·배포·CodePush없음.** 웹기존밀링FILE리뷰1건은범위밖으로강제resolve하지않음. 추가리뷰/기준코드변경이생기면해당영향만검토;자동폴링없음. 상세는 11/16 재개기록 마지막 「정식 리뷰 PR 전환·후속 기준 브랜치 동기화」.

**2026-11-16 양앱 최신 main 통합·릴리즈 PR 준비 완료(미배포):** Office `feature/DL-17059@987dbdd3`에 main851c7889, Lab `feature/DL-17060@27032b4`에 main691c012를 병합·충돌 해결·커밋푸시했다. 양앱 clean·원격0/0. 기존 [PR346](https://github.com/Innvoaid/dentlink-app/pull/346)은 `release/v2.2.5`, [PR42](https://github.com/Innvoaid/dentlink-lab-app/pull/42)는 `release/v1.0.6` 대상으로 변경했고 Draft/DRAFT/[WIP] 유지·본문 최신화했다. 양앱 iOS/Android 신규 빌드, 실제 DEV 인박스/읽음/상세/뒤로/설정 원복과 관련 OS 안내를 검증했다. Office는 기존 `dentlink://order/{employerId}/{orderId}` 그대로 native 상세 연결(시트/BE URL 변경 불필요), Lab은 WebView 유지. Office의 교차소속 진입 시 이전 상세 조회로403/로그아웃 및 정상 인박스 재마운트 오판을 재현해 **알림 연결부만** 보완했다. 상세 화면·기존 상세 테스트는 main 그대로이고 최소 타입 충돌만 해결했다. 관련 테스트 Office159+외부회귀21/Lab76 통과, 전체tsc 기존6/5 및 주문상세 native mock 제약은 별도 기록. main의 네이티브 패치는 수용했으나 main 대비 새 native/package 차이 없음. **배포·CodePush·PR 병합 없음**. 기존DEV2.2.4/v147 및Lab1.0.5/v46·v45 불변. 새설정디자인·명세후속과 이후배포/실기기QA는 분리하며 추가자동작업없이대기. [상세 검증·다음 시작점](dentlink-unified-notification-center-resume-2026-11-16.md#양앱-최신-main-통합릴리즈-pr-준비--2026-11-16).

**2026-11-16 사용자 후속 결정 — configurableAuthorities 제외:** BE가 실수로 누락했다고 사용자에게 전달했고, 사용자는 이 키를 우선 현재 작업 범위에서 제외하라고 했다. 현 Web/Office/Lab 코드는 해당 키를 사용하지 않으므로 코드 추가 수정은 없다. 기존 권한 제한은 유지하며 기능 완료·배포의 필수 대기 조건으로 분류하지 않는다. 사용자가 수정된 명세를 알려주면 그때 후속 반영한다. 자동 Swagger 조회·BE 재질문 없음. 새 디자인 후속 및 별도 상하위 설명 정합성 확인은 그대로이고 배포 금지도 유지한다. Jira17415/16/17의 작업 정의와 기존 PR 설명에서 현재 미완료 사유처럼 보이는 부분만 정리한다.

**2026-11-16 새 알림 설정 API 연결 완료·미배포:** 사용자 승인으로 Web Clinic/Lab `3878e774f`, Office 앱 `91b8531b`, Lab 앱 `cfa1022`에 새 channels 계약을 연결했다. 원본 첫 채널 상위·platforms 노출·값만 전체PUT·같은category 전체ON/OFF·타영역 보존·즉시표시/실패복구/확인GET·OS안내/이벤트를 대응했다. 기존 PR4862/346/42 유지, 배포 없음. 웹 실제양서비스와 양앱 양OS의 실제 GET/PUT·원복 확인, Android양앱 OS권한거부/복귀 확인, 새 앱크래시 없음. 관련tests43/73/22통과; 앱전체tsc는기존6/5진단. `configurableAuthorities`는 명세/실응답에 없어 기존권한 유지하며 제공시연결; 새디자인 후속. Lab현계약은 user빈목록·scope없음으로UI임의추가없음. Swagger의하위값보존설명과사용자확정전체ON/OFF는문구정합성확인만남김. Jira17415/16/17은완료기능댓글+남은디자인/권한정보때문에해야할일. 이번일반작업스타일(권장안/이유/필요한선택협의,승인된실행반복질문안함)을공통지침·Claude메모리에반영. [상세와검증한계](dentlink-unified-notification-center-resume-2026-11-16.md#새-알림-설정-api-연결--2026-11-16).

**2026-11-16 16:00 KST Jira 후속 3건 최신화 완료:** 사용자 승인으로 DL-17415(Web Clinic/Lab)·DL-17416(Office 앱)·DL-17417(Lab 앱)의 제목/본문만 새 알림 설정 계약 반영 범위로 수정했다. 모두 해야 할 일 유지, 스토리포인트 필드 전송 없음, 재조회에서 전체 customFields·담당자·상위 카드 동일 확인. Swagger 먼저 기존 UI의 GET/PUT·channels 상하위·platforms/configurableAuthorities 연결, 새 디자인 뒤 영역/문구/배치 반영 순서를 명시했다. Office 개인/병원 영역과 Lab 개인 영역 없음·수신 범위 계약 확인을 구분했다. 새 계약은 아직 미구현이며 사용자 Swagger 안내까지 대기. 이번 제품 코드·PR·배포 변경 없음.

**2026-11-16 15:49 KST Swagger 안내 대기 최종 확인:** 새 계약 연결·검증 후에는 user/employee 모두 서버 항목·순서대로 기존 카드 UI에 표시하고 저장할 수 있다. 노출은 platforms/configurableAuthorities, 문구는 기존 FE 매핑을 사용하며 옛 toggleChannel 기반 숨김 조건은 새 계약에 맞게 교체한다. 이는 현재 코드가 이미 새 계약을 지원한다는 뜻이 아니며, API 배포만으로 자동 완료되지 않는다. 새 디자인은 개인/병원 구역 제목·설명·배치 마무리이며 기능 연결의 공동 선행조건이 아니다. 사용자가 Swagger 완료를 알려주기로 했으므로 추가 구현·배포·외부 자동조회 없이 대기한다. 기존 미배포 보완·PR 유지, 이번 마감은 메모리만.

**2026-11-16 15:35 KST 최종 마감·대기 항목 정정:** 사용자가 현재 FE 추가 작업 유무를 확인한 뒤 기록하고 대기하도록 요청했다. **현재 확인된 범위에서 배포 외에 바로 추가할 알림센터 본체 FE 구현은 없다.** 구현을 위해 기다릴 자료는 (1) 알림 설정의 개인/병원 영역·문구·배치 디자인, (2) channels 중심 GET/PUT 및 platforms/configurableAuthorities·기공소 수신 범위가 담긴 최종 Swagger/응답이다. **둘을 모두 기다려야 착수하는 것은 아니다. Swagger가 먼저 나오면 기존 UI로 조회·저장·노출 연결부터 가능**하며 새 디자인은 화면 구성을 마무리하는 단계다. 기존 user/employee 설정 표시 기반은 이미 있다. BE의 개인 알림 발송·읽음·집계는 서버 처리이며 연결 후 검증사항이지 별도의 FE 신규 개발 대기 항목으로 늘리지 않는다. 조회필터 분리는 완료, CP/담당자 등 별도 업무는 범위 밖으로 유지한다. 최근 웹·양앱 보완은 커밋푸시·기존 PR 유지·미배포 상태. 사용자 새 디자인/Swagger 안내 또는 별도 배포 요청 전 추가 구현·배포·자동 조회/폴링 없이 대기한다.

**2026-11-16 15:20 KST 지정 Slack 4개 동기화(조사만):** 부모4개+답글53개를 마지막까지 읽고 첨부3개·현재 Web8374225c1/Officee8ee7018/Lab27a521f 코드와 대조했다. 11/10·11/13 시작 스레드의 오늘 답글까지 포함하며 모든 내용을 오늘 새 요구로 합치지 않는다. **User Credit 제외였던 옛 방향은 포함 방향으로 변경**, 개인/병원 설정 영역 분리와 웹·앱 순서 통일이 새 UI 후속이다. 기존 user.CREDITS 표시/매핑은 있지만 새 섹션 UI 완료는 아니다. 개인알림은 인박스 미읽음에 포함·다른소속 카운트에서 제외라는 정책을 PM이 오늘 재확인했고 FE는 두 서버 집계를 별도로 사용한다. 조회필터/알림범위 분리는 이미구현되어있으며 치과 MEMBER와 Lab MEMBER의 권한은 다르다. **Lab의 관리자 등 알림범위 선택이 실제 추가된다면** 웹 host 권한 연결·앱 범위 UI가 현재없어 BE데이터변경만으로끝나지않는다. 기공소담당자/책임자목록기능은Kyle등별도작업이며이브랜치에서완료단정/임의수정하지않는다. PM은Notion정본정리를예고했고StudioQA용PRD의옛문구는정책으로복원하지않는다. 새로운 계약/권한노출정보는 사용자Swagger안내대기를유지한다. 제품코드·배포·외부문서 변경없음. [스레드별 근거·구현 차이](dentlink-unified-notification-center-resume-2026-11-16.md#지정-slack-4개-동기화).

**2026-11-16 15:12 KST 설정 구조 역제안 공유·Swagger 대기(미구현):** 사용자가 DL-16140 댓글45070에 새 구조를 공유했다고 알렸고 `configurableAuthorities` 권한별 노출 정보도 추가될 예정이라고 설명했다. 이번 요청은 메모리 정리만이다. **사용자가 새 Swagger를 알려주기 전 구현·배포·명세 자동 조회를 하지 않는다.** 이 합의는 아래의 기존 구조 기준 `toggleChannel 유지` 권고보다 최신이며, BE 최종 명세/구현 확정이나 FE 구현 완료로 취급하지 않는다.

- 제안: 카테고리 `enabled`/`toggleChannel`을 제거하고 모든 채널 제어값을 `channels[].channel/enabled`로 통합한다. 원본 배열 첫 번째가 상위 토글, 이후가 하위 체크이며 플랫폼 필터 후 자식을 상위로 승격하지 않는다. 최소1채널·단독PUSH는 첫채널로 식별·상위가 노출되는 플랫폼에 하위도 정합되도록 구성하는 계약을 제안했다. 예시 키는 기존 enum `NOTIFICATION`(NOTI 아님).
- `platforms`는 채널별 웹/앱 노출 정보. `configurableAuthorities: [ADMIN, MEMBER]`는 사용자 설명상 권한별 노출 정보이며 비활성화만 한다는 뜻으로 바꾸지 않는다. 적용 위치(카테고리/채널), 생략/빈 배열 의미, 실제 권한값 대응은 새 Swagger에서 확인한다. 현 권한/서버 인가를 우회하지 않는다.
- GET 전체 원본을 유지하며 화면만 필터. 기존 `employee`/`user` 및 `orderScope` 구분 유지. PUT 전체 저장에서 숨겨진 항목을 누락하지 않고 `category`, `channels[].channel/enabled`만 보낸다(읽기전용 domain/platforms/권한노출메타 제외). 상위 ON/OFF는 같은 카테고리의 숨겨진 하위까지 전체 적용하고 다른 카테고리/범위는 보존한다. 배열순서가 상위 의미를 정하므로 BE의 순서 계약이 필요하다.
- 치과·기공소 웹/양앱 코드에서 기존 전체 PUT·원본 보존·상하위 연동 경로를 대조했다. 새 API가 반드시 필요한 제안은 아니며 타입/매핑/노출/저장 검증을 함께 바꿔야 한다. 현재 category.enabled 필수 검사·기존 toggleChannel 소비가 있어 서버 응답만 교체하면 호환되지 않는다. 실제 Swagger/실응답과 반영 순서를 맞춘 뒤 승인 범위대로 구현·최종 검증한다.
- **현재 FE:** 새 구조 구현은 Swagger 안내 대기. 기존 Web8374225c1·Officee8ee7018·Lab27a521f는 clean/추적원격0:0 확인·기존 PR 유지·최근 보완 미배포. 별도 배포 요청 전 개발서버/CodePush 유지. 본체외 디자인/Home·배지·E2E·치과 자체주문상세 후속은 기존 기록 유지. 이번 제품/PR/Jira/Notion 변경 없음.
- 공유 근거(사용자 전달, 이번 원문 재조회 없음): https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45070 . 상세: [11/16 재개 기록](dentlink-unified-notification-center-resume-2026-11-16.md#설정-새-구조-역제안과-swagger-대기).

**2026-11-16 toggleChannel 실제 사용 조사·새 platforms 명세 발견:** 사용자 요청은 조사만이며 제품 코드/PR/배포/기기 실행은 변경하지 않았다. Web8374225c1·Officee8ee7018·Lab27a521f에서 실제 호출 경로를 확인했다.

- `toggleChannel`은 GET의 읽기 전용 상위 토글 채널 식별자다. 실제 값은 `enabled`, 하위 체크는 `channels[].channel/enabled`이며 PUT에서는 메타데이터를 제외한다. 부모 ON/OFF의 하위 전체 cascade도 이 키에 의존하지 않는다.
- 양앱은 상위 `PUSH`의 OS 권한 미확인/차단·안내·복귀 흐름과 분석 이벤트에 사용한다. 하위 PUSH는 자체 channel로 판단하므로 `channels: []` 단독 Push 토글의 의미를 대신할 수 없다. 키가 없으면 크래시하도록 되어 있지는 않지만 상위 Push 권한 처리가 누락되고 분석은 Notification으로 기본 처리된다.
- 웹은 Clinic/Lab 공통으로 `toggleChannel === PUSH` 카테고리 전체 숨김과 상위 변경 분석에 사용한다. 전체 행 숨김은 플랫폼을 채널로 추론한 임시 처리이며, PUSH 상위+MAIL 하위 응답이면 MAIL까지 숨긴다. Admin의 해당 설정 실제 사용 경로는 발견하지 못했다.
- **현재 DEV Swagger `https://dev-api.dentlink.io/v3/api-docs`의 CategorySettingDto에 `platforms: (WEB | APP)[]` readOnly가 존재한다.** toggleChannel도 그대로 공존한다. 웹·양앱 generated DTO 및 설정 코드는 아직 platforms 미반영이다. DL-17114 댓글44994의 플랫폼 구분 요청에 새 댓글 답변은 없지만 명세에는 반영된 상태다. 실제 인증 GET에서 값이 채워지는지는 이번 조사에서 새로 검증하지 않았으며 required/생략 의미도 추정하지 않는다.
- **새 후속:** 기존 API의 실제 platforms 응답/누락 의미를 확인하고, 사용자 구현 승인 시 웹·앱 노출을 platforms로 분리한다. toggleChannel은 OS Push 권한·상위 채널 분석을 위해 유지한다. 새 API 요구나 지금 구현 승인으로 확대하지 않는다. 아래 ‘배포 전 FE 완료’는 이 새 명세 발견 전 체크포인트다. BE44978/사용자44994 근거: https://innovaid.atlassian.net/browse/DL-17114 . 현재 저장소 세 곳 모두 clean, 배포 상태 불변.

**2026-11-16 사용자 마감·배포 요청 대기:** 현재 확인·승인된 알림센터 본체 범위에서 웹·양앱이 배포 전에 독립적으로 처리할 FE 보완은 완료했다. Web `8374225c1`, Office `e8ee7018`, Lab `27a521f` 모두 커밋푸시·원격 일치0/0·clean을 다시 확인했다. 기존 PR·검증 기록 유지. 최근 보완은 미배포이며 현재 개발서버/CodePush는 그대로다. 남은 것은 사용자의 별도 배포 요청 후 전달·QA, 기존 BE 확인 및 별도 디자인/후속 범위다. 전체 기능 무결함·실기기 QA 완료라는 의미는 아니다. 사용자가 다시 요청하기 전 배포·추가 개발·자동 조회/감시 없이 대기한다.

**2026-11-16 양앱 소속 ID 누락 보완 완료·미배포:** 사용자 승인으로 웹 리뷰에서 발견한 같은 경계를 양앱에 반영했다. employeeId 우선, 생략 때만 employerId가 일치하는 유일한 기존 전환 가능 소속으로 연결하며 모순·중복·미소속은 제외한다. Office `e8ee7018` / Lab `27a521f` 커밋·푸시·원격 일치·clean, 기존 PR346/42 유지 및 설명 최신화. 관련 Jest Office26/Lab27, Lab 소스 경계13조건, 최종 양OS 실제 화면에서 fixture로 표시·대상 ID 전달·전환 실패 복구 확인. 새 앱 crash/LogBox 없음. 실제 누락 응답 관측이나 실소속 서버 전환 성공 검증으로 확대하지 않는다. 네이티브·권한·전환 API 변경 없음. **웹/양앱 추가 배포·CodePush 없음.** 자체 테스트 기기·Metro 종료, 개인/Claude/Codex 기록 정리. 다음은 승인된 배포 후 QA이며 기존 BE/디자인 별도 대기는 유지한다. [상세](dentlink-unified-notification-center-resume-2026-11-16.md#후속-승인-양앱-소속-id-누락-보완).

**2026-11-16 웹 리뷰 후속 완료·미배포:** PR4862 자동리뷰 중지를 확인해 일회성 검토를 요청했고, 새 알림센터 지적4건을 검증·수정했다. 저장 후 늦은 조회의 값 덮어쓰기, 저장 후 포커스, 비활성 주문 범위 메뉴, employeeId 생략 소속 매칭을 보완하여 Web `8374225c1` 커밋·푸시·리뷰 답변/resolve·PR본문 최신화 완료. 관련49테스트·실제컴포넌트 Chromium11조건·3서비스 type/정상push훅 통과. 기존 밀링 FILE1건은 범위 밖으로 유지. **이번 보완은 미배포**이며 WebDEV7c8eef28c/앱DEV는 그대로다. 앱의 선택 employeeId 누락 경계는 읽기전용 확인 후 후속 기록만 남겼다. [근거·한계·남은일](dentlink-unified-notification-center-resume-2026-11-16.md#후속-웹-coderabbit-리뷰-확인).

**2026-11-16 재개 현황:** 코드3제품은11/13마감과같고원격일치·clean. Web DEV7c8eef28c 양배포success확인, a67e1e215 구조정리만미배포. 앱DEV Officev147/v147·Labv46/v45는최신feature와일치. Jira본인22건(10ToDo/11개발완료/1완료)·BE답변대기변동없음. PM11/17STGQA·11/23v1.94.0예정. Office자체주문상세는release/v2.2.5에있지만main/알림feature미포함으로DL17436유지. PR본문3건은후속승인으로최신화·재조회완료(head/base/Draft유지). 현개발본으로기능QA를이어가며추가배포는하지않았다. [근거·남은일](dentlink-unified-notification-center-resume-2026-11-16.md). 이번제품개발/배포/기기조작없음.

**2026-11-13 최종 마감·대기:** 전체 작업지침의 필요한 변경을 자동 확인·반영하는 원칙을 기록했다(매번 무조건 전체 조회 아님). **다음 재개 시 배포 상태와 남은 일을 먼저 브리핑**한다. Web `a67e1e215` 푸시/기존 PR 반영 완료·미배포, 이번 정리의 앱 변경 없음. 번역시트 후속은 없고, Office 자체 주문 상세 후속 DL-17436은 1.93.0 이후 치과앱만 대상이다. 기존 BE/디자인·QA 대기는 당시 답변과 실제 상태로 대조한다. 추가 구현·배포·감시 없이 대기.

**웹 문구·스타일 구성 정리 완료 — 2026-11-13, 미배포:** `useNotificationMessages`로 명칭을 명확히 하고 별도 styles.ts 2개를 제거해 컴포넌트 하단 스타일로 정리했다. 의미 있는 기존 UI 단위 5개로 나눴으며 화면/문구/API/권한/동작은 유지했다. Web `feature/DL-17058@a67e1e215` 커밋·푸시 및 원격 일치·clean, 기존 PR4862 head 반영·base/Draft 유지. 기존 테스트9개·3제품 타입 검사·정상 Git hooks·Clinic/Lab 최종 브라우저 fixture 검증 통과. **개발 배포·앱 변경 없음.** 번역값은 그대로다. **11/11 최신 지침에 따라 번역 시트·사용처 메타데이터는 동기화하지 않으며 관련 후속 작업도 없다.** 앞서 다음 시트 동기화가 필요하다고 안내·기록한 것은 옛 절차를 적용한 오류여서 정정했다. [범위·검증·남은 운영 기록](dentlink-unified-notification-center-web-convention-2026-11-13.md).

**치과앱 주문 상세 전환 후속 기록 — 2026-11-13:** 사용자 안내로 1.93.0에서 치과앱 자체 주문 상세가 추가될 예정임을 인지했다. 1.94.0 알림센터 준비 시 **1.93.0 배포 후** 실제 스크린/라우팅과 appLandingUrl·푸시 deeplink를 대조한다. URL 유지+앱 내부 연결로 가능한지 우선 확인하며 주소 변경이 필요할 때만 PM 시트·BE 저장값을 함께 공유한다. **기공소앱은 대상 아님.** [DL-17436](https://innovaid.atlassian.net/browse/DL-17436)을 본인 하위 To Do로 생성·재조회했고 현재 앱 코드/시트/배포는 바꾸지 않았다. [재개 순서 및 범위](dentlink-unified-notification-center-office-native-detail-followup.md). 기존 완료 랜딩을 미완료로 되돌리지 않고 후속 호환 작업으로 구분한다.

**미착수 Jira 대기 사유 정리 — 2026-11-13 18:08 KST:** 사용자가 DL-17065의 디자인 대기와 다른 미착수 작업도 대기 사유·재개 조건을 명확히 기록하도록 요청했다. 본인 하위 미착수 **9건의 본문만 수정하고 재조회 검증**했다. DL-17065(Office 홈 필터·최초 안내)와 DL-17068(Lab 홈 서포트 최근 메시지)은 디자인·세부 범위 확인 후 착수한다. DL-17062는 홈 메시지 제외 대상/서버 목록·집계 대조, DL-17415~17417은 설정 노출·개인 설정 계약, DL-17418~17419는 향후 배지 개선 정책·BE 계약, DL-17426은 별도 E2E 착수·데이터 준비 대기로 구분했다. 모두 **해야 할 일** 유지, 제목·담당자·부모 유지·SP 수정 없음. 디자인 없는 신규 화면을 임의 구현하지 않되, 모든 미착수 작업을 디자인 대기로 오분류하지 않는다. DL-17065의 PRD 확정 기준(웹·앱 독립 저장/재로그인 유지/MEMBER 고정/앱 최초1회)은 미정으로 되돌리지 않는다. 기존 조회 필터의 로컬 저장 전환은 완료된 별도 작업이다. [상세 및 근거](dentlink-unified-notification-center-settings-response-2026-11-13.md#미착수-후속-작업의-디자인-대기와-jira-정리). 제품 코드·PR·배포·사용자 로컬 화면 변경 없이 기록 후 대기한다.

**조회 필터 저장 방식 유지 확인 — 2026-11-13 마감 후:** 사용자가 웹 URL 쿼리와 앱 AsyncStorage의 유지 범위 차이를 이해하고 현재 방식을 유지하기로 했다. 치과 웹 주문/환자 목록은 각각 `myOrderOnly`/`myPatientOnly` 쿼리로 관리하여 쿼리 없는 메뉴 재진입 시 기본값이다. 치과앱 주문목록·링크톡은 기존 서버 preference 연동을 제거하고 앱 내부 저장만 사용하며, 환자목록은 이전부터 내부 저장이었다. 앱 재실행에는 유지되지만 로그아웃 등 기존 명시적 초기화에서 지워진다. 이는 AsyncStorage 자체의 자동 삭제가 아니다. 기존 Slack 공유 링크와 코드 근거·Jira 대조는 [당일 상세 기록](dentlink-unified-notification-center-settings-response-2026-11-13.md#조회-필터-저장-방식과-기존-jira-확인)에 보관한다. 본인 하위21건을 live 조회했으며 이 저장소 전환만을 미완료로 둔 카드는 없다. **DL-17065는 홈 필터·최초 안내의 별도 신규 작업**이므로 완료 처리하지 않는다. 이번 요청은 메모리만이며 Jira/제품 코드/배포 변경 없음.

**추가 실API 확인 — 2026-11-13 마감 후 사용자 요청:** 로컬 양웹·Office대표iOS·Lab대표Android에서 실제 DEV 설정1개변경/원복을 직접 관찰했다. PUT은모두200/code0001/data:null이며 변경/원복중 **첫GET이구값→약200ms뒤두번째GET이변경값**을 네구현에서확인했다. 첫GET이반영값이면1회로종료, focus중복이아닌제한된저장확인이어서추가수정없이유지한다. 정상검사전체설정원복·관측기제거·Office양기기/외부Metro/Reactotron복구완료,제품코드/배포불변. Office최초계측오류(400거절·증거제외/초기사전hash부재)는[세부실API기록](dentlink-unified-notification-center-settings-response-2026-11-13.md#마감-후-요청--실제-dev-api의-putget-직접-확인)에별도구분했다. 추가작업/폴링없이실기기결과대기.

**최종 마감 — 2026-11-13 16:59 이후, 사용자 로컬 확인 후 개발 전달 완료:** [최신 수정·검증·배포·마감 정본](dentlink-unified-notification-center-settings-response-2026-11-13.md#최종-개발-전달마감).

- **웹:** DEV PR4891→develop `7c8eef28c`(검증source542b0c4e8과 tree동일), Clinic43389706697·Lab43389706714의 정확SHA 배포 시작을16:59:23KST 1회 확인했다. 완료/서버반영은 추적하지 않는다.
- **앱:** Office Development iOS·Android **v147**(2.2.4/sourcea6ee48c7), Lab iOS **v46**·Android **v45**(1.0.5/source2c638fa) 게시·활성 완료. native/asset변경0, 네번직렬·TMPDIR격리. 기존 검토PR4862/346/42는 유지했다.
- **추가 GET 질문:** PUT뒤 저장확인GET은 필요하며 정상1회, 구값일때만 기존한도재확인. 웹focus자동조회OFF, 양앱/웹 성공후현재설정중복invalidate없음을 코드대조했다. 사용자관찰두요청의 원인은응답증거없어단정하지않지만 현재코드에서추가수정필요는발견못해현행유지한다.
- **기록/대기:** 본인Jira17058/59/60 댓글45032/33/34에 결과추가·개발완료상태유지. Notion은관련정책변경없어무수정. 개인/Claude/Codex 메모리최신화, 공통설정UX지침보완완료. 사용자로컬확인은사용자확인으로기록, 이후실기기테스트는사용자가수행한다. 로컬Office양OS/외부Terminal/Reactotron유지. 더개발/배포/QA/결과폴링하지않고대기한다.

**직전 구현 이력 — 2026-11-13, 배포 승인 전 즉시 표시 수정·검증·푸시 완료:** [요청·원인·최종 코드·검증 정본](dentlink-unified-notification-center-settings-response-2026-11-13.md).

- **이번 요청:** 깜박임 제거 후에도 저장 결과를 기다려야 값이 바뀌는 답답함을 개선한다. 클릭 즉시 표시하고 성공 시 유지, 실패 시 확인값 복구·기존 안내·재시도로 맞췄다. 기존 전체 PUT·최신 GET/readback·저장 중 입력 차단은 유지하며 새 요청 큐/API는 추가하지 않았다.
- **최종 코드:** Web `feature/DL-17058@542b0c4e8`, Office `feature/DL-17059@a6ee48c7`, Lab `feature/DL-17060@2c638fa`. 세 제품 원격 동일·clean, 기존 PR4862/346/42 head 반영. **배포는 하지 않았다.** 아래 16시 배포와 앱 DEV 라벨에는 이번 수정이 없다.
- **검증:** 관련 tests24/65/16, 웹 Clinic/Lab 실제 렌더15조건, 양앱 최종 같은 코드 iOS·Android에서 지연 중 즉시 표시·성공 유지·실패 복구·중복 차단·새 crash/LogBox 없음 확인. 지연/실패는 fixture이며 실제 서버 설정 쓰기0·분석 송신0. 앱 tsc 기존 Office6/Lab5진단 유지, 신규 오류 없음.
- **마감/다음:** 공통 지침에 깜박임뿐 아니라 즉시 반응·서버 확인·실패 복구·동등 제품 점검을 기록한다. 사용자 로컬 확인용 Office 양OS/외부 실행 Terminal/Reactotron 두 연결·선택기 준비 완료, 켜둔다. 웹은 실행하지 않고 worktree/서비스 위치만 안내한다. 상세 프로세스·검증 근거는 위 정본에 기록했다. 사용자 별도 승인 전 추가 배포·자동 추적 없음.

**직전 개발배포 기준 — 2026-11-13 16:05:57 KST, 웹 추가 수정 DEV 배포 시작:** 사용자가 웹 배포와 필요한 경우에만 앱 CodePush를 승인했다. 원격 develop을 최신 master `9c4418a8f`에서 재생성하고 DEV PR **4890**으로 feature `b6cffe2f8`을 병합했다. develop **`b8ce6c6ae`**와 feature의 코드 트리가 동일하며 Clinic **43383288547**, Lab **43383288546** 자동 배포가 같은 SHA로 `in_progress`인 것을 1회 확인했다. 최종 성공/서비스 화면은 자동 추적하지 않는다. 기존 release PR4862는 base/Draft 유지, 전달 문구만 갱신했다. **앞선 웹 미배포 기록은 이 시점 이전 이력**이다.

- **앱:** live Git과 각 Development history를 1회씩 대조했다. Office `1eaa023` = iOS/Android v146, Lab `3a6624e` = iOSv45/Androidv44로 소스·packageHash·활성 상태가 같아 추가 CodePush하지 않았다. 모든 제품 작업트리 clean, 새 제품 코드 없음.
- **이번 요청 기준 남은 일:** 최종 웹 배포 결과 확인과 개발서버/실기기 QA, 별도로 예정한 실제 푸시 E2E다. 의도된 후속·BE 답변 대기·기존 코어 제보를 현재 FE 미완료로 다시 묶지 않는다. 현재 확인된 미수정 FE 결함이나 미배포 추가 코드는 없다. 조회 최적화는 진행 중 동일 API의 취소·재요청만 줄인 것이며 읽음/저장/복귀 최신화는 유지한다.

**백로그 대조·카운트 정책 대기 해소 — 2026-11-13:** 사용자 요청으로 기존 기록과 Jira를 대조했다. **개인 알림을 다른 병원 안내/카운트에 포함할지에 대한 정책 질문은 해결 완료**이며, 현재 FE는 기존 API 연결로 대응하므로 별도 구현 백로그로 남기지 않는다. 본인 DL-16140 하위 전체21건에서 이 카운트 질문만을 위한 독립 카드는 없었다. DL-17415/17416/17417은 **설정의 플랫폼 노출 계약 및 개인 설정 항목/채널 처리** 카드이며, 특히 기존 User Credits 설정 항목 제외 여부와 BE/FE 처리 주체는 이번 카운트 댓글에서 확정되지 않았다. DL-17114#44994의 플랫폼 키 질문도 현재 댓글2건 중 답변 없음. 따라서 세 카드는 해야 할 일 유지, 별도 DL-17235는 Credits MAIL/Promotion·Benefits USER 구조와 디자인 범위를 포함한 PM 소유 카드이므로 변경하지 않았다. 실제 집계·공통 읽음은 후속 실데이터 QA 대상이지 FE 추가 구현이 확정됐다는 뜻은 아니다. Jira 상태/내용·제품 코드·배포 변경 없음.

**후속 분석 — 2026-11-13, 개인 알림 카운트 정책·iOS 수정 범위:** 사용자 지시는 우선 분석이며, Slack만으로 BE/FE 담당이나 새 구현을 확정하지 않는다. [PM 15:39 댓글](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1794551958923939)은 다른 병원 전환 안내·목록 숫자에서 개인 알림을 제외하고 인박스에서는 함께 보여주도록 확정했다. 첨부 3곳은 모두 다른 병원 목록이다. live DEV Swagger Office/Lab 모두 기존부터 같은 계약(현재 inbox/count=개인+직원, 다른 소속 count=직원만)을 명시하며, 현재 웹·양앱도 해당 API 값을 분리해 사용한다. FE 별도 합산/차감이나 새 API는 지금 필요하지 않다. 실제 개인 알림 생성·집계·소속 간 읽음 공유의 서버 완료 여부는 이번 문서/코드 대조로 증명한 것이 아니며, 댓글 끝 Leo QA 기간 작업·Oli 디자인 요청도 완료/새 FE 요구로 확대하지 않는다. 디자인이 추가되면 당시 범위로 대조한다. 상세는 [11/13 정본 후속 분석](dentlink-unified-notification-center-parity-2026-11-13.md#개인-알림-카운트-정책-후속-분석).

- **사용자 수정 범위:** 이번 알림센터 변경의 문제는 수정하되, 기존 네이티브·핵심 공통 코드 문제는 우선 기록만 하고 이번 기능에 집중한다. iOS 아이콘 실행 배너의 일반 onMessage→Notifee 경로는 Office 최초 작업 전 `7f58679`, Lab `5144103`에도 존재했고 표시 함수도 동일하다. 이번 탭 중복 억제에는 비활성 수신 1초 대기가 추가됐지만 제보 원인이라는 증거는 없다. 현재는 신규 회귀로 확정하지 않고 기록만 유지하며 수정·재배포하지 않는다.

**최신 — 2026-11-13 오후, 공통 동작 보완·앱 Development 전달:** [이번 요청·제품별 수정·검증·API·푸시 조사 정본](dentlink-unified-notification-center-parity-2026-11-13.md).

- **사용자 요청:** Lab 저장 깜박임 수정에서 시작해, 설정 외 이번 알림센터 전체의 동등 흐름 누락·Amplitude 새 이벤트·전역 진입 API 중복도 확인하도록 확대됐다. 과거 작업을 오늘 요청으로 섞지 않고 이 요청 묶음의 결과를 정본에 구분했다.
- **수정/검증 완료:** Lab 저장 중 색상/위치 유지와 입력 차단, 다른 소속 미읽음 목록·헤더 점; Office 저장 중 범위 입력 차단·중복 알림 제거; Web 초기 count 지연 시0이면All 보정. 웹·양앱의 진입 시 진행 중 조회 취소/재시작 중복을 줄였고 읽음/저장/복귀 최신화·기존 TTL은 유지. Web14개 실제화면 조건·관련tests, 앱최종양OS 저장/실패복구/진입·랜딩·복귀 확인. 실제 발송/실기기QA와 구분한다.
- **최종 원격 코드:** Web `feature/DL-17058@b6cffe2f8`(추가 변경 **미배포**, 기존 DEV f9d5fde66 그대로), Office `feature/DL-17059@1eaa023`, Lab `feature/DL-17060@3a6624e`. 기존 PR4862→release/v1.94.0/346·42→main, Draft/DRAFT/[WIP] 유지 및 본문 최종화.
- **앱 전달:** Office Development iOS/Android **v146**(2.2.4), Lab iOS **v45**/Android **v44**(1.0.5) 게시·활성. native 변경0·직전 assetHash 동일. 실제 기기 적용·최종QA는 별도. 본인 Jira17058/17059/17060 댓글45027/45028/45029로 결과 기록, 개발완료 상태 유지.
- **Amplitude:** DL17425·Notion 최신 본문/댓글/이벤트13/property7 대조, 새 이벤트 요청·기존 누락 없음. UI 비대상 제품의 차이는 정상. 실제 서버 수집 확인을 했다는 뜻은 아니다.
- **새 iOS 제보는 별도 확인:** 사용자는 Office `2.2.4.145`를 **앱 아이콘으로 실행**한 뒤 OS 배너를 봤다고 확인했다. v145에 기존 ‘푸시 탭 후 재표시 방지’가 포함됐지만 아이콘 실행은 그 방어 범위 밖이다. onMessage가 오면 표시하는 JS 분기는 재현했고, 실제 중복 수신인지 처음 도착한 지연 알림인지는 미확정. 푸시 코드/네이티브는 이번에 바꾸지 않았으며 v146이 이 제보를 해결한다고 하지 않는다. Android 별도 심사와도 구분한다.
- **정리/다음:** 개인·Claude·Codex 기록, 동일 동작 비교/최종 확인 지침 반영. 최신 비표시 브라우저 우선 지침도 수용했고 메인 회신/재감시는 하지 않는다. 자체 테스트 실행만 종료, 사용자 창 보존. 다음 요청에서 웹 미배포·앱 DEV 라벨과 iOS 제보부터 대조한다. 자동 배포/폴링/추가 구현 없이 대기한다.

**직전 사용자 QA 대기 이력 — 2026-11-13:** 사용자가 웹 DEV·앱 실기기를 직접 확인한 뒤 문제를 전달하기로 했다. 이후 위 제보와 수정으로 재개했다. 이전 Jira17058/17059/17060/17425 댓글45023/45024/45025/45026은 당시 전달 이력이다.

**직전 QA 기준 이력 — 2026-11-13 후속 변경 개발 재배포:** [재배포·QA 기준 정본](dentlink-unified-notification-center-redeploy-2026-11-13.md).

- 사용자의 명시적 진행 승인 후 앞서 검증·푸시한 디자인/문구·설정 저장 UX·DL-17425 이벤트를 개발환경에 전달했다. 새 개발·전체 재검토·추가 테스트는 하지 않았다.
- **웹:** 원격 develop 삭제→최신 master9c4418a8f 재생성→feature2484bd91a의 DEV PR4888 병합. develop f9d5fde66에서 Clinic/Lab 자동 배포43372654130/43372653965의 시작을 14:32:11KST에 확인했다. 최종 성공/실제 서비스 반영은 사용자 확인이며 자동 추적하지 않는다.
- **앱:** Office Development iOS/Android **v145**(2.2.4, 0b19ce6), Lab iOS **v44**/Android **v43**(1.0.5, c31f311) 게시·활성. native 변경 없음, 직전 배포와 assetHash 동일(packageHash는 새 값). 실제 단말 적용·QA는 별도다.
- 원 검토 PR4862→release/v1.94.0·346/42→main의 Draft 유지. 본문에 최신 전달 상태 기록. DL-17425는 개발완료(Ready for Deploy)이며 개발 배포를 운영 완료/QA 완료로 바꾸지 않는다.
- 현재 미배포 후속 변경은 없다. 아래 ‘미배포’ 기록은 이 재배포 전 이력이다. 다음은 사용자의 웹 개발서버/실기기 QA: 설정 깜박임·위치 유지, 소속 선택, 알림 랜딩/복귀, OS 안내, Amplitude 실제 수신. 기존 BE 확인·실푸시 체크리스트는 정본에 유지하며 반복 문의/폴링하지 않는다.
- 추가 배포·기기 수신 추적 없이 대기. ‘재배포하는 게 어때’만으로 실행 승인으로 확대하지 않고 이번 ‘아무튼진행해줘’ 이후 실행한 경계를 기록한다.

**직전 구현 완료 이력 — 2026-11-13 DL-17425·Figma 문구, 당시 미배포:** [분석 이벤트·문구 변경 및 검증 정본](dentlink-unified-notification-center-analytics-2026-11-13.md).

- 사용자 추가 요청 Figma606:39212와 DL-17425를 반영했다. Clinic/Lab 웹·Office/Lab 앱의 알림 클릭/조회/설정 등 이벤트를 기존 Amplitude에 연결하고, 설정 변경은 저장 확인 성공 후 한 번만 기록한다. 재조회 중복·동일값·실패/중복 저장은 제외한다.
- 사용자는 Amplitude 문서를 기획/디자인 참고로 보고 API와 모든 표현을 맞출 필요가 없다고 확인했다. All/Unread 문자열, ON/OFF용 enabled, 현재 항목·상위 토글 매핑을 의도에 맞춰 보완했다. UI나 BE 계약은 변경하지 않았다. 구현을 막는 추가 질문은 없다.
- Lab 앱 배너 `알림이 꺼져 있어요.` / `중요한 주문 알림을 놓치지 마세요.`, Lab 웹·앱 선택창 소제목 `안 읽은 알림` 반영. 최신 PM 댓글로 문구 미정은 해소됐으므로 이전 대기 목록에서 제외한다.
- 원격 feature: Web `2484bd91a`, Office `0b19ce6`, Lab `c31f311`. 커밋·푸시, 기존 PR4862/346/42 본문 정리·Draft/base 유지. DL-17425 **Ready for Deploy(개발완료)**. 배포/merge 없음. 현재 DEV는 아래의 Web06f519aa6·Officev144·LabiOSv43/Androidv42 그대로다.
- 최종 Clinic/Lab 브라우저·Office/Lab 양OS에서 화면과 SDK 경계 이벤트를 검증했다. 설정 성공1/실패0/동일값0·중복 차단 및 view 재조회 중복0, 푸시 진입값/OS 안내 확인. 실제 분석 전송·서버 쓰기는 fixture로 차단했다. 독립 리뷰에서 발견한 웹 분석 예외→저장 실패 토스트 경로도 수정·재검증했다. 앱 기존 tsc 진단과 Office 기존 테스트 기대값 불일치는 정본에 구분했다.
- 자체 서버·테스트 브라우저·시뮬/에뮬은 정리했다. 다음 사용자 요청까지 대기. 기존 BE44994·45009/실기기 확인 체크리스트는 별도 유지하며 지금 다시 질문/폴링하지 않는다. 이전 저장 UX 보완과 이번 코드 모두 **미배포**임을 다음 재개 시 구분한다.


**사용자 테스트 인계·대기 — 2026-11-13:** 사용자는 검증 범위와 한계를 이해했고 실기기는 직접 확인하기로 했다. 테스트 완료 항목과 이후 확인할 항목은 [11/13 보고서의 사용자 확인 체크리스트](dentlink-unified-notification-center-dev-test-2026-11-13.md#사용자-확인-체크리스트와-대기-지시)에 보관한다. **추가 수정은 미배포 상태를 유지**하며, 지금은 한계나 미확인 항목을 반복 안내하거나 추가 테스트·배포·폴링하지 않는다. 다음 사용자의 추가 작업 요청을 기다리고, 관련 검증/배포를 재개할 때 해당 체크리스트와 사용자 확인 결과를 이어 적용한다. 이번 마감은 기록 정리만이며 제품 코드·PR·배포 상태 변경은 없다.

**최종 브레이크포인트 — 2026-11-13, DEV 배포 후 디자인·저장 UX 추가 보완:** [배포·실제 DEV 검증·후속 수정 정본](dentlink-unified-notification-center-dev-test-2026-11-13.md). 오늘 마지막 사용자 지시는 **이미 배포된 것은 유지하고 추가 변경은 코드에만 반영**하는 것이다. 후속 커밋은 push/기존 PR 반영까지 완료했지만 재배포하지 않았다.

- **배포된 것:** Web develop `06f519aa6`의 Clinic/Lab 자동 배포 성공. Office Development iOS/Android `v144`(2.2.4), Lab iOS `v43`/Android `v42`(1.0.5) 게시·활성 확인. 웹은 요청대로 원격 develop을 최신 master에서 재생성한 뒤 DEV PR4885로 반영했다. 수동 dispatch 없음.
- **현재 코드:** Web `feature/DL-17058@e34325468`, Office `feature/DL-17059@3fe716a`, Lab `feature/DL-17060@cc41f03`, 모두 clean·원격 동일. PR4862→release/v1.94.0, PR346/42→main의 기존 Draft 상태/PR 유지. 이 최종 SHA는 위 배포 소스보다 뒤이며 아직 미배포다.
- **새 댓글 반영:** Slack13:23/Figma603:33659·603:33734에 따른 Lab 웹·앱 현재 소속 카드/목록 구성과 Clinic/Office의 Office Credit 표기 보완. Case Preference 삭제·Lab Feedback 삭제·Manufacturing Order Updates만 표시는 이미 DEV API-driven 화면과 일치했다. 임의 필터나 새 API는 추가하지 않았고 Lab 새 한글 문구는 PM 답변 전이라 기존 문구를 유지했다.
- **사용자 추가 제보 수정:** 웹 전체 깜박임은 모든 입력의 disabled 색상 전환으로 재현해 busy/inert 입력 차단과 외형 유지로 수정. 치과앱은 저장 중 상단 스피너 삽입/목록 이동을 재현해 최초 조회 로딩과 분리했다. 기공소앱은 Android 실제 저장에서 같은 문제가 없어 추가 변경하지 않았다. 저장 직렬화·실패 복구·권한·전체 PUT 계약은 유지했다.
- **검증/원복:** 양 웹 최종 로컬 코드+실제 DEV API, 앱 양 OS에서 변경 화면과 저장 상태를 확인했다. 치과앱 양 OS 실제 저장/전체 원복, 기공소앱 Android 실제 저장/전체 원복. Lab 다중 소속 레이아웃은 fixture 검증이며 실제 서버 전환으로 확대하지 않는다. 새 앱 LogBox/crash/ANR 없음. 최초 배포 검사 때 개별 읽음 각3건은 남고, 추가 수정 검사에서는 읽음/푸시 발송을 하지 않았다. 자체 실행/계정 lock 정리·설정 원복 완료.
- **다음 시작점:** 후속 미배포 상태를 먼저 보고한다. Lab 모달 문구 PM 확인, BE44994 플랫폼 노출·45009 실제 발송 답변, 실제 OTA/iOS 권한/실푸시·MEMBER 표본은 별도 확인. Lab DEV 모바일 QA 위젯의 투명 영역 클릭 겹침은 독립 도구 문제로 기록만 했다. 사용자 다음 지시까지 재배포·감시하지 않는다.

**DEV 재배포·실제 개발환경 검증 완료 — 2026-11-13:** 상세 근거와 한계는 [11/13 배포·검증 기록](dentlink-unified-notification-center-dev-test-2026-11-13.md)에 보관한다. 아래 이전 미배포 기록은 이 전달 이전의 이력이다.

- **웹:** 원격 develop 삭제 → 최신 master `9c4418a8f`에서 재생성 → 원 feature `9c873941f`의 DEV PR4885 병합. develop `06f519aa6`에서 Clinic/Lab 자동 배포 43361847274/43361847130 모두 성공했다. 수동 dispatch·trigger용 빈 커밋 없음. 원 검토 PR4862→release/v1.94.0은 유지했다.
- **앱:** Office `ca8a6f0` → Development iOS/Android **v144**, target **2.2.4**. Lab `f5de5f4` → Development iOS **v43**/Android **v42**, target **1.0.5**. 네 패키지 순차 게시·별도 TMPDIR·asset/hash·활성 상태 확인. 원 PR346/42→main 유지, 별도 native release/타깃 확대 없음.
- **검증:** 양 웹의 실제 DEV 화면/API, 양 앱의 최종 동일 SHA + 실제 DEV API로 설정 표시/상위·하위 저장/재조회/전체 원복, 읽음/랜딩/뒤로가기, 치과 일반·알림 소속 전환/토스트, Android OS OFF/ON 왕복을 확인했다. 알림센터의 추가 FE 결함은 재현되지 않았다. 사용한 계정은 OWNER이며 MEMBER 전체 QA가 아니다. 앱 설치본은 Debug여서 OTA 패키지 적용 확인과 구분한다.
- **분리한 문제:** Lab DEV 모바일에서 기존 QA 위젯 투명 영역이 하단 알림 클릭을 가로챈다. 도구 코드는 변경하지 않았으며 임시 브라우저 스타일로 분리 검증한 뒤 제거했다. 이 문제를 해결됐다고 하거나 알림센터 신규 미구현으로 합치지 않는다. 초기 Android System UI 경고는 최종 검사에서 재발하지 않았고 새 앱 크래시는 없었다.
- **원복·기록:** 알림 설정·활성 소속·Android 권한 원복. 제품별 개별 알림 3건씩 읽음(Office14→11/Lab12→9)은 원복 API가 없어 유지. 이번 검증용 브라우저/Metro/기기만 종료하고 사용자 창 보존. 본인 Jira17058#45022·17059#45021·17060#45020과 기존 PR 본문에 실제 결과/한계를 기록했다. Ready for Deploy 상태 유지, 운영 QA/릴리즈 완료 선언 아님.
- **남음:** BE44994 플랫폼 노출 계약·45009 실제 발송 적용 답변, 실제 기기 OTA 적용·iOS 권한 OFF/ON, 별도 예정된 실푸시 E2E. Lab 단일 소속은 원래 조건이며 필수 잔여로 삼지 않는다. 다음 주 1.93.0 반영 후 master 정본 수용은 기존 일정대로 한다.

**웹 DEV 배포 경로 재확정 — 2026-11-13:** 사용자 요청은 기존 검토 PR을 유지하고, **원격 develop 삭제 → 최신 origin/master에서 develop 재생성 → 알림센터 작업 브랜치의 DEV 반영 PR/병합 → Clinic/Lab 자동 배포**다. 공통(shared)만 선택 반영해 Lab 경로 트리거가 빠졌다고 manual workflow_dispatch로 우회하지 않는다. 이번 사용자 답변으로 삭제·재생성 권한은 명시됐으며 반복 확인하지 않는다. 기존 develop의 1.93 변경을 별도로 보존·선별 재통합하는 것은 이 요청의 대체 절차가 아니다. 삭제 전 SHA를 기록하고 실제 최종 diff·양서비스 trigger를 검증한다. 기존 release/v1.94.0 검토 PR은 병합하지 않는다.

**최우선 범위 정정 — 2026-11-13 사용자 재확정:** 알림센터는 2주 뒤 **1.94.0** 배포 예정이고, 밀링센터 등은 다음 주 **1.93.0** 배포 예정이다. 이 세션/사용자는 1.93.0 기능의 구현·검증·API 확인·리뷰 대응 주체가 아니다. 1.93.0이 배포·master 반영된 후 최신 master를 알림센터 브랜치에 받아 동기화한다. 그 전 밀링 FILE을 별도 선통합하거나 추가 조사·수정하지 않는다. 아래 FILE 작업/BE 질문은 과거 수행 이력일 뿐 **알림센터 본체의 남은 개발·질문·완료 조건에서 제외**한다.

- **왜 혼입됐는지:** Swagger 갱신과 기존 PR의 FILE 지적을 정리하면서 릴리즈 호환 작업을 이 세션의 직접 구현·검증 범위로 넓힌 것이었다. 사용자 담당 범위를 잘못 확장한 것으로 정정한다.
- **현재 코드 사실:** Web `18e64650c`에는 알림 표시 변경과 FILE 통합이 섞여 있고 `9c873941f`는 파일 저장 경합 보완이다. 이미 push된 코드를 이번 범위 정정에서 원복하지 않았으며, 범위 분리를 코드 제거로 표현하지 않는다. 이후 별도 밀링 후속 없이 정상 master 통합에서 정본과 맞춘다.
- **기록 정리 경계:** 앞선 범위 분리 요청으로 DL-17420 제목/본문/기존45019댓글을 범위 제외·1.93.0 정본 수용으로 정정하고 불필요한 추적 종료 의미로 `완료` 전환했다. 밀링 기능 자체 완료 선언이 아니다. 사용자의 추가 명시 이후 범위 밖 지라·코드에는 더 조치하지 않는다. 타 담당 세션 전달·추적·폴링도 하지 않는다.
- **알림센터 본체 현재/잔여:** 확정 FE 구현·최신 Figma·알림 리뷰 대응 및 commit/push는 완료. 남은 외부 확인은 DL-17114#44994의 웹·앱 노출 구분 계약, DL-16140#45009의 상위·하위 설정에 따른 실제 발송 차단/재개 적용이다. 정상 `channels: []`, 로컬 조회 필터 분리는 완료라 다시 과제로 올리지 않는다. 이후 승인된 배포와 배포본/실기기 FCM·설정 발송 최종 QA는 별도 단계다. 배포 전 최신 기획·Figma·Sheet·Swagger와 최신 master를 대조한다. 미정 Promotion·Home3·이메일/SES·OS배지 개선·별도 native는 본체 잔여와 분리한다.

**Figma·확정 FE 보완 완료 및 당시 별도 FILE 검토 이력 — 2026-11-13 배포 승인 전:** 아래는 범위 정정 전 수행 기록이다. FILE의 추가 확인/리뷰를 이 세션의 잔여로 둔 판단은 위 사용자 정정으로 폐기됐다. 당시 사용자 요청은 "배포를 제외하고 현재 FE가 처리할 수 있는 알려진 작업을 완료"하는 것이었다. 최신 Figma/Jira 조사 이후 확정된 미반영 디자인, 기존 PR의 FILE 통합, PR 설명·리뷰·기록을 반영했다. 미정 노출 계약·새 기획은 가정하지 않았다. **당시 기존 PR 유지·commit/push 완료, develop/release merge·웹 배포·CodePush 없음.**

| 제품 | 최종 branch / HEAD | 검증 및 PR |
| --- | --- | --- |
| Clinic/Lab 웹 | `feature/DL-17058@9c873941f2cda9252473605b4cabca3d2fe8cc37` | 알림29+FILE52 tests·3서비스type·정상훅 통과, 최종 guard SUCCESS · PR4862 → release/v1.94.0 Draft |
| Office 앱 | `feature/DL-17059@ca8a6f0809fde4f0e58663c093c9a8d7700c859e` | Jest12·lint 통과, tsc 기존6진단/신규0, 양OS 실제렌더 · PR346 → main Draft |
| Lab 앱 | `feature/DL-17060@f5de5f425c2cf236d39ccb43ece07cab18bd93f7` | lint 통과, tsc 기존5진단/신규0, 양OS 실제렌더 · PR42 → main Draft |

- **이번 신규 반영:** 일반 병원 선택의 하위 제목만 `Your Other Offices`로 변경(Clinic 웹·Office 앱). 큰 제목 `Change Office`, 알림용 제목/소제목, 기존 권한·Payment Method·Add New Office와 스크롤/높이 구성은 유지. Figma1995951639·2002979261의 실제 프레임/댓글 근거이며 일반과 알림이 배지만 다른 것으로 기록하지 않는다.
- **추가 Figma 요청:** 사용자 추가 링크2006849946(11/13 11:36~37), 실제36:10068/36:10184 대조. 치과앱 주문알림범위 하단 선택창의 중복 `Orders to notify me about` 제목만 제거한다. 설정화면 위 scope행 제목/선택값·권한·API·옵션 간격은 유지. 웹은 요청대상 아님, Lab은 해당scope선택창 자체가 없음. ca8a6f0으로 별도 commit/push 완료. 양OS에서 제목만 제거·옵션/구분선/안전영역·열기닫기·설정화면행 유지 확인, 서버쓰기/fixture0. 앞선 문구·숫자 커밋은 f78f7a0이다.
- **이번 숫자 표시:** Figma1995457432/399:23417의 최대3자리 요청대로 웹·양앱의 알림 Unread/다른소속 배지를 최대999로 표시. 999+는 만들지 않음. 0배지 숨김·All 무숫자 유지. 서버 집계·읽음·OS배지는 변경하지 않으며 앱 접근성에는 원 숫자를 유지한다. 앱 신규 helper/test/storybook 파일 없음.
- **API 답변:** 일반 선택은 기존 소속조회(Clinic GET /office/users/own/employee type=activate, Office 프로필 GET /office/users/own의 employee목록), 알림 선택은 별도 GET /office|lab/notifications/inbox/employers/unread. 후자는 재직중인 다른소속의 그룹 미읽음 반환(개인알림 제외), DEV Swagger에 이미 존재. 공통 UI를 쓰더라도 데이터범위/API가 같다는 뜻이 아니며 이번 디자인용 신규API는 필요 없다.
- **기존 완료 재확인:** Office 구 push-preferences GET/PATCH 활성호출0(생성Api 제외), 주문목록·LinkTalk 조회필터는 기존 AsyncStorage에 로컬저장. 새 알림 orderScope·MEMBER 권한·Home조건 독립. 상위/하위 동시ON/OFF·정상channels[]단독토글·생략/손상응답구분은 직전 완료분이며 이번 신규개발로 중복 집계하지 않는다.
- **FILE/리뷰:** 최신 master 9c4418a8f를 f14cd24ad로 정상 통합(기존 Admin hotfix2파일). 기존 PR4866의 FILE 완료 코드 cfb4347456/897e2311b9만 필요한 범위로 통합(18e64650c), 생성DTO 수작업변경 없음. 원본 리뷰의 저장중 파일추가/삭제 경합을 실제 지연응답으로 재현해 기존pending으로 파일조작/늦은선택콜백만 차단(9c873941f). 시작·완료·정정의 pending잠금,500실패후파일보존/재활성/재시도를 실제제품화면에서 요청인터셉트로검증, 실생산쓰기0. 기존 CodeRabbit7스레드resolved. 11:43 새리뷰의 START조회계약1건(PRRT_kwDOJnA7-8627lWn)은미해결/BE확인대기. 문서상완료전parameterValues={}와시작값병합설명이혼재하고테스트계정은생산GET400/26012(밀링센터LAB만허용)이어서실응답불가. 모든START를임의제외/재입력정책으로확정하지않음. 사용자에게async질문전달, 봇도4559100162에서실제BE오류단정을정정하고확인대기동의. 기존선택적docstring경고는11/10에만있고최신리뷰에는없어점수용주석추가안함.
- **검증 경계:** Office/Lab 각각 두OS를 같은 checkout/DEV Metro(8081/8082)로 순차 사용. 최종 컴포넌트에 메모리 캐시로0/1/999/1000만 주입해 표시/접근성/열기닫기·해당스크롤 확인, 원 캐시 정확복구 및 실제GET 재조회. 실제서버쓰기0. 렌더 핸들러/CDP+simctl/adb 캡처이며 물리탭 전수·실FCM·사용자실기기QA 아님. 해당검사에서 새LogBox/Androidcrash없음. iOS runtime26.5/iPhone17Pro, Android Dentlink_API_36. 본인검증프로세스와 이번에부팅한기기 종료, 다른작업창 보존.
- **PR/Jira:** Office346·Lab42의 구필터API사용중/PUT미검증 등 오래된 설명을 실제 현재코드·검증으로 수정, Draft/DRAFT/[WIP]/main 유지. Officeinline0, Lab기존앱개발자3스레드resolved 유지·새미해결0. 본인하위17058/59/60(댓글45018/45013/45014)에 진행기록,추가선택창제목은17063#45017에기록. 17420 제목/작업정의정리 및45019에통합·경합수정·BE확인1건기록, 상태는진행중유지(Ready for Deploy로오표시하지않음). 상위댓글·스토리포인트·타인카드·Slack/Figma 쓰기없음.
- **추가 BE 확인:** 공정 시작 때 저장한 값(파일 포함)이 완료 전 GET parameterValues에도 반환되는지, INTERNAL/SUBCONTRACT 모두 같은지. 기존 문자열START도같은부족값보충조건이있어이번FILE만의신규결함으로단정하지않는다. 기존계정권한없음만으로BE미지원이라고단정하지않으며,사용자답변/권한있는실GET근거로재검토후리뷰해결. 이1건이남아PR전체리뷰완료·merge준비완료라고하지않는다.
- **확정 대기:** DL17114#44994의 웹·앱 노출키, DL16140#45009의 실제발송 차단/재개 적용 답변. 현재응답·저장연결은완료이고이답변없이임의필드/정책추가없음. Promotion후보Figma2001066057는11/10후속"디자인무시·확정후공유"로여전히대기. Home3(17062/17065/17068)·이메일17187/SES17183·후속OS배지17418/19·별도native는본체와분리,이번완료조건에혼합하지않음.
- **로컬 실행 참고:** Office package.start의 기존 --experimental-debugger는 현CLI에서거절되어 검증은지원명령 npx/yarn react-native start --port8081 사용. 기존외부실행command는이미정상명령이어서수정불필요. 제품script정비는알림본체밖기존기술부채로기록하며이번화면결함으로확대하지않는다.
- **당시 다음 시작점(이후 범위 정정·배포 승인으로 대체됨):** 배포승인전까지 현재feature/PR에서대기하고 승인되면최종배포차이·native호환대상·실제FCM/설정발송QA를구분해진행하는 것으로 기록했었다. 새FILE조회질문은 이후 사용자 지시로 알림센터 잔여에서 제외됐다. 자동댓글감시/배포추적은 추가하지 않는다.

- **증거/마감:** 세 제품 최종HEAD·origin일치, ahead/behind0/0·clean을root재확인. 웹 PR4862 guard최종SUCCESS,앱PR346/42 Draft·DRAFT·[WIP]/main유지 및배포라벨없음. /tmp/web-1113-completion.md, /tmp/office-notification-display-1113.md, /tmp/office-scope-title-1113.md, /tmp/lab-notification-count-1113.md는이번로컬상세증거이며임시경로이므로Git정본의위검증요약을함께보존. 웹desktop모달반투명캡처는전환중촬영이었고재촬영opacity1/흰배경/runningAnimations0확인. 일반소속/알림소속시트반영·구조회필터검토·Figma추가댓글·Jira알림대조·PR기존리뷰/설명최신화까지이번요청범위로기록한다.

**재개 후 추가 요청 검토 — 2026-11-13 오전:** 사용자 요청으로 구 필터 API 제거, 병원 선택 Figma 최신 댓글/실제 디자인, 알림센터 Jira 최신 댓글을 읽기 전용 대조했다. 제품 코드·PR·배포·런타임은 변경하지 않았다. 아래 자정 마감의 Git 상태(Web17699c5e6/Officef152f6c/Labdd1368c)는 그대로 원격 일치·clean이다.

- **구 API 제거 확인:** Office의 생성 Api.ts를 제외한 활성 src에서 GET/PATCH `push-preferences` 호출은 0건이다. 주문목록·LinkTalk의 `My Orders Only`는 `usePersonalOrdersPreference`→기존 `useOrderStore`/AsyncStorage에 저장되고 새 알림 수신 `orderScope`와 독립이다. UI 조작/기존 권한, MEMBER 제한, Home `myOrderOnly:false` 유지. 로그아웃·토큰 만료·성공한 소속 전환에서 해당 bool만 초기화한다. 이미 commit/push됐지만 최신 변경은 아직 미배포이며 구 배포 앱의 구 API 호출 가능성은 별도다.
- **병원 선택 디자인:** [댓글1995951639](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4?node-id=48-12796#1995951639)의 11/13 10:32 KST Oli 디자인 변경 안내와 WF490:25079, 현재48:12796 아래596:32755, 일반앱490:28447·알림앱491:34596, 일반웹491:29327/31118을 대조했다. 일반/알림은 같은 카드 컴포넌트를 쓰며 현재 병원 카드·웹 본문 함께 스크롤·앱 하단만 스크롤·앱450/500px·웹600px/모바일90dvh 기본구조는 반영돼 있다. 배지만 다른 것은 아니며 일반은 모든 다른 소속, 알림은 미읽음이 있는 다른 소속만; 일반앱 Payment Method·일반웹 Add New Office도 의도적 차이다.
- **미반영 1 — 일반 선택 소제목:** [PM 댓글2002979261](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4?node-id=491-31118#2002979261), 11/11 09:16 KST의 `Your Other Offices` 변경은 웹 Clinic `OfficeSelectListModal.tsx:69`·Office `EmployeeSelectList.tsx:55`에 아직 미반영(`Change Office`). 알림의 `Unread at Other Offices`/`Unread Notifications`는 이미 일치한다. 일반 모달의 큰 제목 Change Office까지 바꾸라는 요청이 아니다.
- **미반영 2 — 알림 숫자 상한:** [댓글1995457432](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4?node-id=399-23417#1995457432) 11/13 10:30 KST Oli가 링크톡과 동일하게999까지 표시 요청, PM 확인 반응. 실제399:23417 주석에도 ‘3자리 숫자까지 표기’가 추가됐다. Web/Office/Lab 알림 Unread 및 다른 소속 배지는 현재 서버 수를 그대로 출력해 상한이 없다. 0 숨김·Unread만 숫자·All 무숫자는 이미 구현돼 있다. 기존 실제 LinkTalk 경로도 원값표시가 있어 ‘LinkTalk는 이미999처리’라고 단정하지 않는다. 다음 승인 시 알림 UI 표시만 보완하며 서버 실제 집계값을 바꾸지 않는다.
- **최신 기타 Figma:** 11/10 프로필 Promotion 관련 토글 후보는 [댓글2001066057](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4?node-id=517-24607#2001066057)의 후속에서 ‘기획/플로우 확정 전 디자인 무시’라고 명시돼 있어 대기한다. 최신50댓글(11월 전체 포함), 사용자 미읽음 댓글과 지정2스레드 본문/위치를 MCP로 읽었다. Figma 댓글·디자인·읽음상태를 쓰는 호출은 하지 않았다.
- **Jira 추가 확인:** 11/13 10:59 KST parent DL16140·DL17114·사용자 하위19개 최신 갱신/댓글 대조, 마감 이후 새 요청/답변 없음. 45009 발송 적용·44994 웹앱노출키 대기 유지. Jira 알림함 직접 조회 도구는 없어 관련 이슈 최신순과 알림메일 검색으로 보완했으며 알림함 전체를 직접 읽었다고 주장하지 않는다.
- **다음:** 이번은 조사만이며 새 디자인2건은 미구현으로 남긴다. 승인 시 일반 병원선택 소제목과 알림 숫자표시 기준을 웹·해당앱에 반영/비례검증한다. Lab 기존소속 dropdown과 알림모달은 별도 UI이며 치과 디자인통일 요구를 Lab 전체로 임의 확장하지 않는다. 기존 BE·FILE·배포/최종실발송 QA·본체외 범위 경계 유지.

**사용자 마감·대기 확정 — 2026-11-13 (11/12 요청부터 이어진 작업):** 요청한 설정 감사/리뷰 대응, Office 조회 필터 로컬 분리, 세 제품 상위·하위 토글 동시 저장, 정상 빈 배열·생략·손상 응답 구분까지 수정·검증·commit/push 및 기록을 완료했다. 아래 최종 세 HEAD와 원격 추적 상태가 동일하고 작업 폴더는 모두 clean임을 마감 때 재확인했다. 기존 PR 유지, 이번 후속의 **배포는 하지 않는다.**

- **BE 답변 대기:** (1) DL-16140 **45009** — 상위·하위 값을 함께 보내는 저장은 실제 검증 완료; 실제 알림 발송 차단/재개 적용 확인. (2) DL-17114 **44994** — 웹·앱 노출 구분 키. 사용자가 답변을 가져오면 그때 대조한다. 정상 `channels: []`와 이전 누락/null 처리 리뷰는 이미 해결돼 추가 BE 질문/FE 작업으로 다시 올리지 않는다.
- **현재 영향:** 최신 수정은 feature/기존 PR에 있고 기존 개발 배포본과 다르다. 재배포·실기기 최종 FCM QA는 별도 승인/단계다. 기존 FILE 통합 DL17420·홈3·이메일·별도 native/배지 후속·선택적 주석 커버리지 등은 종전의 분리/보류 경계를 유지하며 이번 마감에 다시 시작하지 않는다.
- **재개 순서:** 사용자가 전달한 BE 답변과 최신 개인 정본/대상 Git을 먼저 대조 → 필요한 FE 추가 반영 여부 판단 → 요청한 범위만 진행. 배포·실제 수신 확인은 별도 승인 때 수행한다. 검증용 실행 정리는 완료됐으며 자동 Slack/Jira/PR 조회·폴링·감시는 하지 않고 사용자 재요청까지 대기한다.

**상위·하위 토글의 기존 UX 복구 완료 — 2026-11-12 요청 / 11-13 자정 이후 마감:** 사용자 재확정에 따라 Web·Office·Lab에서 상위 OFF/ON 시 해당 항목의 하위 채널 값도 모두 OFF/ON으로 저장하도록 수정했다. 이전 '부모만 변경·자식값 보존' 해석은 폐기한다. **세 제품 commit/push 완료, 기존 PR 유지, 재배포 없음.**

| 제품 | 최종 branch / 원격 동일·clean | 검증 |
| --- | --- | --- |
| Clinic/Lab 웹 | `feature/DL-17058@17699c5e64034a74a2a0ac1e3cb4bd6e6fbfcd0a` | 실제 두서비스 화면·PUT/GET·전체원복, 관련29 tests·3서비스type·정상Git훅 통과 |
| Office 앱 | `feature/DL-17059@f152f6cd44cc152f659f94ec888f7c94abd995d7` | 최종양OS 실제PUT5회/GET·전체원복, 관련57 tests/lint통과, tsc기존6진단 |
| Lab 앱 | `feature/DL-17060@dd1368c104922413e89c85bbb0e15cd6bf2a2454` | 최종양OS 실제PUT8회/GET·전체원복, 관련14 tests/lint통과, tsc기존5진단 |

- **값과 범위:** 상위 ON이면 이전에 개별OFF했던 하위도 모두ON이 되는 것이 확정 의도다. 이후 하위개별변경가능. 같은category의웹미노출PUSH도부모의하위이므로함께변경하되, 다른category/employee-user영역/숨긴다른항목은보존한다. 실제PUT의각하위가재조회에존재하고같은값인지검사해부모만반영·자식누락을성공으로보지않는다. 생성API/새UI/OS권한안내/플랫폼노출정책은변경없음.
- **이전 리뷰 원문 결론:** 정상 `channels: []`가 문제라는 지적은 없었다. Web CodeRabbit은 선택적channels키생략을조회오류로거절한문제, 필수categories누락을빈배열로저장한문제였다. Lab앱개발자는`channels:[null]`등손상원소크래시를지적했다. 모두기존수정/resolve상태를원문으로재확인. 정상빈배열은단독토글로표시·저장하며새BE요구없음.
- **사용자 공유/남은 확인:** [DL16140 댓글45009](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=45009) 원문 확인. 이번실API검증으로상위·하위동시저장가능은확인했다. 실제알림발송차단/재개적용은그댓글의BE답변범위이며새중복질문은하지않는다. 별도웹·앱노출키44994답변대기유지. 기존FILE통합/실기기FCM·본체밖후속경계도유지.
- **정리/다음:** 이번검증용서버·브라우저·앱실행만종료했고사용자기기·창배치유지. 실제렌더와handler/CDP확인이며물리탭전수·실발송QA는아니다. 웹PR4862/Office346/Lab42유지, developmerge·CodePush없음. 따라서현재개발배포와최신feature는같지않다. 개인/Claude/Codex기록후대기하며다음재개시이결과와BE답변/배포전잔여부터대조한다. 상세는 [이번 설정 감사 후속](dentlink-unified-notification-center-settings-audit-2026-11-12.md)의 마지막 절.

**조회 필터 로컬 분리 완료·설정 질문 구분 — 2026-11-12 23시대 KST:** 사용자 승인으로 Office의 구 조회 필터 API 의존을 제거했다. **코드 commit/push만, 배포 없음.** 아래22시대의 '구 API 교체 미구현/연동 정책 확인 필요' 상태를 대체한다.

- **확정/구현:** 알림 수신 설정은 기존 새 GET/PUT `/office/notifications/settings`에 계속 서버 저장한다. 주문목록·LinkTalk의 `My Orders Only` 조회 필터는 기존 useOrderStore/AsyncStorage만 사용한다. 두 값을 연결하지 않는다. 기존 값 초기화·기기 간 차이는 허용, 이관/동기화/새 API는 추가하지 않았다.
- **현재 코드:** Office `feature/DL-17059@9d3b54ecf5a49e2339def991e9d46f9f280c0895` push·원격 동일·clean. 구 GET/PATCH 호출과 사용하지 않는 옛 Profile 설정 체인을 제거했다. MEMBER 주문목록 제한·LinkTalk 본인 주문 고정, Home `myOrderOnly:false`는 유지한다. 로그아웃(빠른 계정 전환 포함)·토큰 만료·성공한 소속 전환에서 해당 로컬 bool만 초기화하고, 늦은 저장값 복원이 새 선택을 덮지 않도록 했다. Web `2a65e8eec`/Lab `d018b85`는 활성 구 GET/PATCH 호출이 없어 이번 변경 없음.
- **검증:** 관련6 suites/29 tests·lint 오류0·diff-check 통과, tsc는 기존6진단 그대로. 최종 Office 동일소스 양OS에서 실제 OWNER 주문/LinkTalk/미읽음 요청과 재실행 보존 확인. MEMBER는 서버 계정을 바꾸지 않은 제어 응답으로 토글 숨김·강제범위를 검증했다. 구 API0건·알림 설정 쓰기0건·실제 설정 GET 전체 동일, 제어 wrapper/역할/로컬값 원복. Android crash buffer·Metro 오류 없음, 최근 iOS Office crash 보고 없음. 물리 탭 전수/실제 MEMBER 계정 QA는 아니다.
- **당시 설명과 후속 정정:** `channels: []` 정상 단독 토글·노출키44994 답변 대기는 유지한다. 이 절을 작성할 때는 API의 자식값 보존 설명을 UX 정책으로 해석해 부모만 OFF하는 상태의 발송 조건을 확인하려 했으나, **이 해석과 '답변 전 하위 값을 바꾸지 않는다'는 판단은 이후 사용자 재확정으로 폐기됐다.** 현재는 상단 기록대로 부모·자식 값을 함께 OFF/ON하며 실제 저장 검증까지 완료했다. 남은 발송 확인은 사용자45009 공유 내용 기준이다.
- **전달/다음:** PR346 유지, 이번 수정과 이전 금융 보완은 현재 Office DEV v143에 미포함이다. 구 배포 앱은 여전히 구 API를 호출할 수 있으므로 코드 제거를 서버 즉시 삭제 승인으로 해석하지 않는다. 이번 검증용 Office 앱/Metro만 종료하고 기존 기기·사용자 창 배치는 유지했다. 다음 재개 시 이 결과·상위 OFF 발송조건·플랫폼 키 답변·FILE 통합 DL17420 등 기존 잔여를 먼저 보고한다. 상세 근거는 [설정 감사/후속 기록](dentlink-unified-notification-center-settings-audit-2026-11-12.md).

**실 설정 저장·기존 리뷰 확장 감사 마감 — 2026-11-12 22시대 KST:** [이번 설정/유사 누락 감사 정본](dentlink-unified-notification-center-settings-audit-2026-11-12.md)을 먼저 읽는다. 앞선 DEV 전달 이후의 추가 요청이며 **이번 후속 수정은 배포하지 않았다.**

- **실제 확인:** Clinic/Lab 웹과 Office/Lab 양OS에서 DEV GET 응답·FE 표시명/서버 순서·전체 PUT·재조회 확인. 실제 토글 변경 뒤 모든 계정을 시작 전체 응답과 정확히 같게 원복했다. `channels: []` 단독 토글·숨긴 값/자식값 보존 정상. 대표 OWNER·기존 로그인 기준이며 모든 권한/실제 푸시 QA를 뜻하지 않는다.
- **리뷰 의도 반영:** resolved 포함 이전 앱 개발자/CodeRabbit 지적을 현재 코드와 대조하고, 전체 feature diff의 규약·임의UI·응답/크래시·공용 동작에 같은 누락이 있는지 확장 점검했다. Office 추가 Credit/Statements의 null 행 통과를 실제로 찾아 서비스 방어·기존 Retry로 수정했고 양OS 손상 응답→Retry→실제 데이터 복구를 검증했다. 금융 전용 임의 오류 설명은 제거; 인박스 empty 문구는 Figma 원문 확인 후 유지.
- **현재 Git:** Web `feature/DL-17058@2a65e8eec`(테스트 파일 규약 분리만), Office `feature/DL-17059@94334d2a`(금융 목록 방어/문구), Lab `feature/DL-17060@d018b85`(추가 수정 불필요). 기존 PR4862/346/42 유지, 새 merge/배포 없음. **Office DEV v143에는 이번 금융 보완이 아직 없다.**
- **구 필터 API 후속(최신 Slack):** BE가 구 GET/PATCH push-preferences를 새 API로 옮길 수 있는지 질문. 현재 소비는 주문목록·LinkTalk 조회/집계이고 새 orderScope는 알림 수신 범위라 단순 치환 시 서로 연동된다. Home 주문 목록 자체는 `myOrderOnly:false` 고정(이전 Home 소비 표현 정정). 연동 정책 확인용 답변 초안만 제공, 코드 변경 없음. 상세는 위 감사 문서 마지막 절.
- **미정:** `toggleChannel`은 플랫폼 키가 아니므로 현재 웹 PUSH 추론은 임시다. 지금 실제 응답에는 PUSH+MAIL 부모가 없어 해당 숨김 손실은 없지만 미래 계약까지 보장하지 않는다. BE에 이미 보낸 DL17114 댓글44994 답변 대기이며 중복 질문은 필요 없다. 웹 FILE 통합 DL17420·실제 FCM/최종 바이너리 QA·본체 밖 후속은 기존 경계 유지.
- **기록/다음:** 개인 공통 지침에 기본 규약·크래시 누락 리뷰를 같은 위험 유형으로 확장 검토하는 기준을 추가했다. Claude/Codex 기억에도 동기화. 이번 검증용 실행만 종료하고 대기한다. 다음 재개 때 이 감사 결과와 남은 일부터 보고한다.

**개발 전달·Jira·기억 마감 — 2026-11-12 20시대 KST:** 사용자 승인으로 아래 감사 결과를 개발 환경에 전달했다. [이번 배포·Jira·남은 일 정본](dentlink-unified-notification-center-delivery-2026-11-12.md)을 먼저 읽는다. 아래 감사 단계의 “배포 없음”은 이후 승인 전의 기록이다.

- **웹:** DEV 전용 PR4884 병합 → develop `e72bbafbee`. Clinic/Lab workflow43211888815/43211888799가 해당 SHA로 시작했음을 확인하고 추적 종료했다. 배포 완료까지 확인한 뜻은 아니다. 기존 FILE/밀링 QA를 보존한 전달 branch `feat/DL-17058-develop@b248516dc`, 원 feature `7e23e709b`/검토 PR4862→release1.94는 유지.
- **앱:** Office `a624b598` → Development iOS/Android **v143**, target **2.2.4**. Lab `d018b85` → Development iOS **v42**/Android **v41**, target **1.0.5**. 네 건 enabled/mandatory/100%, 기존 PR346/42 유지. 실기기 수신은 미확인·자동 추적 없음.
- **배포 중 복구:** 공용 Revopush 임시 폴더 병렬 충돌. Office는 업로드 전 실패 후 격리 재배포 성공. Lab 초기 iOS v41 asset 혼입을 전용 경로 재생성 v42로 56초 안에 교체. **Lab iOS v41 롤백 금지**, 해당 기간 기기 수신 미확인. 공통 지침에 기본 순차 실행/검증된 TMPDIR 격리를 추가했다.
- **Jira:** 설정3카드 본문 최신화, 본인 제품/설정/계약 하위에 검증·DEV 전달 기록. 기존 개발 완료는 Ready for Deploy, Home3/이메일은 To Do 유지. 실제 후속 구현 **DL-17415~17417**(웹/Office/Lab 노출 플랫폼·개인 설정), **DL-17418~17419**(본체 외 양앱 배지 개선), **DL-17420**(웹1.94 기존 FILE 통합)을 To Do로 생성. SP·상위·타인 카드 무변경, 단순 API 질문 카드 없음.
- **BE 단순 전달:** 기존 Office GET `/app/users/own/push-preferences` 및 PATCH `/app/users/own/push-preferences/{preferenceId}`는 담당 주문 필터에서 사용 중이므로 삭제 금지. 노출 플랫폼 키는 이미 사용자44994 질문이 있어 중복 문의 없이 답변 대기.
- **후속:** 실제 기기/개발서버 설정 저장·재진입, 실제 푸시 랜딩/읽음 QA. 미정 설정/배지·Home3·이메일·별도 Android native/스토어·선택적 주석 커버리지 경고는 각각 경계 유지. 새2.2.5/1.0.6 바이너리에 이번 OTA가 전달됐다고 하지 않는다.
- **로컬:** 세팅/실행 지침 정리 완료. 검증용 서버·기기는 종료했고 다음 재개 시 정확한 소스/환경과 양OS/Reactotron 연결만 확인한다. 이번 마감 후 자동 감시 없이 사용자 요청까지 대기한다.

**전체 변경 규약·요구사항 재검토 및 수정 push 완료 — 2026-11-12 20시대 KST:** 사용자 추가 승인에 따라 원래 Codex 구현과 다른 에이전트의 새 설정 API 이전을 팀 AGENTS/CLAUDE·개인 공통/프로젝트 지침·확정 정책과 함께 대조했다. [이번 검토·수정·검증·미정 상세](dentlink-unified-notification-center-review-2026-11-12.md)가 최신 정본이며 아래 19시대 동기화만 완료한 상태를 대체한다.

| 제품 | 현재 위치 / 원격 반영 | 기존 PR |
| --- | --- | --- |
| 웹 | `dentlink-client-notification-center` · `feature/DL-17058@7e23e709b` | #4862 → release/v1.94.0 |
| Office | `dentlink-app` · `feature/DL-17059@a624b598` | #346 → main |
| Lab | `dentlink-lab-app` · `feature/DL-17060@d018b85` | #42 → main |

- **이번 수정:** 남은 앱 StyleSheet 규약 정리, 웹 표시 그룹을 UI로 이동하고 도메인/PUT 변환은 models에 유지, 임의 오류 문구를 기존 공통 UI/문구로 통일, 확정 Clinic 병원 선택 문구 반영. Lab 웹 별도/밀링 헤더 진입 누락을 보완하되 기존 모바일 하단 알림은 유지. Office의 시트 P120:P121 배송 딥링크 employerId 포함 경로 누락을 추가했다.
- **새 API/타 에이전트 검토:** DL-17114 BE44978의 user/employee·서버 순서·전체 PUT·메타 제외·Lab null scope·MEMBER 옵션을 현재 세 제품 코드와 대조했다. null 응답 검증과 생성 모델 이전은 선행 작업을 검증한 것이며 이번에 새로 API를 만든 것이 아니다. 사용자44994의 플랫폼 노출 키 요청은 아직 답변 없음.
- **검증:** 웹 관련36 tests·3서비스 tsc 및 훅의 공통59 tests 통과. Office190/Lab50 tests와 변경범위 lint/diff 통과. 웹 로그인 화면·양 앱 동일소스 양OS 최종 런타임 확인. 앱 tsc 기존6/5진단은 남는다. 제한적 오류/카운트 주입은 복구했으며 실제 서버 쓰기/다중소속·FCM QA와 구분한다. Office Maestro 종료 때 XCTest/SpringBoard 크래시가 있었고 재실행 후 대체검사에서는 재발하지 않음(앱 크래시가 전혀 없었다고 표현 금지).
- **리뷰:** Lab 앱 개발자3건 답변·resolve 완료, Office 열린 inline0. 웹 설정·wire 지적 처리 후 밀링 FILE1건은 별도 PR4866/release1.93 코드가 현 target에 없는 통합 의존으로 열어 둔다. 최신 웹 단회 CodeRabbit 재검토도 20:12KST 완료(7e23e709b), 새 actionable 지적 없음.
- **범위/전달:** 세 제품 clean·원격 일치, 기존 Draft/[WIP]/DRAFT와 base 유지, PR 본문을 현재 구현/검증으로 갱신했다. 새 PR·branch·merge·배포 없음. 개발서버/실기기에 이번 수정이 반영됐다고 하지 않는다.
- **다음:** BE 노출 키/추가 사용자 설정·배지 협력 대기, Office 구 push-preferences GET/PATCH 실제 사용으로 일괄 삭제 금지. 웹 밀링 FILE 릴리즈 통합과 실제 푸시/최종 바이너리 QA는 별도. 이메일/Home3/Android 패치·선택적 주석 커버리지 정리는 기존 경계 유지. 승인 없는 재배포는 하지 않는다.


**Codex 재개 동기화 완료 — 2026-11-12 19시대 KST:** 다른 에이전트의 지침·세팅·구현 이력을 현재 Git/PR·DEV 응답·Jira·정책·Figma 본문과 대조했다. [동기화 상세와 다음 시작점](dentlink-unified-notification-center-sync-2026-11-12.md)이 현재 정본이다. 세 제품은 원격과 동일한 clean 상태(Web `7968ad66b`, Office `4ed34bf`, Lab `0f03901`). 새 설정 API 이전/리뷰 수정은 push됐지만 최신 코드의 최종 런타임·리뷰 해결·개발 재배포는 남았다. 아래 과거 미커밋/push 미완료 기록은 현재 상태가 아니다.

- **지침:** 양 앱 팀 규칙 대조와 잔존 코드 조사를 마쳤고 개인 앱 구현·로컬 실행 지침을 보완했다. AGENT_INBOX의 본인 적용 항목을 완료로 갱신하고 로컬 Codex에 동기화했다. StyleSheet 잔존 Office5/Lab2곳은 후속 구현으로 남긴다.
- **현재 계약:** user→employee, 영역 내 서버 순서, 새 employee/user DTO 및 전체 교체 PUT. Office/Lab DEV GET 성공. 웹/앱 노출 키는 아직 없고 DL-17114 댓글44994 답변 대기다. 기존 웹 PUSH 추론은 그때 교체한다. User Credits는 지금 서버에 있고 당장 임의로 숨기지 않는다.
- **배포 구분:** 웹 develop에는 11/10 보완이 있지만 11/12 API 이전은 없다. 앱 최신 코드도 이번 동기화에서 CodePush하지 않았다. 별도 Android 패치 PR348/44는 release에 이미 병합됐으며 알림센터 feature에 자동 포함된 것이 아니다.
- **범위:** 이번 작업은 재개 준비/기록 보완이다. 제품 코드·PR·배포·로컬 실행은 변경하지 않았다. 다음은 잔존 앱 규칙 정리와 최종 코드 화면 검증부터이며, 이메일/Home3/네이티브 배포를 본체에 다시 합치지 않는다.

**앱 작업 지침 재점검 요청 원문 — 2026-11-12 (아래 지침 점검은 같은 날 Codex가 완료; 제품 후속은 별도):** Lab PR #42 앱 개발자(myungjael) 리뷰는 기본으로 지켰어야 할 것이다 — `src/models/`엔 생성 파일만(손으로 만든 `NotificationApi.ts` 위반), StyleSheet 대신 styled-components, API 응답 배열 원소·하위 목록 null 검증(렌더 크래시 대신 쿼리 실패·재시도), 공용 로직 변경 시 기존 기능까지 앱 QA. 코드만이 아니라 **기공소앱·병원앱 작업 지침 자체**에 빈틈이 있을 수 있으니, 다음에 앱 작업을 맡는 에이전트는 기능 코드보다 먼저 각 앱의 `CLAUDE.md`·`AGENTS.md`, `DEVELOPMENT_STYLE.md`, 앱 플레이북을 이 기준으로 재점검·보완(팀 저장소 문서는 사용자 확인 후)하고, 알림센터 앱 코드에 같은 유형(다른 컴포넌트의 StyleSheet 등)이 남았는지 확인한다. 전달 항목: `AGENT_INBOX.md` "모든 에이전트".

**리뷰 대응 push 완료 — 2026-11-12 저녁 (사용자 지시, 아래 "오늘 마감 상태"의 Git 상태를 대체):** Office `feature/DL-17059@4ed34bf`, Lab `feature/DL-17060@0f03901`, Web `feature/DL-17058@7968ad66b` 모두 push(원격 일치). 웹은 사용자가 E2E 가드를 건너뛰라고 명시해 `SKIPPED`로 기록 후 push. 남은 일: Lab PR #42 리뷰 resolve, 인박스 화면 재확인(미실행), BE 노출 키 반영, 밀링 FILE 계약(범위 밖), QA 요청, 개발 배포(지시 없음). 패치 백업 폴더는 이제 참고용.

**오늘 마감 상태(다른 에이전트용) — 2026-11-12 저녁, 알림센터 작업 세션 `local_62b33d4f…`:** 사용자 지시로 최소 단계에서 멈춤.
- **오늘 한 일:** 개발 전 세팅(브랜치 최신화·dev 스웨거 재생성·타입 보정, 별도 세팅 세션) → 세 제품 알림 설정 새 API 이전·공통 렌더 규칙 → user 영역 먼저 → 세 브랜치 push(Office `23966fc`, Lab `e64b61d`, Web `7891e21c2`) → 웹 PUSH 숨김 근거 정리·BE 키 요청(메인세션에서, 사용자가 BE에 전달 완료) → 로컬 앱 확인 환경(클로드 밖 실행, Reactotron) 세팅.
- **현재 Git 상태(중요):**
  - Web `feature/DL-17058`: 로컬 커밋 `7968ad66b`(**push 안 함**) — `channels` 키 없으면 토글만 그리고 받은 그대로 저장, `categories` 목록 없으면 조회 실패·저장 차단, 인박스·다른 소속 응답의 null 항목은 조회 실패(재시도 화면), 설정 표시명 조회에 `settingCategories[카테고리]` 단계 복구(CodeRabbit 지적, 내 회귀). 테스트 hooks 24·tsc 웹 0 통과. push 전 E2E 가드 재실행 필요(중간에 중단함, 기록 없음 → 훅이 push를 막음).
  - Office `feature/DL-17059`·Lab `feature/DL-17060`: **미커밋 작업 트리 변경**(완료·검증됨, 커밋·push는 사용자 지시 대기). 내용: 같은 응답 검증(`isNotificationSettingsComplete`: categories 필수, 행·채널 null 거부, channels 키 생략 허용)·저장 본문 차단, 인박스·다른 소속 null 항목 조회 실패, 인박스 StyleSheet → styled-components(Lab은 Chip 대신 StyledFilter). 서비스 테스트 추가(Office `__tests__/services/notifications.service.test.ts`에 케이스 추가, Lab 같은 경로 새 파일). 검증: Office 테스트 50·tsc 6, Lab 테스트 53·tsc 5, prettier·eslint 정상. 같은 내용의 패치 백업: `~/Library/Application Support/Claude/side-session-notes/local_322c0b9d-e807-4b1c-ad23-416fd7d5b025/pending-app-patches-2026-11-12/`.
- **남은 일(못 한 것):** (1) 웹 `7968ad66b` E2E 가드 후 push. (2) 앱 두 저장소 미커밋 변경 커밋·push(Lab PR #42 앱 개발자 리뷰 대응: null 검증·StyleSheet; 리뷰 resolve는 push 후). 화면 재확인(인박스 필터·읽음 표시) 미실행. (3) BE가 노출 대상 키를 주면 웹 PUSH 숨김을 그 키 기준으로 교체(앱도 맞춤). (4) 밀링 FILE 값 계약(CodeRabbit Major 2건)은 알림센터 범위 밖·BE 확인 필요·DL-17195 연관 — 이 브랜치에서 안 함. (5) Lab 앱 개발자 요청: QA 때 기존 기능+알림 기능 앱 테스트. (6) 개발 배포(웹 develop·앱 CodePush)는 지시 없음.
- **로컬 실행 환경:** Metro 8081(치과)·8082(기공소)·에뮬레이터는 macOS 터미널 창, 시뮬레이터 DeviceHub, Reactotron 4개 연결. 다시 켤 때 `~/.local/share/dentlink-local-runtime/*.command`.

**세 브랜치 재점검 · 보고만 — 2026-11-12 (알림센터 작업 세션, 메인세션 경유 요청 — 사용자는 이 전체 점검을 직접 요청·확인하지 않음, 아래 목록은 참고용이며 진행 여부는 사용자 결정 전):** 세 브랜치는 이미 push돼 원격과 같다(Office `23966fc`, Lab `e64b61d`, Web `7891e21c2`). 점검 결과: 디버그 코드·미커밋 없음, tsc Office 6·Lab 5·웹 0, 테스트 Office 43·Lab 42·웹 hooks 57·clinic 5·lab 4 통과, prettier 경고 7건은 main부터 있던 파일(import만 바뀐 파일). Office 스웨거 재생성 diff가 약 7.6만 줄(정렬 변경 포함, 생성 그대로)이라 리뷰 부담. PR 상태: #346·#42 Draft CLEAN(CI codepush skip·labels pass), #4862 BLOCKED(리뷰 대기), CodeRabbit·guard pass.
- **리뷰 지적 목록(미수정, 사용자 결정 전):** (1) 웹 `NotificationCenter.tsx:119` 설정 표시명 조회에서 `copy.settingCategories[category]` 단계가 빠짐(내 회귀, CodeRabbit Minor; 지금은 LINKTALK·DENTLINK_SUPPORT가 숨겨져 화면 영향 없음). (2) CodeRabbit Major: `getSettings`가 `categories` 누락을 막지 않아 빈 배열로 전체 교체될 수 있음 → 누락 시 오류 처리. (3) CodeRabbit Major: `channels` 생략 시 조회 실패 처리 정책 결정 필요. (4) CodeRabbit Major 2건: 밀링 `MfgParameterInputDto`/FILE 값 계약(생성 타입 vs 설명·FE 래퍼) — BE 계약 확정 필요, DL-17195와 연관. (5) Lab PR #42 앱 개발자(myungjael) 리뷰: 인박스·설정 응답 배열 원소 null 검증(렌더 TypeError → 쿼리 실패로), `NotificationInbox.tsx` StyleSheet → styled-components — Office도 같은 패턴이라 같이 고쳐야 함. `NotificationApi.ts` 지적은 이미 삭제로 해소. 일반 코멘트: 공용 로직 변경이 많아 QA 때 기존 기능+알림 앱 테스트 요청.
- 로컬 앱 확인 환경(사용자 요청은 이것만): Metro 8081·8082·에뮬레이터는 터미널 창, 시뮬레이터 DeviceHub, Reactotron 켜고 adb reverse 9090. 치과·기공소 × iOS·Android 4개 Reactotron 연결 확인(기공소앱은 Reactotron 켜기 전에 실행돼 재실행 후 연결), 치과앱을 앞에 둠. 실행 파일(`android-emulator.command`·`ios-simulator.command`)에 9090 reverse·Reactotron 열기 추가.

**웹 PUSH 숨김 근거 — 임시 처리, 재수정 대상 (2026-11-12):** 웹은 `toggleChannel === "PUSH"`인 카테고리(현재 LINKTALK·DENTLINK_SUPPORT)를 숨기고 다른 항목의 PUSH 채널 체크를 뺀다(`shared/models/src/notifications/notifications.settings.ts` `groupNotificationSettings`의 `hiddenChannel`, `NotificationCenter.tsx`에서 `"PUSH"` 전달). 저장 시 숨긴 값은 그대로 다시 보낸다. 그러나 `toggleChannel`은 BE 정의상 "카테고리 토글이 담당하는 채널"(어떤 UI 형태로 그릴지 알려 주는 화면 구성 메타)일 뿐 노출 대상이 아니다. "푸시 전용" 정보는 알림 스프레드시트에만 있다. 이 판단은 FE 추론이라 어긋날 수 있다(토글 PUSH+MAIL 채널이면 웹에서 MAIL까지 사라짐, 토글이 PUSH가 아닌 앱 전용 카테고리는 못 거름). 사용자가 BE(Leo, DL-17114 스레드)에 노출 대상 키 추가(예 `platforms: ["APP"]`/`["APP","WEB"]`)를 직접 요청하기로 했다. **지금은 이대로 두고**, BE가 키를 주면 어느 에이전트든 웹 숨김 조건을 그 키 기준으로 바꾼다(앱도 같은 키를 따르게 맞출 것).

**기기 알림 OFF 안내 유지 결정 — 2026-11-12 (사용자):** 디자인과 같으면 유지. Office 앱 권한 팝업 제목 "Get Lab Updates Instantly"는 Figma 173:28434 목업과 같아 그대로 둔다. 앱 진입 팝업은 `NotificationPermissionNotice`(RootNavigator)가 권한 거부 상태에서 기기당 1회만 띄우고 AsyncStorage `NOTIFICATION_PERMISSION_NOTICE_SHOWN`으로 기록한다(다른 팝업·배너가 떠 있으면 뒤로 미룸) → 디자인의 "앱 진입 시 팝업 1회"와 같고, 이번 에뮬레이터에서 안 보인 것은 이전 테스트에서 이미 1회 노출된 기록 때문으로 판단. 코드 변경 없음.

**알림 설정 user 영역 먼저·push 완료 — 2026-11-12 (사무실 Claude 하위 세션, 사용자 지시):** 영역 순서는 **user → employee**(사용자 결정, 이후 바뀔 수 있음, 영역 안은 서버 순서). 커밋 Office `feature/DL-17059@23966fc`, Lab `feature/DL-17060@e64b61d`, Web `feature/DL-17058@7891e21c2` — 세 브랜치 모두 **push 완료**(Draft #346·#42·release PR #4862에 포함, PR 본문 불변). 웹 push 전 E2E 가드 NO_IMPACT 기록(정적 확인 불가 1건: Change Office 모달의 현재 오피스 행이 클릭 불가로 바뀌어 `prepareOrderSession` 폴백에서 최대 10초 지연 가능, 실패 아님). 개발 배포(웹 develop PR·앱 CodePush)는 아직.
- **기기 실행 지침(사용자, 모든 앱 작업):** 시뮬레이터·에뮬레이터는 둘 다 클로드 앱 밖에서 띄운다. 클로드 안 시뮬 패널은 사용자가 요청할 때만 연결. 실행 파일 `~/.local/share/dentlink-local-runtime/{office-metro-8081,lab-metro-8082,android-emulator,ios-simulator}.command`(터미널 창, 에뮬은 부팅 후 adb reverse 8081/8082, 시뮬은 기공소앱 RCT_jsLocation=8082·DeviceHub). 터미널 앱을 종료하면 Metro·에뮬도 꺼진다. 사무실 Mac Xcode 27.2엔 Simulator.app이 없고 `Xcode.app/Contents/Applications/DeviceHub.app`을 연다. 에뮬·Metro는 `~/.local/share/dentlink-local-runtime/{android-emulator,office-metro-8081}.command`를 macOS 터미널 창으로 연다. 현재 치과앱(Office dev)이 iPhone 17 Pro 시뮬·Dentlink_API_36 에뮬에서 이 브랜치 Metro 8081로 실행 중.

**담당 세션 — 2026-11-12:** 알림센터 작업은 사무실 Claude의 분리된 작업 세션 `local_62b33d4f-d04d-4faa-8d55-5db9ceefc994`("Dentlink 알림센터 (작업 세션)", top-level, 메인에 자동 보고 없음)이 상시 담당한다. 알림 설정 새 API 이전·공통 렌더 규칙 로컬 커밋(Office `0947399`, Lab `901cfa1`, Web `75ac63b90`, push 전)을 이 세션이 했다.

**알림 설정 새 API 이전·세 제품 공통 렌더 · 로컬 커밋, push 전 — 2026-11-12 (사무실 Claude 하위 세션):** 위 최종 기준대로 세 제품 설정 화면을 `NotificationSettingDto`로 옮겼다. 커밋: Office `feature/DL-17059@0947399`, Lab `feature/DL-17060@901cfa1`, Web `feature/DL-17058@75ac63b90`(원격 대비 5/5/3 앞섬, **push·PR 변경·배포 없음**).
- 공통 규칙: employee→user 서버 순서 그대로, 그룹 제목 매핑 도메인(앱 ORDERS·MANUFACTURING, 웹은 CHAT 포함)의 연속 항목만 묶고 나머지 단독 카드(영역 경계는 넘지 않음), 채널 배열 순서, 토글 OFF면 체크 숨김(값 유지), 주문 범위는 `orderScopeOptions` 2개 이상일 때만(FE MEMBER/제품 판정 제거), 저장은 최신 GET 전체 일괄 교체에서 읽기 전용(domain·toggleChannel·orderScopeOptions) 제거·null orderScope 생략, 채널은 토글 OFF 상태에서 변경 거부. 웹은 PUSH 체크·PUSH 토글 항목 숨김(11-10 복원 되돌림)하되 PUT에 그 값을 그대로 보낸다. 매핑 없는 코드는 서버 코드 그대로.
- 타입: 앱 `src/models/NotificationApi.ts` 삭제→생성 `models/Api` + FE `NotificationSettings`(orderScope null 허용). 웹 `notifications.types.ts`는 data-contracts 파생, `groupNotificationSettings` 추가. 웹 인박스 손타입은 유지.
- 다국어 실태: Office 앱은 i18n 미초기화라 영어 고정, Lab 앱 lng ko 고정(전환 코드 없음, en은 테스트로 확인; 기존 ko/en 키 재사용·키 직접 번역으로 registry 충돌 회피, 새 키·시트 변경 없음), Web Clinic은 sharedUi 공급자 없음→영어 기본값, Web Lab은 manifest 기본 ko·sharedUi 기존 키 사용.
- 검증: 테스트 Office 33·Lab 42·Web hooks 22(+mapper 10)·clinic 5·lab 4 통과, tsc Office 6·Lab 5·웹 0(기준선), lint/prettier 정상. dev 라이브 GET 동일, PUT 왕복(Office/Lab) 200·0001 후 원복 GET==원본. 화면: Office iOS·Android, Lab iOS·Android, Web Clinic·Lab 모두 규칙대로 표시, 앱·웹 각 저장 2회 토글 후 원본 일치. 스크린샷·상세는 하위 세션 노트 폴더 `side-session-notes/local_322c0b9d…/settings-api-migration-2026-11-12.md`.
- 기기 OFF(Figma 173:28434): 배너 상시·PUSH 회색·팝업·복귀 시 누른 항목만 ON 일치(Android Office 확인, OS 왕복은 미실행). 확인 필요: Office 앱 팝업 제목 "Get Lab Updates Instantly"(Figma 목업도 같음), 홈 진입 1회 팝업은 이번 재실행에서 안 보임(미확인). iOS 시뮬레이터는 권한 회수 불가.
- 다음: 사용자 지시 시 push·웹 develop PR·앱 개발 CodePush.

**알림 설정 작업 최종 기준(사용자 확정) — 2026-11-12:** 이번 우선순위는 "알림센터 설정"이며, 그 전 단계(작업 전 세팅·싱크)는 끝났다. 기준: BE 데이터 구조와 배열 순서를 그대로 지키고 디자인은 참고, FE는 PM 승인 매핑표([Slack 첨부 F0CFYPDJ8UF](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1794306299283819))대로 키를 영어/한글 표시명으로 바꾸고 다국어 설정에 따라 보여준다. 매핑표: 카테고리 LINKTALK=LinkTalk App Push/링크톡 앱 푸시, DENTLINK_SUPPORT=Dentlink Support App Push/덴트링크 서포트 앱 푸시, DESIGN_CONFIRMATION=Design Confirmation/디자인 컨펌, ORDER_UPDATES·MILLING_ORDER_UPDATES=Order Updates/주문 업데이트, FEEDBACK=Feedback/피드백, SHIPPING=Shipping/배송, PAYMENTS=Payments/결제, employee CREDITS=Office Credits/오피스 크레딧, user CREDITS=User Credits/유저 크레딧, 채널 PUSH=App Push/앱 푸시·MAIL=Email/이메일, **그룹 제목** ORDERS=Order/주문·MANUFACTURING=Milling Center Order/밀링센터 주문·CHAT=Chat/채팅(웹만), 주문 범위 ALL_ORDERS=All Orders/전체 주문·MY_ORDERS_ONLY=My Orders Only/내 주문만 보기. 묶음은 그룹 제목 매핑이 있는 도메인(ORDERS·MANUFACTURING, 웹은 CHAT도)만 연속 항목을 제목 아래 묶고, 나머지(CHAT 앱·PAYMENTS·BENEFITS)는 항목별 단독 카드. 밀링은 "밀링센터 주문" 제목 아래 "주문 업데이트"로 구분된다. PUSH는 앱만.

**Figma 디자인 페이지 대조(보고만) — 2026-11-12:** [디자인 페이지 2:6](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4/?node-id=2-6) 확인. 사용자: 디자인은 참고, 디자인 작업은 어느 정도 됐지만 데이터 맞춤은 아직. 확인 프레임: TOBE 구조 100:21700(카테고리 없는 도메인=제목+토글+채널, 카테고리 있는 도메인=Order 제목 아래 카테고리 토글+채널, 예외 LinkTalk 단독, 웹 모바일·PC 동일), 권한별 목록 405:25991(Admin/Billing·Manager·Member × PC 웹·앱, Member는 주문 범위 없음, Payments는 Admin/Billing만, 웹은 PUSH 없음), 앱 62:19720·디바이스 OFF 안내 173:28434(설정 화면 배너 상시, App Push 켜려 하면 팝업, 기기 설정 후 돌아오면 누른 항목 푸시만 ON, 홈 배너 제거·앱 진입 시 팝업 1회), 기공소 167:25825·182:22523(기공소 이메일 없음·권한 차이 없음 메모, 그러나 목업에는 Email·밀링 결제/피드백 등 옛 항목). 데이터와 다른 점: 디자인의 Case Preference·기공소 Feedback/밀링 결제·Credit Email은 응답에 없음, 주문 하위 순서(디자인 Shipping→Feedback, 응답 FEEDBACK→SHIPPING), 치과 Credits 2개(employee·user). 규칙 확인 필요: 디자인은 채널 없는 항목(LinkTalk·덴트링크 서포트)을 같은 도메인이어도 각각 단독 카드로 둔다 → "채널 없는 항목은 단독, 채널 있는 항목은 연속 도메인으로 묶고, 하나뿐이면 단독" 규칙이 디자인과 맞음. 기공소 밀링(MANUFACTURING 1개)은 단독이면 제목이 카테고리 라벨이 되므로 라벨 표기 확인 필요.

**dev 알림 설정 실제 응답 확인 — 2026-11-12:** 키체인 테스트 계정(app-office, app-lab)으로 직접 로그인해 `GET /office|lab/notifications/settings` 200·0000을 받았고, 사용자가 준 응답과 완전히 같다. 치과: orderScope MY_ORDERS_ONLY, 선택지 2개, employee 7개(LINKTALK·DESIGN_CONFIRMATION·ORDER_UPDATES·FEEDBACK·SHIPPING·PAYMENTS·CREDITS) + user CREDITS. 기공소: orderScope null·선택지 없음, employee 5개(LINKTALK·DENTLINK_SUPPORT·DESIGN_CONFIRMATION·ORDER_UPDATES·MILLING_ORDER_UPDATES), user 없음. API는 스웨거·DL-17114 안내대로 동작한다.

**PUSH·토글 용어 확인 — 2026-11-12:** 사용자 확정: PUSH는 앱 푸시 알림이라 **앱에만** 있다(웹은 PUSH 채널 체크와 toggleChannel=PUSH 항목(예: LinkTalk)을 그리지 않음, 11-10 웹 PUSH 복원은 이번 작업에서 되돌림). [Figma 앱 설정 화면 62:19720](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4/?node-id=62-19720) 대조: "Order"는 토글 없는 도메인 제목, "Design Confimation" 등 카테고리마다 토글, 그 아래 App Push·Email 체크, 토글 OFF면 체크 숨김, 단일 항목 도메인(Credit, LinkTalk App Push)은 단독 카드. 따라서 기획서의 "도메인 단위 전체 수신 토글"·TC "Orders 도메인 전체 OFF"는 실제로는 **카테고리 토글**(BE `category.enabled`, 그 자체 채널은 `toggleChannel`=NOTIFICATION)을 가리키며 의도는 같고 용어만 다르다(도메인 단위 토글은 디자인·API 모두 없음). 디자인의 Case Preference는 현재 API enum에 없어 응답대로면 안 나온다. 디자인 오타(Confimation, Emai)는 FE 매핑 표기를 따른다.

**계속 참조할 자료(사용자, 2026-11-12):** 노션 [알림센터 기획](https://app.notion.com/p/innovaid/3c7ce072e82f811184a8e647444f01fd), Jira 상위 DL-16140과 하위 카드(FE DL-17057~17061·17063·17064·17066·17067, BE DL-16906·17029·17113~17116·17140·17379·17380, 디자인 DL-17035), BE 안내 DL-17114 댓글 44978, PM Slack 스레드. 개발 협의로 바뀐 내용은 기획서에 없을 수 있어 Jira 댓글·사용자 지시를 우선한다.

**노션 기획서 대조(설정 관련 절만 읽음) — 2026-11-12:** [알림센터 기획](https://app.notion.com/p/innovaid/3c7ce072e82f811184a8e647444f01fd)의 5-3·5-4, 화면별 변경 사항, 8-3 Office 설정 TC, 미결 사항의 설정 항목을 읽었다(전체 약 6.3만 자 중 일부). 사용자 안내: 이후 BE·FE 개발자 협의로 바뀐 내용은 기획서에 없을 수 있다. 기획서 기준 차이: (1) 웹은 PUSH 설정 UI 없음(앱만) — 11-10 사용자 지시로 웹 PUSH 표시를 복원했으므로 현행 개발 합의와 다를 수 있음, (2) TC "하위 카테고리 없는 도메인(Credit, Payments)은 도메인 단위로 채널 노출", Orders는 하위 카테고리 노출 → 같은 도메인이 여러 개면 묶고 하나면 단독 표시하는 규칙과 맞음, (3) 도메인 단위 전체 수신 토글은 API에 없음(카테고리 토글만), (4) Payments는 ADMIN/BILLING MANAGER만·MEMBER는 My Orders Only 미노출 → 서버 응답대로 그리면 충족, (5) 도메인 OFF 후 ON 시 채널값 → API는 보존.

**알림 설정 API 작업 방향 확정(사용자) — 2026-11-12:** 목표는 BE 응답을 FE가 그대로 그리고 표시명만 FE가 가공(11-12 매핑 테이블)하는 것이다. 유저 크레딧 숨김은 당장 조치하지 않는다(응답에 있으면 그대로 그림). 웹·앱 차이는 원래 없어야 하며 지금 다른 것은 작업 중이라서다. 세 제품을 같은 규칙으로 맞추는 것이 이번 작업에 포함된다(FE 고정 예외인 Office ORDERS만 묶기·Lab 채널 없으면 분리·웹 CREDITS/PAYMENTS 단독은 없앤다).

**알림 설정 API 추가 작업 · 근거 파악(조사만) — 2026-11-12:** 근거는 세 가지다. (1) Jira [DL-17114](https://innovaid.atlassian.net/browse/DL-17114)(BE 개인 수신 설정) 11-10 22:09 Leo 댓글 "알림 수신 설정 API 구조 변경 안내": 경로 동일, view/setting 분리 제거, 카테고리마다 화면 메타+값, channels Map→`[{channel, enabled}]`(배열 순서=화면 순서, 빈 배열=단독 토글), orderScope displayName 제거·`orderScopeOptions` 코드 배열, 기공소 orderScope null·options 빈 배열, 치과 MEMBER는 `["MY_ORDERS_ONLY"]` 고정, PUT은 화면 전체 일괄 교체(생략 카테고리는 전부 수신으로 초기화), 저장 시 읽기 전용 메타 제거 필요(스웨거 설명은 "저장 시 무시"). (2) dev 스웨거 `NotificationSettingDto`(위 내용과 일치, GET·PUT 같은 DTO). (3) [Slack PM 스레드](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1794306299283819): 영/한 표시명은 실제 화면 값이고 11-12 매핑 테이블은 그대로 유지, PM "user credit은 빠질 것", 사용자 "숨김은 BE 또는 FE"(미정). 상위 DL-16140 댓글은 11-04 초안(옛 view 구조)·11-09 dev 배포 안내뿐. 디자이너 카드 DL-17035(설정 도메인·카테고리·채널 디자인반영)는 해야 할 일·본문 비어 있음.

**다음 시작점 — 2026-11-12 기준:** 추가 작업 기반 준비 완료. (1) 알림 설정 API 이전: dev 스웨거 `NotificationSettingDto`(카테고리에 domain·toggleChannel·enabled·channels[{channel,enabled}], employee `orderScopeOptions`)로 세 제품 설정 화면을 옮기고, 앱 `src/models/NotificationApi.ts`는 생성 타입 기준으로 정리, 그룹 규칙(앱·웹 차이)·USER 표시도 이 작업에서 정한다. 아래 11-10 렌더 조사·11-12 매핑은 옛 `{view, setting}` 응답 기준이라 참고만 한다. (2) 추가 작업 뒤 push·개발 배포(웹 develop 재생성 후 PR 머지, 앱 개발 CodePush)·실기기 확인. 원칙: 스웨거 생성 파일은 생성 그대로, 변경은 FE 가공 계층에만. 충돌은 양쪽 의도 확인 후 합침. 웹 release/v1.93.0이 master에 들어오면 알림 브랜치에 master 재합류(밀링은 master 구현 기준, 생성 파일 재생성).

**작업 브랜치 최신화·dev 스웨거 반영 · 로컬 커밋, push 전 — 2026-11-12 (하위 세션 `local_d6b08f7e…` noti-sync-swagger, 메인 검증, 완료 후 사용자 허락으로 보관):** 사용자 원칙(스웨거 생성 결과는 그대로 커밋, 변경은 FE 가공 계층에만, 충돌은 양쪽 의도 확인 후 합침)으로 진행.
- Office `feature/DL-17059`: origin/main merge `7015233`(충돌 없음, CodePush 태그 workflow 1개 유입) → 스웨거 `60be685` → FE `cfa55ec`. 원인: dev 스웨거 스키마 이름 충돌로 주문서 카탈로그 `ProductDto`·`OptionDto`·`OptionValueDto`가 제조 스키마로 덮이고 `OptionGroupDto`가 빠짐(`/catalogs/option` 응답이 덮인 타입을 가리키는 스펙 문제). 웹 `product.types.ts`처럼 이전 생성본 5개 타입을 `src/services/catalog.types.ts`에 두고 14개 파일 import만 변경, 런타임 불변.
- Lab `feature/DL-17060`: merge `549f548` → 스웨거 `1c26f0d` → FE `7cb252d`(밀링 `parameterValues` 요청 타입 FE 정의, 문자열만 읽는 헬퍼. FILE 값은 공정 카드에 "-").
- Web `feature/DL-17058`: master와 차이 0(merge 없음) → 스웨거 `907ce47cf` → FE `27c549f79`(밀링 요청 값 `string | {fileIds} | null`, FILE 표시 문구 ko/en 추가). pre-commit 훅이 작업 폴더 기준 tsc라 스웨거 커밋 단독 체크아웃 시 lab tsc 11건.
- 메인 재검증: tsc Office 6·Lab 5·웹 clinic/lab/admin 0(기준선 동일), 작업 트리 clean, 원격 대비 앱 4·웹 2커밋 앞섬(**push 안 함**, PR 불변). 테스트는 변경 관련 통과, 실행 불가 묶음은 네이티브 모듈 부재 환경 문제.
- **나중 충돌 주의:** 웹 `release/v1.93.0`·develop의 DL-17195(#4866, 밀링 FILE 입력 전체, data-contracts 손수정)가 master에 들어온 뒤 merge하면 data-contracts·`manufacturing-production.types.ts`·lab `gnb.json` 충돌 가능 → release 구현을 받고 data-contracts는 재생성.
- 알림 설정 응답(`NotificationSettingDto`) 이전과 앱 `NotificationApi.ts`는 손대지 않음(다음 추가 작업).

**dev 스웨거 갱신 · 생성만, commit 없음 — 2026-11-12 (사무실 Claude 메인):** 사용자 요청으로 Office `feature/DL-17059`·Lab `feature/DL-17060`의 `src/models/Api.ts`, Web `feature/DL-17058` worktree의 `shared/models/src`를 dev 스웨거로 재생성(작업 트리 수정 상태로 둠).
- **알림 설정 API 구조 변경(추가 작업 대상):** GET/PUT `/office|lab/notifications/settings` 경로는 같고, GET 응답이 `{view, setting}`에서 `NotificationSettingDto` 하나로 바뀌었다. `CategorySettingDto`에 `domain`·`toggleChannel`·`enabled`·`channels: ChannelSettingDto[]`(`{channel, enabled}`, 배열 순서=화면 순서, 빈 배열=단독 토글)가 들어가고, `EmployeeSettingDto.orderScopeOptions`(코드 배열, displayName 없음)가 생겼다. `view`·`ConfigurableCategoryDto`·`OrderScopeDto`·`*ViewDto`는 삭제됐다. 세 제품 설정 코드는 모두 옛 `view`/`setting` 구조를 읽는다(앱은 별도 `src/models/NotificationApi.ts` 사용이라 타입 오류로 안 드러남). 그래서 dev 서버 기준으로 현재 설정 화면은 런타임에서 맞지 않는다. USER 설정도 같은 구조의 `user.categories`로 온다.
- **인박스:** `InboxNotificationDto.appLandingUrl`(string|null)이 정식 반영됐다. 앱은 11-10 `b939fce7`/`2374041f`부터 `NotificationApi.ts`에 같은 필드를 두고 사용 중이라 변경 필요 없음.
- **알림 외 변경(타입체크 갱신 전→후):** Office 6→315(주문 옵션 `OptionDto`/`ProductDto` 이름 충돌성 변화), Lab앱 5→9·웹 lab 0→11(밀링 `parameterValues`→`MfgParameterInputDto`, `OptionDto.priceType`), 웹 clinic/admin 0→0. admin consolidation API 제거, `toothNumbers`→`toothNumberGroups`, Lab `process-histories` 추가 등. 알림 범위 밖이라 Api.ts 전체 commit은 하지 않는 게 맞다.
- **Android Notifee 호환 패치 vs 로컬 에뮬(별건):** 패치(`patches/native/@notifee+react-native+7.8.2.patch`)는 `release/v2.2.5`·`release/v1.0.6`과 `fix/android-notifee-reacthost`에만 있다(main·develop·알림 feature 브랜치 없음). 에뮬 `Dentlink_API_36` 설치본은 Office dev 2.2.4(134)·Lab dev 1.0.5(9), 설치 시각 11-10 12:54/12:58(패치 커밋 11-10 16:06보다 앞섬)이라 **미포함**. native 패치라 CodePush로는 안 들어가고 release 브랜치로 네이티브 빌드·설치가 필요하다. → **같은 날 사용자 요청으로 설치 완료:** 메인 체크아웃을 `release/v2.2.5`·`release/v1.0.6`으로 바꿔 `yarn install`(postinstall로 패치 적용 확인) 후 developmentDebug 빌드를 에뮬에 설치했다(Office dev 2.2.5/135 13:46, Lab dev 1.0.6/10 13:47). 컴파일된 `NotifeeReactUtils.class`에 ReactHost 코드가 포함된 것을 확인했고, 실행 시 FATAL 없음. debug 빌드라 화면을 보려면 Metro가 필요하다(알림 탭 동작은 미검증). 이후 두 저장소를 알림 feature 브랜치·스웨거 수정 상태로 되돌리고 `yarn install`로 맞췄다.

**알림 설정 라벨 매핑 반영 · commit/push — 2026-11-12 (사무실 Claude 하위 세션):** 확정 매핑(`영역.카테고리`→`카테고리`→코드, `employee.CREDITS`=Office Credits/오피스 크레딧, `user.CREDITS`=User Credits/유저 크레딧, ALL_ORDERS=All Orders/전체 주문, MY_ORDERS_ONLY=My Orders Only/내 주문만 보기, Lab 다국어)을 반영해 Office `feature/DL-17059@8d9dfd5`, Lab `feature/DL-17060@2f6cb2d`, Web `feature/DL-17058@0b4cbab4f`로 push(원격 일치, Draft #346·#42·release #4862에 포함). Lab은 교차 검토에서 찾은 textRegistry 충돌(일반 단어 "Order" 등록 시 채팅 문구까지 번역)을 `i18next.t()` 직접 호출로 수정. 테스트 Office 7·Lab 3 통과. **개발 배포 보류(사용자 결정):** 추가 개발 후 배포하므로 앱 개발 CodePush와 웹 develop 반영(`0b4cbab4f`는 develop 미포함)은 아직 하지 않는다. 웹 develop은 11-10에 master로 재생성 후 PR #4865(`bad9e697c`까지)로 머지돼 있다. Android Notifee 패치 PR #348/#44는 11-11 앱 개발자가 release에 머지했다.

**알림 설정 서버 순서 렌더 · commit/push — 2026-11-10:** 사용자 지시로 GET 배열 순서대로 employee→user 전부 표시(웹 PUSH 포함), displayName FE 사용 제거(주문 범위는 코드 매핑, 없으면 코드)를 Office `feature/DL-17059@b50a8d5`, Lab `feature/DL-17060@0a8245d`, Web `feature/DL-17058@bad9e697c`로 push. PR·배포 변경 없음. 매핑 목록은 사용자 공유 대기, 화면 실행 확인 미실시. [상세 7절](dentlink-unified-notification-center-settings-render-audit-2026-11-10.md)

**세션 마감·대기 — 2026-11-10 19:05 KST (Claude 메인 세션):** 오늘 이 세션 요청 모두 완료(딥링크 사용처, iOS 배너 재표시 해결, Android Notifee 패치 PR #348/#44 및 실기기 대조, 웹 노출 현황 조사·공유, 커넥터 연결, 지침 반영). 남은 작업은 별도 세션 “알림 설정 목록 서버 데이터 의존 여부 조사”(displayName 제거·매핑 정리 범위 승인 대기)에서 진행. 대기 항목: 다니엘 머지·심사, 기획 결정, 사용자 폰 정리. 이 세션은 대기.

**iOS 배너 재표시 해결 확인 — 2026-11-10 19:00 KST:** 사용자가 iOS 치과·기공소 앱 Development CodePush(v142/v40, debug 아님) 실기기에서 푸시 탭 후 배너 미재표시를 확인 → 이 건 완료. 수정이 iOS 전용 조건이고 Android 흐름은 불변이라 Android·debug 추가 확인 불필요(사용자 합의).

**알림 수신 설정 렌더 방식 조사 · 조사만 — 2026-11-10:** 사용자 관찰(“설정 화면이 서버 응답대로 안 그려지는 것 같다”)을 별도 세션에서 코드·Swagger로 조사했다. 4개 제품 모두 서버 `view.employee.categories` 순서로 항목·채널·값을 그리고 FE 하드코딩 목록은 없지만, **이름은 FE 사전**(서버 view에 displayName 없음), **도메인 묶음 규칙이 제품마다 다름**(Office앱 ORDERS만/Lab앱 channels 유무/웹 CREDITS·PAYMENTS만 단독), **`view.user` 전 제품 미표시**, **웹은 PUSH 담당 항목·PUSH 채널 제외**, 상위 OFF 시 채널 숨김이 서버와 1:1이 아닌 지점이다. 실서버 재조회는 토큰 필요로 하지 않았다(채널 구성은 11/9 카탈로그 기준 추정). 코드 수정·commit·PR 없음, 수정은 사용자 승인 대기. [조사 문서](dentlink-unified-notification-center-settings-render-audit-2026-11-10.md)

**브레이크포인트 — 2026-11-10 18:00 KST:** 오늘 작업·문서·메모리 정리 완료. 남은 것은 사용자 iOS 실기기 확인(v142/v40), 다니엘 머지·심사(#348/#44), 기획 결정(웹 노출), Slack 결과 회신 여부(사용자 결정). 이후 사용자 요청으로 패치 없는 대조 빌드 실기기 테스트를 별도로 진행(제품 코드 변경 없음).

**Android 패치 Slack 답변 대조 · 기록만 — 2026-11-10:** [앱 개발자 스레드](https://innovaidhq.slack.com/archives/C09613TBE5A/p1794289794684319)의 재빌드 질문에 사용자가 남긴 “에뮬레이터에서 패치 포함 빌드는 정상, 패치 제외 빌드는 같은 테스트에서 오류” 답변을 기존 검증 기록과 대조해 일치함을 확인했다. 이는 양 앱의 Notifee 알림 탭→랜딩 검증 범위이며 모든 기능 QA 완료를 뜻하지 않는다. 이번 확인에서 테스트를 새로 실행하지 않았고, release 기준 최종 빌드의 탭 재검증 완료로 확대하지 않는다. [별도 Android 후속 기록](dentlink-android-notification-compatibility-followup.md)을 유지하며, 사용자 요청대로 이 확인만 저장하고 대기한다.

**오늘 마감 상태 — 2026-11-10 16:40 KST:** (1) iOS 배너 재표시 2차 JS 수정·Development v142/v40 배포 완료, iOS 실기기 확인은 사용자 몫. (2) Android Notifee 호환 패치는 알림센터와 분리해 release PR(#348/#44)까지 **완료**, 반영·심사는 앱 개발자. (3) [웹 서비스별 알림센터 노출 페이지 현황](dentlink-unified-notification-center-web-visibility-2026-11-10.md) **완료**(기획자 공유, 이후 결정 대기). 진행 중 발견한 루트 `patches/` 미적용 건은 사용자 결정으로 고려하지 않는다.

**iOS 배너 재표시 2차 JS 수정 · Development v142/v40 — 2026-11-10 16:25 KST:** 사용자 승인(“PR 유지, 개발 CodePush까지, commit/push”)으로 아래 원인 재조사 결과를 반영했다.
- **수정:** 양 앱 `fcmHandler.ts`의 Notifee 탭 경로(`setupForegroundEvent` PRESS, `notifee.getInitialNotification`)에서 `notification.remote?.messageId`를 opened로 기록(+4줄). 로컬 Notifee 알림(remote 없음)·기존 흐름 불변. 테스트 3건 추가(총 8건, 수정 전 2실패/후 통과). 전체 Jest 기존 실패21 동일, tsc 기존 Office6/Lab5, 변경 파일 eslint 오류0·prettier 통과.
- **전달:** Office `feature/DL-17059@d4de608`, Lab `feature/DL-17060@e9108b8` commit/push(원격 일치·clean). Draft PR346/42 본문·상태·base(main) 불변. Development CodePush **Office 2.2.4 iOS/Android v142(이전 v141), Lab 1.0.5 iOS/Android v40(이전 v39)**, history 1회: disabled=false·mandatory·rollout100·설명 SHA·새 hash(Office iOS `8adfa6b6642f…`, Android `3ce7910ba0e5…`, Lab iOS `25af6e03084a…`, Android `9598ed2773af…`). native 변경0, Slack 미게시. 증거 `/tmp/notification-development-codepush-1110-r3/`.
- **남은 확인:** 사용자 iOS 실기기(v142/v40 적용 후) 백그라운드 푸시 탭→랜딩 후 배너 미재표시. 시뮬레이터는 잠금화면 알림 열기 자동화 불가로 런타임 재현 미확보. 루트 `patches/` 새 설치 미적용은 사용자 결정으로 고려하지 않는다(후속 없음).

**iOS 배너 재표시 · v141에서도 재현 → 원인 재조사(코드 미수정) — 2026-11-10 16:10 KST:** 사용자 실기기 치과앱 Development `2.2.4.141`에서 푸시 탭→앱 열림→상단 배너 재표시→주문상세(웹뷰) 랜딩이 그대로라고 보고. 웹뷰와 무관(배너는 OS/Notifee 표시).
- **원인(소스·빌드 설정 근거):** iOS 알림 delegate 체인에서 **Notifee가 최상위**다. RNFBMessaging·RNNotifee 모두 `UIApplicationDidFinishLaunchingNotification`에서 delegate를 가로채는데 static lib 링크 순서가 `-lRNFBMessaging` → `-lRNNotifee`라 Notifee가 나중에 설정되어 `_originalDelegate=RNFB`가 된다. Notifee 7.8.2는 원격 푸시 탭도 `parseUNNotificationRequest`로 자기 PRESS 이벤트(`notification.remote.messageId`)로 처리하고, 원래 delegate(RNFB)로 넘기는 것은 루트 `patches/@notifee+react-native+7.8.2.patch`(iOS)뿐이다. 그런데 `postinstall`은 `patches/native`만 적용해 **새 설치 시 루트 iOS 패치가 빠진다**(worktree 새 설치로 확인). 따라서 이 패치 없이 빌드된 바이너리에서는 탭 시 RNFB `onNotificationOpenedApp`이 호출되지 않고 랜딩은 Notifee `onForegroundEvent` PRESS로만 동작 → `fab7708`/`f0e2bc7` 수정이 messageId를 Firebase 핸들러에서만 기록해 배너 생략이 작동하지 않는다. 실제 2.2.4 바이너리의 패치 포함 여부는 직접 확인 불가(높은 개연성).
- **재현 시도:** iOS 시뮬레이터(로컬 Debug 앱, 루트 패치가 남은 로컬 node_modules로 빌드)+Metro, `simctl push`(gcm.message_id·content-available) 3건 전달 확인. 잠금화면/알림센터 알림 열기가 자동 탭으로 동작하지 않아 핸들러 로그는 미확보. Metro·log stream 종료, 시뮬레이터 shutdown.
- **수정 방향(미실행, JS만):** Notifee PRESS 경로(`setupForegroundEvent`, `notifee.getInitialNotification`)에서도 `notification.remote?.messageId`를 opened로 기록. 양 앱 동일. 루트 iOS 패치 미적용 문제는 사용자 결정으로 고려하지 않는다.

**iOS 푸시 탭 후 배너 재표시 · JS 수정 commit/push·Development CodePush 완료 — 2026-11-10 15:40 KST:** 사용자 관찰(iOS 양 앱, 기존 푸시 탭→앱 진입·랜딩 정상 후 상단 배너1회 더)을 조사 후 사용자 승인으로 **JS만** 수정했다. 승인 조건: 네이티브/심사·사이드이펙트가 애매하면 묻는다, 웹 제외.
- **원인(소스 근거):** 알림 탭으로 앱이 열릴 때 iOS는 `didReceiveRemoteNotification`을 다시 호출할 수 있다(Apple 문서, content-available 푸시). RNFirebase24는 `applicationState != Background`(Inactive 포함)이면 `onMessage`로 보내고, JS `setupForegroundMessage`가 Notifee `displayNotification`(iOS banner)을 다시 만든다. `AppDelegate.willPresent`는 일반 푸시에 `[]`라 OS 원격 배너가 아니다. 실제 payload의 content-available 여부·실기기 재현 로그는 미확인.
- **수정:** 양 앱 `src/configs/utils/fcmHandler.ts` 동일 +46줄. 탭 핸들러(`onNotificationOpenedApp`, firebase `getInitialNotification`)에서 messageId 기록(TTL10분), `onMessage` 진입 시 AppState 기록 → iOS에서 messageId가 탭한 푸시면 로컬 표시만 생략. 비활성 수신은 1초 대기 후 판단(탭 이벤트 순서 대비), 탭 안 된 푸시는 기존처럼 표시. 데이터 갱신/읽음/랜딩·Android·채널톡 경로·네이티브 불변.
- **검증:** 신규 `__tests__/utils/fcmHandler.test.ts` 5건(수정 전3실패/후5통과) 양 앱. 전체 Jest 수정 전후 동일 실패21(기존 E2E Detox·App.test·Office officeListQueryScope), tsc 기존 Office6/Lab5 유지, 변경파일 eslint 오류0·prettier 통과. 실기기/실제 FCM 미검증.
- **전달(사용자 승인):** Office `feature/DL-17059@fab7708`, Lab `feature/DL-17060@f0e2bc7` commit/push(원격 SHA 일치·clean). Draft PR346/42는 상태·base(main)·제목·본문 **변경 없이** 커밋만 포함. `scripts/codepush.js dev all --mute`(TTY 입력은 `script`+지연 입력, 첫 시도는 입력 EOF로 업로드 전 스크립트 자체 취소)로 **Office 2.2.4 iOS/Android v141(이전 v140), Lab 1.0.5 iOS/Android v39(이전 v38)** 게시. history 1회: disabled=false·mandatory·rollout100·설명 SHA·새 packageHash 확인(Office iOS `7632909f…`, Android `fcd00cd9…`, Lab iOS `ea44cf17…`, Android `93ff2811…`). 기존 isv.mp4 asset 크기 경고는 `--force`로 통과(기존 파일). Slack 미게시. 증거 `/tmp/notification-development-codepush-1110-r2/`.
- **main 차이:** 배포 시 origin/main에 Office #345·Lab #41(Production 태그 workflow 1파일)만 추가돼 있었고 번들/Development와 무관해 feature에 통합하지 않았다. PR 병합 전 main 통합 여부는 별도.
- **다음:** 사용자가 iOS 실기기(Development v141/v39 적용 후)에서 백그라운드 상태 푸시 탭→랜딩 후 상단 배너 미재표시, 앱 사용 중 새 푸시 배너 정상 표시를 확인. 실기기/실제 FCM 미검증 상태이며 감시·추가 배포 없이 대기.

**개발 배포 브레이크포인트 이후 · 웹 CodeRabbit 후속 — 2026-11-10:** 직전 배포/개인 컨텍스트 `0bcd18b` 정리 완료 뒤 사용자가 웹 CodeRabbit 확인을 요청했다. 릴리즈 [PR4862](https://github.com/Innvoaid/dentlink-client/pull/4862)의 미해결 지적1건을 현재 코드로 검증·수정하고 `feature/DL-17058@38ca4edae374c5e130e15f85b512129438be60eb`로 commit/push했다. 같은 feature의 개발서버 PR4863은 이미 병합된 상태이며 이번 변경은 아직 develop에 포함되지 않았다.

- **수정:** All 탭에서 알림 개별/전체 읽음 후 모든 inbox 쿼리를 reset하여 불러온 페이지/목록이 사라지는 문제. 공유 `useNotificationCenter`에서 Unread만 exact reset하고 All은 exact invalidate한다. 기존 다른 소속·미읽음 집계 갱신과 실패 처리는 유지한다. Web Clinic/Lab 공통이며 앱은 변경하지 않았다.
- **검증:** 기존 코드의 실제 QueryClient/renderHook에서3페이지45행이 읽음 후0행으로 비는 실패2건을 재현했다. 수정 후 요청 응답 대기 중/완료 후 페이지 유지·읽음 상태/카운트 갱신·Unread 복귀 첫페이지를 확인했다. 공통19+Clinic5+Lab4=28 tests, Clinic/Lab/Admin 전체tsc, 변경 lint/format/diff, 저장소 pre-push lint/커버리지·guard 통과. E2E는 사용자 기존 제외 지시를 유지했다. 제품1파일·기존 테스트1파일만 수정했다.
- **리뷰 완료:** [원 지적](https://github.com/Innvoaid/dentlink-client/pull/4862#discussion_r4521266513)에 수정/검증 근거를 답변하고 해결 처리했다. CodeRabbit이 `38ca4ed`에서 해결됐다고 표시했고, 14:36 KST 후속 재검토가 해당 HEAD에서 **success·미해결 스레드0**으로 완료됐다. 독립 코드 리뷰 추가 지적도 없었다. 별도의 Docstring Coverage57.14%/기준80% 경고는 남으며 기능 결함이나 미해결 스레드와 구분한다. 사용자 결정으로 주석 보완은 추후 검토한다.
- **전달 경계:** 릴리즈 PR의 검증 내역을 현재 커밋으로 정렬했다. PR 병합·새 develop PR·개발서버 재배포는 하지 않았다. 사용자가 지금 보고 있는 개발서버에는 이번 후속 수정이 아직 없으며, 앱 Office v140/Lab v38과 양 앱 PR은 직전 브레이크포인트 그대로다. 개인 기록을 commit/push하고 사용자 QA/리뷰 결과 또는 별도 배포 요청까지 대기한다.

**개발 환경 전달·사용자 실기기 QA 전 브레이크포인트 — 2026-11-10 14:24 KST:** 사용자는 웹을 직접 병합하고 배포를 시작했다고 전달했으며 **기록만** 요청했다. 양 앱은 기존 검증된 feature에서 Development CodePush를 명시 승인했다. Office `feature/DL-17059@ef901809`와 Lab `feature/DL-17060@3632931`의 코드·PR을 그대로 두고 배포만 실행했다.

- **배포 완료:** Office `2.2.4` iOS/Android 각각 **v140**, Lab `1.0.5` iOS/Android 각각 **v38**. 네 대상 모두 업로드 성공 후 history를1회 조회하여 버전·소스 설명·라벨·활성(`isDisabled=false`)·mandatory·rollout100을 확인했다. 기존 앱별 `scripts/codepush.js dev all --mute`를 순차 실행했고 Slack은 게시하지 않았다. [배포 상세·증거·다음 순서](dentlink-unified-notification-center-delivery-2026-11-10.md#개발-환경-전달-완료--2026-11-10-1424-kst).
- **웹 구분:** 사용자 확인은 ‘병합·배포 시작’까지다. 어떤 PR/merge SHA인지 또는 서버 배포 완료·정상 동작을 독립 검증한 것으로 확대하지 않는다. GitHub Actions/개발서버를 추가 조회하거나 감시하지 않았다.
- **PR·코드:** Office Draft346→main, Lab Draft42→main의 코드/본문/상태/대상은 이번 배포에서 변경하지 않았다. 사용자가 코드를 확인했고 앱 개발자 리뷰를 받을 예정이다. 앱 소스 HEAD는 배포 전후 동일하고 양 checkout은 clean이다. 새 네이티브 빌드·스토어 제출은 없다.
- **검증 경계:** 직전 최종 코드의 양OS 화면/소속/딥링크 회귀 확인과 번들 생성 근거를 재사용했다. 이번 배포 성공은 실기기에 새 OTA가 적용됐거나 실제 FCM/APNs와 BE 읽음까지 통과했다는 뜻은 아니다. 기존 Android 라이브러리 호환 오류는 별도 후속으로 유지하며 본체 추가 개발로 다시 묶지 않는다.
- **다음 시작점:** 사용자는 웹 **개발서버**와 양 앱 **실기기**에서 확인한다. 알림함 읽음·랜딩·뒤로가기, 설정/OS 권한 복귀·소속 전환, 실제 `deliveryId` 푸시 클릭→랜딩→읽음을 중심으로 결과를 받는다. 사용자 QA/앱 개발자 리뷰 뒤 재현된 본체 문제만 이어서 처리한다. 자동 모니터링·추가 개발·PR 병합·상용 배포는 하지 않고 대기한다. 기존 로컬 창/서버는 이번 요청으로 조작하거나 종료하지 않았다.

**PR 질문 재검토·치과앱 딥링크 예외 보완 — 2026-11-10:** 사용자가 웹 공통 인증/의존성/날짜 처리와 양 앱 FCM·딥링크·권한 Provider의 영향을 질문했고, 조사 뒤 남은 수정을 반영하도록 승인했다. Office `feature/DL-17059@ef901809fffeba92b78297fe198e8a700f62f572`를 commit/push하고 [기존 Draft PR346](https://github.com/Innvoaid/dentlink-app/pull/346)에 수정·검증을 반영했다. 원격 SHA 일치·clean. Web `2635a55b0`, Lab `3632931`은 추가 결함이 확인되지 않아 코드 변경 없이 유지했다.

- **수정:** Office가 소속 목록에 없는 병원의 주문/알림함/크레딧 앱 경로를 그대로 웹 주소 뒤에 붙이던 분기를 제거했다. 기존 전환 실패 토스트와 현재 화면/소속을 유지하고 처리한 보관 링크를 정리한다. 기존 피드백의 명시적 웹 매핑과 정상 소속 이동은 보존한다. 제품 수정1파일·회귀 테스트1파일이며 native/package 변경은 없다.
- **재검토:** `PermissionProvider`의 OS 권한→서버 수신설정 자동동기화 제거는 확정 정책이며 권한 요청/FCM 토큰 등록은 유지된다. `pushReadRevision`은 읽음 대기 목록 처리 신호이고 OS 배지/미읽음 수가 아니다. 기존 채팅/밀링/일반 소속 전환도 공통 경로의 영향 범위임을 확인했으며 신규 확정 결함은 위1건이었다.
- **날짜/웹:** Clinic/Lab 웹은 기존 국가별 dateFormat과 브라우저 시간대, Office는 소속 국가 dateFormat과 기기 시간대, Lab은 user.countryCode 기반 기존 formatDate와 기기 시간대를 사용한다. 병원 timezone을 임의로 새 적용하지 않았다. Web4개 시간대 날짜경계/offset/DST/국가별 형식 등56개 확인 및 scoped 인증 테스트3개 통과. Lab 관련 lint 오류0. Admin에 이번 날짜 formatter 신규 사용처 없음.
- **최종 Office 검증:** 관련 Jest5 suites/102 tests, 변경파일 lint/format/diff-check 통과. 전체tsc는 기존6진단만 유지. 최종 코드 양OS에서 native OS URL 진입→비소속 오류 안내/웹 이동 없음, 정상 소속 알림함 진입, 렌더된 인박스 랜딩 핸들러→비소속 화면/소속 유지, Home 복귀를 확인했다. 양OS LogBox 빈 상태·Reactotron 연결, Android crash buffer 전후 동일. 임시 관찰 wrapper는 제거했고 실제 읽음/설정 저장은 실행하지 않았다. 실제 FCM/APNs 발송 검증을 대신하지 않는다.
- **현재/다음:** 기존 외부 Terminal Office Metro8081·양OS Home·Reactotron을 유지했다. 웹/IDE는 조작하지 않았다. PR 병합·CodePush·서버 배포는 아직 하지 않았으며 별도 실행 승인 경계와 기존 Android Notifee/대상 바이너리 검증 잔여는 유지한다. 상세와 이후 순서는 [배포 준비 기록](dentlink-unified-notification-center-delivery-2026-11-10.md)을 따른다.

**개발 배포 준비·PR4개·후속 분리 완료 — 2026-11-10 13:46 KST:** 사용자 승인으로 최신 기준 브랜치를 통합·검증·push하고 PR을 준비했다. 실제 배포/PR 병합은 하지 않았다. [정확한 위치·검증·배포 순서·잔여 전체](dentlink-unified-notification-center-delivery-2026-11-10.md)가 현재 준비 정본이다.

- **Web:** `feature/DL-17058@2635a55b0`에 최신 `master@bafb0b1b6` 통합. 사용자 명시 승인대로 원격 develop 삭제 후 같은 master SHA로 재생성하고 복구 bundle 보존. [PR4862→release/v1.94.0](https://github.com/Innvoaid/dentlink-client/pull/4862), [PR4863→develop](https://github.com/Innvoaid/dentlink-client/pull/4863). 두 서비스의 develop push/path 배포 조건이 최종 diff와 일치한다. 웹 배포는 사용자 진행이다.
- **Apps:** Office `feature/DL-17059@5ad23a1`, Lab `feature/DL-17060@3632931`에 최신 main 통합. [Office Draft346](https://github.com/Innvoaid/dentlink-app/pull/346)·[Lab Draft42](https://github.com/Innvoaid/dentlink-lab-app/pull/42)는 이번 사용자 예외 지시로 **main 대상**이다. Draft/DRAFT/[WIP] 조건 확인. 실제 대상 바이너리 푸시 검증은 미완이며 기본 화면 검증과 구분한다. **CodePush는 feature→Development를 별도 실행 승인 후** 진행한다.
- **검증:** Web 알림 테스트26·양서비스 전체tsc·lint 오류0, Office 관련167·Lab59 tests와 양OS JS bundle 생성 통과. 양 앱 최종 코드의 양OS 홈/알림함/설정/뒤로가기, Lab 홈 프로필 시트 정상. 이번 기본 확인에서 새 오류/종료는 관찰하지 않았으나 기존 Android 클릭 전달 오류·Lab reload 종료 원인의 해결은 아니다. 앱 기존 전체tsc 진단은 Office6/Lab5 그대로다. 사용자 지시로 **이번 E2E 실행 제외**; 기존 E2E 코드/CI를 삭제하지 않았다.
- **정리:** Jira Home3건 `[본체 외]`·ToDo, 본체 카드 실제 개발/QA·PR 상태 정렬, DL-17202 개발완료, 이메일 DL-17187 별도 진행중 유지. SP·담당자·부모 불변. Notion FE 참고의 패치 포함 등 오래된 표현을 정정하고 PM/BE 현행 배지 결정은 유지했다. 당일 프롬프트와 과거 구현을 혼동하지 않는다.
- **환경/다음:** 검증용 Lab8082는 종료하고 기존 외부 Terminal Office8081·양OS 병원앱·Reactotron 구성으로 복귀한다. 웹/IDE 창은 그대로다. 다음은 사용자의 웹 PR 병합·개발배포 및 별도 승인된 앱 Development CodePush, 이후 실제 데이터/푸시 QA다. 배포 직전 정책·Sheet·Swagger·Figma·필요한 FigJam/Jira 변경분 재대조 계획과 이메일/Android/Home3건 등 후속을 문서에 보존했다. 자동 배포·리뷰·추가 기능·감시는 시작하지 않는다.

**본체/연관 기능 경계 확정·Android 기존 호환 패치 분리 — 2026-11-10:** 사용자는 알림센터 본체와 같은 상위 Jira에 묶인 홈 연관 기능을 구분하도록 정정했다. **본체는 웹·앱 알림함/알림 설정/읽음/푸시 클릭·랜딩**이며 현재 확정된 계약 기준 독립 FE 개발은 완료, 실제 BE 발송과 서버 저장·집계의 통합 검증/QA는 별도다. **DL-17062 웹 홈 시스템 메시지, DL-17065 Office 홈 필터·최초 안내, DL-17068 Lab 홈 서포트 최근 메시지**는 카드/부모를 유지하되 별도 연관 기능으로 보고한다. 이 세 기능의 잔여를 이유로 알림센터 본체 전체가 미개발이라고 표현하지 않는다. 아래 과거 ‘Home3건 때문에 전체 미완료’ 문구는 이 기준으로 해석한다.

- **Android 분리 결정:** 이번 푸시 요구는 기존 클릭 흐름의 `deliveryId`를 읽음 REST로 보내는 JS 변경이다. 검증 중 발견한 RN/Notifee 기존 네이티브 호환 결함을 이번 기능의 필수 신규 개발/심사 조건으로 묶지 않는다. 사용자의 제외 가능성 조사 질문을 Codex가 실행 승인으로 잘못 해석해 양 앱의 `patches/native/@notifee+react-native+7.8.2.patch`를 삭제·커밋·푸시했다. 사용자가 조사만 요청했다고 정정했고, Codex는 이를 인정했다. 사용자는 이미 진행했다면 계속 정리하라고 했으며, 이후 추가 구현/배포 없이 기록·환경 정리만 마무리했다. 기존 iOS 패치, JS 읽음/랜딩, 라이브러리 버전은 유지한다.
- **제품 커밋·푸시:** Office `feature/DL-17059@9e2a1fc15b2d8cbf8872b1b9c38cca8a74997f59`, Lab `feature/DL-17060@4756446a8ef296780a70295a79a336caf987d032`. 각각 삭제1파일98줄만 커밋했고 원격SHA 일치·clean을 확인했다. Web은 `ed88f0838` 그대로다. PR·merge·배포는 하지 않았다.
- **검증/한계:** node_modules에도 남은 Android 패치를 원복하여 pristine7.8.2와 동일함을 확인하고 양 앱 Android 개발 빌드를 통과했다. 최종 APK에서 홈/알림함과 해당 네이티브 이벤트 경로를 점검했다. **deliveryId 없는 기존 형태의 OS 로컬 알림 클릭에서 양 앱 모두 기존 `createReactContext` 오류가 재현되고 Home에 머물렀다.** 이를 새 읽음 API 문제나 운영 바이너리의 장애 확정으로 확대하지 않으며 별도 결함으로 보존한다. Lab 수동 reload/디버거 재확인 중 Fabric MountingCoordinator SIGSEGV1건도 관찰했고 재실행 후 화면은 정상 표시됐지만 원인과 패치 제외와의 연관성은 미확정이다. ‘패치 제외=오류 해결/푸시 QA 통과’가 아니다.
- **배포 판단:** 이번 기능이 추가한 native/package/lock 순변경은 공통조상 대비0이다. 최신 release와의 통합·실제 배포 바이너리와 이번 JS의 호환성·신규 회귀 여부는 배포 준비 시 대조한다. 패치가 빠진 이번 JS 배포를 이 별도 결함 때문에 자동으로 새 빌드/스토어 심사와 묶지 않는다. 추후 실제 네이티브 배포 필요 시 패치를 재검토하며 이메일 작업 자체에 심사가 필수라고 미리 정하지 않는다.
- **기록/환경:** [별도 Android 호환 후속](dentlink-android-notification-compatibility-followup.md)에 재현, 원본 커밋, 복원 근거와 검증 한계를 보존했다. 사용자에게 열어둔 Office 양 기기·외부 Terminal Metro·Reactotron 구성으로 복귀하며 웹/IDE 배치를 유지한다. 다음은 승인된 개발 배포 준비 또는 실제 서버 데이터 QA이며 연관 홈 기능·이메일·네이티브 후속을 자동 재개하지 않는다.


**기공소 Home 대기 기준 정정·사용자 로컬 확인 준비 — 2026-11-10:** 사용자가 BE와 협의 중인 방향을 추가 설명하고 저장·push 후 대기를 요청했다. **Lab Home 최근 메시지는 신규 API 대기가 아니라 디자인·세부 기획 대기**로 구분한다. 기존 Dentlink Support API를 재사용해 최근 메시지1건을 조회·표시하는 방안을 우선 검토하며, 현재 별도 신규 endpoint를 요청하지 않는다. 디자인/기획 확정 후 실제 기존 응답과 대조하고 부족한 부분이 확인될 때만 보완 요청한다. 재사용 방안은 아직 확정 구현/검증 완료가 아니며, 아래 과거 잔여 설명을 이 최신 기준으로 해석한다.

- **앱 미리보기:** Office `/Users/parkjongsun/Repository/dentlink-app`·`feature/DL-17059@b939fce7f567c40639185da2d2509c35130fc7cb` clean/pull ff-only 확인 후, 같은 Office DEV/Metro8081로 iPhone17Pro iOS26.5와 Android Dentlink_API_36을 실행했다. 양 기기 Home 표시·최신 알림 service 모듈 있음/구 mock store 없음·LogBox 빈 상태를 확인했다. Android 최초 캐시 JS는 reload로 최신화했다. Lab앱을 한쪽 기기에 섞지 않았다.
- **독립 실행/디버거:** macOS Terminal의 Metro 창789(`/dev/ttys001`)과 Devices 창790(`/dev/ttys002`)을 사용한다. Metro5746→yarn5731→zsh5696→login5695→Terminal5655, emulator5933→zsh5703→login5701→Terminal5655의 소유 관계를 확인했다. 현재 PID는 재사용 보장 값이 아니며 다음 재개 시 재확인한다. Codex 종료 생존 실험은 수행하지 않았다. ADB8081/9090 reverse와 양 기기 Reactotron localhost socket readyState1, 하단 두 기기 선택 목록 펼침/Timeline을 확인했다. Terminal/시뮬/에뮬/Reactotron은 **사용자가 확인하도록 유지**한다. 기존 IDE/브라우저/계정 데이터는 변경하지 않았고 새 제품 코드·설정 파일 변경은 없다.
- **웹은 사용자 실행:** `/Users/parkjongsun/Repository/dentlink-client-notification-center`·`feature/DL-17058@ed88f08384f624f0171de9fd38cd9dffcc9ec7b2` clean. 루트의 별도 터미널에서 `pnpm dev:clinic`(localhost3000), `pnpm dev:lab`(localhost3005). 명령/포트는 실제 package script로 확인했으며 이번 요청에서 웹 서버·브라우저·IDE를 대신 실행하지 않았다.
- **다음:** 앱 환경은 켜둔 채 사용자 직접 확인과 후속 요청을 기다린다. Home 디자인·기획 또는 실제 발송 데이터가 준비되면 해당 범위부터 재개한다. 임의 추가 구현·주기 조회·PR·배포는 하지 않는다.


**양 앱 appLandingUrl 연결·검증·push — 2026-11-10:** 사용자는 API/기획 잔여를 먼저 답변하고, 확정된 `appLandingUrl` 연결 및 추가 기획·디자인 없이 가능한 FE 작업을 진행하도록 승인했다. 최신 DEV Swagger와 현재 소비 코드를 기준으로 양 앱만 수정했다. 아래 같은 날 ‘미착수’는 이 구현 이전 조사 기록이다.

- **API 개수 정정:** Jira DL-16140 댓글44913의 ‘4개’는 Office 설정·Lab 설정·Office 인박스·Lab 인박스의 **Swagger API 묶음4개**다. 실제 HTTP 작업은 각 서비스8개/총16개, 경로는 각7개다. 기본 알림센터에 필수 신규 endpoint를 더 요구할 근거는 현재 없다. 실제 발송·기존 catalog 보완과 신규 endpoint를 구분한다.
- **제품 결과:** Office `/Users/parkjongsun/Repository/dentlink-app`·`feature/DL-17059@b939fce7f567c40639185da2d2509c35130fc7cb`, Lab `/Users/parkjongsun/Repository/dentlink-lab-app`·`feature/DL-17060@2374041f28b5fcc02261205af4a3eade4caf69ef`. 양 앱 commit/push 후 원격 SHA 일치·ahead/behind0·clean 확인. Web `feature/DL-17058@ed88f0838`은 변경하지 않았다. PR·merge·배포 없음.
- **변경:** 최신 Swagger에서 생성한 `InboxNotificationDto` 선언의 `appLandingUrl?: string | null`을 기존 scoped `NotificationApi.ts` export 경계에 반영했다. 양 앱 `NotificationCenterScreen`의 목록 매핑은 `item.appLandingUrl ?? undefined`를 사용한다. 앱 주소가 null/누락이면 기존 읽음 처리만 하고 이동하지 않으며 웹용 `landingUrl`로 우회하지 않는다. Push의 `data.deeplink`·deliveryId 읽음·소속/계정 보호·OS 배지 현행·이메일 제외는 그대로다. 각 제품 변경은 생성 타입과 화면 매핑 두 파일뿐이다.
- **정적 검증:** Office 관련 기존 Jest4 suites/58개, Lab 딥링크·소속 전환 기존 Jest2 suites/30개 통과. 양 앱 변경 파일 ESLint·diff-check 통과, 독립 diff review 지적 없음. 전체 typecheck는 기존 Office6건/Lab5건 유지, 변경 파일 신규 진단 없음. Lab은 compiler host에 HEAD 파일을 공급한 비교에서도 같은5건을 확인했다. 기존 공통 Icon/Tooltip·주문/채팅 타입 오류 해결 작업으로 확대하지 않았다.
- **최종 코드 런타임:** iPhone17Pro iOS26.5와 Dentlink_API_36 Android에서 Office/Lab을 제품별로 함께 전환해 검증했다. 실제 로그인 인박스 GET은 네 조합 모두0건이었다. 따라서 REST adapter에서만 임시 목록/읽음 응답을 제공해 (1) 웹·앱 목적지가 다를 때 앱 주소 우선 (2) null (3) 키 누락 (4) 읽음 후 이동/주소 없으면 유지 (5) 뒤로가기→같은 인박스를 확인했다. Office는 Credits, Lab은 HelpCenter 실제 목적지 화면까지 열었다. Android는 실제 화면 좌표/접근성 항목 터치와 하드웨어 뒤로가기, iOS는 최종 렌더된 화면 handler·navigation stack·스크린샷으로 확인했다. 실제 FCM 발송/서버 읽음 저장 E2E나 모든 경로/권한 전수 QA로 확대하지 않는다.
- **검증 환경 정리:** Android Office 초기 실행이 예전 캐시 JS를 읽어 최신 Metro로 reload 후 위 최종 검증을 수행했다. Lab 검사 준비 중 수동 테스트 호출의 누락 config/잘못된 item 선택으로 생긴2개 오류는 임시 검사 스크립트를 고쳐 재확인했으며 제품 오류로 기록하지 않는다. 최종 네 조합 LogBox 로그는 비었고 이번 실행 구간 새 Dentlink iOS crash report·Android crash 로그는 발견하지 못했다. 기존 과거 crash 원인 미확정은 해결됐다고 바꾸지 않는다. 임시 adapter/목록 query는 제거했고 가짜 읽음 ID를 서버에 보내지 않았다. 이번에 직접 시작한 Metro8081/8082·양 앱·시뮬/에뮬은 종료, 사용자 IDE/브라우저/로그인 데이터는 유지했다. 임시 증거는 `/tmp/dentlink-notification-1110/*-proof.json`, `*-landed*.png`이며 영구 보존은 보장하지 않는다.
- **추가 작업 재검토/보류:** DL-17065 Office Home 필터/최초 안내는 정책의 웹·앱 독립 저장·재로그인 유지·MEMBER 숨김·최초1회 원칙을 인지했다. Figma2:6의 `My Orders Only`는 Orders22:4333/248:24215, LinkTalk22:5760에서 확인되며 Home 안내의 위치·문구는 확인되지 않았다. 기존 `usePersonalOrdersPreference`도 구 push preference/`pushEnable:true`에 결합돼 그대로 재사용하지 않는다. DL-17068 Lab Home 최근 메시지는 PRD#19 대상·위치/동작 미정, DL-17062 웹 Home 시스템 메시지 제외는 목록·미읽음 집계의 기존 서버 응답 처리 대조가 남는다. 명세가 부족한 부분을 임의 UI/로컬 필터로 덮지 않았다. 따라서 ‘전체 개발 완료/기획 잔여0’라고 보고하지 않는다.
- **다음 시작점:** 실제 발송 데이터가 준비되면 `appLandingUrl` 실응답→랜딩과 실제 `deliveryId` push→읽음 저장·집계를 검증한다. Home3개 잔여는 각 확정 근거에 따라 착수하며 사용자 개인 설정 상세 후속/DL-17235를 이번 배포의 무조건적 차단으로 확대하지 않는다. 이번 요청에서는 Jira·Notion·Slack·Sheet·Figma를 변경하지 않았고, 개인 기록만 최신화했다.

**잔여 API·기획·디자인 재대조 — 2026-11-10:** 사용자의 “남은 것/API가 얼마나 더 필요한지, 기획·디자인 추가가 꼭 필요한지” 질문에 읽기 전용으로 현재 코드·Jira·PRD 본문/댓글·병원 선택 Slack·DEV Swagger를 재확인했다. Jira 본인13개 상태는 개발완료10/투두3 그대로이며 제품 코드·Jira·Notion은 수정하지 않았다.

- **즉시 FE 후속 발견:** DEV `/v3/api-docs` HTTP200(984paths)의 `InboxNotificationDto`에 nullable `appLandingUrl`이 있다. 양 앱 `src/models/NotificationApi.ts`와 `NotificationCenterScreen.tsx`는 여전히 `landingUrl`만 사용한다. 생성 타입/목록 매핑/앱 랜딩을 새 필드 기준으로 대조·보완할 작업이 남았다. 명세 변경 시각 자체는 확인하지 않았으며 이번 재대조에서 발견한 차이다. 과거의 “당장 FE 추가 없음”보다 이 근거를 우선한다. 현재는 조사만 했고 연결 구현은 미착수다.
- **필수 신규 endpoint 확정 없음:** Office/Lab별7경로·8HTTP 작업(설정GET/PUT, 목록/미읽음/타소속GET, 개별/전체/푸시읽음PATCH)은 공개·연결 상태다. Office Home은 기존 `/office/orders`의 `myOrderOnly`, Lab 최근 메시지는 기존 `/lab/chats/latest`, 웹 홈 제외는 기존 chats/latest·unread-count 재사용부터 검토한다. 정책에 따른 기존 응답 보완 가능성과 신규 API 필요를 구분한다.
- **기획/디자인 잔여:** Lab 홈 최근 메시지 #19의 정확한 대상·위치·읽음/빈 상태·웹/앱 적용 범위, Office 홈 필터/최초 안내의 실제 화면·문구와 저장 연결 대조, 병원 선택 안내 문구 PM 확정이다. 기본 알림함·설정 디자인 전체를 다시 기다리는 것은 아니다. PRD 반환 최종 편집은11/9 18:50:20 KST이며 미결 표의 오래된 벨 위치·OS 조작/배지 항목은 사용자 최신 확정 기준을 되돌리지 않는다.
- **USER 설정은 별도 후속 구분:** PRD5-6 본문에는 프로필 설정/User Credit PUSH·MAIL 방향이 있지만 #20–22는 Open이다. DL-17235 현재 본문은 정책·와이어프레임 후속 및11.23 이후 연내 대응 가능성을 기록한다. 따라서 개인 설정 세부화를 이번 배포의 무조건적 차단 사항으로 확대하지 않는다. 기존 settings의 `view.user`/`setting.user`가 이미 있어 새 endpoint부터 요구하지 않는다.
- **BE 남은 확인은 실제 데이터·기존 응답 중심:** 실제 deliveryId 발송→읽음 저장/권한·집계 QA, 기존 catalog의 Credits MAIL·CASE_PREFERENCE 정책 대조. catalog 값은11/9 실조회 근거이며 이번에는 실계정으로 재조회하지 않았다. 배지 현행 유지·이메일 별도·삭제UI 제외 결정을 유지한다. 다음 승인 시 양 앱 appLandingUrl 연결부터 진행하고 Home 작업은 확정 기준/기존 API를 확인해 이어간다.

**Jira 제목·본문 실제 범위 최종 정렬 — 2026-11-09:** 사용자의 “투두3개 제목/내용을 실제에 맞추고 개발완료도 맞추라”는 요청으로 본인13개를 갱신·재조회했다. **개발완료10 / 투두3 / 진행 중0**은 그대로이며 SP·담당자·부모13개도 전후 동일하다. [전체 현재 제목·상태·잔여 근거](dentlink-unified-notification-center-jira-closeout-2026-11-09.md).

- **투두는 남은 기능만 명시:** DL-17062 웹 홈 링크톡 목록의 제외 대상 시스템 메시지 처리, DL-17065 Office 앱 홈 ‘나의 주문만 보기’ 필터·최초 안내 추가, DL-17068 Lab 앱 홈 최근 메시지1건 표시·대화 이동 추가. 이미 완료된 웹 병원 선택·전환·랜딩은 DL-17058 범위에 모았으며 SP를 이동하거나 새로 산정하지 않았다.
- **개발완료는 실제 구현에 맞춤:** 공통 헤더 진입·목록/읽음 REST·설정 조회/저장·OS 안내/복귀·소속 전환/랜딩·deliveryId 푸시 읽음을 각 제품 카드에 기재했다. OS OFF 배너는 상시 표시/자동팝업만 기기1회라는 최신 기준으로 본문을 정정했다. 실제 발송 E2E·iOS 권한 실기기·Android native 패치 재빌드·QA/배포 경계는 남겼다.
- **정책 재확인:** Office 홈 필터의 웹/앱 독립 저장·재로그인 유지·MEMBER 토글 숨김·앱 최초1회 안내는 PRD에 이미 명시돼 있다. 실제 연결과 기본값/저장 단위·화면/문구는 착수 때 대조한다. Lab 최근 메시지의 세부 범위는 PRD #19 미결이다. 새 코드 구현은 시작하지 않았다.
- **변경 범위:** Jira13개 제목/본문과 개인 기록만 수정했다. 상태·SP·기존 댓글·상위/타인 카드·별도DL-17202·Notion·제품 코드는 건드리지 않았다. 개인 컨텍스트 commit/push 후 다음 요청까지 대기한다.

**Jira 상태 의미 사용자 정정·반영 — 2026-11-09:** 사용자는 **남은 것/미착수=투두, 실제 작업 중=진행 중, 불필요해진 것=완료, 작업된 것=개발완료**로 지정했다. 공통 AI_WORKFLOW에 저장하고 본인13개에 반영했다. 기존 완료17048/17057도 요청된 작업이 끝난 카드이므로 Ready for Deploy, ON HOLD였던17062/17065/17068은 해야 할 일로 전환했다. **현재 개발완료10 / 투두3 / 진행 중0 / 불필요 완료0 / ON HOLD0**이며 각 SP·담당자·부모 유지와 실제 상태를 재조회 확인했다. 아래 과거 완료2·개발완료8·ON HOLD3은 이전 정리 이력이다.

- **전체 개발 완료 아님:**17065 Office Home My Orders·최초 안내와17068 Lab Home 최근 메시지는 신규 기능 미착수/기준 확인 잔여,17062는 이미 완료된 병원 선택·랜딩 외 Home 메시지 연계/문구 잔여다. 불필요한 카드 전체로 확정된 것은 없어 완료로 닫지 않았다. PRD 최신 응답에서도 Home My Orders/최초1회 안내 및 Lab 최근 메시지 요구가 남아 있음을 확인했다. 미정/미착수를 ‘할 일 없음’으로 숨기지 않으며 이번 상태 정리는 새 코드 구현 승인이 아니다.
- **범위/기록:** Jira 상태5개만 추가 변경, SP/제목/본문/기존 댓글·상위/타인 카드는 유지. 실제 발송 QA·Android native patch 적용/배포 조건은 그대로다. 공통 상태 규칙과 개인 정본을 commit/push하고 추가 요청을 기다린다.

**사용자 최종 보고 기준 승인·대기 — 2026-11-09:** 사용자는 ‘요청·작업 / 결과’ 표를 앞으로의 보고 방식으로 승인하고, **오늘 준 프롬프트를 빠짐없이 대조하되 오늘 요청하지 않은 작업은 넣지 말 것**을 재강조했다. 중간 추가 요청도 포함하며 커밋 날짜·누적 이력으로 범위를 정하지 않는다. 이 기준은 공통 SESSION_WORKFLOW에 반영·push됐다. 최종 당일 목록은 BE 명세/API 연결, APP 랜딩·시트 확인, 배지 결정, 병원 선택 디자인, 푸시 읽음, 검증 중 발견한 Android 클릭 오류 수정, Jira 정리, 마무리 기록이다. 기존 크레딧·청구서 보완은 이 보고에서 제외한다. 요청 처리와 기록을 마쳤으며 **사용자의 새 요청·기획/BE 확정 전까지 대기**한다. 기존 실발송 QA·Android native 전달 조건·보류 정책은 그대로 남기고 코드/문서/외부 서비스의 추가 변경이나 자동 조회를 시작하지 않는다.

**당일 보고 기준 정정 — 2026-11-09:** 사용자의 ‘오늘 시킨 것/작업 결과’는 **오늘 준 프롬프트 기준**이며 커밋 일자나 누적 작업 기준이 아니다. 크레딧·청구서 보완을 보고에서 빼면서 오늘 명시적으로 요청한 API·랜딩·시트 작업까지 제외한 후속 정정도 잘못이었다. 사용자는 오늘 API 링크도 제공했다고 다시 지적했다. [Jira44913](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=44913) 명세 확인 및 ‘명세가 나온 API는 웹·병원앱·기공소앱 모두 연결’ 요청, 이후 랜딩/시트·푸시 읽음·OS 배지 안건은 당일 요청 목록에 포함한다. 이들과 병원 선택 디자인, 발견한 Android 클릭 오류 수정, Jira·commit/push·개인 기록은 처리 완료다. 초기 크레딧·청구서 보완은 이번 당일 요청 보고에서 제외하되 실제 수행 이력은 보존한다. 기존 정책 대기·실발송 QA·Android native 전달 조건은 완료로 확대하지 않는다.

**Jira 현재 작업 정합성·당일 마감 정리 — 2026-11-09:** 사용자 요청으로 DL-16140 하위 Frankie 담당13개를 실제 구현/검증·남은 정책과 대조했다. UX 완료1개는 유지, 나머지12개 제목·정의·진행 댓글/상태를 정리했다. **완료2 / 개발 완료(Ready for Deploy)8 / ON HOLD3**, 각 SP·담당자·부모 유지와 원격 본문/상태를 재조회 확인했다. 불필요한 카드 전체는 없어 보관/삭제하지 않았으며 Lab My Orders의 제외 확정만 범위에서 제거했다. [카드별 결과·오늘 요청/처리·다음 시작점](dentlink-unified-notification-center-jira-closeout-2026-11-09.md).

- **보류 카드:** DL-17062는 이미 완료한 웹 전환/랜딩 외 Home LinkTalk 정책·미정 문구, DL-17065는 Office Home My Orders/최초 안내의 저장·초기화 기준, DL-17068은 Lab 최근 메시지·Support/시스템 메시지 적용 범위다. 초기 카드의 미정 범위를 숨기지 않고 남긴 것이며 알림 본체를 다시 미구현으로 되돌리지 않는다.
- **완료와 한계:** 공개 REST·양 앱 푸시 읽음·최신 병원 선택 UI는 구현/검증/push 완료. 실제 BE 발송/서버 읽음 E2E, iOS 권한 실기기 및 실제 역할/집계 QA와 Android native patch 배포 포함은 별도다. Ready for Deploy는 Jira의 ‘요구사항에 대해 개발 완료’ 전이이며 PR/QA/배포 완료나 배포 허가는 아니다.
- **경계:** 상위/다른 담당자 카드·별도DL-17202·Notion·Slack·Sheet·제품 코드/런타임은 이번 정리에서 변경하지 않았다. 3제품 HEAD/clean/upstream0·0은 직전 완료 기록과 일치한다. 현재 독립 FE 추가 구현은 없으며 정책/실발송 자료 또는 사용자 재요청 시 이어간다.


**푸시 클릭 읽음 연결·Android 클릭 오류 수정 완료 — 2026-11-09:** 사용자의 ‘확정 기준으로 남은 FE 작업이 있으면 진행’ 요청에 따라 Office `feature/DL-17059@676e7fc6e87783dd6c8dbcef0fbe56600084c0b9`, Lab `feature/DL-17060@f9ca872b147a1c1ec1faf6320d40d2c9c39588fc`를 구현·검증·push했다. 원격 SHA 일치·clean. Web은 `ed88f083` 그대로다. **PR·merge·배포 없음.** [구현·검증·배포 경계 상세](dentlink-unified-notification-center-push-read-2026-11-09.md).

- **완료:** 확정된 `data.deliveryId`를 FCM/Notifee 클릭에서 보관해 로그인·앱 준비 후 기존 `/office|lab/notifications/inbox/read/push`에 보낸다. URL 이동과 읽음 식별을 분리하고 중복/같은URL 다른ID·로그인 전 클릭·계정 변경·실패 후 재클릭을 처리했다. 배지 새 푸시 수·PATCH0·LinkTalk 포함은 유지했다. 이미 확정된 PM·BE 계약을 다시 질문하지 않는다.
- **검증:** 두 앱×iOS/Android callback/제어 응답 검증, 기존 Office54/Lab22 tests, lint 오류0 통과. Android는 시스템 알림창 직접 탭→요청1회→인박스 및 프로세스 종료 후 클릭 재진입까지 확인했다. 새 iOS crash report0/Android crash buffer 전후 동일. 실제 BE 발송과 서버 읽음 저장 E2E는 별도다.
- **추가 수정/중요:** 실제 Android 클릭 검사에서 RN0.82.1/Notifee7.8.2의 legacy ReactInstanceManager 오류가 두 앱에 재현돼 `patches/native`에 최소 ReactHost 호환 패치를 적용했다. 두 앱 Android native 개발 빌드·직접 클릭 재검증 PASS. **이 패치의 적용에는 Android 네이티브 재빌드가 필요하며 CodePush만으로 반영되지 않는다.** iOS native 변경은 없고 운영 바이너리 동일 오류 재현까지 확인한 것은 아니다. 과거 ‘네이티브 변경/심사 불필요’ 결론을 새 패치에 그대로 적용하지 않는다.
- **남음/다음:** 확정 범위의 독립 FE 구현 잔여는 더 찾지 못했다. 실제 BE 발송 데이터로 서버 읽음/다른 소속 집계를 검증하고 배포 시 Android 패치 포함 방식을 확인한다. 미정 문구/설정, iOS 권한 실기기 QA, 별도 View/PDF·이메일·배지 개선은 기존 경계를 유지한다. Notion 공유용 결정표는 보존하면서 과거 추천/대기 문구와 FE 구현 결과를 정리했다.


**11.23 배포 배지 정책 확정·푸시 payload 공유 — 2026-11-09:** 사용자가 회의 결과를 전달하고 [DL-16140 댓글44950](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=44950)에 게시했다. 댓글(18:30:46 KST)과 사용자가 직접 갱신한 [PM·BE 공유용 표](https://app.notion.com/p/413ce072e82f81968f43c0563590b495)를 읽기 전용으로 확인했다. 아래 과거의 ‘배지 정책 결정 대기’ 및 FE 미읽음 추천안보다 이 결정을 우선한다.

- **이번 배포:** OS 배지는 새 푸시 수, 로그인/앱 복귀 시0 초기화 유지, LinkTalk 포함, 다른 소속 포함, 신규 미읽음 숫자 payload 추가 없음. `PATCH /app/users/own/devices/badge-count {badgeCount:0}`를 unread GET으로 바꾸거나 읽음마다 -1 하지 않는다. 현행 유지 지시를 기존 네이티브/APNs·SDK 필드 삭제나 변경 허가로 해석하지 않는다.
- **신규 범위 구분:** Jira는 다른 소속 포함을 **‘신규(다른 소속 포함)’**으로 적었다. 서버의 기존 집계가 이미 이를 충족한다고 단정하지 않는다. LinkTalk·다른 소속 집계의 서버 적용은 별도이며 FE에서 인박스/채팅 수를 임의 합산하지 않는다.
- **푸시 전달 기준:** 사용자가 `data: {deeplink:"dentlink://order/1409/7000012592",deliveryId:"5521"}`를 공유했다. `deeplink`는 이동, `deliveryId`는 기존 `PATCH /office/notifications/inbox/read/push` 또는 `/lab/notifications/inbox/read/push`의 `{deliveryId:5521}` 요청에 사용한다. Lab의 앱 scheme은 `dentlink-lab://`를 유지한다. 이 전달 형식을 구현 기준으로 삼되 실제 BE 발송·수신 검증 완료와 구분한다. 새 클릭 이력 API나 분석 이벤트는 추가하지 않는다.
- **현재 코드 대조:** Office `feature/DL-17059@8887a90`, Lab `feature/DL-17060@8d2f71b`, 모두 clean·로컬 upstream0/0. 두 앱 모두 배지 PATCH0 유지. 푸시 읽음 서비스/DTO는 있으나 FCM/Notifee 클릭·로그인 전 보관은 URL 중심이어서 실제 `deliveryId` 읽음 호출은 **아직 미연결**이다. 이번 턴에는 제품 코드·기기·서버를 변경하지 않았다.
- **다음 작업:** 위 payload의 ID를 클릭→로그인 준비→읽음 호출까지 보존하고 URL 이동 중복 방지와 발송ID별 읽음 중복 방지를 구분한다. 기존 랜딩·소속 확인, 실패 시 정상 랜딩 유지, 성공 후 인박스 갱신을 검증한다. OS 배지 정책 변경과 섞지 않으며 실발송 E2E는 별도 확인한다.
- **후속 개선으로 보관:** 실제 미읽음 수 / LinkTalk 포함 우선(불가 시 현재 푸시 발송 건 범위 검토) / 현재 소속 / 푸시 숫자 포함. 이번 배포 구현 범위가 아니며 기존 FE 추천의 ‘전체 소속·LinkTalk 제외’를 확정안으로 재사용하지 않는다. 실시간 동기화·이메일 작업 제외는 유지한다.
- **기록 경계:** 사용자의 Jira 댓글·Notion 표는 변경하지 않았다. 개인 체크포인트와 [상세 배지 기록](dentlink-unified-notification-center-api-badge-review-2026-11-09.md)만 최신화한다. 공유용/FE용의 회의 전 설명은 최신 결정으로 보지 않는다. PR·배포 없음.

**치과 선택 디자인 통일 구현·검증·푸시 완료 — 2026-11-09:** 아래 사전 확인 뒤 사용자가 웹·치과앱의 일반 병원 선택과 알림 병원 선택을 함께 구현하고 검증·commit/push·메모리까지 완료하도록 승인했다. Web `feature/DL-17058@ed88f08384f624f0171de9fd38cd9dffcc9ec7b2`, Office `feature/DL-17059@8887a90bd163f85498f1d7afca592c92126a8f64`를 원격 SHA 일치·clean으로 확인했다. **PR·merge·배포는 하지 않았다.** [변경 범위와 최종 실행 검증](dentlink-unified-notification-center-office-selection-2026-11-09.md).

- **반영:** 현재 소속 회색 카드, 병원 아이콘·이름/주소·다른 소속 행·화살표·미읽음 표시를 정렬했다. 웹은 현재 카드+목록 본문이 함께 스크롤되고 제목/닫기/일반 Add New Office는 고정된다. 치과앱은 현재 카드→권한별 Payment Method→다른 소속 순서이며 상단은 고정하고 목록만 일반 최대450/알림 최대500 내에서 스크롤한다. 작은 화면의 가용 높이도 함께 제한한다. 긴 이름/주소는 줄바꿈, 단일 소속은 빈 목록 제목/영역 제거. 공통 행 표시를 재사용하며 새 API·기기 배지 정책은 추가하지 않았다.
- **기능 보존/추가 수정:** 기존 소속 조회·활성화·실패/중복 방지·일반/알림 토스트·알림 재열기와 Payment OWNER/PAYMENT_MANAGER 권한을 유지했다. 실제 앱 재진입 검증에서 초기 소속 ref가 전환 이후에도 예전 병원을 현재 카드로 표시하는 문제를 재현해 제거했다. 실제 활성 소속을 따라 현재/다른 목록이 같이 갱신되며 양 OS에서86→145→86 전환/재오픈을 확인했다. **알림 제목·안내 문구는 PM 미확정이므로 기존 문구 유지**, 일반 Change Office는 확정된 일반 시안을 적용했다.
- **검증:** 웹 desktop/mobile 일반·알림 렌더/스크롤·닫기·Add New Office 및 실제 활성화 API 전환·원복 통과. Clinic/Lab/Admin 타입검사, 기존 알림 회귀9개, 수정 파일 lint/push hook 통과. Office는 iOS/Android 같은 DEV checkout/Metro의 최종 코드로 일반/알림 전환·재진입·Payment 진입, 상단 고정/하단 스크롤, 긴 문구·미읽음 배지, 권한별 표시/단일 소속, 작은 Android 화면 높이를 확인했다. 실제 other-unread API는0건이므로 **미읽음·권한별·단일 소속 조건은 임시 런타임 fixture 검증**이며 실제 집계/비OWNER 서버권한 QA로 확대하지 않는다. fixture·소속·화면 크기를 원복했다. 신규 iOS crash report 없음, Android crash 로그 전후 동일.
- **기존 제한/다음:** Office 전체 tsc의 기존6진단과 웹 i18n의 기존 로그인key/locale stale는 그대로이며 변경 파일 신규 타입/lint 오류는 없다. Lab 앱·Lab 홈 선택 UI는 변경하지 않았고 공유 웹 Lab 모달은 기존 분기 표시/닫기만 회귀 확인했다. 이번 승인 범위의 남은 코드 작업은 없다. 다음은 PM 알림 문구 확정 또는 별도 BE/배지 결정 수신 시 해당 범위만 대응한다. 배지 안건은 계속 대기하며 이메일/다른 제품 범위를 재개하지 않는다.

**치과 선택 모달 디자인 변경 사전 확인 — 2026-11-09:** 사용자가 배지 안건을 대기하고 [디자이너 Slack 스레드](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1794211574467219)의 기존 치과 선택+알림 치과 선택 UI 통일을 우선 확인하도록 요청했다. [Figma WF 페이지](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4?node-id=490-25079)를 실제 프레임·주석·스크린샷과 현재 Web/Office/Lab 코드로 읽기 전용 대조했다. **이번 턴은 확인만 했으며 제품 코드/브랜치/서버/기기/외부 문서를 변경하지 않았다.**

- **최신 요구와 확정 구분:** Slack17:07 시안공유,17:24 알림 모달 문구 PM 검토 요청,17:28 PM은 내일 검토 예정,17:37 디자이너는 일반/알림 형태 통일과 상단 병원 영역에 동의했다. 스크롤 상세는 구두 설명 예정이었고 사용자가 이 대화에서 직접 보완: 앱 일반 선택은 Payment Method가 있어 상단 고정/다른 병원 목록만 스크롤, 앱 알림도 같은 구조; 웹은 현재 병원+다른 병원 본문이 함께 스크롤. Slack의 ‘최근 병원’은 Figma `Current Dental Clinic Name`/주석 ‘현재 병원’과 현재코드의 활성 소속으로 해석하며 방문이력 기능을 새로 만들지 않는다.
- **Figma 확인:** 일반 선택 section490:26325, 알림 선택491:32113. 앱 일반490:28447(짧은목록),491:29068/491:29470(max 상단/하단); 앱 알림491:34596/491:35352; PC 일반491:29327/491:29592, 알림494:36563/494:36719; 모바일웹 일반491:31330/491:31625, 알림494:37112/494:37202. 링크는 PAGE여서 최초 get_design_context는 nothing selected였지만 metadata/use_figma로 자식 위치를 찾고 실제 frame context/screenshots로 확인했다. 앱 알림 큰 프레임 sparse 응답은 현재 카드491:34632/행491:34644 고품질 context 및 전체스크린샷으로 보완했다. 디자인 내용/댓글은 쓰기 하지 않았다.
- **스타일/치수:** 현재 병원은 상단 회색(#F9F9F9)·radius12 카드, 보라색16bold 이름/12medium 주소,40px 아이콘박스/20px 병원아이콘. 다른 병원 행은 병원아이콘 제거·20px 오른쪽화살표·padding12·이름16bold/주소12medium, 긴 이름/주소는 말줄임 없이 여러줄. 알림은 병원명 옆 미읽음 count를 추가. 앱은 한 외곽 박스 안 행 구분선, 웹은8px간격 개별 radius12 카드로 표현한다. 앱 일반 다른병원목록 max450px(491:31969), 앱 알림 목록 max500px(493:36107), 모바일웹 sheet max90dvh(491:31999/494:37336), PC MAX HEIGHT 시안은 높이600/폭480. 작은 화면에서는 기존 safe area/가용 높이 한도를 함께 고려한다.
- **일반 선택 기능:** 앱 Payment Method를 현재병원 아래·다른병원목록 위로 이동하고 타이틀/카드아이콘/화살표를 변경한다. 기존 OWNER/PAYMENT_MANAGER 노출권한과 웹 Add New Office/기존소속전환 동작을 보존한다. 현재 카드에는 시안상 count/이동 화살표가 없으며 새 미읽음 집계를 임의 추가하지 않는다. 알림 타이틀 `Unread at Other Offices`, 섹션 `Unread Notifications`는 현재 시안이나 PM문구검토 전 상태를 구분한다. 무관한 Org/그래프 주석의 복사 잔존은 이 변경요구로 채택하지 않는다.
- **현재 코드 차이:** Web Clinic `clinic/src/components/Office/OfficeSelectListModal.tsx`/`OfficeSelectListItem.tsx`는 현재소속을 첫행에 넣되 현재주소를 전달하지 않고 desktop max550·기존아이콘/여백을 사용한다. `shared/ui/src/NotificationUI/NotificationEmployersModal.tsx`에는 현재소속 prop/카드가 없으며 제목/안내도 본문스크롤에 들어간다. 새 현재소속 표시 데이터와 같은 row스타일이 필요하다. 양쪽은 기존 `GET /office/users/own/employee?type=activate`를 사용하므로 이번 디자인 때문에 새 API는 필요 없다.
- **Office 앱 차이:** `src/features/common/components/EmployeeSelectList.tsx`는 현재행고정+다른목록 max320 scroll, `EmployeeSelectBottomSheet.tsx`의 Payment는 목록 아래다. `src/features/notifications/components/NotificationOfficeSelectSheet.tsx`는 title/hint를 FlatList header에 넣어 함께스크롤하고 현재소속을 제외한다. 새 상단카드/Payment순서/하단스크롤/450·500 제한과 행스타일 보완 필요. 기존 query·활성화·전환중중복방지·실패토스트는 재사용하며 전역 BottomSheet 기본값을 무작정 바꾸지 않는다.
- **Lab 경계:** Lab 웹 일반선택은 `lab/src/components/LabSwitch/LabSwitchModal.tsx`의 anchored224px메뉴, Lab 앱 홈은 `HomeProfileBottomSheet`(소속/계정/밀링,85%높이)로 Office와 다르다. Lab의 `EmployeeSelectList`는 Home이 아니라 NoAccess 경로 소비다. 공유 Web 알림모달과 Lab 알림 선택 영향은 확인하되 치과 시안을 근거로 기존 기공소 홈 UI/밀링까지 교체하지 않는다.
- **Git/다음:** Web8b9cd986c(feature/DL-17058), Officebc2f5a9(feature/DL-17059), Lab8d2f71b(feature/DL-17060), 각 clean/local upstream0·0. fetch/pull/코드실행은 하지 않았으며 다른 활성 작성자 유무를 Git만으로 단정하지 않는다. 후속 구현 시 정확한 작업범위/작성상태 확인 후 현재카드/행→웹스크롤→앱Payment/스크롤→긴텍스트·빈다른소속·전환·Payment권한·양OS검증 순서. 배지 정책·푸시계약 대기는 그대로 유지한다.

**OS 앱 아이콘 숫자 안건3 · 회의 전 문서 정리 완료 — 2026-11-09:** [대문](https://app.notion.com/p/413ce072e82f814eaf0ed235193ffe5f) 아래의 [PM·BE 공유용](https://app.notion.com/p/413ce072e82f81968f43c0563590b495)과 [FE 참고용](https://app.notion.com/p/413ce072e82f814b917ec5868f047420)을 사용자 최신 요청에 따라 다시 정리했다. 공유용은 선택·결과·사례 중심 약2.2천자, FE용은 현재 코드·기존 API 재사용·payload·연결/검증 중심 약5.4천자로 축약했다. 기존 페이지/공유 주소와 대문 구조를 유지했다.

- **빠뜨리지 않을 독립 결정:** (1) 새 푸시 수 유지/실제 미읽음 전환 (2) **LinkTalk 미읽음 포함 여부** (3) 현재/전체 소속과 개인1회 집계 (4) 푸시 숫자 포함/제외. LinkTalk를 일반 주의사항이나 집계 범위 문구에만 묻어두지 말라는 사용자 정정을 명시적으로 반영했다. 모두 결정 대기이며 배지 코드 미변경.
- **선택별 차이:** 푸시에 숫자를 넣으면 종료 상태 갱신 가능·역순 오차 허용, 빼면 해당 숫자 덮어쓰기를 피하는 대신 다음 조회까지 이전값/0 유지. **푸시 숫자 제외와 현재 PATCH0 유지가 같은 선택은 아니다.** 인박스만 집계하면 LinkTalk 푸시에도 숫자0일 수 있지만 다른 인박스 미읽음5를 임의0으로 지우면 안 된다. Android 활성 알림/런처 표시 한계도 구분한다.
- **현행/계약:** 양 앱 로그인/foreground에서 `PATCH /app/users/own/devices/badge-count {badgeCount:0}` 뒤 iOS setter0, Android Notifee setter는 no-op. 서버 숫자가 푸시 수라는 것은 사용자 전달 BE 설명이다. 실제 미읽음을 채택하면 서버 읽음 정본+GET 재조회로 연결하며 새 API를 먼저 요구하지 않는다. `data.unreadCount`는 선택적 앱 데이터, iOS 자동 배지는 최종 APNs `aps.badge`라는 차이를 FE용 예시에 반영했다. 빈 문자열은 예시로 쓰지 않으며 이는 새 확정 BE 계약이 아니다.
- **Jira:** DL-16140 댓글44945는 현 공유용 링크와 일치,44941은 deliveryId 요청 후 BE 답변 전임을 확인했다. 상위 댓글은 수정/추가하지 않았다. 사용자 소유 공통 설계 카드 [DL-17057 댓글44948](https://innovaid.atlassian.net/browse/DL-17057?focusedCommentId=44948)에 완료/대기·문서 링크를 기록하고 진행 중을 유지했다. 다른 사람 카드/상태 변경 없음.
- **개발 상태:** Web `feature/DL-17058@8b9cd986c`, Office `feature/DL-17059@bc2f5a9`, Lab `feature/DL-17060@8d2f71b`는 최신 읽기 전용 점검에서 clean/local upstream0·0. 확정 REST·랜딩 선행 구현은 완료했지만, 실제 푸시 클릭 readPush는 미연결이며 발송 데이터 기반 최종 검증도 남는다. 현재 계약에서 필수로 추가할 독립 FE 작업은 발견하지 않았다. ‘모든 기능·최종 QA 완료’로 확대하지 않는다.
- **회의용 FE 추천 추가(미확정):** 사용자 요청으로 공유용 ‘결정할 사항’ 표 아래에 추천과 감수할 차이를 추가했다. 개인1회+해당 앱에서 접근 가능한 전체 소속의 인박스 미읽음, 이번 집계에서는 LinkTalk 제외, 푸시에 절대 미읽음 수 포함+앱 GET 보정을 제안한다. LinkTalk 푸시에도 배지0, 현재 인박스보다 큰 전체 합계, 역순/웹 읽음 후 지연, Android 표시 차이가 감수 대상이다. 중복 차감/다른 미읽음 삭제는 감수 대상이 아니다. 기존 API 전체 집계 가능성과 PATCH0/SDK/푸시 충돌 확인을 FE용에도 명시했다. 사용자 최종 정책 선택이나 구현 승인은 아니며 기존 회의 결과 대기를 유지한다.
- **최종 설명 정정·대기 확정:** 공유용의 모호한 ‘인박스 읽음과 별개입니다’를 ‘알림을 하나씩 읽을 때마다1씩 줄이지 않습니다’로 교체했다. ‘푸시가 쌓이며1→2→3 증가 → 앱 실행/복귀 시0 초기화, 인박스 미읽음이 남아 있어도0’ 예시와 초기화 시점을 명시했고 사용자가 이해를 확인했다. 이는 기존 동작 설명을 고친 것으로 정책/코드 변경이 아니다. 사용자는 PM·BE 회의 후 배지 결정을 전달하기로 했으며 추가 작업·자동 조회 없이 대기한다. Notion/Jira 추가 정리 요청의 미완료 사항은 없다.
- **다음 시작점:** 사용자가 회의 후 배지4가지 결정과 BE의 실제 deliveryId payload를 전달하면 기존 API로 가능한지 먼저 대조하고 연결·실제 FCM/양OS 검증을 진행한다. 현재는 대기. 제품 코드·서버·디바이스·Sheet·Slack·PR·배포 변경 없음. [상세 논의/이번 정리](dentlink-unified-notification-center-api-badge-review-2026-11-09.md#후속--회의-전-공유용fe용-재정리와-jira-정합성)를 이어 사용한다.

**PM 시트 반영·편집 권한 실확인 — 2026-11-09 15:36 KST:** 사용자 요청으로 DL-16140 댓글44940과 실제 Google Drive/Sheets를 읽기 전용 대조했다. 연결 계정 `jongsun@dentlink.app`과 동일 계정의 파일 권한 `writer`를 확인했다. ‘전체 알림(PM)’(gid614410508) P열에서 댓글44939 요청 대상 **62셀 전부 기대값 일치**, 누락/오반영0. Lab scheme34셀 및 개별 주소 보완·Credits/Statements·인박스 주소·P175 `밀링센터는 일단 보류`까지 반영됐다. 이전 댓글 전용/403 상태는 해소됐으며 쓰기 시험이나 시트 수정은 하지 않았다.

- 안건1은 BE 전달 댓글44935 및 PM 실제 시트 반영까지 완료. 인박스 URL FE 구현은 직전 제품 commit 유지.
- 안건2는 deliveryId 전달 요청 댓글44941을 실제 확인했으며 BE의 payload 필드/예시 답변 대기. 푸시 클릭 읽음 연결은 아직 미구현.
- 안건3 OS 배지는 현 PATCH0 구조·iOS/Android 차이·서버 unread GET 방향을 설명한 논의 단계다. 채팅 포함 등 집계 범위와 발송 배지 일치 기준은 미확정이며 코드 변경 없음.


**인박스 딥링크 연결·검증·push 완료 — 2026-11-09 14:58 KST:** 사용자가 PM 문안의 ‘인박스 URL 추후 기입’ 대신 FE 연결을 먼저 처리하도록 승인했다. Office `feature/DL-17059@bc2f5a9e3676461c93be90094abf2e834e353c77`, Lab `feature/DL-17060@8d2f71bef4e03c66e58727b2bb6338d3bd2806ad` commit/push·원격 HEAD 일치·clean 확인. `dentlink://notifications`, `dentlink-lab://notifications` 및 선택적 `?employerId=...`를 기존 로그인 준비·소속 전환·화면 이동 흐름에 연결했다. 같은 인박스 자기 랜딩은 화면을 중복 생성하지 않으며 다른 소속이면 새 소속 인박스 한 개를 유지한다. 동일 경로 중복 방지에서도 대상 소속을 구분한다.

- **검증:** 양 앱×iOS/Android 실제 OS URL 진입·종료 후 재진입·Home 복귀·소속 없는 링크의 현재 문맥 유지·자기 랜딩 중복 없음. Office는 실제 소속86→145→86, Lab은 소속85 유지/미소속 ID 거절까지 확인. Office 관련 Jest42, Lab 기존 관련56 통과; lint/diff-check 통과, 전체 tsc는 기존 Office6/Lab5 오류 유지. 새 Dentlink 앱 crash report 없음. 실제 FCM 발송/로그아웃 후 재로그인 E2E 완료로 확대하지 않는다.
- **PM 문안:** 모든 수정 요청을 `셀: 기존 값 → 변경 값`으로 통일하고 기존 값이 다른 P65/P66와 P101은 분리한다. P142/P146은 `알림 인박스 오픈 → dentlink://notifications`, P148/P150은 `알림 인박스 오픈 → dentlink://notifications?employerId=${employerId}`로 실제 URI 제공. P175는 `공란 → 확인 필요` 유지. 시트는 PM 소유이며 직접 수정/외부 게시하지 않는다.
- **경계/다음:** Web·이메일·native 등록·푸시 읽음 payload·OS badge 계약은 변경하지 않았다. PR/merge/배포 없음. PM 전달문 제공 후 기존 안건2(푸시 읽음 값 예시)·3(OS badge) 논의를 사용자와 이어간다. 세부 실행 근거는 [API·랜딩 후속 기록](dentlink-unified-notification-center-api-integration-2026-11-09.md) 참조.


**기존 App 랜딩 대조 완료·PM 수정 요청 준비 — 2026-11-09:** 사용자의 BE 공유 댓글44930을 확인하고 최신 PM 시트 NOTIFICATION/PUSH115행(Office67/Lab48)을 현재 코드·순수 URL 파서·화면 소비와 대조했다. 신규 Credits/Statements 외에도 Office 주문 소속 ID(P65/P66/P101), 배송 경로(P120/P121), Lab scheme34셀·P13 수신 소속·P172 서포트·P176:P183 밀링 완전 주소를 보완해야 한다. 밀링 접수 P175 앱 공란은 목적지 확인 대상으로만 남겼다. 기존 주소 전체가 수정 불필요하다는 뜻이 아님을 바로잡았으며 [행별 결과](dentlink-unified-notification-center-api-integration-2026-11-09.md)에 보존했다. 시트 수정은 PM에게 요청할 문안만 제공하고 제품 코드/기기/서버는 변경하지 않았다. 실제 발송 E2E 검증으로 확대하지 않는다.

**랜딩 안건 1·시트 반영 대기 — 2026-11-09:** 인박스/푸시/향후 이메일의 최종 앱 목적지 URL은 재사용 가능하되 이메일 HTTPS 진입·앱 열기는 별도임을 정리했다. Airbridge 발급은 커스텀 스킴 딥링크의 필수 조건이 아니다. 사용자 승인으로 현재 Office Credits/Statements 주소와 인박스 URL 연결 예정 표시를 시트에 기록하려 했으나 연결 계정의 댓글 전용 권한으로 Google API403이 반환되어 **시트 변경은 적용되지 않았다**. 주소/대상13셀/기입 대기안과 기존 목적지 변경 확인 경계는 [REST·랜딩 후속 기록](dentlink-unified-notification-center-api-integration-2026-11-09.md)에 보관한다. 제품 코드·이메일·푸시 읽음·배지는 이번 후속에서 변경하지 않았다.

**신규 알림 REST 연결·검증·제품 push 완료 — 2026-11-09:** 사용자 승인으로 확정 명세를 Web/Office/Lab에 연결했다. 아래 같은 날짜의 ‘API 조사·미연결’ 기록은 이 구현 전 시점이다.

- **완료:** Web `feature/DL-17058@8b9cd986c`, Office `feature/DL-17059@c18673e`, Lab `feature/DL-17060@c516f3c` commit/push·원격 HEAD 일치·clean 확인. 설정 GET/PUT, 목록·현재/다른 소속 미읽음, 개별/전체 읽음 연결과 mock 제거, OS/서버 수신 설정 분리를 완료했다. PR·merge·배포 없음.
- **실제 보완:** 저장/읽음의 정상 `0001 No Content` 응답을 반영했다. 설정 PUT 직후 GET 이전값 반환을 양 서비스에서 재현하여 저장 항목만 최대4회 제한 확인하고, 미확인 결과를 성공으로 표시하지 않도록 했다. 계정/소속 수명·A→B→A·웹 token refresh의 이전 소속 요청을 보호한다.
- **검증:** 양 웹 실제 저장/복구/503 유지, 양 앱×양OS 실제 저장/복구, 제어 목록 페이지·선택/전체 읽음·실패·중복·랜딩을 확인했다. Android 양 앱 실제 OS 설정→허용→복귀 때 선택 PUSH만1회 저장. iOS는 Lab 차단 팝업/취소 및 Office 허용 상태 저장까지이며 실제 허용 변경·복귀는 미검증이다. 실제 서버 발송 데이터0이라 실제 FCM·실알림 ID E2E는 남는다. 최종 구간 새 앱 crash 증거 없음, 이전 Office native crash 원인 미확정은 유지한다.
- **미정 유지:** 실제 push `deliveryId` payload와 공용 inbox `landingUrl`의 Web/App 구분, OS 배지는 미변경. 개인 USER 설정 위치와 employee CREDITS의 MAIL 부재 등 미확정 catalog는 임의 UI/API로 만들지 않았다.
- **사용자 다음 논의:** BE 질문은 아직 전달하지 않았다. (1) 시트 App 랜딩 하나/기존 pushType의 역할 (2) deliveryId를 실은 구체적인 푸시 읽음 예시 (3) 현재 푸시 수/앱 진입0 배지와 서버 unread GET 방식의 차이를 먼저 사용자에게 설명한다. 사용자에 따르면 현재 BE 숫자는 푸시 알림 수다. 추가 결정 전 배지/푸시 payload를 임의 구현하지 않는다.
- **로컬:** 이번 검증용 웹/Metro/격리 브라우저와 앱 실행은 종료했다. 로그인·기기 데이터·권한 및 사용자 창 배치를 보존했고, 시뮬/에뮬 장치 자체는 유지했다.
- **상세:** [REST 구현·검증·세 안건](dentlink-unified-notification-center-api-integration-2026-11-09.md). API 조사 원문은 [계약·배지 검토](dentlink-unified-notification-center-api-badge-review-2026-11-09.md), 기존 크레딧/청구서 보완은 별도 기록을 유지한다.


**재개·기존 API 보완 및 신규 알림 계약 조사 — 2026-11-09:** 사용자의 재개 요청에 따라 11/6 예약한 Office 크레딧·청구서 모바일웹 보완을 진행했고, DL-16140 댓글44913·44922·44926/DEV Swagger/알림 현황 시트 앱 랜딩을 읽기 전용 대조했다. 후속 배지 질문도 양 앱 현재 코드·실제 Swagger·OS 공식 문서로 조사했다. 아래 11/6의 ‘재개 대기’는 당시 기록이며 이번 완료 범위는 이 절을 따른다.

- **제품 완료·원격:** Office `/Users/parkjongsun/Repository/dentlink-app`·`feature/DL-17059`에서 `60bfad3`(크레딧 자동 적용 GET/PATCH·설명 펼침·웹과 같은 Learn More·아이콘/청구서 표시 보완), `893c4323e194ef9385845a63556c71c34bb273ce`(기존 딥링크 매칭 오류)를 commit/push했다. Lab `/Users/parkjongsun/Repository/dentlink-lab-app`·`feature/DL-17060@f36f181ac80befe7faf04bd09a4ca30aac8434d5`에 같은 파서 교정을 commit/push했다. 양 앱 ls-remote 일치·clean 확인. Web `feature/DL-17058@dea89193`는 변경하지 않았다. PR·merge·배포 없음.
- **실제 효과:** User Credits 자동사용 설정은 저장/서버 재조회, 실패 복구·중복 탭 방지·계정별 요청 문맥을 보호한다. Office Credits에는 해당 토글이 없다. 주문 단일 ID가 병원 ID로 오해석되던 파서를 고쳤으며 고정 shipment/articles/boards 경로와 기존 fallback을 보존한다. 새 랜딩 정책·이메일 연결을 추가한 것이 아니다.
- **검증:** Office Jest 파서30+자동사용4, Lab 기존 Jest6, 변경 파일 lint/diff-check 통과. Office 전체 타입검사는 기존6진단으로 실패, 변경 파일 신규0. iOS26.5/Android API36에서 Office 실제 크레딧/청구서 GET·자동사용 저장 후 재조회/원값복구·설명 표시·Help 진입/복귀, 알림함→크레딧→알림함과 양 앱 외부 주문 링크→실제 상세를 확인했다. Lab 알림함→Help→알림함은 임시 런타임 랜딩값으로 확인했고 실제 푸시 수신/읽음 QA가 아니다. Android는 실제 화면 터치/OS intent와 실제 렌더 handler를 병용했고, iOS는 simctl URL·최종 렌더 handler/native stack·스크린샷 근거다. iOS 물리 터치 전수 자동화로 확대하지 않는다.
- **발견·잔여:** Android Office 최초 cold start에 RN Fabric `MountingCoordinator::pullTransaction` SIGSEGV1회(11:54:18)가 있었다. Finance 진입 전의 초기 화면 로드 시점이며 원인/이번 코드 연관은 미확정이다. 재시작 후 Home→finance/주문/복귀, 추가 cold start에서는 재발하지 않았고 Lab 새 fatal도 없었다. ‘크래시 해결/최종 QA 준비 완료’로 기록하지 않는다. Learn More 목적지는 공개 웹 배포 JS와 동일한 `/help/articles/31`이지만 인증된 DEV 게시글 GET이404/code0002를 반환한다. 다른 문서/운영 URL로 임의 대체하지 않았고 정상 콘텐츠 표시 검증은 남는다. Statements View는 기존 앱 결제내역 화면이 없고 웹 재사용 시 Pay Now·PDF 범위가 함께 노출되어 이번 작은 보완에서 보류했다.
- **신규 알림 API 확인:** Office/Lab 각각 설정·인박스·현재 미읽음·다른 소속 미읽음 GET4개가 실제 로그인 OWNER 계정에서200/code0000이었다. 목록/집계는0으로, BE 공지의 발송 미완료 상태와 일치한다. 새 API 제품 연결·설정 PUT/읽음 PATCH·실제 FCM E2E는 아직 하지 않았다. 계약 명확한 설정/목록 연결은 이제 FE에서 진행 가능하다. `toggleChannel`, 상위OFF 때 자식값 보존, PUT 전체교체/숨긴채널 보존을 적용해야 한다. 구 PermissionProvider의 production 설정 자동 upsert와 함께 전환해야 한다.
- **최소 계약 확인:** 현재 응답 `landingUrl` 하나에 시트 Web/App 목적지를 어떻게 선택해주는지, 새 푸시 읽음의 `deliveryId`가 FCM 어디에 오는지는 확인이 필요하다. 최종 앱 목적지 하나는 앱 내/푸시에서 재사용 가능하지만 NOTIFICATION/PUSH별 목적지가 다르면 구분은 유지한다. 이메일 HTTPS 진입/미설치 fallback은 별도 범위이며 앱 URL 하나만으로 자동 해결되지 않는다.
- **배지 결론:** 양 앱은 `PATCH /app/users/own/devices/badge-count {badgeCount:0}`를 로그인/foreground 때 호출한 뒤 로컬 배지를 지운다. 인박스 읽음과 같은 집계가 아니며 Android Notifee setter는 no-op이다. 배지=미읽음으로 바꾸려면 개인/전체소속/채팅 포함범위와 서버의 읽음·발송 숫자 계약을 맞춰야 한다. 현재 소속+개인 count를 앱 전체 숫자로 임의 사용하지 않는다. 배지 정책·코드는 이번에 바꾸지 않았다. 이미 보인 push 발송을 취소하는 것과 해당 기기의 OS 알림을 제거하는 것은 다르다. 신규 실시간 동기화는 추가하지 않는다.
- **상세 정본:** [신규 API·배지·랜딩 검토](dentlink-unified-notification-center-api-badge-review-2026-11-09.md), [추가 화면 보완·한계](dentlink-unified-notification-center-finance-parity-2026-11-06.md). 외부 Jira/Slack/Sheet/Notion/Figma는 수정하지 않았다.
- **로컬 마감:** 이번 검증을 위해 시작한 Office8081/Lab8082 Metro와 Android AVD/iPhone 시뮬레이터를 종료했다. 기존 로그인·기기 데이터·OS 권한은 보존했고 크레딧 자동사용은 원래 false로 복구했다. 사용자 브라우저·IDE·외부 터미널을 재배치하거나 종료하지 않았다.
- **다음 시작점:** 신규 알림 설정/목록/읽음 query/service/type 연결과 mock 완전 제거를 단계적으로 진행한다. 랜딩 응답 구분·deliveryId payload·OS 배지 의미/서버 집계는 확인된 범위만 적용한다. Office DEV Help 콘텐츠404와 native cold-start 재발 여부를 실제 검증 조건으로 남긴다. Statements View/결제·PDF는 승인 없이 확장하지 않는다.

**다음 재개 시 실행할 지시 확정 — 2026-11-06:** 사용자는 다음에 작업 재개를 요청하면 아래 기준으로 진행하라고 명시했다. **지금 구현하라는 지시는 아니며 재개 요청까지 대기한다.** 병원앱 크레딧·청구서를 기존 모바일웹 기능·디자인·API를 활용해 보완하고, PDF·큰 범위 확장은 제외한다. View는 기존 화면 재사용 가능성부터 확인한다. 완료 후 최종 코드로 시뮬레이터·에뮬레이터 영향 범위를 검증하고 제품 commit/push·개인 메모리 정리까지 진행한다. **PR은 만들지 않는다.** 다음 재개 요청을 받으면 이 범위의 권한을 다시 묻지 않으며, 새로운 범위/의사결정이 필요한 경우만 구분한다. 지금은 개인 기록만 갱신하고 기존 실행 환경·제품 코드를 유지한다.

**추가 앱 화면의 모바일웹 대체 목적 재확인 — 2026-11-06:** 사용자가 현재 User Credits·Statements와 모바일웹을 직접 비교하며 누락을 확인했다. 목적은 조회만 보여주는 것이 아니라 **기존 모바일웹의 API·정책·디자인을 활용해 앱에서도 가능한 기능을 제공**하는 것이다. 앱 특성에 맞추되 자동사용 설정·정책 링크 등을 ‘READ 범위’라는 이유만으로 생략하지 않는다. PDF처럼 큰 별도 작업과 새 BE/디자인/기획이 필요한 항목은 구분한다. **조사·기록만 승인됐으며 실제 보완은 사용자 다음 승인 대기다.**

- **판단 정정:** 앞선 ‘FE에서 더 할 것 없음/추가 목록 기능 충분’은 이 두 화면의 기능 대조가 부족한 결론이었다. 알림센터 본체의 BE 대기는 유지하되, Office 크레딧 자동사용 GET/PATCH·설명 펼침, Learn More, User/Office 아이콘·청구서 배지 등 FE 보완 후보가 남아 있다. 웹의 기존 API가 있어 모두 신규 BE 대기로 묶지 않는다.
- **View 경계:** 청구서 상세가 아니라 청구서 번호로 검색된 결제내역 목록으로 이동한다. 기존 화면 재사용 가능성을 확인할 수 있으나 결제내역·Pay Now·PDF를 자동 확장하지 않는다. PDF 제외는 유지한다.
- **현재 코드/검증:** Office `feature/DL-17059@1f956ae`, Web `feature/DL-17058@dea89193` 유지, 제품 변경 없음. 실제 앱의 크레딧/청구서 조회 success와 웹 표시값, 코드의 빈목록/오류/권한 처리를 확인했다. 전체 예외 조건 QA를 새로 수행한 것은 아니다. 현재 앱·외부 터미널·Reactotron과 사용자 창 배치는 유지한다.
- **다음 시작점:** [상세 대조·사용자 목적·보완 제안](dentlink-unified-notification-center-finance-parity-2026-11-06.md)을 기준으로 사용자 승인을 받은 뒤 진행한다. 아래 과거 대기/완료 기록이 이 신규 확인사항을 덮어쓰지 않는다. Jira/Notion/제품 commit·PR·배포는 이번 정리에서 변경하지 않는다.

**사용자 앱 로컬 확인 환경 재개 — 2026-11-06 18:49 KST:** 사용자가 앱 미리보기를 요청했다. 개인 정본 및 Office 체크아웃을 `pull --ff-only`하고 clean·`feature/DL-17059@1f956ae`를 확인했다. 기존 Codex 내부 Metro8081/8082는 이 세션 소유/cwd를 확인한 뒤 종료하고, macOS Terminal에서 Office Metro8081과 Android AVD를 실제 실행했다. 지속 Terminal은 Metro11419·Devices11422 두 창이며 Metro4615→yarn4583→zsh4570→login4569→Terminal4552, emulator4799→zsh4585→login4584→Terminal4552의 소유 관계를 확인했다. Codex 종료 생존 실험 자체는 하지 않았다.

- iPhone17Pro/iOS26.5와 Android Dentlink_API_36/API36 모두 같은 Office DEV/Metro8081·현재 JS로 연결했고, Reactotron 클라이언트 양쪽 readyState1 및 하단 기기 선택 목록 펼침을 확인했다. Android ADB8081/9090 reverse를 복원했다. 기존 로그인·기기 데이터는 유지했다.
- iPhone 뷰어가 Connecting display에 머물러 DeviceHub/시뮬레이터를 정상 재시작했다. 외부 Terminal의1회 iOS startup이 끝난 후 유휴창11515는 닫았다. DeviceHub의 View→Hide Sidebar→Zoom to Fit으로 실제 화면을 복구했다. Maestro/XCTest는 사용하지 않았다. 마지막 실제 화면에서 iPhone Home·Android Statements(사용자가 이동 중)·Reactotron 양 기기와 외부 실행 터미널을 확인했다.
- 사용자 기존 선호대로 상단 두 터미널·하단 Android/iPhone/Reactotron 배치를 가깝게 준비했다. 증거 `/tmp/notification-user-preview-ready.png`. 단순 준비를 기능 전수 QA로 확대하지 않는다. 제품 코드·웹·정책·PR·배포 변경 없음. 앱 환경을 켜 둔 채 사용자의 직접 확인/후속 요청을 기다린다.

**개인 알림·병원별 미읽음 표시 후속 논의 — 2026-11-06:** 사용자가 [Slack 공유 스레드](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1793956736165019) 확인만 요청했다. 읽기 전용으로 부모 글과 답글2개를 확인했으며 최신은 사용자 Frankie의18:20:55 KST 댓글(`1793956855.366729`)이다. 조회 시 PM/BE의 최종 결정 답변은 없었다. 제품 코드·외부 문서/댓글/읽음 상태는 변경하지 않는다.

- **사용자가 설명한 기준:** A 인박스는 A병원 알림+개인 알림, B 인박스는 B병원 알림+동일한 개인 알림이다. 개인 알림 한 건의 읽음은 사용자 단위로 공유되어 어느 소속에서 조회해도 동일해야 한다. 모든 개인 알림/다른 병원 그룹 알림을 일괄 읽는다는 뜻이 아니며 기기 간 실시간 동기화를 추가하는 근거도 아니다. BE 실제 저장/조회 계약은 별도로 확인한다.
- **PM 검토안·미확정:** 다른 병원 선택은 그 병원의 미읽음 그룹 알림이 있을 때만 해당 병원을 보여주고 숫자에서도 개인 알림을 제외하는 방향이다. 인박스에는 개인 알림이 함께 보이고 홈 레드닷도 개인/그룹 미읽음을 포함하므로, 병원 선택2건→해당 인박스Unread3건처럼 기준 차이가 생길 수 있다. 그룹만 집계할지, 개인까지 포함할지는 아직 확정하지 않는다.
- **사용자가 공유한 우려:** 홈 아이콘 레드닷, 인박스 Unread 탭의 활성화/카운트, 모두 읽음 범위, 병원 변경 목록의 레드닷/카운트 **4곳의 일관성**을 함께 정해야 한다. 개인 알림 읽음 후 병원별 숫자 유지, 개인 알림만 남았을 때 홈 점은 켜지지만 다른 병원 목록은 비는 상태, 현재 인박스 모두 읽음 뒤 다른 병원 그룹 알림이 남은 상태를 구분한다. 숫자가 모두 같아야 한다는 확정 요구가 아니라 서로 다른 집계 범위가 사용자에게 오류처럼 보이지 않는지에 대한 의견이다.
- **다음 연결 시 확인:** 확정된 정책으로 USER/소속별 미읽음·목록·읽음 결과의 갱신 범위를 대조한다. 현재 인박스 모두 읽음에 개인 알림을 포함하는지, Unread 탭 활성화가 뜻하는 구체 동작도 확정 전 가정하지 않는다. Slack 사례는 점/숫자의 의미가 다른 참고 사례이며 Dentlink와 같은 구조의 업계 표준은 아니다. 결론 전 코드 변경·추가 폴링 없이 대기한다.
- **가독성 편집 후 재확인:** 사용자 요청으로 같은 스레드의 수정 본문과 답글3개를 읽었다. 최신 추가 댓글은18:32:16 KST(`1793957536.315629`)의 서비스 사례 분리본이다. 주요 우려·2/3개 수치 예시·상황별 영향에 강조/단락을 적용하고, 네 표시의 일관성 요약과 Slack 참고 사례를 별도 댓글로 나눴다. 내용 방향은 유지됐고 새 정책 결정이나 필수 수정할 내용은 확인되지 않았다. ‘싱크’는 네 곳의 숫자를 무조건 동일하게 하라는 요구가 아니라 표시 기준과 읽음 후 반영의 일관성 우려로 해석한다. 이런 비개발자 대상 공유 방향(가독성·구체 예시·근거·우려 전달, 고정 폼 아님)을 공통 지침에 반영한다. Slack 자체는 수정하지 않았다.

**사용자 마감·대기 확정 — 2026-11-06:** 사용자가 실행 창/환경은 직접 정리했다고 알렸고, 원래 기능 작업과 SpringBoard에 즉시 할 일이 없으면 누락 확인·메모리 후 마감하도록 요청했다. 제품3곳의 Git을 다시 확인했으며 Web `dea89193`, Office `1f956ae`, Lab `a119ba8` 모두 clean·upstream0/0이고 직전 원격 검증 완료 기록과 일치한다. 이번 승인된 FE 구현·영향 범위 검증·commit/push·공통 실행 방식 지침 반영에서 새 누락이나 당장 수정할 미완은 확인되지 않았다.

- **대기 사유:** 실제 알림 목록/읽음·수신 설정·미읽음 집계·푸시 연결의 새 BE 계약, USER/Employee·Lab Home 미정 정책, 실제 iOS OS 토글/비OWNER 서버권한 검증 조건은 기존 잔여다. FE 선행 완료를 이들 최종 연동/QA 완료로 확대하지 않는다. 기존 전체 타입검사 진단도 별도로 남겨 두었다.
- **SpringBoard:** 충돌 자동화 방식 회피와 대체 검증은 완료했다. 현재 즉시 필요한 추가 조치는 없으며 재발하거나 별도 요청을 받으면 기록된 원인/환경부터 재확인한다. 근본 해결·경고 숨김 완료로 바꾸지 않는다.
- **실행·권한 경계:** 사용자 정리 상태를 존중해 창·서버·기기를 다시 열거나 조작하지 않았다. PR/배포/외부 문서 변경·자동 폴링·다른 세션 연락도 하지 않는다. 개인 컨텍스트만 commit/push하고 사용자 후속 요청 또는 새 명세까지 대기한다.

**앱 내부 알림 랜딩의 뒤로가기 보완 완료 — 2026-11-06:** 앞선 조사 후 사용자가 앱 구현을 승인했다. Office `feature/DL-17059@1f956ae2971654159e01accfcb26350a4711da9b`, Lab `feature/DL-17060@a119ba8`에 각3파일을 commit/push했다. Web은 `feature/DL-17058@dea89193` 그대로이며 이번 코드 변경/재검증 대상이 아니다. 양 앱 원격 반영·clean을 확인했다. PR·merge·배포는 하지 않았다.

- **동작:** 앱 내부 알림→목적지→뒤로는 기존 알림함을 보존한다. 같은 소속은 같은 알림함 route key/All 필터가 유지된다. 다른 소속으로 실제 전환한 링크는 새 소속 Home→알림함→목적지로 만들어 이전 소속 화면을 복원하지 않는다. 외부 push/deep-link·탭/action·채팅 등 특수 경로는 기존 복귀 동작을 유지한다.
- **검증:** Office Android 실제 UI에서 Credits/Statements 왕복·반복·기기Back·외부 링크, 실제 소속 전환/원복과 지연 응답 후 이탈 조건을 확인했다. Lab Android는 기존 Help Center 및 Forbidden 안내 후 알림함 복귀, 외부 링크 Home 복귀를 확인했다. iOS 양 앱은 실제 실행한 최종 코드의 렌더된 handler/native stack·화면으로 확인했으며 전체 물리 탭 자동화 완료로 주장하지 않는다. 임시 런타임 데이터/함수는 복원했다. Jest Office36/Lab6 통과, lint 오류0, 전체 tsc는 기존 Office6/Lab5 진단으로 실패·변경 파일 신규0이다. [실행 근거·한계](dentlink-unified-notification-center-navigation-runtime-2026-11-06.md).
- **SpringBoard:** 사용자 반복 종료 질문을 함께 조사했다. 11/5–6 로그4건이 동일 Apple XCTest 접근성 초기화 충돌이며 이번 iOS Maestro 시각과 일치했다. 앱 프로세스에도 같은 충돌 이력이 있어 단순 무시하지 않는다. iOS Maestro/XCTest를 중단하고 다른 실행 검증 방식으로 전환한 뒤 새 crash report는 관찰되지 않았다. 경고 전역 숨김/Apple 파일 삭제는 하지 않았으며 근본 해결로 기록하지 않는다.
- **운영/다음:** 기본은 Codex 단독 작업, 사용자 요청 시만 독립 미리보기 구성이라는 최신 지시를 공통 SESSION_WORKFLOW에 명문화했다. 검증 마감 당시 양 기기를 같은 Office DEV 코드로 복원했으며, 이후 실행 환경은 사용자가 정리했다. 이번 복귀 보완에 신규 API는 필요 없으며 알림 목록·읽음·설정·집계/실제 FCM 계약·미정 정책은 기존 대기 범위 그대로다. 현재 승인 범위의 추가 수정은 없고 후속 요청 또는 명세를 기다린다.

아래 랜딩 조사는 위 구현 전의 근거다. 당시 ‘구현 미승인’·Home 복귀 설명을 최신 앱 구현 상태로 재사용하지 않는다.

**랜딩 후 뒤로가기 점검 — 2026-11-06:** 사용자가 Office의 알림→크레딧→헤더 뒤로가기에서 Home으로 가는 것을 보고 웹·양 앱의 라우트/복귀 의미를 확인하도록 요청했다. 이번은 조사이며 새 복귀 정책/제품 수정 승인이 아니다. Web `feature/DL-17058@dea89193`, Office `feature/DL-17059@420d415`, Lab `feature/DL-17060@93c5e87` clean 기준으로 확인했다.

- **Web Clinic/Lab:** 각 `useNotificationLanding.ts`가 `router.push`하므로 브라우저 뒤로가기는 이전 방문 URL로 간다. 알림함은 URL이 아닌 팝업 상태이고 클릭 시 닫으므로 팝업을 자동 복원하지 않는다(`shared/ui/src/NotificationUI/NotificationCenterMock.tsx:191`). 화면 자체 뒤로/닫기 버튼은 개별 화면의 기존 규칙이다. 다른 병원 알림 확인 후 홈에서 팝업을 한 번 여는 entry 기록은 일반 랜딩의 back 복원과 별개이며, browser back이 활성 병원까지 되돌리는 계약도 아니다. 현재 웹 기본 DEV mock에는 landingUrl이 없어 이번 확인은 코드 호출 경로 근거이며 실제 알림 URL 왕복 QA가 아니다.
- **Office/Lab 앱:** 알림 클릭이 출발 화면 없이 `landingUrl`만 deferred로 전달하고, `RootNavigator`에서 공통 `navigateToDeepLinkState`를 호출한다. 일반 목적지는 `navigationRef.reset([BottomTabNavigator, 목적지])`가 되어 알림함이 이력에 남지 않는다(Office `useNavigationConfig.ts:566,883–892`, Lab `:482,723–732`). Header 기본은 `navigation.goBack()`이며 홈 하드코딩이 아니다. `BottomTabNavigator` 초기 탭이 Home이므로 크레딧/청구서 등 일반 랜딩의 뒤로는 Home이다. 외부 push도 같은 reset 흐름이다. 채팅 push의 LinkTalk 복귀·동일 채팅 유지, WebView 내부 history 등의 기존 특수 동작은 별도로 유지해야 한다.
- **구분/다음 시작점:** 랜딩 URL은 목적지이며 복귀 화면을 결정하지 않는다. 앱의 내부 알림 클릭은 알림함 이력을 보존하고, 외부 push는 실제 진입 이력/기존 목적지별 복귀 규칙을 따르도록 구분하는 것이 보완 후보다. 아직 이를 확정 요구나 구현 완료로 기록하지 않는다. 병원 전환이 포함되면 이전 소속의 화면을 잘못 복원하지 않도록 추가 고려한다. 이 보완 자체에는 신규 BE API가 필요하지 않으나 실제 읽음/푸시 식별 계약 대기는 별개다. 사용자 방향 확인 후 구현한다.
- **검증 범위:** 제품 코드·브랜치·서버·창 배치·화면 이동은 변경하지 않았다. 켜진 Office 기기의 navigation state를 읽기 전용으로 보조 조회했으나 사용자 화면이 이동해 Android 알림함 스택만 관찰했고, 새 양OS 크레딧 back 실증으로 주장하지 않는다. 이번 결론은 최종 코드 호출 경로와 사용자의 관찰을 대조한 것이다.

**앱·웹 로컬 확인 배치 최종 승인·대기 — 2026-11-06:** 사용자가 현재 앱·웹 화면 배치 모두 원하는 스타일이라고 확인하고 마지막 확인·메모리·대기를 요청했다. 앱은 바로 아래 좌표표와 동일한 상단 Android/Metro 두 실행 터미널·하단 Android/iPhone/Reactotron이며 실제 화면으로 재확인했다. 웹은 별도 데스크톱의 Cursor IDE(`dentlink-client-notification-center`, `feature/DL-17058`)와 하단 내장 터미널2개, 별도 일반 Chrome 한 창 안의 `[DEV-Office] localhost:3000`·`[DEV-Lab] localhost:3005` 두 탭 구성이다. Cursor와 로컬 Chrome은 각각 AX x0/y30/1920×1050이며 해당 데스크톱에서 필요할 때 전환해 보는 구성이다. 탭을 분리하거나 창 크기를 임의 변경하지 않는다.

- 앱 배치 실제 캡처 `/tmp/preview-layout-app-final-1106.png`, 웹 Chrome/Cursor 각각 `/tmp/preview-layout-web-{chrome,cursor}-final-1106.png`로 확인했다. Chrome은 Lab 알림 설정을 열어둔 사용자 상태였고 Cursor의 하단 실행 터미널 두 개를 확인했다. 단순 창 확인을 새 기능 QA나 모든 로그 무오류 확인으로 확대하지 않는다.
- 웹은 다른 데스크톱에 있어 잠시 기존 Chrome·Cursor를 활성화해 확인한 뒤 기존 Reactotron 화면으로 돌아왔다. 실행 중 서비스·앱·탭 내용·창 위치/크기를 변경하지 않았다. 앱 양 기기는 사용자 확인 중인 User Credits 화면 그대로다. 기존 Android 그래픽 오류 평가와 간헐 알림 클릭 누락 미재현 기록은 유지하며 추가 조사/모니터링을 시작하지 않는다.
- 공통 로컬 확인 지침의 실제 배치 참조를 앱·웹 모두로 보완한다. 같은 디스플레이에서는 이 구성을 우선 재사용하고 환경이 다르면 최대한 유사하게 맞춘다. 제품 코드·Jira·Notion·PR·배포 추가 변경 없음. 개인 컨텍스트 commit/push 후 현재 켜둔 환경을 유지하고 사용자 새 요청까지 대기한다.

**사용자 최종 앱 창 배치·터미널 오류 확인 — 2026-11-06:** 사용자가 다시 조정한 최종 배치를 화면과 Accessibility 좌표로 확인했다. 상단 좌측 Android 실행 터미널, 상단 우측 Metro, 하단 좌측 Android·중앙 iPhone·우측 Reactotron이다. 주 모니터 U32J59x의 논리 해상도1920×1080(scale2.0), AX 좌상단 기준 위치/크기다. 현재 배치를 건드리지 않았으며 같은 모니터 환경의 다음 로컬 확인 세팅에서 우선 재사용/복구하고, 화면 환경이 다르면 상대 배치를 최대한 맞춘다. 다른 창이나 사용자의 새 배치를 과거 좌표로 덮어쓰지 않는다.

| 창 | x | y | 너비 | 높이 |
|---|---:|---:|---:|---:|
| Android 실행 Terminal | 47 | 36 | 870 | 343 |
| Metro8081 Terminal | 935 | 36 | 982 | 343 |
| Android Emulator | 47 | 381 | 297 | 688 |
| Android 도구 막대 | 344 | 409 | 54 | 506 |
| iPhone17Pro DeviceHub | 412 | 380 | 313 | 698 |
| Reactotron | 747 | 380 | 1173 | 700 |

- 최종 화면 `/tmp/app-preview-layout-1106-final.png`에서 양 OS User Credits가 표시되고 Reactotron 기기 선택 목록도 펼쳐져 있음을 확인했다. 이미 사용자가 이동한 화면은 그대로 유지했다.
- Android Terminal의 `Failed to make display surface context current: 12301/12299`, `Failed to bind to post worker context`, `Failed to create window surface for DisplaySurfaceGl`는 gfxstream/EGL의 호스트 에뮬레이터 화면 렌더링 오류다. [공식 소스](https://fuchsia.googlesource.com/third_party/android/device/generic/vulkan-cereal/+/ba29ba979efcfc2c2cd0f67d4060f451df459fcd/stream-servers/gl/DisplaySurfaceGl.cpp)의 메시지와 대조했다. 창 크기/배치 변경 관련 가능성은 있으나 발생 트리거는 확정하지 않았다. 현재 실제 화면·ADB device·앱PID14515·Hermes 응답(route CreditScreen/ready true)은 정상이다. crash buffer에는 14:46·15:40의 `com.google.android.bluetooth` 이력만 있었고 Dentlink 앱의 새 크래시 근거는 없었다. 무조건 무해하다고 단정하지 않으며, 화면 검어짐/멈춤이 재발하면 에뮬레이터 그래픽 설정·재시작을 검토한다. 현재 사용자의 확인을 방해할 재시작/설정 변경은 하지 않았다.
- Metro의 DevTools 연결/종료(code1005) 반복은 이번 디버거 조회 시 연결 이력과 구분했다. 현재 Metro 오류 문구는 없고 앱 실행이 중단된 상태가 아니다. 공통 창 배치 선호를 지침에 기록하고 개인 컨텍스트만 commit/push한다. 제품 코드·Jira·PR·배포 변경 없음. 실행 환경 유지·사용자 추가 요청까지 대기.

**로컬 확인용 목데이터 표시·터미널 정리 — 2026-11-06 16:24 KST:** 사용자가 목데이터 제약을 감안하고 직접 더 확인하겠으며, URL 없는 항목 제목에 임시 표시 후 마감하도록 요청했다. 현재 켜진 Office의 `src/store/useNotificationMockStore.ts`에서 URL 없는 4개 제목에 `[DEV · 랜딩 없음]`만 추가했다. `[DEV] User Credits`·`Office Credits`·`Statements`의 기존 실제 조회 진입은 유지했다. 이 표시는 운영 문구/정책이 아니며 실제 API 연결 시 mock store와 함께 제거한다. Web/Lab의 코드와 현재 화면은 확대 변경하지 않았다.

- Office `feature/DL-17059@420d415`: 4개 title만 변경, lint·diff-check 통과. iOS17Pro/26.5·Android API36에서 실제 알림 All 화면의 표시·줄바꿈과 기존 DEV 진입 항목 보존을 확인했고 `/tmp/no-landing-label-{ios,android}.yaml` 통과 및 최종 화면 캡처를 남겼다. 제목만 변경했으므로 직전 양 OS 랜딩 검증은 재사용하며 새 전수 QA로 주장하지 않는다. 사용자가 직접 볼 수 있게 양 기기 All 화면·Metro·Reactotron을 유지한다. 간헐 클릭 누락의 미재현 상태는 앞 기록 그대로다.
- 유휴 iOS Terminal6895(ttys008)를 `busy=false` 확인 후 닫았다. iOS 앱83189·Metro82384·Android emulator82988의 실행 유지 확인. 현재 계속 쓰는 외부 Terminal은 Metro6893·Android6894 두 창이다. 1회 실행 후 로그도 없는 iOS 전용 창은 상시 유지할 필요가 없다는 사용자 보완을 공통 지침에 반영했다. 다음 새 세팅은 유휴 창에서 iOS 실행을 마친 뒤 같은 창에서 Android를 실행할 수 있으며, 현재 실행 중인 기기를 창 통합만을 위해 재시작하지 않는다. PR·배포 없음. 사용자 추가 피드백/BE 명세까지 대기하며 켜둔 환경을 종료하지 않는다.

**알림 클릭 랜딩 추가 확인 — 2026-11-06 16:19 KST:** 사용자가 항목을 여러 번 누른 뒤 크레딧이 열리는 듯했다고 보고했다. DEV 전용 행/기존 표시용 행과 기기는 구분하지 못했다고 확인했다. 현재 Office `feature/DL-17059@d728310`를 유지한 채 iOS17Pro/26.5·Android API36에서 홈→알림 All→`[DEV] User Credits` 3회 재진입, `[DEV] Office Credits`, `[DEV] Statements` 진입과 조회 목록 표시·뒤로 이동을 각각 통과했다(양 OS 각 5회). Android의 빠른 탭/뒤로 이동도 보완 관찰했으나 사용자 보고의 간헐적 클릭 누락은 재현되지 않았다. 현시점에서 보고 원인을 특정하거나 모든 조건에 문제가 없다고 단정하지 않는다.

- `[DEV]` 세 행은 기존 공통 딥링크를 통해 실제 API 조회 화면으로 간다. 아래 기존 `Credit received`·`Payment completed` 등에는 `landingUrl`이 없고 현재 읽음 표시만 변경한다. 이를 운영 랜딩 정책/미구현 화면으로 오해하지 않도록 사용자가 눌렀을 수 있는 두 종류를 구분했다. 임의 목적지/안내 문구를 추가하지 않았다.
- 인앱 클릭 경로는 `setDeferredDeeplink → RootNavigator → navigateToDeepLinkState`; 외부 Linking/FCM의 1.5초 dedup는 직접 적용되지 않는다. 같은 URL 처리 ref/비동기 소비 경합 가능성은 코드 검토 가설이며 실제 원인으로 확정하지 않았고 추측성 변경하지 않았다. 청구서는 기존 OWNER/PAYMENT_MANAGER 접근 제한 유지. Lab은 동일 전달 구조를 읽기 전용 대조했으며 이번 신규 조회 화면 대상은 Office이므로 새 Lab 기기 QA로 보고하지 않는다.
- 근거: `/tmp/landing-repeat-{android,ios}.yaml` Maestro 통과, 실제 기기 화면/런타임 route·pending 시각 관찰. 클릭→이동 수백 ms와 완료 후 pending 해제를 관찰했으며 영구 무반응/오류는 확인하지 못했다. 진단은 URL/화면/시각만 수집하고 임시 store 구독·storage 타이밍 래퍼를 복구했다. 제품 코드 수정·commit/push 없음(기존 d728310 원격 일치·clean 유지), 새 API 가정·PR·배포 없음. 양 기기는 알림 All 화면으로 돌려놓고 외부 Terminal/Metro·Reactotron 연결을 유지한다. 같은 DEV 행의 첫 클릭 누락이 다시 보이면 해당 OS·행·직전 이동 순서로 재현하여 이어간다.

**사용자 로컬 확인 구성 최종 보완 — 2026-11-06:** Reactotron 3.11.0은 선택된 연결의 타임라인만 표시한다. 당시 iOS와 Android의 실제 소켓은 모두 정상 연결됐지만 선택 대상이 iOS라 iPhone 로그만 표시된 것이며 새 연결 장애가 아니었다. 하단 연결 선택 목록이 펼쳐져 iOS26.5·Android16 두 항목과 현재 선택 표시가 보이는 실제 화면을 확인했다(`/tmp/reactotron-expand-current-1106.png`). 설치본 `ConnectedFooter`는 `useState(false)`여서 펼침 상태를 재실행 이후 보존하지 않는다. 설치 앱을 임의 개조하지 않고, 앞으로 사용자 로컬 세팅 시 두 기기 debugger 연결 확인과 하단 선택 목록 펼침까지 수행한다. 공통 지침에 추가했으며 앱·웹·터미널·창 배치를 유지한다.

**DL-17202 확인·DEV 진입 추가 — 2026-11-06 16:00 KST:** Jira의 실제 범위는 병원앱 User/Office Credits와 Statements 조회이며 결제내역·PDF·Pay Now는 포함하지 않는다. 화면·기존 REST 연결은 구현되어 있다: `GET /office/credits/own/accounts`, `/office/credits/own/details`, `/office/payments/invoices`. 해당 조회 화면만을 위한 새 API는 필요하지 않다. 공통 알림 클릭의 landingUrl 처리와 세 경로는 있었으나 기존 기본 mock에는 이동 주소가 없어 사용자가 바로 열 수 없었다. `src/store/useNotificationMockStore.ts`에 `[DEV] User Credits`, `[DEV] Office Credits`, `[DEV] Statements` 확인용 행 3개와 기존 딥링크를 추가했다. 운영 문구·랜딩 계약·메뉴 요구를 정하지 않았으며 실제 알림 API 연결 시 기존 mock 계층과 함께 제거한다. 조회 결과는 mock이 아닌 기존 API 데이터다. Office `feature/DL-17059@d72831045360c53f15b1399f0cd3427af554cdf4` commit/push 및 원격 일치·clean 확인. Web/Lab 코드는 변경하지 않았다.

- iOS17Pro/26.5와 Android API36에서 기존 로그인으로 실제 DEV 알림 행을 눌러 세 화면 진입·User Credits 실이력·Office Credits 빈이력·Statements 실제 카드·뒤로 복귀를 확인했다. iOS 첫 청구서 캡처는 로딩 중이므로 `Billing Cycle` 본문 표시를 기다린 재검증으로 보완했다. 양 기기는 All 탭의 세 확인용 행을 볼 수 있게 두었다. 클릭 후 Unread에서 사라져도 All에서 다시 열 수 있다. 초기 Android 홈 공지와 iOS 실행 전경/DEV scheme 차이로 자동화 시도 일부가 실패했지만 정상 전경 및 `dentlink-dev://home`으로 준비한 후 실제 행 클릭 검증은 통과했다. 네이티브/권한/로그인·서버 데이터 변경은 하지 않았다. lint·diff-check 통과, fixture 추가만으로 불필요한 새 단위 테스트는 만들지 않았다.
- 근거: `/tmp/dl17202-{ios,android}-{entry,user-credit,office-credit,statements}.png`, iOS 최종 `/tmp/dl17202-ios-office-credit-loaded.png`, `/tmp/dl17202-ios-statements-loaded.png`, `/tmp/dl17202-ios-ready.png`; Maestro `/tmp/dl17202-{ios-entry,ios-data,android-full}.yaml`. 로컬 임시 증거로 장기 보존을 보장하지 않는다. 기존 역할·필터·페이지네이션/재시도 검증은 11/3·11/6 기록을 활용했고 새 전수 QA로 주장하지 않는다.
- Jira [DL-17202 댓글44863](https://innovaid.atlassian.net/browse/DL-17202?focusedCommentId=44863)에 완료·확인 방법·남은 검증을 기록했다. 실제 NOTIFICATION/PUSH 최종 랜딩·소속 정보의 통합 검증이 범위에 남으므로 `진행 중` 유지. 사용자 조건부 상태 변경 요청을 최종 QA/배포 완료 승인으로 확대하지 않았다. PR·배포 없음. 즉시 PM/BE 신규 API 요구 없음; 실제 계약 전달 시 연결·검증 재개.
- 사용자가 Reactotron 일시 끊김 자체보다 로컬 준비 시 두 기기 모두 연결 확인을 요구했다. `AGENTS.md`·`SESSION_WORKFLOW.md`에 공통 기준을 추가했다. 최종 양 앱 Reactotron readyState1 확인. 앞으로 debugger를 먼저 열고 iOS·Android 연결을 각각 검증하며 한 기기만 연결된 상태를 세팅 완료로 보고하지 않는다. 현재 서버·기기·웹/IDE는 유지한다.

**로컬 미리보기 재개 — 2026-11-06 15:45 KST:** 사용자가 웹·앱 실행을 요청한 후 웹은 직접 실행하기로 범위를 줄였다. Cursor `--classic --reuse-window`로 `/Users/parkjongsun/Repository/dentlink-client-notification-center`·`feature/DL-17058@dea89193`와 내부 터미널을 열었다. 웹3000/3005는 꺼져 있으며 사용자가 `pnpm dev:clinic`, `pnpm dev:lab`으로 실행한다. 병원앱은 `/Users/parkjongsun/Repository/dentlink-app`·`feature/DL-17059@1b1e449d`의 외부 Terminal Metro8081(PID82384, ttys006)과 Android AVD(PID82988, ttys007), 기존 iPhone17Pro/iOS26.5를 사용한다. 양 OS DEV 홈과 동일8081 연결, Metro·Android의 Terminal 소유 관계를 확인했다. Reactotron9090 초기 준비 때 iOS만 연결됐고 Android는 연결 종료(readyState3) 상태였다. 후속 사용자 확인 요청으로 앱 화면/프로세스를 재시작하지 않고 기존 Reactotron 클라이언트만 재연결했다. Android readyState1·connected true와 ADB→Reactotron9090 ESTABLISHED, 기존 iOS 연결 유지를 확인했다. 다음 시작에는 Reactotron을 앱보다 먼저 열고 양 OS 디버거 연결까지 확인한다. 로그인과 제품 코드를 유지했으며 웹 실행 추가 시도는 사용자 요청으로 중단했다. Codex 실제 종료 생존 테스트는 하지 않았다. 앱·터미널·Cursor를 유지하고 대기한다.

**역할·화면 분리의 목적 — 2026-11-06:** 사용자는 에이전트에 일을 맡긴 뒤 다른 업무를 병행하는 경우가 많다. Testing Chrome/사용자 일반 Chrome 분리, 외부 실행과 로컬 미리보기 구분은 사용자 업무의 포커스·입력·탭·화면을 빼앗지 않고 독립적으로 작업/확인하도록 하는 공통 목적이다. 직접 보고 있을 때만 적용하는 선호가 아니다. 웹의 핵심은 **코드 변경+실행 명령/로그+변경 화면**, 앱의 핵심은 **변경 화면+Reactotron 같은 디버깅 도구+실행 명령/로그**다. Cursor+내부 터미널+일반 Chrome은 현재 익숙한 웹 조합일 뿐 고정 규칙이 아니며 더 적합한 대체 조합도 가능하다. 앱 IDE는 필수가 아니다. 정확한 창 위치/개수/프로그램 이름보다 관찰·제어 목적과 Codex 독립 실행을 충족한다. 공통 지침에 반영하며 이번 의도 정리를 이유로 현재 기기·서버·창을 변경하거나 새 디버깅 도구를 실행하지 않는다.

**미리보기 프로세스 경계 정정 — 2026-11-06:** 사용자가 Codex 종료·재실행 뒤 앱 기기가 꺼졌다고 알렸다. 실제 확인에서 외부 Terminal의 Metro31402/ttys006/8081은 살아 있었고 iOS booted0·Android emulator 없음이었다. 따라서 외부 터미널이 로그 읽기 전용이었다는 설명은 틀리며, Metro 이전은 실제 실행으로 완료됐지만 Android emulator는 이전 Codex exec(session91915)에 남아 있었다. iOS 종료의 정확한 트리거는 확인하지 못했다. Metro1개 공유 설명은 맞지만 독립 기기 실행을 위한 추가 터미널까지 불필요하다는 뜻으로 받아들이게 한 인계는 불충분했다.

사용자는 ‘평소 내부 개발·제어는 Codex에서 진행해도 되지만, 로컬 직접 확인 요청 시에는 앱 실행 전체가 Codex 종료와 독립되어야 하며 추가 터미널도 허용’이라고 명확히 재확인했다. 이 기준을 공통 지침에 추가한다. 살아 있는 Metro는 유지하고 새 외부 Terminal의 Android창(ttys005)에서 기존 AVD를 실행하고, iOS창(ttys007)에서 기존 시뮬레이터 부팅·앱 실행을 수행했다. Android emulator48654→외부 zsh48627→Terminal31240의 실제 소유 관계를 확인했다. iOS/ADB의 launchd 소유는 정상이며 억지로 Terminal 자식으로 바꾸지 않는다. Codex를 실제 종료하는 생존 테스트는 하지 않았으므로 수행한 것으로 기록하지 않는다. 최종 양 OS Office DEV가 같은8081에 연결됐고 실제 Home 캡처를 확인했다. Android 홈 공지만 Close로 닫았다. 외부 Terminal 창3개는 Metro(ttys006, 실행 중)·Android(ttys005, emulator 실행 중)·iOS(ttys007, 부팅/앱실행 완료 후 프롬프트)다. 기존 로그인·설치·권한과 제품 코드를 유지했다. 실행을 켜둔 채 대기한다.

**로컬 확인 기본 구성 확정 — 2026-11-06:** 사용자는 현재의 앱 확인 화면(외부 Terminal+시뮬+에뮬)과 웹 확인 화면(IDE 하단 서비스 터미널+외부 브라우저)을 각각 기본 세팅으로 확인했다. 정확한 창 좌표나 특정 Space까지 재현하라는 뜻이 아니라 사람이 명령·로그·서비스 화면을 보기 편한 구성이다. Codex가 내부에서 단독 작업할 때는 이 구성이 필수가 아니며, 사용자가 로컬 확인용 세팅을 요청할 때 적용한다. 병원앱 한 제품의 양 OS가 같은8081을 쓰므로 외부 Metro 터미널1개가 맞다. 기공소앱도 함께 실행할 때만 별도 Metro/포트가 필요하며 기기 수대로 터미널을 추가하지 않는다. 이 기준을 공통 `AGENTS.md`·`SESSION_WORKFLOW.md`에 반영하고 로컬 지침에도 동기화한다. 현재 Office8081·웹3000/3005는 유지하고 Lab8082는 꺼진 상태 그대로 둔다. 기존 배치를 불필요하게 변경하거나 앱·서버를 재시작하지 않는다. 기능 구현·검증의 완료/BE 대기 범위는 유지하며 새 요청까지 대기한다.

**최신 실행 상태 — 2026-11-06 외부 Terminal 전환:** 사용자가 앱 실행 로그를 Codex 밖에서 직접 보도록 요청하여, 앱·기기는 유지하고 Office Metro만 macOS Terminal 창으로 옮겼다. 기존 적합한 idle Terminal 창4581을 재사용했고 제목은 `Dentlink Clinic DEV · Metro 8081`, TTY는 `/dev/ttys006`이다. 정확한 `/Users/parkjongsun/Repository/dentlink-app`·`feature/DL-17059@1b1e449d`에서 `yarn react-native start --port 8081 --no-interactive 2>&1 | tee -a /Users/parkjongsun/Library/Logs/Codex/Dentlink/office-metro-8081.log`를 실행한다. 현재 PID31402는 실제 외부 Terminal TTY 소속이며 이전 Codex 내부 PID30872/session83819를 대체했다. 단일8081 리스너·Metro cwd·status running·양 OS Office DEV inspector 재연결·Terminal 창 visible/busy와 연결 로그를 확인했다. iOS 앱PID29923/AndroidPID14629는 유지했고 시뮬/에뮬·앱·로그인·화면을 종료/재시작하거나 웹을 조작하지 않았다. 창 크기/배치는 임의 변경하지 않았다.

- 별도 터미널에서 `tail -n 100 -F /Users/parkjongsun/Library/Logs/Codex/Dentlink/office-metro-8081.log`로 확인한다. 해당 tail만 Ctrl+C로 끝내도 Metro/앱은 유지된다.
- 로그는 로컬 전용(디렉터리0700·파일0600), Git 밖이다. 기록 시작 전 과거 출력은 소급하지 않는다. 현재 Metro의 실행/번들/연결/경고 출력이며 JS console 전체나 네이티브 전체 로그를 추가 수집하는 설정은 아니다. `--client-logs`는 켜지 않았다.
- 앱을 직접 보며 확인할 때는 이번처럼 외부 Terminal에서 실행 명령과 로그를 볼 수 있게 한다. 같은 로컬 미리보기를 다시 실행할 때 위 방식과 경로를 재사용하되 실제 PID·checkout·포트를 확인한다. 외부 Metro 실행 창의 Ctrl+C는 Metro를 종료한다. 별도 `tail` 창의 Ctrl+C와 구분한다. 이번 변경은 실행 환경만이며 제품 코드/PR/배포 변경은 없다. 앱을 계속 켜둔 채 다음 사용자 요청을 기다린다.

**미리보기 재개 — 2026-11-06:** 최종 검증/정리 후 사용자가 병원앱만 시뮬·에뮬에 켜두도록 요청했다. 개인 정본·Office를 ff-only 최신화했고 제품 변경 없이 `/Users/parkjongsun/Repository/dentlink-app`·`feature/DL-17059@1b1e449d`의 같은 DEV/Metro8081로 양 기기를 실행했다. iPhone17Pro/iOS26.5(`5C0E7639-2345-4B3F-9979-56AFDDA1C708`)의 `com.innovaid.dentlink.development`, Android `Dentlink_API_36`/emulator-5554의 `com.innovaid.android.dentlink.development`가 동일 Metro inspector에 연결되고 로그인된 Home을 표시하는 것을 확인했다. 기존 공지는 Close로 닫고 로그인·권한·소속·창 배치는 변경하지 않았다. iOS 기존 소속86/213과 Android1409/1889는 각 저장 상태대로 유지하며, 제품/작업본/서버는 동일하다.

- **지금 유지:** Office Metro8081(PID29832/session89130), Android AVD(PID29559/session91915), iOS DeviceHub 창. Lab8082는 실행하지 않았다. 사용자가 켠 웹·일반 Chrome·IDE는 조작하지 않았다. PID/session은 재개 시 다시 확인한다.
- **실행 메모:** 기존 `yarn start`는 package script의 구식 `--experimental-debugger` 인수 때문에 종료돼 제품 코드 수정 없이 `yarn react-native start --port 8081`로 실행했다. Metro cwd와 양 제품 식별자를 확인했고 새 빌드·재설치·전체 QA를 하지 않았다.
- **다음:** 아래 검증·push 완료 및 BE/정책 대기 범위는 유지한다. 이번 앱 미리보기는 켜둔 채 사용자 직접 확인/새 요청을 기다리며 추가 폴링·구현하지 않는다. 아래 ‘앱 종료’는 직전 마감 당시 상태다.

**최신 마감 — 2026-11-06:** 사용자 요청한 Android 제한 재확인→앱 commit/push·종료→Clinic/Lab 웹 기본 흐름 검증을 완료했다. **현재 확인 범위의 추가 FE 수정 잔여는 없다.** Office `feature/DL-17059@1b1e449d`, Lab `feature/DL-17060@93c5e874`를 push했고 Web `feature/DL-17058@dea89193f`는 이번 재검증에서 추가 결함이 없어 기존 원격 상태를 유지했다. 세 제품 clean·upstream0/0·원격 SHA 일치를 확인했다. PR·merge·배포는 없다.

- **검증:** Android Office/Lab 짧은 재실행·알림/설정 왕복에서 새 ANR/crash0. 최초 멈춤의 원인은 미확정이다. 웹 양 제품 PC/모바일 너비·실제 Clinic 소속 전환/원복·제어한 권한/실패 복구·기존 목적지 연결의 최종15건 통과, pageerror0. [앱 테스트 보고서](dentlink-unified-notification-center-runtime-2026-11-06.md)와 [웹 테스트·중간 요청 결과](dentlink-unified-notification-center-web-runtime-2026-11-06.md)에 실제 API/DEV mock/기기 한계를 구분했다.
- **실행 상태:** 시뮬·에뮬·앱 Metro8081/8082 및 본 세션의 Testing Chrome/드라이버 종료. 사용자 일반 Chrome·창 배치·IDE 웹 서버3000/3005는 유지했다. 설치·로그인·권한 데이터는 보존했다.
- **브라우저 지침:** 일반 Chrome Apple Events JavaScript를 사용자 승인대로 활성화하고 실제 읽기로 검증했다. 이후 Testing Chrome으로 돌아가 검증을 완료했다. Testing Chrome→기존 일반 Chrome→컴퓨터 유즈 우선순위를 공통 지침에 저장하고 로컬 동기화했다.
- **남음:** 새 BE 목록/읽음/삭제/설정/미읽음·실제 푸시 계약 연결, USER/Employee 및 Lab Home 미정 정책, iOS 실제 OS 토글·실제 비OWNER 서버권한 확인. Lab 실제 다중소속은 사용자 확인대로 잔여 범위에서 제외한다. 새 요청/명세 전 추가 폴링·구현하지 않는다.

아래11/6 기록은 위 마감에 이르기 전의 경과다. 과거 ‘로컬 변경·미푸시·기기 유지’ 표현을 현재 상태로 재사용하지 않는다.

**11/6 후속 사용자 확인:** 이번 Lab 앱은 단일소속 전제이며 밀링센터 계정 전환은 이번 소속 검증과 무관하다. **Lab 실제 다중소속 검증은 잔여 작업에서 제외**한다. 아래 과거 ‘다중소속 계정 확보 필요’는 당시 기록이며 현재 완료 조건이 아니다. OS 확인의 잔여는 iOS 실제 OFF/ON 실기기 확인으로 한정하고, Android OS 변경 및 iOS 앱 복귀/배너/팝업/토글 로직의 기존 검증은 유지한다. 현재 확정 범위에서 추가로 재현된 FE 수정 잔여는 없고 제품 수정 commit/push를 완료했다. BE·정책 확정 후 실제 연결/검증은 별도다. Android 일시적 멈춤의 원인 미확정은 별도 관찰 사항이며 해결 완료로 표현하지 않는다.

**검증 작업 방식 재확인:** 사용자는 이번의 요구사항별 실제 실행→기존 동작 대조→실패/지연/이탈/중복 재현→원인 수정→최종 재검증→실제/제어 응답 및 범위 밖 한계 구분이라는 작업 방향을 원하는 방식으로 확인했다. 보고서 형식만의 선호가 아니며, 다음 관련 검증에서도 이 접근을 따른다.

**앞선 후속 — 2026-11-06 앱 4개 축 테스트:** 사용자 기준(OS/소속 전환/권한/기본 알림)으로 Office·Lab 양OS를 검증했다. Office는 실제 활성화 API 전환/원복·다른 병원 크레딧 랜딩, Lab은 실제 단일소속 조회·실패/복구를 확인했다. 새로 발견한 **딥링크 전환 실패 무안내(양 앱)**와 **Lab 실패 deferred 링크 자동 반복**을 보완했다. 앞선 OS2건 포함 로컬 변경은 Office6/Lab4파일이며 **제품 commit/push는 아직 하지 않았다.** 실제/제어 응답·권한/BE/기기 한계를 구분한 [11/6 앱 테스트 보고서](dentlink-unified-notification-center-runtime-2026-11-06.md)가 최신 검증 정본이다. 두 기기는 Office DEV8081로 맞추고 미리보기/로그인/창 배치를 유지한다.

**앞선 후속 — 2026-11-06 OS 알림·앱 복귀 점검:** 사용자에게 보이는 Office/Lab 양 OS에서 알림 설정을 점검하고 FE 누락2건을 로컬 수정했다. Office `feature/DL-17059@933d054b`+5파일, Lab `feature/DL-17060@a6432e2`+3파일이며 **이번 수정은 아직 제품 commit/push하지 않았다.** Android 실제 OS OFF/ON·복귀, iOS 실제 미허용 상태와 제어된 권한 응답 보완 검증을 구분한다. 신규 수신 설정은 아직 DEV mock이며 실제 BE 저장 완료가 아니다. 검증 후 두 기기를 같은 Office DEV/Metro8081로 복원했고 서버·화면은 켜 둔다. 상세는 아래11/6후속 절을 따른다.

**사용자 로컬 확인 재개 — 2026-11-06:** 개인 정본과 세 제품의 clean 상태를 확인하고 `git pull --ff-only` 후 기존 원격 HEAD를 유지했다. Web `/Users/parkjongsun/Repository/dentlink-client-notification-center`·`feature/DL-17058`·`dea89193f`, Office `/Users/parkjongsun/Repository/dentlink-app`·`feature/DL-17059`·`933d054b`, Lab `/Users/parkjongsun/Repository/dentlink-lab-app`·`feature/DL-17060`·`a6432e2`. 사용자가 앱 실행만 요청했으므로 웹/IDE는 실행·조작하지 않았다. 웹은 루트에서 `pnpm dev:clinic`(3000), 별도 터미널에서 `pnpm dev:lab`(3005)로 직접 실행한다. iPhone17Pro(5C0E7639-2345-4B3F-9979-56AFDDA1C708)·Android Dentlink_API_36(emulator-5554)을 둘 다 같은 Office DEV/Metro8081로 실행했고 정상 로그인 화면(Home/Profile)·같은 Metro의 양 제품 식별자를 확인했다. Lab Metro8082도 준비했지만 기기는 Office를 표시한다. Android 시작 중 ANR/번들 로드 실패 화면이 있었고 데이터 삭제 없이 Office만 재시작했다. 재확인 시 ADB reverse 목록이 비어 있어8081/8082/9090 연결을 다시 등록한 뒤 Office가 정상 로드됐다. ANR의 정확한 원인은 단정하지 않는다. 홈 공지는 Close로 닫았고 설치·로그인·권한은 유지했다. 제품 코드 변경/추가 QA/PR/배포는 없으며 앱 미리보기는 켜 둔다. 과거 다른 채팅은 조회·조율하지 않았다.

직전 원격 반영: **2026-11-05 — 웹·병원앱·기공소앱 기본 흐름 재현·수정·최종 검증·commit/push 완료.** Web `dea89193f`, Office `933d054b`, Lab `a6432e2` 원격 반영·clean·upstream0/0을 확인했다. 조회 실패/재시도·미읽음 표시·늦은 소속 전환 응답·OS 권한 미확인 조작·기공소 iOS 오류 안내 가림을 기존 UI/동작 기준으로 보완했다. [이번 실행 근거와 한계](dentlink-unified-notification-center-runtime-2026-11-05.md)를 정본으로 삼는다. PR·merge·배포·신규 BE 연결·최종 제품 QA 완료는 아니다.

**진행 기준 — 2026-11-05:** 이번 재현된 FE 기본 흐름 결함은 보완했고, 현재 승인 범위의 미완 수정은 없다. 신규 BE API·미읽음 집계, USER 설정/집계(#20–22) 및 Lab Home 최근 메시지(#19)는 계속 확정 대기다. 기존 Clinic3000/Lab3005·앱 Metro/로그인/창 배치는 유지했고 두 기기는 같은 Office8081/Home으로 복원했다. 다른 채팅과 기기 사용 충돌은 사용자 승인으로 조율·종료 인계했다. 새 요청 전 자동 폴링·추가 구현·PR·배포는 하지 않는다.

**대기 확인 — 2026-11-05:** 사용자가 이번 작업 마감·메모리 정리 후 대기를 요청했고, 앞서 기기 충돌로 조율한 다른 세션에는 직접 재확인·작업 재개를 지시했다고 알렸다. 이 세션은 기기 점유를 종료했다. 사용자는 다른 업무와 알림센터를 독립적으로 유지하도록 재확인했다. 더 필요한 인계는 없으므로 다른 세션에 추가 전달·응답 요청·진행 조회를 하지 않으며 기기·서버도 재전환하지 않는다. 마감 당시 Office8081/Home 복원은 당시의 검증 결과로만 보존하고, 이후 실제 전면 앱 상태는 다른 작업에 따라 달라질 수 있다. 다음 요청 시 정확한 checkout·Git·실행 소스를 다시 확인한다. 이번 제품 수정·검증·push 완료 및 BE/정책 대기 범위는 그대로다.

직전 push 완료: **2026-11-05 — 최신 Slack/Figma의 OS OFF 배너·팝업과 Shipping 배치를 반영·검증·commit/push 완료.** 양 앱 설정 배너는 OS OFF 동안 상시 표시, 자동 팝업은 기기별1회 유지, 문구·레이아웃은 최신 시안을 따른다. Clinic/Office Shipping은 정책/BE 근거에 따라 Orders 하위 한 번만 표시한다. Web `3f44fc507`, Office `ddf9e766`, Lab `1b328196`. 새 BE 연결·PR·배포·최종 전체 QA 완료가 아니다.

직전 구현: **2026-11-05 — Lab 알림센터 실제 소속 조회·전환 연결**을 기존 API로 구현·검증·commit/push했다. Lab `c6debf246b2a40443a203bbec1c55d6a1266dc29` (`feature/DL-17060`). 실제 소속 목록·활성화를 연결하고 새 소속 알림함을 한 번 복원하며, 가짜 소속 목록은 제거했다. **소속별 미읽음 집계는 추정하지 않고 미제공**이다. 양 OS 실제 단일소속 및 합성 다중소속 검증을 구분했고 실제 다중소속 서버 전환은 테스트 계정 한계로 남는다. PR·배포·최종 QA 단계는 아니다.

직전 구현: **2026-11-05 — Figma399:23417의 Unread 숫자 표시를 Web·Office·Lab에 반영**했다. Web `eb609ddd7`, Office `09a777a`, Lab `91534d2`. All 숫자 없음·Unread 양수만 빨간 배지·0미노출이며, 실제 서버 저장/미읽음 집계는 여전히 명세 대기다. 사용자 확인용 화면 실행은 이후 보류됐고 Cursor 전환을 더 요청하지 않는다. 변경 검증·마감은 아래 Figma 후속 절을 따른다.

상황 점검: **2026-11-05** — BE 설계 변경 없음·Swagger 미배포를 전달받고, 세 제품 코드/Git·Jira·DEV Swagger·정책서 반환 범위를 읽기 전용으로 재대조했다. **Lab 알림센터의 실제 소속 조회·전환은 기존 API로 더 진행할 수 있는 제한적인 FE 잔여 작업**으로 확인했으며, 관련 전부를 BE 대기로 묶던 표현을 정정한다. 이 브레이크포인트 조사와 이후 사용자가 요청한 Figma 구현은 구분한다.

직전 구현 마감: 2026-11-04 — **확정된 알림센터 범위에 맞춰 이메일 작업에서 남은 Android 브라우저 모듈 의존을 양 앱에서 정리**했다. Office `cefac786`, Lab `b92207c`이며 모듈 없는 Android 빌드·양 OS 영향 경로 검증을 완료했다. 누적 네이티브/라이브러리 변경은 없다. 앞선 Credits Email·Lab 밀링 결제 제외도 유지한다. 새 BE 계약·USER 정책/와이어프레임은 계속 대기이며 PR·merge·배포·최종 QA 완료가 아니다.

이전 구현 마감: 2026-11-03 19:19 KST — **Office/Lab 설정 파란 OS 배너의 기기별 1회 영속 처리**를 당시 합의대로 구현했다. **11/5 14:49 Slack 후속으로 배너는 OS OFF 동안 상시 노출로 변경됐으며 아래 최신 정책이 우선한다.** 자동 안내 팝업의 기기별 1회는 별개로 유지한다.

- **현재 지시/완료 범위:** 앱4개 축 테스트·재현 결함 보완·Android 제한 최종 확인·제품 push·종료와 Clinic/Lab 웹 후속 검증·공통 브라우저 지침 반영까지 완료했다. Office6/Lab4파일 수정은 원격 반영됐고 웹은 추가 코드 변경이 없다. 실제 비OWNER 서버권한/iOS 실제 OS 토글/신규 알림·설정 BE 통합은 남는다. Lab 다중소속은 이번 잔여가 아니다. PR·배포 없이 사용자 검토 또는 새 BE/정책 전달 후 재개한다.
- **직전 사용자 확인:** 11/4 사용자가 “요구사항 변경으로 불필요하게 남은 코드를 정상 개발 범위대로 정리한 결과, 추가 심사가 필요한 변경이 없는 것”으로 이해·확인했다. 사용자가 직접 이 결론을 전달할 예정이며 게시 완료로 기록하지 않는다. 제품 커밋·푸시/검증과 로컬 종료는 완료 상태로 유지한다. 당시 ‘즉시 추가할 FE 구현 없음’은 아래11/5 Lab 소속 연결 조사로 보완하며, 조사한 것을 구현 완료로 바꾸지 않는다.
- **추가 자료 확인 — 2026-11-04:** Jira 댓글44798의 설정 템플릿 초안을 현재 세 제품 코드와 대조했고, 후속44802에서 Lab 밀링 결제 제외를 확인했다. 템플릿 초안 자체는 공개 API·BE 배포 완료 근거가 아니다. 후속 구현은 아래 제외 항목 반영에 한정한다.
- **상태 읽는 순서:** 이 문서 최신 상태 → [11/6 웹·브라우저 마감](dentlink-unified-notification-center-web-runtime-2026-11-06.md) → [11/6 앱 테스트](dentlink-unified-notification-center-runtime-2026-11-06.md) → [11/5 기본 흐름 재검증](dentlink-unified-notification-center-runtime-2026-11-05.md) → 필요한 경우 [11/3 앱 화면별 실행 근거](dentlink-unified-notification-center-runtime-2026-11-03.md)·[이전 상세 이력](archive/dentlink-unified-notification-center-2026-11-03-worklog.md). 과거 HEAD/진행 중/입력 대기 문구를 현재로 재사용하지 않는다.
- **기획 근거:** Notion 정책서와 확인한 Figma/Slack을 대조하되 최신 명시적 사용자 정정을 우선한다. 오늘 필요한 PRD 5-2~5-5/#14는 재대조했고 일부 조회 누락 블록이 있어 전체 본문·댓글을 완전 최신 조회했다고 주장하지 않는다. 이번 마감은 외부 자료 전수 재조사가 아니다.

## 2026-11-06 후속 — OS 알림 변경·복귀와 FE 분리 보완

- **기준:** 11/5 최신 요구대로 설정의 파란 배너는 OS OFF 동안 계속 표시하고 자동 안내 팝업만 기기별1회다. 이전 ‘배너1회’ 요구로 되돌리지 않는다. Push선택→OS설정→정상복귀/허용 시 선택 항목만 ON, 허용하지 않음·취소·흐름 이탈 시 기존값 유지다. 현재 새 알림센터 화면과 설정은 DEV mock으로 실제 서버 저장과 분리한다.
- **발견/수정1:** Office Android 실제 OFF→ON에서 기존 PermissionProvider가 legacy upsert를 호출하는 것을 재현했다. 호출1건은 임시 런타임 interceptor로 전송 전에 차단해 실제 서버전송0이다. 양 앱 `PermissionProvider`에서 DEV 신규 미리보기의 기존 자동초기화를 차단했다. 실제 권한 조회/상태·스토리지 갱신과 비DEV 기존 제품 동작은 유지한다. 수정 후 양 앱 실제 Android 복귀에서 legacy 호출0을 확인했다. 기존 API가 모든 설정을 ON으로 만든다는 의미로 확대하지 않는다.
- **발견/수정2:** Office 실제 화면 컴포넌트 테스트에서 화면 blur 후 지연된 권한 완료가 이전 선택을 켜는 결함을 먼저 재현했다. 양 앱 `useNotificationPermissionRequest.cancelPending`으로 대기 선택과 진행 중 조회 결과를 무효화하고, 화면 blur에 연결하며 적용 직전에 focus도 확인한다. OS 설정의 AppState 왕복은 정상 유지한다. 앱/계정/소속 전환이나 재시작을 넘어 선택을 복구하지 않는다.
- **Office Android 실제:** 네이티브 설정 OFF→앱 재진입 시 배너·Push 안내, 취소/허용하지 않고 복귀 시 미변경, ON복귀 시 선택한 Design Push만 ON·비선택 Updates Push는 OFF 유지·배너숨김을 확인했다. 두 항목 OFF 초기값은 기존 mock store의 제어된 fixture이며 서버 저장값이 아니다. 자동 팝업은 해당 확인키만 초기화해 최초 노출/실제 layout 후 저장을 확인하고, 앱 완전 재실행 시 재노출하지 않으며 설정 배너는 계속 보이는 것을 확인했다.
- **Lab Android 실제:** 동일 기기 쌍을 Lab DEV/Metro8082로 함께 전환했다. 실제 OS OFF·재시작 후 배너/안내, 허용하지 않은 복귀 시 두 Push OFF 유지, OS ON복귀 시 Design만ON/UpdatesOFF·배너숨김·legacy 호출0을 확인했다. 기존 확인키true에서 자동팝업은 재노출하지 않았다. 초기 OS는 ON이었고 최종 ON으로 복원했다.
- **iOS 범위:** Office 네이티브 권한은 granted였으나 이 iOS26.5 시뮬레이터의 Settings/앱설정에 Notifications 토글이 없어 실제 OFF→ON 조작은 검증하지 못했다. 네이티브 권한 조회 함수의 일시적인 blocked 응답으로 배너·자동팝업·취소·미허용복귀를 확인하고 원래 granted 응답으로 복원하여 선택항목만ON·배너숨김·legacy 호출0을 확인했다. Lab은 실제 denied 상태에서 배너·안내·OS설정왕복/미변경을 확인했으며, ON 경로만 일시적인 granted 응답으로 보완했다. 실제 iOS OS 토글 성공으로 기록하지 않는다. 모든 주입은 원복하고 앱 재시작으로 제거했다.
- **최종 코드 검사:** Office 관련 Jest26/26, Lab 기존 affiliation-switch24/24, 양 앱 기존 pushPreference 각3, Provider 실제컴포넌트 임시 하네스8(DEV 호출0·비DEV 기존 호출 유지)과 변경파일 lint/diff-check가 통과했다. Lab 테스트 파일은 저장소 지침에 따라 추가/수정하지 않았다. 독립 diff검토에서 추가 명확한 결함은 없었다. 화면이탈 race의 근거는 컴포넌트/훅 회귀이며, 별도 기기 race 주입 시도는 pending조회가 시작되지 않아 유효 증거에서 제외했다.
- **검증 중 주의:** 새 hook 편집 중 Office iOS FastRefresh의 `Rendered more hooks than during previous render`가 나타났으나 완전 종료/재실행한 최종 코드에서는 영향 경로에서 재현되지 않았다. Android 알림허용 취소 때 프로세스 재시작/번들 재로딩을 관찰했으며 앱 크래시로 단정하지 않는다. Lab 첫 Maestro `launchApp` 경로는 도구 기본 권한허용이 OS OFF를 되돌려 유효 검증에서 제외하고, ADB실행/실제설정/권한을 변경하지 않는 화면조작으로 다시 통과했다. 초기 테스트의 없는 selector 실패·전환 중 캡처도 제품 결함으로 기록하지 않는다.
- **기기/원복:** iPhone17Pro/iOS26.5 `5C0E7639-2345-4B3F-9979-56AFDDA1C708`, Android `Dentlink_API_36/emulator-5554`. Office 두 기기 OS허용ON, Lab Android ON/iOS denied 원상 유지. mock설정·기존함수·확인키를 원복했다(OfficeAndroid true/iOS null, Lab두기기true). 로그인·소속·설치 데이터는 보존했다. Lab을 종료하고 양 기기를 Office DEV/8081의 정상 Home으로 복원했다. 사용자 창 위치/크기·웹/IDE는 변경하지 않고 Metro8081/8082와 미리보기를 유지한다.
- **근거:** `/tmp/notification-android-final-on-1106.{json,png}`, `/tmp/notification-android-first-notice-1106.png`, `/tmp/notification-android-notice-restart-1106.png`, `/tmp/notification-android-banner-reenter-1106.png`, `/tmp/notification-ios-final-{off-return,on}-1106.json`, `/tmp/notification-lab-{android-final-on,ios-on-state}-1106.json`, `/tmp/notification-lab-ios-off-return-1106.json`, `/tmp/notification-lab-ios-controlled-on-1106.png`, `/tmp/notification-office-restored-{ios,android}-1106.png`; 회귀 `/tmp/notification-focus-{before,after}-1106.log`, Provider `/tmp/notification-permission-provider-1106.cjs`. 임시 증거는 로컬파일이며 장기 재실행을 보장하지 않는다.
- **남음/다음 시작점:** 실제 수신 설정 저장·재조회·다른 기기 최신 설정·저장실패 처리는 신규BE 계약 연결 후 확인한다. 새 알림센터를 비DEV에서 활성화할 때 legacy Provider 경계를 함께 최종 전환해야 한다. 실제 iOS OS OFF→ON은 Notifications 설정을 제공하는 환경/실기기에서 추가 확인이 필요하다. 제품로컬 변경 Office5/Lab3이 남았으므로 차후 commit/push 상태를 혼동하지 않는다. 이번에 새 API·네이티브/의존성·이메일·PR·배포는 변경하지 않았다.

## 2026-11-05 마감 — 세 제품 기본 흐름 재현·보완

- **사용자 우려에 대한 결론:** 단순 소속 전환 무반응은 FE 버그였고, 추가 리뷰에서도 정상 경로만으로 놓치기 쉬운 실패·지연·화면 이탈 문제가 실제로 재현됐다. 아래 과거 후보표의 항목은 이번 승인 후 재현·보완했으며 실제/제어된 응답/미검증을 [실행 기록](dentlink-unified-notification-center-runtime-2026-11-05.md)에 분리했다. 모든 조합의 무결성을 보증하거나 새 BE 미완성을 이번 FE 오류의 원인으로 돌리지 않는다.
- **Web `dea89193f`:** 가짜 다른 소속 미읽음 점 제거, Lab 전환 불가 상태의 캐시 진입점 제거, Clinic/Lab 소속 조회 오류·재시도·로딩 연결. Clinic5/Lab4 회귀 및 실제 로그인 PC·모바일 기본흐름, Clinic 실제 소속 전환/실패/원복 통과. Lab 실제 단일소속 한계 유지.
- **Office `933d054b`:** 화면 이탈 후 늦은 소속 응답 무효화, 직원정보 로딩·재시도, OS 권한 미확인 중 직접 Push만 잠금. 관련29테스트와 양OS 최종 영향 흐름을 확인했다. 정상 조회는 실API, 전환 실패·지연/권한 경계는 제어된 응답이며 실제 서버 쓰기를 차단했다.
- **Lab `a6432e2`:** 소속 재조회 실패 시 기존 행 유지·최초 실패 Retry, OS 권한 미확인 조작 보호, iOS 시트 뒤 오류 Toast 가림을 dismiss 완료 후 기존 문구1회로 수정. hook24·화면 격리8 및 양OS 최종 표시/재시도/설정·인박스 복귀 통과. 단일소속 실계정+합성 다중소속임을 구분했다.
- **기준선/남음:** 변경 lint·관련 회귀 통과. 앱 전체 타입은 Office6/Lab5 기존 오류 동일이며 웹 기존 번역 감사 누락/시트 충돌은 덮지 않았다. 새 알림 REST·설정 저장·미읽음 집계·푸시 읽음/클릭 연결·USER 후속 정책은 대기다. 기존 정책/설정 부모·하위 관계·Email 동작·실시간 동기화 제외·이메일 별도 범위는 유지했다.
- **원복/인계:** 테스트 주입·소속/계정/mock 상태를 복원했고 실제 native 권한·설치/로그인은 유지했다. 동일 iPhone17Pro·emulator5554를 Office8081/Home으로 복원, 웹3000/3005와 Metro는 유지했다. 다른 채팅의 Lab DL17262와 기기 충돌은 사용자 승인 메시지로 점유를 조율하고 완료 인계했다. 이전 혼선 캡처는 최종 Office 검증에서 제외했다.
- **Git/마감:** 세 제품 각각 최종 소스 hash를 검증 코드와 대조하고 원격 SHA 일치·clean·ahead/behind0/0을 확인했다. 개인 컨텍스트의 이 문서와 실행 기록만 commit/push한다. PR·merge·배포·Slack/Jira/Notion/Figma 변경은 없다. 이후 새 명세/사용자 요청을 기다린다.

## 2026-11-05 후속 — 추가 기본 흐름 점검과 디자인 미확정 기록

- **사용자 전달:** 기존 병원 선택과 API가 같은 건은 디자이너와 논의했고 기존 UI를 고려할 예정이나 디자인은 아직 확정되지 않았다. [Figma48:12796 댓글1995951639](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4?node-id=48-12796&m=dev#1995951639). 이번 도구에서 댓글 원문에 접근되지 않았고 해당 댓글 번호의 알림 메일도 없었으므로 사용자 전달을 근거로 기록한다. 새 UI 확정/반영 완료로 바꾸지 않는다.
- **사용자 우려/답변:** 가볍게 둘러봐도 기본적인 병원 전환이 안 되는 것은 웹에서도 앱 크래시와 비슷한 신뢰 문제이며, 웹·Office·Lab 전체에 유사 문제가 남을 가능성을 물었다. 기존 클릭 무반응은 신규 BE 미완성이 아니라 FE 조회 상태 처리 버그였고 수정 전/후 테스트로 원인을 확인했다. 정상 경로 검증만으로 ‘FE 추가 작업 없음’이라고 보고한 범위가 지나치게 넓었다. 완료한 개별 수정과 전체 기본 흐름의 신뢰성은 구분한다.
- **이번 범위:** 세 제품 최종 HEAD/clean을 확인하고 알림 진입·설정·소속 선택/전환의 기존 UI 및 loading/error/empty·중복·소속/계정 변경·화면 이탈을 독립 읽기 리뷰했다. 아래는 코드상 연결 누락/위험이며 이번에 실제 화면 재현·제품 수정·추가 전체 QA는 하지 않았다.

| 대상 | 코드에서 확인한 잔여 / 재현할 조건 | 근거·다음 확인 |
| --- | --- | --- |
| Clinic/Lab Web | 실제 단일소속 host에도 mock 가짜 소속2개의 미읽음을 합산해 현재 알림을 모두 읽어도 헤더 점이 남을 수 있음 | `NotificationCenterMock.tsx`65–98/164. 실제 다른 소속 미읽음을 추정하지 않고 현재 제공된 preview 상태와 표시 관계를 재현·정리 |
| Lab Web | canSwitch=false가 돼도 캐시된 소속이 있으면 목록은 표시되고 클릭 guard만 막을 수 있음 | `NotificationCenter.tsx`57–62/85–94/166–184. 기존 `LabSwitchModal`은 노출 자체를 canSwitch로 제한. 일반 소속 변경 시 cache clear 경로가 있어 조건부 위험이며 실제 갱신 경계 재현 필요 |
| Clinic/Lab Web | 첫 소속 GET 실패와 실제 다른 소속0개를 같은 값으로 처리해 진입점이 없어짐 | host `employers.length ? ... : null`. 기존 Lab 선택창의 loading/error/retry/empty 패턴과 대조해 재현. 새 BE API 없이 확인 가능 |
| Office | A→B 전환 대기 중 같은 A 소속 딥링크가 다른 화면으로 reset해도 늦은 B 응답이 소속을 바꿀 수 있는 경로 | `NotificationCenterScreen.tsx`170은 `handleChangeEmployee`의 유효성 callback을 넘기지 않음. helper103–129는 auth/소속만 확인. 다른 계정/소속 보호는 있으나 화면 이탈 경계는 별도 기기 재현 필요 |
| Office | 기존 employee/권한 조회 전·실패 시 설정 sections=[]로 빈 카드 영역만 보임 | `NotificationCenterScreen.tsx`117–134/`NotificationSettings.tsx`76. 공통 오류 Toast와 별개로 조회 중/실패/설정 없음의 구분 및 기존 재시도 패턴 확인 |
| Lab app | 선택 전 소속 재조회가 실패하면 캐시가 있어도 isError 때문에 otherLabs=[]가 되어 시트가 비고 진입배너도 사라짐 | `useNotificationLabSwitch.ts`25–42/101–103, screen187, sheet131. enabled:false query여서 같은 화면 즉시 재시도 없음. 기존 검증의 ‘활성화 실패 후 행 복구’와 다른 분기이며 집중 재현·보완 필요 |
| Lab app | OS 권한 조회 전/실패를 blocked=false로 취급해 Push ON 안내를 건너뛸 수 있음 | screen52/77–81/107–110, `NotificationSettingsGroup.tsx`38–54. 실제 저장은 mock이지만 FE 상태 연결 문제 후보. 권한 불명/확인 중을 구분하고 Office의 같은 경계도 함께 확인 |
| Lab app | 열린 iOS 선택 시트 뒤에 오류 Toast가 가려질 가능성 | `CustomBottomSheetModal`의 FullWindowOverlay와 App root Toast 레이어가 다름. 기존 runtime은 행 복구만 증명하며 Toast 가시성 결함으로 확정하지 않았음. 실제 캡처로 확인 후 판단 |

- **다음 시작점:** 위 항목을 사용자 흐름으로 재현하고 문제로 확인한 것만 기존 제품 패턴으로 보완한다. 새 디자인/카피/정책을 임의로 만들지 않는다. 특히 웹 Clinic/Lab 및 앱 Office/Lab 양 OS에서 진입→조작→결과와 조회 지연/실패→복구, 닫기/화면 이탈의 관찰 결과를 구분한다. 앞선 통과 근거를 재사용하고 무관한 앱 전체 기능/역할 조합을 늘리지는 않는다. 현재 코드의 미완 BE 연결과 별개인 기본 기능 안정화가 우선이며, 이 목록을 실제 재현/수정 완료로 표현하지 않는다.

## 2026-11-05 후속 — 소속 선택 무반응·목록 차이·웹/앱 로딩 표시

- **사용자 질문에 대한 결론:** Clinic 기존 `OfficeSelectListModal`과 알림 `NotificationCenter` 모두 `useUserOwnEmployeeListQuery("activate")`로 `GET /office/users/own/employee`를 조회하고, 이름은 같은 `employer.name`을 표시한다. 활성화도 같은 `PATCH /office/employee/activates`다. 기존 선택창은 현재 병원을 체크해 맨 위에 표시하고 알림의 ‘다른 병원’ 목록은 현재 소속을 제외한다. 현재 소속 유무로 목록이 다르게 보인다는 사용자의 추정이 맞으며 다른 API/가짜 소속으로 대체한 것이 아니다. 알림에만 있던 선택사항 `employer.id` 필터는 실제 전환 식별자인 employee id를 기준으로 정리했다. 이 누락 가능성과 클릭 무반응은 서로 다른 문제다.
- **웹 원인:** `affiliations.isFetching`을 클릭 함수에서만 읽고 렌더에서 구독하지 않아, 캐시가 있는 재조회 중 부모 렌더 후 동일한 데이터가 반환되면 클릭 함수에 과거 조회 중 상태가 남을 수 있었다. 실제 query가 idle인데 화면 버튼은 활성 상태이고 API 호출은0회인 경로를 수정 전 코드에서 재현했다. 렌더에 조회 상태를 연결하고 `isLoading`/`isSwitching`을 구분하여 목록 영역에 기존 DLDS `LoadingSpinner(85px)`를 표시한다. 조회 중 닫기는 허용하고 실제 활성화 중 중복/닫기 방지는 유지한다. Lab 웹의 같은 사용처에도 반영했고 기존 쓰기/업로드 보호 조건은 변경하지 않았다.
- **웹 검증·마감:** 수정 전 실패/수정 후 통과한 회귀 테스트2개(동일 데이터 재조회 후 전환, 선택사항 employer id 누락)를 추가했다. 기존 저장 로그인으로 실제 Clinic3000에서 조회 지연→목록 복구, 합성 활성화503→기존 소속 유지, 실제 활성화 지연→성공→원 소속 복귀를 확인했다. 실제 공용 모달 PC1280/모바일390에서 로딩/닫기/활성화 중 잠금/복구와 pageErrors0을 확인했다. 실제 Lab 웹 다중소속 전환의 추가 증거는 아니다. 변경 lint·Clinic/Lab/Admin 타입·필수 push 훅(lint 오류0, Admin guard9, configs21, hooks32, coverage 기준) 통과. Web4파일 `fe17a40748dcbd9b66b17ccd4c3ab61fb9853168` push 완료·원격 일치·clean·0/0이다. 근거 `/tmp/notification-switch-final-1105.cjs`, `/tmp/notification-selector-ui-results-1105.json`, `/tmp/notification-clinic-refetch-before-1105.log`, `/tmp/notification-switch-web-{commit,push}-1105.log`.
- **Office 변경·검증:** 기존 일반 소속 전환의 `ModalLayout + Spinner36`을 재사용해 시트를 닫은 뒤 진행 중임을 표시하고, 동기 ref로 중복 선택/시트 재열기를 막았다. API·문구·실패 정책은 유지한다. 동일 최종 코드/DEV/8081의 iOS·Android에서 실패 시 소속 유지, 지연 중 dim/spinner, 중복 방지, 실제 서버 전환 및 원 소속 복귀를 확인했다(각 OS 실제 PATCH2건, 다른 쓰기0). 실패 첫 선택은 기기 UI 터치, 지연/중복/복원은 실제 화면 callback+기기 캡처로 검증했으며 전부 수동 E2E라고 확대하지 않는다. 주입·인터셉터·임시 상태를 복원했다. lint/diff 통과, 전체 타입은 기존6진단과 동일하다. Office1파일 `52bbdfa179fdd1034653c12f968606b2bc8bfdb7` push 완료·원격 일치·clean·0/0. 근거 `/tmp/office-notification-switch-loading-runtime-1105.md`.
- **Office 검증 도구 한계:** 최초 iOS Maestro 검증에서 XCTest의 `XCTAutomationSession initWithAccessibilityFramework:dataSource:` SIGSEGV와 앱/SpringBoard 종료가 관찰됐다. 변경 RN 코드의 호출 스택은 아니므로 제품 결함으로 단정하지 않았다. 기존 로그인으로 재실행하고 XCTest를 사용하지 않은 최종 코드 검증에서는 종료가 없었다. 전체 무크래시 보장으로 표현하지 않는다.
- **Lab 변경·검증:** 같은 stale 상태 버그는 확인되지 않았으나 조회/선택 재조회/활성화 동안 목록이 조용히 비활성화돼 기존 `LoadingSpinner`로 진행 표시를 추가했다. `useNotificationLabSwitch`의 `isFetching`을 렌더에 연결하고 목록은 로딩 동안 항목 대신 스피너를 표시한다. 기존 취소·잠금·오류 토스트는 보존한다. 대상 lint/diff·훅21테스트 통과, 전체 타입은 기존5진단만 남는다. 실제 계정은 단일소속이므로 auth/권한을 바꾸지 않고 목록 응답에 합성 소속1개를 넣어, iOS·Android 같은 최종 코드/DEV/8082에서 최초 조회→행 복구→실제 항목 터치→선택 재조회/활성화 대기→합성 실패→원 소속/행 복구를 확인했다. 실제 PATCH를 보내지 않았으며 성공한 서버 다중소속 전환으로 확대하지 않는다. 양 OS 검증 중 크래시/error overlay는 관찰하지 않았다. Android 자동화 도구의 spinner 애니메이션 대기는 제품 오류와 구분한다. 원 service/query 상태·interceptor를 복원하고 switching=false/pending없음/auth동일을 확인했다. runtime 파일3개 SHA를 commit 직전 대조했고 Lab `a5b4480bd8555405c57d523f459333e67a24bfc6` push·원격 일치·clean·0/0 완료. 근거 `/tmp/lab-switch-loading-runtime-1105.md`, `/tmp/lab-switch-loading-sourcehash-1105.json`.
- **공통 지침:** 웹에서 보고된 문제라도 같은 동작/실패 가능성이 있는 앱을 함께 좁게 확인한다. 조회/실행 때문에 동작할 수 없다면 해당 영역에 제품의 기존 로딩을 보여 주며 클릭을 무표시로 버리지 않는다. 새 디자인이 없다는 이유로 기존 로딩 동작을 생략하지 않는다. 이를 `DEVELOPMENT_STYLE.md`에 보강했다.
- **계속 남는 범위:** 실제 알림 목록/읽음/설정/미읽음과 USER 정책 등 기존 BE/정책 대기는 변경하지 않는다. 실제 소속 API를 쓰는 것과 알림 본문/mock 데이터를 구분한다. Lab 실제 다중소속 계정으로 서버 전환 검증은 계정 확보가 필요하다. 이번 후속은 소속 전환 버그/피드백 보완이며 알림센터 전체·최종 QA·PR/배포 완료가 아니다.
- **마감/사용자 로컬:** Web `/Users/parkjongsun/Repository/dentlink-client-notification-center`·`feature/DL-17058`, Office `/Users/parkjongsun/Repository/dentlink-app`·`feature/DL-17059`, Lab `/Users/parkjongsun/Repository/dentlink-lab-app`·`feature/DL-17060` 유지. 기존 Clinic3000/Lab3005와 Office8081/Lab8082 서버는 종료/대체하지 않았다. 양 기기는 Lab 검증 후 같은 Office8081/DEV/Home으로 복원했고 창 위치/크기·브라우저 그룹은 유지했다. 사용자 일반 Chrome은 JS 자동제어 설정을 바꾸지 않았고 실제 로그인 검증은 별도 headless 세션에서 했다. 그 과정에 기존 DevTools의 열린 탭/페이지 내 상태는 바뀔 수 있으므로 표시 창 자체의 모든 조작을 검증했다고 주장하지 않는다. `setup-local-codex.sh` 공통 지침 동기화 완료. 질문/처리/검증/미완 범위를 보고하고 추가 요청을 기다린다.

## 2026-11-05 후속 — 기존 토스트 연결·웹/앱 공용 UI 사용 감사

- **사용자 기준:** 새로운 요구/디자인이 아닌 일상적인 동작은 제품의 기존 UX를 따른다. 같은 컴포넌트를 가져와 임의 위치/호출 방식으로 표시하는 것도 올바른 재사용으로 보지 않는다. 공유 컴포넌트 자체의 버그와 사용처의 의도적 차이를 구분한다. 이를 `AGENTS.md`와 `DEVELOPMENT_STYLE.md/Existing UI First`의 웹·앱 공통 지침으로 기록했다. 새 화면/정책을 ‘상식’으로 발명하라는 뜻은 아니다.
- **Web 원인·수정:** `NotificationCenterMock`가 공용 DLDS Toast를 사용하되 `modal-root` Portal·`BOTTOM_CENTER`·별도 state/타이머로 직접 렌더했다. 이 경로를 제거하고 Clinic/Lab의 기존 `useToast.openToast`를 `onShowToast`로 전달한다. 기존 전역 ToastMessage가 위치/레이어/3초 표시를 처리하며 PC 우측 상단·모바일 헤더 아래로 통일한다. initialOpen 한 구간을 ref로1회 소비해 불안정한 callback identity/StrictMode 재실행으로 중복 표시하지 않으며 다음 전환은 정상 허용한다. 실제 소속 활성화/목적지 준비 조건·메시지 문구·실패 처리·읽음/미읽음 데이터는 변경하지 않았다.
- **Web 추가 감사:** 알림 진입·설정·소속 선택·모달의 닫기/뒤로가기·포커스/스크롤 복원·Dropdown/Switch/Checkbox를 기존 공용 구현과 비교했다. 토스트/앞선 아이콘 외 추가로 수정할 명확한 이탈은 찾지 못했다. PC 팝업/모바일 전체 화면은 확인된 요구이고 헤더 종의 IconBadge hover는 기존 공통 동작이므로 유지한다.
- **Office 감사:** 정확한 `feature/DL-17059@be825ad6`·최신 origin·clean을 확인했다. 전환 Toast.show(success/error)는 기존 EmployeeProfile과 같은 CustomToast→공통 ToastMessage 경로(bottom55/2초)이며 위치/renderer override가 없다. Popup·CustomBottomSheetModal·Layout/Header·Switch·Typography/Icon 및 추가 목록의 Layout/Spinner/Chip/RootStack을 재사용한다. 빨간 배지/OS배너/335폭 팝업 등은 확인된 Figma/웹모바일 기준 차이여서 유지한다. 근거 `/tmp/office-notification-common-ui-audit-1105.md`.
- **Lab 감사:** `feature/DL-17060@193ee8b5`·최신 origin·clean을 확인했다. RootNavigator/useNotificationLabSwitch의 토스트는 공통 Toast.show→CustomToast/appToastConfig(bottom55/2초)를 사용한다. disableLabI18n은 이미 번역된 소속명 문장의 중복 번역 방지이며 스타일 차이가 아니다. Layout/Header·CustomBottomSheetModal·Switch·useUiStore.popup 재사용을 확인했다. 헤더50/팝업335/Unread pill은 명시 디자인이라 유지한다. 양 앱은 코드/기기/Metro 변경이 없어 기존 최종 코드 런타임 근거를 재사용하며 새 전체 QA 완료로 확대하지 않는다.
- **Web 검증:** 실제 `NotificationCenterMock + 각 제품 useToast + ToastMessage`를 임시 headless Chromium에서 Clinic/Lab × PC1280/모바일390으로 렌더했다. PC top85/92·right20, 모바일 top77/72·left12(기존 제품 헤더 여백) 및 단일 토스트를 확인했다. StrictMode/연속 재렌더1회·3초 자동 닫힘·다음 진입 재표시·진입 소비 후 재표시 없음 통과, pageErrors0. 원본 코드 diff를 별도 읽기 리뷰했고 계정/소속 key·준비 후 진입 경계는 보존됐다. scoped ESLint/diff 및 commit 훅의 Clinic/Lab/Admin 타입검사 통과. 근거 `/tmp/notification-toast-results-1105.json`, `/tmp/notification-toast-check-1105.cjs`, `/tmp/notification-toast-{clinic,lab}-{1280,390}-1105.png`. 사용자 실제 로그인/다중소속 서버 전환을 이번에 재실행한 증거는 아니다.
- **마감:** Web3파일 `38153dc1a58ba601a26238d0b247f61388a9d9da` commit/push·원격 SHA 일치·clean·ahead/behind0/0 확인 완료. 필수 push 훅의 Clinic/Lab/Admin lint 오류0(기존 경고 유지), Admin guard9·configs21·hooks32·coverage baseline 검사 통과. 근거 `/tmp/notification-toast-push-1105.log`. 제품 공용 토스트 자체·앱 코드·새 API·Jira/Notion/Slack·PR/배포는 변경하지 않았다. 사용자 미리보기 서버/브라우저/기기는 그대로 유지하고 후속 요구 또는 BE/정책 확정을 기다린다.

## 2026-11-05 후속 — 웹 아이콘 버튼 hover/pressed 보완

- **요구·근거:** 사용자가 웹 톱니바퀴의 길게 누르기·설정 X의 hover 이상을 지적하고 동일 방식 아이콘까지 디자인대로 수정·검증·commit/push하도록 승인했다. Figma `QLIzKYWzFFlptCYzN36Iq4`의 인박스 헤더 `I89:13848;48:10910`, 설정 헤더 `I167:25417;98:20975`와 아이콘 `I89:13848;48:10916`, `I167:25417;98:20983`, `I167:25417;98:20978`를 design context·스크린샷으로 대조했다. 해당 아이콘은24px이며 별도 네모 배경·테두리 상태의 지정 근거를 찾지 못했다.
- **원인·변경:** DLDS ghost/black Button의 hover gray100·pressed gray300와 기본 radius6이 남아 있었다. `NotificationUI/NotificationIconButton.tsx`에서 기존 Button을 국소 확장하고 투명 배경·border/radius0·24px 중앙정렬을 적용했다. 인박스 뒤로가기/설정, 설정 뒤로가기/X, 소속 선택 X의5곳에서 재사용한다. 기존 SVG·색상·onClick·aria-label·설정 복귀 식별자·소속 전환 중 disabled를 보존했다. 공용 Button의 키보드 focus-visible 표시도 유지한다.
- **범위 점검:** 새 NotificationUI와 Clinic/Lab 알림 진입부를 확인했다. 기존 헤더 종의 IconBadge hover는 별도 공통패턴이므로 이번 ghost Button 보완과 구분하며 변경하지 않았다. 텍스트 버튼·필터·목록 행·토글·전역 DLDS/DLOS·앱·API는 변경하지 않았다. Storybook/제품 테스트용 화면도 추가하지 않았다.
- **검증:** 실제 최종 컴포넌트를 임시 headless Chromium에서 렌더하여 Clinic/Lab × PC1280/모바일390의18개 아이콘 상태를 확인했다. 기본/hover/pressed 배경 투명·border0·shadow없음·24px SVG, 포인터 조작 outline없음, Tab focus-visible2px, Enter/Space, 설정 진입/뒤로가기/닫기/모바일 목록 닫기 및 소속 선택 중 닫기 비활성화가 통과했고 pageErrors0이다. 눌린 상태의 톱니/X/뒤로가기 캡처도 Figma 원본과 시각 대조했다. 변경 scoped ESLint·diff-check와 commit 훅의 Clinic/Lab/Admin 타입검사가 통과했다. 근거 `/tmp/notification-icon-results-1105.json`, `/tmp/notification-icon-check-1105.cjs`, `/tmp/notification-icon-*-pressed.png`. 이 검증은 실제 컴포넌트 상태 검증이며 사용자 표시 창·서버 API 전체 QA로 확대하지 않는다.
- **검증 과정:** 최초 ESLint 호출은 저장소의 기존 중첩 Storybook/react-hooks 버전 충돌로 실행되지 않아 설정 변경 없이 `--no-eslintrc --config shared/ui/.eslintrc.cjs --resolve-plugins-relative-to shared/ui`로 통과했다. 임시 브라우저 스크립트의 포커스 transition 대기·React 재렌더 대기·모바일 모달 진입 순서를 보완한 뒤 최종18건을 통과했으며 이는 제품 오류 수정과 구분한다.
- **Git/다음 시작점:** Web `feature/DL-17058`·`39689690c81c4f70e8183366be8fe0d78b8d2bee`(4파일)로 commit/push했고 `ls-remote` 원격 SHA 일치·clean·ahead/behind0/0을 확인했다. 필수 push 훅의 Clinic/Lab/Admin lint는 오류0(기존 warning 유지), Admin guard9·configs21·hooks32·coverage baseline 검사가 통과했다. 근거 `/tmp/notification-icon-push-1105.log`. 기존 PR은 없으며 새 PR·배포·앱 재실행·사용자 웹 서버/창 배치 변경은 없다. 사용자 로컬 확인 또는 후속 정책/BE 계약 변경을 기다린다.

## 2026-11-05 후속 승인 — 제품 commit/push·앱 다시 실행

- **원격 보존:** Web `6a0bd7caf1dc05502730e1d85b69442cc461586f`(시간 표시5파일), Office `cbd7a41`(헤더)→`be825ad6c0ad9cf08c7ee64bb5f52d721ef0ea64`(시간/배너), Lab `4765855`(헤더)→`b0372cd`(시간/번역)→`193ee8b5668f345357bea5dd9d9a6fd9ffb90b5d`(배너). 각 기존 feature/DL-17058·17059·17060에서 승인 파일만 commit/push했고 원격 ls-remote 일치·clean·upstream0/0를 확인했다. 새 branch/worktree·PR·merge·배포는 없다.
- **검증 재사용/필수 검사:** 앞선 최종 코드와 동일함을 소스 hash로 확인해 Web33경계/6렌더·Office양OS/Jest10·Lab양OS/경계20/Jest3 근거를 재사용했다. Web commit/push hook의 Clinic/Lab/Admin 타입·lint 오류0(기존 경고만), Admin guard9·shared configs21/hooks32·coverage 검사를 통과했다. 앱의 기존 타입 진단 Office6/Lab5는 이번 추가 오류가 아니며 신규 변경은 없다.
- **앱 미리보기:** 시작 시 두 기기/Metro가 종료된 상태여서 기존 설치·로그인을 유지해 재실행했다. Office8081 PID93362/session66913(cwd dentlink-app), Lab8082 PID93363/session90547(cwd dentlink-lab-app), Android AVD Dentlink_API_36:5554/session2873, iPhone17Pro/iOS26.5 UDID5C0E7639-2345-4B3F-9979-56AFDDA1C708. 실행 ID는 재개 시 재확인한다. 두 기기 모두 Office8081의 정확한 앱 식별자로 연결됐으며 홈 공지를 Close로 닫고 벨→알림함을 실제 터치해 열었다. 기존 권한·계정·소속·설정은 변경하지 않았다. 실제 표시 창까지 캡처해 정상 알림함을 확인했으며 새 API 연결이나 전체 QA 재실행 근거로 확대하지 않는다.
- **iOS 표시 도구:** 이 Mac은 기존 Simulator.app 경로 대신 `/Applications/Xcode.app/Contents/Applications/DeviceHub.app`을 사용한다. `open -a <해당 경로> --args -CurrentDeviceUDID <기존 UDID>`로 기존 기기 창을 표시했다. Accessibility process 이름은 DeviceHub, CoreGraphics 창 owner는 Device Hub다. 기존 창 위치/크기를 임의 조정하지 않았다.
- **근거/마감:** `/tmp/office-final-pushed-{ios,android}-1105.png`, 실제 창 `/tmp/office-preview-visible-{ios,android}-1105.png`; 기존 서버를 덮어쓰거나 웹/IDE를 조작하지 않았다. 사용자 요청대로 웹 서버는 시작하지 않았고 앱 미리보기는 켜둔다. 개인 체크포인트를 새 제품 SHA로 갱신·commit/push 후 다음 명세/요청을 기다린다.

## 2026-11-05 TOBE 주석 재감사·FE 누락 보완

- **사용자 요청:** 공통 헤더 주석 누락을 계기로 현재 자료를 다시 검토하고 확정된 FE 잔여가 있으면 보완한다. 이전 헤더 수정과 같은 로컬 코드 범위이며 제품 commit/push·PR·배포는 하지 않는다. 새 API나 미정 UX는 만들지 않는다.
- **확인 범위:** Figma2:6의 공통 헤더12:1495·Clinic 인박스25:6370·설정29:11438·Lab97:14844·개념158:22451 안의 표시된 주석/한국어 텍스트125개를 추출하고 세 제품 호출부와 대조했다. 숨긴 프레임·Assets·스펙아웃은 현 요구로 되살리지 않는다. 시간89:13617/89:18603·OS 안내211:22646/211:22660·배너405:23592는 실제 디자인 컨텍스트와 렌더를 확인했다. 모든 과거 댓글의 전수 재확인으로 표현하지 않는다.
- **Slack 재확인:** [Oli14:49 답글](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1793857787199209)은 이번에도 부모 스레드와 함께 읽었다. Unread 숫자·자동 팝업1회/설정 배너상시·Shipping·Credits Email은 이미 반영됐으며 사용자의 링크 재질문에도 이 점을 안내했다. 추가 게시·반응·읽음 조작·폴링은 없다.
- **신규 정책 인지:** Notion PRD 최종수정 **11/5 15:16:25 KST** 응답의5-6을 읽었다. USER/Employee 수신 단위 분리, 한 이벤트의 양쪽 중복 발송 금지, 같은 도메인/카테고리 체계, 동일 인박스 최신순 노출 방향을 확인했다. USER는 template domain 이름과 다른 개념이다. #20 설정 위치/SMS 동의, #21 모든 소속 노출·계정 읽음·전환기 집계 제외 제안/BE 저장, #22 이벤트 목록은 Open이다. Lab Home 최근 메시지도 #19의 대상·위치·읽음·웹/앱 범위가 미정이다. 본문 truncated/unknown block1개·댓글 preview 제한이 있어 전체 본문/모든 댓글을 완전 조회했다고 하지 않는다.

| 대조한 요구 | 이번 판단 |
| --- | --- |
| 1뎁스 공통 헤더·기존 Profile 알림 영역 | 앞선 로컬 헤더 수정 및 DEV에서 구영역 숨김과 일치. 운영 전환/legacy 제거는 실연동 뒤 |
| 초기 All/Unread·클릭/전체읽음·빈 상태·선택적 카테고리 | 현재 UI 동작과 일치. 별도 수정 없음. 실제 읽음 저장은 여전히 mock |
| 권한/제품별 채널·Shipping·Credits Email | 최신 정책/BE/Slack 기준 구현 유지. 옛 중복 시안으로 항목 추가하지 않음 |
| 알림 시간 | 고정 예시 문자열만 있던 누락 확인. `<1시간 분 / <24시간 시 / 이후 국가별 날짜` 계산을 세 제품에 보완 |
| OS 안내 배너 전체 탭 | CTA만 눌리던 누락 확인. 양 앱 전체 배너가 기존 안내 팝업을 여는 단일 버튼이 되도록 보완 |
| 모든 소속 미읽음 점·전환 배너·숫자 | 소속 조회/전환과 별개로 실제 집계 계약 대기. 미제공 값을0 또는 가짜 집계로 만들지 않음 |
| USER 설정·Lab Home 최근 메시지 | 정책의 새 개념과 Open항목을 분리해 기록. 위치/범위/계약 없이 화면 신설하지 않음 |

- **구현 경계:** 기존 날짜 유틸과 국가별 포맷을 재사용하고 신규 인박스용 formatter만 추가한다. mock 내부 시각에서 표시 문자열을 만들며 서버 timestamp 필드명을 확정하지 않는다. 타이머/폴링은 추가하지 않는다. 잘못된 시각은 빈 표시, 미래는 음수 대신0분으로 처리한다. 배너는 기존 문구·아이콘·레이아웃과 callback을 유지하고 중첩 버튼을 제거한다. 자동 팝업1회/OS OFF 배너상시/정상복귀 선택항목ON 정책은 바꾸지 않는다.
- **Web 검증 완료:** 새 helper와 mock/controller, Clinic/Lab 기존 `activeEmployeeDateFormatAtom` 전달의5파일을 로컬 수정했다. 경계/언어/국가33건 및 최종 실제 컴포넌트의 PC1280·모바일390 × Clinic US/GB·Lab KR 6개가 통과했고 pageErrors0이다. 변경 lint·Clinic/Lab 전체 타입검사·diff 통과. 서버 없이 임시 headless Chromium에서 검사한 근거이며 사용자 표시 창/실로그인 전체 흐름 검증으로 확대하지 않는다. 임시 브라우저 종료, 기존 웹 창/서버 유지. 근거 `/tmp/dentlink-web-notification-time-check-results-1105.json`, `/tmp/dentlink-web-time-render-results-1105.json`.
- **Office 검증 완료:** 기존 헤더5파일을 보존하고 이번 helper·경계 테스트·mock·화면·배너5파일을 추가 수정했다. Jest10/10·변경 lint/diff 통과, 전체 타입은 직전 검사와 동일한 기존6진단이다. iOS/Android Office8081에서 분/시간/날짜 목록, 배너의 CTA가 아닌 본문 실제 탭→기존 안내 팝업→Cancel을 확인했다. 실제 OS granted는 유지하고 조회 응답만 blocked로 일시 대체했으며 auth/mock/권한 원복·서버 쓰기0·가드 제거를 확인했다. 전체 diff+신규2파일 SHA256 `b2908b88c1dd2f1d0222370208e835c259e3e2263645d4b45fbb7c6237fa5cc4`. 근거 `/tmp/office-notification-time-banner-runtime-1105.md`.
- **Lab 검증 완료:** 기존 헤더5파일에 이번 helper·mock·화면·배너·번역3파일을 더한 총12파일이다. 시간 경계/ko·en/국가20건·기존 번역 Jest3건·lint/diff 통과, 전체 타입 기존5진단 외 신규0이다. iOS/Android Lab8082에서 분/시간/국가 날짜, 배너 본문 실제 탭→안내 팝업→취소·복귀를 확인했고 영향 경로 크래시/오류창은 관찰되지 않았다. 실제 iOS denied·Android granted는 바꾸지 않고 조회만 blocked로 대체했으며 양쪽 원복·서버 쓰기0을 확인했다. 접근성 그룹 때문에 초기 자동 선택자가 실패한 것은 선택자만 수정했고 제품 코드는 변경하지 않았다. 최종12파일 SHA256 `ecf39905574be7282eb8b4019a3769d8330861063b81d23cc20c0c52f6e31507`. 근거 `/tmp/lab-notification-time-banner-runtime-1105.md`.
- **코드·화면 검토:** 주 세션도 세 제품 변경 diff와 날짜 helper/테스트를 읽고 Web PC/모바일, Office iOS 목록/팝업, Lab Android 목록/iOS 팝업 캡처를 직접 대조했다. 실제 알림 API 저장·모든 소속 집계·전체 역할/푸시 QA·merge 준비 완료로 확대하지 않는다. 이후 코드 변경은 없다.
- **마감/다음 시작점:** Web `3f44fc507`+5파일, Office `ddf9e766`+10파일, Lab `1b328196`+12파일의 로컬 변경이다. 각 기존 feature/DL-17058·17059·17060을 유지하며 제품 commit/push·PR·외부 문서 변경은 없다. 최종 양 기기는 Office8081/Home이며 inspector의 제품 식별자·PID29705의 Office checkout을 확인했다. Lab8082·별도 작업8093·웹·기존 창 배치는 보존한다. 이번에 확인한 확정 UX 누락은 보완했으며 다음은 실제 BE 계약/미읽음 집계, USER #20–22와 Lab Home #19의 확정 근거를 받아 대조하는 단계다. 자동 추가 조사·폴링은 하지 않는다. 개인 정본만 commit/push한다.

## 2026-11-05 사용자 승인 후속 — 주요 화면 공통 알림 진입

- **요구 근거 정정:** 사용자 승인 후 직접 확인한 [공통 헤더 화면12:1495](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4?node-id=12-1495)와 [TOBE 주석36:11358](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4?node-id=36-11358)에 Home·Orders·LinkTalk·Profile 1뎁스 헤더 적용이 명시돼 있다. 주석을 확인하지 않고 '별도 디자인 요구 없음'이라 설명·기록한 것을 정정한다. 현재 구현 범위는 확인한 디자인 요구와 일치한다. 사용자가 이후 필요시 제거 가능하다고 말한 것은 향후 변경 권한이며 현재 요구가 임의 UX라는 뜻은 아니다.
- **구현 범위:** Office·Lab의 Home, Orders(동일 헤더를 쓰는 하위 탭 포함), LinkTalk, Profile에 같은 `NotificationBellButton`을 사용한다. 기존 Home의 navigation·미읽음 점 연결을 해당 컴포넌트로 옮기고 세 주요 화면의 지원 버튼 앞에 추가한다. 공용 Layout/Header의 기본 동작을 바꾸거나 전역 오버레이를 추가하지 않는다. 알림함 자체·인증·상세·작성·카메라 및 별도 Lab 밀링 헤더는 그대로 둔다.
- **현재 데이터 경계:** `__DEV__` 진입 제한과 기존 mock 미읽음 표시를 유지한다. Lab은 기존 소속 context 검증·같은 context에서 초기화하지 않는 reset을 재사용한다. 새 API, 실제 푸시/읽음 연결, 운영 노출, 메뉴 정책 확정 또는 배포를 뜻하지 않는다.
- **같은 주석의 다른 요구 대조:** 기존 프로필 Notification 영역 제거는 양 앱 `ProfileOfficeSection`/`ProfileLabSection`의 `!__DEV__`로 새 DEV 화면에서 숨겨져 있다. 운영용 기존 컴포넌트/API까지 삭제된 것은 아니며 새 알림 설정 실연동·운영 전환 시 구영역을 정리한다. 빨간 점은 '현재 또는 다른 소속 중 미읽음 존재'가 요구이며 이 모든 소속 기준은 기존 계획에도 기록돼 있다. Office는 `hasOtherOfficeUnread || items.some(!isRead)`의 mock UI 분기, Lab은 현재 context의 mock 미읽음만 구현돼 있다. 양 앱 실제 모든 소속 집계는 계약·실데이터 연결 전이며 완료로 표현하지 않는다.
- **12:1495의 Promotional SMS:** Profile 시안 Preferences에 해당 토글이 있으나 현재 `ProfileSettingsSection`에는 없다. 11/4 PM이 예고한 USER Promotion(SMS/MAIL) 후속 정책·와이어프레임/계약 대기 대상으로 유지하며, 옛 시안만으로 현 Employee 알림 설정에 임의 이관하지 않는다. 이번은 요구·상태 확인만 수행했고 추가 코드·기기·외부 문서 변경은 없다.
- **작업 위치:** Office `/Users/parkjongsun/Repository/dentlink-app`·`feature/DL-17059`·기준 `ddf9e766`, Lab `/Users/parkjongsun/Repository/dentlink-lab-app`·`feature/DL-17060`·기준 `1b328196`. 각 5파일의 로컬 변경이며 제품 commit/push는 하지 않는다. Web `feature/DL-17058`·`3f44fc507`은 변경하지 않는다.
- **정적 검증:** 양 앱 변경파일 ESLint·diff-check 통과. Office typecheck는 기존6진단 로그와 동일, Lab은 기존5진단이며 변경파일 신규 진단이 없다. 새 네이티브/패키지/환경 변경은 없다.
- **최종 런타임 검증:** Office→Lab 순서로 각 제품의 양 기기를 동일 작업본·DEV 환경에 맞춰 함께 전환했다. Office·Lab 각각 iOS/Android에서 Home·Orders·LinkTalk·Profile의 벨→알림함→원래 탭 복귀가 모두 통과했다. 기존 지원 버튼과 헤더 제목 겹침 없음, 알림함 내 벨 중복 없음, 기존 미읽음 점 표시를 확인했다. 역할/설정/소속/알림 읽음 상태를 바꾸거나 API·mock 응답을 주입하지 않았다. 기존 인접 화면 전체 QA나 서버 저장 검증으로 확대하지 않는다.
- **개발 중 관찰/복원:** Office 훅 이동 직후 Fast Refresh 상태에서 양 기기에 `getSnapshot` null 오류가 보였으나, 로그인 데이터를 유지한 cold 재실행 뒤에는 재현되지 않았고 최종 왕복 검증에서도 오류가 없었다. 개발 중 Fast Refresh 상태와 최종 코드의 재실행 결과를 구분한다. 검증 종료 후 사용자 미리보기인 Office 양 기기·Metro8081·Home으로 복원하며 기존 창 배치·웹·서버는 유지한다.
- **근거:** `/tmp/office-common-header-bell-runtime-1105.md`, `/tmp/lab-common-header-bell-runtime-1105.md`, 각 `/tmp/{office,lab}-header-{ios,android}-*-1105.png`. Office Profile iOS와 Lab Profile Android 캡처는 주 세션도 직접 시각 대조했다. 제품 최종 diff는 각 5파일이며 검사 후 코드 추가 변경은 없다.
- **다음 시작점:** 이번 로컬 변경을 보존한 상태에서 사용자 화면 확인 또는 새 정책·BE 계약을 기다린다. 추후 제품 커밋/푸시·PR·배포는 별도 지시 범위에서 수행한다. 외부 기획 문서·Jira·Slack은 이번 사용자 UX 변경 때문에 수정하지 않는다.

## 2026-11-05 Slack 마지막 댓글·Figma 최신 멘션 반영

- **공통 기기 운용 후속 확정:** 사용자 요청으로 이후 단독·병행 작업 모두 제품별 iOS/Android를 같은 작업본과 환경에 맞춰 함께 전환한다. Office/Lab 작업 자체는 분리 가능하나 iOS와 Android에 서로 다른 작업을 배정하는 것은 명시 지시가 있을 때만 예외다. 이전 Office iOS/Lab Android 병행 검증 방식은 이후 기본 운용으로 재사용하지 않는다. 공통 정본은 SESSION_WORKFLOW의 Paired iOS And Android Environments다. 이번은 지침 정리이며 현재 맞춰둔 Office 양 기기·서버·제품 코드는 변경하지 않는다.
- **후속 로컬 확인 — 15:23 KST:** 사용자 관찰대로 iOS Office Home에는 벨이 있고 Android Office Home에는 없었다. iOS는 이 세션의 `/Users/parkjongsun/Repository/dentlink-app`·`feature/DL-17059`·`ddf9e766`·Metro8081에 연결돼 있다. Android의 같은 Office Development 앱은 별도 `/Users/parkjongsun/.codex/worktrees/office-delayed-label/dentlink-app`·`feat/DL-17248`·`7f325896`·Metro8093에 연결돼 있었으며, adb reverse도 기기8081→호스트8093이었다. 해당 코드에는 NotificationCenter/Bell이 없고 알림센터 브랜치 Home에는 명시적으로 있다. 앱 종류 차이나 알림센터 코드 누락이 아닌 실행 연결 차이다. 이 확인은 읽기 전용으로 했고 사용자는 이후 **개발 작업을 마감한 뒤 별도 로컬 미리보기로 양 기기를 동일한 알림센터 Office 작업본에 맞춰 열기**를 명시적으로 요청했다. 웹은 사용자가 checkout/branch로 직접 실행하며 Codex가 재설정하지 않는다.
- **별도 미리보기 연결 완료 — 15:26 KST:** Android의 기기8081을 알림센터 Office Metro8081로 다시 연결하고 기존 Development 앱 프로세스만 재실행했다. iOS/Android 두 inspector 연결이 동일8081에 있음을 확인했고, 각각 Home의 벨을 실제 탭해 Notification/Unread3/목록3건 화면을 열어두었다. 실제 캡처 `/tmp/office-{ios,android}-preview-inbox-1105.png`. 앱 재설치·제품 코드·branch·로그인·권한·소속·알림 읽음 변경 없이 창 배치와 기존 서버를 유지했다. 별도 작업의8093 서버는 종료하지 않았다. **사용자 직접 미리보기에서는 요청한 동일 제품/작업본을 양 기기에 맞추고 실제 연결과 화면을 함께 확인한다.** 병행 검증 중 기기별 연결이 달라질 수 있다는 사실은 미리보기 인계에서 혼재를 방치하는 이유가 되지 않는다. 현재 알림 데이터는 API 연결 전 DEV mock임을 유지하며 추가 개발/QA 완료로 확대하지 않는다.
- **대기 브레이크포인트 재확인:** 확정된 웹·앱 UI/공통 흐름의 FE 선행 작업은 수정·검증·세 제품 push까지 완료했다. 현재 FE가 단독으로 추가 진행할 확정 작업은 없으며, 공개될 BE 목록·읽음·수신 설정·미읽음 계약 및 USER 후속 정책/디자인을 받아 대조·연결하고 대체한 mock을 제거하는 것이 다음 시작점이다. 전체 기능·최종 QA·배포 완료를 뜻하지 않는다. 사용자는 이 상태를 저장한 뒤 현재 켜진 iOS/Android의 제품·로컬 연결과 알림 표시 차이를 확인하도록 요청했으며, 이는 새 기능 구현 재개와 구분한다.
- **확인한 최신 요청:** [Oli 14:49:47 답글](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1793857787199209), 부모1793774409.809179·답글11개를 확인했다. Unread 탭만 숫자(기반 구현 완료), 앱 OS OFF 자동 안내 팝업1회/설정 배너상시, Order 하위 Shipping, Credits Email이다. Credit Email은 기존11/4 구현을 보존한다.
- **Figma 근거:** 오늘 사용자 멘션 메일14:50:20/14:50:24/14:51과 실제 댓글 #40/#50/#51을 직접 화면에서 열어 문맥·위치를 확인했다. #40 PM 최신 문구는 `Get Lab updates instantly`, `Go to Settings`; Lab 한글은 ‘알림으로 주문 현황과 치과 메시지를 바로 확인하세요.’다. #50은 OS OFF 배너, #51은 권한별 알림 설정 목록 위치다. 댓글/반응/해결·디자인 편집은 하지 않았다. Figma 화면 열람 자체의 읽음 표시는 서비스에서 변할 수 있으므로 미변경을 보장하지 않는다.
- **디자인 원본:** 배너405:23592, 자동팝업248:24758, 설정팝업405:27110, 권한섹션405:25991 및 Web167:25417/405:27128/167:25673, App405:25725/410:28040/410:28402를 대조했다. 배너 닫기 없음·가로 벨30/본문14/화살표14, 팝업335/제목20/본문16·간격2/20을 기존 컴포넌트로 맞춘다.
- **Shipping 판단:** 앱 시안의 Order 하위+별도 Shipping 중복은 그대로 복제하지 않는다. 사용자가 정책 우선, 불명확하면 BE/웹 기준으로 처리하도록 지시했다. Notion OFFICE 표는 Orders 하위 Shipping 한 건(Notification/Push), BE44798 초안도 ORDERS/SHIPPING 한 row이며 웹 시안도 Order 내부 한 번이다. 기존 식별자·값·채널을 보존하고 Web Clinic/Office에서 Order Updates 다음·Feedback 이전으로 이동한다. Lab에는 해당 항목을 신설하지 않는다. 이 판단 기준은 모든 프로젝트 공통 AGENTS/DEVELOPMENT_STYLE에96b6fd2로 기록·push·로컬 동기화했다.
- **정책서 확인 범위:** Notion PRD 반환 최종수정11/4 15:45:28 KST. 필요한 OFFICE 기본값/역할표·Shipping은 확인했다. 반환은 truncated=true이며 unknown block1개(drive embed)이므로 전체 원문/댓글 완전 조회로 표현하지 않는다. 오래된 ‘OS OFF 조작 불가’ 문구보다 이후 사용자·PM 합의의 선택→OS 설정→정상복귀 흐름을 유지한다. 서버 초기값·마이그레이션은 제공될 계약과 대조하며 preview mock의 ON/OFF를 서버 기본값으로 취급하지 않는다.
- **범위:** USER Promotion/Benefits 정책·와이어프레임 예고와 아직 공개되지 않은 새 알림 API는 별도 대기다. 소속 전환·미읽음·읽음·네이티브 설정·이메일 CTA를 이번 스타일/표시 보완으로 확장하지 않는다.
- **Web 완료:** `feature/DL-17058`의 `3f44fc50724c5ea971c0654fdfbecd62e427ba51`, 원격 동일·clean·ahead/behind0/0. 변경은 Clinic mock 설정의 Shipping 배치1파일이다. PC1280/모바일390 실제 NotificationCenterMock→설정 컴포넌트에서 Shipping 한 번·Order 순서·인접 토글 독립·Credit Email 보존을 확인했고 pageErrors0이다. 통합 로그인 화면 재검증으로 표현하지 않는다. 필수 commit/push hook의 Web3제품 타입·lint(기존 warning만)·Admin guard·configs21/hooks32·coverage 기준 검사 통과. 증거 `/tmp/dentlink-web-shipping-results-1105.json`, `/tmp/dentlink-web-shipping-{1280,390}-1105.png`.
- **Office 완료:** `feature/DL-17059`의 `ddf9e766c3a1220ede5515cc972ed0661621a3e3`, 원격 동일·clean·0/0. 최종7파일로 배너 상시/닫기 제거·기존 Popup 선택적 bodyStyle(기본값400 보존)/공통 안내335·Shipping 단일 배치를 반영했다. iOS 대표 계정에서 자동팝업 실제 표시/NOTICE 이력 저장·취소, 수동 안내→실제 Settings 앱 이동·복귀, 설정 재진입 배너 유지/자동팝업 미반복, ON 응답 시 숨김, Shipping OFF/ON과 Order Updates/Feedback 보존을 확인했다. **iOS 실제 권한은 granted이며 OS OFF/ON 조회 응답을 런타임 대체한 조건 검증**이다. 시뮬레이터가 앱별 알림 설정 대신 Settings 대문을 열어 실제 OS 토글 검증과 구분한다. 조회 함수·저장키3개·mock 복원 및 legacy 쓰기 차단 가드 제거 완료. lint/diff 통과, 전체 tsc 기존6진단·변경파일 신규0. 증거 `/tmp/office-notification-policy-runtime-1105.md`, `/tmp/office-ios-policy-{auto-popup,banner,manual-popup,shipping-on}-1105.png`.
- **Lab 완료:** `feature/DL-17060`의 `1b328196fc15ba39064836a8ba222bfab862d6e2`, 원격 동일·clean·0/0. 최종9파일로 같은 배너/팝업을 적용하고 한글/영문 registry를 정리했다. Android 대표 한국어 계정에서 **실제 OS ON→OFF**, 배너 재진입·닫기 없음, 새 문구·취소, 자동팝업 실제 onLayout 후 이력 저장·재시작 미재노출, 앱 알림 설정 이동→ON 복귀 시 배너 숨김을 확인했다. OS ON·NOTICE 이력true 복원, 임시 legacy 쓰기 interceptor 제거, 로그인/소속 유지. fatal/RedBox 관찰 없음. 기존 Jest24/24·lint/diff 통과, 전체 tsc 기존5진단·변경파일 신규0. 증거 `/tmp/lab-notification-policy-runtime-1105.md` 및 그 안의 캡처/실행 파일.
- **검증 범위·마감:** 코드 영향에 맞춰 Web PC/모바일 실제 컴포넌트, Office iOS, Lab Android를 검증했다. 권한 로직을 바꾸지 않아 무관한 역할·전체 기능/OS 조합을 재실행하지 않았다. 실제 새 API 저장·전체 발송/권한 QA·release 준비 완료로 확대하지 않는다. 기존 앱 Metro8081/8082와 기기창·로그인·사용자 창 배치를 유지했고 다른 checkout의3000 서버는 건드리지 않았다. 제품/개인 정본 push 후 추가 확인·폴링 없이 대기한다.

## 2026-11-05 창 배치 공통 지침과 조사 제외 후속 확정

- 사용자가 `/api/qa-users`는 별도 언급 전까지 신경 쓰지 않도록 명시했다. 해당 로그는 조사·수정·반복 보고 및 미완료 과제에서 제외한다. 아래 과거 화면 관찰 기록이 추가 조사 재개 근거가 되지 않는다.
- 이미 열린 적절한 화면을 재사용하고 창 위치·크기·모니터/데스크톱·창/탭 구성을 가능한 그대로 유지한다. 이는 사용자 로컬 확인뿐 아니라 모든 에이전트 화면 조작의 공통 원칙으로 [Existing Windows And Layout](../SESSION_WORKFLOW.md#existing-windows-and-layout)에 반영했다. 필요한 화면 내부 조작·탭 선택을 금지한다는 뜻은 아니다.
- 공통 지침·개인 메모리만 정리·commit/push한다. 현재 서버·브라우저·시뮬레이터·에뮬레이터는 유지하며 새 조사/제품 작업/폴링 없이 다음 요청을 기다린다.

## 2026-11-05 공통 로컬 실행 방식 확정과 현재 화면 확인

- **사용자 의도:** Codex 단독 개발과 사용자 직접 로컬 확인을 구분한다. 단독 작업은 Codex 내부 터미널/웹 실행을 허용하고, 직접 확인은 정확한 IDE/worktree의 하단 통합 터미널에서 서비스를 실행해 외부 브라우저·시뮬레이터·에뮬레이터를 확인한다. IDE 내장 브라우저는 필요 없다. 앱 영향 화면·권한·크래시 검증은 두 방식 모두 동일하다. 정본은 [Local Development And User Preview](../SESSION_WORKFLOW.md#local-development-and-user-preview)이며 과거 IDE 터미널 일괄 금지를 대체했다.
- **웹 실제 상태:** Cursor에 `dentlink-client-notification-center`/`feature/DL-17058`이 열려 있고 하단에 두 node 터미널이 있다. Clinic3000 PID32098/cwd `.../clinic`, Lab3005 PID32294/cwd `.../lab`의 부모를 Cursor terminal pty-host까지 추적해 IDE 내부 실행임을 확인했다. 외부 일반 Chrome의 두 서비스 탭에서 로그인된 양 서비스 홈을 각각 직접 캡처했다. Lab 탭 확인 후 원래 Clinic 활성 탭으로 복원했고 창 위치·크기·그룹은 바꾸지 않았다.
- **앱 실제 상태:** iOS DeviceHub의 Office 알림함과 Android 에뮬레이터의 Lab 알림함이 실행 중이다. iOS는 기기창 캡처, Android는 창 존재 확인과 adb 기기 화면 캡처로 현재 표시를 확인했다. 현재 두 앱 Metro는 앞선 명시적 앱 자체 실행 허용에 따라 Codex 관리8081/8082에서 유지한다. 지침 정리를 이유로 실행 위치를 옮기거나 재시작하지 않았다.
- **확인 범위:** 실행 구성과 현재 화면 확인이며 전체 앱 크래시·권한 QA를 새로 완료했다는 뜻은 아니다. 웹 터미널에 `/api/qa-users`500, `ChannelService.shutdown()` 코드 프레임 및 styled-components 경고가 남아 있는 것을 관찰했다. 현재 양 홈은 표시되지만 로그 발생 시점·원인·알림센터 관련성은 이번 범위에서 판정하지 않았으며 제품 수정도 하지 않았다.
- **마감/다음:** 공통 지침과 관련 앱 가이드의 충돌 문구, 이 체크포인트를 정리·commit/push하고 로컬 확인 환경을 유지한다. 신규 구현·PR·외부 문서 수정·전체 검증 재실행은 없다. 사용자 종료/다음 작업 지시를 기다린다.

## 2026-11-05 사용자 로컬 확인용 실행 재개

- 사용자가 앱 실행을 요청하고 웹 Cursor IDE/서버는 직접 열기로 했다. 개발 대기·PR 미생성은 유지하며 제품 코드/브랜치/설치를 바꾸지 않는다. 웹 워크트리는 `/Users/parkjongsun/Repository/dentlink-client-notification-center`, `feature/DL-17058` (`eb609ddd7`)이다. 이 루트의 별도 IDE 터미널에서 `pnpm dev:clinic`(3000), `pnpm dev:lab`(3005)을 사용한다. Codex가 웹 서버를 시작하지 않았다.
- **Office iOS:** `/Users/parkjongsun/Repository/dentlink-app`, `feature/DL-17059` (`09a777a`), clean·ff-only 최신 확인. 기존 iPhone17Pro/iOS26.5 `5C0E7639-2345-4B3F-9979-56AFDDA1C708`와 설치된 Development 앱을 재사용했다. Metro8081 PID29705/session22271의 실제 cwd를 확인했고 DeviceHub 창에서 최신 영문 알림함/Unread3 배지를 직접 캡처했다. 기존 홈 공지 팝업은 Close로 닫았고 로그인·권한·배너 이력은 유지했다.
- **Lab Android:** `/Users/parkjongsun/Repository/dentlink-lab-app`, `feature/DL-17060` (`c6debf2`), 기존 Dentlink_API_36/emulator-5554. Metro8082 PID29653/session3011, AVD PID29649/session3630. Quick Boot의 과거 실행화면이 복원돼 기존 앱 프로세스만 cold 재실행해 최신 bundle/소속 hook을 확인했다. 앱 재설치/데이터 삭제/권한 변경은 없다. 최종 Home→벨→알림함을 직접 열어 한글 안읽음 빨간 배지2와 단일소속의 다른 기공소 버튼 미노출을 확인했다(`/tmp/lab-android-final-visible-1105.png`).
- 사용자 화면 확인용이며 추가 전체 QA나 실제 알림 API 검증이 아니다. 알림 내용/읽음/설정/미읽음은 여전히 DEV mock이고 Lab 실제 소속 목록/전환은 기존 API 연결이다. 실행 상태를 유지하며 사용자의 종료/다음 지시를 기다린다. PID/세션은 다음 재개 때 다시 확인한다.

## 2026-11-05 대기 전 확인 — MEMBER 권한과 다중소속 검증 구분

- 사용자는 MEMBER 권한과 다중소속 계정 모두 별도로 확인해야 한다고 재확인했다. 두 항목은 서로 다른 검증 축이며 현재 구현 전체가 미완료라는 뜻은 아니다. 필요한 기록 정리 후 추가 기획·디자인·BE 명세 또는 재개 요청까지 대기한다. **최종 사용자 확인:** 남은 항목의 의미·조건을 이해하고 기록한 상태이며, 현재 FE가 단독으로 추가 처리할 확정 작업은 없어 대기한다는 설명에 동의했다. 명세·정책 또는 실제 검증 계정이 준비되면 해당 항목부터 재개하고, 이를 전체 실제 검증 완료로 표현하지 않는다.
- **MEMBER 권한:** 소속 안에서 역할에 따라 보이는 설정·수신 범위·접근 가능한 화면이 맞는지 확인한다. 현재 Office 소스의 MEMBER 범위 선택 숨김/assigned 고정, OWNER·PAYMENT_MANAGER만 Payments 표시·변경 조건을 재확인했다. 11/3 실제 Office iOS MEMBER→OWNER→MEMBER의 메뉴 변화를 검증했고11/4 MEMBER Credit/Email 경로도 확인했다. 이를 미검증으로 되돌리지 않는다. 새 BE 연결 뒤 실제 수신 대상·목록/저장 권한·서버 권한 변경, 다른 제품/OS/역할의 미검증 조합은 별도로 남는다. 이번 대기 정리에서 런타임은 재실행하지 않았다.
- **다중소속:** 한 로그인 계정이 여러 병원/기공소에 속한 경우 올바른 employer/employee로 전환되고 대상 알림함이 열리는지 확인한다. Office iOS의 실제 MEMBER↔OWNER 소속 전환은 기존 검증 근거가 있고, Lab은 실계정이 단일소속뿐이므로 실제 다중소속 activation 성공은 미검증이다. Lab 양 OS 합성 전환/경합 검증과 실제 서버 전환 증거를 구분한다. 실제 다중소속 계정을 확보하면 역할이 다른 소속 간 전환도 함께 검증한다.
- **USER 정책 후속은 별개:** 예정된 USER 단위 Promotion/Benefits 정책은 계정 단위 설정 범위이며 MEMBER라는 직원 역할을 뜻하지 않는다. 기존 Employee 권한 분기를 임의로 이관하지 않는다.
- 제품 코드·기기·외부 문서 변경 없이 위 검증 구분과 완료된 Lab 연결에 남아 있던 과거형 ‘mock/조사만’ 요약을 현재 상태로 정리했다. 개인 정본 commit/push 후 대기하며, 새 미정 정책·미읽음 값을 가정하거나 테스트용 서버 권한/소속을 임의로 만들지 않는다.

## 2026-11-05 후속 점검 — Figma 최신 알림·멘션

- **확인 범위/시각:** 11/5 13:28 KST 기준. 연결 계정의 Frankie(박종선) 신원을 확인한 뒤 10/29 이후 이 알림센터 파일의 Figma 알림 메일7건(추가 페이지 없음)을 읽고, 로그인한 Chrome의 실제 댓글·답글·핀 위치를 접근성 트리와 해당 창 캡처로 대조했다. 새 알림/관련 댓글 중심의 점검이며 파일 전체의 모든 과거 댓글 재검토로 확대하지 않는다. Figma API는 디자인 본문/이미지, 브라우저는 댓글 위치 검증에 사용했다.
- **오늘 #49 / #41:** Oli의11/5 12:15:52 본인 멘션(#49)은 [399:23417 TOBE 주석](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4?node-id=399-23417)에 붙어 있다. Yoonie의 ‘unread만 카운트’ 제안(#41)에도 Oli가12:57:01 ‘적용했습니다!’로 답했고 같은 주석 위치를 직접 확인했다. **Unread 양수만 숫자·0숨김·All 숫자 없음·모바일/PC 공통**은 이미 Web/Office/Lab에 구현·검증·push되어 있다. 디자인 적용 답변과 제품 구현 근거는 별개로 대조했다.
- **#47 문구:** 10/30 12:00:05 Yoonie 답변의 국문 ‘기기 알림이 꺼져 있어요.’ / ‘알림을 켜서 중요 알림을 빠르게 받아보세요’ / ‘알림 켜기’는 파란 OS 안내 배너에 붙은 내용이다. 전역 최초 안내 팝업의 문구 변경 요구가 아니다. Lab `NotificationPermissionBanner.tsx`·번역에 이미 반영되어 있고 Office는 댓글대로 기존 영문을 유지한다.
- **#48 아이콘:** 10/29 18:08:12 Oli의 ‘기공소도 아이콘 위치 동일’ 멘션은 일반 Home의 헤드셋 왼쪽 벨 위치다. Office `EmployeeProfile`과 Lab `HomeProfileHeader` 모두 벨→헤드셋 순서/gap12로 구현되어 있다. 밀링 전용 홈의 QR/프로필 헤더를 바꾸라는 근거로 확대하지 않는다.
- **결론:** 확인한 최신 요구의 누락이나 사용자에게 새로 물어야 할 사항은 발견하지 못했다. 따라서 이번 점검에 따른 추가 제품 변경/테스트 재실행은 없다. 기존 USER 정책·와이어프레임 및 새 알림 API/미읽음 계약 대기는 유지한다. 오래된 댓글의 이미 답변된 질문을 다시 만들지 않는다.
- **검증/기록 경계:** Web `eb609ddd7`, Office `09a777a`, Lab `c6debf2`의 clean·upstream0/0를 재확인했다. 댓글 작성·수정·해결·반응 또는 명시적인 읽음 변경 조작은 하지 않았다. 실제 댓글 열람 후 Figma 자체 미읽음 표시가3→2로 감소한 것은 관찰했으므로 읽음 상태까지 전혀 변하지 않았다고 보고하지 않는다. 메일 추적 링크는 열지 않았다. 임시 근거 `/tmp/dentlink-figma-thread{41,47,48}-1105.{txt,png}` 및 `/tmp/dentlink-figma-review-window-1105.png`는 제품 Git에 추가하지 않는다.
- **마감/다음:** 이번에 연 Figma 탭만 정리하고 로컬 서버/기기는 재시작하지 않는다. 개인 정본만 commit/push한다. 다음에는 추가 기획·디자인·BE 명세 또는 실제 다중소속 검증 조건을 받으면 해당 변경분부터 이어간다. PR은 생성하지 않는다.

## 2026-11-05 후속 완료 — Lab 실제 소속 조회·전환

### 범위와 구현

- **작업 위치:** `/Users/parkjongsun/Repository/dentlink-lab-app`, 기존 `feature/DL-17060`. 시작 `91534d2`, 최종 `c6debf246b2a40443a203bbec1c55d6a1266dc29`. 시작 clean·단일 worktree·upstream 일치 확인 후 `git pull --ff-only` 최신 상태에서 작업했다. 최종 원격 feature SHA 일치·ahead/behind0/0·clean 확인. Web/Office 제품 변경, 새 branch/worktree, PR/merge/release/배포는 없다.
- **기존 API 재사용:** `GET /lab/users/own/employee?type=activate`로 실제 전환 가능한 소속을 조회하고 `PATCH /lab/employee/activates`를 기존 `useEmployeeProfile.handleChangeEmployee`로 호출한다. 화면 진입과 선택 직전에 목록을 갱신하고 최신 목록에 없어진 대상은 활성화하지 않는다. 이름·주소는 응답을 표시하며 명세가 없는 소속별 미읽음 수/미읽음 소속 여부는 만들지 않는다.
- 전용 `useNotificationLabSwitch`에서 기존 계정 전환 잠금과 대상 ID·로그인 사용자·소속 검증을 재사용한다. 중복 선택, 오래된 화면 callback, 계정/소속 왕복, 선택창 닫기·화면 이탈 뒤 응답을 막는다. 실제 활성화 성공으로 Root가 재생성되는 것은 사용자 취소와 구분한다. 기존 밀링 복귀 소속 값은 변경하지 않는다.
- 성공 시 기존 WebView 쿠키 초기화 플래그를 사용하고, 사용자/대상 소속에 묶인 **비영속·1회성** `pendingNotificationCenter`를 Root가 소비한다. 대상 프로필·navigation 준비 후 새 소속 알림함을 한 번 열고 기존 전환 토스트를 표시한다. 다른 계정/소속 또는 새 deferred 딥링크가 있으면 과거 알림함 복원을 폐기한다. 일반 소속 전환이나 QR/밀링 이동에 알림함을 끼워 넣지 않는다.
- fake A/B/C 소속·선택 상태를 제거했다. 알림 내용·읽음·설정은 여전히 **현재 인증 문맥에 묶인 DEV 메모리 mock**이며 실제 소속 변경 때 초기화한다. Home 벨의 mock 참조도 함께 정리했다. 실제 소속 시트는 이름·주소만 표시하고 숫자 배지/접근성의 ‘안읽음 N’을 생략한다. 미제공을0으로 바꾸지 않는다.
- 새 UI의 `__DEV__` 제한, OS 배너/권한 정책, 기존 푸시/QR, 네이티브·패키지·환경설정은 유지한다. 이번 변경으로 새 알림 저장/설정/읽음 API, 실제 푸시 읽음 연결 또는 운영 노출이 완료된 것은 아니다. 외부 문서/댓글/상태 변경이나 신규 Swagger 조회는 하지 않았다.

### 최종 코드 검증과 한계

| 화면·진입 | 조건·행동 / 기대 | 에이전트 결과 | 남은 실제 확인 |
| --- | --- | --- | --- |
| Lab Home→벨→알림함→설정→복귀 | 실제 INTERNAL/OWNER 단일 소속. 소속 GET 성공, 가짜 다른 소속 없음, 읽음 후 홈 점 갱신 | iOS26.5/iPhone17Pro·Android API36 모두 통과. 알림 내용/읽음 자체는 DEV mock | 실제 알림 API 연결 후 재검증 |
| 알림함→다른 기공소 선택 | 합성 2소속의 이름·주소 표시, 미읽음 배지·접근성 숫자 없음 | 양 OS 화면 직접 확인 통과 | 실제 다중 소속 계정으로 목록/권한 확인 |
| INTERNAL→SHARED→INTERNAL | 실제 화면에서 선택, 대상 알림함1회 복원, 뒤로 해당 유형 Home | 네트워크를 차단한 합성 API 응답으로 양 OS 통과. 성공 경로/뒤로는 Maestro 터치 | 실제 서버 activation을 통한 왕복 전환 |
| 선택 중 실패·중복·취소·계정 변경 | GET/PATCH 실패 시 기존 소속 유지, 중복 activation1회, 오래된 응답/콜백 폐기 | 각 OS9/9 합성 런타임 케이스 통과. 지연/경합은 실제 렌더 callback·store를 CDP로 조작 | 실발송/실제 역할·소속을 포함한 통합 QA |

- 실제 저장 계정은 양 OS 모두 활성 소속1개/다른 소속0개였다. **실제 서버 activation PATCH는 보내지 않았으며 다중소속 서버 성공·실제 다중소속 권한 검증은 미완료**다. 합성 검증을 실제 API 전환 완료 근거로 확대하지 않는다.
- SHARED Home에는 기존부터 알림 벨이 없다. 새 메뉴/벨은 만들지 않았고 SHARED→INTERNAL 검증은 기존 인박스 route를 검증용으로 열어 수행했다. 성공한 전환 직후 새 알림함 복원은 정상이다. 메뉴 개선은 별도 범위다.
- 실제 앱 화면·React Navigation·기존 활성화 helper는 최종 소스로 실행했다. 합성 케이스는 Axios adapter/fetch/XHR의 실제 통신을 차단하고 auth persist도 메모리로 대체했다. 이후 원 계정·adapter·저장소를 복원하고 저장된 로그인/사용자/소속 일치와 실제 소속 GET을 재확인했다. 크래시·프로세스 재시작은 관찰되지 않았다.
- 자동 검증: 전환 훅21개 + 기존 URL/deeplink32개, **3 suites/53 tests 통과**. 훅 테스트의 API/query/profile helper는 mock임을 파일에도 명시했다. 변경 파일 ESLint error0/Root 기존console warning3, Prettier/diff 검사 통과. 전체 타입검사는 기존5진단(Icon2·Tooltip·order type·MessageText)만 남고 신규 진단 없음.
- 독립 검토에서 Home의 삭제된 mock scopes 잔존 참조를 발견해 수정한 뒤, 해당 최종 코드로 양 OS Home까지 재검증했다. 검증한 tracked source diff SHA256 `67bcf85a6cfcefa26ef210cd0d58649da3999471bfbc27951c72f9d31a01b55c`, 새 훅 `be19e1762eb41ba7b72b0ea3f3c69dfc531058f7b7d594e38174231559cb7bdc`가 commit 직전과 일치한다.
- 상세 임시 증거 `/tmp/lab-affiliation-runtime-1105.md`, 실제 단일소속 `/tmp/lab-{ios,android}-actual-single-inbox-1105.png`, 합성 선택 `/tmp/lab-{ios,android}-synthetic-selector-1105.png`, 경합 `/tmp/lab-{ios,android}-switch-cases-1105.json`. 증거 파일·계정·토큰은 제품 Git에 넣지 않았다.
- **마감/다음:** Lab8082·iOS·Android를 종료했고 로그인/권한은 보존했다. 현재 허용된 Lab 소속 연결 잔여는 완료다. 다음에는 공개된 알림 API 묶음별 계약/USER 정책을 확인하여 실제 저장·목록·미읽음·푸시 읽음을 연결하고 대체한 mock을 제거한다. 실제 다중소속 계정 확보 시 해당 전환을 추가 검증하며, 그 전에는 최종 사용자 QA/merge 준비 완료로 선언하지 않는다.

## 2026-11-05 브레이크포인트 — 구현 상태와 대기 조건

> 아래는 Lab 실제 소속 연결 전의 조사 시점 기록입니다. 해당 잔여는 위 후속 구현 절에서 완료됐으며, 미읽음/새 알림 API 대기는 유지합니다.

### 확인한 근거와 범위

- 개인 정본 `ccd58e9`에서 clean 확인·`git pull --ff-only` 최신 상태 확인 후 조사했다. 세 제품은 아래 기록의 Web `873fb2556`, Office `cefac786`, Lab `b92207c`이며 원격 feature SHA 일치·clean·ahead/behind0/0를 재확인했다. 최신 master/main 통합을 뜻하지 않으며 제품 fetch/pull/merge/rebase는 하지 않았다.
- [DL-16140](https://innovaid.atlassian.net/browse/DL-16140)의 현재 댓글8개를 확인했다. BE [44798](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=44798)은11/4 12:29:28 수정본 그대로이고, 최신 [44802](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=44802)는13:06:40 Lab 밀링 결제 제외다. BE 개인설정/인박스 카드 DL-17114·17115는 진행 중이며 새 계약 본문은 없다. 초안에 이미 답변된 치과/기공소 구분·Support·밀링 업데이트·과거 `defaultChannel` 질문은 다시 만들지 않는다.
- **DEV Swagger 11:17:50 KST:** [원문](https://dev-api.dentlink.io/v3/api-docs) HTTP200,977 paths/1491 schemas, SHA256 `fe9427183b408bba82dd94735b98821f59c8147db82cec94621bfc7f5ab3b01c`. 이전11/4의974/1490과 전체 문서는 달라졌지만 신규 알림설정 템플릿/개인설정 계약은 공개되지 않았다. `orderScopes`·`toggleChannel`은0건이다. 과거 원문 파일이 없어 새3개 path를 특정하지 않았고, 전체 Swagger 불변이라고 표현하지 않는다.
- [Notion PRD](https://app.notion.com/p/innovaid/3c7ce072e82f811184a8e647444f01fd) 반환 편집 시각은11/4 15:45:28 KST다. 필요한5-2/5-3/5-5·권한/기본값 표를 대조했고 일반 댓글은13개 모두 조회했으며 최신은10/29 18:51:34 KST다. 본문 응답에 truncated/unknown block1개가 있어 전체 본문 완전 재조회로 보고하지 않는다. Figma·FigJam·Sheet·Slack 전체를 오늘 다시 읽은 것은 아니며 이전 확인된 디자인·합의 근거를 재사용했다.
- [DL-17235](https://innovaid.atlassian.net/browse/DL-17235)는11/4 PM 수정에 따른 Credits Mail 보완 및 **USER 단위 구조/정책·와이어프레임 후속** 카드다. 카드 상태가 할 일이어도 이미 반영한 Credits Mail UI를 미구현으로 되돌리지 않는다. [DL-17202](https://innovaid.atlassian.net/browse/DL-17202)는 합의된 Office 조회 화면과 알림 랜딩 통합 작업으로 진행 중을 유지한다.

### 완료된 선행 구현과 실제 연결 경계

| 영역 | 현재 구현되어 있는 것 | 남은 것 |
| --- | --- | --- |
| Clinic/Lab 웹 | PC/모바일 알림 팝업·설정, 전체/안읽음·읽음 동작 UI, 권한/제품별 항목, 실제 소속 조회·활성화, 알림 전환 후 팝업1회 열기·토스트 | 새 목록/읽음/설정/미읽음은 로컬 mock. 새 UI는 development에서만 노출하고 다른 환경은 기존 알림 유지 |
| Office/Lab 앱 | 알림함·설정 화면, Home 진입, 권한/제품별 표시, OS 안내/정상 복귀 흐름·기기별1회 이력, 공통 딥링크의 로그인/소속 준비·화면/action 이동 | 새 알림 데이터/읽음/설정/미읽음은 mock. 알림함 새 route와Home벨은 `__DEV__` 제한, 실제 서버 연결 후 운영 전환 필요 |
| 소속 전환 | Web/Office 실제 소속 조회·활성화, Lab 공통 딥링크의 실제 소속 준비와 기존 전환 기반 | **Lab 알림센터 선택 UI만 mock 소속을 바꿈. 기존 API로 조회/전환 연결을 더 진행할 수 있음.** 소속별 미읽음 집계는 별도 대기 |
| Office 추가 목록 | 크레딧 잔액·이력, 청구서 목록의 웹 모바일 디자인/기존 REST 조회·권한/소속 처리 | 최종 NOTIFICATION/PUSH 랜딩값과 통합 검증. 별도 메뉴 없는 상태는 사용자 수용, 추가 메뉴 설계는 선행 조건 아님 |
| OS와 서버 설정 분리 | OS 조회·앱 복귀 확인과 신규 UI 흐름 준비 | 기존 `PermissionProvider`의 OS 허용→구 preference upsert, Office My Orders의 `pushEnable:true` 결합이 남음. 실제 새 설정 저장 계약에 맞춰 이관 필요 |
| 검증·전달 | 11/3~11/4 기록의 웹 PC/모바일·양 앱 iOS/Android 영향 경로 실행, 정적 검사, 제품 commit/push | 오늘 runtime 재실행 없음. 실제 FCM→읽음/클릭 저장·일부 역할/다중소속/OS·로그인 케이스, 최종 통합QA·PR·release·배포는 미완료 |

### API별 재사용 기반과 필요한 계약

아래는 필요한 **계약 묶음**이며 모두 신규 endpoint를 요구한다는 의미가 아니다. 일부부터 공개되면 해당 범위를 연결하고 대체한 mock을 삭제한다.

| 묶음 | 현재 공개·사용 가능한 기반 | 남은 계약/연결 |
| --- | --- | --- |
| 설정 템플릿 | Jira의 `orderScopes`, `categories[{domain,category,toggleChannel,channels}]` 초안 | 실제 path·요청·응답, Office/Lab/권한별 지원 범위. 후속 PM Credits MAIL 반영 여부도 확인 |
| 개인 설정 조회·저장 | 구 `/app/users/own/push-preferences`, 항목별 `/push-settings/{id}`는 존재 | 새 웹·앱 공통 개인값, 상위/채널 독립 ON/OFF, 초기값·기존 사용자 이관·숨긴 Web Push 보존. 구 API를 신규 계약으로 오인하지 않음 |
| 알림 목록 | `GET /messages/notifications`, query `id/serviceType/size`, `landingUrl/isRead` 등 응답 | 안읽음 필터·페이지, 새 domain/category 표시, 제품/채널별 랜딩 전달 방식. 새 endpoint나 특정 필드명을 먼저 강제하지 않음 |
| 미읽음·다른 소속 | `/messages/notifications/unread` boolean, `/messages/notifications/employers` string[] | 전체 소속 미읽음 존재·각 소속 ID와 개수 연결. 소속명/주소는 기존 조회 재사용 가능 |
| 읽음 | `PATCH /messages/notifications/read/partial`에 `{unreadNotificationIds:[]}`, `/read/all` | 실제 목록 식별자·소속/필터 범위에 연결. 새 읽음 API나 푸시의 notificationId 직접 전달을 필수로 요구하지 않음 |
| 푸시 클릭 이력·읽음 연결 | 기존 FCM/Notifee/딥링크·읽음 REST | 발송건↔알림 매칭, 대상 소속, 클릭 기록/읽음 처리의 API 분담. 한 API나 별도 API 여부는 BE 계약으로 확인 |
| Office 추가 목록 | `/office/credits/own/accounts`, `/office/credits/own/details`, `/office/payments/invoices` | 이미 실제 조회 연결. 신규 API 대기가 아니라 최종 알림 랜딩 통합·실제 데이터 검증 대상 |

### 남은 정책·디자인·검증과 지금 가능한 것

- **FE 단독 잔여 후보:** Lab `src/services/user.service.ts`의 `GET /lab/users/own/employee?type=activate`·`PATCH /lab/employee/activates` 및 `useEmployeeProfile.handleChangeEmployee`가 이미 있다. `useMillingAccountSwitch`의 재조회/경합 보호/활성화/쿠키 처리 패턴을 참고해 알림센터의 실제 소속 선택·전환을 연결할 수 있다. 밀링 전용 동작을 그대로 끌어오지 않는다. ‘미읽음 있는 소속만’과 숫자는 집계 계약이 필요하므로 표시 정책을 임의 변경하거나 mock 알림을 실데이터로 가장하지 않는다. 실제 Lab 다중 소속 검증 계정/데이터는 확보되지 않은 검증 조건이다. **오늘은 조사만 했고 구현하지 않았다.**
- **PM 후속 자료:** USER 단위 Promotion(SMS/MAIL), Benefits > Credit(PUSH/MAIL)의 정책·와이어프레임과 기존 Employee 설정의 관계를 기다린다. 이미 확정한 기본 알림함 디자인/추가목록의 웹모바일 디자인/별도메뉴 후속(파란배너는 위11/5 후속 정책이 우선)을 다시 질문하지 않는다.
- **관련 홈/채팅 적용:** Office Home My Orders의 웹·앱별 표시/최초 안내는 알림 수신 범위와 동일 개념이 아니다. 실제 저장·초기화 계약과 대조할 때 구분한다. Lab 최근 메시지/Support 노출·자동 이벤트 메시지 hide의 적용 범위/배치도 후속 근거 확인이 남으며, 오래된 DL-17068 제목으로 제외된 Lab My Orders를 되살리지 않는다.
- **기존 연관 장애:** Office Support `/office/chat-messages`는 이전 실제404에 이어 오늘 Swagger에도 없다. 현재 지원/대체 조회 계약 확인이 필요하다. 새로운 알림 API를 만들어야 한다는 근거로 확대하지 않는다.
- **심사:** 현재 확정 범위의 양 앱 native/package/lock 누적 변경0이 유지된다. 이메일 잔존 의존을 요구사항에 맞춰 정리한 결과이며 심사를 피하기 위한 기능 축소가 아니다. 현재 알림센터 때문에 추가 native 심사 선반영을 요청할 필요는 없다. 실제 release/CodePush 대상 호환·통합검증은 전달 단계에서 별도 확인한다.
- **다음 순서:** Lab 실제 소속 연결의 제한된 FE 잔여 → 공개되는 API 묶음별 실제 연결/mock 제거/구 preference 이관 → USER·관련 홈 정책 변경분 반영 → 실제 발송/권한/다중소속 포함 최종 검증 → 사용자 승인 범위의 PR/배포 단계. 새 계약이 나오기 전 저장 규칙을 추측해 선연결하지 않는다. 오늘은 새 제품 구현·외부 질문/댓글/상태 변경 없이 개인 정본을 정리한다.

### 후속 사용자 요청 — 현재 구현 화면 확인 환경

- **후속 정정:** 사용자가 화면을 보기 위한 웹·앱 실행은 바로 하지 않아도 된다며 보류하고, 아래 Figma `399:23417` 확인·반영을 요청했다. Cursor IDE 전환을 더 요구하거나 사용자 확인용 웹 서버를 대신 켜지 않는다. 앱의 변경 검증에 필요한 실행과 사용자 확인용 창 준비를 구분한다.
- 사용자가 보고서를 읽고 현재까지의 화면을 직접 보기 위해 Web Clinic/Lab·시뮬레이터·에뮬레이터 실행을 요청했다. **이번 웹은 명시적 지시에 따라 Cursor 내부 터미널에서 실행하며 Codex 별도 웹서버로 대체하지 않는다.** 앱은 Codex 자체 실행을 허용했다. 이는 이 요청의 실행 방식이며 공통 기본 지침을 무단 수정하지 않는다.
- **앱 화면 준비 완료:** 기존 로그인/빌드/디바이스를 보존하고 Office8081(PID3396, cwd `dentlink-app`)·Lab8082(PID3397, cwd `dentlink-lab-app`)를 재기동했다. DeviceHub의 iPhone17Pro/iOS26.5에 Office 영문 알림함, Android Dentlink_API_36:5554에 Lab 한글 알림함이 실제 표시된다. 각 Home→벨로 진입했으며 현재 crash/RedBox 없음. 양 기기에 두 제품이 설치돼 필요 시 전환 가능하다. 신규 설치·권한 변경·제품 코드 변경 없이 창/서버를 켜두었다. 알림은 mock이며 전체 QA 재실행이나 실제 BE 연동 검증이 아니다. 화면 근거 `/tmp/office-inbox-preview-final-1105.png`, `/tmp/lab-preview-now-1105.png`; 세션 Office43643/Lab41797/Android74859. PID/세션은 다음 재개 때 재확인한다.
- 웹은 기존 env/의존성이 있고3000/3005는 비어 있으나 Cursor가 Agents 화면으로 열리며 IDE/새 터미널 전환이 반응하지 않았다. 사용자에게 웹 워크트리를 IDE 화면으로 열어달라고 요청했고, 이 단계에서는 웹서버를 별도 실행하지 않았다. 초기화나 사용자 Cursor 종료는 하지 않았다.
- 이 요청은 코드 추가 구현·PR·배포가 아니라 현재 코드의 화면 확인 환경 준비다. 11/4 로컬 종료 기록은 당시 마감 근거로 보존하되 현재 실행 상태로 재사용하지 않는다.

## 2026-11-05 Figma 후속 — Unread 탭 숫자 표시

- 사용자 제공 [Figma399:23417](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4?node-id=399-23417)은 화면 전체가 아니라 TOBE 주석이다. **Unread 버튼에만 숫자,0이면 숫자 미노출,1이상만 표시,모바일·PC 공통**을 명시한다. `All` 숫자나 전체 알림 개수·읽음 처리 정책을 추가하는 요구가 아니다.
- 원본 context/screenshot 및 상위 구조를 읽기 전용으로 확인했다. `[치과] 알림센터*알림 인박스`에 `APP & Mobile Web`과 PC 모달이 있으며, 인접399:23403/23346/23360이0/1/22 세 상태다. 양수는 Unread 텍스트 오른쪽 빨간 pill, 높이16/최소폭20/좌우4/간격4,흰 숫자10/line15/700이다. Figma·댓글은 수정하지 않았다.
- 기존 Web·Office·Lab은 All/Unread 텍스트만 있었으므로 미읽음 숫자가 미구현이었다. 공유 웹 Inbox 및 양 앱 Inbox에 `unreadCount` 입력을 추가하고 Unread에만 양수일 때 표시한다. 숫자 모름/0이면 숨긴다. 현재 mock controller가 **필터 적용 전 현재 소속 전체 목록**에서 계산하며, 표시 중인 페이지/안읽음 탭 길이를 총수로 추정하지 않는다. 읽음/전체읽음·소속 변경은 기존 상태 처리를 따른다.
- 새 BE endpoint·payload·숫자 상한 규칙을 만들지 않는다. 실제 연결 때 **현재 소속 전체 미읽음 집계값**이 필요하며, 기존 Swagger boolean만으로 숫자를 알 수 없다는 계약 확인 항목을 추가한다. 개발용 mock 계산을 실제 서버 집계 완료로 보고하지 않는다.
- 기존 토큰/컴포넌트를 재사용한다. 앱의 숫자는 이미 포함된 LatoLatin-Bold를 사용한다. 웹에는 Lato 자산/토큰이 없어 기존 Typography의 Pretendard를 유지하며 새 폰트/라이브러리를 도입하지 않는다. 따라서 숫자 글꼴까지 Figma와 동일하다고 주장하지 않는다. Lab 공용 Chip의 괄호 숫자/0표시 동작은 다른 사용처까지 바꾸지 않고 해당 화면만 보완한다.
- 코드 변경은 제품별 Inbox/현재 mock 연결의2파일씩이며 Storybook·영구 테스트·별도 상품 화면을 추가하지 않았다. 독립 소스 검토에서 미읽음 전달/선택 탭/기존 번역·접근성 상태에 추가 결함을 찾지 못했다. 최종 실행·검사·커밋은 아래 마감 결과를 따른다.

| 제품 | 최종 코드·검증 | 범위와 한계 |
| --- | --- | --- |
| Web Clinic/Lab | `eb609ddd72b4e9f618ae0585aabcee979136c9d4`. 실제 공유 컴포넌트를 서버 없이 Chromium에 마운트해 PC1280/모바일390, 미제공·0·1·22, All/Unread 전환, 목록1개와 외부총수22 분리, Clinic/Lab mock3→개별읽음2→같은행재클릭2→전체읽음0 확인 | 초기 스타일에서 gap 값만 있고 flex가 없어 실제간격0인 문제를 root 육안 검토로 찾아 수정했다. 최종실측 텍스트→배지4px/세로중심차0,높이16/최소폭20,숫자10/line15/700,red600/white. 폰트는 Pretendard 유지. 브라우저오류0이며 통합제품 로그인 화면 검증은 실행 보류로 하지 않음 |
| Office | `09a777ad92b8c356e71db0877aef1678f45fdb55`. Inbox·controller2파일만 변경. 기존 LatoLatin-Bold/body4/red600 재사용, 소속별mock전체수 입력 | iOS/Android 영향 화면 실행·숫자/읽음/필터 검증. 기존 전체typecheck6진단 유지, 변경파일 신규진단 없음 |
| Lab | `91534d29e703de3edabee563f08f8c7671143f80`. Inbox·controller2파일만 변경. 공용Chip의다른소비자는유지하고 이 화면 Unread 배지만 보완 | iOS/Android 영향 화면 실행·숫자/읽음/필터 검증. 기존 전체typecheck5진단 유지, 변경파일 신규진단 없음 |

- 웹 필수 pre-commit의 Clinic/Lab/Admin 타입검사, pre-push3제품lint(error0/기존warnings), Admin guard9·shared21+32 및coverage변화없음 통과. UI ESLint의 기본 실행에서 기존 Storybook plugin 중복 로드가 있어 UI config를 독립 지정해 변경 파일을 검사했으며 Git hook은 우회하지 않았다.
- 양 앱 변경 파일 ESLint/Prettier/diff 검사 통과. 네이티브·공용Chip·번역문구·BE요청은 변경하지 않았다. 지금 확인한 mock 읽음/숫자 동작을 실제 REST 읽음/FCM/최종 QA 완료로 확대하지 않는다.
- **양 앱 최종 실행:** Office/Lab 각각 iOS·Android에서0/1/22·All/Unread 전환 중 배지 유지·개별읽음 감소·전체읽음0숨김을 확인했다. 22건은 메모리 mock에만 주입하고 복원했다. 상세는 `/tmp/apps-unread-badge-runtime-1105.md`; 이번 변경 화면의 최종 코드 검증이며 실발송/실서버 읽음은 아니다.
- **마감:** 세 제품 기존 feature 브랜치에 위 HEAD로 commit/push하고 각각 ls-remote 일치·clean·ahead/behind0/0 확인. PR·외부 문서/댓글 변경 없음. 사용자 확인용 실행 보류를 반영해 웹서버는 시작하지 않았고, 변경 검증용으로 재기동했던 iOS/Android·Metro8081/8082도 종료했다. 로그인·기기 데이터·권한은 유지한다. Cursor IDE 전환 요청은 더 이상 대기 조건이 아니다.
- 원본 세 상태 이미지는 `/tmp/notification-figma-399-{23403,23346,23360}-1105.png`, 웹 최종렌더 `/tmp/dentlink-unread-{1280,390}-22-1105.png`, 결과 `/tmp/dentlink-web-unread-render-results-1105.json`. 대표앱은 `/tmp/office-ios-count22-all-1105.png`, `/tmp/lab-android-count22-all-1105.png`. 임시산출물을 제품 저장소에 추가하지 않았다.

## 2026-11-04 확정 범위에 맞춘 잔존 코드 정리·검증

- **최신 사용자 기준:** 심사를 피하려고 기능을 바꾸는 것이 아니라, 지금까지 확정한 통합알림센터 범위와 코드·기록을 일치시킨다. 이메일 CTA는 별도이며 노티/푸시 공통 랜딩, 기존 Airbridge·Lab QR, 합의된 추가 조회 화면과 Email 수신 설정은 유지한다.
- [FE 심사 일정 스레드](https://innovaidhq.slack.com/archives/C09613TBE5A/p1793784745210489)를 재조회했다. 부모18:32:25와 답글6개(마지막18:37:05 KST, 더 없음)이며, Daniel은 라이브러리 변경으로 이번 주 심사·다음 주 월요일11/9 배포를 고려하되 요일은 유연하다고 했다. Joy의 주문 상세 동시 배포는 검토 중이다. 이 일정에 알림센터 포함을 확정하거나 Slack에 답변을 게시하지 않았다.
- **이전 판단 정정:** 양 앱에 네이티브 코드가 남았다는 사실만으로 이번 심사 빌드 포함을 요구한 안내는 부정확했다. Office `9ae3cf3`·Lab `28ebcd8`의 이메일 HTTPS 진입 보완으로 추가한 브라우저 모듈이, Office `b78947f`·Lab `04cfe7f`의 도메인 분리 후에도 남았다. 공통 호출자가 있다는 이유와 새 native가 필수라는 판단을 혼동했다.
- **코드 정리:** 양 앱 `BrowserPackage.kt`와 `MainApplication.kt` 등록을 제거하고 `browser.ts`는 기존 `Linking.openURL` 및 실패 boolean을 재사용한다. 지원 URL 변환·로그인 대기·소속 준비·기존 화면/action은 유지했다. Office는 이미 OS/SDK가 받은 미해석 Airbridge HTTP(S) 주소만 수신입구3곳에서 재전달하지 않게 한다. 인박스/FCM의 최초 직접 호출은 보존하며, SDK가 해석한 앱/일반 웹 URL도 통과한다. Lab은 기존 Dentlink 웹 도메인 분기와 QR 우선 처리로 경계가 분리돼 추가 가드가 필요 없다.
- **누적 범위 확인:** 두 앱 모두 feature merge-base 대비 Android/iOS·Manifest/entitlements·package/lock의 변경0. Office 기준 `7f586790`, Lab 기준 `5144103`이며 Lab 최신 main `26623e0`에만 있던 다른 밀링/배포 변경을 이번 feature의 수정으로 오인하지 않는다. 웹 `873fb2556`은 이메일 확장 `6dca5142b`의16파일이 모두 추가 전 상태와 동일하므로 수정하지 않았다. 기존 Lab `/q/*`는 유지한다.

| 제품·최종 코드 | 최종 실행·검사 근거 | 결과와 한계 |
| --- | --- | --- |
| Office `cefac786` | 기존 Jest77건/3suite, 실제 소스 임시 검사14건, 변경 lint/diff. 모듈 제거 Android 빌드·재설치 후 native 모듈 없음 확인. Android OWNER/iOS MEMBER에서 Credit 실제 조회·Back, 인박스/설정, 일반HTTPS·잘못된소속 브라우저 처리, raw/resolved Airbridge 경계 | 영향 경로 정상, 관찰된 fatal/render loop0. Android push는 합성 URL이며 실제 FCM 발송 아님. 초기 SDK/deferred/오류 분기는 합성 검사, 실제 캠페인 서버·로그아웃 E2E는 미실행 |
| Lab `b92207c` | 기존 딥링크6건·실제 소스24건, lint/diff. Android 새APK의 DEX 및 runtime 모듈 없음. 양 OS 기존 INTERNAL/OWNER/DIRECTOR에서 Home·인박스/설정, raw/push 채팅 실제본문, 대표 `/q/o` 주문 상세·Back, Airbridge 형식 URL, 일반HTTPS 브라우저 이동 | 영향 경로 정상. 실제 FCM 발송·캠페인 서버·QR 촬영/모든 QR유형 검증으로 확대하지 않음. 전체 tsc5건은 기존 진단과 동일, 변경 파일 신규 진단0 |

- **독립 검토:** 웹 범위 감사와 양 앱 최종 diff를 별도 담당자가 재검토했고 새 결함·필요 공통 기능 삭제를 발견하지 못했다. exact host/resolved 경계 추가8케이스 통과. 새 제품 테스트 파일이나 라이브러리를 추가하지 않았다.
- **Git·로컬 마감:** Office `cefac78668b77a1fd3781cfa01b7da0860808a03`, Lab `b92207c5e36747e811a23001868cde9b46c860bc` commit/push·ls-remote 일치·clean 확인. Web은 `873fb2556` 그대로다. Office 첫 push의 GitHub `commit_refs_rules` 서버 오류는 재시도 성공으로 해소됐고 개인 컨텍스트의 이전 미반영2커밋도 원격 반영했다. 양 앱의 원래 소속/Home·로그인·OS 권한을 유지하고 임시 observer/변수를 제거했다. Metro8081/8082·Android·iOS·해당 DeviceHub 창 종료, 남은 로컬 서버 없음.
- **전달할 결론:** 현재 확정 범위의 알림센터 때문에 이번 심사 빌드에 추가로 선반영을 요청할 네이티브 변경은 없다. 실제 release 통합·CodePush 대상 호환·최종 QA·배포는 별도 단계이며 이번 정리로 완료 처리하지 않는다. 새 BE 계약/USER 정책 대기 상태도 그대로다.
- **기록 경계:** Notion/Jira의 기존 이메일 분리 정의는 바꾸지 않았다. 새 댓글·상태 변경·PR·merge·배포는 하지 않았다. 상세 실행 근거는 `/tmp/office-native-scope-cleanup-20261104.md`, `/tmp/lab-native-scope-cleanup-20261104.md`이며 주요 결과는 이 표에 Git으로 보존한다.

## 2026-11-04 PM 수정 요청 — Credits 메일 및 USER 단위 알림 예고

- 사용자 요청: [수정 작업 공유 스레드](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1793774409809179)를 확인하고 처리할 사항이 있으면 진행. 부모15:40:09 및 [Yoonie 답글15:49:02](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1793774942782799), 답글1개/더 없음까지 읽었다. Slack은 읽기 전용이며 게시·반응·읽음 상태 변경·폴링은 하지 않았다.
- **이번 확정 변경:** 치과 Credits 수신 채널에 Mail 추가. 연결된 [Notion OFFICE 권한별 표](https://app.notion.com/p/innovaid/3c7ce072e82f811184a8e647444f01fd#3470192568044aeca30c23b5d747e6a7)와 Slack 첨부 `F0CEP5HTP0E` 이미지를 직접 대조했다. Credits는 모든 역할에 허용되고 Notification/Push/Mail을 지원한다. Web은 기존대로 Push를 숨기고 Email만, Office 앱은 기존 Push에 Email을 추가한다. Lab 변경은 없다.
- **자료 최신화 범위:** Notion 반환 편집 시각15:45:28 KST. 해당 권한표는 Mail이 추가됐지만 위 가입 기본값 표의 Credit Mail은 아직 `-`다. 지원 채널은 최신 PM 명시 지시로 반영하되, 서버 초기값·기존 사용자 마이그레이션을 확정하지 않는다. 페이지 응답은 truncated/unknown block1개이므로 전체 본문·모든 댓글을 완전 재검토했다고 주장하지 않는다.
- **정책·와이어프레임 후속 공유 예정:** USER 단위에 Promotion(SMS, MAIL), Benefits > Credit(PUSH, MAIL)을 추가/정리하겠다는 예고다. 기존 Promotional SMS·Promotional Mail(도스 추가 요청)·유저 크레딧 메일/푸시를 설명한 AS-IS와 TO-BE를 기록한다. 이번에 새 화면·섹션·진입점·서버 계약을 만들거나 기존 수신 동의를 옮기지 않는다.
- **USER 후속 적용 기준:** 현재 Employee/소속별 설정과 USER 설정을 구분한다. 표시 위치, 기존 Credits와의 관계, 소속 전환과 무관하게 유지할 값, 조회·저장·알림 귀속은 예정된 정책/와이어프레임/BE 계약을 받은 뒤 대조한다. 알림 설정의 Mail 수신 채널이며 별도 이메일 CTA·SES·앱 설치 랜딩 작업을 재개한 것이 아니다. 지금 불필요한 확인 질문을 추가하지 않는다.
- **선행 구현 범위:** Web Clinic `notificationMockData.ts`의 Credit에 기존 Email 채널 배열을 연결하고, Office `useNotificationMockStore.ts`의 Credit에 기존 `email()`을 추가했다. 새 문구·번역·식별자·API·USER 범위 모델은 추가하지 않았다. Web 상위 초기 OFF/Office 초기 ON 등 기존 mock 예시는 유지하며, 신규 채널의 mock 표시값을 서버 기본값으로 취급하지 않는다. 실제 저장은 신규 BE 명세 연결 때 구현한다.
- **검증:** Web 실제 OWNER 저장 로그인으로 PC1280/모바일390에서 Credit ON→Email 표시, Email만 OFF 시 상위 유지, 상위 OFF/ON과 채널 복원·뒤로 확인. Lab 양언어 데이터 불변·Web Push 미노출 확인. 필수3서비스 타입/lint 오류0·admin9/shared21+32 통과. Office는 최종 코드의 Android OWNER/iOS MEMBER에서 Email/Push 각각 변경 시 다른 채널 유지, 부모 OFF/ON·복귀를 확인했다. Email은 실제 기기 탭, 일부 다른 토글은 원래 onPress 실행과 native 렌더/state 대조 근거로 구분한다. 양 OS 관찰된 fatal/render loop0, 실제 OS 권한/서버 설정은 변경하지 않았다.
- **독립 코드 검토:** 추가 결함 없음. 기존 소속별 mock 갱신/초기화, 권한 노출, 상위/하위 변경 로직을 재사용한다. Office OS 차단 조건은 `channel.key === 'push'`에만 적용되어 Email을 차단하지 않는다. 실제 OS OFF 전환은 이번 실행에서 하지 않았으며 해당 조건은 소스 근거다. BE 저장/실제 메일 발송·전체 QA·merge 준비 완료는 아니다.
- **전달·마감:** Web `873fb2556bee54bcc2bfe836478048cb78ee91c9`, Office `826eebd110eaf48c8c1c2bacb4690d09a637cb1c` 각각 commit/push·원격 SHA 일치·clean 확인. 임시 Clinic3000·Office8081·전용 브라우저·양 기기/DeviceHub 창 종료, 로그인·기존 권한·데이터 보존. Lab은 `5d21853` 그대로이며 재실행/수정하지 않았다. PR·외부 문서/댓글 변경 없음.
- **실행 근거:** `/tmp/notification-credit-web-1104-final.md`, `/tmp/clinic-credit-email-1104-{1280,390}.png`, `/tmp/office-credit-mail-runtime-1104.md`. 실제 서버 저장이나 메일 발송까지 완료했다고 표현하지 않는다. 개인 정본 기록·commit/push 후 대기한다.

## 2026-11-04 BE 설정 템플릿 초안 확인 — 수정본 기준

- 정본: [DL-16140 댓글44798](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=44798), Leo. 작성12:23:26, **최종 수정12:29:28 KST**. 설정 조회를 템플릿/개인설정으로 나눌 예정이며, 현재 댓글은 **치과(OFFICE)·기공소(LAB) 예시가 구분**돼 있다. 템플릿 설계 예시이며 공개 API·BE 배포 완료 공지가 아니다.
- 최신 필드는 `orderScopes`, `categories[{domain,category,toggleChannel,channels}]`다. `defaultChannel`·`orderScopeOptions`는 최초12:23 버전에 있던 이름이며 현재 필드로 재사용하지 않는다.
- Office는 범위 `ALL_ORDERS`/`MY_ORDERS_ONLY`와 설정8개다. CHAT/LINKTALK(PUSH, 추가채널 없음), ORDERS/DESIGN_CONFIRMATION·ORDER_UPDATES(NOTIFICATION, PUSH/MAIL), ORDERS/FEEDBACK·SHIPPING(NOTIFICATION, PUSH), USERS/CASE_PREFERENCE(NOTIFICATION, PUSH/MAIL), PAYMENTS/PAYMENTS(NOTIFICATION, MAIL), BENEFITS/CREDITS(NOTIFICATION, PUSH). 이는12:29 BE 예시 기준이다. **후속15:49 PM 요구로 Credits MAIL을 UI에 추가했으므로 실제 catalog/설정 명세 연결 시 이 채널이 반영됐는지 대조한다.** 웹은 Push 표시를 제외한다.
- Lab은 `orderScopes:null`, CHAT/LINKTALK·DENTLINK_SUPPORT(PUSH, 추가채널 없음), ORDERS/DESIGN_CONFIRMATION·ORDER_UPDATES(NOTIFICATION, PUSH), MANUFACTURING/MILLING_ORDER_UPDATES(NOTIFICATION, PUSH)의5개다. Support Push와 밀링 주문 업데이트는 **이미 예시가 있다**. 기존 Lab UI의6개 중 밀링센터 결제만 예시에 없었으나, 후속 답변44802에서 **범위 제외**로 해소됐고 아래 승인 구현으로5개에 맞췄다.
- **이 초안에 남겨둔 BE 질문은 해소:** 밀링센터 결제의 domain/category를 추가 요구하지 않는다. 병원/기공소 구분, Support, 밀링 주문 업데이트, 과거 이름 `defaultChannel`도 다시 묻지 않는다. `toggleChannel`/`channels`는 현재 상위/하위 UI 구조와 대응 가능하며 개인설정 조회·저장 초안이 나오면 독립 ON/OFF 상태·식별자·초기값·숨긴 채널 보존을 대조한다.
- BE domain/category를 화면 배치 그대로 노출할 의무는 없다. Shipping·Case Preference·Credit의 독립 영역과 표시는 FE가 가공하고 원래 row 식별자를 보존한다. 필드·정렬·표시명·기존 authority 기반 노출 제한 때문에 불필요한 신규 API를 먼저 요구하지 않는다.
- 검토 근거: Web `shared/ui/src/NotificationUI/notificationMockData.ts`·`NotificationSettings.tsx`, Office/Lab `src/store/useNotificationMockStore.ts` 및 설정 화면/타입. Web `d11fb8759`, Office `b57bfbe`, Lab `1fbcacc`에서 읽기만 했다. Figma/Notion 전수 재조사·제품 코드/branch/PR/runtime·외부댓글 쓰기는 하지 않았다.
- **조사 정정:** Codex가 최초12:23 버전을 읽은 후12:29 수정본을 재조회하지 않고 ‘기공소 예시 여부/Support·밀링 전체 코드/defaultChannel 의미’의 질문을 안내했다. 사용자 지적 후 원문 재조회로 오류를 확인·사과했다. [사용자 답글44800](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=44800)의 마지막 수정12:38:15에는 defaultChannel과 Support·밀링 결제/업데이트 질문이 남아 있었다. 사용자가 수정할 복사문은 **밀링센터 결제 한 항목만** 남기며 Codex가 외부 댓글을 직접 수정하지 않는다. 이전 커밋83af533/4762a9e의 초안 표현은 이 정정으로 대체한다.
- **사용자 최종 질문 확인:** [새 답글44801](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=44801), 2026-11-04 12:43:26 KST에 **‘기공소의 밀링센터 주문 > 결제 항목은 어떤 domain/category로 제공되는지’만 질문**한 것을 확인했다. 이전44800은 현재 댓글 목록에 없고 최종 질문 정리는 적절하다. 이 질문의 후속 답변은 아래44802로 반영했다.
- **최신 BE 답변 확인:** [Leo 답글44802](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=44802), 2026-11-04 13:06:40 KST: “기공소 밀링센터 주문 > 결제는 알림센터 스펙 아웃입니다!” 기존11/3 PRD #14/Figma 근거의 유지 판단보다 최신인 명시적 범위 답변이다. 해당 항목은 알림 설정·알림 샘플에서 제외할 대상으로 정리한다. **밀링 주문 업데이트·실제 밀링 업무 결제 기능·Clinic/Office 결제/크레딧/추가 조회 화면은 제거하지 않는다.**
- **Jira 확인 단계의 경계:** 당시에는 제품 코드·runtime·Jira/Notion/Slack을 변경하지 않았고 Web `d11fb8759`/Lab `1fbcacc` clean을 확인했다. 후속 사용자 승인으로 아래 최소 구현만 진행했다. Swagger는 다시 조회하지 않았으며 **마지막 확인12:33에는 신규 설정 계약이 미반영**이었다. 이 답변을 새 API 배포 완료로 해석하지 않는다.

### 후속 승인 구현·검증 — 2026-11-04

- Web `shared/ui/src/NotificationUI/notificationMockData.ts`의 Lab 밀링 결제 설정5줄 제거. Clinic ko/en 전체 mock 데이터는 이전 HEAD와 동일하고, Lab 인박스 `mock-payment`는 실제로 밀링 주문 업데이트를 표시하므로 보존했다.
- Lab 앱 `src/store/useNotificationMockStore.ts`의 결제 설정·결제 예시 알림17줄 및 해당 항목에만 쓰이던 `notificationPayment` en/ko·registry10줄 제거. 남은 참조 없음 확인. 실제 밀링 업무 결제, 밀링 주문 업데이트, Clinic/Office 결제·크레딧·추가 목록은 그대로다. 현재 Lab README/AGENTS의 로컬 번역 관리 기준을 적용했으며 Google Sheet는 수정하지 않았다.
- 검증: Web 필수 Clinic/Lab/Admin 타입·lint 오류0(기존 경고 유지), admin guard9·shared21/32 테스트 통과. Lab 변경4파일 ESLint·diff 통과, 명시한 `jest.config.js`로 기존 번역 테스트3/3 통과. 첫 Jest 시도의 다중 config 선택 오류는 명시 config로 해소했고 제품 설정을 바꾸지 않았다. 독립 diff 검토에서 추가 결함 없음.

| 최종 코드·실행 조건 | 영향 화면·행동 | 결과 / 한계 |
| --- | --- | --- |
| Web Lab `08505823a`, 저장 로그인, PC1280·모바일390 | 설정→뒤로→전체 인박스 | 결제 설정 없음, 주문/밀링 업데이트 유지, JS pageErrors0. Headless 실제 브라우저 검증이며 사용자 표시 창 조작은 아님. Clinic은 변경 없는 ko/en 데이터 전체 대조 및 이전 실행 근거 재사용 |
| Lab Android `5d21853`, 기존 INTERNAL·OWNER·DIRECTOR 단일 소속, OS ON | Home 벨→전체 인박스→설정→밀링 상위/Push OFF·ON→소속 시트→재진입·Home | 각 mock 소속3알림·5설정, 결제 없음·밀링 업데이트 유지. 실제 탭으로 토글 복원, 시트2행 열기/닫기·Home 벨 정상, fatal 관찰0 |
| Lab iOS `5d21853`, 같은 기존 실계정, OS OFF | 같은 화면 경로·밀링 상위 OFF·ON·Push 안내 취소·시트 왕복 | 결제 없음·3알림/5설정 유지. 안내 팝업은 실제 좌표 탭으로 취소, OS 설정 이동 없음. 계정 문맥·원래 mock 소속/토글 유지, fatal 관찰0. OS OFF→ON이나 실제 다중소속 검증은 아님 |

- 양 앱/웹 전체 재검증이나 BE 실제 저장·푸시 읽음·최종 사용자 QA 완료로 확대하지 않는다. 이번에는 API/생성 모델·네이티브 설정·권한 정책·서버 데이터·새 메뉴·새 테스트 파일·PR·외부 문서를 변경하지 않았다.
- 세부 증거: `/tmp/notification-web-1104-final.md`, `/tmp/lab-settings-1104-{1280,390}.png`와 대응 inbox 캡처. 앱은 `/tmp/lab-milling-removal-runtime-20261104.md`, `/tmp/lab-milling-{ios,android}-1104-{inbox,settings,milling-off,sheet,reentry,home}.png`. 앱 기본 `yarn start`의 오래된 debugger 옵션은 현 CLI에서 거부되어 제품 파일 변경 없이 `yarn react-native start --port 8082`로 검증했다.
- **로컬 마감:** 이번 실행한 Lab Web3005·Metro8082·전용 headless 브라우저·Android AVD·iPhone17Pro/DeviceHub 창을 종료했다. 기존 로그인/앱 데이터/권한/배너 이력은 보존했다. Office Metro·제품 코드는 재실행/수정하지 않았다. 개인 체크포인트를 원격 보존하고 확정 계약 또는 사용자 재개 요청을 기다린다.

### 후속 DEV Swagger 확인 — 2026-11-04 12:33 KST

- 사용자 지시: 실제 Swagger에 있으면 가능한 계약 범위로 진행하고 없으면 인지/정리/메모리한다. [DEV OpenAPI 원문](https://dev-api.dentlink.io/v3/api-docs)을 직접 HTTP GET하여200 확인. 웹 열기 도구는 접근 오류였으나 직접 조회는 성공했다. 974 paths/1490 schemas, SHA256 `65e61e41dbd9547954ec082bee3b3bffc59a20861a36f5ec53b522959d507028`, 근거 `/tmp/dentlink-notification-swagger-20261104.json`.
- **결과: 새 설정 템플릿·개인설정 계약은 공개 DEV Swagger에서 미확인.** 전체 path의 summary/description/operationId·schema/property를 대조했다. 최초 이름 `orderScopeOptions`/`defaultChannel`뿐 아니라 수정본 `orderScopes`/`toggleChannel`도 이12:33 응답에0건임을 후속 독립 대조했다. BE 내부 구현 여부나 미공개 endpoint 존재까지 부정하지 않는다.
- 이름이 비슷한 기존 API는 대체 계약이 아니다. `/admin/messages/templates/notifications`는 제목/본문/타입/랜딩을 관리하는 관리자 발송 템플릿, `/codes/preference`는 `key/optionValues[]` 코드, `/app/users/own/push-preferences`는 `preferenceId/pushEnable/enablePersonalOrders/settings[{id,type,enable}]`의 구 앱 설정이다.
- 따라서 이번 조건부 구현은 시작하지 않고 수정된 초안과 최소 확인사항만 기록한다. 제품 코드/API 생성물·branch·PR·서버·기기는 그대로 종료 상태다. 후속 명세/답변을 받으면 실제 공개 계약을 다시 대조하며 그 전 자동 조회·폴링은 하지 않는다.

## 2026-11-03 요구와 마감 상태

| 요구 | 오늘 처리와 현재 상태 |
| --- | --- |
| 알림센터·앱 추가 목록·이메일 범위 분리 | Notion/Jira/개인 정본 분리와 원 조사 세션 인계 완료. 승인 후 코드에서도 이메일 전용 native/association 설정만 분리했고 노티/푸시의 공통 URL 처리·기존 Airbridge/Lab `/q/*`는 유지 |
| FE가 할 수 있는 디자인·연결 선행 작업 | 기존 알림 UI를 유지·보완하고 Web/Office 실제 소속 활성화·Web 팝업/토스트·공통 랜딩 연결을 보완. 실제 알림 데이터/설정 저장/집계/읽음은 DEV mock 및 BE 계약 대기 |
| 추가 Office 조회 목록을 웹 모바일 기준으로 구현 | Credits/Statements 및 기존 REST는 이전 선행 구현. 오늘 크레딧 배지·긴 설명·소속/권한/진입·뒤로를 보완/검증. 별도 메뉴·PDF·Pay Now·미확정 결제내역을 추가하지 않음 |
| 권한·제품·기기별 알림 설정 메뉴 | MEMBER 범위 선택 숨김·담당 범위 고정, OWNER/PAYMENT_MANAGER만 Payments, Web Clinic Shipping 추가. Lab My Orders/Email/SMS 제외·Web Push 미노출 유지. Lab 밀링 Payments는11/3 당시 PRD #14/Figma 근거로 유지했으나 **11/4 Leo 답변44802로 범위 제외·후속 코드 제거 완료** |
| 공통 딥링크·소속 변경 예외 | 실제 활성화 완료 후 이동, 계정/소속 변경·늦은 응답·중복 푸시 callback·Android 구독 타이머·채팅 ID 변환 문제를 보완. 수정 내역은 제품 commit과 실행 기록에 보존 |
| 앱 영향 화면 크래시 점검 | 양 앱 iOS/Android에서 현재 실계정으로 접근 가능한 공통 소비자까지 확대 점검. 발견한 동작 오류 수정 후 영향 화면 재검증. HMR/종료 중 renderer 관찰을 운영 크래시 해결로 합치지 않음 |
| 브라우저 경고·Lab 화면 조작·창 유지 | `--no-sandbox` 제거 및 정상 자동화 표시 확인. 두 제품 실제 표시 창에서도 검증. 별도 headless 검사와 표시 창 조작을 구분하며 창 겹침/가시성을 기능 성공 근거로 삼지 않음 |
| 시뮬레이터·에뮬레이터 복구·서비스별 확인 | 기존 로그인·데이터를 보존해 복구하고 Office/Lab 각각 양 OS 점검. 마지막 종료 지시가 이전 화면 유지 지시를 대체하여 현재 종료 |
| 디자이너 헤더 높이 질문 | 코드값 확인·공유문 전달, 사용자 공유 완료. 알림함/설정50, 공통44, 채팅56 등이며 모든 화면을50으로 변경하지 않음. 실제 물리 픽셀 실측 아님 |
| 로그인·비밀번호 저장 및 이후 재사용 | Mac Keychain에 네 제품 개발 계정 저장, 모두 실제 DEV 로그인/own profile 검증 성공. 전용 profile 및 새 독립 browser context에서 양 웹 로그인 재사용 성공. 공통 재사용 지침 반영, 비밀번호 자체는 Git/로그에 없음 |
| DL-17202 상태 | 17:55 KST 해야 할 일→진행 중 변경·재조회 완료. 설명/댓글/parent/다른 카드 변경 없음. 완료/최종 QA로 전환하지 않음 |
| commit/push·메모리·로컬 마감 | 세 제품 원격 HEAD 일치/clean 확인. 개인 체크포인트와 실행 결과를 원격 보존. 이 작업의 서버/전용 브라우저/기기는 종료, 로그인·앱 데이터 보존 |
| 설정 파란 OS 배너 1회 | 18:46 누락 확인 후 사용자 승인으로 양 앱 보완·push 완료. 실제 표시 후 별도 기기 이력 저장, 현재 표시 유지·닫기/재진입/재시작 시 숨김. 전역 팝업과 별도이며 서버 수신 설정은 바꾸지 않음. 양 OS 실행 및 iOS 권한 전환 제한은 아래 구분 |

## 제품 작업 위치와 Git

2026-11-05 최신 후속: 기존 checkout/branch/worktree에서 Unread 숫자·Lab 실제 소속 연결에 이어 OS OFF 배너/팝업·Shipping 위치를 반영했다. 앞선 Lab 밀링 결제 제외·Clinic Credits Email·이메일 잔존 native 정리는 유지한다. 검증·원격·로컬 실행 상태는 각 날짜의 최신 마감 기록을 따른다.

| 제품 | checkout | branch / upstream | 원격 반영 HEAD |
| --- | --- | --- | --- |
| Web | `/Users/parkjongsun/Repository/dentlink-client-notification-center` | `feature/DL-17058` / `origin/feature/DL-17058` | `6a0bd7caf1dc05502730e1d85b69442cc461586f` |
| Office | `/Users/parkjongsun/Repository/dentlink-app` | `feature/DL-17059` / `origin/feature/DL-17059` | `be825ad6c0ad9cf08c7ee64bb5f52d721ef0ea64` |
| Lab | `/Users/parkjongsun/Repository/dentlink-lab-app` | `feature/DL-17060` / `origin/feature/DL-17060` | `193ee8b5668f345357bea5dd9d9a6fd9ffb90b5d` |

- Web 오늘 주요 단위: `5cde12f8f` 이메일 설정 분리 → `eceb6bbe1` 실제 소속 연결 → `056056c92` 전환 취소/모바일 토스트 → `d11fb8759` 권한/Shipping.
- Office: `b78947f` native 분리 → `35425f2` 공통 연결/OS 복귀 → `c85865d` Credits 표시 → `358b400` 중복/소속 경합 → `18033bc` raw 링크 타이머 → `8f09cb1` 채팅 ID → `6bf1c58` 설정 권한 → `b57bfbe` 설정 배너 1회.
- Lab: `04cfe7f` native 분리 → `d8f7fc6` 공통 연결/OS 복귀 → `7ebc124` 활성화 후 소속 확인 → `3686fc0` raw 링크 타이머 → `be4512b` 밀링 취소 요청 보호 → `1fbcacc` 설정 배너 1회.
- 원격 feature 일치는 최신 master/main 전체 반영이나 release 포함을 뜻하지 않는다. 재개 시 필요한 base 변경을 fetch·대조한다. 이번에 merge/rebase/PR/CodePush/배포는 하지 않았다.

## 실제 검증 범위와 한계

- Web Clinic/Lab 실제 OWNER PC1280·모바일390 설정/Back/닫기, Clinic Shipping 토글, Lab 기존 구성 유지 확인. 실제 Clinic 다른 소속 전환은 이전 오늘 실행으로 확인했고, 실패/경합 및 Lab 다중 소속은 별도 합성 검사로 구분한다. 현재 웹 계정에 MEMBER 소속이 없어 실제 MEMBER 검증은 못 했다.
- Office/Lab 확대 실행은 `8f09cb1`/`be4512b`에서 수행했다. 이후 Office `6bf1c58` 설정 변경은 Android 실제 OWNER, iOS MEMBER→OWNER→MEMBER 전환과 오래된 callback 거부를 **해당 영향 화면에서** 재검증했다. 모든 화면을 마지막 SHA에서 다시 전수 실행했다고 확대하지 않는다.
- 마지막 배너 변경 `b57bfbe`/`1fbcacc`는 양 앱 Android 실제 OS ON→OFF→ON과 첫 표시·닫기·재진입·cold restart를 통과했다. Lab iOS는 실제 OS OFF에서 첫 표시·닫기·재진입·cold restart와 mock 표시소속 변경을 확인했다. Office iOS는 실제 OS ON 미노출·이력 미기록을 확인했고, OFF는 native 권한 조회 응답만 임시 대체해 화면·영속·실제 MEMBER→OWNER→MEMBER를 확인했다. **iOS 실제 OS 토글 성공, 실제 로그아웃/계정 변경/재설치, Lab 실제 다중소속 검증으로 확대하지 않는다.** 변경 파일 lint 오류0·실제 컴포넌트 하네스 Office10/Lab11 통과, 독립 코드 검토 추가 결함 없음.
- 기존 Web 타입/lint/필수 push 검사·공통 테스트와 관련 임시 실제 소스 하네스, Office/Lab 기존 tests·관련 ESLint 통과. 앱 전체 tsc의 기존 Office6진단/Lab5진단은 남고 변경 파일 신규 진단은 없었다. 테스트 수치는 수행 차수마다 범위가 달라 임의 합산하지 않는다. 상세는 실행 문서/당일 이력을 따른다.
- 실제로 받은 URL을 OS로 여는 검증과 실제 FCM 수신→REST 저장은 다르다. iOS 실제 OS ON 복귀, 일부 실제 역할·로그인/deferred·Lab 다중소속/SHARED·유효 밀링 상세 및 실물 QR/HID/촬영은 남는다. 미검증을 사용자 QA에 넘겨 완료 처리하지 않는다.
- 기존 **Office Support `/office/chat-messages` 404**는 양 OS 실제 조회와17:40 DEV Swagger에서 확인했다. 주문용 endpoint는 대체 계약이 아니다. 현재 지원/대체 조회 경로를 BE에 확인해야 하며 이번 알림 변경에서 임의 새 API/오류 UX를 만들지 않았다.

## 로컬 환경·개발 계정 마감

- **11/5 최신:** 사용자 확인용 화면 실행은 보류했다. 후속 Unread 배지 검증을 위해 재기동한 기존 시뮬레이터·에뮬레이터와 Metro8081/8082는 종료했다. 웹은 서버 없이 실제 컴포넌트 렌더로 검사했으며3000/3005는 이 세션에서 시작하지 않았다. 기존 로그인·키체인·권한 유지. 아래11/4 이전 종료 기록은 당시 근거다.
- **11/4 확정 범위 정리 후 최종 마감:** Office/Lab 양 OS 영향 검증을 위해 재실행한 Metro8081/8082·Android AVD·iPhone17Pro·해당 DeviceHub 창을 모두 종료했다. 3000/3005/8081/8082 listener 없음, adb 기기0·booted simulator0 확인. 양 앱 원래 Home/소속·로그인·OS 권한과 Keychain은 보존했다. Office Android OWNER/iOS MEMBER, Lab 양 OS 기존 소속에서 확인한 범위와 미검증은 최신 범위 정리 절을 따른다.
- **11/4 Credits Email 후속 마감:** Clinic Web3000/Office Metro8081·전용 브라우저·양 OS 기기/DeviceHub 창을 실행해 영향 검증한 뒤 종료했다. 기존 로그인·권한·앱 데이터는 보존했다. 앞선 Lab 검증 서버/기기도 계속 종료 상태다.
- **11/4 후속 검증 마감:** 위 밀링 결제 제외 검증에 필요한 Lab Web3005/Metro8082·iOS/Android만 잠시 실행 후 종료. 3000/3005/8081/8082/9233 listener 없음, adb 기기 없음, booted simulator 없음을 재확인했다. 아래11/3 보관 로그인·Keychain·기기 데이터는 그대로다.
- 18:46 종료 후 배너 검증에만 Office8081/Lab8082·Android AVD·iPhone17Pro를 잠시 재실행했다. **19:19 KST 다시 종료:** 3000/3005/8081/8082/9233 listener 없음, Android adb 기기 없음, booted simulator 없음, 해당 iPhone 창 닫힘을 확인했다. 각 기기 원래 소속/Home·OS 권한·테스트 함수/인터셉터를 복원하고 로그인·앱 데이터는 유지했다. Web 서버/브라우저는 재실행하지 않았으며 일반 Chrome·IDE·다른 세션은 건드리지 않았다.
- 로그인 참조는 Git 밖 `~/.local/share/codex-test-sessions/dentlink/development/`. `browser-profile`0700, `web-auth-state.json`0600이며 새 독립 context 재사용까지 검증했다. 기기 앱 데이터·로그인은 보존했다.
- Keychain service는 `codex.dentlink.development.{web-clinic|web-lab|app-office|app-lab}`. `secure-login-entry/keychain-references.json`에는 비밀 없는 참조만, `credential-validation.json`에는 검증 결과만 보관한다. 네 계정 모두 실제 DEV login·own profile HTTP200/정상코드/서비스·계정 일치 검증 완료이며 보안 입력창은 closed다.
- 계정 추가/변경이 필요할 때의 로컬 보안 입력창은 위 전용 디렉터리의 `secure-login-entry/secure-login-entry` 실행 파일이다. 비밀번호를 채팅으로 받지 않고 사용자 직접 보안 입력을 사용한다.
- 재사용은 유효 profile/기기 세션 우선, 필요할 때 키체인. 저장 경로/지침은 [Reusable Local Test Login](../SESSION_WORKFLOW.md#reusable-local-test-login)을 따르며 비밀번호·토큰·실제 계정 응답을 Git/로그/대화에 옮기지 않는다. 이 Mac의 보관 성공이 다른 컴퓨터로 비밀번호가 동기화됐다는 뜻은 아니다.

## 문서·카드와 인계

- Notion은 같은 Development Documents 위치에서 원 조사 대문·앱 추가 단일 문서·이메일 대문으로 분리했다. 사용자 최종 확인 완료. 본문/의견/기존 공유 링크를 보존했고 불필요한 앱 추가 중간 대문은 제거했다.
- 원 조사: [모바일 웹 대비 앱 미지원 기능 현황](https://app.notion.com/p/innovaid/3fece072e82f80d5a02fda9a76cd51b7). 앱 추가: [앱 지원 추가 항목 검토·구현](https://app.notion.com/p/innovaid/40cce072e82f81439d7bc253192e966b). 이메일: [이메일 CTA 대문](https://app.notion.com/p/innovaid/40dce072e82f819ca557c474effabaea), 하위 범위/FE·BE비교/SES조사3개.
- DL-17174→DL-17202는 Office 추가 목록 구현(진행 중), DL-17179는 후보 검토 이력, DL-17183→DL-17187은 별도 이메일. 카드 분리/본문은 앞선 승인 작업으로 정리했고 마지막 상태 변경은 DL-17202만 수행했다. 이번 마감에 Notion/Jira/Slack을 다시 수정하지 않았다.
- 원 앱 미지원 조사 세션(`01a17657-caad-70f1-9a40-dbde874a3d42`)에 범위·문서 위치·이메일 분리·메뉴 후속 기준을 인계했고 수신/idle을 확인했다. 이번 배너 보완은 기존 알림 설정 범위라 새 카드/페이지·원 조사 세션 재개가 필요 없다. 사용자의 Jira/Notion 추가 정리 질문에도 현재 구조·범위 정리가 완료됐다고 답했고, 이번 구현 결과는 개인 체크포인트에 기록한다.

## 현재 범위와 완료 경계

- **이번 기능:** Clinic/Lab 웹 알림함·수신 설정, Office/Lab 앱 알림함·수신 설정, 인박스 알림(NOTIFICATION) 클릭 및 앱 푸시(PUSH) 클릭의 랜딩·딥링크·REST 읽음 연결, 합의된 추가 앱 조회 목록이다.
- **추가 조회 목록:** Office 크레딧 잔액·이력과 청구서 목록(DL-17202). 결제내역·PDF·Pay Now 등 미확정 후보를 자동 포함하지 않는다.
- **사용자 확정:** 추가 목록은 노티·푸시 외 별도 메뉴가 없어도 수용한다. 메뉴 개선은 후속이며 현재 작업의 선행 조건이 아니다. 이미 목록이 생겼다는 이유로 시트의 ‘알림센터 오픈’이나 이동 없음 정책까지 임의 변경하지 않는다.
- **이메일은 완전히 별도:** 이메일 CTA·앱 설치 여부에 따른 웹/앱 연결·웹 fallback·SES·이메일 분석/클릭 추적은 이 기능의 검토·구현·검증·완료 조건에 포함하지 않는다. [별도 이메일 체크포인트](dentlink-email-cta-tracking.md)와 DL-17183→DL-17187에서 관리한다.
- 기존 알림 설정의 **Email 수신 채널 표시·저장**은 이메일 CTA/추적과 다른 기능이다. 이번 분리를 승인된 수신 설정 UI 삭제 근거로 확대하지 않는다.
- **현재 구현:** 실제 진입점의 알림 UI, 추가 Office 목록의 기존 REST 조회, Web/Office 실제 소속 선택·활성화, 양 앱 공통 딥링크의 소속 활성화와 OS 정상 복귀 연결까지 보완했다. 알림 목록·읽음·수신 설정·소속별 미읽음 집계는 아직 개발용 mock/계약 대기이며, Lab 소속 선택 UI도 mock이다. PR·merge·배포·최종 QA 완료가 아니다.

## 유지할 기능 정책

### 알림 목록·읽음·랜딩

- 목록·읽음은 기존 REST를 우선 재사용한다. 기기 간 실시간 동기화·알림 전용 SSE·읽음 동기화용 silent/data FCM·대체 주기적 폴링은 제외한다. 기존 사용자 노출 FCM/Notifee와 Lab 배송·픽업 SSE는 유지한다.
- 소속별 최신순, 전체/안읽음 탭, LinkTalk 인박스 제외가 기준이다. 노출·스크롤만으로 읽지 않으며 개별 클릭·전체읽음·푸시 클릭을 읽음 계기로 삼는다. ‘개별 읽음 제외’는 별도 읽음 버튼을 두지 않는 의미다.
- 현재 요구에는 삭제 UI·신규 FE 삭제 호출이 없다. 기존 DELETE API 폐기나 다른 사용처 제거까지 확정한 것은 아니다.
- [PM 10/29 13:55 답변](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1793249757598429)에 따라 푸시는 클릭 기준이며 대상 삭제·권한 없음으로 랜딩하지 못해도 읽음 대상이다. 인증·해당 소속 준비 후 요청하고 요청 실패는 읽음 완료로 기록하지 않는다.
- `notificationId` 직접 전달은 필수가 아니다. 다른 정보 조합도 가능하되 같은 화면으로 가는 서로 다른 알림을 구분해야 한다. 업무 ID·랜딩 URL만으로 알림 identity를 추측하거나 과거 알림까지 임의 일괄 읽음 처리하지 않는다.
- 알림 읽음과 자체 BE 푸시 클릭 이력은 별개다. BE가 한 API에서 읽음까지 처리할지 FE가 따로 호출할지·식별정보/전달 위치는 최신 계약으로 확인한다.
- 같은 알림의 FCM/Linking/Notifee 중복 콜백 제어와 같은 화면으로 가는 다른 알림 처리는 구분한다. 로그인 대기·employerId→해당 employeeId 확인/활성화·특수 딥링크 동작을 보존한다.
- Web/App 및 NOTIFICATION/PUSH 랜딩은 [알림 현황표](https://docs.google.com/spreadsheets/d/1w1xwwEWRE0KgiJsOvldxIFbtNgWguohurf5kemIrW_g/edit?gid=614410508#gid=614410508)로 대조한다. 이메일 CTA 표와 혼용하지 않는다.

### 수신 설정·OS 권한

- Employee 기준 서버 수신 설정을 웹·앱에서 공유하고 기기 OS 권한은 분리한다. 웹 PUSH 조작은 숨긴다. Office/Lab 지원 채널을 구분하며 Office 구성을 Lab에 그대로 복제하지 않는다.
- **Office Credits Mail 추가:** 11/4 15:49 PM 수정 요청으로 Web/Office UI의 Email 수신 채널을 추가했다. 서버 초기값·저장·마이그레이션은 명세 확인 대상이다. 11/5 최신 PRD5-6에서 USER/Employee 수신 단위 분리·중복 발송 금지·동일 인박스 최신순 노출 방향을 확인했다. USER는 domain 이름과 다른 개념이다. 설정 위치·기존 프로모션 동의 관계(#20), 소속 공통 노출·계정 읽음·전환기 집계 제외 제안(#21), 이벤트/채널 목록(#22)은 Open이므로 Employee 설정을 임의로 이관하지 않는다.
- **Lab 밀링센터 주문 > 결제 제외:** 11/4 Leo 답변44802 기준으로 mock 설정/샘플 제거 완료. 밀링 주문 업데이트는 유지한다. 이 결정은 실제 밀링 업무 결제나 Clinic/Office 결제·크레딧의 제외를 뜻하지 않는다.
- 신규 가입·신규 소속 PUSH ON, 기존 PUSH 선택 보존 방향을 유지한다. 실제 초기값·마이그레이션은 BE 계약으로 확인한다. **Lab My Orders는 제외 확정**이며 과거 제안/티켓 제목으로 되살리지 않는다.
- 상위 OFF는 하위 OFF, 상위 다시 ON은 하위 기본 ON이다. 하위를 모두 OFF해도 상위까지 자동 OFF하지 않는다. 숨긴 채널을 저장 시 덮어쓰지 않도록 실제 catalog/저장 규칙과 맞춘다.
- Office 정책상의 Admin은 `OWNER`, Billing Manager는 `PAYMENT_MANAGER`, Manager는 `EDITOR`다. 현재 소속에 일치하는 실제 authority를 사용하며 새 `ADMIN` API enum을 발명하지 않는다.
- MEMBER의 My Orders 수신은 Assigned Dentist 기준이다. 알림 수신 설정과 홈/주문/LinkTalk 조회 필터는 이름만으로 합치지 않는다. Office `usePersonalOrdersPreference`의 `pushEnable:true` 결합도 함께 점검한다.
- LinkTalk/Support Push 설정은 자동 이벤트 채팅 자체를 끄는 의미가 아니다.
- OS OFF에서 특정 PUSH 선택→OS 설정→정상 복귀 후 권한 ON이면 선택한 항목만 저장한다. 재시작·계정/소속 변경 등 흐름이 끊기면 과거 선택을 버리고 서버 저장값을 유지한다. 임의 유효시간이나 복잡한 복구 정책을 발명하지 않는다.
- 기존 `PermissionProvider`의 OS 허용과 서버 preference 초기화/upsert 결합은 남아 있다. 새 OS 조회 hook이 있다는 이유로 분리가 완료됐다고 판단하지 않는다.
- **전역 OS OFF 팝업:** 10/30 17:30 기기별 로컬 1회 노출 선행 구현 완료. 실제 표시 후 기록하며 계정·병원 변경으로 초기화하지 않는다. 재설치·이력 유실로 재노출되는 것은 수용한다.
- **설정 화면 파란 배너:** 11/5 14:49 Slack 및 Figma405:23592 기준으로 **OS OFF 동안 상시 표시**하며 닫기 버튼은 없다. 과거 기기1회 배너 키/조회/저장은 제거하고 기존 저장값은 더 이상 노출 판단에 사용하지 않는다. OS ON이면 숨긴다. 자동 안내 팝업의 `NOTIFICATION_PERMISSION_NOTICE_SHOWN` 기기1회 정책과 구분한다. 11/3 배너1회 구현은 과거 이력이며 현재 정책이 아니다.
- **도메인/카테고리 표시:** 10/30 18:01 사용자 결정으로 BE 계층/명칭을 그대로 노출할 의무가 없다. 같은 원본 row 안에서 하위 카테고리를 상위처럼 보이게 하거나 도메인을 숨길 수 있다. 저장 식별자를 유지하고 무관한 row는 합치지 않는다. `title`, `key/label` 분리는 준비됐지만 실제 enum/catalog adapter는 미확정이다. [디자인 기준](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4?node-id=314-23253)

### 소속 전환·미읽음 표시

- 올바른 employer/employee 활성화 후 해당 소속 알림을 보여준다. 웹은 성공 후 대상 알림 팝업 한 번 자동 열기·토스트까지 가능한 방향이며 앱은 대상 스크린으로 연결한다.
- 알림에서 이동했는지, 이전/이후 병원명은 이번 이동의 임시 정보로 처리한다. 이 목적만으로 영속 저장·신규 BE API를 요구하지 않는다. **Web·Office·Lab 소속 조회/활성화는 기존 실제 API로 연결**했으며 Web 팝업·토스트, Lab 대상 알림함1회 복원까지 보완했다. 11/6 사용자 확인으로 Lab 다중소속 서버 전환은 이번 잔여에서 제외하며, 필요한 제품의 미읽음 집계 계약은 계속 대기다.
- 벨 미읽음 점은 모든 소속 중 미읽음 존재 여부, 현재 목록·전체읽음은 현재 소속 기준이다. 위치별 숫자/점과 집계 응답은 최종 디자인·BE 계약에 맞춘다.

## 남은 일과 다음 시작 순서

| 순서 | 할 일 | 필요한 조건 / 완료 기준 |
| --- | --- | --- |
| 1 | 실제 권한·OS 미검증 해소 | Office 실제 병원 전환은11/6 확인. 비OWNER 서버 권한과 iOS 실제 OS OFF/ON은 별도 실계정/실기기 검증. Lab 다중소속은11/6 사용자 확인으로 이번 범위 제외. 미읽음은 계약 대기 |
| 2 | 새 BE 명세와 기존 구현 대조 | 목록/페이지·필터, 소속별 미읽음, Employee catalog/default/migration/설정 저장, 푸시 식별·클릭/읽음 계약을 확인. 새 API/notificationId 필수를 먼저 요구하지 않음 |
| 3 | 실제 데이터 연결 및 mock 제거 | 제공된 계약 범위부터 연결, 대체된 mock만 정확히 삭제. 소속별 미읽음 포함. 숨긴 채널을 임의 덮어쓰지 않음 |
| 4 | OS와 기존 서버 preference 이관 | PermissionProvider의 OS 허용→legacy upsert와 Office My Orders의 pushEnable 결합을 새 저장 계약에 맞춰 분리. 구 production 설정 초기화를 계약 없이 통째 제거하지 않음 |
| 5 | 푸시 읽음/클릭·실역할 실행 검증 | 현재 로그인·해당 소속 준비와 identity를 검증한 뒤 REST 연결. 실제 FCM 수신·중복/동일화면의다른알림, 실패/삭제, 실제 역할/OS/기기 조건 검증 후 사용자 QA |
| 6 | PR/release | 실제 연결 후 새 UI의 DEV 제한 해제·운영 진입 전환. 구현·에이전트 실행 검증·사용자 QA를 구분. 현재 PR 생성/merge/배포 지시는 없으며 자동 진행하지 않음 |

- **병행 확인:** 기존 Office Support의 현재 BE 조회 계약과 필요한 실제 역할/데이터를 확보하면 해당 미검증을 해소할 수 있다. 메일 CTA/SES·추가 메뉴·새 디자인 발주를 알림센터 선행 조건으로 만들지 않는다.
- **남은 정책 근거:** Lab Home 최근 메시지/Support·자동 메시지 hide의 적용 범위는 후속 명시 근거를 확인한다. 배너는11/5 최신 합의의 OS OFF 상시 노출, 자동팝업만 기기1회를 따른다. 이미 해소한 내용은 정책 미정으로 되돌리지 않는다.
- **11/5 USER 후속 확인:** PRD5-6의 수신 단위 분리·동일 인박스 방향은 확인했다. 남은 것은 #20 설정 위치/기존 SMS 동의 관계, #21 소속 공통 노출·계정 읽음·전환기 집계 제안 확정과 BE 저장 구조, #22 이벤트/채널 목록이다. Promotion(SMS/MAIL), Benefits > Credit(PUSH/MAIL)은 후보이며 실제 catalog/계약으로 확정하지 않는다. 기존 Credits Mail UI는 유지한다. Lab Home 최근 메시지는 본문에 요구가 있으나 대상·위치·읽음·웹/앱 범위 #19가 Open이므로 새 UI를 임의로 추가하지 않는다.
- **앱 전달 전 확인:** 이메일 분리 후 잔존했던 Android 모듈은 제거·기존 JS 방식으로 대체·영향 기기 검증까지 완료했다. 현재 기능 때문에 추가 native 심사 선반영을 요구하지 않는다. 실제 release/CodePush 대상 호환과 Lab main-only 변경의 통합 여부는 전달 단계에서 별도로 대조하며 자동 merge/rebase는 하지 않는다.
- **누락 보완 이력:** 11/3 배너 영속 보완,11/4 후속 승인에 따른 Lab 밀링 결제 알림 제외까지 완료했다. 다음은 공개 BE 계약을 실제로 확인한 범위부터 이어가며, 임의 API/정책 가정이나 자동 조회·폴링은 하지 않는다.

## 정본 자료·Jira·이력

- 정책: [Notion PRD](https://app.notion.com/p/innovaid/3c7ce072e82f811184a8e647444f01fd). 화면: [Figma](https://www.figma.com/design/QLIzKYWzFFlptCYzN36Iq4?node-id=2-6). 원 기획: [FigJam](https://www.figma.com/board/U9Qpm6ACzjGFKyrCoaAuvA?node-id=33-3714).
- 결정 근거: [UX 논의](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1793063024060739), [푸시 클릭/읽음](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1793244658608799), [앱 추가 목록 회의](https://innovaidhq.slack.com/archives/C09613TBE5A/p1793596568281269). 최신 명시적 사용자 정정과 날짜 있는 후속 결정을 오래된 문장보다 우선한다.
- 알림센터 상위 [DL-16140](https://innovaid.atlassian.net/browse/DL-16140). 공통 DL-17057, Web DL-17058/17061/17062, Office DL-17059/17063/17064/17065, Lab DL-17060/17066/17067/17068, UX 사전 검토 DL-17048. 실제 카드 상태·범위는 재개 시 확인하며 카드명만으로 제외 범위를 복원하지 않는다.
- 추가 목록: DL-17174→DL-17202, 후보 검토 DL-17179. 원본 앱 비교 세션 역할은 [모바일웹/앱 차이 체크포인트](dentlink-mobile-web-app-parity.md)를 참조한다.
- 마지막 DEV Swagger 조사: **11/5 11:17:50 KST**, 신규 설정 계약은 미공개. 전체 문서 변경과 필요한 계약 미공개를 구분하며 수치·API별 결과는 위11/5 점검을 따른다. 11/3 기존 API 검토는 [당일 14:05 점검 이력](archive/dentlink-unified-notification-center-2026-11-03-worklog.md), Office Support404 실행은 별도 실행 기록을 따른다.
- 과거 FE API 제안서는 확정 BE 계약이 아니다. 상세 조사·UX 합의·소스/기기 증거·공수 산정·이전 정확한 Git 이력은 [2026-11-03 분리 전 전체 이력](archive/dentlink-unified-notification-center-through-2026-11-03.md)에 보존했다. 과거 ‘현재/다음’ 지시는 최신 범위를 되돌리지 않는다.
- **11/4 산정 역추적 완료:** [Tom의 Slack](https://innovaidhq.slack.com/archives/C09613TBE5A/p1793765218878199)은 AI로 Jira 카드를 만드는 것은 좋으나 스토리포인트 점검이 필요하다고만 했다. 사용자는 통합알림센터를 지적했을 가능성을 제시했지만 특정 카드·기간 과다·잘못된 근거는 원문에 없다. 이후 메인세션에서 사용자 요청으로 FE 하위13개와 [공통 설계 DL-17057](https://innovaid.atlassian.net/browse/DL-17057), [상위 일정 댓글44666](https://innovaid.atlassian.net/browse/DL-16140?focusedCommentId=44666)을 읽었다. 현재 등록 합계31SP와 당시 병행13작업일/잔여12일 설명을 확인했으며 오늘의 잔여공수로 해석하지 않는다.
- **검토 결과:** 합산 `37-7.5+UX1+설계0.5=31SP`는 맞고 Lab의 Office 패턴 재사용도 이미 반영돼 있다. 다만 31SP=186시간과 사용자1명+Codex의13일=78사람시간을 연결하는 측정 기준·생산성 근거, `1+0.5+max(8.5,11.5,9.5)` 병행식의 공통 인간 검토/통합·선행 관계, 카드별24시간/18시간 등 계획치를 뒷받침하는 비교·실측 근거가 부족하다. 별도QA를 빼면서 필수 최종 앱 검증은 유지한 공수 배분도 불분명하다. 검토 요청은 타당하지만 명백한 과다 산정·중복 계산이나 Tom의 실제 지적 이유가 입증된 것은 아니다. PM의 기존 구두 일정 싱크 댓글44669도 보존한다.
- **사용자 결정:** 원문·Jira 점수·기존 일정은 수정하지 않고 앞으로 [공통 산정 지침](../DEVELOPMENT_STYLE.md#dentlink-story-point-estimation)을 적용한다. 이번은 읽기 전용 역추적과 개인 지침 정비이며 새로운 점수·납기를 확정하지 않았다. 사용자 요청대로 기록 정리 후 대기하고 별도 지시 없이 기존 카드를 재산정하거나 제품 작업을 재개하지 않는다.

## 운영 경계

- 이 세션은 통합알림센터 기능을 Web/Office/Lab 함께 담당하며 [FE 상위 세션](dentlink-fe.md)은 공통 조율을 담당한다. 새 세션·worktree를 자동 생성하지 않는다.
- 제품마다 정확한 저장소·활성 작성자를 확인한다. Web 신규 일반 작업은 최신 origin/master, 두 앱은 origin/main 기반 feat/<Jira>→해당 release→main이다. 11/4 이후 신규 브랜치에는 feat/를 쓰고 기존 feature/ 원본은 별도 지시 없이 바꾸지 않는다. 남은 develop을 신규 기준으로 쓰지 않는다.
- 11/3 사용자가 이번 FE 선행 범위의 구현·검증·세 제품 commit/push를 승인했다. PR 생성·merge·배포는 승인 범위가 아니다. 다음 미정 정책/새 기능을 자동 확장하지 않는다.
- Slack은 읽기 전용이며 자동 폴링은 중단 상태를 유지한다. 팀 공유 문서와 개인 작업 메모를 구분하고 의미 있는 마감에 개인 컨텍스트를 commit/push한다. 제품 commit/push는 해당 작업의 명시적 승인을 따른다.

## 2026-11-17 IDE Fastlane 실행 경로 보완

- 사용자가 IDE task `yarn fastlane-android:dev` 실행 시 `command not found: fastlane`(127) 보고. Fastlane2.228.0은 mise Ruby3.2.2에 이미 설치되어 있었으나, `.zshrc`의 mise activate가 non-interactive login shell `zsh -l -c`에 적용되지 않아 system Ruby2.6으로 실행되는 것이 원인.
- 로컬 `~/.zprofile`에 mise shims PATH를 추가하고 정확히 같은 `zsh -l -c`로 Ruby3.2.2/Fastlane2.228.0 인식·version 실행 성공, Lab checkout에서도 경로 확인. 기존 파일은 존재 시 타임스탬프 백업 보존. 제품 소스/브랜치 변경 없음. 빌드·Firebase 업로드·CodePush는 실행하지 않음.
- 사용자 설명: Android `fastlane-android:dev`는 Development APK, `fastlane-android:staging`은 Staging APK를 Firebase App Distribution에 빌드/업로드하므로 App Tester 새 설치 파일 제공 용도. CodePush는 기존 설치 앱 JS 업데이트라 App Tester 새 바이너리를 생성하지 않음. 사용자가 실행 시 실제 branch 확인 필요: 이 확인 시 Office checkout은 사용자가 변경한 release/v2.2.5(원격보다7커밋뒤), Lab은 feat/DL-16140였음. 원격동기화/branch 변경은 이번 PATH 수정에서 하지 않음.

## 2026-11-17 Android Fastlane 로컬 실패 조사·실행 준비 보완

- 사용자 첨부 STG 로그: Office validateSigningStagingRelease 실패는 android/app/release.keystore 누락. Lab react-native-vision-camera:clean 실패는 삭제 중 새 Kotlin build 파일 생성. 동시 쓰기/빌드 경합 가능성은 있으나 정확한 실행 주체는 미확정. 단독 `./gradlew :react-native-vision-camera:clean --no-parallel --console=plain`은 10초 성공. 동일 앱의 DEV/STG Fastlane은 순차 실행 권고.
- 사용자 실행준비 조치 승인으로 Office 충돌 태그 office-v2.2.3.74를 /tmp/dentlink-office-tag-before-sync-20261117.bundle에 보존 후 원격 정본으로 로컬만 교체(e0f4d5dd→74037211 peeled commit). 원격 태그 변경 없음. 현재 사용자가 체크아웃한 release/v2.2.5를 origin과 fast-forward(4519d81b→0a131041), 7개 누락 커밋 포함. QA branch/PR 미머지 유지; branch 전환 없음. Lab feat/DL-16140은 원격 동일.
- 양앱 `zsh -l -c` Fastlane 경로 정상, Android bundle check 및 fastlane lanes 정상(개발/STG lanes 로딩). 환경파일·Firebase 서비스계정 파일 존재 여부만 확인, 내용 변경 없음. 양앱 및 알려진 Office worktree에 release.keystore 없음; Repository/Downloads/Documents/Codex worktrees 파일명 검색에서도 기존 keystore/jks 발견 안 됨.
- 사용자에게 설명: release.keystore는 프로젝트 android/app에 놓되 Git ignore된 기존 앱 서명 비밀키. Git clone/pull로 내려오지 않음. 앱개발자에게 기존 배포 키와 두 앱 공용 여부를 확인해 받아야 함. 임의 새 키 생성·debug 키 대체 안 함. 파일을 받으면 양앱 서명 task로 먼저 확인 후 사용자가 IDE Fastlane 실행; APK 빌드/Firebase 업로드 완주까지 검증한 상태는 아님.
- 이번 제품 소스 수정/커밋/푸시/PR머지/Firebase 업로드/CodePush 없음. 이전 QA STG CodePush는 유지. 사용자가 Android DEV/STG 새 바이너리 업로드 뒤 명시 요청하면 STG만 QA 작업 브랜치에서 CodePush 예정; 자동으로 실행하지 않음.

- 후속 확인(2026-11-17): 사용자가 release.keystore를 앱 개발자에게 요청함. 양앱 git fetch --dry-run --tags 오류 없음, 작업트리 clean·upstream 0/0, IDE login shell Fastlane/Ruby3.2.2 인식 재확인. 서명 파일 외 현재 확인된 추가 수정 없음. Office는 최신 release/v2.2.5, Lab은 QA feat/DL-16140 유지. 사용자 파일 수령 후 서명검증이 재개점이며 실제 Firebase 업로드 성공은 아직 미검증.

- 서명 파일 수령·검증 완료(2026-11-17): 사용자가 양앱 android/app/release.keystore 배치. 두 파일 존재·nonempty·Git ignore 확인. keytool로 기존 Gradle storePassword를 메모리/하위프로세스 환경에서만 사용해 열기 및 설정된 alias 존재 확인(키/비밀번호 출력 없음). 양앱 각각 validateSigningDevelopmentRelease + validateSigningStagingRelease 성공(Office7초/Lab12초). 누락 blocker 해소. 실제 APK 전체 빌드/개인키 서명/기존 설치 인증서 일치/Firebase 업로드는 아직 미검증. 사용자 IDE Fastlane DEV/STG 순차 실행 재개 가능, 배포/CodePush는 실행하지 않음.

## 2026-11-17 OS 알림 권한 QA 범위 검토 — 수정 전

- 사용자: iOS 신규 설치 후 최초 알림 요청을 건너뛴 상태에서 Go to Settings가 알림 항목 없는 일반 앱 설정(백그라운드 새로고침/셀룰러)으로 이동. 양앱/iOS·Android 및 연관 OS 경로 검토 요청. 이번은 코드·설치 라이브러리와 Apple/Android 공식 계약 검토이며 기기 재현/코드수정/배포 없음.
- 양앱 NotificationPermissionNotice 및 useNotificationPermissionRequest는 OS 미요청/거절을 구분하지 않고 iOS Linking.openSettings, Android notifee.openNotificationSettings 호출. iOS RNPermissions4.1.5 native mapping: NotDetermined→denied, Denied→blocked. 신규 알림센터는 둘을 한 그룹으로 취급해 최초 권한 요청 경로 누락. 팝업뿐 아니라 알림설정 배너·Push 토글 안내가 같은 영향. Office 현재 release/v2.2.5와 QA feat/DL-16140 사이 이 파일 차이 없음.
- 기존 가입 NotificationSettingScreen의 Allow notification은 공통 requestForNotificationPermission을 호출하며 iOS messaging.requestPermission/Android13+ POST_NOTIFICATIONS request/12이하 Notifee 상태 확인 분기가 있음. 신규 알림센터 경로는 이 요청 절차를 타지 않음. Android 설정 직접 열기는 유효하며 iOS와 동일한 막힘을 확정하지 않음; Android13+ 미요청/재요청 가능/차단을 고려한 요청 우선 권고. checkNotifications만으로 Android13+ blocked를 구분할 수 없다는 공식 라이브러리 계약 유의.
- 양앱 AppState 복귀 권한 재조회·선택한 Push 항목에 한정해 허용 후 저장·소속/context 변경 방어는 존재. 권한 요청 팝업을 새로 연결하면 외부 설정 복귀뿐 아니라 request 반환 후 refresh/선택항목 적용 및 중복 방지 검증 필요. 서버 전체 알림 설정 자동ON/변경 금지.
- iOS Linking.openSettings는 일반 앱 설정 경로. Apple 별도 notification settings URL 지원 존재하나 현재 react-native-permissions4.1.5 openSettings는 일반 앱 설정만 지원하며 Notifee openNotificationSettings는 iOS no-op. Android용 함수를 iOS에 그대로 대체하거나 최신 라이브러리 signature를 현재 설치본에 적용하면 안 됨. 최초 요청 누락은 기존 설치된 request 기능을 JS에서 활용해 수정 가능; 직접 알림설정 딥링크는 별도 호환 확인사항.
- 카메라/사진은 request 후 blocked에서 일반 앱 설정을 여는 점은 적절하나, 공통 requestForPermissionAlert가 설정 이동 직후 onPressAllow를 호출하고 실제 소비자는 카메라/사진 picker를 여는 기존 코드상 위험 발견. 설정복귀/실제 허용 전 기능 실행 가능. 이번 알림 신규 코드가 아닌 별도 범위, 기기 재현 전 확정 크래시로 말하지 않음. Lab 밀링 카메라 request/설정 분기는 별도 구현, 이번 변경으로 묶지 않음. Lab 구 ProfileNotificationSection/useProfileNotification과 양앱 NotificationBanner는 검색상 현재 화면 caller 없어 활성 경로 수정 범위에서 제외.
- 권고 수정 범위: 알림센터 권한 진입 공통 처리(양앱) + 최초요청/차단설정/취소/복귀/선택토글 적용 회귀검증. 네이티브 SDK/앱 모든 OS권한 전면개편은 불필요. 새 사용자 승인 전 QA branch 소스 변경 없음.

## 2026-11-17 Firebase 실제 Android 릴리즈 조회

- 사용자 승인: 양앱 Development/Staging 실제 버전·업로드시각 읽기전용 조회만. Fastlane 기존 서비스계정으로 App Distribution releases.list GET(각 최신3개) 4건 HTTP200. 키/토큰 출력·배포/테스터변경 없음.
- 최신 Firebase 등록(createTime, KST): Office Development2.2.5(135) 2026-11-17 15:30:35 / Office Staging2.2.5(135) **2026-11-12 10:32:20** / Lab Development1.0.6(10) 2026-11-17 15:01:47 / Lab Staging1.0.6(10) 2026-11-17 15:45:35. updateTime도 각각 같은 시각대. 따라서 오늘 신규 릴리즈 등록 확인은 Office DEV·Lab DEV/STG이며 Office STG는 오늘 신규 등록 확인 안 됨. 사용자 'Office STG만 실행' 인식과 실제 결과가 다름을 보고. 누가 실행했는지나 바이너리의 Git SHA는 API 버전·시각만으로 단정하지 않음.
- 실제 등록 확인과 테스터 초대/배포대상/단말 설치/OTA 적용은 별도. Firebase 바이너리 등록 기록이며 CodePush 라벨 아님. 이후 명시 요청 전 추가 업로드/CodePush 없이 대기.

## 2026-11-17 사용자 운영 지침 — 요청 시 Fastlane도 대행

- 앞으로 사용자가 요청하면 CodePush 외에 Fastlane도 앱/환경/소스/기존 서명 확인 후 실행하며 Android Firebase 실제 등록을 API 1회로 확인한다. 사용자가 직접 실행한 건은 요청에 따라 조회만. 개발/STG 같은 checkout 동시 빌드는 피하고, 키/토큰 출력 금지.
- 기본 앱 버전(네이티브 바이너리)과 CodePush 버전을 구분한다. 현재 치과2.2.5·기공소1.0.6 기반 앱은 DEV/STG에 존재하며 호환 QA JS는 별도 승인 시 CodePush. Fastlane 요청을 CodePush/PR머지/운영배포 승인으로 확대하지 않는다. 공통 정본 SESSION_WORKFLOW.md Deployment Result Checks에 반영. 이번은 지침/메모리만 변경, 실행 없음.
