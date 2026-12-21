# 치과앱 Case Preference 소개 화면 문구 누락과 Start 버튼 겹침

## 2026-12-21 스테이징 배포 및 양 OS 사용자 확인

- 사용자가 iOS와 Android 실기기에서 CP 미작성 계정으로 소개 화면에 직접 진입해 이상 없음을 확인했다. 실제 푸시 진입은 확인하지 않았다. 17시 재확인 시 원격 `release/v2.2.7` 최신 커밋은 `fa9bf848`이며 스테이징 2.2.7의 최신 활성 라벨은 iOS v371·Android v370 각각 100%였다. 상용 배포는 사용자가 직접 진행한다. 추가 배포·Jira 변경·모니터링 없이 대기한다.

### 배포 당시 기록

- 사용자 병합 후 [PR #397](https://github.com/Innvoaid/dentlink-app/pull/397)의 `release/v2.2.7@fa9bf848`과 원격 최신 커밋이 같았다. 직전 `6a200f40` 대비 치과앱 소개 화면 TSX 두 파일만 바뀌었고 검증한 `6b759d27`의 기능 코드와 일치했다. 웹·기공소앱·네이티브 변경 없음.
- 사용자 지정 **스테이징만** `yarn codepush-force:staging-mute`로 순차 배포했다. Revopush Dentlink-Office 2.2.7 iOS **v371**, Android **v370** 모두 활성, 필수, 100% 확인. 기존 `isv-logo.png` 572.93 KiB 크기 경고는 이전 릴리즈와 동일한 파일이다. 개발·상용 배포, 새 바이너리·태그, Slack 전송 없음.
- 메인 체크아웃에서 릴리즈 브랜치를 사용 중이라 전용 작업 폴더에서만 인덱스와 파일을 릴리즈 커밋에 임시로 맞췄다. 배포 내역의 브랜치 표시는 `feat/DL-18052`, 변경사항에 실제 소스 `release/v2.2.7 @ fa9bf848` 명시. 배포 전후 Git 트리 `0c5327c9` 일치와 미추적 소스 없음, `yarn install --immutable`, `yarn validate:versions`, 대상과 알림 생략을 확인했다. 종료 시 `feat/DL-18052@6b759d27`의 원래 파일과 의존성 복원, clean 확인. 임시 번들 및 해당 Watchman 등록 정리.
- 본인 담당 [DL-18052](https://innovaid.atlassian.net/browse/DL-18052)만 Ready for Deploy → **READY FOR QA** 전환 후 재조회했다. FE 기록 45903 유지, 상위 DL-18051 변경 없음.
- 푸시는 제보 경로다. 기존 양 OS 공통 레이아웃에서 화면 높이 재계산으로 겹침을 재현했다. 작은 화면에서만 필요한 스크롤과 첫 질문 맨 위 복귀 포함. 로컬 양 OS와 테스트 75개에서 새 크래시·회귀가 관찰되지 않았다. 실기기 OTA 수신과 종료 상태에서 미작성 계정의 실제 푸시 진입은 미확인이다. QA에서는 문구·그림·Start 배치와 작은 화면 하단 안내까지 스크롤 후 Start → 첫 질문 상단을 확인한다. 사용자 요청으로 추가 추적 없이 대기한다.

## 2026-12-21 메인 인계

- [버그 DL-18051](https://innovaid.atlassian.net/browse/DL-18051) · [본인 하위 DL-18052](https://innovaid.atlassian.net/browse/DL-18052). 배포 QA와 분리한 신규 건이다. 접수 시 수정 버전 미지정.
- 작업 폴더의 별도 세션 `01a29763-611e-7003-9244-19a0b1e12716`. `~/Repository/worktrees/dentlink-app-dl-18052` 자체가 Git 루트다. 치과앱 `origin/main@a29d84bc` 기준 `feat/DL-18052`. 초기 상태 clean, 로컬 환경 파일 1개 상속 확인. 메인과 모델·추론·실행 권한 일치 확인.
- 상위 첨부 32255·32256을 비교하면 USER_CASE_PREFERENCE_REQUEST 푸시 첫 진입에서 안내 문구가 보이지 않고 Start 버튼과 이미지가 겹친다. Android 화면이며 앱의 실행 상태와 실제 푸시 URL은 미확인이다.
- 치과앱 `casePreference/:employerId` 경로는 CasePreferenceScreen으로 연결된다. CasePreferenceIntroSection과 일반 진입 경로를 대조한다. 접수 당시 main과 v2.2.7의 src/features/casePreference에는 차이가 없었다. 원인·재현·플랫폼별 영향은 전담 세션에서 확인한다.
- 첫 단계는 조사 후 사용자 보고다. 구현과 Jira 변경은 승인 전이며, 세션 생성과 로컬 준비 외에 메인에서 제품 코드·원격·Jira 변경은 하지 않았다.

## 2026-12-21 전담 조사 결과

- 사용자는 원인 조사만 요청했다. 제품 변경·기기 실행·Jira 변경·배포 없음. 로컬 `feat/DL-18052@a29d84bc` clean. `origin/main`(RN 0.82.1)과 `origin/release/v2.2.7@6a200f40`(RN 0.87.1)의 Case Preference 화면·설문 훅·StepTransition은 같다. 배포 QA와 별도이며 보고된 설치 빌드는 미확인이다.
- Jira 상위 본문은 USER_CASE_PREFERENCE_REQUEST 첫 랜딩을 명시한다. 댓글은 자동 알림 1건뿐이고 하위 댓글은 없다. Android 원본 1080×2340을 실측했다. 이미지와 Start 상단 y가 정상 32256에서 580·1205px(차이 625px), 오류 32255에서 418·444px(26px)이다.
- 프로필 Preferences → Case Preferences는 navigate, 표준 푸시는 data.deeplink를 변환해 `casePreference/:employerId`이면 같은 네이티브 CasePreferenceScreen으로 연결한다. Android 최초 실행·기존 액티비티는 MainActivity의 onCreate·onNewIntent로 처리한다. 소속 경로는 초기 준비 전에는 보류 후 이동, 준비 뒤에는 소속 확인 후 스택을 reset할 수 있다. 주문 번호와 모달 플래그가 더 붙으면 OrderDetailScreen이다. 실제 수신 URL은 확보되지 않았고 표준 경로에 WebView는 없다.
- 조회 2개가 isFetched가 되면 진행 상태에 따라 소개 또는 설문으로 넘어간다. 소개의 제목·설명·안내·이미지·Start는 함께 렌더링되는 정적 요소다. 최초 소개는 별도 등장 애니메이션이 없다. `CasePreferenceScreen.tsx:199`의 소개 StepTransition에만 질문·완료의 transitionContentStyle이 없고 `CasePreferenceIntroSection.tsx:56` 안쪽은 flex: 1이다.
- 같은 두 RN 버전의 캐시에서 Yoga를 각각 빌드해 화면 계층과 스타일을 따로 구성했다. 문자는 예상 줄 높이를 제약에 맞춰 제한했고 버튼 여백으로 추정한 2.625배를 사용했다. 로딩 때 높이를 바꾼 후 소개를 그리면 정상이다. 소개 표시 후 가용 높이를 755→754 또는 756dp로 바꾸면 소개와 문구 높이가 0이 되고 고정 크기 이미지와 버튼은 남는다. 이미지와 Start 상단 간격이 625→26px로 원본과 일치했다. 소개 안쪽 flex: 1 제거 또는 기존 transitionContentStyle 적용 시 각각 정상 유지. 첫 후보는 소개 안쪽 flex: 1만 제거해 콘텐츠 높이를 쓰는 것이다. 공통 푸시나 애니메이션 수정 근거는 없다.
- 실기기 푸시 재현은 아니다. 최초 진입 때 실제 가용 높이 변경 여부와 원인은 미확정이다. 푸시 전용 현상이나 RN 업그레이드 회귀로 단정하지 않는다. iOS도 같은 코드이나 발생 여부 미확인. 추가 확인 시 제보자 Yoonie에게 앱 종료/백그라운드 여부, 정상 캡처 진입 경로와 설치 버전을 확인한다. 승인 후 Android 동일 미시작 계정으로 종료·백그라운드 푸시와 프로필을 비교하고 소개 표시 시점과 가용 높이 변화를 본다. iOS는 동일 경로 회귀를 확인한다.

## 2026-12-21 로컬 수정과 양 OS 검증

- 사용자가 구현 및 직접 보는 시뮬레이터·에뮬레이터 실행을 요청했고, 별도 확인 후 넘칠 때만 스크롤하는 범위까지 승인했다. 오늘 릴리즈와의 관련성은 낮다. 최초 구현 `058945e8`(6/29)부터 소개 flex: 1과 바깥 StepTransition 조합이 있었다. 기존 태그 `v2.2.6.91` = `origin/main@a29d84bc`와 2.2.7 릴리즈 `6a200f40`의 해당 화면·설문·전환 코드는 같다. 이전 버전 조건에서도 재현됐다. 실제 신고한 STG 바이너리·OTA, 푸시 원본과 재측정 계기는 미확정이다.
- 로컬 `feat/DL-18052` 두 파일만 수정. `CasePreferenceIntroSection.tsx`의 flex: 1을 없애 콘텐츠 높이를 유지한다. `CasePreferenceScreen.tsx`는 초기화 중만 스크롤을 비활성화하고 소개에 불필요한 iOS 바운스를 끈다. 첫 질문과 소개가 스크롤 위치를 공유해 스크롤 후 시작하면 제목이 가려지는 문제도 직접 확인해 isStarted 변경 시 useLayoutEffect로 y=0 복원. 공통 UI·딥링크·주문 모달·웹에는 손대지 않았다. 설문·완료는 기존 transitionContentStyle 적용. 새 디자인 없이 기존 Typography, 이미지 150, Start 높이 52와 문구 유지.
- DEV 기기에서 실제 계정은 완료 상태여서 양쪽에 첫 질문이 열렸다. 미작성 소개는 Hermes에서 본인 조회 두 개만 로컬 미작성으로 모의하고 쓰기를 차단했다. 실제 FCM 없이 DEV 딥링크와 프로필을 확인했고 Android 백그라운드 복귀도 확인했다. Android 해상도 변경(1080×2400→1080×2340), iOS 개발 도구에서 가용 높이 18pt 축소로 실제 양쪽 소개 높이가 0이 됐다. 키보드 이벤트만으로는 iOS에서 재현되지 않았다. 수정 후 같은 조건에서 약 412 유지. Android 360×640 제목 줄바꿈, 320×568 하단 안내 스크롤, iOS 가용 영역 435pt 스크롤, 양쪽 Start·첫 질문 상단·뒤로 복귀 확인. 서버 설문 변경 없음. 실제 알림 탭·미작성 계정의 종료 상태와 배포 빌드 확인은 별개다.
- `yarn install --immutable` 완료. `yarn test --config jest.config.js --runInBand --watchman=false --runTestsByPath`로 casePreferenceApi/useNavigationConfig/deepLink 3개 스위트 75개 통과. 두 파일 ESLint·diff --check 통과. typecheck 20건은 컴파일러에 HEAD 원문을 대입한 결과와 메시지까지 같다. 개발 중 훅 추가 직후 Fast Refresh 오류가 있어 양쪽 앱 완전 재실행 후 정상 재검증했다. Android 시작 시 dev loading window 등 비치명 로그가 있었고 재실행한 앱 PID에서 fatal 0이다.
- 외부 Terminal 소유 Metro 8152(`yarn start`의 미지원 --experimental-debugger 대신 `yarn react-native start --port 8152`), Dentlink_API_36 emulator-5572(DEV 2.2.4, 8081→8152·9090 reverse), Device Hub iPhone 17 Pro 5C0E7639-2345-4B3F-9979-56AFDDA1C708(DEV 2.2.5, 실행 인수 -RCT_jsLocation localhost:8152)와 Reactotron 연결 2개·타임라인 유지. 두 기기 모두 같은 작업 트리 JS, 원래 높이 복원, 소개 화면 미리보기. 현재 프로세스에서만 미작성 모의와 저장 차단 유지, 전체 Reload 시 해제된다. iOS 앱 재시작은 위 실행 인수 필요. 설치 바이너리는 이번 릴리즈와 다르다. Codex 재시작 실험은 하지 않았다.
- 비교 화면 `/Users/parkjongsun/.codex/visualizations/2026/12/21/01a29763-611e-7003-9244-19a0b1e12716/comparison.html`. 제품 커밋·푸시·PR·배포·Jira 변경은 하지 않았다. 다음은 사용자의 로컬 확인 및 후속 지시다.

## 2026-12-21 치과앱 릴리즈 PR

사용자 요청으로 `feat/DL-18052`의 `6b759d27`(fix: Case Preference 소개 화면 겹침과 스크롤 위치 수정)을 푸시해 [PR #397](https://github.com/Innvoaid/dentlink-app/pull/397)을 열었다. GitHub에서 base `release/v2.2.7@6a200f40`, head `feat/DL-18052@6b759d27`, OPEN·Ready for review·충돌 없음, CasePreferenceScreen.tsx와 CasePreferenceIntroSection.tsx 두 파일만 +8/−3 확인. 작업 트리 clean. Android 제보와 같은 문구 누락·겹침을 iOS 시뮬레이터에서도 표시 영역 축소로 재현했다. 치과앱 공통 TSX 변경이며 iOS 실푸시 재현과 구분한다. PR까지만 요청한 상태로 병합·배포·Jira 변경·리뷰 추적 없이 대기한다.

## 2026-12-21 로컬 실행 종료

사용자 요청으로 DL-18052 미리보기를 종료했다. iPhone 17 Pro와 Dentlink_API_36의 앱 프로세스 및 기기, Device Hub, Reactotron, 전용 Terminal 2개와 Metro를 종료했다. 앱 메모리의 미작성 모의와 저장 차단은 함께 해제됐다. 에뮬레이터 해상도 원복과 ADB reverse 해제, 전용 작업 경로 Watchman 등록 제거, 다른 연결이 없는 세션 ADB 종료 및 8152·9090·5572·5037 포트 해제를 확인했다. 워크트리와 브랜치, PR #397, 비교 캡처는 유지했다.

## 2026-12-21 병합 전 기록 정리

사용자 요청으로 [하위 DL-18052](https://innovaid.atlassian.net/browse/DL-18052)와 [PR #397](https://github.com/Innvoaid/dentlink-app/pull/397)의 제목·본문을 치과앱 Case Preference 소개 문구 누락과 Start 버튼 겹침 기준으로 정리했다. 푸시는 Android 제보 경로다. 양 OS의 높이 재계산 조건을 재현했으며 실제 푸시에서의 계기는 미확정이다. 직접 진입 딥링크는 6/29부터 있었고 실제 발송 시작 시점은 확인하지 않았다. 상위 DL-18051 원문·첨부와 자동 요약 보존. 하위 Ready for Deploy, [FE 기록 45903](https://innovaid.atlassian.net/browse/DL-18052?focusedCommentId=45903) 무멘션·접두어 확인. PR은 기존 `6b759d27` → `release/v2.2.7`, 검사 5개 성공·충돌 없음, 확인 당시 REVIEW_REQUIRED로 일반 병합 대기. 사용자 직접 병합 예정이며 코드 변경·병합·배포·추적 없음.
