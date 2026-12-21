# Dentlink 앱 온보딩·작업·배포 지침

## 정본과 적용 범위 — 2026-10-29 브랜치 정책 갱신

사용자 작업 지침과 실제 앱 Git·스크립트를 대조해 정리한 개인 운영 정본이다.
웹·치과 앱·기공소 앱은 독립 저장소이며, 이 문서는 두 네이티브 앱의 공통 판단 기준을 담는다.
기능 상세·QA 이력은 해당 기능 체크포인트에 남긴다. 온보딩 최초 조사에서는 제품 코드·PR·Jira·배포를
변경하지 않았다. 이후 승인된 앱 PR 정리는 아래 최신 체크포인트를 따른다.

| 제품 | 저장소 | 개인 체크포인트 |
| --- | --- | --- |
| 웹·관리자 | `Innvoaid/dentlink-client` | [FE 조율](dentlink-fe.md)·기능별 문서 |
| 치과 앱 Office | `Innvoaid/dentlink-app` | [Office](dentlink-app.md) |
| 기공소 앱 Lab | `Innvoaid/dentlink-lab-app` | [Lab](dentlink-lab-app.md) |

- 최신 사용자 지침과 확인된 live 사실을 우선한다. Notion의 편집일·검증 표시·코드 예시는 현재 적용 증거가 아니다.
- 온보딩의 단일 저장소 설명은 분리 전 자료지만, 작업 대상 release에는 그 구조가 남을 수 있다.
  **선택한 브랜치의 실제 구조·진입점·앱별 package 버전을 우선**한다. main/develop의 `src/`와
  구 릴리스의 `apps/lab`·`shared/`를 구분하고, 레이아웃 변경을 작업에 자동 포함하지 않는다.
- 로컬 개발은 기존 [개발 지침](dentlink-app-development-guideline.md)과
  [실행 체크리스트](dentlink-app-local-development.md)를 함께 읽되 제품별 최신 명령을 확인한다.

## 최신 브랜치 전략 — 2026-10-29 사용자 확정

