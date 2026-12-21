# 2026-12-21 Dentlink 배포 QA

## 접수 및 인계

작업 폴더의 전담 대화 `01a296a0-4537-7902-8d77-2556c17f4b2f`에서 오늘 배포분의 QA를 기능별로 나누지 않고 관리한다. 메인과 같은 Mac·모델·추론·실행 권한을 첫 턴에서 확인했다. 메인은 최초 등록과 인계까지 담당한다.

| 서비스 | 원격 기준 | 새 로컬 브랜치 | Repository/worktrees/ 아래 Git 루트 |
|---|---|---|---|
| 웹·관리자 | release/v1.97.0 @ 60fa529d3e | feat/v1.97.0-qa-7 | dentlink-client-v1.97.0-qa |
| 치과앱 | release/v2.2.7 @ d085483c53 | feat/v2.2.7-qa | dentlink-app-v2.2.7-qa |
| 기공소앱 | release/v1.1.1 @ 1b5a8763c3 | feat/v1.1.1-qa-6 | dentlink-lab-app-v1.1.1-qa |

- 기본 경로는 `~/Repository`다. 각 작업 폴더 자체가 Git 루트이며 원격 릴리즈와 HEAD 일치, clean, 로컬 환경 파일 상속과 ignore(웹 6개·앱 각 1개)를 확인했다. 의존성 설치·실행 검증 전이다. 기존 QA 브랜치와 PR을 재사용하지 않았다.
- 첫 단계는 사용자가 오늘 직접 생성한 Jira QA 카드를 현재 Atlassian 연결로 확인하고 근거·범위·착수 가능 여부·난이도·미확정 사항을 이 전담 대화에서 보고하는 것이다. 카드 번호는 지정되지 않았다. 구현 지시 전에는 조사만 한다.
- 메인은 제품 원격·PR·Jira·배포를 변경하지 않았다. 실제 상용 반영과 QA 완료는 별도 확인 대상이다. [직전 FE 기록](dentlink-fe.md) 참고.

## 12/21 · [DL-18048](https://innovaid.atlassian.net/browse/DL-18048) 기공소 웹 주문 상세 튜토리얼

