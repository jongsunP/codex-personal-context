# 치과 알림 설정 멤버 병원명 · DL-18036

## 2026-12-18 마무리 · 리뷰 대기

- 웹 [#5114](https://github.com/Innvoaid/dentlink-client/pull/5114) `8ddc71267` → `release/v1.97.0`, 앱 [#395](https://github.com/Innvoaid/dentlink-app/pull/395) `299d9ef1` → `release/v2.2.7`. 실제 원격 PR은 각각 1커밋·화면/테스트 2파일, OPEN·일반 PR·MERGEABLE. 로컬과 원격 HEAD 일치, clean. 웹 push 시 로컬 coverage 기준 파일 부재는 master와 동일한 shared를 확인하고 저장소 명령으로 생성한 뒤 모든 훅으로 재검사해 해결했다. 공용 커버리지 변화 없음. 전체 린트에는 기존 경고가 있다.
- [웹 45885](https://innovaid.atlassian.net/browse/DL-18044?focusedCommentId=45885)와 [앱 45884](https://innovaid.atlassian.net/browse/DL-18045?focusedCommentId=45884)에 일반 이력만 남기고 Jira 저장 본문·담당·Ready for Deploy를 확인했다. 상위의 진행 중 전환은 Automation for Jira 이력이며 직접 변경하지 않았다.
- 구현 난이도 낮음. 후속 승인 전까지 여기서 중지한다. 머지·환경 브랜치 변경·배포·CodePush·Slack 발송 없음. 실제 QA 시 멤버 단독과 OWNER가 섞인 계정으로 소속 변경 후 알림 설정의 Office 탭과 기존 설정값 유지를 확인한다.

## 2026-12-18 인수 및 조사

- 작업 폴더 세션 `01a2888c-e8df-7953-8225-02af693f6a57`. [상위](https://innovaid.atlassian.net/browse/DL-18036) 첨부 32248의 Office 탭에서 멤버일 때 첫 설정 카드 위 병원명만 불필요하다. 본인 통합 하위를 [웹 DL-18044](https://innovaid.atlassian.net/browse/DL-18044)로 사용하고 중복 확인 후 [앱 DL-18045](https://innovaid.atlassian.net/browse/DL-18045)를 분리했다. 인수 시 두 하위를 진행 중으로 전환했다. 병합·환경 브랜치 변경·배포·CodePush·Slack 발송 제외.
- 웹 `~/Repository/worktrees/dentlink-client-dl-18044` feat/DL-18044, master d77c0b80d → release/v1.97.0. 앱 `~/Repository/worktrees/dentlink-app-dl-18044` feat/DL-18045, main a29d84bc → release/v2.2.7. 양쪽 Git 루트와 등록 경로 및 로컬 env 독립 상속 확인.
- Clinic PC·모바일은 동일 팝업, 앱은 네이티브 NotificationCenterScreen이다. 선택지 한 개인 MEMBER에서 설정 범위 선택은 이미 숨지만 병원명이 따로 남는다. 설정 화면의 활성 소속 기준으로만 수정하고 DLDS 및 앱 Typography·탭·범위 선택·토글·저장과 다른 병원 목록을 보존한다. 기공소 웹·앱은 해당 병원명 행이 없다.

## 2026-12-18 구현 및 검증

- 수정 전 웹과 앱 회귀 테스트에서 각각 멤버 병원명이 남는 현상을 재현했다. 웹 `clinic/src/components/Notifications/NotificationCenter.tsx`, 앱 `src/features/notifications/screens/NotificationCenterScreen.tsx`가 활성 직원 권한 확인 후 MEMBER가 아닌 경우만 설정에 병원명을 전달한다. 기존 서버 선택지 기준, 앱의 병원 ID 일치 검사, 다른 소속 목록, 계정 탭, 토글과 저장 로직을 유지했다. 각 저장소에 기존 화면 테스트에 회귀 사례를 추가했다.
- 웹 Jest 13건·Vitest 58건, 변경 파일 ESLint, Clinic·Lab·Admin 타입 검사 통과. 초기 이미지 타입 누락은 Next 환경 선언을 생성한 뒤 해소됐다. 대화 내 브라우저 열기는 대기 상태로 제어 연결 불가. 전용 Next 3440에서 실제 Clinic 알림센터와 모의 소속·알림 API를 사용해 headless Chromium 1250·390px × 멤버 단독·혼합 중 멤버·혼합 중 소유자 6건 통과. 멤버 이름·범위 숨김, 탭 전환, 토글 저장 시 기존 범위와 계정 설정 유지, 소유자 병원명 및 범위 변경 저장 확인. 검증용 임시 경로와 서버 정리. E2E 가드 NO_IMPACT, 기존 병원명 검증은 헤더·전환 모달·주문 카드 등 별도 경로에 한정. 실서비스 E2E 미실행.
- 앱 Jest 100건 및 변경 파일 ESLint 통과. 모의 소속과 React Test Renderer로 NotificationSettings·NotificationSettingSection의 MEMBER·EDITOR·PAYMENT_MANAGER·OWNER와 탭 전환 4건 별도 확인. 기존 Typography와 Layout 등 하위 요소는 대역을 사용했다. 표시값만 바뀌어 OS 권한·내비게이션·네이티브 연동 변경 없음. 앱 전체 타입 오류 20건은 같은 환경에서 main 원본과 전체 진단 메시지가 동일했다. 실제 DEV 및 iOS·Android 기기 확인은 별도다.