- **릴리즈 대상 선택(2026-11-30):** 같은 배포의 대상이 검증됐으면 그 결정을 재사용한다. 계획이 바뀌거나 자료가 어긋날 때만 [앱 릴리즈 대상 판단 지침](../SESSION_WORKFLOW.md#dentlink-app-release-and-delivery-policy)에 따라 필요한 근거를 추가 확인한다.

- **병원 Office와 기공소 Lab 앱 모두** 최신 `origin/main`에서 `feat/<Jira>`를 만들고, 해당 release에 통합한 뒤 release를 `main`에 병합한다. 웹과 같은 release-train 개념이며 웹의 안정 브랜치명 `master`와 앱의 `main`은 구분한다.
- **11/4 명명 갱신:** 팀 공지에 따라 신규 브랜치의 `feature/`를 `feat/`로 줄인다. PR 제목 prefix 변경은 아니며 기존 branch/PR을 자동 rename하지 않는다. 적용 정본은 [Branch Naming And Draft PR Metadata](../DEVELOPMENT_STYLE.md#branch-naming-and-draft-pr-metadata)다. 시작 기준·release 대상·검증/배포 권한은 유지한다.
- `develop`은 더 이상 운용하지 않는다. 신규 작업 기준·PR 대상·release 이후 동기화 대상으로 사용하지 않는다. 남아 있는 develop은 점진적으로 없애는 방향이며, 기존 ref가 남아 있다는 이유로 과거 전략을 다시 적용하지 않는다.
- 이 정책 변경은 기존 develop의 즉시 삭제·원격 브랜치 정리·열린 PR 변경·병합·배포의 포괄 승인이 아니다. 해당 작업의 명시 권한을 유지한다.
- 아래 10/8·10/12 이력 중 develop 기반 시작·대상·동기화 설명은 이 결정으로 대체됐다. 실제 workflow가 develop으로 PR을 다시 지정하는지 live 코드로 확인하되 자동화의 과거 동작을 정책으로 삼지 않는다.
- **10/29 코드 확인:** Office `main@7f586790`·Lab `main@5144103`의 `.github/workflows/auto-pr-title.yml`은 일반 feature의 base를 아직 `develop`으로 지정한다. 현재 사용자 정책과 불일치하며 향후 PR 생성 전에 자동화 정렬이 필요하다. 이번 확인은 읽기만 했고 workflow 수정·PR 변경은 하지 않았다.

## 과거 앱 개발자 전달 흐름 — 2026-10-12 참고 이력

> 아래는 당시 전달 원문과 판단 이력이다. 현재 일반 작업에는 위 10/29 확정 전략을 적용한다.

출처는 사용자가 이 메인 세션에 전달한 앱 개발자의 설명이다. 원문의 조건은
**“나중에 따로 맞추기 전까지는 참고만”**이며, 아래 흐름을 기존 확정 지침과 구분해 보존한다.

- 일반 개발: `develop` 기준 `feature/DL-...` → `release` → QA → `release` → `main`(CodePush) → `develop` 최신화.
- 핫픽스: `main` 기준 `hotfix/DL-...` → `main`(CodePush) → `release`·`develop` 최신화.

일반 feature의 시작 기준인 develop은 기존 지침과 일치한다. 다만 feature의 통합 대상
`release`와 배포 후 `main → develop` 최신화 경로는 아래 2026-10-08 확정 지침과 차이가 있다.
핫픽스 흐름도 별도 합의 전까지 참고 자료이며, 이 전달만으로 기존 정책을 덮어쓰거나 기존 PR을 변경하지 않는다.

당시에는 두 앱의 작업·전달 계획에서 이 흐름을 함께 읽고 PR 대상과 최신화 경로를 확인하도록 정리했다.
현재 일반 feature 기준은 위 10/29 결정으로 해결됐으며, 과거 차이 때문에 같은 질문을 반복하지 않는다.
원문의 QA만으로 별도 QA 브랜치명이나 생성 규칙을 확정하지 않는다. `main`(CodePush) 표기는 전달된 흐름이며,
main 병합으로 OTA가 자동 실행·활성화된다는 증거가 아니다. 병합·태그·CodePush 업로드·활성화·실제 적용은 각각 확인한다.
이 기록은 제품 수정, PR 변경·병합, 배포, release/develop 최신화를 자동 승인하지 않는다.

## 현재 적용 정책 — 2026-10-29 갱신

### 앱 release·PR

- **일반 신규 앱 feature는 최신 `origin/main`에서 시작하고 해당 release를 PR 대상으로 한다.**
  10/8 당시 develop 기준/대상 정책은 10/29 사용자 결정으로 대체했다. 별도 기준·release QA는 구분한다.
- release는 QA·배포 단계의 기준이다. 같은 바이너리와 호환되는 CodePush는 기존 유효
  `release/vX.Y.Z`를 유지할 수 있으며 매 업무마다 새 release를 만들지 않는다.
- 이미 완료한 release 전달은 유지한다. 승인된 전달에서 **`release → main`**으로 통합한다.
  develop 동기화는 추가하지 않는다. 기존 feature PR 재작성·retarget·merge·배포를 자동 실행하지 않는다.
- PR 대상과 feature 시작 커밋은 구분한다. `main`·release의 트리, 선행 변경, 작업 의존성을 확인한다.
  웹의 `origin/master` 규칙이나 과거 모노레포 경로·앱 구성을 현재 앱에 자동 적용하지 않는다.
- 실제 운영 버전과 최근 PR을 확인한다. 과거 `release/office/*`·`release/lab/*`나 태그를 현재 목표로 오인하지 않는다.
- PR 생성·재오픈 후 자동화가 끝나면 **실제 base와 전체 diff를 재확인**한다.
  관련 없는 분리·기능 커밋이 섞이면 선행 통합을 별도로 판단한다. `MERGEABLE/CLEAN`은 범위 검증이 아니다.
- 새 바이너리가 필요한 변경 또는 확정된 출시 계획이 있으면 앱 개발자·실제 배포 계획에 맞춰 버전과 release 신설을 판단한다.
  이 지침은 release 생성·삭제, PR 변경·merge, 태그 생성·배포를 자동 승인하지 않는다.

### 제품별 Jira 카드

- 승인된 신규 업무 접수에서 웹·치과 앱·기공소 앱의 영향을 각각 확인한다.
  영향 있는 제품의 기존 카드를 재사용하고, 묶여 있지만 해당 카드가 없으면 제품별 카드를 만든다.
- 항상 3장을 만들지는 않는다. 대상 아님은 근거를 기록하고, 미확정은 확인 전까지 미확정으로 남긴다.
  기존 담당자 카드와 실제 Jira 계층을 확인해 중복·임의 재배정·불가능한 하위 구조를 피한다.
- 공통 상위 요구·API 계약을 연결하되 요구사항, 제품 PR, 검증, QA, release 통합, 배포 상태는 각 카드에서 관리한다.
  다른 제품의 완료를 해당 제품의 완료 근거로 사용하지 않는다.
- 사용자 담당 하위 카드에 구체적인 제목·필요한 본문·짧은 진행 댓글을 정리한다.
  상위 댓글은 명시 요청할 때만 작성한다. 카드 분리가 세션·폴더·worktree 분리를 강제하지 않는다.
- 이번 지침 저장은 기존 Jira 전체 재분류 요청이 아니다. 신규·재개 업무에 적용하며 기존 대량 정리는 별도 범위다.
  공통 세부 규칙은 [Jira Work Updates](../AI_WORKFLOW.md#jira-work-updates)를 따른다.

## 앱 업무의 기본 순서

아래 사용자 최종 QA 인계 전·머지 전 화면 실검증은 필수다. 참고용 배포 흐름의 release 통합 후 QA는
추가 통합/배포 검증이며, 영향 화면·제품 역할/권한별 실검증을 머지 뒤로 미루는 근거가 아니다.

1. 개인 컨텍스트 동기화 → 제품별 Jira/요구·디자인/API 범위 → 정확한 앱 저장소·작성 세션 확인.
2. live Git의 branch·HEAD·upstream·dirty·worktree·원격 release·PR·전체 diff를 확인하고 작업 기준을 정한다.
3. 네이티브 영향과 실제 설치 바이너리 호환성을 확인해 CodePush 또는 스토어 경로를 판단한다.
4. 해당 제품의 가까운 코드·생성 API·팀 문서·환경별 설정을 대조한다. 미확정 BE 계약이나 UI를 임의로 추가하지 않는다.
5. 구현·코드 검증 후 **에이전트가 최종 코드를 시뮬레이터/에뮬레이터에서 실행하여 영향 화면 전체와 해당 권한별 동작을 검증**한다.
   작업 시작 시 영향 화면·진입 경로·권한·기대 동작을 정리하고 최종 diff로 보완한다.
   이 검증을 완료한 뒤에만 같은 목록·결과·실기기 고유 확인 항목을 사용자에게 전달해 최종 QA를 안내한다.
   중간 코드/일부 화면만 확인한 상태로 넘기거나 사람의 QA로 에이전트 검증을 대체하지 않는다.
   검증 후 코드가 바뀌면 최종 코드로 해당 영향 범위를 다시 확인한다. 미검증 시 최종 QA 인계·머지 준비 완료로 보고하지 않는다.
   필수 범위·증거·시뮬레이터/실기기 기준은 [앱 화면 실검증 지침](../DEVELOPMENT_STYLE.md#app-screen-runtime-verification-before-merge)을 따른다.
6. 승인 범위 안에서 commit/push/PR을 처리하고 실제 PR 대상·리뷰·diff를 다시 확인한다.
7. merge·태그·업로드·활성화·설치·스토어 제출·심사·출시·서버 호환성을 각각 확인하고 개인 체크포인트를 저장한다.

## 기공소앱 iOS 개발 TestFlight 서명

2026-12-14 [DL-17718 배포 기록](dentlink-lab-order-detail-dl-17717.md)에서 확인한 절차다. [앱 배포 공통 지침](../SESSION_WORKFLOW.md#dentlink-app-release-and-delivery-policy)을 따른다. 치과앱·스테이징·상용에 아래 대상 값을 복사하지 않는다.

1. 승인된 릴리즈와 로컬 HEAD, 루트 `package.json`의 스크립트, Fastfile의 scheme·번들 ID·Match 유형, TestFlight 기존 빌드를 먼저 확인한다. 당시 명령은 `yarn fastlane-ios:dev`였다. 이미 업로드된 빌드를 중복 등록하지 않는다.
2. 이 Mac에서는 사용자가 승인한 로그인 키체인 항목을 Fastlane Match가 자동으로 읽도록 둔다. 2026-12-14 같은 인증서 저장소에서 키체인 자동 조회와 인증서 복호화를 확인했다. 같은 Mac·사용자·저장소와 유효한 접근 조건이면 암호를 다시 요청하지 않는다. 우선 적용되는 `MATCH_PASSWORD`의 값은 출력하지 않는다. 저장소 주소·암호 변경, 키체인 잠금·권한 문제, 인증서 설치 오류는 원인을 구분한다. 새 입력이 꼭 필요하면 동의를 받은 Mac 가림 입력창을 사용하고 새 저장·교체는 별도 승인 후 진행한다. 암호를 채팅·파일·명령 인자·로그·메모리에 남기지 않는다.
3. Match가 성공했어도 Release 아카이브가 자동 서명으로 개발용 프로필을 요구할 수 있다. Fastfile의 내보내기용 프로필과 아카이브 서명을 각각 확인한다. 자동 서명이 정상이라면 그대로 진행한다.
4. 같은 불일치가 확인되면 서명 설정 변경에 대한 명시적 승인을 확인한다. 기존 Apple Distribution 인증서·개인 키와 유효한 Match App Store 프로필의 팀·번들 ID·권한이 모두 맞을 때만 다음 설정을 사용한다. 임시 파일을 저장소 밖에 만들고 해당 실행의 `XCODE_XCCONFIG_FILE`로만 전달한다.

```xcconfig
DL_TEST_STYLE_DentlinkLabDevelopment = Manual
DL_TEST_ID_DentlinkLabDevelopment = Apple Distribution
DL_TEST_PROFILE_DentlinkLabDevelopment = match AppStore com.innovaid.dentlink.lab.development
CODE_SIGN_STYLE[sdk=iphoneos*] = $(DL_TEST_STYLE_$(TARGET_NAME:c99extidentifier):default=$(inherited))
CODE_SIGN_IDENTITY[sdk=iphoneos*] = $(DL_TEST_ID_$(TARGET_NAME:c99extidentifier):default=$(inherited))
PROVISIONING_PROFILE_SPECIFIER[sdk=iphoneos*] = $(DL_TEST_PROFILE_$(TARGET_NAME:c99extidentifier):default=$(inherited))
```

5. 빌드 설정 조회로 Release·실기기용 앱 타깃만 지정되고 Pods 등은 기존 설정을 상속하는지 확인한다. 같은 Yarn 스크립트로 한 건만 실행한다. 프로젝트·Fastfile·인증서·프로필을 수정하거나 재발급하지 않는다. 성공·실패 모두 임시 설정을 제거하고 Git 상태를 확인한다.
6. IPA 식별자·버전·내장 JS와 App Store Connect 빌드 상태를 확인한다. 업로드 접수, 내부 그룹 배정 및 `IN_BETA_TESTING`, 실제 단말 설치는 구분해서 보고한다. 그룹 설정은 임의로 변경하지 않는다.

## CodePush와 스토어·버전 개념

| 항목 | 판단·확인 |
| --- | --- |
| CodePush 후보 | JS/TS·스타일·지원 asset. 설치 바이너리에 필요한 네이티브 기능이 이미 있는지 확인 |
| 새 바이너리 | 네이티브 코드·SDK/Pods/Gradle·권한·플랫폼 설정·아이콘/시작 화면 또는 새 네이티브 의존성 |
| 앱 버전 | 현재 분리된 저장소의 루트 package 버전, Android versionName, iOS MARKETING_VERSION 일치 |
| 플랫폼 빌드 | Android versionCode와 iOS Build Number는 별도. Office/Lab 버전도 독립 |
| Git 태그 | 소스 시점. 현재 분리된 저장소는 `vX.Y.Z`, 후속 `vX.Y.Z.N` 형태이나 실제 workflow를 재확인 |
| CodePush 라벨 | Revopush의 앱·플랫폼·deployment별 실제 라벨. Git 태그 접미사와 숫자가 같다고 가정하지 않음 |
| 실행 증거 | 제품·repo/HEAD·OS·환경·기기·바이너리 버전/빌드·설치 방식·실제 적용 라벨 |

- CodePush를 요청할 때 대상 환경이 빠져 있으면 업로드 전에 개발·스테이징·상용 중 어디인지 먼저 묻는다. 여러 환경을 지정하면 요청한 순서로 진행한다.
- `targetBinaryVersion`은 checkout의 앱 package 버전을 사용한다. 다른 설치 버전까지 자동 지원하지 않는다.
- 새 빌드에 목표 JS가 포함돼 있고 추가 변경이 없다면 같은 코드를 다시 CodePush하지 않는다. 설치 버전과 호환되는 기존 활성 배포가 있는지도 확인한다. 기공소앱 프로필은 실행 중인 CodePush 메타데이터를 읽을 때만 라벨 숫자를 붙인다(`v1.1.1` → v86 적용 시 `v1.1.1.86`). 조회 실패 때도 숫자가 생략되므로 화면만으로 적용 여부를 단정하지 않는다.
- Development/Staging 업로드, Production disabled 업로드, 활성화·rollout·기기 적용을 별도 상태로 확인한다.
  현재 tag workflow는 Git 태그·GitHub Release만 만들며 OTA 업로드나 스토어 출시를 수행하지 않는다.
- Debug/Metro는 CodePush 경로를 검증하지 않는다. OTA는 맞는 바이너리의 Release 실행·설치/재실행 증거가 필요하다.
- iOS DEV/STG는 TestFlight, Android DEV/STG는 Firebase App Distribution 경로를 사용한다.
  Production Fastlane의 iOS App Store Connect 업로드와 Android Play production draft는 심사 제출·출시와 다르다.
- 테스터 초대·접근·정확한 빌드 설치·기능 QA도 별도다. 초대 안내 문서 열람은 실제 권한·설치 완료 증거가 아니다.
- CodePush mandatory와 서버 metadata의 스토어 강제 업데이트 `isForceUpdate`는 다른 기능이다.
  강제 스토어 업데이트는 대상 스토어에서 실제 설치 가능한 버전과 BE 호환성을 먼저 확인한다.

### 기공소앱 개발·스테이징 CodePush 순차 실행

[앱 배포 공통 지침](../SESSION_WORKFLOW.md#dentlink-app-release-and-delivery-policy) 및 [12/15 배포 기록](dentlink-lab-order-detail-dl-17717.md) 기준이다. 사용자 지정 환경과 순서를 매번 적용한다.

1. 병합된 PR의 릴리즈와 원격 HEAD, 검증본과의 차이, 직전 배포 이후 함께 나가는 변경, 설치 바이너리 호환성을 확인한다. 대상 릴리즈에서 루트 `package.json`의 환경·플랫폼별 스크립트를 확인한다.
2. 두 OS가 모두 대상이고 스크립트가 순차 실행 및 알림 생략을 지원할 때 사용한다. 1.1.1 기준은 스테이징 `yarn codepush-force:staging --mute`, 개발 `yarn codepush-force:dev --mute`다. 각 명령이 iOS 완료 후 Android를 처리한다. 변경사항 입력에 포함된 작업과 릴리즈의 짧은 커밋 해시를 남긴다. Slack 읽기 전용을 지킨다.
3. 다음 환경으로 넘어가기 전 각 앱·환경의 실제 배포 이력에서 버전, 라벨, 설명, 활성 여부, 필수 여부와 배포 비율을 확인한다. 플랫폼별 라벨은 서로 다를 수 있다. 일부만 성공했거나 명령 종료가 불명확하면 먼저 이력을 대조하고, 필요한 경우 미성공 플랫폼에만 같은 버전의 개별 Yarn 스크립트를 사용한다. 성공한 배포는 반복하지 않는다.

### Revopush 구버전 정리

- 사용자가 “레보푸시 정리해줘”라고 요청할 때 [revopush-cleanup](../skills/revopush-cleanup/SKILL.md)을 한 번 실행한다. 기본은 치과·기공소 양 OS의 개발·스테이징이다. 앱·OS·환경을 지정하면 그 범위로 좁힌다. 상용은 별도 명시 요청이 있어야 다룬다.
- 기본 정리에서 삭제 대상이 있을 때만 첫 삭제 직전에 전체를 묶어 한 번 승인받는다. 승인한 범위만 삭제·검증하고 이후 추가·변경된 대상은 보류한다.
- 최신본과 필요한 기반 버전을 보존하고 [팀 가이드](https://app.notion.com/p/23ace072e82f80a88079fd00af3f1548)의 Owner 웹 화면에서 삭제 가능한 구버전만 정리한다. 보존 개수는 의존 관계에 따라 달라진다. [기공소앱 정리 이력](dentlink-lab-app.md)
- 웹 로그인 만료 시 CLI에서 대상 앱의 Owner를 검증하고 같은 Google 세션으로 재로그인을 시도한다. 추가 본인 확인만 사용자에게 맡긴다. 스킬의 `--resume`으로 최초 계획과 다시 대조해 이번에 승인받은 잔여분만 처리한다. CLI 전체 삭제는 금지한다.

### 웹과 앱의 Git 태그 역할 — 2026-11-09 확인

현재 Dentlink 운영 구성을 기준으로 구분한다. 웹은 사용자가 설명한 상용 배포 방식,
Office/Lab 앱은 이번에 확인한 tag workflow와 별도 CodePush 실행을 근거로 한다.
모든 프로젝트에서 태그 역할이 같다고 일반화하지 않는다.

| 제품 | 태그의 역할 | 실제 배포와의 관계 |
| --- | --- | --- |
| 웹·관리자 | 상용 배포할 릴리즈 코드의 Git revision을 지정하고 배포 workflow를 실행하는 기준 | 올바른 대상 커밋과 서비스별 태그·workflow 조건이 실제 배포에 연결됨 |
| 치과앱·기공소앱 | 특정 소스와 버전을 연결하고 GitHub Release에 배포 이력을 표시·추적 | 현재 태그 workflow는 Git 태그와 GitHub Release만 생성. CodePush 업로드·활성화와 스토어 배포는 별도 실행 |

- 앱 태그 하나가 누락돼도 이미 업로드·활성화된 CodePush나 앱 실행에 직접 영향은 없다.
  누락 태그 복구는 이력 관리이며, 그 자체를 급한 필수 배포 조치나 재배포 사유로 다루지 않는다.
- 이번 Office PR345·Lab PR41은 기본 태그 누락 상황에서도 기존 후속 번호를 올바르게
  계산하는 **이력 자동화 보완**이다. 앱 기능·배포 성공 여부를 수정하는 작업은 아니다.
- 앱 Git 태그의 숫자 suffix와 Revopush의 플랫폼·환경별 실제 라벨은 서로 독립이다.
  같은 숫자를 사용해 관리하더라도 태그 존재만으로 실제 OTA 배포·기기 적용을 증명하지 않는다.
- 사용자는 이 구분을 이해하고 앱 개발자에게 작업 내용을 공유했다고 알렸다.
  향후 배포 자동화가 변경되면 당시 실제 workflow를 기준으로 역할을 다시 판단한다.

## 온보딩에서 유지할 모바일 판단 기준

- 첫 설치·Cold Start·foreground/background·복귀·OS 종료/재실행·업데이트 전후를 기능 영향에 맞게 검증한다.
  Metro 연결·첫 화면·로그인·실제 기능 QA·실기기·양 플랫폼 확인 범위를 서로 대체하지 않는다.
- 푸시는 FCM 수신/토큰, Notifee 표시/클릭/채널, 각 서비스의 제어 메시지와 앱 이동을 구분한다.
  permission·로그인·CodePush·navigation 준비·중복 메시지·그룹 전환을 관련 시나리오에서 확인한다.
- 딥링크는 OS 등록·Airbridge 전달/fallback·JS 경로/그룹 전환·앱 준비 이후 이동을 나눠 확인한다.
  설치 후 Deferred 복원과 설치 앱 내부의 준비 대기는 별개다. Scheme 성공은 Universal/App Link 성공을 뜻하지 않는다.
- WebView 브릿지는 웹 발신·앱 수신·화면별 응답을 함께 확인한다. 오래된 예시 이벤트 목록을 전체 계약으로 보지 않는다.
  앱/환경별 실제 스킴과 route·필수 인자를 확인하며 `openurl` 전달 성공과 목표 화면 진입을 구분한다.
- OS 알림 권한과 서버 사용자 알림 설정은 별개다. 토큰 갱신 콜백뿐 아니라 store 변경을 감지하는 등록 경로까지 추적한다.
  Firebase/APNs 설정 존재나 Console 발송 성공으로 표시·클릭·조회·배지까지 성공했다고 보고하지 않는다.
- Lab 승인 문구 변경은 앱의 ko/en locale 리소스 반영·검증까지 포함한다. **2026-11-11부터 번역 Sheet는 동기화하지 않고 그대로 둔다**(정본: [Lab 번역 절](../SESSION_WORKFLOW.md#dentlink-lab-translation-work)). 기존 Sheet 관련 스크립트·코드는 지우지 않는다. 실행·빌드 시 자동 i18n 생성이 직접 넣은 키를 덮어쓰지 않는지 확인한다. Office 영문 UI는 별개다.
- 카메라·사진·파일·알림 등 권한과 Safe Area·키보드·뒤로가기·작은 화면을 관련 변경에서 확인한다.
  문서의 QA 항목이나 스마트 배너 제안을 새 UI 요구사항으로 자동 채택하지 않는다.
- Reactotron은 개발 연결·네트워크 관찰 도구다. SDK·패치 파일·설정 존재는 실제 연결·설치 적용을 증명하지 않는다.
- 채널톡은 현재 Office 범위이며 Lab 기능으로 자동 확대하지 않는다. 제품별 통계/로그는 실제 설정·기존 이벤트 계약을 따른다.
- 오류 보고에는 재현 시점·진입 경로·앱/OS/환경·바이너리·적용 라벨·설치/업데이트 경로를 기록한다.
  인증 정보·환자 데이터·env/키 첨부의 실제값은 개인 문서에 복사하지 않는다.

## 승인된 release 전달 정리 이력 — 2026-10-08

- 당시 명시 승인된 release 전달 작업은 요청한 변경만 최종 release에 반영하도록 정리했다.
  분리 이력이 섞인 작업을 release 기준의 새 feature로 옮긴 이력이며, 일반 신규 feature의
  develop 기준을 대체하지 않는다. broad foundation PR을 기본 선행 조건으로 삼지 않는다.
- Office #318은 당시 release 대비 배지3파일뿐이어서 그대로 유지했다. 당시 APPROVED/CLEAN이었다.
- Lab 기능은 #6 `feature/lab/DL-16652-release / e3bf335` → 기존release/v1.0.4(20파일),
  번역 운영 문서는 독립 #5 `feature/lab-i18n-workflow-release / 2fb6e8b` → 같은release(3문서)다.
  기존 #2/#3와 불필요한 기반 #4는 CLOSED/미병합이며 source branch는 보존했다.
  당시 올바른base·전체diff·검사완료·MERGEABLE/CLEAN·미해결0을 확인했다. 이후 사용자 병합과
  Lab Staging 배포는 [Lab 최신 체크포인트](dentlink-lab-app.md)를 따른다.
- 세부 검증·QA 경계는 [DL-16652](dentlink-patient-list-design.md)와 [번역 전달](dentlink-lab-app-i18n.md)을 따른다.
  아래 live 표와 diff확대 기록은 이번 정리 이전의 정책 조사 이력이다.

## 이전 live 확인과 문서 차이 — 2026-10-08 정책 조사

| 제품 | 최신 정식 원격 release | 확인된 최근 PR |
| --- | --- | --- |
| Office | `release/v2.2.4` / `14557194c12f8836362d3663b27ab3b621c0478a` | #314·#316 병합, #317·#318 open; 모두 해당 release 대상 |
| Lab | `release/v1.0.4` / `cb585775ca21e27949e67758a5933139cfc567d8` | #2·#3 open; 모두 해당 release 대상 |

다음은 발견된 상태이며, 이번 지침 작업에서 제품 코드·PR·release를 수정하지 않았다.

- 양 앱 `auto-pr-title.yml`은 Jira feature PR 생성·재오픈 시 base를 develop으로 변경한다.
  이는 후속 정정된 일반 feature의 develop 기본값과 일치한다. 최초 조사 당시 release 기본 해석과의
  충돌 기록을 현재 정책으로 재사용하지 않는다. PR 실제 base read-back은 유지하며 자동화는 변경하지 않았다.
- Lab release는 **분리 이전 monorepo 트리**이며 현재 main/develop에는 분리·기존 수정 등 6개 추가 커밋이 있다.
  #3은 현재 981파일·7커밋(+2740/-39781), #2는 991파일·10커밋(+3419/-39975)이다.
  앱별 최신 release라는 이유로 이 선행 통합 차이를 무시하지 않는다. 자세한 #3 상태는 [번역 전달](dentlink-lab-app-i18n.md)이다.
- 양 앱 원격에는 현재 버전의 후속 태그만 있고 기본 `v2.2.4`/`v1.0.4` 태그가 없다.
  현 workflow는 기본 태그가 없으면 먼저 그것을 만든다. 다음 태그를 `.82`/`.12`로 단정하지 않는다.
- 배포 라벨 workflow는 실제 Development 명령과 환경 전달 제한이 있고 Store job은 주석이다.
  PR 라벨을 붙였다는 사실을 Production/Store 배포 성공으로 보고하지 않는다.
- Office native 자동 패치 범위와 루트 Notifee/Airbridge 패치 위치가 다르다.
  깨끗한 설치 시 실제 적용 여부는 미검증이다. 관련 SDK/빌드 작업에서 재확인하며 이번에 수정하지 않았다.
- 현재 native 강제 업데이트의 점 제거식 버전 비교에는 버전 순서를 왜곡할 여지가 있다.
  실제 metadata·스토어·실기기 강제 업데이트는 이번에 검증하지 않았다.
- 최신 DeepLink 문서와 기존 경로가 공존하고 현재 코드가 양쪽을 지원할 수 있다.
  문서 하나만 보고 경로를 통일·삭제하지 않는다. 원격 Airbridge/OS 연결 설정·실기기 복원은 별도 검증이다.

## 자료 열람 기록

- 원본: [APP 온보딩](https://app.notion.com/p/3cece072e82f80aaae7cf98e9dd19aa9), 편집 2026-09-15.
  fetch는 `truncated=true`, alias 21개 원본을 표시하지 않았다. 사용자가 2026-10-08 실제 링크 21개를 제공해 대조했다.
- 아래 21개 목록은 사용자 원본 링크 기준이며 모두 반환 본문을 읽었다. 확인 가능한 관련 하위 문서도 분석하고,
  문서별 미해석 블록·역사 정보는 완독/현재 적용과 구분한다. 비밀 첨부·키/계정 이미지는 열지 않았다.
- Notion `verification=unverified`는 모두 동일하며 편집일이 현행성을 보장하지 않는다.
  `truncated`/`unknown` 미제공도 `false/0`이라는 의미가 아니다.

| 번호 | 사용자 제공 문서 | 마지막 편집 UTC 날짜 | 본문 반환 한계 |
| --- | --- | --- | --- |
| 1 | [APP 프로젝트 시작](https://app.notion.com/p/3c6ce072e82f80e58f0fdf8c8d3b9db6) | 2026-08-24 | 제한 메타 미제공·분리 전 구조 |
| 2 | [APP 배포 프로세스](https://app.notion.com/p/269ce072e82f80039e1de9c798213eef) | 2025-09-10 | 제한 메타 미제공·이후 명령/적용 시점과 대조 |
| 3 | [Revopush(CodePush) 정리](https://app.notion.com/p/23ace072e82f80a88079fd00af3f1548) | 2026-09-01 | truncated=true·외부 객체 1개 미해석 |
| 4 | [DeepLink 관리](https://app.notion.com/p/24cce072e82f80c1b289d9d83dc5c497) | 2026-06-19 | 제한 메타 미제공·아래 16개 버전 조회 |
| 5 | [Fastlane](https://app.notion.com/p/2a8ce072e82f805fb462e21ee048d8d7) | 2026-09-01 | truncated=true·Match 외부 객체 1개 미해석 |
| 6 | [RN↔WebView 브릿지](https://app.notion.com/p/2a1ce072e82f80428e2ded605bd19545) | 2025-11-04 | 제한 메타 미제공·부분 이벤트 예시 |
| 7 | [Airbridge 서비스](https://app.notion.com/p/3cece072e82f80fca091c251c5b2df50) | 2026-09-01 | 제한 메타 미제공 |
| 8 | [딥링크·디퍼트·유니버셜 링크](https://app.notion.com/p/3cece072e82f80ff9950d263410a6199) | 2026-09-01 | 제한 메타 미제공 |
| 9 | [Notifee](https://app.notion.com/p/3cece072e82f8080a2f6f96a0134129e) | 2026-09-01 | 제한 메타 미제공·패치 설명은 현행 대조 |
| 10 | [Firebase Console Messaging(FCM)](https://app.notion.com/p/3cece072e82f80628d39f9ee25a53381) | 2026-09-01 | 제한 메타 미제공·공식 명칭은 Cloud Messaging |
| 11 | [앱 다국어 기능](https://app.notion.com/p/3cece072e82f80cfa59ee5b7e91f6dc9) | 2026-09-01 | 제한 메타 미제공·Lab 전용 |
| 12 | [앱 채널톡 기능](https://app.notion.com/p/3cece072e82f80d2903acf0a6051a2f3) | 2026-09-01 | 제한 메타 미제공·Office 전용 |
| 13 | [Reactotron 세팅](https://app.notion.com/p/3b2ce072e82f80f9a5a9ee60923437ae) | 2026-09-04 | 제한 메타 미제공 |
| 14 | [딥링크 테스트 방법](https://app.notion.com/p/3cece072e82f80b08d69d52892296591) | 2026-09-03 | 제한 메타 미제공·myapp 스킴은 예시 |
| 15 | [In-App 업데이트 기능](https://app.notion.com/p/3d0ce072e82f8012b472d788b6a41a5b) | 2026-09-03 | 제한 메타 미제공·native 강제 업데이트 |
| 16 | [앱 버전 정책](https://app.notion.com/p/3d0ce072e82f80c59166cf38a1714f58) | 2026-09-03 | 제한 메타 미제공·버전/경로/태그 예시는 과거 |
| 17 | [기능 릴리즈 처리 순서](https://app.notion.com/p/3d0ce072e82f80f89b48e38184e9ab11) | 2026-09-03 | 제한 메타 미제공·현재 자동화와 단계별 대조 |
| 18 | [APP 모노레포 브랜치 전략(deprecated)](https://app.notion.com/p/39fce072e82f80f99f47e7161c1adf1f) | 2026-10-06 | 제한 메타 미제공·현행 정책으로 사용하지 않음 |
| 19 | [Testflight(iOS) 사용자 초대](https://app.notion.com/p/3d1ce072e82f8088b278ffa239403f12) | 2026-09-04 | 제한 메타 미제공·실제 초대/설치 미검증 |
| 20 | [App Tester(Android) 사용자 초대](https://app.notion.com/p/3d1ce072e82f809ba335d3a193276ffa) | 2026-09-04 | 제한 메타 미제공·실제 권한/설치 미검증 |
| 21 | [현재 로컬 코드 기준 앱 버전 찾기](https://app.notion.com/p/3d1ce072e82f8082b6c0d2cb47f1438d) | 2026-09-04 | 제한 메타 미제공·설정값과 실제 배포는 별개 |

추가로 확인한 연결·보조 자료:

- DeepLink 관리 DB는 `has_more=false`로 **16개 버전 문서 전체**를 조회했다.
  최신 [Office 2.2.4 / Lab 1.0.4](https://app.notion.com/p/3e3ce072e82f8040a09bf55e4b16b05c)는 2026-09-28 편집이다.
  버전별 기록은 역사이며 DB의 배포 완료 표시가 오늘의 설치·배포 증거는 아니다.
  v1.8.0.11의 Figma unknown_mention은 해석하지 못했다.
- [CI 파이프라인](https://app.notion.com/p/2afce072e82f808da5a7e29b9974905d)은 2026-09-15 편집이며
  feature→release 정책 참고와 배포 제안·예시가 섞여 있다. 실제 자동 동작은 live workflow로 확인하되,
  작업 정책은 최신 사용자 지침을 우선한다.
- [APP 기공소 분리 설계(deprecated)](https://app.notion.com/p/391ce072e82f80c18322e5237a2a47c7)는
  모노레포 당시 경계 설계이며 현재 두 저장소 구조를 대체하지 않는다.
- [FE APP 파트 온보딩](https://app.notion.com/p/21bce072e82f809eb2d0ef88b707cac7)은 2025-08-04 편집,
  truncated=true·외부 객체 4개 미해석이다. 오래된 실행/설치 절차를 현재 규칙으로 복사하지 않았다.
  직접 연결된 [개발 Convention](https://app.notion.com/p/24f2db18356d4991bf71bc8698264fae)과
  [Commit](https://app.notion.com/p/05bca3cf3f3c4ab2a27e9e6af02706ef)·
  [배포](https://app.notion.com/p/27c78698ab1a4a02a26bf3646133cd43)·
  [PR](https://app.notion.com/p/b828070add00404487e44e27e9feebb3)·
  [Coding](https://app.notion.com/p/17a50663044749678f00e572d0ef4d68)의 실제 하위 4개를 읽었다.
  웹 규칙과 과거/신규 공존 규칙을 앱에 일괄 적용하지 않는다. 즐겨찾기 4개는 관련 범위가 확인되지 않았다.
- [과거 Dentlink 앱 배포](https://app.notion.com/p/385511f94f2e42f5a8d4a7b1b3ed23da)와
  [Web-to-App 스마트 배너](https://app.notion.com/p/37ace072e82f8076ad78edcfba577e0b)도 대조했다.
  수동 env 교체나 신규 배너 UI를 이번 기본 작업으로 채택하지 않았다.
- 직접 참조된 [Revopush 시작 가이드](https://docs.revopush.org/intro/getting-started)·
  [SDK](https://github.com/revopush/react-native-code-push)·
  [이전 Microsoft SDK](https://github.com/microsoft/react-native-code-push)·
  [Airbridge Web SDK](https://help.airbridge.io/en/developers/web-sdk)의 관련 내용을 대조했다.
  지원표 차이는 SDK 자동 업그레이드 승인이 아니다.

실제 소스 근거:

- [Office PR 목록](https://github.com/Innvoaid/dentlink-app/pulls)·
  [Lab PR 목록](https://github.com/Innvoaid/dentlink-lab-app/pulls), 제품별 main/develop/release tree·PR base/diff.
- [Office README](https://github.com/Innvoaid/dentlink-app/blob/main/README.md)·
  [Lab README](https://github.com/Innvoaid/dentlink-lab-app/blob/main/README.md), package scripts·버전 검증·Fastlane·
  auto-pr-title/pr-label-deploy/tag-production-codepush workflow·관련 src 통신/알림/버전 코드를 읽기 전용으로 확인했다.
- 실제 Production 활성화/rollout/기기 적용, 스토어 심사/출시, Firebase/APNs/Airbridge 콘솔,
  현재 테스트 계정 접근·초대는 확인하지 않았다. 별도 승인·실제 증거가 필요한 운영 단계다.