- 12/21 KST 생성자 또는 보고자가 본인인 DL 이슈는 한 건이다. DL-17321 하위로 생성자·보고자·담당자 모두 본인, 해야 할 일, 수정 버전 없음. 제목 외 본문·댓글·첨부에 세부 조건 없음. 세 제품의 전용 Git 루트·등록·브랜치·HEAD·원격 릴리즈와 clean 상태를 대조했다. 현재 웹에서 DLOS Tutorial을 사용하는 곳은 기공소 주문 상세뿐이다. 보류한 앱 키보드 이슈와 별개다.
- 웹 `60fa529d3e` 기준 첫 방문은 안내 모달과 말풍선 모두 X·Esc 종료를 막고 재방문부터 허용한다. [DL-17920](https://innovaid.atlassian.net/browse/DL-17920)은 첫 방문 닫기 버튼 숨김 요청이다. `OrderDetailTutorial.tsx`의 방문 조건과 DLOS `Tutorial.tsx`의 cancel·잠금 코드를 분리해 Node에서 네 조건을 모의 확인했다. 첫 방문에 [취소할 수 없는 닫기 요청](https://html.spec.whatwg.org/multipage/interaction.html#close-watcher-request-close)이 오면 네이티브 dialog만 닫히고 React의 안내 상태와 body 잠금 1개가 남는다. 재방문은 두 경우 모두 해제된다. 기존 테스트는 취소 가능한 cancel만 전달한다. 제보 환경의 실제 키 입력과 화면은 미검증이다.
- 사용자 확인. 직접 만든 카드만 의도를 사용자에게 다시 묻고 그 외는 담당 세션이 확인한다. 클릭, 상하좌우 방향키, Enter, Esc는 입력 방법만 다르며 이전·다음·단계 이탈 후 동작은 같아야 한다. 현행 첫 모달의 Enter는 다음을 보장하지 않고 말풍선의 상하는 긴 대상 스크롤용이다. 좌우 단계 단축키는 없다.
- [개별 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1377-25492)과 [DL-17920](https://innovaid.atlassian.net/browse/DL-17920) 대조. 첫 모달은 다음만, 첫 말풍선 6개 모두 X 없이 이전·다음(끝은 완료), 재방문 예시는 모달·말풍선 모두 X가 있다. 공용 설명의 상시 X보다 이 조건이 우선한다. [첫 말풍선의 이전](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2043610301)은 모달로 돌아간다. 배경 클릭·Esc로 종료하라는 디자인 명시는 찾지 못했다. 현행은 배경 클릭을 항상 무시하고 재방문에만 Esc를 X와 같은 종료로 처리한다. X는 이번만 종료하며 다시 보지 않기만 즉시 종료 후 다음 안내도 숨긴다.

### DL-18048 구현 및 검증 · 12/21

- 사용자 승인으로 기공소 웹 `feat/v1.97.0-qa-7@60fa529d3e`에 로컬 수정했다. 화면 모양과 관계없이 방문과 현재 단계로 액션을 정한다. ←·↑ 이전, →·↓·Enter 다음 또는 마지막 완료. Tab으로 고른 버튼은 Enter로 실행한다. 첫 단계는 이전 없음, 첫 방문은 중도 종료 차단, 재방문부터 X·Esc 종료. 배경 클릭은 유지, 다시 보지 않기만 다음 노출까지 숨긴다. 실제로 닫혔다면 원인과 무관하게 안내를 종료한다.
- 수정 전 Chromium에서 모의 주문의 4/7단계에 다른 조작 없이 Esc 연속 입력 시 취소할 수 없는 cancel 이후 창만 닫혔다. 안내 활성과 body 잠금 1개가 남았다. 브라우저 dialog를 강제로 닫는 경우도 양 엔진에서 휠로 이동하지 못했다. 제보가 정확히 이 순서였는지는 모른다. 재방문 Esc 1회는 정상 종료였다.
- Lab OrderDetailTutorial·FeedbackTutorialPopup과 DLOS Tutorial·useTutorialLayout·index 및 양쪽 테스트 7개 파일이다. 첫 단계의 다음 포커스, 배경 클릭 후 입력 유지, 공통 키 처리, 브라우저 close에 따른 상태·잠금 해제를 반영했다. 긴 카드는 휠·터치·Page Up/Down을 남긴다. 기본 smooth 상단 복귀 중 첫 휠 무시도 양쪽에서 확인했다. 기존 DLOS createTutorialScroll을 재사용해 직접 스크롤 시 자동 이동을 멈추고 동작 줄이기·피드백 알림의 기존 이동 방식은 유지했다.
- 실제 소스와 모의 대상의 격리 브라우저 테스트. Chromium·WebKit에서 첫 방문 Esc 연타 차단, 이전·다음·완료·건너뛴 담당자·배경·X·Esc·다시 보지 않기·강제 close·긴 내용·상단 이동 중 첫 휠·모의 피드백 위치 이동을 확인했다. WebKit은 이전 버튼에 직접 포커스 후 Enter, Chromium은 Shift+Tab으로 이전을 선택했다. Firefox는 로컬 실행 권한 오류로 미검증. 실제 DEV 계정·배포본 미확인.
- Lab Jest 19건과 DLOS Vitest 64건 통과. DLOS 타입 정상. Lab 기본 tsc는 새 폴더의 next-env.d.ts 부재로 기존 PNG 타입이 누락돼 설치된 next/image-types/global.d.ts를 검사에만 추가해 5,189파일 진단 0건. ESLint 오류 0·기존 경고 4, Prettier·git diff --check 통과. 제품 커밋·푸시·PR·배포·Jira 변경은 하지 않았다. 다음은 사용자 지시 후 이 웹 작업본에서 계속한다.

### DL-18048 키보드 공통화 · 12/21

- 사용자가 단계·방문별 액션과 입력 방식의 분리 방향을 확인하고, 동작을 유지한 공통화를 요청했다. 웹 `feat/v1.97.0-qa-7@60fa529d3e`의 위 수정에 이어 DLOS `tutorialKeyboard.utils.ts`에 키와 액션 연결, 반복·조합 입력 처리, 첫 모달의 배경 클릭·포커스와 Esc 처리를 모았다. `Tutorial keyboardNavigation`과 `getTutorialModalProps`는 같은 매핑을 쓴다. 다른 화면에서는 단계와 허용할 함수만 지정한다. 옵션을 끈 기존 사용처의 위아래 스크롤은 유지한다. DLOS README 사용 예시 추가.
- 최종 Lab Jest 19건, DLOS Vitest 66건, DLOS와 기공소 웹 일반 타입 검사 통과. 이번에는 next-env.d.ts가 존재해 별도 타입 보완 없이 통과했다. ESLint 기존 경고 4건 외 오류 없음, Prettier·diff 검사 통과. 모의 주문·실제 컴포넌트로 Chromium과 WebKit 각각 11개 시나리오 통과. Firefox·실제 DEV·상용 검증은 별도다.
- 제품 변경은 새 유틸리티 1개 포함 로컬 9파일이다. 향후 커밋할 때 추적 전인 `shared/dlos/src/utils/tutorialKeyboard.utils.ts`도 포함한다. 제품 커밋·푸시·PR·배포·Jira 변경 없음.

### DL-18048 웹 PR 및 Jira 정리 · 12/21

- 사용자 승인으로 `feat/v1.97.0-qa-7`에 `6f2a604c9`를 커밋·푸시하고 [PR #5117](https://github.com/Innvoaid/dentlink-client/pull/5117)을 열었다. `release/v1.97.0@60fa529d3` 대상, 리뷰 가능한 상태, 1커밋·9파일 및 원격과 로컬 일치, 작업본 clean 확인. 앱 변경 없음.
- 이 워크트리에서 Husky와 누락된 치과·어드민 Next 타입을 로컬로 준비했다. 커버리지 기준 파일도 없어 릴리스와 트리가 같은 shared/configs·hooks의 측정값으로 생성했다. 훅 재실행 시 웹 3개 타입, 린트(경고만), 어드민 DLOS 검사, 공통 커버리지 통과. E2E 가드는 주문 안내를 클릭하는 배송·상태·피드백 흐름에 영향 없음. DEV·STG E2E 미실행.
- [DL-18048](https://innovaid.atlassian.net/browse/DL-18048) 본인 담당 하위 카드만 제목·요구사항·구현 댓글 45899를 정리하고 Ready for Deploy를 확인했다. 병합·배포 전이며 별도 지시를 기다린다. 병합 후 이 브랜치를 재사용하지 않는다.

### DL-18048 PR #5117 CodeRabbit · 12/21

- `6f2a604c9` 리뷰의 Major 1건은 첫 진입·이전 복귀 중 창 정리로 안내가 종료될 수 있다는 지적이다. 실제 컴포넌트와 모의 주문, Chromium·WebKit에서 스크롤 600px부터 첫 방문과 재방문을 확인했다. 두 창의 정리 이벤트는 DOM에서 분리된 뒤 도착했고 Strict Mode 재개 시에는 열린 상태였다. 잘못된 종료가 재현되지 않아 제품 동작은 유지했다. 브라우저가 실제로 닫은 안내는 첫 방문도 잠금을 풀어야 한다.
- 테스트 2파일만 `4a2b753e6`으로 푸시했다. 지연된 close 뒤 종료 0회·완료 1회, 실제 FeedbackTutorialPopup의 다음 버튼 Enter 1회, scrollY를 반영한 상단 복귀·직접 스크롤 중단을 검증했다. Lab 20·DLOS 66건과 웹 3개·DLOS 타입, 훅 통과. 린트 경고만 있고 E2E 영향 없음. PR 본문 갱신 및 [답변](https://github.com/Innvoaid/dentlink-client/pull/5117#discussion_r4997302636)·해결 확인. 미해결 스레드 0개, 새 커밋은 마지막 확인 시 봇 검토 중이며 사람 승인 전이다. 병합·배포·추가 Jira 변경 없이 대기한다.

### STG 치과 주문 E2E 3건 · 12/21

- 사용자 병합 및 GitHub 확인. #5117은 `release/v1.97.0@85a127334`에 병합됐다. 사용자 승인으로 같은 웹 QA 워크트리에서 이 커밋 기준 새 로컬 `feat/v1.97.0-qa-8`을 만들었다. 이전 -7은 재사용하지 않는다.
- [Slack 알림](https://innovaidhq.slack.com/archives/C09613TBE5A/p1797818416380159)과 [STG 실행 50708617894](https://github.com/Innvoaid/dentlink-client/actions/runs/50708617894) 확인. #5117 이전 `b2dd00f4d`였고 등록 109, 통과 89, 실패 3, 후속 미실행 6, 허용 제외 11(배송 4010 등), flaky 0이다. 세 번씩 같은 지점에서 실패했다. 주문 FE 회귀 근거 없음.
- [DL-17928](https://innovaid.atlassian.net/browse/DL-17928) 이후 ISV는 치과 웹에서 Product에 앱 안내만 표시한다. 배너 HTTP 200과 화면까지 확인했다. 기존 주문·Step4 검사 둘 다 선택 상품을 기다리다 실패했다. 틀니의 동일한 STG 2929 상품 옵션 응답은 [12/14](https://github.com/Innvoaid/dentlink-client/actions/runs/49272235059)에는 DENTURE_SHADE_GUIDE가 있었지만 12/21에는 없다. 1-6 teeth 선택·가격·다음 버튼은 정상이다. [상품 구성 변경](https://innovaid.atlassian.net/browse/DL-17681)은 확인했지만 색상 제거 주체는 미확인.
- E2E 6파일 변경. instasmile.spec에서 앱 안내 이미지 로드와 선택 상품·Next 미노출, Product 유지 확인. step4-ui-state.spec에서 웹 신규 주문으로 도달하지 않는 ISV 검사 제거, 일반 스캐너 검사는 유지. 기존 ISV 설정 파일 삭제. denture.ts는 DEV 재료·A2와 STG 1-6 teeth를 분리했다. README 및 scripts/e2e-lifecycle.test.js 갱신. 기존 ISV 7개 대신 2개로 DEV·STG 수집 109→104. 새 skip·재시도·판정 변경 없음.
- E2E 타입, 포맷, diff, pnpm e2e:check 252건 통과. 모의 STG 틀니 저장 200 진행·400 오류 유지 확인. 승인받은 실제 DEV 연동 3파일 실행은 첫 로그 필터 오류로 서버 준비 때 중단 후 공식 명령으로 새로 실행했다. `e2e-runs/qa-20261221-order-dev-02/summary.md`와 plan/report/verdict 대조. 13건 중 틀니 4·ISV 3·기본 스캐너 3 통과, 미설정 계정 3 기존 허용 제외, 실패·미실행·flaky 0. 별도 QA 위젯 /api/qa-users 500과 DEV 빈 이름 매핑 경고 관찰. 제품 변경·커밋·푸시·PR·Jira 수정·STG 실행 없음. 다음은 사용자 지시 후 반영하고 STG 전체 결과를 따로 확인한다.

### 12/21 사용자 STG UI 실행 및 허용 제외 개선 조사

- 15:08에 끝난 UI 선택 실행(세션 `2026-12-21T06-01-43-738Z-88e8fd9c`)의 run.json·report.json을 대조했다. 104건 중 93건 통과(ISV 3, 틀니 4 포함), 허용 제외 11건, 실패·flaky·추가 미실행 0건. 공식 STG 전체 검증 판정은 별도다.
- 추천 가입은 기존 `?recommender`와 $250 문구가 현재 경로와 다르다. STG 테스트 계정의 사용자 조회 응답에서 추천 코드 존재·활성 상태를 확인했다. 실제 `/referral/{code}` 진입 후 가입 첫 화면의 초대와 250 크레딧을 확인하는 방안을 제안한다. BP는 현재 일반 가입도 통과하는 검사다. 가입 1단계 진입과 파트너 키 유지까지 검증할 수 있고 실제 BP 귀속 검증에는 유효한 키가 필요하다.
- 배송 첫 주문 7000013623의 옵션 저장은 HTTP 400, 4010이다. Night Guards 2402 옵션 4쌍이 허용 조건과 일치한다. 어드민 상품 가격 변동 내역과 적용 가격표에서 CASE인 Durasoft (Hybrid) 4705·ondo° Standard 7005부터 확인하고 가격이 유효하면 BE 조회 조건을 대조한다. 원인 미확정. 정상화 시 6건 자동 실행 대상이다.
- 스캐너 3건은 미설정 전용 계정·인증·팀 분리와 명시적 제외 해제가 필요하다. 기존 계정 수정·모킹은 피한다. 이번 확인은 저장된 결과와 코드로만 진행했으며 추가 실행·코드·설정 변경은 없다.

### 12/21 STG 우선 E2E 조건부 제외 개선과 실서버 검증

- 사용자는 허용 제외 11건의 개선과 STG 전체·DEV 관련 실서버 검증을 승인했다. 실제 FE 결함은 실행자·재실행과 관계없이 실패해야 한다. 임의 입력·모킹·실패 후 다른 상품 재시도로 성공을 만들지 않는다. `dentlink-client-v1.97.0-qa`의 `feat/v1.97.0-qa-8`에서 E2E·판정기·관련 가이드만 로컬 수정했다. 사용자 UI는 신호 전송 전에 종료돼 선택 결과와 별개로 수정 중 종료 상태가 source_changed로 기록됐다.
- 기본 테스트 계정의 실제 추천 경로·초대 문구·250 크레딧, 실재하는 활성 BP 키의 가입 1단계 URL·세션 유지 검증. 최종 가입·BP 귀속은 범위 밖이다. 기존 추천 그룹 코드 의존성과 불필요한 CI 주입을 제거했다. 기본 스캐너 미설정 3건은 실행별 전용 온보딩 치과에서 결제수단 없이 가능한 Sample case Crown으로 검증하고 정리한다. 설정 3건은 기본 치과의 일반 Crown으로 서버 플랫폼과 표시명을 대조한다.
- 배송은 STG Night Guards 2402의 실제 판매가가 있는 Astron Clear(5630)와 Normal(6890), ondo° Standard(7005), 체크박스(7013) 조합으로 고정했다. 기존 Durasoft 조합도 4010이었고 다른 재료의 가격 유무만으로 원인을 단정하지 않았다. 첫 주문 첫 시도의 정확한 조합과 주문 ID, 응답 400/4010, 치과 2158·기공소 2178을 대조한다. 어드민과 동일하게 optionValueId로 USD 기본가·치과별 판매가 모두 미등록임을 확인한 경우만 배송 6건 제외한다. 등록된 0원은 유효하다. 상품 ID 조회만으로 옵션 두 개 모두 미등록으로 본 초기 결과를 폐기했고 최종 실행은 7005만 미등록이었다. 가격 복구 시 다음 실행에서 배송까지 진행한다.
- Slack에 전달하는 판정은 정상 API 응답의 추천 비활성·활성 BP 없음·위 배송 조건 등 허용한 설정 사유만 경고한다. 미검증 항목이 있으면 staging_full_verified는 false다. 실패·미실행·flaky·확인 불가 응답은 실패로 남긴다. 타입·포맷·git diff --check와 pnpm e2e:check 257건 통과.
- DEV 초기 실패로 빈 치과의 결제수단 제한, 검색창과 신규 입력란의 동일 레이블, DEV 전용 필수 Case Preference와 마지막 입력값의 늦은 폼 반영을 확인했다. 제출 전 주문 요약과 입력 4개 일치를 확인한다. `e2e-runs/qa-1221-dev-3` 가입 6·배송 6 통과, 미설정 진행 1건 실패·후속 2건 미실행. 수정 후 `qa-1221-dev-scanner` 스캐너 6건 통과. DEV 별도 QA 위젯 /api/qa-users 500 로그가 남았다.
- 이전 STG 전체 `qa-1221-stg-full`에서 피드백 7번의 실제 이상 1건, 후속 3건 미실행. 15:41:16 KST 주문 7000013636 PUT에 RATING·KEYWORD·COMMENT·FILE 전송, 200 응답. 직후 동시 GET /office/orders/feedbacks/own에서 size=10은 RATING만, size=1은 RATING과 FILE만 반환했다. 화면 목록은 size=10 응답과 일치해 Tell Us Why가 Edit로 바뀌지 않았다. 이전 사용자 실행 7000013625에서는 양쪽 모두 네 항목이었다. 상세 저장 성공 후 FE가 목록을 다시 읽는 경로와 서버 응답의 일시적 불일치가 확인됐다. 서버 내부 원인은 미확인이다. 재조회·대기·skip으로 가리지 않았다.
- 최종 STG 전체 `qa-1221-stg-final`도 104건 중 94 통과, 1 실패, 후속 3 미실행, 배송 6 허용 제외, flaky 0. 등록 범위·소스·배포 버전 변동 없음. 15:47:21 주문 7000013645의 PUT 200 직후 목록 두 응답 모두 RATING만 있어 Edit 전환에 실패했다. 6분 전 실패했던 7000013636은 이때 같은 목록에 상세 항목까지 내려왔다. 저장 직후 API 응답 불일치는 재현됐으나 서버 내부 원인과 최종 조회 시점은 별도 확인이 필요하다. 같은 배포의 Clinic BUILD_ID는 VtGWKDAp0gJoF4uxI2meR이다.
- 마지막으로 실패와 설정 제외가 동시에 있을 때 Slack 전달용 문구에 둘 다 남도록 변경하고 해당 실측 report·plan·verdict를 재판정해 집계와 실패 유지 확인. 실제 메시지 발송·어드민 변경·제품 소스 수정·공유 저장소 커밋/푸시/PR·Jira 변경 없음. 다음은 STG 7005 판매가 등록과 피드백 직후 서버 응답 및 FE 표시 처리 검토다.
