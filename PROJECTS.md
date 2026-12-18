# Projects

Common Codex guidance lives in the repository root. Each project has a personal
configuration, current checkpoint, and history under `projects/`; see
`projects/README.md` for the required structure and lifecycle.

This index records project identity, scope, and canonical links. Read the
linked file's current checkpoint for status, evidence, and the next step.
Keep changing SHAs, PR states, local inventories, and delivery details there
instead of maintaining another copy here.

## Repository Folder

The user's personal repositories are generally located under:

```text
/Users/parkjongsun/Repository
```

Check this folder first when finding or continuing local projects.

## Projects

### Dentlink 관리자 VOC 등록 · DL-17765 및 수정 · DL-17896

- [DL-17999 로딩·안내 후속 #5098](https://github.com/Innvoaid/dentlink-client/pull/5098) · 12월 17일 `release/v1.97.0@754ed5bbd` 병합. 최종 리뷰 수정 포함, 미해결 0건, Jira 완료. 사용자가 개발·스테이징 배포 완료를 확인했다.
- [관리자 VOC 후속 QA PR #5092](https://github.com/Innvoaid/dentlink-client/pull/5092) · 12월 17일 `release/v1.97.0@ceac2d2be` 병합, 사용자 배포 완료 확인. DL-17952·17998·17999 QA 전환 뒤 DL-17999만 추가 수정. 예약 종료.
- [PR #5085](https://github.com/Innvoaid/dentlink-client/pull/5085)는 12월 16일 릴리즈 병합·사용자 배포 후 DL-17953·17954 완료. DL-17952 후속은 #5092에서 처리했다.
- [DL-17896](https://innovaid.atlassian.net/browse/DL-17896) · 본인 VOC 수정과 작성 경로 표시 [PR #5057](https://github.com/Innvoaid/dentlink-client/pull/5057)은 `release/v1.97.0`에 병합됐다. `e460fd9f3` 반영 확인. 사용자가 배포 완료를 알렸다.

- DL-17765 관리자 VOC 등록 [PR #5052](https://github.com/Innvoaid/dentlink-client/pull/5052)도 같은 릴리즈에 반영됐다. [작업 체크포인트](projects/dentlink-notion-api-research.md)

### Dentlink 기공소 전용 주문 상세 · DL-17717·DL-17718

- 2026-12-18 [신규 QA 3건](projects/dentlink-lab-order-detail-dl-17717.md) · [웹 #5107](https://github.com/Innvoaid/dentlink-client/pull/5107)·[앱 #83](https://github.com/Innvoaid/dentlink-lab-app/pull/83) 병합. 앱 STG·DEV 활성, 웹 [stage #5108](https://github.com/Innvoaid/dentlink-client/pull/5108)·[develop #5109](https://github.com/Innvoaid/dentlink-client/pull/5109) 배포 시작. Jira 3건 READY FOR QA.
- 2026-12-17 [웹·앱 FE 마감](projects/dentlink-lab-order-detail-dl-17717.md) · [웹 #5104](https://github.com/Innvoaid/dentlink-client/pull/5104) 5차 병합·사용자 배포. 앱은 4차 유지. QA 대기 9건, 추가 FE 조치 없음. 최종 배치 DL-17935, DL-17988 재발 시 별건 분리.
- 2026-12-17 [4차 QA](projects/dentlink-lab-order-detail-dl-17717.md) · [웹 #5101](https://github.com/Innvoaid/dentlink-client/pull/5101)·[앱 #81](https://github.com/Innvoaid/dentlink-lab-app/pull/81) DL-17935 웹·앱 피드백 배치와 DL-18014 앱 리메이크 순서 반영. 양쪽 병합. 기공소앱 1.1.1 `ed4ccbc` 스테이징 iOS v95·Android v94 → 개발 iOS v62·Android v61 활성화. 웹 배포 사용자 담당.
- 2026-12-17 [3차 QA](projects/dentlink-lab-order-detail-dl-17717.md) · [웹 #5099](https://github.com/Innvoaid/dentlink-client/pull/5099)·[앱 #80](https://github.com/Innvoaid/dentlink-lab-app/pull/80) 병합. DL-18008·18012 및 웹 DL-18013. 기공소앱 1.1.1 `4c9cb3c` 스테이징 iOS v94·Android v93 → 개발 iOS v61·Android v60 활성화. 웹 배포는 사용자 담당.
- 2026-12-17 [기공소앱 2차 QA #74](https://github.com/Innvoaid/dentlink-lab-app/pull/74) 사용자 병합, `release/v1.1.1@1b27a0f` 스테이징 iOS v93·Android v92 → 개발 iOS v60·Android v59 CodePush 필수 100% 활성화.
- 2026-12-17 [주문 상세 2차 QA](projects/dentlink-lab-order-detail-dl-17717.md) · [웹 #5089](https://github.com/Innvoaid/dentlink-client/pull/5089) `68a1d4e04` 병합·사용자 배포 확인. 웹·앱 DL-17978·17988·17989·17993·17994 READY FOR QA 전환, DL-17955·17961·17962·17968 완료 유지. 정기 점검 종료, 추가 QA 요청 대기.
- 2026-12-16 기공소 웹 주문 상세 · [QA #5084](https://github.com/Innvoaid/dentlink-client/pull/5084)·[튜토리얼 #5082](https://github.com/Innvoaid/dentlink-client/pull/5082) 병합, 사용자 배포 완료. [링크톡 스티키 별도 보관](projects/dentlink-lab-order-detail-dl-17717.md#링크톡-스티키-보관과-재개).
- 2026-12-16 기공소앱 주문 상세 · [QA #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) 병합. 1.1.1 스테이징 iOS v90·Android v89, 개발 iOS v59·Android v58 활성화. [웹·앱 QA 27건 전환 이력](projects/dentlink-lab-order-detail-dl-17717.md).
- 2026-12-15 [기공소앱 리메이크 배정 문구 PR #71](https://github.com/Innvoaid/dentlink-lab-app/pull/71) · `release/v1.1.1@df2cdf3` 병합. 스테이징 iOS v88·Android v87, 개발 iOS v58·Android v57 CodePush 100% 활성화. [검증 범위](projects/dentlink-lab-order-detail-dl-17717.md). 사용자 반영 확인, 정식 QA 대기.
- 2026-12-15 [기공소앱 주문 상세 시안 보완 PR #70](https://github.com/Innvoaid/dentlink-lab-app/pull/70) · `release/v1.1.1@fa2ee49` 병합. 스테이징 iOS v87·Android v86, 개발 iOS v57·Android v56 CodePush 100% 활성화. [실기기 QA 대기](projects/dentlink-lab-order-detail-dl-17717.md).
- 2026-12-14 [기공소앱 주문 상세 · PR #67](https://github.com/Innvoaid/dentlink-lab-app/pull/67) · `release/v1.1.1@64c110811` 병합. Android 개발·스테이징 1.1.1 (12) Firebase 배포. iOS 스테이징 1.1.1 v86 활성화. 개발 iOS TestFlight 1.1.1 (1). 사용자가 두 OS의 개발·스테이징 실기기 실행 확인. DL-17718 기능 QA 대기. DL-17871 Ready for Deploy. [Amplitude 예외와 QA 범위](projects/dentlink-lab-order-detail-dl-17717.md) · [담당 채팅](projects/dentlink-fe.md)
- 2026-12-14 [스테이징 주문 E2E 후속 PR #5063](https://github.com/Innvoaid/dentlink-client/pull/5063) · `feat/DL-17877@3c1825e63` → `release/v1.97.0`. 실패 6건 대응 후 스쿼시 병합. [PR #5064](https://github.com/Innvoaid/dentlink-client/pull/5064) 일반 병합, `stage@da4973e50` 치과·기공소·관리자 배포 시작 확인. [STG E2E](https://github.com/Innvoaid/dentlink-client/actions/runs/49288722735) 98 통과, 1 실패(배송 준비 주문 옵션 가격 4010), 5건 미실행, 5건 허용 제외.
- 2026-12-14 [기공소 웹 주문 상세 배포 오류 수정 PR #5060](https://github.com/Innvoaid/dentlink-client/pull/5060) · `feat/DL-17717@7f8ac83eb` → `release/v1.97.0@3477ea46a` 병합 확인. 치과·기공소웹 DEV·STG 네 건 모두 이미지 빌드와 배포 성공 확인. [QA 이슈 대기](projects/dentlink-lab-order-detail-dl-17717.md)
- 기공소 웹 DL-17717 · 2026-12-11. `feat/DL-17717` [4f3036e0d](https://github.com/Innvoaid/dentlink-client/commit/4f3036e0d288b5608052803f4eb23629285e7d49) 푸시·원격 일치. 튜토리얼 단계 이동과 첫 모달의 교체 이미지 표시를 사용자가 직접 확인함. 말풍선 이동 폭·속도 조정과 전 단계 DLOS 딤 색상 통일 완료. 피드백 조회·연관 주문 스냅샷 API 대기. DL-17877 개발 완료, DL-17876·17871 진행 중(이전 기록). [웹 저장 지점](projects/dentlink-lab-order-detail-dl-17717.md)
- 기공소 웹과 앱의 주문 상세 개편 범위 및 검토 순서는 [전담 세션 체크포인트](projects/dentlink-lab-order-detail-dl-17717.md)에 기록한다.
- 웹·앱 어느 쪽이든 기공소 주문 상세를 만질 때는 체크포인트의 "웹·앱 공통 참조" 섹션(책임자·담당자, 앱 미지원 기능 숨김, 시안과 다른 결정, 피드백 조회·읽음)을 먼저 읽는다(2026-12-10).
- 기공소앱 12/9~11 초기 구현·시안 반영·기기 점검·Detox 및 분석 이벤트 이력은 [프로젝트 기록](projects/dentlink-lab-order-detail-dl-17717.md)에 보존했다. 현재 상태는 이 절 첫 항목을 참고한다.

### Dentlink 치과 웹 픽업 생성 확인 · DL-17727

- 신규 픽업의 납기·PVS 비용 안내와 일정 변경의 범위는 [조사 체크포인트](projects/dentlink-pickup-confirmation-dl-17727.md)를 따른다.

### Dentlink 기공소 회원가입 주소 검색 · DL-17594

- 국내 주소 검색 스크립트의 도메인과 기공소 웹·앱 적용 범위는 [조사 체크포인트](projects/dentlink-lab-signup-postcode-dl-17594.md)에 기록했다.

### Dentlink 관리자 Urgent 조회 조건 — DL-17713

- 관리자 주문 목록과 대시보드의 예상출고일 조건은 [조사 체크포인트](projects/dentlink-admin-urgent-dl-17713.md)를 따른다.

### Dentlink 치과 피드백 알림 설정 · DL-17674

- 치과 웹·앱의 사용자 단위 설정과 주간 발송의 BE 연동을 확인한다. [조사 체크포인트](projects/dentlink-feedback-notification-dl-17674.md)

### Dentlink 관리자 기공소 리메이크 통계 · DL-17588

- 관리자 웹 하단 주문 표와 CSV에 회차별 스캔 정보와 리메이크 사유를 표시한다. [작업 체크포인트](projects/dentlink-admin-remake-statistics-dl-17588.md)

### Dentlink 치과 웹 병원 전환 — DL-17683

- 스테이징 Office 관리에서 병원 선택 후 기존 병원이 보인다는 제보. [조사 체크포인트](projects/dentlink-office-switch-dl-17683.md)

### Dentlink 피드백 Amplitude 코드 조사

- 웹·모바일웹·양 앱의 주문 및 피드백 이벤트 조사와 DL-17635 후속은 마감했다. [조사 체크포인트](projects/dentlink-feedback-amplitude-audit.md)

### Dentlink 웹 E2E 실행·알림 정책 — DL-17636

- DEV/STG/PR 실행 조건, 배포와 테스트 결과 분리, Slack 알림 정책을 조사한다. 정책 제안과 구현 승인을 구분한다. [조사 체크포인트](projects/dentlink-e2e-workflow-dl-17636.md)

### Dentlink 기공소 배송 업데이트 패널 노출 — DL-17625

- 배송·픽업 페이지에서만 업데이트 패널을 표시하는 변경은 웹 1.95.0에 병합됐다. 추가 QA 요청 시 기록에서 재개한다. [작업 체크포인트](projects/dentlink-lab-shipment-panel-visibility.md)

### Dentlink 기공소 목록 라벨·스티커 출력 — DL-17549·DL-17565

- 개발·스테이징 반영과 현장 포스터 제작은 사용자가 확인했다. FE 작업 세션을 보관했으며 후속은 메인에서 재개한다. [최종 PR #4983](https://github.com/Innvoaid/dentlink-client/pull/4983)
- [작업 체크포인트](projects/dentlink-lab-batch-label-print.md)

### Dentlink Amplitude 이벤트 확인 — DL-17604

- Frankie 담당 이벤트 코드 조사와 치과 웹 주문 클릭 속성 후속을 마쳤다. PR #4945는 웹 v1.95.0에 병합됐고 DL-17604는 완료됐다.
- [조사 체크포인트](projects/dentlink-amplitude-event-audit-dl17604.md)

### Dentlink 주문 상태 표시 정합성 — DL-17303

- 주 상태 `status`와 제작 하위 상태 `detailStatus`의 우선순위 및 목록·상세 표시를 웹·Office·Lab에서 대조한다. 기존 지연 라벨 작업과 구분한다.
- 별도 기능 세션의 Web·Office·Lab 새 worktree에서 수정·로컬 검증 후 각 이번 릴리즈 대상 PR을 생성했다. PR·릴리즈 포함 여부·검증 한계와 다음 단계는 [전용 체크포인트](projects/dentlink-order-status-display.md)를 따른다.

### Dentlink 치과 완료·취소 주문 지연 라벨 — DL-17138

- 치과 웹·Office 앱에서 지연된 완료/취소 주문의 Delayed 라벨을 숨긴다. 기공소와 기존 날짜·정상/진행 중 표시는 유지한다.
- 기존 배정은 웹 상세와 앱 홈·주문목록의 제품별 세션이며 그대로 유지한다. 신규 작업의 기능·버그 단위 단일 세션 기본값과 구분한다. 앱 상세 WebView는 웹 변경을 소비한다.
- [웹 DL-17141 체크포인트](projects/dentlink-client-delayed-label.md) · [치과앱 DL-17248 체크포인트](projects/dentlink-app-delayed-label.md)
- 후속 기공소 작업은 라벨 숨김이 아니라 자체 날짜 계산을 서버 `isDelayed`로 통일하는 별도 범위다. [기공소앱 DL-17262 체크포인트](projects/dentlink-lab-delayed-api.md)를 따른다.
- 웹 release PR과 앱 release PR·Staging CodePush의 종합 상태는 [FE 조율 문서](projects/dentlink-fe.md)를 따른다.

### Dentlink 자체기공소 배송 출력 UX — DL-17101

- INTERNAL 기공소의 부착용 라벨·배송용 라벨·배송용 주문서 분리와 관련 화면을 관리한다.
- 다른 기공소와 기존 배송 비즈니스 규칙 보존, 로컬 QA 및 번역 시트 경계는 [전용 체크포인트](projects/dentlink-lab-shipping-print.md)를 따른다.

### Dentlink 웹 env Git 제외·환경변수 관리

- DL-16821의 환경변수 Git 제외·사람 수동 관리 전환과 후속 로컬 정리 기록이다.
- 실제 활성 env, 과거 백업, 제품 배포, 기능 QA, 팀원 로컬 준비를 구분한다.
  완료된 전환을 별도 키 보안 과제나 새 실행의 승인으로 확대하지 않는다.
- [개인 체크포인트](projects/dentlink-client-env-management.md) · [팀 운영 문서](https://app.notion.com/p/3fece072e82f81bf9edfe7a5b959a03c)

### 사무실 의자 구매·헤드레스트 개선 조사

- 회사 지원금30만원, 배송·필수옵션 포함 총예산40만원. 통짜 쿠션 좌판을 유지하면서 머리 하중에 헤드판이 뒤로 회전하지 않는 의자를 찾는다.
- 아르코 선택과 후보 조사 종료까지 기록했다. 구매 결정과 결제·수령·실사용은 구분하며,
  후속 사용 상태는 아래 정본을 따른다.
- 이번 메모리의 중심은 사용자 구매 판단 방식이다. [구매 판단 흐름](DECISION_FRAMEWORK.md#product-purchase-decisions)에 일반 원칙을 저장했다. 추가 조사 없이 대기하며 사용자가 의자 수령 후 전하는 사용 후기부터 재개한다. [사례·조사 이력](projects/office-chair-research.md)

### Action Sports Journal

- Repository: `https://github.com/jongsunP/action-sports-journal-app`
- Local path: `/Users/parkjongsun/Repository/action-sports-journal-app`
- Product: action sports life log platform
- Current design center: Session

Domain flow:

```text
ActivityGroup -> Session -> AnalysisResult -> ShareResult
```

Important principle:

AI is one product feature, not the whole product.

Current preference:

- MVP-centered development
- Validate real user flow before large infrastructure
- Do not prematurely add database, login, production backend, RAG, coupons,
  expenses, calendar, or unrelated product features

For detailed current state, read:

- Personal current checkpoint and history:
  `projects/action-sports-journal-app.md`
- Cross-project personal continuation context: `HANDOFF.md`
- Stable team-owned project documentation when relevant:
  project-local `README.md`, `AGENTS.md`, and architecture/product docs

### Dentlink Frontend Coordination

- [2026-11-16 로컬 브랜치·worktree 정리 결과](projects/dentlink-local-cleanup-20261116.md): 완료28브랜치·4worktree 삭제, 진행 세션 소유·현재 릴리즈 보존.

- Shared repositories: [Web/Admin](https://github.com/Innvoaid/dentlink-client),
  [Office app](https://github.com/Innvoaid/dentlink-app),
  [Lab app](https://github.com/Innvoaid/dentlink-lab-app).
- 기본 경로: `/Users/parkjongsun/Repository/dentlink-client`,
  `/Users/parkjongsun/Repository/dentlink-app`,
  `/Users/parkjongsun/Repository/dentlink-lab-app`.
- FE 메인세션은 전체 감독·조율, Git-backed 개인 컨텍스트 관리와 필요시
  프로젝트 폴더·세션 설정을 맡는다. 기능별 세션은 정확한 저장소·브랜치 경계
  안에서 작업하며 별도 통합 제품 저장소는 없다.
- 신규 작업의 세션·폴더·worktree 선택은
  [SESSION_WORKFLOW.md의 업무 접수 기준](SESSION_WORKFLOW.md#new-work-intake-and-session-routing)을 따른다.
- 기능별 보관/대기 상태와 다른 기기의 첫 대화에서 읽을 체크포인트:
  [projects/dentlink-fe.md](projects/dentlink-fe.md)의 **다른 기기에서 이어가기** 절.
  세션 배정·정리의 공통 결과는 이 조율 문서에, 상세 상태는 각 기능 정본에 둔다.
- 현재 Mac을 기본 실행 PC로 두고 휴대폰·다른 컴퓨터에서 원격 제어한다.
  실행 환경 자체를 다른 PC로 이전하는 경우와 구분하며 연결 PIN 확인도
  [Phone Remote Continuity](SESSION_WORKFLOW.md#phone-remote-continuity)를 따른다.

### Dentlink Billing Statement 명칭 변경 — DL-16796

- 개별/통합 문서 명칭 변경이며 Commercial Invoice와 발행·결제 구조는 유지한다.
- 완료한 전달·운영 포함·정리 이력이며, 별도 실계정 다운로드 QA와 구분한다.
  새 후속 요청 전 자동 재개하지 않는다. [개인 체크포인트](projects/dentlink-client-billing-statement.md)

### Dentlink 치과 주문목록 아이콘·텍스트 정렬 — DL-16655

- Web Clinic 주문 행 정렬 수정의 사용자 완료 확정 이력이다.
- 구현·검증·병합 확인·정리 상태와 Git 커밋 목록 차이 질의 및 개선 검토안(미적용)은
  [개인 체크포인트](projects/dentlink-client-order-list-alignment.md)에 보존한다.

### Dentlink 기공소 환자목록 디자인·API 대응 — DL-16652

- 웹 Lab·기공소 앱의 환자목록 디자인·API 대응이며 전역 Remake 배지만 Office 앱에도 적용했다.
- 이번 화면 전용 표로, 기존 공통 테이블이나 공식 디자인시스템을 바꾼 작업이 아니다.
- 완료·사용자 앱 확인·웹 운영 확인·잔여 브랜치 정리와 검증 한계는 아래 정본에 보존한다.
  옛 배포 진행 중 기록을 현재 대기 업무로 되돌리지 않는다.
- [projects/dentlink-patient-list-design.md](projects/dentlink-patient-list-design.md)

### Dentlink 타기공소 주문 조회 가드 — DL-16596 — 완료

- 타기공소 추가금·채팅 읽음 요청 차단과 디자인 조회·기존 승인 흐름 유지 작업이다.
- 사용자 완료 확인 이후 과거 배포/QA 대기 항목을 새 후속 업무로 만들지 않는다.
- 구현·리뷰·검증·Jira 이력은 [projects/dentlink-client-other-lab-guard.md](projects/dentlink-client-other-lab-guard.md)에 정리했다.

### Dentlink DLDS / Studio 갤러리 / AI 화면 제작

- 디자인시스템/패키지 통합과 DL-17046 Studio 갤러리 보완·main 반영은 완료했다.
  사용자는 2026-11-05 DL-16471 하네스 카드 아카이브를 알렸으며, 현재 필수 다음 작업 없이 대기한다.
  디자인시스템·Studio 관련 작업은 이후 명시적으로 요청한 추가 사항만 수행한다. 정본 최상단을 따른다.
- 제품 운영 사용, npm 공개/소비 확인, Studio 갤러리 QA, 하네스 완성을 구분한다.
  과거 계획이나 준비된 작업 공간만으로 하네스 작업·자동 조회를 재개하지 않는다.
- [현재 체크포인트와 상세 이력](projects/dentlink-fe-opportunities.md) · [2단계 초안](projects/dentlink-ai-dlds-draft.md) · [회의 자료](projects/dentlink-fe-meeting.md)

### Dentlink 피드백 요구사항 외 UI 정리 — 완료

- 승인된 피드백 UI 4곳 정리의 완료 이력이다. 미착수 조사로 되돌리지 않는다.
- [projects/dentlink-client-ui-requirements-audit.md](projects/dentlink-client-ui-requirements-audit.md)

### Dentlink Admin LBX — DL-16279 / DL-16387 · 완료

- release/v1.96.1에 LBX 배송·픽업과 Mother 번호 무한 스크롤을 반영했다. 개발·스테이징·상용 배포 완료는 사용자가 확인했다.
- 전용 로컬 작업 공간 정리 완료. 후속 건은 메인 채팅에서 [LBX 최종 기록](projects/dentlink-client-lbx.md)을 참고해 새로 시작한다.

### Dentlink Office App

- 치과·기공소 앱의 모바일웹 대비 기능 차이와 WebView/모바일 제한 구분은
  [모바일웹·앱 기능 비교 조사](projects/dentlink-mobile-web-app-parity.md)를 따른다(2026-10-19 정적 조사, 실기기 QA 별도).
- `dentlink-app`은 앱 저장소 분리 이후 Office 전용이다.
  실제 checkout, 기능 시작 기준과 작업 공간은 매번 live Git으로 확인한다.
  일반 feature는 최신 `origin/main`에서 시작해 release에 통합하고, release를 main으로 병합한다(10/29 변경). develop은 운용하지 않는다.
  [공통 앱 지침](projects/dentlink-app-onboarding.md)을 따른다.
- [projects/dentlink-app.md](projects/dentlink-app.md)

### Dentlink 치과 앱 주문 상세 403 조사 — 추가 확인 대기

- 웹뷰 일부 API의 status 0과 403 이동에 관한 제한된 조사이며 정확한 원인은 미확정이다.
- BE 앞단 로그 또는 사용자 재현 결과와 명시 재개 지시를 기다린다.
  조사·공유 완료를 원인 해결이나 코드 수정·운영 검증으로 확대하지 않는다.
- [개인 체크포인트](projects/dentlink-app-order-detail-403-investigation.md)

### Dentlink Office iOS LinkTalk SIGSEGV 조사

- 채팅 후 목록 전환 시 네이티브 크래시 조사다. 오전 디자인컨펌 Render Error와 구분한다.
- 확보 가능한 범위의 조사 마감과 원인 미확정을 함께 유지하며 새 요청 없이 재개하지 않는다.
- [개인 체크포인트](projects/dentlink-app-linktalk-sigsegv-investigation.md)

### Dentlink Lab App

- 기공소 네이티브 앱은 별도 저장소 `Innvoaid/dentlink-lab-app`을 사용한다.
  기본 경로는 `/Users/parkjongsun/Repository/dentlink-lab-app`이며 실제 checkout은 확인한다.
  일반 feature는 최신 `origin/main`에서 시작해 release에 통합하고, release를 main으로 병합한다(10/29 변경). develop은 운용하지 않으며 CodePush마다 새 release를 만들지 않는다.
  [공통 앱 지침](projects/dentlink-app-onboarding.md)에서 바이너리·태그·배포와 자료 현행성을 구분한다.
- [projects/dentlink-lab-app.md](projects/dentlink-lab-app.md)

### Dentlink 권한관리 — DL-16317

- 웹·Office·Lab 권한관리와 후속 QA 이력이다. 원 작업과 DL-17011의 최종 완료 기록을 구분한다.
- Git 포함, OTA 활성, 실제 기기 QA와 사용자 배포 확인의 근거를 혼동하지 않는다.
  과거 QA 대기·보존 브랜치 목록을 현재 미완료 업무나 현행 로컬 상태로 해석하지 않는다.
- [현재 체크포인트와 재개점](projects/dentlink-permission-management.md) · [Office](projects/dentlink-app.md) · [Lab](projects/dentlink-lab-app.md)

### Dentlink 모바일웹·앱 비교 / 우선순위 — DL-17012

- 모바일웹 대비 Office·Lab 앱 기능 차이, 담당별 1차 조사와 통합 2차 작업 목록을 관리한다.
- 원 조사와 Notion 정리는 완료했다. 2026-11-02 후속 회의·알림센터 인계를 기록하고 이 세션을 보관하지 않은 채 유지·대기한다. DL-17179 후보 조사는 완료 기록이고, 선정한 앱 조회 목록은 DL-17202와 [통합알림센터 정본](projects/dentlink-unified-notification-center.md)에서 관리한다. 이메일 작업은 별도 정본이며 중복 조사·구현을 시작하지 않는다.
- 최신 사용자 승인 범위·우선순위·Notion 변경을 정본에서 확인한다.
  조사·문서 정리와 제품 구현은 별개이며 과거 담당 범위를 최신 승인보다 우선하지 않는다.
- [개인 체크포인트](projects/dentlink-mobile-web-app-parity.md)

### Dentlink 통합알림센터 — 11/23 상용 반영·정리 완료

- 웹 v1.94.0·Office v2.2.5·Lab v1.0.6의 master/main 통합 완료. 앱 Production Office 양OS v89·Lab 양OS v22 활성 완료, 기능 세션 보관·로컬 작업 정리 완료. [현재 상태와 검증·배포 이력](projects/dentlink-unified-notification-center.md).
- 11/25 발송 이력·랜딩 없는 푸시 후속은 웹·양앱 릴리즈에 병합했고 담당 Jira DL-17645는 완료됐다. [11/30 FE 최종 대조](projects/dentlink-fe.md)
- DL-17533은 보류에서 구현·배포 완료로 변경됐다. DL-17535는 12/14 [치과웹 #5056](https://github.com/Innvoaid/dentlink-client/pull/5056)·[치과앱 #385](https://github.com/Innvoaid/dentlink-app/pull/385) 모두 릴리즈 머지 완료. 12/17 치과앱 2.2.7 스테이징 등록 후 [치과웹 기준 재확인](projects/dentlink-unified-notification-center.md). [치과앱 #389](https://github.com/Innvoaid/dentlink-app/pull/389)는 미머지 종료했다. 웹 배포 완료(사용자 확인), 앱 추가 CodePush 없음. [PM 전달 완료](https://innovaid.atlassian.net/browse/DL-17535?focusedCommentId=45837), 사용자 재개 대기. DL-17469의 의도적 보류와 치과 기존 설치 OTA 미적용 원인 미확정은 별도 요청 시에만 재개한다.
- 웹·양앱 알림함/설정·푸시 랜딩·합의된 앱 조회 목록이 범위다. 이메일 CTA/SES는 별도 작업이다. 과거 STG·QA 대기 기록을 현재 미완료로 재사용하거나 자동 폴링하지 않는다.

### Dentlink 이메일 CTA 웹·앱 연결·추적 — DL-17183 / DL-17187

- 이메일 CTA, 설치 여부에 따른 웹/앱 연결, Amplitude 유입 분석과 SES·BE 추적 방식은 통합알림센터와 별도 작업이다.
- 기존 조사/선행 코드·미확정 계약을 보존하고 별도 재개 지시를 기다린다. 문서 분리와 실제 코드·배포 범위 분리는 구분한다.
- [projects/dentlink-email-cta-tracking.md](projects/dentlink-email-cta-tracking.md)

### Dentlink 해외 사용자 포털 접속·API 통신 실패 조사

- 2026-11-13 조사 전용 세션 `01a1d352-b346-7872-b537-6fe5ffaf4f87`에 인계. Slack·코드·관련 자료로 원인 후보, FE/인프라 대응과 정상 사용자 영향, 관측 대안을 분석한다. 개발/실제 조치는 별도이며 현재 승인되지 않았다.
- [projects/dentlink-overseas-api-access-investigation.md](projects/dentlink-overseas-api-access-investigation.md)

### Dentlink 치과 마케팅 수신 동의 — DL-17208 — 완료

- 웹 #4896·Office #350의 release 병합 후 이번 웹 v1.94.0/Office v2.2.5에 통합됐다. 작업 세션 보관·로컬 branch/worktree 정리 완료, 원격 이력 유지.
- 구현·검증 범위는 [기능 정본](projects/dentlink-email-marketing-consent.md), 통합·배포는 [알림센터 정본](projects/dentlink-unified-notification-center.md)을 따른다. 추가 요청 없이 재개하지 않는다.

### Dentlink E2E Stabilization

- 웹 E2E 실행 신뢰성·CI 판정 개선, 고정 그룹과 검증 이력이다.
  로컬/DEV/STG 및 단독/전체 시나리오의 검증 범위를 구분한다.
- [projects/dentlink-client-e2e.md](projects/dentlink-client-e2e.md)

### Dentlink 주문 피드백 수집 / 관리자 피드백 목록

- 11/25 관리자 썸네일 QA DL-17615는 별도 세션/worktree에서 처리한다. Sample Case 키워드 영향 검토 DL-17612의 완료 상태와 별개이며 현재 상태는 아래 정본 최상단을 따른다.
- DL-15828과 후속 DL-16443·DL-16534의 계약·구현·QA·release/stage 전달 이력을 관리한다.
- 배포 완료와 실제 화면 QA는 별도로 확인한다.
- [projects/dentlink-client-order-feedback.md](projects/dentlink-client-order-feedback.md)

### Dentlink Lab i18n

- 기공소 다국어 구현과 운영 절차를 관리한다.
- 기공소 기능의 문구 변경은 코드의 ko/en 번역 리소스(JSON) 반영·검증까지 기본 범위다. **2026-11-20부터 번역 시트는 운영하지 않고 기존 ko/en JSON이 정본**(모든 에이전트 공통, generate/check/audit 미사용·`generate:i18n` 실행 금지, 시트 코드는 PR #4928로 제거하고 11/23 master 반영 완료). 정본은 [SESSION_WORKFLOW의 Lab 번역 절](SESSION_WORKFLOW.md#dentlink-lab-translation-work).
  웹은 아래 i18n 문서, 별도 Lab 앱은 [앱 정본](projects/dentlink-lab-app.md)의 절차를 따른다.
- Lab 앱의 팀 에이전트 지침 반영은 [앱 i18n 전달 기록](projects/dentlink-lab-app-i18n.md)을 따른다.
  웹과 Lab 앱은 저장소·시트·전달 이력이 별개다.
- [projects/dentlink-client-i18n.md](projects/dentlink-client-i18n.md)

### Dentlink DSO Dashboard — DL-15223

- 완료한 구현과 QA 이력. 전용 worktree·로컬 브랜치는 정리됐다.
- [projects/dentlink-client-dso.md](projects/dentlink-client-dso.md)

### Dentlink 홈 LinkTalk 미확인 필터

- DL-16002 및 후속 QA 이력. 전용 worktree·로컬 브랜치는 정리됐다.
- [projects/dentlink-client-linktalk-unread.md](projects/dentlink-client-linktalk-unread.md)

### Dentlink Admin Invitation 필터 — DL-16004

- 완료한 구현과 QA 이력. 전용 worktree·로컬 브랜치는 정리됐다.
- [projects/dentlink-client-admin-invitation-filter.md](projects/dentlink-client-admin-invitation-filter.md)

### Dentlink Admin 주문 Case Preference 배치 — DL-16269

- PR #4558 병합 확인. 현재 전용 worktree·로컬 브랜치는 없다.
- [projects/dentlink-client-admin-case-preference.md](projects/dentlink-client-admin-case-preference.md)

### Dentlink Limited Warranty — DL-16258

- 정책 변경·배포 제외·재전달을 포함한 상세 이력은 체크포인트에 보존한다.
  관련 로컬 브랜치는 정리됐으며 과거 전달 상태를 현재 작업 지시로 해석하지 않는다.
- [projects/dentlink-client-limited-warranty.md](projects/dentlink-client-limited-warranty.md)
