# 기공소 전용 주문 상세 · DL-17717·DL-17718

**12/24 후속 마감** · [웹·앱 기존 동작 복원과 상용 배포](dentlink-clinic-dl-17014.md)를 완료했다. [웹 구현 기록](https://innovaid.atlassian.net/browse/DL-17717?focusedCommentId=45969)과 [앱 구현 기록](https://innovaid.atlassian.net/browse/DL-17718?focusedCommentId=45970)을 보완했다. 배포 전에 남겨둔 주문 상세 로컬 브랜치를 정리하고 [링크톡 스태시](#링크톡-스티키-보관과-재개)는 보존했다.

**12/21 마감** · DL-17321의 본인 담당 41건 완료. 12/18 확인본 이후 기공소앱 원격 v1.1.1에 DL-18031 #84가 추가됐다. 웹·앱 전용 워크트리는 남아 있지 않다. [정리 기록과 재개 기준](dentlink-fe.md)을 확인한다. 키보드 이슈는 이번 정리에서 제외했다.

## 2026-12-18 · 15:08 KST 웹 스테이징·개발 배포 시작 및 QA 인계

- 사용자가 명시한 배포 순서는 본인 [#5105](https://github.com/Innvoaid/dentlink-client/pull/5105)·[#5106](https://github.com/Innvoaid/dentlink-client/pull/5106)과 동일하다. QA → 릴리즈는 스쿼시, 원격 stage·develop은 삭제 후 최신 master 기준 재생성, release/v1.97.0 → 각 환경은 일반 병합. 기존 치과 E2E 영향과 이번 기공소 QA의 영향을 구분한다. 해당 영향을 알린 뒤 사용자가 기존 방식대로 진행하도록 정정하여 릴리즈 전체 가드는 IMPACT_ACCEPTED로 기록했다. 검토된 기존 장애의 재확인 때문에 이번 웹 배포를 다시 보류하지 않는다. 새 코드 회귀·다른 작업 혼입·미승인 E2E 변경은 별개다.
- 단독 변경·보호·연결 PR 없음 확인. 기존 stage 455dc48a7, develop 9d8cbc674를 각각 로컬 refs/recovery/{stage,develop}-before-v1.97.0-dl17717-20261218에 보존했다. 원격 SHA 일치 조건으로 두 브랜치를 삭제하고 미존재 조건으로 최신 master d77c0b80d에서 재생성했다.
- [stage #5108](https://github.com/Innvoaid/dentlink-client/pull/5108) 0caeda15a, [develop #5109](https://github.com/Innvoaid/dentlink-client/pull/5109) a8fe3d32a 순서로 일반 병합. 각 PR 569개 파일 일치. 최초 300개에 기공소 206·치과 18·관리자 61개 경로 포함. 두 커밋 모두 부모는 master d77c0b80d 및 release/v1.97.0 b76f3a5d5이고 릴리즈와 트리가 같다.
- GitHub Actions 최초 확인. STG [기공소](https://github.com/Innvoaid/dentlink-client/actions/runs/50237516250)·치과 50237516217·관리자 50237516289 실행 중. DEV [기공소](https://github.com/Innvoaid/dentlink-client/actions/runs/50237526025)와 관리자 50237526087 대기열, 치과 50237526110 실행 중. 모두 실제 병합 SHA의 push 실행이다. 최종 성공, 서비스 반영 및 별도 E2E 결과는 미확인. 추가 자동 모니터링 없음.
- 기공소앱 STG·DEV CodePush 활성화 완료. 치과앱 대상 없음. DL-18026·18027·18029 담당 하위 세 건만 READY FOR QA 전환 재확인. 기록용 댓글 45868~45870 유지. 키보드 DL-18000·18001은 별도 보류. 다음 사용자 지시나 신규 QA 때 재개한다.

## 2026-12-18 · 14:55 KST 양쪽 QA 병합과 웹 배포 전 영향 검토

- [웹 #5107](https://github.com/Innvoaid/dentlink-client/pull/5107) 및 [앱 #83](https://github.com/Innvoaid/dentlink-lab-app/pull/83)은 각각 직전 릴리즈 `92a8d8a16`, `0cd38b3`에서 분기. 14:28:20 웹 최종 푸시 20분 후 14:48:28 재확인. 웹은 CodeRabbit 최신 커밋 검토 완료, 2건 해결. 앱은 검토 실행 근거 없음, 미해결 리뷰 없음. 신규 Jira·Figma 추가 요청 없음. 보류 키보드 제외. 명시 승인으로 두 PR 관리자 스쿼시 병합. 웹 `63ee8a92c` → `release/v1.97.0@b76f3a5d5`, 앱 `3fbcd1f` → `release/v1.1.1@0c64eae`, 각각 단일 부모와 트리 동일 확인.
- DL-18027 웹·앱 검토 중 리메이크의 희망 배송일이 다르면 일정 → 리메이크 요청 → 현재 회차 이력 → 주문 공통 날짜 순으로 표시. 모의 응답에서 수정 전 불일치 재현 후 요약·달력 및 이전 회차 제외 확인. 웹 110건, 타입 검사 3서비스와 push 훅 통과(기존 경고 있음), 앱 128건. CAD의 나머지 아이콘은 기존 앱 WebView 분기에만 해당해 유지. Jira 45869 기록용 댓글에 우선순위 반영.
- 기공소앱 1.1.1 스테이징 iOS v97·Android v96 → 개발 iOS v63·Android v62 필수 활성화 100%. 개발에는 #82 포함. 실제 단말 수신·실주문 미확인. 치과앱 배포 대상 없음.
- 웹 증분 8개 파일 E2E NO_IMPACT. master부터 릴리즈 전체 569개 파일은 IMPACT. [12/17 STG 실행](https://github.com/Innvoaid/dentlink-client/actions/runs/50033885794) 89 passed·3 failed. 치과 ISV가 [#5081](https://github.com/Innvoaid/dentlink-client/pull/5081)에서 앱 안내로 바뀌어 instasmile·step4-ui-state가 .selected-products를 찾지 못함. denture 색상 드롭다운도 대기 실패, 원인 미확정. 이전 stage/develop 모두 `92a8d8a16`와 같은 트리. 이번 QA와 별개다.
- 사용자는 원격 stage·develop을 최신 master로 재생성 후 릴리즈 배포 승인. e2e-guard 4단계에 따라 ISV 영향 처리 선택을 사용자에게 질문한 상태. 웹 원격 두 브랜치는 변경하지 않음. 수락 시 기존 E2E 영향만 명시해 IMPACT_ACCEPTED 기록 후 진행. 원격·동시 PR·rules·보호·diff 재검사 및 이전 SHA 복구점, 기대 SHA 삭제와 미존재 조건 재생성, 릴리즈 → stage와 develop 일반 병합, 최종 푸시 SHA 기준 각 배포 시작만 확인. 이전 stage `455dc48a7`, develop `9d8cbc674`, master `d77c0b80d`. 세 카드 모두 웹 포함이므로 DL-18026·18027·18029는 Ready for Deploy 유지, 웹 반영 뒤 하위 담당 여부 재검증 후 READY FOR QA 전환. 별도 추가 모니터링 없음.

## 2026-12-18 · 14:54 KST 기공소앱 5차 QA #83 병합 및 CodePush 완료

- [앱 #83](https://github.com/Innvoaid/dentlink-lab-app/pull/83) 스쿼시 병합 후 기존 앱 작업 폴더의 `release/v1.1.1`을 `0c64eaeb94734d8fa6e4dc6a753ab71a381686b9`로 fast-forward했다. QA 최종 `3fbcd1f`와 트리 동일, 배포 후 로컬·원격 일치 및 clean 확인. DL-18026 상단 배너 및 DL-18027 리메이크 일정·이력, 동일 회차 희망일 우선 반영. 개발 이전 활성본 `ed4ccbc` 대비 [#82 홈 제목·링크톡 서포트](https://github.com/Innvoaid/dentlink-lab-app/pull/82)도 포함된다.
- `yarn codepush-force:staging --mute` iOS v97·Android v96 활성 확인 후 `yarn codepush-force:dev --mute` iOS v63·Android v62 완료. 각 스크립트 iOS → Android 순차 실행, 종료 코드 0. 네 건 모두 Revopush 대상 1.1.1, 설명 `release/v1.1.1@0c64eae`, 필수·활성·100% 확인. Slack 발송·네이티브 빌드·상용·스토어 없음.
- 병합 전 관련 Jest 128건·React 모의 렌더 10건 통과. 네이티브·의존성 변경 없음. 실기기 OTA 수신과 실주문·운송사 응답은 미확인. 필요 시 취소 사유와 배너, 검토 중 리메이크 희망일·PVS와 이전 배송, 제작 중 선발급 조회를 구분한다. Jira와 최종 통합은 웹 담당. 다음 앱 QA는 사용자 요청 시 최신 릴리즈 기준 새 브랜치로 진행한다.

## 2026-12-18 · 신규 QA 3건 · [웹 #5107](https://github.com/Innvoaid/dentlink-client/pull/5107) / [앱 #83](https://github.com/Innvoaid/dentlink-lab-app/pull/83)

- 14:03 KST 기준 웹 `feat/v1.97.0-qa-6@3facd59f8` → `release/v1.97.0@92a8d8a16`(기존 DL-17717 워크트리), 앱 `feat/v1.1.1-qa-5@c9bd202` → `release/v1.1.1@0cd38b3`. 두 PR 모두 Ready for review, 충돌 없음. 사용자가 병합·배포할 때까지 대기한다.
- [DL-18026](https://innovaid.atlassian.net/browse/DL-18026) 웹 `80bf4b6a3`, 앱 `16430b2`. 취소 주문에서는 상단 디자인·시술 승인 배너만 숨긴다. 취소 사유, 리메이크 승인 이력 및 CAD 조회 유지.
- [DL-18027](https://innovaid.atlassian.net/browse/DL-18027) 웹 `99ba09a84`·`5301d2b7b`, 앱 `c9bd202`. 실물 리메이크 NEW는 기존 요약이 별도로 빼던 최근 조회 가능 출고 운송장도 이력에 포함한다. 요약·달력은 희망 배송일과 현재 리메이크 픽업일만 사용한다. 원주문 PVS 날짜를 대신 쓰지 않으며 날짜로 배송 회차를 추정하지 않는다. 제작 중 운송장 선발급 경로 유지. 해당 STG 주문 7000004653은 로그인 필요로 실제 응답·운송장 ID·1/12 귀속 미확인.
- [DL-18029](https://innovaid.atlassian.net/browse/DL-18029) 웹 전용 `3facd59f8`. 접힌 피드백 DLOS Primary/100 hover, 추가금 안내는 이전 시안 12px보다 최근 Jira 우선으로 body3 13px, 주문상세 CAD와 피드백은 20px ChevronDown 공유. 레거시 CAD는 그대로 둔다.
- 웹 Jest 109건, 3서비스 타입 검사, 변경 파일 ESLint·Prettier 및 push 훅 통과(전체 lint 경고 있음). E2E 영향 NO_IMPACT, 실데이터 E2E 미실행. 로컬 모의 화면에서 이력 4건과 선택 운송장 연결, PVS 유무, 펼침·접힘·아이콘·색·크기 확인 후 종료. 앱 Jest 127건 및 모의 렌더 8건. 실제 기기와 운송사 조회 미실행.
- 담당 하위 3건만 Ready for Deploy 및 기록용 댓글 45868·45869·45870 저장 확인. Jira 알림함·신규 카드·댓글과 웹·앱 Figma 최신 댓글 대조. DL-17978은 디자이너 확인 후 완료, 새 관리자·기타 담당 요청 없음. 사용자 지시로 키보드 DL-18000·18001 보류 유지. 이후 요청 시 병합·배포 여부부터 재확인한다.

## 2026-12-18 · DL-17718 기공소앱 주문 상세 5차 QA [PR #83](https://github.com/Innvoaid/dentlink-lab-app/pull/83)

- **DL-18027 후속 `3fbcd1f`** — 웹 리뷰의 날짜 우선순위 문제를 앱에서도 재현했다. 실물 리메이크 NEW 희망일은 turnaroundDate → officeRemakeDeliveryRequestAt → 같은 회차 deliveryRequestAt → officeDeliveryRequestAt 순이다. 앱 #83 본문·HEAD 갱신, Jest 128건·모의 렌더 10건(배송 요약·달력 포함) 통과. 앱 자체 리뷰·댓글은 당시 0건이며 CodeRabbit 완료 근거 없음. 후속 통합 확인은 웹에서 담당한다.
- #81 병합 후 기존 `worktrees/dentlink-lab-app-dl-17718`에서 최신 `origin/release/v1.1.1@0cd38b3` 기준으로 `feat/v1.1.1-qa-5` 생성. 두 건 각각 커밋·푸시, 같은 릴리즈 대상 Ready PR #83. 로컬·원격·PR head `c9bd202` 일치, 변경 4파일. 후속 앱 QA는 열려 있는 동안 같은 PR에 누적한다.
- [DL-18026](https://innovaid.atlassian.net/browse/DL-18026) `16430b2` — 취소 후 승인 데이터가 남아도 상단 디자인·시술 승인 요청 상태 배너는 숨긴다. 취소 사유, 보류, 리메이크 이력과 CAD 조회는 유지한다.
- [DL-18027](https://innovaid.atlassian.net/browse/DL-18027) `c9bd202` — 실물 리메이크 검토 중(NEW, isRemake 또는 remakeCount 양수)에는 희망 배송일, 리메이크 픽업일만 기존 일정 상자와 달력에 표시한다. 원주문 additional.pickUpDate·officePickUpAt은 제외하고 remakePickUpAt 또는 회차가 일치하는 이력의 pickUpAt을 쓴다. 출고 목록은 회차가 없어 날짜로 추정하지 않는다. 기존 요약으로 빠졌던 발급 운송장도 이전 배송에 남긴다. 승인 대기 예정일·제작 중 선발급·출고 후·디지털은 유지한다.
- 변경 전 두 건에서 각 2개 회귀 검사가 실패했다. 수정 후 관련 Jest 127건, 변경 파일 타입·ESLint·Prettier·diff 검사 통과. 임시 React 모의 렌더 8건에서 취소/보류와 이력, 배송 지연 응답·이력 열기/접기·상세 ID/외부 링크 연결·제작 중 선발급을 확인했다. 배송 대상 192개 조합 확인, 비대상 4,128개 조합은 릴리즈와 동일했다. 실기기·운송사 실조회 및 제보 STG 주문 7000004653 실제 응답은 미확인. Jira는 웹 담당, DL-18029 웹 전용. 앱 병합·배포 없음.

## 2026-12-17 · 19:27 KST 기공소 주문 상세 웹·앱 FE 작업 마감

- Jira DL-17321·DL-17290 직속 본인 담당 전체 54건은 완료 45건, READY FOR QA 9건이다. 전체 집계에는 별도 업무도 포함된다. 주문 상세 웹·앱과 연관 피드백 범위에서 미처리 요청, 결정 대기, 추가 개발 또는 배포 대기는 없다. QA 대기 9건의 마지막 댓글을 확인했다. QA 통과 여부는 별도다.
- QA 대기 9건은 DL-17935·17959 피드백 배치, DL-17973 리메이크 추가금, DL-17978 피드백 기본 펼침, DL-17988 Android 글자 잘림, DL-18012 디자인 건너뜀, DL-18013 다시 보지 않기, DL-18014 앱 피드백 위치, DL-18016 공휴일 크기다. [DL-17978](https://innovaid.atlassian.net/browse/DL-17978?focusedCommentId=45823) 정책은 반영되어 답변 대기에서 해제했다.
- [DL-17959](https://innovaid.atlassian.net/browse/DL-17959?focusedCommentId=45738)와 [DL-17935](https://innovaid.atlassian.net/browse/DL-17935?focusedCommentId=45854)를 Jira에서 상호 연결하고 양쪽 기록을 보완했다. 웹·앱 최종 배치는 DL-17935 기준이다. DL-17988이 재발하면 아래 분리 원칙을 적용한다.
- [웹 #5104](https://github.com/Innvoaid/dentlink-client/pull/5104) 5차 `92a8d8a16` 병합·사용자 배포, [앱 #81](https://github.com/Innvoaid/dentlink-lab-app/pull/81) 4차 `ed4ccbc` 병합·스테이징/개발 CodePush 활성화까지 완료. 양쪽 병합 및 작업 폴더 미커밋 변경 없음 확인. 이번 마감에서는 배포·기기 검증을 다시 실행하지 않았다.
- 정기 조회 없이 사용자 추가 QA 요청까지 대기한다. 다음 수정은 대상 제품의 최신 릴리즈에서 기존 작업 폴더에 새 QA 브랜치와 PR을 만들어 누적한다. 링크톡 스티키 실험은 기존 보관 상태 유지.

## 2026-12-17 · DL-17988 재발 시 별도 이슈로 분리

- [DL-17988 기록 45819](https://innovaid.atlassian.net/browse/DL-17988?focusedCommentId=45819)에 사용자 결정 추가. READY FOR QA 유지. Android 공용 Typography 보정(`a66aedb`) 이후에도 기공소앱에서 끝 글자 잘림·예기치 않은 줄바꿈이 남거나 재발했다는 피드백이 오면 주문 상세 QA에서 계속 추적하거나 보정을 누적하지 않는다. 주문 상세 외 알림 설정·밀링 목록에도 발생한 이력이 있어 기기·화면·문구 등 재현 정보를 별도 이슈로 분리해 DL-17988과 연결한다. 같은 현상을 다루는 기존 별건이 있으면 재사용한다. 현재 재발 보고나 신규 카드 생성은 없다.

## 2026-12-17 · 기공소 웹 주문 상세 5차 QA 병합·배포 마감

- [웹 #5104](https://github.com/Innvoaid/dentlink-client/pull/5104) 19:13 KST 병합 확인. `origin/release/v1.97.0@562588e25`에서 시작한 `feat/v1.97.0-qa-5@35322154c`와 병합 커밋 `92a8d8a16`의 전체 파일 차이 없음. 웹 배포 완료는 사용자 확인 기준. 배포 환경 별도 점검은 하지 않았다.
- DL-17973·DL-18016 두 건 모두 Ready for Deploy에서 READY FOR QA로 전환 후 재확인. 기존 기록용 댓글 45858·45859 유지. 이번 두 건은 웹만 변경해 앱 추가 배포 없음. 4차 앱 배포 이력은 그대로다.
- 현 차수 종료. 추가 QA 요청 시 같은 워크트리에서 그때의 최신 `origin/release/v1.97.0`을 기준으로 새 QA 브랜치와 PR을 만든다. 예약 조회 없이 대기.
- [DL-17973](https://innovaid.atlassian.net/browse/DL-17973?focusedCommentId=45858) d767917ad. [변경 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1826-32264)과 45856에 따라 이전 회차만 있어도 목록이 먼저다. 현재 건 → 접힌 이력 → 추가금 등록. 이전만 회차명, 취소·만료는 비활성 아이콘, 등록 시 폼 단독. 웹 본문 시안에 없는 상단 뒤로가기는 기존 앱 동작에서 가져왔다. 입력 전 요청 비활성 유지, 입력 중 취소 가능, 목록 복귀 시 이력 펼침 유지. 데이터가 전혀 없으면 자동 폼. 시안의 예시 요청 건수와 실제 행 수가 달라 실제 배열 길이 유지. 앱은 기존 구현.
- [DL-18016](https://innovaid.atlassian.net/browse/DL-18016?focusedCommentId=45859) 35322154c. 2차 QA에서 주문 상세만 기존 DLDS 달력에 14px을 지정해 공휴일이 일반 16px보다 작아졌다. 지정 및 공용 크기 분기를 제거했다. 공휴일 색상·비활성 및 다른 화면 기본값 유지. DLOS 달력은 자체 크기를 날짜 모두에 사용. 앱은 body1 공통. 유사 수정 시 색상을 맞춰도 크기는 해당 달력의 일반 날짜와 나란히 비교한다.
- 모의 웹 컴포넌트 확인. 패널 400폭 목록 242·764, 폼 약 463(시안 462, 헤더 제외). 뒤로·취소·수량/금액·모의 등록 성공 확인. 12/25·1/1 휴일 숫자 수정 전 14→16px, 색과 선택 불가 유지, 대조군은 계속 16px. 실제 서버 주문 변경·전체 E2E 미실행. 관련 Lab 37·DLDS 28건, 타입 및 푸시 훅 통과(기존 lint 경고). E2E 가드 NO_IMPACT. 임시 서버 종료.

## 2026-12-17 · 18:45 주문 상세 4차 QA 병합과 기공소앱 CodePush

- 사용자가 [앱 #81](https://github.com/Innvoaid/dentlink-lab-app/pull/81)·[웹 #5101](https://github.com/Innvoaid/dentlink-client/pull/5101)을 병합했다. 앱 `release/v1.1.1@ed4ccbc`와 검증한 `87404ef`의 Git 트리가 같다. 이전 배포 이후 DL-17935 피드백 제목·평가·일시 배치와 DL-18014 피드백·리메이크 이력 순서에 관한 TSX 4개 및 테스트만 변경됐다. 네이티브·의존성 변경 없음.
- 기공소앱 1.1.1 스테이징 iOS v95·Android v94 확인 후 개발 iOS v62·Android v61 배포. Revopush에서 네 건 모두 `ed4ccbc`, 필수 업데이트 100% 활성 확인. 사전 양 OS 모의 검증에서 해당 흐름의 새 종료 문제 없음. 실기기 OTA 수신은 미확인. 운영·스토어 제외.
- 웹 `release/v1.97.0@562588e25` 병합 확인. 웹 배포는 사용자 담당, 이번에는 앱 CodePush만 수행했다. Jira 상태 유지. 다음 QA는 요청 시 최신 병합 릴리즈에서 시작한다.

## 2026-12-17 · 18:39 DL-17935 앱 제목 한 줄 보완

- 사용자 확정으로 [앱 #81](https://github.com/Innvoaid/dentlink-lab-app/pull/81)에 `87404ef` 추가. `feat/v1.1.1-qa-4` → `release/v1.1.1`, PR 본문 및 원격 일치, clean. 병합·배포 전. 앞서 제외했던 Android 320 폭의 마지막 글자 줄바꿈을 해결했다.
- `OrderDetailFeedbackSection.tsx`만 변경. 주문·연관 제목과 N은 한 줄로 유지한다. 기본 글꼴과 배지 크기를 유지하고 두 묶음의 최소 간격을 4로 조정해 Android 320에서도 한글 연관 제목·N·Good 3·Bad 2·화살표까지 한 줄에 들어간다. 영문 등으로 더 좁으면 개수 묶음만 아래로 보낸다. 본문은 아래 18:37 정정대로 유지했다.
- [양 OS 모의 캡처](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17718-QA4/DL-17935/header)에서 한·영 320·375·기본 폭, N·개수 조합 및 접기와 재펼침 확인. 관련 Jest 55건과 파일 ESLint·Prettier, diff 검사 통과. 기기와 Metro 종료. Jira는 웹 세션에서 담당한다.

## 2026-12-17 · 18:37 DL-17935 키워드 줄바꿈 최종 정정

- 앱 세션을 통해 사용자가 웹·앱 모두 피드백 사유를 **키워드 한 항목씩** 이어 배치하는 것으로 재확정했다. 앞줄에 들어가는 만큼 채우고 `Proximal Contact` 같은 항목은 통째로 다음 줄로 이동한다. 일시 묶음은 공간이 부족하면 평가 전체 다음 줄 왼쪽에 둔다. 일반 본문처럼 키워드 안의 공백에서 분리하는 중간 요청은 철회됐다.
- 웹은 [#5101](https://github.com/Innvoaid/dentlink-client/pull/5101) `e0e317a02`가 최종 기준과 같아 이번에 시도한 로컬 변경 두 파일만 되돌렸다. 추가 커밋·PR·Jira 변경 없음. 작업 트리 깨끗함. 관련 Jest 22건 통과. 내장 브라우저에서 실제 웹 피드백 섹션에 모의 한영 데이터로 320·375·420·1112px 확인. 주문번호 유무, 짧은·긴 사유와 일시 배치 확인.
- 웹 제목 글자는 위 네 폭에서 한 줄이다. 320px 한국어 연관 주문에서 화살표가 아래로 가고, 영어는 폭에 따라 건수나 화살표가 아래로 이동한다. 웹은 본문만 요청되어 헤더는 그대로다. 앱의 제목 한 줄 변경은 앱 담당 세션에서 별도로 처리한다.

## 2026-12-17 · 18:29 주문 상세 4차 QA · 웹과 앱 통합

- [DL-17935 기록 45854](https://innovaid.atlassian.net/browse/DL-17935?focusedCommentId=45854) — 사용자 확인과 디자이너 댓글 45852·45853으로 18:06의 시안 차이 해소. 웹·앱 모두 [일반 폭](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=704-15079)과 [좁은 폭](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1139-30268)이 기준이다. DL-17959 당시 ‘최종안’보다 이번 합의가 우선이다. 카드 글자 배치만 변경. 주문번호가 있을 때만 맨 위 왼쪽, 다음 줄에 평가·키워드와 일시·수정됨·NEW를 양끝으로 정렬한다. 두 그룹이 들어가지 않을 때만 일시 묶음 전체가 다음 줄 왼쪽으로 간다. 고정 기준 너비 없이 실제 폭으로 결정한다.
- [웹 #5101](https://github.com/Innvoaid/dentlink-client/pull/5101) `feat/v1.97.0-qa-4@e0e317a02` → `release/v1.97.0` (기준 ba12b0039). OrderFeedbackItem과 기존 배치 테스트만 수정. DLOS body3 주문번호·일시, body2 키워드와 14px 링크 아이콘. 읽음·정렬·더보기·첨부 로직 유지. Jest 22건·타입·변경 파일 린트·푸시 검사 통과, 전체 린트 기존 경고. 내장 브라우저에서 실제 웹 컴포넌트와 모의 데이터로 한국어·영어 각 12개 사례, 300~1112px 및 줄바꿈 경계·더보기·접기 확인. E2E 가드 NO_IMPACT, 실서버 E2E 생략. 검증 서버 종료.
- [앱 #81](https://github.com/Innvoaid/dentlink-lab-app/pull/81) 피드백 배치와 [DL-18014 기록 45855](https://innovaid.atlassian.net/browse/DL-18014?focusedCommentId=45855) 리메이크 주문 순서 반영. 앱 검증 상세는 아래 항목. 웹은 이미 피드백이 리메이크 이력보다 위에 있다. 두 건 모두 기록용 댓글과 Ready for Deploy 확인. DL-17321·DL-17290 본인 하위 53건 중 진행 중·확인 요청·미착수 없음. 두 PR 원격과 일치, 리뷰 가능, 미병합·미배포. 사용자 요청 시 4차 PR에 추가 QA를 누적한다. 사용자가 병합한다.

## 2026-12-17 · 18:29 기공소앱 4차 QA 피드백

- 기존 앱 전용 `worktrees/dentlink-lab-app-dl-17718`에서 #80 병합 직후의 `origin/release/v1.1.1@4c9cb3c`를 기준으로 `feat/v1.1.1-qa-4` 생성. [앱 #81](https://github.com/Innvoaid/dentlink-lab-app/pull/81) → `release/v1.1.1` 리뷰 가능 상태, 2커밋 4파일과 PR 본문 확인. 로컬·원격 `72a592d` 일치, clean. 병합·배포 전. Jira 기록은 웹 세션에서 통합한다. 후속은 이 PR이 열려 있으면 이어서 처리한다.
- [DL-17935 댓글 45853](https://innovaid.atlassian.net/browse/DL-17935?focusedCommentId=45853) `cd4441d` — 피드백 카드만 수정. 주문번호가 있으면 맨 위에 두고, 평가와 키워드 왼쪽·일시와 수정됨 및 NEW 오른쪽으로 묶었다. 실제 폭이 부족할 때만 일시 묶음을 다음 줄 왼쪽에 배치한다. 키워드별로 구분점까지 묶어 줄바꿈한다. 앱 글꼴과 공용 UI 유지.
- [DL-18014](https://innovaid.atlassian.net/browse/DL-18014) `72a592d` — 본문과 탭을 배송 정보 → 피드백 → 리메이크 이력으로 통일. 주문 상태별 기본 펼침·조회·읽음·노출 조건 유지. 리메이크 이력 및 피드백 유무별 탭 순서 검사 보강.
- 관련 Jest 6개 스위트 110건, 변경 파일 ESLint·Prettier, diff 검사 통과. [양 OS 모의 화면과 기록](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17718-QA4)은 iPhone 17 Pro DEV 1.1.0·Android API 36 DEV 1.1.1, RN 0.87.1. 실제 카드·화면·탭·리메이크 이력, 배송 등 주변 영역과 통신은 모의. 320·375·기본 폭, 긴 값과 누락, 번호 콜백·더보기·접기 후 NEW 해제, 고정 탭 왕복, 알림 진입 지연·연관만·없음·타 기공소 확인. 실발송·실주문 제외. Android 320 폭에서 N과 건수가 함께 있을 때 카드 밖 연관 제목의 마지막 글자가 다음 줄로 내려가는 것은 변경 전후 동일해 제외. 초기 Android 1.0.5는 RN 0.82.1 불일치와 개발 재로드 시 HostTarget 중복 등록으로 1회 종료되어 결과에서 제외했다. 임시 기기에 1.1.1 재설치 후 위 검증 중 종료 없음. 기기·Metro와 임시 앱 검증 파일 정리.

## 2026-12-17 · 18:06 주문 상세 3차 QA 병합과 앱 CodePush, 웹 피드백 재확인

- [앱 #80](https://github.com/Innvoaid/dentlink-lab-app/pull/80) 사용자 병합. `release/v1.1.1@4c9cb3c`와 검증한 `5cf5280`의 트리 일치. DL-18008·18012 주문 자동 진행 안내와 디자인 단계 건너뜀 관련 문구·번역 7개 파일만 바뀌었다. 기존 검증 107건과 한·영 모의 렌더 결과를 사용했다.
- 기공소앱 1.1.1 스테이징 iOS v94·Android v93 양쪽 확인 후 개발 iOS v61·Android v60 실행. Revopush 이력에서 네 건 모두 4c9cb3c 필수 100% 활성 확인. 네이티브·의존성 변경 없음. 실기기 수신 및 실서버 주문은 미확인. 운영·스토어 제외.
- [웹 #5099](https://github.com/Innvoaid/dentlink-client/pull/5099) 사용자 병합 `release/v1.97.0@f2c8ab13a`. 웹 배포는 사용자 담당. DL-18008·18012·18013의 Jira 전환은 이번 요청에 포함되지 않았다.
- [DL-17935 댓글 45852](https://innovaid.atlassian.net/browse/DL-17935?focusedCommentId=45852) CHECK REQUEST. 웹 주문·연관 피드백 디자인 재확인 요청. [카드 지정 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=706-15363)은 연관 주문번호 왼쪽 위, 평가 행 오른쪽에 일시·NEW. [좁은 폭](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1139-30268)은 일시가 평가 아래로 이동한다. 같은 화면에서도 주문번호가 없는 예시의 일시 위치가 혼재한다.
- [DL-17959](https://innovaid.atlassian.net/browse/DL-17959) 반영 당시 [최종안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1768-36419)은 왼쪽 NEW·일시, 오른쪽 주문번호, 다음 줄 평가다. 릴리즈 `ba12b0039`의 OrderFeedbackItem과 일치하는 배치다. 두 시안 중 우선 기준 확인이 필요하다. 실제 배포 화면 미확인. 조회만 진행해 웹 코드·Jira 변경 없음. 웹 후속 작업 시 최신 `origin/release/v1.97.0`에서 새 QA 브랜치로 시작한다.

## 2026-12-17 · 17:51 주문 상세 3차 QA 추가 반영

- [DL-18012 · 기록 45851](https://innovaid.atlassian.net/browse/DL-18012?focusedCommentId=45851) 웹 `5909e26e9`·앱 `5cf5280` — DESIGN + SKIP만 ‘디자인 단계 건너뜀’으로 변경. 같은 회차 데이터를 쓰는 리메이크 이력에서도 제목 ‘디자인 단계’와 상태 ‘건너뜀’을 한 번씩 표시한다. 일반 디자인 승인과 시술 승인, 클릭 제한은 유지한다.
- [DL-18013 · 기록 45850](https://innovaid.atlassian.net/browse/DL-18013?focusedCommentId=45850) 웹 `1e1b16489` — 재방문 안내에서 ‘다시 보지 않기’를 누르면 즉시 직원별 hidden 저장 후 종료. 기존 다음·닫기 시 저장과 이전으로 돌아가 선택 해제하는 흐름을 대체한다. 일반 닫기는 현재 진입만, 저장 실패 시 이번 안내만 닫는다. 첫 안내, 스크롤 복귀, 12/29 00시 KST 종료 유지.
- 두 카드 Ready for Deploy와 기록 확인. [웹 #5099](https://github.com/Innvoaid/dentlink-client/pull/5099) `feat/v1.97.0-qa-3@1e1b16489` 및 [앱 #80](https://github.com/Innvoaid/dentlink-lab-app/pull/80) `feat/v1.1.1-qa-3@5cf5280` 푸시·본문 갱신, 원격 일치. 둘 다 열림, 병합·배포 전. 추가 QA는 요청 시 기존 PR에 누적한다.
- 웹 관련 Jest 50건, 앱 107건, 한·영 모의 렌더와 변경 파일 린트 확인. 웹 타입·푸시 훅 통과(기존 린트 경고). 앱 타입 오류 22건은 릴리즈 원본과 동일. E2E 가드 NO_IMPACT. 실서버 E2E·기기 검증은 생략했다.

## 2026-12-17 · 17:39 기공소 주문 상세 3차 QA 시작

- [DL-18008](https://innovaid.atlassian.net/browse/DL-18008) · 웹·앱 디자인 업로드 팝업 한·영 안내를 업로드 24시간 후 자동 진행으로 통일했다. 웹의 상태명 삽입과 강조를 제거하고 앱 번역 등록을 갱신했다. Jira 변경 요청은 업로드 안내 문구로 한정했다. 승인·업로드 동작, 남은 시간 배너, 기존 링크톡 메시지와 버튼 조건은 유지했다. [기록용 댓글 45847](https://innovaid.atlassian.net/browse/DL-18008?focusedCommentId=45847) 및 Ready for Deploy 확인.
- 기존 작업 폴더에서 새 누적 브랜치를 만들었다. [웹 #5099](https://github.com/Innvoaid/dentlink-client/pull/5099) `feat/v1.97.0-qa-3@b5cfbc367` → `release/v1.97.0@eb1ee463b`, [앱 #80](https://github.com/Innvoaid/dentlink-lab-app/pull/80) `feat/v1.1.1-qa-3@c551448` → `release/v1.1.1@1b27a0f`. 두 PR 모두 리뷰 가능, 원격과 로컬 일치, 미병합·미배포. 추가 주문 상세 QA는 요청 시 열린 3차 PR에 누적한다. 다른 담당 DL-18007·18009는 제외했다.
- 웹 Jest 33건과 타입 검사·푸시 훅 통과(기존 경고), ESLint 플러그인 충돌로 루트·패키지 설정별 검사, E2E 가드 NO_IMPACT. 앱 Jest 70건, 변경 파일 린트 통과. 앱 타입 오류 22건은 원본 릴리즈와 동일. 한·영 모의 입력으로 팝업 문구와 수동 승인 분기 확인. 실제 기기·실서버 업로드·E2E 미실행.

## 2026-12-17 · 16:51 웹·앱 2차 QA 배포 후 Jira 정리 완료

- [웹 #5089](https://github.com/Innvoaid/dentlink-client/pull/5089) `release/v1.97.0@68a1d4e04`, [기공소앱 #74](https://github.com/Innvoaid/dentlink-lab-app/pull/74) `release/v1.1.1@1b27a0f` 병합 확인. 웹 배포는 사용자가 완료를 알려줬다. 앱은 1.1.1 스테이징 iOS v93·Android v92, 개발 iOS v60·Android v59 활성화 확인. 실기기 수신 여부는 별도다.
- 본인 담당 기공소 주문 상세 하위 카드 5건만 Ready for Deploy에서 READY FOR QA로 전환하고 각 카드 원문과 목록에서 재확인했다. 웹·앱 공통 [DL-17978](https://innovaid.atlassian.net/browse/DL-17978) 피드백 펼침과 [DL-17993](https://innovaid.atlassian.net/browse/DL-17993) 공휴일, 앱 [DL-17988](https://innovaid.atlassian.net/browse/DL-17988) 글자 잘림과 [DL-17989](https://innovaid.atlassian.net/browse/DL-17989) 치과 의사 선택, 웹 [DL-17994](https://innovaid.atlassian.net/browse/DL-17994) 레일 기본 접힘이다.
- DL-17955·17961·17962·17968은 완료 유지. 별도 세션 관리자 카드, 상위 카드, 댓글은 변경하지 않았다. 이번 주문 상세 2차 QA의 Ready for Deploy 잔여 0건. 예약은 종료했다. 새 QA 요청이 오면 두 제품의 기존 작업 폴더를 재사용하고 병합된 PR에 추가 푸시하지 않는다.

## 2026-12-17 · 16:48 기공소앱 2차 QA CodePush 완료

- 사용자 병합 [기공소앱 #74](https://github.com/Innvoaid/dentlink-lab-app/pull/74) `5f65f4a` → `release/v1.1.1@1b27a0f`. 병합 트리 `d1cc940`은 앞서 검토한 결과와 동일하다. 기존 앱 작업 폴더를 릴리즈로 전환해 fast-forward했고 작업 트리는 깨끗하다. 어제 배포한 `f385e20` 이후 네이티브·의존성 변경 없음. 릴리즈에 포함된 링크톡 문의·리메이크 디자인 조회·주문 목록과 대시보드 QA도 함께 반영된다.
- `yarn codepush-force:staging --mute` iOS v93, Android v92 활성 확인 후 `yarn codepush-force:dev --mute` iOS v60, Android v59 활성 확인. 네 건 모두 Revopush 1.1.1 대상, 필수 100%, 설명의 릴리즈와 커밋 일치. 운영·스토어·웹 배포, Jira 변경, Slack 알림 없음.
- 주문 상세 변경은 병합 전 양 OS 모의 화면과 회귀 검사에서 신규 크래시 미발견. 실기기 OTA 수신은 별도다. 실물 확인 시 Android 태블릿의 축소되는 글자 끝과 스크롤 후 고정 탭 터치가 우선이다. 예약 점검은 종료된 채로 두고 추가 QA 요청 시 재개한다.

## 2026-12-17 · 16:30 웹·앱 정기 점검 종료

- 사용자 요청으로 웹·앱 통합 예약을 삭제했다. 앱 전용 예약도 없다. 17시 확인을 포함해 종전 일정은 무효다. 다음에는 사용자 요청 때만 확인한다.
- 16:30 Jira와 PR 기준, 관리자 제외 기공소 주문 상세 FE 미처리 없음. 16:21 웹·앱 Figma와 Jira 활동에도 추가 대상이 없었다.
- **Ready for Deploy 5건** — 웹·앱 DL-17978 상태별 피드백 기본 펼침과 알림 진입, DL-17993 공휴일 표시. 웹 DL-17994 우측 레일 접힌 상태로 시작. 앱 DL-17988 Android 공용 글자 잘림 보정, DL-17989 의사 변경 시 현재 의사 기본 선택.
- **Jira 완료 4건** — DL-17962 웹 CDN 안내 이미지 교체 확인과 캐시 버전 갱신, DL-17961 Android 고정 탭 터치 보정, DL-17955 앱 피드백 알림 이동, DL-17968 피드백 최신순·긴 내용 QA 확인. 기존 스테이징 확인과 오늘 PR에 쌓인 후속 수정의 배포를 구분한다.
- [웹 #5089](https://github.com/Innvoaid/dentlink-client/pull/5089) 4커밋 03b4ab078, [앱 #74](https://github.com/Innvoaid/dentlink-lab-app/pull/74) 7커밋 5f65f4a까지 원격·PR 일치, 작업 폴더 깨끗함. 당시 최신 웹 release/v1.97.0@c7fb74e46과 앱 release/v1.1.1@76e5e12 기준 각각 merge-tree 충돌 없음. 미해결 리뷰 0건. 두 PR 모두 열려 있으며 병합·배포는 사용자 담당이다.

## 2026-12-17 · 13:00 정기 점검 완료

- 11:50부터 13:00까지 DL-17321·DL-17290 하위 본인 담당 48건과 신규 배정·변경·멘션 등 Jira 활동, 관련 알림 메일, 웹·앱 Figma 댓글·답글을 확인했다. Jira 전체 알림함은 커넥터에서 지원하지 않는다. DL-17961·17968은 기획자 완료 확인, DL-17988 기록 외에 추가 조치 없음. DL-17952·17998은 별도 관리자 세션에서 진행 중이며 이 세션에서는 건드리지 않았다.
- 이번 범위의 유일한 변경은 11:57에 답변이 온 DL-17978이다. 사용자 수동 요청과 같은 건으로 한 번만 처리했다. 웹·앱 Figma 신규 댓글 없음. 13:30에는 12:59부터 겹쳐서 확인한다. 17:00 마지막 회차 유지.

## 2026-12-17 · DL-17978 웹·앱 기본 펼침 및 알림 진입

- 웹·앱 모두 [Jira 작업 이력 45823](https://innovaid.atlassian.net/browse/DL-17978?focusedCommentId=45823)과 Ready for Deploy 확인. 두 PR은 열려 있고 병합·배포는 사용자 담당이다.
- [웹 #5089](https://github.com/Innvoaid/dentlink-client/pull/5089) `feat/v1.97.0-qa-2@03b4ab078` → `release/v1.97.0`. 커밋·푸시·본문 확인. 기존 코드에서 취소·진행 중 자동 펼침과 읽음 요청을 재현하고 변경 후 관련 Jest 5개 묶음 40건, 타입·변경 파일 린트와 푸시 검사 통과. 저장소 기존 lint 경고 있음. E2E 가드 NO_IMPACT, 실데이터 E2E 미실행.
- [기준 45815](https://innovaid.atlassian.net/browse/DL-17978?focusedCommentId=45815) · [기공소앱 PR #74](https://github.com/Innvoaid/dentlink-lab-app/pull/74) `feat/v1.1.1-qa-2@384fd96` → `release/v1.1.1` 커밋·푸시·본문 반영. 이전 12/10 기준을 대체한다. 완료(COMPLETED)는 현재 주문 피드백만, 검토 중(NEW)은 연관 주문 피드백만 기본 펼침. 취소 리메이크 포함 그 외 상태는 둘 다 접는다. 기본 펼침 대상이 비어 있어도 다른 영역은 접어 둔다.
- [DL-17955](https://innovaid.atlassian.net/browse/DL-17955) 알림 예외 · `5f65f4a`로 #74 추가 푸시 및 본문 갱신. [PRD 169행](https://github.com/Innvoaid/dentlink-studio/blob/main/workspaces/DL-17290/prd.md#L169)에 따라 푸시·인박스에서 `section=feedback`으로 진입하면 현재 피드백을 한 번 펼친다. 연관만 있으면 기본 조건을 따르고 모두 없으면 이동하지 않는다. 같은 직원·주문의 현재 피드백이 늦게 도착해도 먼저 직접 조작·이탈한 경우에는 열지 않는다.
- [양 OS 모의 검증](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17718-QA2/DL-17978) — iPhone·Android에서 동일 취소 주문 일반 진입과 알림 재진입, 현재 피드백 지연, 연관만 있는 검토 중·취소, 빈 응답을 대조했다. Android 직접 스크롤 후 자동 펼침·읽음 취소 확인. 실제 주문 상세·피드백 컴포넌트에 모의 라우트·응답·주변 영역을 사용했다. 실제 푸시·인박스 수신과 실서버는 미실행. 관련 Jest 23개 묶음 356건과 변경 코드 ESLint·Prettier 통과, 기존 타입 오류 24건 동일. 웹·앱 알림 진입을 일반 진입과 구분해 검증했다.

## 2026-12-17 · 11:51 추가 QA 확인 및 12:14 후속 정리

- [DL-17961 사용자 재현 댓글 45813](https://innovaid.atlassian.net/browse/DL-17961?focusedCommentId=45813) 확인. 동일 스테이징 주문에서 Android는 스크롤 후 탭이 작동하지 않고 iOS는 정상이다. CHECK REQUEST에서 진행 중으로 전환한 뒤 [기획자가 12:03에 기존 스테이징 동작을 확인하고 완료](https://innovaid.atlassian.net/browse/DL-17961?focusedCommentId=45816)했다. 12:11에 커밋한 미세 이동 시 클릭 취소 수정의 배포 증거는 아니다. 완료를 유지하고 [작업 기록 45818](https://innovaid.atlassian.net/browse/DL-17961?focusedCommentId=45818)만 추가했다. DL-17988은 사용자가 앱에 별도로 요청한 공용 보정 [기록 45819](https://innovaid.atlassian.net/browse/DL-17988?focusedCommentId=45819) 추가, Ready for Deploy 유지. 공통 지침 DEVELOPMENT_STYLE.md의 Existing UI First에 특정 플랫폼 재현 시 원인을 분리하고 범위가 크게 넓어질 때 사용자 결정 후 진행하도록 기록했다.
- 11:51 기준 새 담당 건과 대기 답변 없음. DL-17955·17962·17968은 QA 완료. [DL-17962 45812](https://innovaid.atlassian.net/browse/DL-17962?focusedCommentId=45812) CDN 이미지 교체와 스테이징 캐시 숫자는 구분한다. #5089에 갱신이 포함된다. DL-17952는 관리자 작업이므로 이 세션에서 수정하지 않는다. DL-17978은 기존 기획 답변 대기.
- 예약에 날마다 반복하는 일정은 없다. 12/17 13~17시 한국시간 30분 간격 9회만 실행한다. 첫 회는 11:50부터 조회하고 이후엔 직전 회차와 조금 겹쳐 읽는다. 매회 웹·앱 Figma의 새 댓글·답글, Jira 신규 작업·재배정·멘션 활동·상태 및 기존 완료 건의 변경·사용자 재현 댓글 등을 카드 목록과 별도로 확인한다. 현재 커넥터는 Jira 알림함 전체 조회를 제공하지 않으므로 활동·관련 Jira 알림 메일·원문으로 교차 확인한다. 사용자 브라우저와 읽음 상태는 그대로 둔다. 작업·댓글은 기존 담당 범위에 한정한다.

## 2026-12-17 · 앱 2차 QA 공용 글자 잘림과 Android 고정 탭

- [앱 PR #74](https://github.com/Innvoaid/dentlink-lab-app/pull/74) `feat/v1.1.1-qa-2@fc27b82` → `release/v1.1.1` 열린 상태. 커밋·푸시·본문 반영, 로컬과 원격 일치. 앱에서 Jira 수정, 병합, 배포 없음.
- [DL-17988](https://innovaid.atlassian.net/browse/DL-17988) · `a66aedb` — 사용자가 다른 태블릿 화면에서도 발생했다고 알려 공용 원인과 영향을 대조했다. 800×1340 Android 모의 검증에서 알림 설정 ‘주문 업데이트’(160dpi), 밀링 목록 ‘서울덴탈코리아’·‘지르코니아’(220dpi)도 재진입 시 끝 글자가 잘렸다. RN Text 대조군에도 발생해 DLOS 고유 오류로 단정할 수 없다. Android 휴대폰·iPhone·iPad 표본에서는 같은 증상 미재현.
- 공용 Typography에서 Android `flexShrink={1}`인 글자에 물리 픽셀 1/4의 측정 여유, 오른쪽 정렬은 1px 이동을 상쇄하는 여백을 적용했다. 별도 flex·numberOfLines·maxWidth·좌우 마진·밑줄을 지정한 경우는 제외한다. `fe28c1c`의 주문 상세 중복 보정은 제거하고 첫 주문 안내의 남은 폭 사용은 유지. [모의 화면과 정렬 실측](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17718-QA2/DL-17988/typography)에서 160·200·213·220dpi의 끝 글자·우측 정렬과 홈·알림·밀링 대표 사용처를 비교했다. JS 보완이며 Lenovo 실기기, 미측정 밀도·문자열·줄바꿈 경계와 공용을 쓰지 않는 화면까지 보장하지 않는다.
- [DL-17961 재오픈](https://innovaid.atlassian.net/browse/DL-17961?focusedCommentId=45813) · `fc27b82` — Android에서 제품 요약 이동 후 의사 정보 탭의 y=124dp 터치를 고정 전 영역 −777~−731dp와 대조해 미세 이동 시 취소했다. 정지 탭만으로 놓치는 증상이다. 앱 내 본문 고정 가로 탭은 주문 상세에 한정되어 기존 제스처 라이브러리의 Pressable을 해당 Android 탭에만 적용했다. iOS·공용 터치·다른 시트·앵커 위치와 기존 짧은 주문 임시 여백은 유지.
- [탭 전후 화면과 모의 이벤트](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17718-QA2/DL-17961) — 실제 주문 상세 컴포넌트에 모의 주문·인증·API와 미사용 시트 대역을 사용했다. Android에서 1~3px 이동하는 터치와 정지 탭, 짧은 주문과 가로로 넘치는 리메이크 탭, 드래그 미집계를 확인했다. 양 OS에서 본문 스와이프 후 탭 선택과 제품 요약 → 의사 정보 → 피드백 → 배송 정보 이동 확인. STG 실주문·실물 기기 미검증. 주문 상세 Jest 20개 묶음 278건 통과, 기본 Jest 44개 묶음 522건 통과. 기존 App.test.tsx의 RNGestureHandlerModule 초기화 실패와 기존 타입 오류 24건 유지. 변경 파일 ESLint·Prettier·diff 검사 통과.

## 2026-12-17 · 11:28 수동 추가 확인

- [DL-17962 · 45809](https://innovaid.atlassian.net/browse/DL-17962?focusedCommentId=45809) 사용자가 교체된 이미지 표시를 직접 확인하고 READY FOR QA로 전환했다. CDN 원본 교체 이력만 추가했다. 45800은 캐시 버전 변경 기록이다. 기존 상태와 사용자 댓글 유지.

- DL-17321·DL-17290 하위 본인 담당 47건 중 새 QA는 웹 [DL-17994](https://innovaid.atlassian.net/browse/DL-17994?focusedCommentId=45808) 한 건. [웹 Figma 댓글 2050552992](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2050552992)과 [레이아웃 안내](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1154-32748) 대조. 앱 Figma 신규 없음. DL-17978 기획 답변은 아직 없다. 다음 예약은 13시로 유지한다.
- **현재 레일 정책** — 모든 폭에서 패널을 접고 시작한다. 탭 쿼리는 선택만 유지한다. 메뉴·화살표·리메이크 첨부 클릭으로 열며 가용 폭이 1,670px 미만으로 줄 때의 기존 자동 접힘만 유지한다. 창을 다시 넓혀도 자동으로 열지 않는다. 메모 초안, 패널을 옆에 두거나 본문 위에 띄우는 조건은 유지. 공용 DLOS RailLayout의 autoExpand 기본은 그대로이고 주문 상세만 끈다. 과거 1,670px 이상 자동 펼침 기록을 대체한다.
- [웹 PR #5089](https://github.com/Innvoaid/dentlink-client/pull/5089) `feat/v1.97.0-qa-2@17cb883fc` 푸시·본문 반영, Jira 기록 45808·Ready for Deploy 확인. 기존 코드에서 1,920px 최초 열림 재현 후 Jest 37·DLOS Vitest 1·타입·푸시 검사 통과, 기존 린트 경고 있음. 로컬 Chromium의 DLOS 모의 레일 1,190·1,669·1,670·1,920px에서 열기·접힘·초안·본문 폭·첨부 확인. E2E 가드 NO_IMPACT, 실데이터 E2E 미실행. 앱 #74는 추가 변경 없이 DL-17988 iPad까지 모의 대조했다. 아래 기기 비교 기록 참조.

## 2026-12-17 · 웹·앱 2차 QA 첫 점검

- **진행 방식** — 기존 작업 폴더와 각 릴리즈에서 분기한 2차 QA PR에 카드별 커밋을 푸시하고 목록을 갱신한다. 웹에서 앱 담당 세션 `01a272c6-d15c-7913-9406-bf76d60c7c51`과 조율하고 Jira·최종 보고를 합친다. 이번 주문 상세 QA에 필요한 앱 모의 기기 검증은 사용자 재확인 없이 진행한다. 소규모 수정마다 전체·실데이터 E2E는 반복하지 않는다. 병합·배포는 사용자 담당이다.
- **점검 일정** — 즉시 한 차례 확인 후 한국시간 12/17 13:00~17:00에 30분마다 총 9회, 17시가 마지막이다. 웹 대화 예약 `d4059f74-891a-40af-bcb8-21c90578528f`만 사용한다. 그 외에는 사용자 요청 때만 확인한다. DL-17321·DL-17290 직속 중 Frankie 담당 기공소 주문 상세·피드백만 처리한다. 최초 검색 46건에서 신규 3건, 관리자·다른 업무 제외. Jira 알림함 직접 조회는 지원되지 않아 배정과 활동, 카드 댓글을 대조했다. 웹·앱 Figma 모두 12/16 18:40 이후 새 댓글·답글이 없었다.
- **[웹 #5089](https://github.com/Innvoaid/dentlink-client/pull/5089)** — `feat/v1.97.0-qa-2@d2841c551` → `release/v1.97.0`. DL-17962 `a0c0d85e6` 포함. [DL-17993](https://innovaid.atlassian.net/browse/DL-17993?focusedCommentId=45806) 출고일 등록·편집과 배송·제작 일정의 공휴일을 DLOS Red/300으로 표시한다. 기존 선택 제한·희망일·다른 주문 일정 표시 유지. 기공소 국가·지역 휴일을 재사용하고 범위 밖 월은 해당 월만 조회한다. DLDS 기본값과 타 화면 유지. 웹 Jest 51건, DLOS Vitest 21건, 타입·푸시 검사 통과. 기존 린트 경고 있음. E2E 가드 NO_IMPACT, 실데이터 E2E 미실행.
- **[앱 #74](https://github.com/Innvoaid/dentlink-lab-app/pull/74)** — `feat/v1.1.1-qa-2@fe28c1c` → `release/v1.1.1`. [DL-17989](https://innovaid.atlassian.net/browse/DL-17989?focusedCommentId=45804) `d1ba1fc` 치과 의사 변경창에서 현재 의사 선택, 다른 사람을 선택해야 완료 활성화. 웹은 기존 동작 확인. DL-17993 `8687776` 공휴일 구분과 조회 범위 보완. 양 OS 모의 확인.
- **[DL-17988](https://innovaid.atlassian.net/browse/DL-17988?focusedCommentId=45807)** — 앱 `fe28c1c` 안드로이드에서 축소되는 제목·이름의 폭 반올림 보정, 첫 주문 안내는 남은 행 너비 사용. Android API 36 모의 800×1340, 160·200·213·220dpi와 글꼴 배율 100%·130%, iOS 모의 비교. Lenovo 실기기 및 실서버 미확인. 앱 Jest 130건 통과, 기존 타입 오류 24건 그대로. [웹 모의 렌더링](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/qa-1217) 800×1340 및 가로 방향의 제목·치과 의사·피드백 등 확인 범위에서는 글자 잘림이 재현되지 않아 웹 전용 보정은 하지 않았다.
- **[앱 모의 화면과 전후 비교](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17718-QA2)** — DL-17988은 160·200·220dpi에서 100%, 213dpi에서 130%로 비교했다. 축소 가능한 Android 주문 상세 글자에만 물리 0.25px의 폭을 더하고 바깥 여백으로 상쇄했다. DL-17989는 원복·재진입·미지정 및 다른 의사로 변경 시 모의 요청 1회를 확인했다. DL-17993은 등록·편집의 기존 공휴일과 조회 중인 달의 기공소 국가·지역 공휴일에 DLOS Red/300을 적용하고 양 OS에서 선택 차단·영업일·일정 점 겹침·12월과 1월 왕복을 확인했다. 기기 설정 복원 및 테스트용 기기·Metro 종료.
- **[DL-17988 iOS 추가 대조](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17718-QA2/DL-17988/iOS)** — iOS 26.5 기본 배율에서 기존 iPhone 17 Pro(402pt) 캡처와 새 iPad A16(820pt) 모의 주문으로 수정 전후를 비교했다. 제목·첫 주문 안내·짧고 긴 의사명이 온전히 표시됐고 각 4쌍의 본문 픽셀 차이는 0이었다. 재현은 Android 800×1340 일부 밀도에서만 확인했다. Android 폰(411dp)은 수정 후 상단 정상만 확인해 수정 전 발생 여부는 미확인이다. 공용 Typography는 시스템 폰트 자동 확대를 끈 상태다. 제품 추가 변경 없이 임시 기기와 Metro를 정리했다.
- **남은 건** — 위 4건은 Jira에 FE 처리 이력과 Ready for Deploy 확인. [DL-17978](https://innovaid.atlassian.net/browse/DL-17978?focusedCommentId=45766)은 완료 주문만 기본 펼침으로 할지와 취소 리메이크 예외에 대한 기획 답변 대기. 기존 댓글 보존. 연관 주문 피드백 펼침과 읽음은 별개다.

## 2026-12-17 · 웹 2차 QA 누적 시작

- [DL-17962 · 기록 45800](https://innovaid.atlassian.net/browse/DL-17962?focusedCommentId=45800) — 사용자가 CDN 이미지 교체를 확인했다. 기존 웹 작업 폴더에서 최신 `origin/release/v1.97.0@9a0f6731d` 기준으로 새 `feat/v1.97.0-qa-2` 생성. 첫 로컬 커밋 `a0c0d85e6`에서 FeedbackTutorialPopup.tsx의 기존 PNG 경로와 표시 크기는 유지하고 `?v=20261211`을 `?v=20261217`로 갱신했다.
- 튜토리얼 Jest 14건, 치과·기공소·관리자 웹 타입 검사와 단일 변경 대조 통과. Jira Ready for Deploy와 태그 없는 기록 확인. 원본 전파와 캐시 무효화는 인프라 담당으로 화면 반영 여부는 판단하지 않았다.
- 최초 체크포인트는 로컬 첫 커밋까지였다. 이후 같은 브랜치를 웹 #5089에 푸시했다.

## 2026-12-16 · 주문 상세 QA 배포와 다음 재개 조건

- **웹** — 사용자 병합 [#5084](https://github.com/Innvoaid/dentlink-client/pull/5084) `866d84036` → `release/v1.97.0@798badd11f`. [튜토리얼 #5082](https://github.com/Innvoaid/dentlink-client/pull/5082)도 포함한다. 사용자가 웹 배포까지 완료했다고 알렸다. 별도 배포 실행이나 서버 결과 조회는 하지 않았다. 링크톡 스티키는 로컬 stash `3191cb83d`에 유지한다.
- **기공소앱** — 사용자 병합 [#72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) `a373fa6` → `release/v1.1.1@f385e20`. 앞서 합쳐진 대시보드 #73도 포함한다. 같은 앱 작업 폴더의 릴리즈 병합본에서 스테이징 iOS v90·Android v89 활성화를 먼저 확인한 뒤 개발 iOS v59·Android v58 게시 및 활성화를 확인했다. 각 1.1.1 필수 업데이트, 100%, Slack 알림 생략. 운영 배포와 실기기 수신 확인은 하지 않았다.
- **검증** — 이전 개발 배포본 `df2cdf3` 이후 네이티브·의존성 변경 없음. 앱 병합본의 주문 상세·딥링크 Jest 22개 묶음 297건과 diff 검사 통과. 새 QA에서는 희망일이 지난 실물 주문의 제작 시작과 출고일 재선택, 피드백 알림 진입을 우선 확인한다.
- **Jira** — 본인 담당 주문 상세 27건만 Ready for Deploy에서 READY FOR QA로 전환 후 재조회했다. DL-17321 하위 24건, DL-17290 하위 3건(DL-17955·17961·17968)이다. 튜토리얼 DL-17920·17924와 앱 DL-17982 포함. 댓글, 상위, 관리자, 기존 완료 및 진행 중 항목은 변경하지 않았다.
- **진행 중 2건** — [DL-17962](https://innovaid.atlassian.net/browse/DL-17962?focusedCommentId=45778)는 사용자 개발·운영 CDN 안내 이미지 교체 확인 후에만 웹 FeedbackTutorialPopup.tsx의 기존 `?v=20261211` 숫자를 갱신·검증한다. [DL-17978](https://innovaid.atlassian.net/browse/DL-17978?focusedCommentId=45766)은 현재 주문 피드백을 완료 주문에만 기본으로 펼칠지, 취소 리메이크는 계속 펼칠지 기획 답변 대기. 그전까지 웹·앱은 현재 주문 피드백이 있으면 펼친다. 연관 주문의 NEW·CANCELED 조건과 읽음 처리는 별개다. 기존 본인 태그·댓글 유지.
- **다음 시작점** — 추가 QA 요청까지 대기한다. 자동 점검 없음. 두 누적 PR 모두 병합됐으므로 기존 작업 폴더에서 각 최신 릴리즈와 열려 있는 QA PR을 확인하고 후속 QA 브랜치를 준비한다. 병합된 브랜치에는 누적하지 않는다.

## 기공소앱 QA 재개 지점

- **12/16 마감** — [병합·배포 내역과 진행 중인 두 건](#2026-12-16--주문-상세-qa-배포와-다음-재개-조건) 참조. 아래는 PR 병합 전 이력이다.

- **이전 작업 경로** — `~/Repository/worktrees/dentlink-lab-app-dl-17718`에서 `feat/v1.1.1-qa@a373fa6`로 #72를 준비했다. 배포 후 같은 작업 폴더는 `release/v1.1.1@f385e20`이다.
- **이 프로젝트의 기기 검증 지침 (2026-12-16 사용자 확정)** — DL-17718 기공소앱 주문 상세와 연관 피드백 QA에서는 앞으로 iOS 시뮬레이터와 Android 에뮬레이터의 백그라운드 모의 검증을 매번 재승인받지 않고 진행한다. 사용자 화면·포커스와 기기 설정을 유지한다. 실제 알림 발송·서버 저장·읽음·사용자 화면 제어는 이번 승인에 포함되지 않는다. 다른 프로젝트에는 적용하지 않는다.
- **이번 누적 QA의 단위 검사** — 사용자가 이번 주문 상세 QA에 필요한 단위 테스트를 명시적으로 허용했다. 관련 검사 추가·수정은 이 범위에서 재질문 없이 진행한다. 검사를 삭제하거나 약화하지 않는다. 작은 QA마다 전체·E2E를 반복하지 말고 위험도에 맞춰 검증하며 필요한 종합 검증은 모인 뒤 검토한다.
- **[DL-17982 · 45789](https://innovaid.atlassian.net/browse/DL-17982?focusedCommentId=45789) 실물 제작 대기 → 제작 중 · `3c69239`** — 사용자 승인으로 현재 웹에 맞췄다. 과거 기존 출고 예정일(progressEndDate) 월까지 표시 범위를 넓혔다. 이전에는 목록이 이번 달부터라 8/26이 있어도 12월을 열었다. 과거일은 잠금과 오류 즉시 표시, 월 이동 및 미래 영업일 선택은 유지한다. 지연 확인에서 ‘출고 예정일 변경’으로 돌아오면 기존 날짜뿐 아니라 다른 늦은 날짜도 진행·재조회·클릭 집계를 막는다. 재진입 시 날짜는 유지하고 이전 희망일 경고를 지운다. 직접 늦은 날짜를 고르면 기존 13px 경고를 스크롤 밖 버튼 위에 표시한다. 최초 선택과 ‘현재 날짜로 계속’, 기존 휴무·날짜 비교·저장 정책은 유지했다. [기존 달력](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=178-16853)·[지연창](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=382-25326) 대조. 경고 고정 위치는 사용자 요청을 반영한 앱 배치다. 기존 사용자 답변 [45783](https://innovaid.atlassian.net/browse/DL-17982?focusedCommentId=45783)은 그대로 두고, 사용자가 삭제한 45777 복원·중복 태그 금지.
- **[DL-17982 앱 모의 확인](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17982-followup)** — iOS 26.5·Android API 36에서 수정 전에는 8/31 희망일 기준 지연 안내 후 12/17→12/18 진행 가능 및 경고 가림을 재현했다. 수정 후 8월 과거일 잠금, 다음 달 4회로 12월 진입, 17일 경고+진행 → 지연창 → 변경 직후 17일 경고 없이 비활성, 18일 다시 선택하면 경고+비활성. 중복 조회와 상태 변경 요청 없음. 계속·이른 날짜 재선택·정상 배송은 각각 모의 상태 변경 1회 확인. 경고 시점 최종 보완 뒤 해당 재선택 흐름은 양 OS에서 다시 검증했다. 실주문 전체 차단 정책은 추가하지 않았다. 원 제보 실주문 재현 여부는 미확인이다.
- **[DL-17982 · 45792](https://innovaid.atlassian.net/browse/DL-17982?focusedCommentId=45792) 앱 회귀 검사 · `a373fa6`** — 사용자가 직접 회신한 뒤 후속 요청에 따라 웹 세션에서 Ready for Deploy로 상태만 갱신했다. 12/16 기준 출고 예정 8/26·희망 배송 8/31이 모두 지난 실물 주문으로 상태 변경 시트와 지연 안내 버튼을 검사했다. 과거일은 진행 불가, 12/17 첫 선택은 경고 후 진행 가능. 계속하면 17일로 제작 시작 요청 1회, 변경 후 18일을 선택하면 경고와 함께 추가 조회·저장·클릭 집계를 차단한다. 기존 희망일 전 정상 재선택 검사 유지. 앱 동작 추가 변경 없이 검사 2건만 PR #72에 누적했다. 서울 기준 관련 Jest 81건, 미국 서부 기준 해당 파일 8건과 ESLint·Prettier 통과. 기존 타입 오류 24건 동일. 양 OS 모의 화면 근거를 재사용했고 실서버 호출·병합·배포는 하지 않았다.
- **[DL-17984 · 45784](https://innovaid.atlassian.net/browse/DL-17984?focusedCommentId=45784) 배송·제작 정보 조회 달력 · `855789b` → `434892f`** — 기존 실물 한정을 해제했다. 배송은 희망 배송일, 디지털은 희망 완료일의 기존 wanted 마커와 동일한 월부터 열며 유효한 날짜가 없을 때만 이번 달을 쓴다. [양 OS 모의 화면](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17984-digital)에서 모두 8월 31일 점, 9월 이동 후 재진입 시 8월 복귀. 디지털에도 기존 시트 제목 ‘배송 정보’는 그대로다. 서울·미국 서부 각각 기존 배송 Jest 29건과 임시 React 검사 12건 통과. 실제 배송 조회 응답은 사용하지 않았다.
- **12/16 후속 검증** — 상태 변경·배송 관련 Jest 79건(배송 29건 중복 포함), 변경 파일 ESLint·Prettier·diff 통과. 기존 타입 오류 24건 동일. 전용 Metro 모의 응답으로 검증하고 종료했다. 실서버·실기기·네이티브 재빌드·전체 E2E 미실행. PR #72 본문 갱신, 병합·배포 전. Jira·통합 보고는 웹 담당. 추가 예약과 점검 없음.
- **[DL-17981](https://innovaid.atlassian.net/browse/DL-17981) 상단 책임자 없음 · `a263431`** — [상단](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=520-3984)과 [선택 목록](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=512-2672)이 공통으로 쓰던 미지정 프로필의 안쪽 사람 아이콘 16px를 외곽 22px일 때만 12px로 변경했다. 상단 기본 프로필은 이미 12px. [양 OS 픽셀 비교](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17981)에서 상단 아이콘 외 영역과 32px/16px 선택 목록은 동일했다. 모의 데이터에 실제 사진 없음. 관련 Jest 41건 통과.
- **[DL-17980](https://innovaid.atlassian.net/browse/DL-17980) 치과 의사 변경 · `14c9c0c`** — 영상 32204처럼 검색 포커스만으로는 재현되지 않았다. 완료 버튼을 누르는 중 주문을 다시 조회하면 푸터가 재생성돼 터치가 끊기고, 저장 오류 안내가 시트 뒤로 가려지는 현상을 별도로 재현했다. OrderDetailDentistBottomSheet 안에서 완료 버튼을 목록 뒤에 고정하고 오류 안내를 시트 내부에 표시했다. iOS 키보드가 닫힐 때 시트 높이와 버튼 위치도 복구한다. [양 OS 모의 화면](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17980)에서 미입력 선택·재조회 중 단일 저장 요청·실패 안내 후 재시도·재진입·긴 목록 확인. 관련 Jest 66건 통과. 제보 실기기 원인은 미확정이다. 수정 전 모의 화면 재로딩 중 iOS 개발 앱이 1회 종료됐고 최종 코드 재실행 후 재발하지 않았다.
- **[DL-17956 시안 보완](https://innovaid.atlassian.net/browse/DL-17956?focusedCommentId=45764) · `3e24f33`** — [598:28111](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=598-28111)에 맞춰 상태 변경 달력의 다른 주문 출고 예정일을 상단 주황 안내와 날짜·점으로 표시했다. CalendarDateCell의 기본 표시는 유지했다. 희망일과 겹치면 파란 날짜와 주황 점을 함께 쓰고 선택일·비활성일은 기존 숫자색을 유지한다. [양 OS 모의 확인](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17956-followup)에서 겹침·일정 없음·지연 응답·미국 날짜·월 이동·휴일과 연필 편집의 기존 표시 확인. 관련 Jest 78건 통과.
- **18시 회차** — iOS 26.5 시뮬레이터와 Android API 36 에뮬레이터에서 모의 응답을 사용했다. 실서버 변경·실기기·전체 E2E 없음. 건별 Jest는 중복 포함. 변경 파일 ESLint·Prettier·diff 검사 통과, 기존 타입 오류 24건 동일. #72 본문 갱신, 병합·배포 전.
- **[DL-17977](https://innovaid.atlassian.net/browse/DL-17977) 상단 현재 상태만 표시 · `de31505`** — 12/11 Figma 댓글과 [기존 카드](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=194-18574)에는 이전 단계가 있으나 신규 앱 QA 첨부 32203을 우선했다. OrderDetailHeaderSection에서 지난 단계 호출·체크·문구·구분 화살표만 제거했다. 현재 상태 매핑·점·색·상태 변경·다른 화면과 이력 계산 함수 및 기존 검사는 보존했다.
- **검증** — [모의 주문 전후](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17977) iOS 26.5·Android API 36에 375·320 폭 실제 상단 카드로 검토·디자인·제작 대기·제작·승인 대기·출고·실물 및 디지털 완료·보류·취소를 확인했다. 출고·완료 카드 높이 유지, 사유 노출, 승인 배너 콜백 확인. 관련 Jest 89건, 변경 파일 ESLint·Prettier·diff 통과, 타입 오류 기존 24건 동일. 실제 주문 변경·전체 E2E 없음. PR #72 본문 갱신, 병합·배포 대기. Jira는 웹 세션 담당.
- **[DL-17970 재확인](https://innovaid.atlassian.net/browse/DL-17970?focusedCommentId=45760)** — `f8f4dd3` 이후 승인 요청 입력부 변경 없음. 승인 대기 전환도 StatusChangeDesignUploadStep에서 CAD 입력 제거. 자동·수동은 기존 양 OS 캡처와 코드, 시술은 동일 입력부와 기존 테스트로 확인했다. 일반 파일·URL만 전송하며 새 코드 변경 없이 PR 설명 보완.
- **[DL-17974](https://innovaid.atlassian.net/browse/DL-17974) 추가금 선택 시트 · `cb8dec4`** — [앱 시안](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=595-27592) 및 [댓글](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=595-27592#2049081310)을 반영해 카테고리 선택·항목 선택을 분리했다. 선택 시 즉시 닫히고, 기존값은 보라색과 체크로 표시한다. 등록 폼을 유지하도록 CustomBottomSheetModal에 stackBehavior를 선택적으로 전달하고 추가금에서만 push 사용. 같은 카테고리는 입력 보존, 다른 카테고리 선택 시 기존 초기화 처리 유지. 항목 가격은 기존 보조 정보로 유지했다.
- **[DL-17975](https://innovaid.atlassian.net/browse/DL-17975) 직원 목록 · `c52a5ab`** — [시안](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=151-19344) 및 32198. 두 역할 모두 이름·책임자 없음은 16px Bold, 진행 중 건수는 13px Medium으로 맞췄다. 미선택 책임자 없음은 Mono/700. 책임자 없음 최상단과 직원 중 본인 우선, 실제 지정자 체크·저장 처리 유지.
- **[DL-17976](https://innovaid.atlassian.net/browse/DL-17976) 배송 조회 밑줄 · 기존 `59aeea3`** — 첨부 32199·32200과 DL-17947에서 이미 맞춘 코드를 대조했다. 두 OS에서 접힘·펼침 각각 캡처의 글자와 밑줄을 실측해 출고 완료 #8D6EFF, 배송 완료 #777777 일치 확인. 중복 변경하지 않았다.
- **세 건 검증** — [모의 화면과 첨부](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17974-76). iOS 26.5·Android API 36에서 선택·재선택·X·배경·아래 스와이프, 긴 이름·빈 목록·기타 직접 입력, 22개 목록 스크롤(높이 79.98%·79.92%), 담당자·책임자 선택 표시 확인. Android는 키보드 전환 후 사유 유지와 뒤로 가기도 확인했다. AVD 기본 1.0.5 Worklets 불일치로 읽기 전용 인스턴스에만 이 워크트리 1.1.1(12) 디버그 APK 사용. 모의 진입점과 기기·Metro 정리. 관련 Jest 50건, 변경 TSX ESLint·Prettier, diff 검사 통과. 타입 오류 기존 24건 동일. 실서버 요청·저장 및 전체 E2E 없음. PR #72 본문 갱신. Jira는 웹 담당, 병합·배포 대기.
- **[DL-17973](https://innovaid.atlassian.net/browse/DL-17973) 앱 추가금 이력 · `b2098ab`** — [이력](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=593-26701)과 [전체 패널](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=592-27322)에 맞춰 등록 버튼 위에 기본 접힘 카드 배치. 이전 회차만 회차명을 붙이고 승인·요청별 최근 리메이크부터 원주문 순으로 표시한다. 같은 회차는 서버 순서. 요청 수·거절 사유를 표시하며 이력은 읽기 전용이다. PVS 제외와 현재 회차 등록·삭제 정책 유지. 현재 미승인액은 [기존 카드](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=302-17164)와 전체 패널의 예시가 달라 기존 진한 색을 유지하고 이력에 회색 굵은 글씨 적용.
- **[DL-17970](https://innovaid.atlassian.net/browse/DL-17970) 앱 CAD 원본 · `f8f4dd3`** — [CAD 원본](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=412-45803)과 [파일 보기](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=324-52289) 대조. 주문 상세·리메이크 이력·승인 요청에서 CAD 원본 업로드 진입과 전용 쓰기 경로 제거. 기존 원본이 있는 경우만 파일명·치식·다운로드 제공. 일반 첨부와 디자인·시술 승인 요청의 파일·URL, 분석 이벤트는 유지.
- **두 건 검증** — iOS 26.5·Android API 36 모의 주문으로 [CAD](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17970) 파일 유무, 접기·펼치기, 다운로드 대상, 수동·자동 승인 입력 화면과 [이력](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17973) 유무·접기·펼치기, 현재 회차 동시 표시, 완료 상태, 긴 항목명·금액 및 스크롤 확인. 이력 접힘 높이 시안 51에 iOS 51pt, Android 약 51dp. 펼침은 4건 예시 시안 591에 각 약 589·594로 네이티브 렌더 차이를 기록하고 높이를 고정하지 않았다. Jest 6개 모음 110건, 변경 소스·테스트 ESLint·Prettier 및 diff 검사 통과. 전체 타입 검사 기존 오류 24건 유지. 실서버 승인·등록·삭제·파일 전송과 전체 E2E 미실행. 모의 진입점 제거 및 기기·Metro 종료. PR #72 두 건 본문과 head 확인. Jira 처리는 웹 세션 담당. 병합·배포 없음.
- **[DL-17968](https://innovaid.atlassian.net/browse/DL-17968) 피드백 최신순 · `0897bdd`** — Jira 첨부 32195에서 16:08 수정이 15:38 아래에 나왔다. 기존 응답 순서 유지에서 이번 QA에 따라 두 영역의 표시 순서만 변경했다. `getOrderDetailFeedbackView`에서 수정 시각 우선, 없거나 유효하지 않으면 작성 시각으로 최신순 표시. 같은 시각은 서버 순서, 둘 다 없으면 맨 뒤에 기존 순서. 서버 원본·연관 5건 선정·동일 주문 다건·집계·신규/읽음 정책은 유지한다. [앱 시안](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=373-21118)의 긴 사유와 일시 배치는 DL-17959 반영분을 확인했다. 추가 디자인 변경 없음.
- **DL-17968 검증** — [모의 화면 전후](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17968)에서 iOS 26.5·Android API 36 양쪽의 피드백 변환 함수와 실제 영역으로 재현 후 16:08 수정 → 15:50 작성 → 15:38 수정 확인. 현재 375와 연관 320 폭의 긴 키워드·본문, 연관 더보기와 접기 후 재펼침, N·NEW 해제와 일시 유지, 영역당 모의 읽음 1회 확인. 에뮬레이터 기본 1.0.5의 worklets 버전 불일치는 읽기 전용 실행에 이 워크트리의 1.1.1(12) 개발 APK를 임시 설치해 해결했다. 실기기·실제 주문·서버 미검증. Jest 3묶음 38건, ESLint·Prettier·diff 통과, 기존 타입 오류 24건 동일. 모의 파일·두 기기·Metro 정리. [누적 PR #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) 본문·head 확인, Jira는 웹 담당, 병합·배포 전.
- **[DL-17961](https://innovaid.atlassian.net/browse/DL-17961) 탭 이동 · `579a83d`** — [앱 고정 탭 시안](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=406-35884)대로 영역 제목을 탭 아래에 놓는다. 짧은 주문은 제품 요약과 의사 정보의 이동 한도가 같았다. 12/16 사용자 선택으로 직접 누를 때 부족한 높이만 임시로 채우고 위로 돌아오면 제거한다. 임시 여백 안에서 수동으로 움직일 때 추가 정보가 먼저 선택되는 현상도 보완했다. 기본 하단 간격과 알림 자동 이동은 유지한다.
- **DL-17961 검증** — iOS 26.5·Android API 36에서 실제 주문 상세 화면·고정 탭·스크롤에 모의 주문과 일부 대체 영역을 연결했다. [전후 화면](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17961)에서 제품 → 의사 → 피드백 → 배송 연속 이동, 추가 정보 자동 펼침·접기, 위로 복귀 후 기존 스크롤 끝(iOS 444, Android 407) 복구, 모의 알림 진입 시 탭 클릭 미집계를 확인했다. 관련 Jest 7묶음 75건, 변경 파일 ESLint·Prettier·diff 통과. 기존 타입 오류 24건 동일. 실제 푸시·실서버·실기기 미검증. 임시 파일, 기기와 Metro 정리. 이번 QA는 최신 앱 시안 기준으로 보며 단순 참고는 Jira에만 기록하고 사용자 판단이나 영향이 있는 차이는 별도로 공유한다.
- **[DL-17959](https://innovaid.atlassian.net/browse/DL-17959) 피드백 · `748145c`** — [앱 시안 373:21118](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=373-21118)의 6개 상태를 대조했다. 연관 주문번호가 있으면 첫 줄, 다음 평가·사유, 그 아래 일시·수정됨·NEW 순서다. 카드 간격 14, 헤더 간격 6, 사유 14, 안내 13, 주문번호와 링크 Neutral Cool 600. Good 요약·카드 배경과 사진 +n 테두리는 각각 시안대로 분리했다. 설명은 3줄이지만 그림·기존 정책의 2줄 더보기와 서버 기준 배지를 유지한다.
- **[DL-17960](https://innovaid.atlassian.net/browse/DL-17960) 메모 · `3650a72`** — iOS 작성·수정에서 입력 중 값을 매번 덮어쓰지 않고 초안을 초기값으로 받는다. 한글 자판에서 ‘ㅁㅔㅁㅗ’ 4자 재현 후 ‘메모’ 2자와 모의 등록값 일치를 확인했다. Android는 기존 입력 방식 유지.
- **검증** — iOS 26.5·Android API 36의 [모의 피드백](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17959) 폭 375/320에서 평가·주문번호·본문 유무, 사진, 긴 사유, 더보기, 접은 뒤 N·NEW 해제와 일시 유지를 확인했다. Android 375에서 안내가 두 줄로 감길 수 있다. [모의 메모](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17960)는 iOS 기존 글 수정, 줄바꿈, 지우기, 저장 성공·취소 초기화와 양쪽의 저장 실패 후 유지까지 확인했다. 관련 Jest 55건 통과. 실서버 저장·읽음 및 실기기 미실행.
- **[DL-17958](https://innovaid.atlassian.net/browse/DL-17958) 제작 완료일 · 263497c** — [앱 디지털 제작 완료](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=293-17222) 예시의 두 회색 점보다 Jira 첨부 32188과 요청을 우선했다. orderDetailDelivery.ts에서 디지털 완료 행(completed)도 [현재 단계](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=291-16863)를 사용한다. 요약과 같은 deliverySchedule.completedAt → order.completedAt을 진한 채운 점(mono800)과 굵은 글자(mono900)로 표시한다. 예정일 지남, 희망일 기준, 실제 날짜 미제공 시 행 생략 유지. orderDetailDeliveryDisplay.test.ts의 기존 1건 설명과 완료일 기대값만 변경했다.
- **DL-17958 검증** — 모의 주문을 실제 제작 정보 섹션에 연결해 iPhone 17 Pro·Android API 36에서 375 너비의 접기·펼치기·재펼침, 완료일 우선순위와 누락, 제작 전·실물 배송 완료를 확인했다. [화면 근거](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17958). 상태 계산 2,688건을 전후 비교해 96건은 해당 행만 변경, 나머지 2,592건은 동일했다. 배송 Jest 29건·변경 파일 ESLint·Prettier·diff 통과, 기존 타입 오류 24건 동일. 실제 주문·서버 접근 없음. 두 기기·Metro 종료 및 임시 파일 정리. 원격·PR 본문과 head 확인, 병합·배포 전. Jira는 웹 세션이 정리한다.
- **[DL-17956](https://innovaid.atlassian.net/browse/DL-17956) 달력 · 42830aa** — [상태 변경](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=178-16750)·[재입력](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=178-16853)·오류 180:17196, 340:17120 및 첨부 32187 대조. 주문 상세 상태 변경과 출고일 수정의 희망 배송일을 파란 굵은 글자(dlosBlue600, 16/24, 자간 -0.1)로 맞추고 상태 변경 선택 원은 기존 34 크기 SVG를 사용했다. 희망일이 선택·비활성과 겹치는 예시가 없어 해당 글자색과 기존 희망일 점을 유지했다. 동일 치과 타 주문의 출고 예정일은 기존 office-estimated-ship-dates 조회를 유지하고 상태 변경은 범례의 점, 수정은 별표를 유지했다. 비활성일에 점이 사라지던 문제를 고쳤다. 합배송 확정 판단 없음.
- **표시와 저장 구분** — 두 경로의 상단과 날짜 칸은 officeDeliveryRequestAt 우선, 없거나 해석되지 않으면 배송 일정의 turnaroundDate를 치과 국가 형식까지 해석해 표시한다. 선택·검증·저장은 기존 기준을 유지했다. 한국 시간대에 officeDeliveryRequestAt이 날짜만 ‘2026-12-22’로 오면 당일 상태 변경(검토 중 → 디자인 진행 중)은 UTC 해석으로 버튼 활성, 연필 수정은 비활성을 두 기기에서 확인했다. 기존 동작 차이를 웹 담당에 알렸다. 정책 변경 승인 전에는 표시 수정에 포함하지 않는다.
- **DL-17956 검증** — iPhone 17 Pro·Android API 36의 동일 Metro 8082에서 실제 시트·쿼리·서비스에 모의 주문·HTTP 응답을 연결했다. 두 경로의 선택/휴무일 겹침, 빈 응답, 미국식 대체 날짜, 9초 늦은 타 주문 표시, 상태 변경의 주말·휴일 터치 차단 및 희망일 초과 오류, Android 다음 달 전환을 확인했다. [모의 화면](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17956). 한국·미국 동서부 날짜 24개, 홈·밀링 등 공용 날짜 셀 기존 속성 768조합 비교, Jest 5묶음 79건, 변경 7파일 ESLint·Prettier 및 diff 통과. 기존 타입 오류 24건 동일. 전체 lint는 변경 밖 파일에서 오류 30,039건(ios·android 29,996건). 실제 저장·실서버 검증 없음. 모의 환경과 기기를 정리하고 원격·PR 본문 일치 확인, Jira는 웹 담당. 병합·배포 전.
- **[DL-17955](https://innovaid.atlassian.net/browse/DL-17955)** — [확정 기획](https://github.com/Innvoaid/dentlink-studio/pull/157)에 따라 `bf65f84`에서 인박스의 원본 `category=FEEDBACK`과 주문 링크의 `section=feedback`을 같은 진입으로 처리했다. 기존 tab 레일은 보존한다. 현재·연관 중 표시할 첫 내용과 본문 위치가 준비되면 고정 탭 아래에 한 번만 이동한다. 연관만 있어도 펼침·읽음 정책은 유지한다. 빈 응답·양쪽 실패·권한 없음이면 기본 화면, 직접 조작·이탈 시 자동 이동 중지. 자동 탭 클릭 집계 없음. 같은 주문의 일반/피드백 진입을 구분하고 쿼리 없는 Airbridge 재전달로 덮지 않는다.
- **발송 측 확인** — [12/16 백엔드 답변 45726](https://innovaid.atlassian.net/browse/DL-17955?focusedCommentId=45726)에서 푸시만 `?section=feedback` 추가, 인박스 링크 유지가 확인됐다. 기존 `bf65f84`가 양쪽을 구분한다. 개발·스테이징·운영 스킴의 일반/피드백 주문 경로 6건과 인박스 분기 코드를 대조했다. 실제 푸시 수신은 별도 QA다.
- **DL-17955 검증** — 관련 Jest 9묶음 101건 통과. 모의 인박스와 FCM·Notifee 5개 처리 경로 × 구분값 유무, 중복·소속·로그인 대기 점검. iPhone 17 Pro 및 Android Dentlink_API_36에서 동일 Metro 8082의 실제 주문 상세·탭·피드백에 모의 응답과 주변 영역을 연결해 재진입·지연·리메이크·연관만·일반·빈 응답·오류·타 기공소를 확인했다. Android에서 직접 스크롤·탭 우선까지 확인했다. [모의 화면 캡처](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17955). 실제 OS 푸시 발송·서버 쓰기 없음. 기기와 Metro 종료, 작업 폴더에서 임시 파일 제거. 타입 오류 24건은 전후 출력 동일, ESLint 오류 0·기존 경고 3건. 앱 PR #72 본문과 원격 SHA 확인. 병합·배포 전.
- **[DL-17947](https://innovaid.atlassian.net/browse/DL-17947)** — `59aeea3`에서 OrderDetailDeliverySection만 변경. 첨부 32176에는 트럭이 있으나 앱 [출고 완료](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=234-28534)·[배송 완료](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=234-28587)의 접힘·펼침 네 시안은 글자 링크만 사용한다. 출고 완료는 Primary/600, 배송 완료는 Mono/700으로 글자·밑줄을 맞췄다. [일정 행](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=291-16863)의 지난 날짜와 예정 날짜 점을 배송·제작 공통으로 Mono/500에 맞췄다. 날짜·노출·탭 처리 유지.
- **DL-17947 검증** — 배송 Jest 29건 및 ESLint·Prettier·diff 검사 통과. 모의 렌더로 완료 상태 2종의 접힘·펼침과 운송장 선택, 실적일 및 누락 시 대시, 조회 대상 없는 12개 조합, 이전 배송·선발급·리메이크 승인 대기·PVS·디지털을 확인했다. 실제 기기, 운송사 연동 미실행. 앱 세션은 Jira를 변경하지 않으며 웹 세션이 정리한다.
- **[DL-17936](https://innovaid.atlassian.net/browse/DL-17936?focusedCommentId=45708)** — 디자이너 답변과 첨부 32175에 따라 `12c5bae`에서 실물 리메이크(`isRemake` 또는 `remakeCount > 0`) 승인 대기 중에만 주문의 출고 예정일·남은/지난 일수·날짜 또는 미정을 표시한다. 원주문 출고·배송 완료 정보가 요약·일정·달력 마커를 덮지 않는다. 회차를 추정하지 않고 발급된 운송장은 이전 배송 조회에 유지한다.
- **DL-17936 검증** — 배송 Jest 29건 통과. 대상 72개 조합을 확인했고 그 외 1,656개 조합은 수정 전과 결과가 일치했다. 모의 렌더에서 접기·펼치기, 운송장 로딩 후 일정 유지, 이전 배송 선택과 조회 링크 호출, 제작 중 선발급·배송 완료·PVS를 확인했다. ESLint·Prettier·diff 검사 통과. 기기와 실제 운송사 조회는 미실행. Jira는 웹 세션에서 양쪽 결과를 정리했다.
- **[DL-17944](https://innovaid.atlassian.net/browse/DL-17944)** — [앱 기본 카드](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=376-21391)의 본문은 회색이며 별도 거절 예시가 없다. 디자이너의 웹·앱 공통 요청과 첨부 32171에 따라 OrderDetailTimelineEntryItem의 `REJECT_RESULT` 카드 본문에만 DLOS Red/100(`#FFF2ED`)을 적용했다. 나머지는 Mono/200(`#F5F5F5`) 그대로다.
- **DL-17944 검증** — 타임라인 설명 파서 Jest 4건 통과. 임시 인메모리 렌더로 상태 5종(미지정 포함) × 연결선 유무 × 첨부 유무 20건의 변경 전후 결과와 첨부 콜백을 비교했다. 거절 본문 배경만 바뀌었다. 변경 파일 ESLint·Prettier 및 diff 검사 통과. 별도 테스트 파일을 추가하지 않았고, 시뮬레이터·에뮬레이터·실기기·전체 회귀는 실행하지 않았다. 앱 PR 생성 시 공통 카드에 웹 댓글이 없어 Jira 정리는 웹 담당 세션에 맡겼다.

## 2026-12-15 · DL-17718 기공소앱 배정 문구 후속 수정 및 CodePush

- 사용자가 기공소앱만 수정·병합하고 스테이징 → 개발 순으로 양 OS에 배포하도록 승인했다. [PR #71](https://github.com/Innvoaid/dentlink-lab-app/pull/71)은 기존 작업 폴더에서 #70 병합본 `fa2ee49` 기준으로 만든 `feat/DL-17718-assignee-copy@423821c` 한 커밋이다. `release/v1.1.1@df2cdf3` 스쿼시 병합 후 검증본과 파일 일치, 원격·로컬 릴리즈 일치 확인.
- 기공소앱 주문 상세에서 일반·리메이크 모두 ‘담당자 변경’ 또는 ‘책임자 변경’과 ‘변경된 ○○는 해당 주문에만 적용됩니다.’를 표시한다. OrderDetailAssigneeBottomSheet와 한·영 번역 및 레지스트리 4개 파일만 변경했다. 현재 회차 선택과 저장, 권한은 그대로다. 웹과 치과앱은 변경하지 않았다.
- Jest 21묶음 267건, 변경 파일 ESLint, 한·영 번역 결과, diff 확인 통과. 타입 검사는 삭제한 번역 4줄의 위치 차이를 보정하면 기준과 같은 오류 24건이다. 기기에서 변경 문구나 실제 주문 배정은 새로 검증하지 않았다.
- 1.1.1 필수 CodePush를 알림 없이 순차 배포했다. Staging iOS v88·Android v87, Development iOS v58·Android v57 모두 Revopush 설명의 df2cdf3 일치와 활성 100% 확인. 새 바이너리·상용 배포는 없다. [DL-17718 댓글](https://innovaid.atlassian.net/browse/DL-17718?focusedCommentId=45673)에 결과를 남기고 완료 상태는 유지했다.
- 재개 위치는 `~/Repository/worktrees/dentlink-lab-app-dl-17718`의 `release/v1.1.1`. 사용자가 이번 문구 수정 반영을 확인했다. 확인한 환경·OS는 특정하지 않았다. 정식 QA는 별도이며 사용자가 결과를 알려줄 때까지 추가 작업·모니터링 없이 대기한다. 다음 QA 수정도 이 폴더에서 해당 릴리즈의 최신 원격 커밋을 기준으로 별도 브랜치를 만든다.

## 2026-12-15 · 기공소 주문 상세 리메이크 담당자·책임자 문구 조사

- 사용자가 같은 주문을 비교해 발견했다. Figma 웹 [담당자](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=593-39940)·[책임자](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1627-8362), 앱 [담당자](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=428-49028)·[책임자](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=512-2690)의 제목은 역할명 + 변경, 하단은 ‘변경된 ○○는 해당 주문에만 적용됩니다.’이다. 두 주문 페이지의 텍스트와 관련 댓글·Jira에서 앱에만 회차·원주문 안내를 넣는 결정은 확인되지 않았다.
- 웹 `c84ea0453`의 OrderAssigneeBar → MemberPicker(DLOS ActionMenu)는 일반 제목·안내를 쓴다. 기공소앱 `fa2ee49`의 OrderDetailAssigneeBottomSheet → OrderDetailHeaderSheetTitle은 현재 회차와 일치하는 리메이크 이력이 있으면 역할별로 회차 제목과 원주문 불변 안내를 쓴다. 양쪽은 같은 주문 ID 및 역할별 직원 변경 API를 쓴다. 이력에서 선택한 과거 회차와 구분한다.
- 담당자 회차 제목·안내는 개편 전 웹 `63be5b99e`의 공통 모달에서 앱 `3f03a14`로 이어졌다. 책임자 전용 회차 문구는 개편 중 웹 `7da30f26d`의 확인 모달에서 앱 `5608dc3`으로 옮겼다. 웹은 `eff2ee0a7`에서 새 화면의 확인 모달을 빼면서 일반 드롭다운만 남았다. 기존 WebView용 모달은 별도다.
- 시안 기준 권고는 앱의 두 역할 제목·안내를 웹과 맞추고 배정 동작은 유지하는 것이다. 변경 승인 전이다. 시안과 소스 이력을 대조했고 실주문 변경·제품 코드 수정·배포는 하지 않았다.

## 2026-12-15 · DL-17718 기공소앱 PR #70 병합 및 스테이징·개발 CodePush 완료

- **배포 기준** — [PR #70](https://github.com/Innvoaid/dentlink-lab-app/pull/70)이 16:59 KST에 `release/v1.1.1@fa2ee49`로 스쿼시 병합됐다. 기존 `~/Repository/worktrees/dentlink-lab-app-dl-17718`을 해당 릴리즈로 전환해 원격과 일치시켰다. 검증한 `feat/DL-17718@12f9f6b`와 파일 내용이 같고 작업 트리는 깨끗하다. 지난 배포 `64c1108` 이후 [홈 개편 #69](https://github.com/Innvoaid/dentlink-lab-app/pull/69)와 주문 상세 후속 #70을 포함하며 변경 125개 파일은 모두 src 아래다. 앱 패키지와 양쪽 네이티브 버전은 1.1.1이다.
- **실행과 검증** — 사용자 요청 순서대로 `yarn codepush-force:staging --mute` 완료 및 확인 후 `yarn codepush-force:dev --mute`를 실행했다. 두 명령 모두 iOS 다음 Android 순으로 성공했다. Revopush에서 네 건 모두 1.1.1 대상 필수 업데이트, 활성 100%, 설명의 릴리즈와 커밋 일치를 확인했다. Slack 발송, 상용 배포, 신규 바이너리 배포는 없었다.

| 환경 | iOS 배포 시각(KST)·라벨 | Android 배포 시각(KST)·라벨 |
| --- | --- | --- |
| Staging | 17:01 v87 | 17:02 v86 |
| Development | 17:03 v57 | 17:04 v56 |

- **검증 범위** — 관련 Jest 267건과 앞선 두 기기 모의 주문 화면 검증을 재사용했다. 릴리즈 통합 검증에서 전체 Jest 중 기존 앱 초기화 실패 1묶음과 기준 타입 오류 24건이 남아 있다. 오늘 배포한 번들의 실기기 수신이나 서버 데이터 변경은 확인하지 않았다. 12/14 사용자 실행 확인은 이전 배포분이다.
- **남은 일** — 사용자 QA 대기. 프로필 버전, 홈에서 주문 상세 진입·복귀, 현재·연관 피드백의 읽음과 더보기, 리메이크 배정 변경 및 원주문 표시 원복, 이전 회차 추가금 이력을 우선 확인한다. 후속 수정 시에는 기존 워크트리에서 최신 `origin/release/v1.1.1`을 기점으로 새 QA 작업 브랜치를 만들고 같은 릴리즈로 PR을 보낸다. 승인 전 추가 배포·모니터링은 하지 않는다.

## 기공소 웹 QA 재개 지점

- **12/16 마감** — #5082·#5084 병합, 웹 배포는 사용자 완료 확인. [진행 중인 두 건](#2026-12-16--주문-상세-qa-배포와-다음-재개-조건)부터 확인한다.

### 사용자 직접 처리 · 완료

- 12/17 [DL-17962](https://innovaid.atlassian.net/browse/DL-17962?focusedCommentId=45800) CDN 교체 및 FE 캐시 버전 갱신 완료. 배포 준비 브랜치는 `feat/v1.97.0-qa-2`다. 재태그하지 않는다.

### 2026-12-16 · 19:39 웹·앱 누적 QA 병합 전 점검

- **[웹 #5084](https://github.com/Innvoaid/dentlink-client/pull/5084)** — `feat/v1.97.0-qa@866d84036` → `release/v1.97.0`. GitHub verify 성공, 충돌 없음. 필수 리뷰 승인 전이라 REVIEW_REQUIRED·BLOCKED. 세미콜론 지적 2건은 해당 유틸 변경 제거와 Prettier semi=true 확인 후 근거를 남기고 해결했다. 미해결 0건. CodeRabbit은 84a43a326 이후 10커밋 자동 일시정지 상태이며 사용자 지시로 재개하지 않았다.
- **[앱 #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72)** — `feat/v1.1.1-qa@a373fa6` → `release/v1.1.1`. GitHub CLEAN, 충돌·미해결 리뷰 없음. CodeRabbit 실행 기록은 없다. 양쪽 모두 최종 푸시·본문 확인, 사용자가 병합 및 배포한다. 자동 리뷰 진행 중인 PR이 없어 추가 모니터링하지 않는다.
- **검증 범위** — 두 PR에서 바뀐 테스트 파일을 모아 최종 실행했다. 웹 Lab Jest 105건·공용 달력 Vitest 6건, 앱 Jest 101건 통과. 앱 별도 타입 검사 기존 오류 24건은 이전 기록 참조. 이번에 통합 E2E나 실주문 저장은 실행하지 않았다.
- **최종 상태** — 사용자 후속 요청으로 [DL-17982](https://innovaid.atlassian.net/browse/DL-17982?focusedCommentId=45792)의 앱 수정·회귀 검사 반영을 확인하고 Ready for Deploy로 변경했다. 사용자 답글 포함 기존 댓글 4건 유지. 두 상위 직속 본인 담당 43건 중 진행 중은 2건이다. [DL-17978](https://innovaid.atlassian.net/browse/DL-17978?focusedCommentId=45766)은 완료 주문만 기본 펼침과 취소 리메이크 예외에 대한 기획 답변 대기, [DL-17962](https://innovaid.atlassian.net/browse/DL-17962?focusedCommentId=45778)는 사용자 CDN 교체 후 캐시 버전 반영 대기다. [DL-17956](https://innovaid.atlassian.net/browse/DL-17956?focusedCommentId=45788) 휴일 표시 추가 여부는 사용자가 이미 답변했다.
- **재발 방지** — DL-17982는 최초 날짜 선택만 비교해 첫 화면 및 재선택 차이를 놓쳤고, 수정 후에도 별도 정책을 질문 대상으로 남겨 지연됐다. 공통 지침 7636c01에 기존 기능을 먼저 확인하고 제보와 같은 날짜 관계·경고·재선택·요청을 대조하는 기준을 반영했다. 정책 변경이 필요하지 않으면 같은 질문을 반복하지 않는다.

### 2026-12-16 · 19시 이후 일정 조회와 제작 시작 달력 후속

- **[DL-17982 · 45789](https://innovaid.atlassian.net/browse/DL-17982?focusedCommentId=45789)** — 사용자 답변 45783에 대한 미미님의 추가 설명은 희망 배송일이 지난 주문에서 제작 대기 → 제작 중으로 바꿀 때 웹은 날짜 선택이 불가능해 보이고 앱은 가능하다는 제보다. 첨부 32206은 출고 예정일 8/26, 희망 배송일 8/31, 표시 월 8월이다. 첫 달을 정하는 값은 기존 출고 예정일이다. 개편 전부터 웹은 지난 날짜를 막고, 최초 제작 시작에서는 희망일을 경과해도 이후 영업일로 바꿔서 진행할 수 있다. 주문 전체의 상태 변경을 막는 규칙은 없다. 앱에 새 차단 정책을 넣지 않는다. 추가 정책 요청 시 사용자와 양쪽 공통 기준을 먼저 확인한다.
- **웹 확인** — 실제 상태 변경 모달과 모의 응답으로 일시 구성한 4개 검사 통과. 12/16 기준 8월 전체 비활성, 4번 월 이동해 12/17 선택, 경고 및 변경 가능, 지연 시 두 선택지 표시, 현재 날짜로 계속하면 제작 시작 요청. 출고 예정일 변경으로 돌아오면 경고를 지우고 같은 날짜 및 재선택한 12/18도 차단한다. 정상·조회 실패 경로도 모의 요청 확인. 개편 전 코드와 과거 날짜 제한·월 전환·최초 진행 조건도 대조했다. 웹의 해당 로직은 변경하지 않았다. 영구 테스트 파일 추가, 실주문 변경, 실서버 저장 없음.
- **[앱 #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) · `3c69239`** — iOS·Android 모의 주문에서 과거 월로 열기, 미래 월 이동, 첫 선택, 지연 후 계속·재선택까지 확인했다. 앱의 경고는 스크롤 아래에 가리지 않도록 버튼 위에 고정했다. 위 앱 QA 기록에 검증 범위와 차이를 남겼다. [작업 기록 45791](https://innovaid.atlassian.net/browse/DL-17982?focusedCommentId=45791)만 남겼고 [45789](https://innovaid.atlassian.net/browse/DL-17982?focusedCommentId=45789)의 사용자 태그와 본인 댓글을 유지했다. 제보 범위는 기존 웹을 기준으로 신규 앱 동작을 맞추는 것이다. 확인된 차이를 수정하고 Ready for Deploy로 전환한 뒤 사용자가 직접 진행 중으로 바꾸고 [45792](https://innovaid.atlassian.net/browse/DL-17982?focusedCommentId=45792)를 남겼다. FE 조치는 완료했고 정책 결정을 기다리지 않는다. 사용자 상태·댓글 유지, 대리 회신·추가 댓글·멘션 금지. 두 누적 PR의 브랜치·본문·원격 커밋 및 충돌 없음 확인. 사용자 병합·배포 전.
- **같은 주문 조건 검증** — 웹 임시 모의 검사 4건에서 제보의 8/26 출고 예정일, 8/31 희망 배송일을 유지하고 12/17 선택 후 현재 날짜로 계속 시 해당 출고일로 제작 시작 요청이 한 번만 발생함을 확인했다. 기존 과거 날짜로는 요청이 없고, 지연 후 12/18 재선택 시에도 추가 조회·제작 요청 없음. 앱 PR #72에 동일 조건의 회귀 검사도 추가했다. 실주문 저장은 하지 않았다.
- **[DL-17982 기존 웹 기준 재확인](https://innovaid.atlassian.net/browse/DL-17125)** — 당시 웹 요청은 기존 과거 출고일을 그대로 쓰지 못하게 하고 오늘부터 유효한 영업일로 바꾸면 진행하게 한다. [스테이징 웹 af6dbab77](https://github.com/Innvoaid/dentlink-client/actions/runs/49676904067)은 8월을 열지만 앱 릴리즈 df2cdf3·b8af563은 지난 달이 목록에 없어 이번 달로 대체한다. 디자이너 기기의 실제 버전은 미확인이다. 앱 #72 수정 전 제보와 수정 후 동작을 구분한다. 최초 경고의 ‘이전으로 설정해야 합니다’ 문구는 양쪽 모두 진행 가능 동작과 어긋나 보일 수 있다. 신규 앱은 기존 웹의 확정 동작을 따르고, 차이가 설명되지 않으면 화면·문구와 실제 요청을 먼저 비교한다.
- **반대 방향의 예외** — 별도 임시 웹 모달 검사 5건으로 과거 8월에서 당일 12/16로 이동해 지연 안내를 확인했다. 출고 예정일이 비었거나 저장된 주말·휴일이 기본값이거나 휴일 응답 전에도 웹은 조건에 따라 진행할 수 있다. 배송 예상일 조회 성공을 모의하면 제작 시작 요청까지 나갔다. 앱은 해당 조건을 막는다. 새 날짜를 고르는 동작과 구분한다. 실제 서버 허용 여부 미확인. 기존 웹 검증 누락을 앱에 복제하지 않고 웹 보완은 이 카드와 별도로 둔다.
- **[DL-17984 · 45790](https://innovaid.atlassian.net/browse/DL-17984?focusedCommentId=45790)** — [웹 #5084](https://github.com/Innvoaid/dentlink-client/pull/5084) `866d84036`, [앱 #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) `434892f`. 조회 전용 달력은 실물 희망 배송일과 디지털 희망 완료일 모두 기존 희망일 표시와 같은 달부터 연다. 유효한 희망일이 없으면 이번 달. 웹의 디지털 주문 검사 2건은 수정 전 실패 확인 후 포함 28건 통과. 변경 파일 lint·형식·타입·E2E 영향 가드 통과, 실제 E2E 미실행. 사용자 댓글 보존, Jira Ready for Deploy 유지.
- **[DL-17956 · 45786](https://innovaid.atlassian.net/browse/DL-17956?focusedCommentId=45786)** — 앱 상태 변경 달력의 휴일 비활성 색상에 대한 검토와 사용자 회신 초안만 전달했다. 웹 DLDS는 휴일 빨강, 앱 DLOS는 선택 불가 날짜가 회색이다. 웹·앱 휴일 요청은 기공소 소재지 PUBLIC·REGIONAL이며 LAB은 명시적으로 요청하지 않는다. 실제 응답에 개별 기공소 휴무일이 포함되는지는 확인되지 않았다. 신규 정책·시안 확정 전 댓글·코드를 추가하지 않는다.
- **재사용 기준** — 화면 이름으로 실물·디지털의 적용 범위를 단정하지 않는다. 달력은 첫 달을 정하는 값, 이동 가능 범위, 날짜별 선택, 최초 진행, 지연 안내에서 돌아온 뒤 경고와 버튼, 재시도 요청을 독립적으로 비교한다. 최초 제보가 보인 이유와 정책 변경 필요성을 분리한다.

### 2026-12-16 · DL-17984 디지털 희망일 후속 검토 당시

- [디자이너 댓글 45784](https://innovaid.atlassian.net/browse/DL-17984?focusedCommentId=45784)와 [사용자 답변 45785](https://innovaid.atlassian.net/browse/DL-17984?focusedCommentId=45785) 확인. 본문에 실물 한정 근거가 없었는데 배송 정보라는 이름만 보고 실물에만 첫 달을 적용했다. 웹과 앱 모두 디지털 희망 완료일에도 실물 희망 배송일과 동일한 turnaroundDate 또는 officeDeliveryRequestAt을 사용하고 마커를 그린다. 첫 달만 디지털에서 기본값인 이번 달로 남는다. 기존 45782는 당시 구현 설명이며 디지털 예외에 대한 정책 합의가 아니다.
- **검토 의견** — 양쪽 모두 조회 달력의 희망일 마커가 속한 월로 열고 유효한 희망일이 없을 때만 이번 달을 쓴다. 상태 변경·편집 달력은 제외한다. 승인되면 웹 OrderDelivery의 digital 분기와 해당 테스트, 앱 OrderDetailDeliverySection의 isShippable 분기와 검증을 함께 갱신한다. 현재는 검토만 요청받아 코드·기존 PR·Jira(Ready for Deploy) 유지, 사용자 회신 중복 금지.

### 2026-12-16 · DL-17982 비교 범위 정정 당시

- **재선택 차이** — 지연 응답 시 양쪽에 출고 예정일 변경·현재 날짜로 계속 선택지가 있다. 웹은 날짜 입력란 아래, 앱은 펼쳐진 달력 아래에 경고가 있어 스크롤 영역에서 가려질 수 있다. 사용자 요청으로 버튼·안내·재선택 경로도 비교했다. 8/31 희망일, 12/16 기준 12/17 첫 선택은 양쪽 진행 가능. 지연 창에서 출고 예정일 변경 후 12/17 그대로면 양쪽 비활성. 12/18로 변경 시 웹은 IN_PROGRESS 검증으로 비활성, 앱은 제작 전환을 유지해 활성이다. 기존 코드에서 버튼 조건을 추출한 모의 검사로 확인했으며 실제 서버 응답으로 양쪽 팝업·저장을 확인하지 않았다. 최초 제보와 동일 원인인지는 미확정이다.
- **다음 검토** — 앱에서 경고를 쉽게 인지하도록 표시 위치를 검토하고, 재선택 버튼은 기존 웹과 비교해 별도로 검토한다. 미승인 변경 없음. 제품·Jira를 변경하지 않았다. 당시 확정한 QA 코드 웹 #5084와 앱 #72는 양쪽 원격·PR head와 일치, 튜토리얼 #5082 병합 확인.

### 2026-12-16 · 18:40 최종 점검 및 웹·앱 통합 마감

- **종료** — 사용자 최종 지시로 18:40이 마지막 회차다. 19시 예약은 삭제 확인했다. 앱 담당도 추가 점검 없이 대기한다. 다음 요청이 있을 때만 재개한다. 웹 세션이 앱 담당에게 작업을 전달하고 앱 결과와 PR을 확인해 Jira와 최종 보고를 한 번에 정리한다. 사용자에게 앱 세션을 다시 확인하도록 요청하지 않는다.
- **범위와 기준** — 상위 DL-17290·DL-17321의 직속 하위 94건 중 사용자 담당 43건. 18:40 신규 17984 마무리 후 Ready for Deploy 29, READY FOR QA 2, 완료 9이며 FE 기준 40건 처리다. 배포 여부와 구분한다. 진행 중 3건만 아래에 정리한다. 웹·앱 Figma 신규 댓글 없음. 임의로 웹 정렬 정책을 넓히지 않았다. 17968은 앱 제보와 구현 기준으로 처리 완료.
- **공통 Jira 지침** — 7fc8c66. QA와 개발 모두 에이전트의 첫 문장은 정확히 `-기록용- `과 코드 이력 또는 해결에 결정을 요하는 제약과 사용자 본인만의 실제 멘션으로 구분한다. 기존 이력은 완료된 개발 카드 포함 38개 카드의 71개 댓글에 접두사를 한 번씩 붙였다. 오늘 관리자 QA 기록 6건의 검증·배포 표현도 코드 이력으로 정리했다. 기존 멘션·사용자 수정·직접 작성한 45362를 보존했다. 45781·45782를 포함한 기록은 총 73건이고 중복 접두사나 멘션 혼용 없음.
- **남은 본인 태그** — [DL-17978 · 45766](https://innovaid.atlassian.net/browse/DL-17978?focusedCommentId=45766) 웹·앱에서 완료 주문만 피드백을 기본으로 열 때 취소 리메이크 예외 여부. DL-17982의 당시 태그는 사용자가 삭제하고 [45783](https://innovaid.atlassian.net/browse/DL-17982?focusedCommentId=45783)으로 회신했다. [DL-17962 · 45778](https://innovaid.atlassian.net/browse/DL-17962?focusedCommentId=45778) 사용자 개발·운영 CDN 교체 후 웹의 기존 캐시 버전 갱신. 재멘션하지 않는다.
- **반영 확인** — [DL-17981 · 45781](https://innovaid.atlassian.net/browse/DL-17981?focusedCommentId=45781) 앱 상단 미지정 아이콘 a263431. [DL-17984 · 45782](https://innovaid.atlassian.net/browse/DL-17984?focusedCommentId=45782) 실물 배송 일정 조회 첫 달은 희망 배송일 마커 기준이며 재진입 시에도 동일하다. 희망일 누락·무효 및 디지털 제작 정보는 이번 달 유지, 출고일 선택·편집 불변. [웹 #5084](https://github.com/Innvoaid/dentlink-client/pull/5084) feat/v1.97.0-qa@dd4329383 → release/v1.97.0, [앱 #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) feat/v1.1.1-qa@855789b → release/v1.1.1. 양쪽 푸시와 본문, Jira Ready for Deploy 확인. 병합·배포는 사용자 담당.
- **검증** — 웹에서 수정 전 지난 주문의 두 날짜 경로가 실패했고 수정 후 배송 컴포넌트 Jest 21건, 변경 파일 검사, 전체 타입·푸시 훅 통과. 기존 lint 경고 있음. E2E 정적 영향 NO_IMPACT, 실서버 E2E 미실행. 앱 배송 Jest 29건과 서울·미국 서부 시간대 모의 검사 8가지, 기존 타입 오류 24건 유지. 이번 달력의 실기기·실주문 검증은 하지 않았다.

### 2026-12-16 · 18:20 QA 회차 및 오늘 Jira 이력 정리

- **공통 지침 최종본** — 4402333 및 남은 자동 점검에 반영했다. 이전 시각의 댓글·태그 지침은 이 기준으로 대체한다. 웹·앱 모두 승인된 범위의 사용자 담당 직속 하위만 쓴다. 코드를 어떻게 처리했는지 한두 문장으로만 기록한다. PR·배포 상태와 테스트 경과는 Jira에 쓰지 않는다. 결정 또는 직접 조치가 필요한 미해결 건만 Frankie 본인을 실제로 태그하고 마지막에 해당 링크만 모은다. 다른 사람의 멘션, 사용자의 회신·수정, 과거 논의는 건드리지 않는다.
- **직접 대조** — 당일 담당 웹·앱 하위 30건(18:27 앱 17981 재배정 포함). 완료 17717·17947도 누락된 코드 이력만 보완하고 완료 유지. 17920·17924 튜토리얼과 집계된 웹·앱 PR의 실제 코드에 맞춰 일반 이력을 정리했다. 17955 기존 사용자 검토 답변과 17956 사용자가 태그한 내용은 유지하고 각각 FE 구현 내용만 별도로 남겼다. 17956 앱 추가 시안은 #72 3e24f33 및 45776으로 확인했다. 두 파일의 Figma 새 댓글·답글은 없었다.
- **본인 태그 확인** — [DL-17978 · 45766](https://innovaid.atlassian.net/browse/DL-17978?focusedCommentId=45766) 웹·앱 현재 주문의 완료 한정 기본 펼침과 취소 리메이크 예외에 대한 기획 결정, [DL-17962 · 45778](https://innovaid.atlassian.net/browse/DL-17962?focusedCommentId=45778) 웹 이미지 CDN 업로드 대기. 둘 다 진행 중, 본인 계정만 멘션됨을 재조회했다. 직접 쓴 멘션은 새 요청이 아니다. 반복 태그 금지.
- **앱 후속 완료** — [DL-17980](https://innovaid.atlassian.net/browse/DL-17980?focusedCommentId=45780) 앱 #72 14c9c0c 원격·본문 일치. 주문 정보 갱신 중 터치가 끊기는 경우를 재현해 완료 버튼을 고정하고 실패 안내 위치를 바로잡았다. 단순 선택만으로 매번 발생하지는 않았다. iOS·Android 모의 검증, Jest 66건. 실제 서버 저장은 제외했다. 댓글 45780 및 Ready for Deploy 확인. 중복 처리하지 않는다.
- **앱 진행 중** — 17982 희망 배송일이 지난 주문 상태 변경, 17981 기본 프로필 아이콘 12px. 기존 앱 세션에 전달했다. 담당자 확인과 진행 중 전환 완료. 중복 전달하지 않고 #72 결과 확인 후 웹 세션이 각 카드에 FE 코드 이력과 상태를 반영한다. 17982는 웹 IN_PROGRESS와 IN_FABRICATION 검증 차이가 있어 제보 경로 기준으로 대조한다. 17983은 타 담당. 18:40 및 19:00 점검 후 자동화 종료.

### 2026-12-16 · 18:00 QA 회차

- **18:08 사용자 수정 확인** — [45723](https://innovaid.atlassian.net/browse/DL-17956?focusedCommentId=45723)에서 사용자가 확인 요청을 삭제하고 직접 태그했다. 새 시안 반영 약속은 사용자가 [45765](https://innovaid.atlassian.net/browse/DL-17956?focusedCommentId=45765)로 따로 회신했다. 앱 작업은 계속하며 이후에는 반영 결과만 남긴다. 기능이 어떻게 보이는지는 작업 기록에 포함할 수 있다. 독자에게 확인을 안내·요청하거나 진행을 약속하는 말은 분리한다. 오늘 작성분 28개 관련 카드, 사용자 계정 댓글 32건을 재확인했다. 배포 후 확인 가능 안내는 오늘 QA 9건과 원작업 DL-17717의 45688까지 10건이다. 이미 사용자 검토를 거친 DL-17955의 45719·45728과 구분한다. 직접 수정한 댓글·사용자 회신에는 손대지 않는다.
- **댓글 점검 정정** — 사용자가 지적한 [45723](https://innovaid.atlassian.net/browse/DL-17956?focusedCommentId=45723)의 끝 문장은 직접 확인 요청이다. 두 상위의 해당 주문 상세 QA 27건에 남아 있는 사용자 계정 댓글 30건을 다시 대조했다. 이전 9건의 배포 후 확인 가능 안내도 앞으로 생략한다. 과거 45728 회신, 45719 발송 링크 요청 및 사용자가 직접 작성·수정한 내용과 구분한다. 기존 댓글은 수정·삭제하지 않았다. 게시 전과 과거 검토 모두 문장별로 판별하도록 공통 지침과 남은 점검을 보완했다. 앱 달력 작업은 계속 진행한다.
- **[DL-17956 앱 추가 시안](https://innovaid.atlassian.net/browse/DL-17956?focusedCommentId=45764)** — [598:28111](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=598-28111) 실물과 앱 de31505를 대조했다. 다른 주문 출고 예정일 안내를 달력 위로 옮겨 주황 배경·점·문구로 표시하고 해당 일자에 주황 글자와 점을 함께 표시하는 후속이다. 앱에 있는 다른 주문 출고일 데이터로 가능하다. 기존 웹·앱 작업은 Ready for Deploy. Jira에서 다음 상태 READY FOR QA만 허용해 진행 중 복귀는 불가했다. 배포 전이라 QA 단계로 넘기지 않는다. 앱 결과 확인 후에만 새 내용 기록, 45723 중복 금지. 실제 답글은 작성하지 않는다.
- **[DL-17980](https://innovaid.atlassian.net/browse/DL-17980)** — 진행 중. 안드로이드 치과 의사 변경 검색창에 포커스만 준 뒤 의사 선택과 완료 무반응(32204)을 위 건과 함께 앱 세션에 전달했다. 앱 #72 커밋과 PR 본문·검증 확인 후 Jira 정리. 두 건 모두 중복 인계 금지.
- 양쪽 Figma 댓글과 답글 변동 없음. 위 시안은 Jira 멘션에서 확인했다. DL-17947은 완료, 17978 기획 답변 및 17962 사용자 업로드 대기 유지. 17981은 타 담당.

### 2026-12-16 · 17:52 Figma 점검 기준

- 오늘 19시 마지막 점검까지 Jira와 함께 [웹 주문 상세](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360)와 [기공소앱 주문 상세](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=8-43828) 양쪽 파일의 새 댓글·기존 스레드 답글을 읽는다. Jira 링크·멘션 유무와 무관하게 원댓글·위치·기존 조치를 대조한다. 담당 카드의 명확한 미반영은 누적 QA 절차를 따른다. 카드 연결이 불확실하면 임의로 Jira를 수정하지 않는다. Figma는 읽기 전용.
- 최초 대조 기준은 웹 파일 2048708189(홈, 별건), 주문 상세 2047105793(원주문 정보, 반영), 앱 [2049081310](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=595-27450#2049081310)이다. 앱 추가금 ‘항목 선택’ 제목은 DL-17974의 cb8dec4와 앱 #72 de31505에 반영 확인. 이미 처리한 건은 재보고·중복 댓글 없음.

### 2026-12-16 · 17:40 QA 회차

- **[DL-17970 재확인 요청](https://innovaid.atlassian.net/browse/DL-17970?focusedCommentId=45760)** — 디자이너 45760과 사용자 45761에 따라 승인 대기 전환 경로를 대조했다. 앱 [#72](https://github.com/Innvoaid/dentlink-lab-app/pull/72)의 f8f4dd3에서 OFFICE_APPROVAL_PENDING·DESIGN_UPLOAD가 공유하는 StatusChangeDesignUploadStep의 CAD 등록 영역과 요청값을 제거했다. 일반 첨부·URL과 기존 CAD 조회는 유지한다. 현행 release/v1.1.1 파일에는 아직 CAD 업로드가 있다. 누적 QA PR은 미병합이고 제보 기기의 설치 버전은 미확인. 이전 양 OS 모의 검증과 [승인 대기 화면](/Users/parkjongsun/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17970/manual-a.png), 자동·수동 디자인 및 시술 승인 테스트 확인. CHECK REQUEST에서 진행 중 경유 Ready for Deploy로 돌렸다. 기존 작업 기록 45752에 없던 승인 대기 전환 경로만 [45762](https://innovaid.atlassian.net/browse/DL-17970?focusedCommentId=45762)에 보완했다. 이미 반영된 재확인 건은 일반 처리로 분류하고 전달용 문구·회신 초안·별도 보고를 생략한다. 남은 점검에도 적용했다.
- **[DL-17977](https://innovaid.atlassian.net/browse/DL-17977)** — 앱 #72 de31505에서 상단에 현재 상태만 남겼다. 양 OS 모의 주문 및 Jest 89건 결과와 PR 본문 확인 후 [45763](https://innovaid.atlassian.net/browse/DL-17977?focusedCommentId=45763) 기록, Ready for Deploy 전환. 미병합·미배포. DL-17978은 기획 답변·DL-17962는 사용자 CDN 교체 소식이 없다.

### 2026-12-16 · 17:20 QA 회차

- **앱 완료** — [#72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) cb8dec4·c52a5ab과 기존 59aeea3 확인. iOS·Android 모의 검증과 관련 Jest 50건 결과로 [DL-17974](https://innovaid.atlassian.net/browse/DL-17974?focusedCommentId=45758) 추가금 선택 바텀시트, [DL-17975](https://innovaid.atlassian.net/browse/DL-17975?focusedCommentId=45757) 담당자·책임자명 및 주문 건수 글자 크기, [DL-17976](https://innovaid.atlassian.net/browse/DL-17976?focusedCommentId=45759) 배송 조회 밑줄(기존 반영분 확인)을 각각 기록하고 Ready for Deploy 전환. 병합·배포 없음.
- **정책 답변 대기** — [DL-17978](https://innovaid.atlassian.net/browse/DL-17978) 첨부 32202는 웹 주문 상세의 승인 대기 리메이크다. 본문은 Completed만 주문 피드백을 기본 펼침으로 할지 디자이너가 기획자에게 확인 중이다. [PRD](https://github.com/Innvoaid/dentlink-studio/blob/main/workspaces/DL-17290/prd.md#L216-L223)는 상태 전환 후에도 섹션 노출, [기존 Figma 답변](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=698-32431#2037966518)은 취소 리메이크도 펼침이다. 웹·앱은 현재 주문에 피드백이 있으면 상태와 무관하게 열고 읽음을 요청한다. 접으면 첫 펼침까지 읽음이 늦춰진다. 연관 피드백 검토 중·취소 기준과 알림 진입은 별도다. 사용자에게 근거와 문안 전달. 기획 답변 전 코드와 Jira 유지, 다음 회차마다 원문 답변을 확인하고 결정이 나면 양쪽 처리. 17968 댓글 45756은 디자이너가 레이아웃 요청을 이미 보냈다는 회신이며 정렬과 별개다.

### 2026-12-16 · 17:00 QA 회차

- **작업 기록 완료** — [DL-17970](https://innovaid.atlassian.net/browse/DL-17970?focusedCommentId=45752) 앱 CAD 원본 업로드 제거·기존 파일 조회 유지, [DL-17973](https://innovaid.atlassian.net/browse/DL-17973?focusedCommentId=45753) 웹·앱 추가금 이력 반영. [웹 #5084](https://github.com/Innvoaid/dentlink-client/pull/5084) df23f8009 및 [앱 #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) f8f4dd3·b2098ab과 모의 검증 확인 후 각각 댓글 및 Ready for Deploy 전환. 현재 회차 미승인 금액의 시안 간 색 차이는 앱에서 기존 진한 색 유지로 안내했다. 병합·배포하지 않았다.
- **앱 진행 중** — 새 담당 [DL-17974](https://innovaid.atlassian.net/browse/DL-17974) 추가금 카테고리·항목 바텀시트, [DL-17975](https://innovaid.atlassian.net/browse/DL-17975) 담당자·책임자명 16px과 주문 건수 13px, [DL-17976](https://innovaid.atlassian.net/browse/DL-17976) 배송 조회 밑줄 색상. 전부 앱 전용이다. 이번에 17974의 담당자가 변경됐다. 세 건 진행 중 전환 및 앱 세션 전달 완료. 다음 회차에 #72 반영 및 검증 결과를 확인한 뒤 웹 세션에서 하위 카드별 작업 기록과 상태를 마무리한다. 반복 전달하지 않는다.

### 2026-12-16 · 16:40 QA 회차

- **[DL-17973](https://innovaid.atlassian.net/browse/DL-17973) 웹** — [#5084](https://github.com/Innvoaid/dentlink-client/pull/5084) `df23f8009` 원격·본문 확인. Figma [접힘](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1782-36769)과 [펼침](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1782-36829)에 맞춰 정산 금액 아래, 요청 버튼 위에 DLOS Card와 Arrow/up.small-line으로 이력을 배치했다. 원주문·이전 리메이크만 승인/요청별 최근 회차부터, 같은 회차는 응답 순서. 현재 회차 및 이전 PVS 제외, 이력은 읽기 전용. 시안의 ‘요청 3건’ 아래 실제 예시 카드는 2장이다. 표시 건수는 기존처럼 실제 요청 수를 사용하고, 필수값이 비었을 때 요청 버튼을 비활성화하는 동작과 사유 자동 높이도 유지했다. 좁은 폭에 금액이 안 들어가면 다음 줄 오른쪽에 배치했다.
- **검증** — [모의 화면](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/DL-17973)에서 실제 추가금 폼과 DLOS, 한·영 리소스, Pretendard를 사용했다. Chromium·WebKit 400px 패널에서 이력 x20 y382, 폭 360px, 접힘 54px·펼침 692px, 전체 높이 540px·1178px, 승인·요청·거절 예시 높이 95·91·191px 일치. 320px 한·영 장문 가로 넘침 없음. 키보드 토글, 사유 보존, 모의 요청값, 승인만·요청만·이력 없음, 완료 상태 확인. 단위 9건, 한영 키 1,137개, 타입·푸시 검사 통과, 기존 lint 경고 유지. E2E 가드 NO_IMPACT, 실서버 저장·E2E 미실행. 병합·배포 없음.
- **다음 점검** — 앱 세션에 [DL-17970](https://innovaid.atlassian.net/browse/DL-17970) CAD 원본 업로드 제거·기존 파일 보기 유지와 DL-17973 앱 시안 적용 전달. 두 건 진행 중 전환. 앱 [#72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) 완료 회신·본문·검증 확인 후 17970은 앱 단독, 17973은 양쪽 결과를 한 번에 기록하고 Ready for Deploy로 전환한다. 중복 전달 불필요. DL-17974·17965는 타 담당.

### 2026-12-16 · 16:20 QA 회차

- **[DL-17966](https://innovaid.atlassian.net/browse/DL-17966?focusedCommentId=45742)** — [웹 #5084](https://github.com/Innvoaid/dentlink-client/pull/5084) `1b7c7bf79`. 추가금 레일 안의 DLOS 사유 입력란만 고정 높이 대신 최소 40px과 CSS `field-sizing: content`를 사용한다. 미지원 브라우저는 수동 조절 유지. 공유 DLOS·기존 추가금 화면·저장 규칙은 그대로다. 실제 폼과 모의 데이터로 Chromium·WebKit에서 기존 두 줄 40px과 내부 넘침 20px을 재현했다. 수정 후 한 줄 40px, 두 줄 60px, 장문·폭 변경·직접 줄바꿈·삭제·취소 및 요청값을 확인했다. Firefox는 자동화 브라우저 기동 시간 초과로 미검증. 관련 Jest 8건, 타입·푸시 검사 통과. E2E 가드 NO_IMPACT, 실서버 실행 없음.
- **[DL-17968](https://innovaid.atlassian.net/browse/DL-17968?focusedCommentId=45743)** — 앱 [#72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) `0897bddd` 최신 수정·작성순 표시 및 양 OS 검증 확인. [45741](https://innovaid.atlassian.net/browse/DL-17968?focusedCommentId=45741)은 기획에서 디자이너에게 긴 문구 배치 검토를 요청한 건이다. 이전 화면 첨부와 달리 DL-17959에서 이미 일시를 다음 줄로 분리했다. 별도 답글 없이 검증한 결과만 기록했다. 두 카드 모두 Ready for Deploy, 누적 PR 본문·원격 확인, 미병합·미배포.
- **확인 필요** — DL-17968은 안드로이드 제보라 웹 정렬을 임의 변경하지 않았다. 웹 `toFeedbackSection`에 15:38 → 16:08 수정 시각 순으로 모의 응답을 주면 서버 순서 그대로 표시된다. 실서버 순서는 미확인. 웹도 마지막 수정·작성순을 적용할지 사용자에게 한 번 확인하고 결정 전까지 보류한다. DL-17947은 새 제보 없이 상태만 변경, DL-17962는 사용자 CDN 교체 대기 유지.

### 2026-12-16 · 15:40 QA 회차

- **[DL-17947](https://innovaid.atlassian.net/browse/DL-17947?focusedCommentId=45737)** — 사용자 댓글 45734 이후 디자이너가 15:28 정상 표시를 확인했고 직접 완료 처리하겠다고 회신했다. 신규 재현 정보나 수정 요청은 없다. 원래 일시적 차이의 원인은 미확인. 해당 카드 상태·댓글과 제품 코드는 그대로 두고 자동화의 개별 답글 대기를 종료했다.
- **[DL-17961](https://innovaid.atlassian.net/browse/DL-17961?focusedCommentId=45739)** — 앱 [PR #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) 579a83d 원격과 본문 확인. 짧은 주문에서 사용자가 직접 누른 영역을 탭 아래로 이동하고 필요한 여백만 임시 확보한 뒤 위로 돌아오면 제거한다. 앱 세션에서 iOS·Android 모의 주문과 관련 검사 75건 확인. Jira 45739 작업 기록 및 Ready for Deploy 전환. 병합·배포 없음.
- 두 상위 직속 79건, 새 배정·멘션 및 대기 댓글 대조. 신규 담당 QA 없음. DL-17962는 사용자가 45736에서 배포 전 직접 교체 후 알리기로 했다. 교체 소식 전에는 재요청하지 않는다.

### 2026-12-16 · 15:29 피드백 카드 웹·앱 완료 및 외부 조치 기록 원칙

- [DL-17959](https://innovaid.atlassian.net/browse/DL-17959?focusedCommentId=45738) 웹 #5084 584811868, 앱 #72 748145c 원격·본문 확인, Jira 작업 기록 45738 및 Ready for Deploy. 앱은 373:21118에 맞춰 연관 주문번호가 있을 때만 첫 줄, 평가·사유 아래 일시·수정됨·NEW. iOS·Android 모의 375/320과 관련 Jest 55건. 앱 설명은 세 줄이나 그림과 기존 동작의 두 줄 더보기 유지. 웹은 왼쪽 NEW와 일시, 오른쪽 연관 주문번호, 아래 평가·사유. 실서버·병합·배포 없음.
- [DL-17962](https://innovaid.atlassian.net/browse/DL-17962) CDN 이미지 교체는 사용자에게 전달 완료. 접수·준비·대기는 Jira 기록 대상에서 제외하도록 공통 지침과 자동화를 갱신. 기존 45733을 임의 수정·삭제하지 않는다. 실제 반영 전까지 반복 안내하지 않는다. DL-17961 앱 및 DL-17947 사용자 댓글 이후 새 답글 대기.

### 2026-12-16 · 15:26 앱 메모 수정 및 배송 정보 회신 대기

- **[DL-17960](https://innovaid.atlassian.net/browse/DL-17960?focusedCommentId=45735)** — 기공소앱 [PR #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) 3650a72 원격·본문 확인. iOS 시뮬레이터 두벌식 입력에서 분리되던 ‘ㅁㅔㅁㅗ’가 ‘메모’로 표시되고 모의 등록값도 일치. 실기기·실서버 저장 미확인. 작업 기록 45735 및 Ready for Deploy. 미병합·미배포.
- **[DL-17947](https://innovaid.atlassian.net/browse/DL-17947)** — 사용자가 직접 댓글을 작성했다고 전달했다. 15:40 회차부터 사용자 댓글 다음의 새 답글을 원문 확인 후 조사·처리하도록 금일 한시 자동화에 명시. 모의 주문에서는 제보가 재현되지 않았고 별도 간격·색상만 수정했다. 실제 주문·화면 근거가 들어오면 제보와 비교한다. 실제 회신은 사용자에게만 초안으로 준다. DL-17959 앱, DL-17961 진행 중, DL-17962 CDN 교체 대기.

### 2026-12-16 · 15:20 QA 회차

- 두 상위 직속 79건 및 신규 배정·멘션·답글을 대조. [DL-17961](https://innovaid.atlassian.net/browse/DL-17961) 앱 주문 상세 스크롤 후 영역 이동 불가 건을 앱 전담 세션에 전달하고 진행 중으로 전환. DL-17959 앱·17960과 함께 앱 결과를 기다린다. 이미 전달한 건은 중복 요청하지 않는다.
- [DL-17962](https://innovaid.atlassian.net/browse/DL-17962) 웹 튜토리얼 첫 모달의 일러스트 교체. 첨부 32191 원본 864×400을 수정 없이 [업로드용 PNG](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/DL-17962/lab-order-detail-feedback.png)로 준비하고 동일 바이트 확인. 432×200 표시. 진행 중 및 파일 준비 기록 45733. 개발·운영 universal/assets/images/onboarding/lab-order-detail-feedback.png 업로드는 사용자 담당. 교체 확인 후 FeedbackTutorialPopup의 ?v=20261211을 새 버전으로 갱신한다. 일반 QA #5084와 분리된 튜토리얼 #5082가 열려 있어 사용자와 대상 PR을 확인 후 진행한다. 기존 노출과 기능은 유지. 코드·PR·CDN 변경 없음.
- [DL-17947](https://innovaid.atlassian.net/browse/DL-17947) 기존 45713은 현재 Jira에 남아 있지 않다. 원 제보는 실제 주문번호·화면 미제공으로 재현하지 못했고 별도 간격과 색상만 보정했다. 모의 확인과 신고 주문 원인을 구분하고 운송장 유무에 따른 표시 조건과 재현 자료 요청을 사용자에게 초안으로 전달. Jira에 다시 게시하지 않는다.

### 2026-12-16 · 15시대 첫 점검 및 19:00까지 한시 운영

- **점검** — 현재 채팅에 기기 전용 자동화 86bdb7cf-1b66-45bf-a6e3-4962e77ced3a 등록. 당일 15:20부터 매시 00·20·40분, 한국시간 19:00 최종 확인 후 종료. 조기 호출되면 해당 시각까지 한 번 기다린다. 두 상위 직속 77건과 Jira 배정·멘션 활동 및 대기 댓글을 대조. 알림함 전체를 직접 읽는 방식은 아니며 활동 조회에 안 보인 45725·45726을 카드 원문에서 확인했다. 진행 중인 앱 작업을 중복 지시하지 않는다.
- **[DL-17955](https://innovaid.atlassian.net/browse/DL-17955?focusedCommentId=45726)** — BE가 앱 푸시만 ?section=feedback으로 변경 완료. 기존 앱과 웹 알림함은 기존 주문 링크 및 FEEDBACK 분류 사용. 코드 확인, Ready for Deploy. 실제 푸시 수신은 배포 후 확인. [45728](https://innovaid.atlassian.net/browse/DL-17955?focusedCommentId=45728)은 에이전트가 직접 답했고 사용자가 태그를 추가했다. 이후 업무 기록 외 회신은 AI_WORKFLOW.md Jira Work Updates 및 공통 지침 633d9bf를 따른다. 현재 관련 20개 카드 댓글 44개 대조, 과거 45713은 재현 자료 요청 포함. 기존 댓글은 수정·삭제하지 않았다.
- **[DL-17959](https://innovaid.atlassian.net/browse/DL-17959)** — [웹 #5084](https://github.com/Innvoaid/dentlink-client/pull/5084) 584811868 원격·PR 본문 확인. [최종안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1768-36352)과 1768:36419 기준으로 주문·연관 공용 아이템 상단 왼쪽 NEW·일시, 오른쪽 주문번호, 4px 아래 평가·키워드. DLOS Badge·caption·body4, 기존 외부 링크 14px. 날짜가 없으면 빈 행 없음. 서버 isNew와 날짜 옆 수정됨, 기존 두 줄 더보기 유지. 마지막 확인 이후 수정 전용 신호는 현 FE 계약에 없어 별도 보라색 수정 배지는 추정하지 않았다. 실서버 대신 로컬 컴포넌트에 모의 데이터로 한·영 각 7개 구성, 폭 1112·360·300px, 여백·글꼴·재접기·가로 넘침 확인. 관련 39건, 타입·린트·푸시 검사, E2E 가드 NO_IMPACT. 실제 E2E·병합·배포 없음.
- **다음** — DL-17959 앱 레이아웃과 [DL-17960](https://innovaid.atlassian.net/browse/DL-17960) iOS 메모 자모 분리는 기공소앱 전담 세션에 전달했다. 두 건 진행 중, 앱 [#72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) 결과를 받으면 카드별 적용 범위 확인 후 웹 세션에서 기록과 상태 정리. 다음 회차에서 신규·재개 QA와 답변 확인.

### 2026-12-16 · 디지털 제작 완료일 강조 QA

- **[DL-17958](https://innovaid.atlassian.net/browse/DL-17958?focusedCommentId=45724)** — 두 상위 직속 75건 대조 시 신규 담당 QA 1건. [웹 #5084](https://github.com/Innvoaid/dentlink-client/pull/5084) `e562e6344`, [앱 #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) `263497c` 푸시 및 본문 반영. 실제 처리 내용을 하위 카드에 태그 없이 남기고 Ready for Deploy 확인. 사용자 병합·배포 대기.
- **원인과 기준** — [제작 완료 전](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1267-27986)·[후](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1267-28216)와 첨부 32188 대조. 웹의 완료 처리에서 배송 완료 행만 현재로 인식해 제작 완료일이 지난 일정으로 표시됐다. 제작 중에는 제작 완료 예정일, 완료 후에는 실제 제작 완료일을 기존 DLOS 토큰으로 강조한다. 희망일은 테두리로 유지한다. 날짜나 액션은 바꾸지 않았으며 완료일이 없는 경우 예정일로 대체하지 않는다.
- **웹 확인** — [수정 전](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17958-before.png)·[후](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17958-web.png). Chromium의 모의 주문 6가지로 진한 점(8px, Mono/800), 날짜 굵기 700, 접기·펼치기, 배송 이력 혼재, 날짜 누락, 실물 출고·배송 완료 및 배송 조회를 확인했다. 배송 테스트 17건, 타입·린트·푸시 검사 통과. E2E 정적 영향 없음, 실서버 미실행. 앱 293:17222의 회색 예시보다 Jira 32188을 우선했다. 관련 단위 테스트의 과거 표시 기대값 1건을 새 기준으로 수정. 앱 Jest 29건 및 변경 파일 린트·형식 통과, iOS·Android 모의 화면 대조. 앱 타입 검사 기존 오류 24건은 그대로다.
- **다음 재개** — [DL-17955](https://innovaid.atlassian.net/browse/DL-17955?focusedCommentId=45719) 사용자 발송 링크 변경 요청 이후 새 답변이 없어 진행 중 유지. 해당 댓글을 수정하거나 재문의하지 않았다. 다음 사용자 호출 때 추가 답변·신규 담당 QA를 확인한다.

### 2026-12-16 · 상태 변경 달력 QA 반영, 알림 발송 답변 대기

- **[DL-17956](https://innovaid.atlassian.net/browse/DL-17956?focusedCommentId=45723)** — [웹 #5084](https://github.com/Innvoaid/dentlink-client/pull/5084) `0eab7cfb9`, [앱 #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) `42830aa`에 푸시하고 PR 본문·원격 head 확인. 삭제된 가능 여부 댓글은 복원하지 않았다. 45723은 작업 결과 뒤에 “배포 후 확인해 주세요”라는 요청까지 적었다. 이전 점검이 이 문장을 누락했다. Ready for Deploy 확인. 미병합·미배포.
- **상태 변경 및 출고일 수정** — 희망일과 동일 치과의 다른 주문 출고 예정일을 구별한다. 합배송 확정으로 보지 않는다. 웹은 Jira 첨부 32187의 파란 날짜와 주황 별표를 유지한다. 시안에 명시되지 않은 겹침·선택일·오늘은 기존 달력의 파란 테두리를 적용했다. 공용 DLDS 달력에서 별표가 테두리 색까지 바꾸던 현상을 고쳤다. 새 DLDS 사용처는 없고 조회용 배송 팝오버의 표시는 유지한다.
- **웹 재현과 검증** — 주문에 희망일이 비면 배송 일정의 turnaroundDate를 치과 국별 형식으로 해석해 표시한다. 날짜만 있는 문자열의 미국 시간대 하루 밀림을 해결했다. Chromium 한국·미국 시간대 실제 상태 변경 컴포넌트에 모의 응답을 연결해 조회 지연, 겹침, 휴일, 선택, 빈 결과, 잘못된 날짜와 편집을 확인했다. [기본](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17956-web.png) · [겹침](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17956-overlap.png). 웹 22건·달력 48건·세 서비스 타입·푸시 검사 통과. E2E 정적 영향 없음. 실제 서버 E2E·저장 미실행.
- **구분** — 앱 양 OS 모의 검증과 기존 오류는 위 앱 기록 참조. 앱에서 희망일 당일을 고를 때 상태 변경과 연필 편집의 버튼 활성화가 다른 기존 동작은 이번 표시 수정 범위에서 유지했다. QA 카드에 누락 제보와 가능 여부 질문이 함께 있으면 기존 기능을 먼저 대조하고, 동작 가능한 부분을 수정·검증한다. 가능 여부 답변으로 종결하지 않는다.
- **[DL-17955](https://innovaid.atlassian.net/browse/DL-17955)** — 사용자가 추가 댓글을 남겼다. 다음 QA 검토 요청 때 해당 댓글 이후 답변부터 확인해 조치한다. 이번 달력 처리에서는 재문의·수정하지 않았다. 자동 모니터링 없음.

### 2026-12-16 · 피드백 알림 이동 및 상태 변경 달력 QA

- **[DL-17955](https://innovaid.atlassian.net/browse/DL-17955?focusedCommentId=45719)** — DL-17290 하위 이번 대상 1건. [웹 #5084](https://github.com/Innvoaid/dentlink-client/pull/5084) `24acea78a`·`4bf7c965e`, [앱 #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) `bf65f84` 푸시 및 PR 본문 확인. 웹·앱 알림함의 FEEDBACK은 피드백 위치로 이동한다. 연관 피드백만 있으면 기존 펼침·읽음 규칙을 유지하고 표시 대상이 없으면 기본 화면을 유지한다.
- **FE 판단과 남은 일** — 기존 레일 tab과 분리해 웹·앱 공통 주문 링크에 `?section=feedback`을 채택했다. 웹은 안내 종료 후 고정 헤더 아래 12px 여백을 두고 1회 이동한다. 현재 앱 푸시의 주문 링크와 읽음용 deliveryId만으로는 일반 알림과 구분할 수 없다. 문구로 추정하지 않는다. 발송 측에서 `FEEDBACK_SUBMITTED_REMINDER`의 PUSH 링크에만 위 값을 추가하고 배포 후 새 푸시로 확인해야 한다. Jira에 발송 링크 변경 요청을 남기고 진행 중 유지.
- **검증** — 웹 관련 73건·타입·푸시 검사 통과. 모의 데이터로 Chromium 375·960px, 안내 종료 후 이동·기본 진입·알림 구분을 확인했다. 웹 E2E 영향 가드 NO_IMPACT. 앱 관련 101건과 iOS·Android 모의 주문, 모의 인박스·푸시 진입 5경로를 확인했다. 실제 서버 E2E·푸시 미실행. 두 누적 PR은 열려 있으며 병합·배포는 사용자 담당이다.

### 2026-12-16 · 담당 QA 재확인 완료, 추가 제보 대기

- **FE 기준** — 사용자와 합의한 완료 기준은 해당 화면의 코드와 필요한 API 호출이 반영된 상태다. 배포·단말 업데이트·실데이터 재현 여부는 별도로 구분한다. 피드백 앱 버전 문의는 기존 API 호출 코드를 확인해 종결했다. 카드 변경이나 추가 버전 조사는 하지 않는다.
- **대조 결과** — [DL-17321](https://innovaid.atlassian.net/browse/DL-17321) 하위 담당 QA 10건 모두 Ready for Deploy. [웹 #5084](https://github.com/Innvoaid/dentlink-client/pull/5084) 2ea83019e에 일반 8건, 이 중 공통 3건(DL-17936·17944·17947)은 [앱 #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) 59aeea3에도 반영했다. [웹 튜토리얼 #5082](https://github.com/Innvoaid/dentlink-client/pull/5082) 17c169b8a가 별도 2건(DL-17920·17924)을 포함한다. 점검 당시 세 PR은 열려 있고 웹·앱 작업 트리는 깨끗하다.
- **재개** — 미처리 FE 작업 없음. 사용자가 추가 QA를 알릴 때만 하위 카드와 각 PR 상태를 새로 확인한다. 이미 처리한 항목은 새 증거나 재요청이 있을 때 재검토한다.

### 2026-12-16 · 기공소 주문 상세 QA 처리 기준 (웹·앱 한정)

- **예외만 즉시 보고 (15:43 사용자 확정)** — 정상적인 신규 접수·수정·검증·푸시·완료는 자율 진행하며 작업 기록만 남긴다. 재현 불가·외부 조치·시안과 정책 충돌·자체 판단이 들어간 예외·답변 필요·검증 실패·회귀 위험·권한 또는 PR 문제 등 새 특이사항만 발견 즉시 카드와 영향, 필요한 조치를 알린다. 동일 건은 변화가 있을 때만 다시 전달하고 독립 작업은 계속한다. 당일 정기 점검에도 적용했다.
- **재개** — 사용자가 “카드 나왔어, 확인해줘” 등으로 요청할 때 그 시점의 [DL-17321](https://innovaid.atlassian.net/browse/DL-17321)과 [DL-17290](https://innovaid.atlassian.net/browse/DL-17290) 직속 하위 중 Frankie(박종선) 담당으로 이번 기공소 웹·앱 주문 상세에서 작업한 QA만 확인한다. 주문 상세 피드백은 포함하고 관리자·치과·타 작업은 제외한다. 2026-12-16에 한해 15시대 첫 수동 확인 후 매시 00·20·40분에 알림과 함께 확인하고 한국시간 19:00 회차를 끝으로 종료한다. 이후 다시 사용자 요청 시에만 확인한다. 기존 작업·PR과 중복 여부를 먼저 확인한다. 웹 튜토리얼은 [PR #5082](https://github.com/Innvoaid/dentlink-client/pull/5082)에 따로 두고 일반 QA에는 섞지 않는다.
- **사용자 정정 반영** — 이번부터 첫 QA 때 누적 PR을 열어 두고 같은 PR에 후속 커밋을 계속 추가한다. 제품별로 해당 최신 릴리즈에서 QA 브랜치 하나를 만들어 같은 릴리즈로 보낸다. 매번 브랜치·PR을 새로 만들지 않는다. PR 제목은 제품과 주문 상세 QA 누적 범위를 표시하고, 본문에는 카드별 변경·검증을 이어서 정리한다. 병합은 사용자가 한 번에 진행한다. 에이전트가 병합이나 배포를 시작하지 않는다.
- **웹** — [기존 워크트리](/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client)의 `feat/v1.97.0-qa` → `release/v1.97.0`, [QA 누적 PR #5084](https://github.com/Innvoaid/dentlink-client/pull/5084). 다음 재개 때 PR이 열린 상태와 원격 head를 확인하고 이 브랜치에 건별 수정·검증·커밋·푸시한다. 링크톡 스티키 stash `3191cb83d` 보관 유지.
- **앱** — [기공소앱 QA 재개 지점](#기공소앱-qa-재개-지점)과 [앱 누적 PR #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72)에서 별도 관리한다.
- **검증** — 소규모 QA는 필요한 단위 테스트·실제 동작 등 영향 범위에 맞게 검증한다. 매번 전체 검사·E2E를 반복하지 않는다. 후속 커밋별 미검증 범위를 남기고 모인 뒤 병합 전 필요한 전체 검사·E2E를 검토한다. 회귀 위험이 크거나 개별 확인에 꼭 필요하면 먼저 확대한다. 필수 훅과 E2E 영향 가드는 유지한다. 실제 서버 데이터를 변경하는 실행은 저장소 지침에 따른다.
- **Jira** — 해당 하위 카드에 실제 처리 단계에 맞는 상태와 확인할 동작을 짧게 남긴다. 기존 반영·중복 건은 근거를 남기고 재구현하지 않는다. 상위·타인 담당 카드 수정과 타인 태그는 하지 않는다. 업무 기록과 회신을 분리한다. 질문에 대한 답·요청·협의는 사용자가 검토하므로 원댓글 링크와 복사용 초안을 여기서 전달한다. 사용자가 게시를 명시적으로 맡기면 태그 없이 쓰고 즉시 문안과 링크를 공유한다. 태그는 사용자가 직접 한다. 사용자 직접 처리 건은 별도 관리하고 한 번 알린다. 해당 카드 댓글은 사용자 전담이며 에이전트는 직접 위임 전에는 작업 기록도 게시하지 않는다.

### 2026-12-16 · DL-17947 출고·배송 완료 요약 대조 및 후속 QA

- **웹** — [누적 PR #5084](https://github.com/Innvoaid/dentlink-client/pull/5084) `feat/v1.97.0-qa@2ea83019e` → `release/v1.97.0`에 8번째 QA 반영. 로컬·원격·PR 일치. [출고 완료](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=958-29297)와 [배송 완료](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=958-29418)의 접힘·펼침을 대조해 OrderDelivery의 제목·배지 간격을 6px, 조회와 날짜 사이 최소 간격을 12px로 수정. 좁은 화면의 기존 줄 간격 8px 유지. 웹 일정 점은 이미 시안 색상과 같다.
- **구분** — 스테이징 배포본 af6dbab77 기준 웹에도 조회 가능한 출고 운송장이 있을 때 보라색 트럭 또는 회색 상자와 배송 조회가 보이는 코드가 있다. 실제 출고일·배송 완료일, 운송장 조건, 선발급과 DL-17936 동작 그대로. 신고 주문번호와 실제 응답이 없어 해당 화면의 차이 원인은 미확인. 재현 시 주문번호·화면을 받아 배송 상태와 출고 운송장 응답을 먼저 대조한다.
- **검증** — 배송 Jest 17건, 웹 3개 서비스 타입 검사 및 푸시 훅 통과(기존 경고). E2E 영향 없음. 모의 주문으로 Chromium에서 한영 335·396·400px 가로 넘침 없음, 335px 영문만 기존대로 두 줄. 접힘·펼침, 운송장 유무, 실적일 누락, 조회 대상 확인. 실제 서버·기기 E2E 미실행.
- **앱·Jira** — [앱 PR #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) 59aeea3에 앱 시안 기준 링크·밑줄·일정 점 색상 수정, 배송 테스트 29건 통과. [하위 카드 댓글 45713](https://innovaid.atlassian.net/browse/DL-17947?focusedCommentId=45713)에 양쪽 결과를 남기고 Ready for Deploy 확인. DL-17321 직속 43건 중 Frankie 담당 일반 QA 8건 및 별도 튜토리얼 2건 모두 Ready for Deploy. 머지·배포는 사용자 담당. 이후 요청 시 기존 QA PR에 누적한다.

### 2026-12-16 · DL-17936 승인 대기 리메이크 배송 요약 수정 완료

- **이후 기준** — [디자이너 설명과 접힌 카드 예시](https://innovaid.atlassian.net/browse/DL-17936?focusedCommentId=45708) 및 사용자 확인으로 아래 CHECK REQUEST 보류를 종료했다. 요청은 승인 대기의 요약 표시다. 현재 주문의 배송 일정으로 구현 가능하다. [백엔드 답변](https://innovaid.atlassian.net/browse/DL-17936?focusedCommentId=45707)상 희망 배송일은 회차별, 출고 예정일 자체는 회차별 관리하지 않는다. 별도 운송장 식별이나 예정일 재산출은 이 카드 범위 밖이다.
- **웹** — [누적 PR #5084](https://github.com/Innvoaid/dentlink-client/pull/5084) `feat/v1.97.0-qa@84a43a326` → `release/v1.97.0`, 로컬·원격·PR 일치, 이전 배송 보류 문구를 대체해 총 7건. OrderDelivery 및 테스트만 수정. 실물 리메이크(isRemake 또는 remakeCount 양수) 중 OFFICE_APPROVAL_PENDING에서는 주문의 deliverySchedule에 들어 있는 출고 예정일과 일수, 미정일 때 기존 희망일을 유지한다. 과거 운송장·실적일이 현재 요약·일정·달력을 덮지 않는다. 발급 이력은 이전 배송에서 조회한다. 다른 상태의 최신 운송장 선택, 제작 중 선발급, 출고 후 및 PVS는 그대로다. 날짜로 회차를 추정하지 않는다.
- **검증** — 수정 전 회귀 테스트 2건 실패 확인, 수정 후 배송 17건·웹 3개 서비스 타입·push 훅 통과(린트 경고만). E2E 가드 NO_IMPACT. 모의 데이터 Chromium 335px에서 지남 일수·날짜와 이전 배송·선발급·PVS·미정·출고 후에 열린 ID를 대조했다. 실서버 E2E·실기기·배포 확인은 하지 않았다.
- **양쪽 처리** — 전담 세션이 [기공소앱 PR #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) `feat/v1.1.1-qa@12c5bae` → `release/v1.1.1`에 같은 조건으로 푸시. 앱 PR의 배송 테스트 29건과 모의 검증 결과를 확인했다. 웹에서 [작업 결과 댓글 45712](https://innovaid.atlassian.net/browse/DL-17936?focusedCommentId=45712) 하나만 추가하고 Ready for Deploy 확인. 사용자 댓글 유지. 이후 요청 시 기존 QA PR에 누적하고 병합·배포는 사용자 담당.

### 2026-12-16 · 웹 타임라인 거절 카드 및 웹·앱 공통 QA 처리

- **웹 누적 PR** — [#5084](https://github.com/Innvoaid/dentlink-client/pull/5084) `feat/v1.97.0-qa@aaff189e7` → `release/v1.97.0`. 로컬·원격·PR 일치, OPEN·MERGEABLE. 42개 직속 하위 중 본인에게 새로 배정된 QA는 [DL-17944](https://innovaid.atlassian.net/browse/DL-17944?focusedCommentId=45709) 한 건. 기존 5건에 더해 누적 6건이다. 다음 요청도 이 PR에 쌓는다. 머지와 배포는 사용자 담당.
- **수정·확인** — [웹 타임라인](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=619-34677)과 Jira 첨부 32171을 대조. OrderTimelinePanel에서 문구나 주문 상태와 무관하게 `action === "REJECT_RESULT"` 카드 본문만 DLOS Red/100(#fff2ed). 나머지와 action 누락은 Mono/200 유지. OrderFiles.test.tsx의 상태별 5건 중 수정 전 거절만 실패, 수정 후 관련 22건 통과. 격리 Chromium 모의 데이터로 두 정렬에서 배경 및 18px 아이콘 바탕·12px 도형·여백 확인. 3개 웹 타입 검사와 push 훅 통과(린트 경고만), E2E 가드 NO_IMPACT. 실서버 E2E·스테이징 확인은 누적분 검증 때 검토한다.
- **공통 카드** — 기존 DL-17718 전담 세션에 전달. [앱 누적 PR #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72) `feat/v1.1.1-qa@138faf4` → `release/v1.1.1`에 동일 조건과 색 적용 확인. 앱의 본문 거절 예시는 없어 명시된 Jira 요청을 적용했고 앱 PR에 모의 검증과 기기 미실행을 구분했다. 웹·앱 PR 확인 후 웹 세션이 태그 없는 통합 댓글 45709 하나를 남기고 Ready for Deploy로 이동한 것을 확인. 이 카드에는 별도 중복 댓글 불필요.
- **보류** — DL-17936은 사용자의 목록 API 요청 댓글 45703 이후 새 답변이 없어 CHECK REQUEST 유지. 사용자가 재개를 요청할 때까지 변경하지 않는다. 리메이크 회차 추정 코드는 포함하지 않았다. 링크톡 스티키 stash와 튜토리얼 별도 PR은 그대로 둔다.

### 2026-12-16 · 배송 회차 수정 보류와 치과의사 모달 QA

- **웹 재개 기준** — [누적 PR #5084](https://github.com/Innvoaid/dentlink-client/pull/5084) `feat/v1.97.0-qa` → `release/v1.97.0`, 로컬·원격·PR head `c666d2708`, OPEN·Ready·MERGEABLE. 직속 하위 40건 확인. 본인 신규 대상은 DL-17943 한 건. 이전 4건(DL-17926·17927·17935·17937) 유지, 현재 포함 5건. 사용자가 병합·배포한다. 다음 요청 시 기존 PR과 하위 카드부터 확인한다.
- **[DL-17936](https://innovaid.atlassian.net/browse/DL-17936?focusedCommentId=45703) CHECK REQUEST** — 사용자가 Jira 상태와 댓글을 직접 정리하고 12:12 이후 요청을 배송 추적 **목록만**으로 정정했다. 사용자가 다시 말하면 그때 답변에 따라 재개한다. 배송별 회차를 추정했던 `0b4e65032`는 `186669210`에서 되돌려 `a2f7ccae4`와 동일함을 확인했다. 배송 코드·테스트·공용 날짜 유틸은 릴리즈와 차이 없음. 최신 출고 운송장을 여는 기존 방식이므로 회차가 다른 경우가 아직 남는다. Jira 상태와 사용자의 댓글은 수정하지 않았다.
- **FE 기준** — 현재 기공소 웹 배송 추적 API로는 회차를 확정할 수 없다. `GET /lab/v2/shipments/trackings/orders/{orderId}`에서 조회한 주문 기준으로 각 운송장의 회차(원주문 0, 리메이크 N)를 식별할 수 있으면 현재·이전 분리가 가능하다. 합배송에서도 이 주문 기준이어야 한다. 상세는 이미 고른 shipmentId로 열어 상세 API 변경은 필요 없다. 서버 내부 shipment_detail의 컬럼·쿼리는 가능성의 근거이며 모든 배송의 실제 값과 FE 제공 확정 근거는 아니다. 별도 일정 값은 서버의 현재 일정 확인 대상이다.
- **[DL-17943](https://innovaid.atlassian.net/browse/DL-17943?focusedCommentId=45706)** — [시안 1561:33452](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1561-33452)과 일치하게 웹 치과의사 목록 행 배경을 제거하고 행 사이만 DLOS Mono 200으로 통일. 선택 이름·라디오 강조와 공통 모달 버튼 상단의 Cool 200 구분선 유지. 태그 없는 댓글과 Ready for Deploy 재확인.
- **검증** — 격리 Chromium에서 모의 데이터로 420×514 모달, 380×65 행, 20px 라디오, 첫·중간·마지막 선택 및 저장 콜백 1회 확인. 배송 15건·치과의사 모달 4건, 타입과 필수 훅 통과. 린트 경고만 있음. E2E 가드 NO_IMPACT, 실서버 E2E 미실행. FE가 지금 할 수 있는 일과 서버 내부 단서를 분리하는 원칙을 AI_WORKFLOW.md와 DEVELOPMENT_STYLE.md에 반영.

### 2026-12-16 · 웹 후속 QA 3건, 누적 PR #5084

- **이전 기록 · DL-17936 사용자 상태 정정 전** — 사용자에 따르면 리메이크·배송 분리 구조상 백엔드 회차 제공은 현재 불가하다. 앞선 백엔드 변경 제안은 보류한다. [작업 내용·한계](https://innovaid.atlassian.net/browse/DL-17936?focusedCommentId=45700)와 [디자이너에게 공유할 짧은 질문](https://innovaid.atlassian.net/browse/DL-17936?focusedCommentId=45703)을 태그 없이 두 댓글로 구분했다. 불명확할 때 상단에는 일정만, 운송장은 하단 목록에서 선택하는 안은 답변 대기이며 미구현이다. Jira에서 진행 중으로 직접 이동이 거부됐다. 현재 Ready for Deploy에서 가능한 전환은 Staging 배포뿐이라 실제 상태는 그대로다. 작업 재개 시 이미 처리된 카드로 제외하지 말고 답변을 확인한다. 코드·PR 변경 없음.

- **상태** — ‘카드 확인’ 시 DL-17321 직속 하위 37건에서 새로 확인한 Frankie 담당 웹 QA 3건만 처리했다. `feat/v1.97.0-qa` 로컬·원격·[PR #5084](https://github.com/Innvoaid/dentlink-client/pull/5084) head `0b4e65032`. base `release/v1.97.0`, OPEN·Ready·MERGEABLE, 본문 누적 5건. 아래 3건은 각 댓글 1개와 Ready for Deploy 재확인. 상위·타 담당·앱·튜토리얼·링크톡 스티키는 변경하지 않았다. 병합·배포는 사용자 담당이다.
- [DL-17935](https://innovaid.atlassian.net/browse/DL-17935?focusedCommentId=45698) `569b15ee3` — [피드백 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=706-15363)에 그림자 효과가 남아 있으나 Jira ‘그림자 효과 제가 요청’은 제거 요청으로 해석했다. 주문·연관 카드 1px DLOS Mono 300, 접힘 호버 Primary 200·100, 그림자 없음 확인.
- [DL-17937](https://innovaid.atlassian.net/browse/DL-17937?focusedCommentId=45699) `a2f7ccae4` — [추가금 패널](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=718-17855)과 첨부 표시 기준으로 정산 금액 하단에서 버튼 영역 구분선까지 0→40px. 구분선 아래 안쪽 20px 유지. DLOS 패널만 변경했다.
- [DL-17936](https://innovaid.atlassian.net/browse/DL-17936?focusedCommentId=45700) `0b4e65032` — 이제 리메이크 상단은 전체에서 무조건 최신이 아니라 이번 회차의 최신 출고를 연다. [백엔드 develop 850d63d1b 추적 목록](https://github.com/Innvoaid/dentlink-backend/blob/850d63d1be09cd6e16a5b538439e82967bfbd23a/src/main/java/com/innovaid/dentlink/shipment/adapter/in/web/dto/v2/ShipmentTrackingListDto.java)에는 회차 없음. 회차별 요청 시각과 운송장 발급 시각(shippingStartedAt, 발송지 현지 시각)을 비교하며 마지막 갱신은 사용하지 않는다. 발송지 시각은 기공소 캘린더·치과 시간대로 변환한다. 시각 판별 불가 시 출고 전에는 번호·링크가 있는 PRE_DELIVERY만 상단에, 출고 후에는 기존 최신 발급 건을 우선한다. 그 외 발급 건은 이전 배송에서 개별 조회. 리메이크 픽업·완료에 원주문 값이 섞이지 않게 했다. 출고 예정일은 [서버의 현재 일정](https://github.com/Innvoaid/dentlink-backend/blob/850d63d1be09cd6e16a5b538439e82967bfbd23a/src/main/java/com/innovaid/dentlink/order/domain/Order.java#L1530) 그대로다. 리메이크 접수 때 초기화되므로 날짜만 보고 임의로 가리지 않았다. 원본 QA 주문에서 예정일이 여전히 과거라면 실제 응답 progressEndDate 확인. 식별을 보장하려면 추적 목록에 회차가 필요하다. 앱도 기존 전체 최신 출고 선택을 쓰는지 앱 세션에서 참고할 수 있다.
- **12/16 후속 위험 검토** — DL-17936은 FE 보완 단계다. 원주문 운송장만 있고 시각이 누락된 상태에서 현재 회차가 출고되면 상단에서 이전 ID가 열린다. 원주문 건의 발급 시각이 재접수 이후인 경우도 같은 결과다. 두 가지 모두 격리 Chromium 모의 데이터로 재현, 실제 주문 발생 여부는 미확인. [서버 배송 상세의 주문별 회차](https://github.com/Innvoaid/dentlink-backend/blob/850d63d1be09cd6e16a5b538439e82967bfbd23a/src/main/java/com/innovaid/dentlink/shipment/adapter/out/persistence/ShipmentRepositoryImpl.java#L117)를 추적 목록에 요청 주문 기준으로 내려주도록 권장한다. 반영 전 임시안은 회차가 불명확한 건을 상단에서 바로 열지 않고 목록에서 선택하게 하는 것. 기존 합의와 달라 사용자 판단 전 변경하지 않는다. DL-17935는 Figma에 주문 카드 그림자가 남아 제거 의도만 디자이너 확인 권장. DL-17937은 첨부와 시안 일치, 별도 문의 불필요. 이 검토에서 코드·PR·Jira 변경이나 대외 요청은 하지 않았다.
- **검증·재개** — 관련 Jest 5개 묶음 64건, 웹 3개 서비스 타입, 필수 push 훅(린트 경고만, DLOS 가드, 공용 테스트 178+120) 통과. 격리한 Chromium 모의 화면에서 피드백·추가금 실측과 미정·일정 등록·선발급의 현재/이전 운송장 클릭 ID 확인. 누적 변경 12개 파일 E2E 영향 NO_IMPACT. 실주문·스테이징 E2E 미실행. 누적 후 병합 전 필요 범위 협의. 다음 ‘카드 확인’에서 그 시점의 하위 카드와 기존 PR 상태를 다시 확인한다.

### 2026-12-16 · 최초 QA 4건 처리

- [DL-17920](https://innovaid.atlassian.net/browse/DL-17920?focusedCommentId=45689) 첫 방문 모달·말풍선 닫기 숨김과 [DL-17924](https://innovaid.atlassian.net/browse/DL-17924?focusedCommentId=45690) 환자·담당자 추가 및 순서는 #5082 `17c169b8a`에서 이미 구현했다. 첫 방문 E2E 진행 처리 포함, 기존 CDN 이미지 유지. 확인 당시 별도 PR이 열린 상태였다.
- [DL-17927](https://innovaid.atlassian.net/browse/DL-17927?focusedCommentId=45692) `e6fd11b15` — 환자 정보 내 승인 대기 아이콘은 현재·다른 주문 모두 문구와 같은 DLOS orange[600]을 쓴다. 보류·일반 색상 유지.
- [DL-17926](https://innovaid.atlassian.net/browse/DL-17926?focusedCommentId=45691) `c2bafc147` — 이미지 파일과 피드백 사진은 기공소 DLOS 모달과 하단 조작부를 공유한다. 공용 승인 뷰어에 이미지 배치만 선택적으로 지정해 휠·드래그를 유지한다. 일반 파일은 기존처럼 다중 첨부일 때만 이동 표시. PDF·3D 및 기본 공용 표시 경로 유지.
- **검증·상태** — 관련 테스트 29+46건, 웹 3개 서비스 타입과 필수 훅 통과. 린트는 경고만 있었다. 모의 Chromium에서 승인 아이콘 14px·#ec7a09, 850×470·1244×756·1920×1199 하단 고정, 축소·확대, 휠·드래그, 전환·다운로드 대상과 피드백 사진 확인. 기본 공용 뷰어도 이미지·오버레이·휠 검증. 가드 NO_IMPACT. 실제 DEV·STG E2E, 실파일 전송, 배포는 미실행. 4건 모두 Ready for Deploy와 댓글 하나씩 확인. #5084는 릴리즈 `0bf009fe9` 기준 두 커밋으로 원격 일치, 정식 PR, 충돌 없음, 리뷰 대기. 새 제보 전까지 대기.

### 튜토리얼 및 이전 QA 이력

- **2026-12-16 · 튜토리얼 후속** — [정식 PR #5082](https://github.com/Innvoaid/dentlink-client/pull/5082) 대기. #5072 병합을 확인하고 [기존 웹 워크트리](/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client)에서 최신 `origin/release/v1.97.0@0bf009fe9` 기준으로 `feat/DL-17717-tutorial`을 새로 만들어 같은 릴리즈로 PR했다. 변경 한 커밋 `17c169b8a` 원격 일치, 12파일, 로컬 깨끗함. 링크톡 전체 스티키는 stash `3191cb83d`에 그대로 보관. 앱은 범위 밖.
- [기획·디자인 합의](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1797378076311259)와 [시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1377-25492) 순서대로 첫 모달 → 환자 정보 버튼 → 변경 가능한 담당자 버튼만 → 제품·의사 → 일정 → 레일 도구 → 추가 정보. 책임자 제외. 없는 대상은 진행 표시에서도 제외한다. 공용 설명의 상시 닫기보다 첫 방문 개별 시안을 우선해 DLOS Tutorial에 기본 true인 dismissible을 추가했다. 첫 진입에는 X·Esc가 없고 재방문에는 허용한다. 기존 직원별 seen/hidden, 12/29 0시 KST 종료 유지. 버튼이나 단계 번호에 의존하지 않고 모달 진입 때 상단 이동 후 표시, 단계 진입 때 필요한 거리만 부드럽게 이동, 종료 때 상단 복귀를 유지한다.
- **검증** — 웹 3개 서비스와 DLOS·E2E 타입, Lab 관련 211건, DLOS 536건, E2E 자체 252건, 주문 번역 1,141키와 변수, 커밋·푸시 훅 통과. 전체 린트 경고만 있음. 기존 DLOS README 예시 서식은 유지했다. Chromium 모의 주문과 실제 안내·환자·담당자 컴포넌트로 한·영 6/7단계, 재방문, 모달 복귀, 종료, 좁은 화면, 미노출, E2E 공통 진입을 검증했다. 한국어 말풍선 320×163·320×160. 배송·상태·피드백의 공통 진입이 첫 방문에 닫기 대신 실제 다음·완료로 진행한다. 가드 IMPACT_FIXED. 사용자 지시로 실제 DEV·STG E2E 제외.
- **튜토리얼 PR 기록** — [DL-17717 댓글 45688](https://innovaid.atlassian.net/browse/DL-17717?focusedCommentId=45688)에 추가 안내와 검증을 기록했다. 기존 완료 유지. PR 개설 시점에 충돌 없음, 리뷰와 검사 대기. PR까지 요청으로 병합·배포·자동 추적 없이 중단. 다음 지시 시 PR 상태부터 확인한다.
- **2026-12-15 18:00 KST** [PR #5072](https://github.com/Innvoaid/dentlink-client/pull/5072) `feat/DL-17717@d97ff108d`가 [release/v1.97.0@c84ea0453](https://github.com/Innvoaid/dentlink-client/commit/c84ea045341656c41f5ee38282d792837a99055e)에 스쿼시 병합됐다. GitHub와 Git에서 확인했다. 검증한 브랜치와 병합본의 전체 파일 트리가 `c788bead0`으로 같다. 사용자가 배포 진행 중이라고 알렸다. 배포 결과는 확인하지 않았다.
- **QA 중점** — 리메이크 배정·원주문 정보, 피드백 날짜와 긴 문구, 좁은 화면의 레일, 링크톡 일반 입력과 서포트 전달, 첫 모달과 이전·닫기 시 스크롤 복귀를 확인한다. 링크톡 전체 스티키는 이번 QA 대상에서 제외한다.

### 릴리즈 통합과 튜토리얼 검증

- `68e575aa3`에서 삭제된 SvgNewMessage를 제외하고 QA 아이콘 25개와 릴리즈 변경을 반영해 아이콘 타입 목록을 재생성했다. `5b6cc3ccd`에서 후속 릴리즈 #5071을 통합했다. 충돌 표시는 없었지만 주문 상세 입력창 스타일이 서포트 전달에도 적용됐다. 일반 입력만 글자 16px·세로 여백 16px, 서포트 전달은 릴리즈 14px·12px로 분리했다.
- 사용자 확정 사항은 기공소 주문 상세에만 적용한다. `203146cce`에서 닫기·완료·만료 시 실제로 닫히면 페이지 맨 위로 부드럽게 복귀한다. `66354c9f2`에서 첫 진입과 이전으로 첫 모달에 돌아갈 때 스크롤 0 도착 뒤 모달을 표시한다. 단계 번호를 고정하지 않고 다음·이전 대상까지 필요한 만큼 움직인다. `d97ff108d`는 종료 시점 모의 테스트 정리다.
- FE 판단으로 DLOS Tutorial에 선택 옵션 scrollIntroToTop과 scrollBehavior를 뒀다. 기본 동작은 유지한다. 모달 대기 중 투명 레이어로 입력을 막고 이동 중에는 대상 위치를 추적한다. 단계 전환·상단 복귀 후 모달 표시는 거리별 200~400ms, 안내 종료 후 복귀는 브라우저 기본 부드러운 스크롤이다. 동작 줄이기에서는 즉시 이동한다.
- Chromium에서 실제 컴포넌트와 모의 주문 배치로 첫 진입, 이전 후 모달 표시, 긴 거리·반대 방향 이동, 이동 도중 닫기, 완료, 긴 카드 읽기, 동작 줄이기를 확인했다. 서포트 입력은 실제 스타일과 모의 상태로 대조했다. 실계정·서버 데이터 변경이나 통합 E2E는 실행하지 않았다. DLOS 536건, Lab 관련 206건(테스트 수정 후 안내 11건 재확인), E2E 도구 252건, 3개 서비스·DLOS·E2E 타입 검사, 푸시 가드 NO_IMPACT 및 훅 통과.

### 링크톡 스티키 보관과 재개

- **보관 위치** — 이 Mac의 웹 저장소에 `3191cb83dfae22adc5cf284409600e977f347bfd`로 스태시했다. `5b6cc3ccd` 기준 `lab/src/components/OrderDetailLinkTalk/OrderDetailLinkTalk.tsx` 한 파일이며 주문 상세 Main은 변경하지 않았다. PR과 릴리즈에 포함되지 않았다. 개인 원격에는 위치와 사양만 기록한다.
- **재개 순서** — 요청이 있을 때 해시로 스태시와 작업 중인 변경을 먼저 확인한다. 병합본과 동일한 파일 트리에서 스태시 패치의 `git apply --check`가 통과했다. 재개 시 대상 기준에서 다시 검사하고 서포트 입력 스타일 분리를 유지한다. 검증까지 원본 스태시를 보존한다.
- **예비 복원본** — 스태시가 없을 때만 [초기 패치](/Users/parkjongsun/.codex/memories/extensions/ad_hoc/notes/20261215-172646-dl17717-linktalk-sticky-restore.md)를 참고한다. 서포트 통합 전 `c721b1a80` 기준의 파일 SHA-256은 `9daf6122cec035da3da9b1fdfec49d558888b753707ffc30dbb5ab7cb2258b8b`다. 두 복원본을 중복 적용하지 않는다.
- **링크톡 스티키 도입 판단** — 사용자는 향후 변경으로 고정이나 스크롤 보정이 일시적으로 어긋날 가능성만으로 도입을 포기할 필요는 없다고 판단했다. CSS sticky로 고정하고 IntersectionObserver·ResizeObserver로 전환과 높이 변화를 감지한다. 매 스크롤마다 직접 계산하지 않아 성능 우려는 낮아 보이나 별도 성능 측정은 하지 않았다. 현재는 검토 기록만 남기며 실제 도입은 보류한다.
- **재개 시 유지보수 기준** — 적용할 때 다음 작업자가 놓치지 않도록 관련 코드 주석이나 개발 문서에 의존성과 확인 항목을 남긴다. 주문 상세 헤더 높이·상하 여백·스크롤 부모·열 배치 변경 시 고정과 해제, 헤더·입력창 노출을 확인한다. 공용 링크톡 목록의 `.item-display-view-scroll-container`가 바뀌면 하단 보정이 생략될 수 있다. 최신 글을 보고 있을 때와 과거 글을 읽을 때의 위치, 낮은 창에서 답장·첨부와 입력·전송 접근성을 확인한다. 선택자 의존은 공용 목록 ref 등으로 줄이는 방안을 재개 시 검토한다.
- **동작** — 처음과 복귀 시 기존 왼쪽 정보 열 높이에 맞춰 760~1,020px. 배송은 흘려 보내고 두 열에서 링크톡 상단이 주문 헤더 아래 30px에 닿을 때만 하단 60px을 남기고 높이를 제한한다. 원래 영역을 유지해 본문 길이 변화를 막는다. 한 열·모바일은 기존 동작이며 창 높이 600px 미만에서는 고정하지 않는다. 600px 예외와 여백 처리 방식은 FE 판단이다.
- **검증과 우려** — 타입·린트·관련 129건 통과. 실제 스타일과 훅을 이용한 Chromium 모의 레이아웃에서 짧고 긴 주문, 배송 높이 변경, 본문 길이, 한 열 전환과 고정/복귀를 확인했다. 실제 계정·대화 연동 검증은 별도다. 768px 창에서 최신보다 150px 위를 읽다 고정 해제 후 재고정하면 최신으로 이동함을 재현했다. 450px·900px 위는 유지됐다. 커진 목록에서 스크롤 한계에 닿은 상태를 최신 열람으로 판단한다. 600px 창에서 큰 입력을 가정하면 목록이 55px까지 줄었다. 하단 보정은 공용 목록의 CSS 선택자에 의존한다. 재개 시 이 두 UX와 실제 답장·첨부를 먼저 확인한다. 추가 보완 작업은 보류했다.
- **공통 지침** — `DEVELOPMENT_STYLE.md`의 `Layout, Table, And Scroll`과 `Interaction Components`에 스크롤 의존성 기록 및 단계 이동 검증 기준을 반영했다. 이 화면의 수치와 모달 복귀 정책은 주문 상세에 한정한다.

## 2026-12-15 · 기공소 웹 주문 상세 QA 보완 PR #5072 · 병합 전 브레이크포인트

- **확인한 것** — [웹 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360) 직전 13개 영역의 주요 설명 ID·내용, 최근 댓글·답글 50건, 최근 노드 ID를 확인했다. 최신 댓글 2047105793은 이미 반영한 원주문 정보, 최신 1688:36092는 검토한 피드백 수정됨 레이어다. 추가 작업 요청은 발견하지 못했다. 노드 ID만으로 기존 요소 안의 모든 편집을 판정할 수는 없다.
- **커밋·푸시** — [PR #5072](https://github.com/Innvoaid/dentlink-client/pull/5072) 정식 리뷰 대상. `feat/DL-17717@c721b1a80` → `release/v1.97.0@c71e39c8c`. [기존 웹 워크트리](/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client). 새 커밋은 아이콘 `2b6254bef`, 공용 DLOS `545e1bbc6`, 웹 `eff2ee0a7`, 릴리즈 통합 `c721b1a80`. 로컬·원격 일치와 깨끗한 작업 트리 확인. 과거 스쿼시 병합 이력이 커밋 목록에 보인다. 120개 중 릴리즈와 같아진 CalendarDateGrid를 제외한 119개만 실제 차이(Lab 44, DLOS 18, 아이콘 52, 공용 링크톡 4, 직원 비교 테스트 1).
- **스쿼시 검증 및 이후 기준** — 릴리즈 병합 후 웹 QA는 기존 워크트리에서 해당 원격 릴리즈 최신 커밋으로 새 브랜치를 만들어 같은 릴리즈로 PR한다. #5072는 기존 브랜치를 재사용해 이전 58건을 포함한 62개 커밋이 보인다. 릴리즈 `c71e39c8c`에 QA만 적용해 달력 조정과 회귀 테스트를 포함한 전체 Git 트리가 GitHub 예상 병합 트리 `3ca90ad74`와 일치했다(119파일). 현 head `c721b1a80`은 PR 교체 불필요. guard·verify 통과, 확인 당시 리뷰 승인 및 CodeRabbit 대기. 실제 병합·배포 없음.
- **된 것** — 상단·상태 배너·의사·치식도·배송·피드백·리메이크·레일·링크톡의 웹 시안 및 동작 보완. 담당자·책임자는 선택 역할만 즉시 저장한다. 원주문과 달라진 역할은 원주문 정보의 디자인 승인 아래 책임자→담당자 순으로 0~2행이다. 피드백 날짜는 오른쪽 상단에, 긴 평가와 키워드는 가용 폭 기준으로 배치한다. 코멘트는 두 줄에 더보기를 겹치지 않게 표시한다. [시안·실측](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17717-design-coverage.md) · [시안 없는 조건부 동작](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17717-figma-gaps.md).
- **검증** — 릴리즈 통합 후 기공소 웹 335, DLOS 534, 배정 판정 11, 아이콘 2건이 통과했다. 한영 주문 번역 키·변수 1,135개 일치, 치과·기공소·어드민·DLOS 타입, 수기 파일 포맷과 변경분 공백 검사 통과. 린트 경고가 있으나 푸시 훅 통과. E2E 타입 검사와 도구 테스트 252건 통과. E2E 영향 가드 NO_IMPACT. 생성·배송·상태·링크톡·피드백 경로의 선택자·문구·API를 대조했으며 E2E 파일 변경은 없다.
- **남은 것** — 사용자 요청은 PR 생성까지. 병합·배포하지 않았다. PR 생성 직후 GitHub에서 충돌 없음, 필수 리뷰 미완료, guard·verify 및 CodeRabbit 대기로 확인했다. 다음은 사용자 요청 시 웹 PR 리뷰 및 QA 대응이다. 웹 배포 트리거는 develop·stage의 lab/** 경로 등이다. 실제 주문 저장·발송·업로드·물리 출력·특수 CAD·스테이징 전체 E2E는 별도 단계다. 앱은 별도 세션에서 관리한다.
- **공유해야 할 정보** — 디자이너에게는 리메이크 추가금 이력과 좁은 폭의 표시 기준, QA에는 담당자·책임자 변경과 원주문 비교, 파일 회차, 피드백과 모달·레일 동작이 중점이다. 새 BE·PM 결정 요청은 확인되지 않았다.
- **문제** — 링크톡·추가금 3개 파일은 이전 스쿼시로 충돌했으나 릴리즈와 작업 전 파일이 같음을 확인해 검증한 수정본을 유지했다. 달력 3개 충돌은 릴리즈 공통 주 수 로직과 inline 홈 달력을 유지하고 compact 화살표만 분리하여 해결했다. 회귀 검사를 추가했다.
- **임의로 한 것** — 기존 판단은 바로 아래 검수 기록 참조. 이번 통합에서는 중복 주 수 계산을 제거하고 홈 달력에 별도 화살표가 전파되지 않게 했다. 새 기능 추가·강제 푸시·릴리즈 직접 반영 없음.
- **아직 켜져 있는 것** — 웹 전용 검증 서버·탭·임시 파일은 정리된 상태다. 사용자 창을 조작하지 않았다. 종료 시점에 로컬 3005 포트 리스너는 확인되지 않았다. 새 실행·배포·자동 추적 없음.

## 2026-12-15 · DL-17718 기공소앱 주문 상세 시안 보완 PR #70 · 병합 전 브레이크포인트

- **확인한 것** — [앱 주문 상세](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=109-13089)에서 최종 검수 이후 직접 하위 항목 83개 ID·이름·크기와 관련 댓글·답글 19건에 차이가 없었다. ID 대조만으로 기존 노드 안의 편집 전부를 확인할 수는 없다. [원주문 정보](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=360-67394)와 피드백·승인·추가금·모달 등은 이전 검수 근거를 재사용했다. 로컬 검수 자료 `~/.codex/visualizations/2026/12/14/01a272c6-d15c-7913-9406-bf76d60c7c51/DL-17718-order-detail-icons.html`에 모의 주문 121쌍, 아이콘 등 89건, 시안 목차 270개가 있다. 목차 전체를 기기에서 모두 검수한 것은 아니다.
- **커밋·푸시** — [PR #70](https://github.com/Innvoaid/dentlink-lab-app/pull/70), `feat/DL-17718@12f9f6b` → `release/v1.1.1@e39eafb`. 기존 워크트리 `~/Repository/worktrees/dentlink-lab-app-dl-17718`에서 대시보드 #69가 반영된 릴리즈를 기존 작업 브랜치에 통합했다(`838b7e7`). 공용 UI·아이콘 `32a6c55`, 본문·배정·승인과 시트 `80f83a2`, 이전 회차 추가금·첨부 `afdbae0`, 피드백 `12f9f6b`. #67 스쿼시 병합 이전 커밋이 이력에 남아 있으나 실제 릴리즈 대비 112파일(+1599/−938)이며 통합 전후 변경 내용과 PR 파일 목록 일치. 원격·로컬 일치, 작업 트리 깨끗함. Ready for review, 병합 가능 확인. PR 병합·CodePush·배포 없음.
- **된 것** — 책임자 없음 고정 첫 행, 직원 중 두 역할 모두 본인 우선·실제 배정에 체크. 리메이크 상단은 현재 회차만, 추가 정보의 디자인 승인 아래 원주문 책임자→담당자 중 직원 ID가 다른 항목만 0~2행. 원복 시 사라지며 원주문 책임자가 없었으면 책임자 없음으로 표시. 이전 회차 추가금 이력·건너뜀 종류·파일·메모·타임라인과 배송 달력, 긴 값, 아이콘·간격·선택 상태 보완. 관련 Jest 21개 묶음 267건과 변경 TS/TSX 87개 ESLint, diff 검사 통과.
- **남은 것** — 다음 시작은 사용자 지시에 따라 PR 검토 또는 병합 여부 확인. 12/14 배포본에는 이 변경이 없다. 별도 승인 전 병합·배포·리뷰 모니터링 금지. 모의 주문 검증 뒤 릴리즈 통합 시에는 자동 검사만 했다. 실제 읽음·배정 변경과 원복, 계정별 권한, 키보드와 화면 왕복, 첨부·링크톡·배송 조회는 실제 계정 QA에 남는다. 같은 주문·직원으로 웹과 앱을 함께 보면 읽음이 공유된다.
- **공유해야 할 정보** — 디자인은 정산 항목이 전혀 없을 때 모의 주문에서 회색 박스가 남은 사례를 실데이터에서 확인한 뒤 정책 결정. QA는 현재·연관 피드백의 날짜와 NEW, 배정 표시, 이전 추가금, 타 기공소 제한을 우선 점검. [DL-17718](https://innovaid.atlassian.net/browse/DL-17718)은 기존 배포분 READY FOR QA 유지. 이번에는 외부 댓글과 Jira 변경 없음.
- **문제** — 릴리즈 기준과 동일한 타입 오류 24건(기존 10건과 #69 반영 후 공용 번역 등록 중복 14건). 전체 Jest는 44개 묶음 508건 통과, 기존 App.test.tsx의 RNGestureHandlerModule 초기화 실패 1개 묶음. Prettier는 일반 소스 83개 통과, SVG 색인과 번역 파일 4개는 기존 서식 차이 유지.
- **임의로 한 것** — 피드백 예시가 없는 조합은 사용자 확정 의도에 따라 주문번호·평가를 좌측 위에서부터 채우고 NEW·일시·수정됨은 우측 상단에 둔다. 가용 폭이 좁으면 평가 묶음을 아래로 보낸다. 더보기는 두 줄에 실제로 들어가게 측정한다. 공통 토스트와 기존 메모 1개·500MB 한도를 유지했다. 임시 검증 코드·테스트 변경은 제품에 포함하지 않았다.
- **아직 켜져 있는 것** — 이 작업의 Metro와 두 검수 기기는 종료 상태. 자동 추적 없이 다음 지시 대기.

## 2026-12-15 · 기공소 웹 최종 검토와 좁은 폭 보완 · 미커밋

- 웹 `feat/DL-17717` @ `7f8ac83eb`. 120개 로컬 파일(기공소 44, DLOS 19, 아이콘 52, 공용 UI 4, 배정 테스트 1). 스테이징·커밋·푸시·PR·배포 없음. 최근 Figma 댓글·답글 50건은 직전 확인과 같았다. [주문 상세](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360) 13개 영역의 기존 기록, 현행 설명과 12개 관련 노드, 조건·권한과 공용 변경을 다시 확인했다. [검수표](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17717-design-coverage.md) · [시안 누락과 기존 기능](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17717-figma-gaps.md).
- 웹 공통 피드백 본문의 더보기가 둘째 줄 끝 글자와 말줄임표를 가렸다. 접힌 상태에서 버튼 실제 폭을 따로 확보했다. 전체 폭 기준 두 줄 초과 여부만 측정하고, 더보기·접기를 점검하는 회귀 테스트를 추가했다. 헤더는 CSS로 우상단 정렬하며 598px 분기를 두지 않는다. [좁은 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1139-30268)의 긴 문단은 웹의 기존 두 줄 합의를 유지한다. 둘째 줄이 짧아도 더보기는 우측이다.
- [배정 메뉴](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1627-8362) 320px 창의 왼쪽 8px 잘림을 수정했다. 화면이 336px 미만이면 주문 상세에 한해 DLOS 여백 8px씩을 남겨 폭을 줄인다. 그 밖은 320px이다. [링크톡](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104884) 번역 버튼은 내부 태그 덮어쓰기 대신 DLOS iconSize로 20px 지정. 아이콘 25종 생성·사용·내보내기 확인.
- 로컬 내장 브라우저에서 실제 React 컴포넌트와 모의 데이터로 한영 피드백 폭 320·420·1112, 배정 메뉴 폭 320·420·650, 역할별 선택값과 재선택 무요청, 링크톡 320·398·400 헤더와 스위치 전환을 확인했다. 임시 서버·탭·파일 정리. 사용자 3005와 Chrome은 조작하지 않았다. Lab 334, DLOS 529, 원주문 배정 11, 아이콘 2건 통과. Lab·DLOS·아이콘 타입, 한영 1,146키와 변수, 수기 소스 포맷, 공백 검사 통과. 린트 오류 0, 기존 경고 Lab 3·DLOS 4·공용 UI 10. 자동 생성 icon-type.ts 한 줄 형식은 원본 유지.
- 앱 소유 세션에 동일 기준과 이번 두 사례를 전달했다. 앱 완료 판정은 별도다. 웹에서 새로 결정이 필요한 정책은 발견하지 못했다. 실주문 변경·실물 인쇄·특수 CAD·스테이징 전체 화면 검증은 별도다. 다음은 사용자 로컬 확인 또는 별도 승인 후 커밋 준비.

## 2026-12-15 · 피드백 상단 정렬과 긴 평가 줄바꿈 반영

- **의도와 승인**. [피드백 아이템](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=704-15036) 및 [420px 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1139-30268). 디자이너의 목적은 주문번호 등 선택 데이터가 달라져도 정렬을 유지하는 것. 시안은 모든 조합을 담지 못하므로 빈 줄과 좁은 열을 피하는 반응형 보완을 사용자 승인으로 적용했다. 좁은 폭 설명은 날짜를 아래로 적었지만 그림과 확정 의견에 따라 날짜를 우상단에 유지한다. 시안이 있는 다른 화면을 임의 변경할 근거로 삼지 않는다.
- **웹 동작**. 현재·연관 공통으로 오른쪽 맨 위에 NEW(있을 때)와 일시·수정됨을 나란히 둔다. NEW가 사라져도 일시는 유지한다. 왼쪽에 연관 주문번호 링크가 있으면 그 아래에 평가, 번호가 없으면 평가부터 위에 채운다. 현재 주문은 응답에 번호가 있어도 링크 없음. 번호가 없고 남은 폭이 부족한 경우만 평가와 키워드를 함께 다음 줄로 내려 전체 폭을 쓴다. 회차·날짜 판정과 읽음·첨부는 유지한다. OrderFeedbackItem.tsx에서 CSS flex-wrap과 실제 내용 너비로 판단한다. 598px 등 고정 분기, 별도 JS 크기 측정 없음. [전후 비교](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17717-feedback-width.html).
- **확인**. 실제 로컬 Chrome 현재 1건·연관 4건. 837px 현재 항목에서 평가와 일시가 위 12px, 839px 연관에서 번호·일시는 12px, 평가는 38px로 확인. 제품 컴포넌트로 만든 모의 현재/연관 18개 조합을 320·420·1112px에서 실측. 일시 위 12px·오른쪽 16px 유지, 가로 넘침 없음. 420px의 긴 키워드 5개는 4줄에서 2줄로 줄었고 짧은 평가는 일시와 같은 줄. 1112px에서 번호 없는 긴 평가도 첫 줄. 앱 세션 01a272c6-d15c-7913-9406-bf76d60c7c51에 앱 시안도 모든 데이터 조합을 담지 못할 수 있으니 같은 의도로 검토·반영하도록 전달. 앱 결과는 별도.
- 레일은 추가금 이력과 별개. Chrome에서 긴 선택값으로 폭 399px에 내용 758px이 된 문제를 확인. 추가금 그리드의 열 최소폭을 0으로 잡아 DLOS Select 말줄임이 작동하도록 하고 패널 본문은 긴 단어를 줄바꿈했다. 기존 세로 스크롤과 공유 컴포넌트 유지. 모의 데이터로 레일 5종 400·320px 모두 가로 초과 0px, 선택값과 파일명 말줄임 및 하단 액션 확인. 실제 주문 저장 없음.
- Lab 17묶음 136개, 타입, 해당 파일 ESLint·Prettier, diff 검사 통과. 앱 세션에 피드백·긴 내용·조건별 누락 점검과 사용자 정정 요청 전달. 앱 검증은 별도. 임시 표본 서버·탭 종료, 사용자 3005 창 유지. 웹과 기록 모두 미커밋.

## 2026-12-15 · 리메이크 원주문 배정 표시 이전과 조건부 기능 점검

- 사용자와 디자이너의 [최신 원주문 정보 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1319-29613) 및 댓글 2047105793 반영. 기존 상단 ‘원주문 담당·책임’ 유지 방침을 대체한다. 웹 상단은 현재 회차만, 추가 정보 → 원주문 정보 → 디자인 승인 다음에 원주문 책임자, 원주문 담당자 순으로 0~2행이다. 현재 회차와 원주문의 직원 ID를 역할별로 비교한다. 동일·원복·일반 주문·회차 담당자 누락·배정 기능 없는 공유 기공소는 미표시. 원주문 책임자 미지정 상태에서 새로 배정하면 ‘없음’, 반대는 원주문 이름을 표시한다. 이력 안의 담당자/책임자, 기존 WebView 유지.
- 개편 전 e460fd9f3과 조건별로 대조했다. 이전 회차 추가금 이력 설명과 요청 수 및 상태·회차 구분을 복구했다. 전용 시안이 없어 기존 배송 이력의 펼침 UI와 파일 패널의 회차 표현을 적용했다. 승인 건너뜀은 디자인·시술 종류를 복구하고 리메이크 제목도 종류에 맞췄다. 클릭·수집은 계속 차단한다. 상태 변경·취소 모달, 스캔 임시 접수·삭제, 리메이크 편집, 덴처·밀링 등 기존 기능 유지. [누락 점검표](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17717-figma-gaps.md). 앱 세션 01a272c6-d15c-7913-9406-bf76d60c7c51에 최신 시안 및 책임자 먼저의 확정 순서로 정정 전달. 앱 반영은 별도.
- 웹 feat/DL-17717@7f8ac83eb 누적 120파일 로컬 변경, 스테이징 0. 미커밋 유지. Lab 타입, 관련 Jest 15묶음 124건, 공용 배정 비교 Vitest 11건, 이번 Lab 변경부 ESLint·포맷, 주문 한영 1,146키·변수, git diff --check 통과. 모의 컴포넌트 웹 실측 결과 2행 360×336, 1행 360×275, 0행 360×214px. 승인 설명 펼침·접힘, 추가금 이력과 건너뜀 표시 확인. 실서버 변경 요청·출력·배포 없음. 임시 검증 탭·서버·표본 정리, 사용자 Chrome·3005 유지.

## 2026-12-15 · 새 구현부터 시안 기준 적용 및 리메이크 원주문 표시 확인

- 사용자 공통 지시를 AGENTS.md에서 DEVELOPMENT_STYLE.md의 Figma And QA로 연결했다. 웹·앱 모두 첫 구현에서 디자인 시스템 컴포넌트·옵션·상태·실제 출력을 맞춘다. 기능, 조건부 정보·권한, 시각 검증을 분리한다. 기존 코드에만 있는 표시도 먼저 보고하며 사용자 지적이 있으면 같은 원인이 있는 다른 곳을 확인한다. 앱 담당 세션에 공통 요청과 원주문 표시 확인 전달. 앱 결과는 별도.
- [리메이크 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=891-51345)과 주문 상세 페이지의 텍스트 9,943개에서 ‘원주문 책임’·‘원주문 담당’ 안내는 없었다. 개편 전 e460fd9f3에도 OrderAssigneeBar의 originalNotes에 해당 안내가 있었다. 원주문과 현재 회차의 각 직원 ID가 다를 때만 원래 직원 이름 또는 ‘원주문 책임자 없음’을 표시한다. 이번에는 확인 요청이라 보존. 시안 적용 완료와 구분한다.
- 추가금 폼의 하단 버튼과 정산액 간격, 수량 120×36, 안내문, 거절 상태를 보정했다. 웹에 한정해 DLOS NumberInput의 스타일을 확장했고 공용 EmptyState의 숫자 height에 px을 적용해 누락되던 높이를 복구했다. 파일·메모·추가금 200px, 타임라인 300px 사용. 실제 렌더는 모의 데이터로 추가금 5개 상태를 검증했다. 기본 438, 입력 614, 이력 카드 95·91·170, 빈 상태 200px. 요청 조건과 정산식은 그대로다.
- 웹 feat/DL-17717@7f8ac83eb, 누적 117파일 미커밋. Lab 타입·135건, DLOS 타입·529건, 한영 1,143키·변수, 변경부 포맷·린트 오류 0(기존 경고 3), 공백 검사 통과. [시안 대조표](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17717-design-coverage.md). 전용 탭과 3731만 종료하고 사용자 3005는 유지했다. 실주문 계정별 조합, 실제 저장·출력·CAD 및 전체 재배포 검증과 구분한다.

## 2026-12-15 · 웹 시안 재검수와 가격 표시 확인 · 미커밋

- 웹 `feat/DL-17717@7f8ac83eb`에 누적 115개 로컬 변경(Lab 42, DLOS 17, 아이콘 52, shared/ui 4). 추가 스테이징·커밋·푸시·배포 없음. 사용자 3005와 Chrome 유지, 전용 3731과 검증 탭 종료. [검수 내역](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17717-design-coverage.md)에 13개 영역과 69개 댓글·답글 검토, 코드·모의 화면·기존 검증 구분 및 예외 기록.
- 책임자 없음이 첫 항목이고 실제 직원 중 본인 우선. 긴 주문명에서도 날짜 유지. 피드백 날짜는 [넓은 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-100934)에서 평가 행 우측, 번호·NEW는 그 위다. 내부 598px 이상에서 키워드만 줄바꿈하는 기준은 FE 판단(450+12+136). 바깥 880·715 카드에서 우측 여백 16px, [좁은 항목 420](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1139-30268)에서 넘치면 아래 줄. 사진·뷰어, 인쇄·QR·더보기, 의사 선택, 달력·이력, 메모, 추가금, 웹 문구도 보정. 더보기 호버·희망일 마커와 범례의 색상은 그림 우선. 앱 세션에 검수 요청과 책임자·날짜·가격 사항 전달. 앱 완료 판정은 분리한다.
- 가격은 개편 전 `e460fd9f3`에서 LAB이 상세·추가금 탭에 함께 표시한 주문 요약이 지금 [추가 정보](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=619-36755)로 이동했다. 상품 정산단가×수량+옵션 정산액, 추가금, 할인은 기존 표시. 치과 총액·크레딧과 PVS 요금 제외. EDITOR 요약 미표시, 타기공소 금액 가림. 별도 추가금 요청 탭과 구분. 금액 계산·권한 변경 없음.
- 최종 Lab 타입과 20묶음 135건, 별도 임시 모의 렌더 11건, 한영 1,141키·변수, 공백 검사 통과. Lab 린트 오류 0, 기존 경고 3. 실제 주문 저장·출력·CAD·전체 튜토리얼 재실행이나 배포 검증은 이번 범위에 포함하지 않았다. 다음은 사용자 로컬 점검과 피드백이다.

## 2026-12-15 · 피드백에서 발견한 아이콘 차이와 웹 리소스 재검수 · 미커밋

- 웹 `feat/DL-17717` @ `7f8ac83eb` 누적 113개 파일이 로컬 변경 상태다. Lab 40, DLOS 17, 공용 UI 4, 아이콘 52(원본 25개와 생성 컴포넌트 25개, 인덱스·타입). 스테이지·커밋·푸시·배포 없음. 사용자 브라우저와 3005 서버는 건드리지 않았다.
- 사용자가 지적한 [연관 피드백](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=706-15235)의 새 창은 기존 유사 아이콘을 잘못 선택했다. 대각선 새 창, 사각 점 안내, 각진 화살표로 수정했다. 사진 뷰어는 아이콘 원본이 같아도 기본 버튼이 크기를 22px로 덮었다. 32px 버튼 안에 다운로드·닫기 22px, 축소·확대 18px, 이전·다음 20px로 보정했다.
- 리메이크의 대각선 클립과 메모의 세로 클립, 파일 다운로드·선택, 환자 목록 상태, 진행 단계, 승인 배너, 타임라인, 담당자·책임자, 의사 변경, 레일·추가금·달력·배송 등을 대조했다. [파일 일부 선택](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=597-20744) 때 전체 선택의 시각 표시는 회색 체크, 접근성은 mixed 유지. 다른 화면의 DLOS 기본 아이콘은 유지하고 주문 상세에서 옵션으로 지정한다. 신규 DLDS·CDN 자산 없음.
- 따로 놓인 이전 예시 `633:25277`과 `633:18867`은 '피드백 전체 보기' 패널이 있다. 현재 웹 [피드백 화면](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-100934)과 전용 컴포넌트 `704:15036` 기준으로 현재·연관 두 카드를 유지했다. 별도 패널은 추가하지 않았다. 튜토리얼 그림 속 달력은 실제 배송 버튼과 구분했다.
- React가 생성한 SVG 58종을 Figma 70개 사례와 같은 크기로 래스터화해 모양을 대조했다. [수정 전후 비교 그림](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17717-icon-qa.png) · [노드와 측정표](/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/dl17717-icon-audit.md) (이 Mac 로컬). 정규화한 알파 차이는 0~0.70%로 페이지 일치율이 아니다. 모의 응답으로 실제 컴포넌트의 HTML·스타일을 브라우저에서 검사했다. 펼침·접힘 20px과 방향, 주문번호 및 안내 14px, 뷰어 6개 버튼 크기와 색을 확인하고 임시 탭과 서버는 종료했다. 실주문 전 상태, CDN 원본, 특수 뷰어 전체 픽셀 검증은 미포함이다.
- 앱 세션에 실제 도형, 상속 색·크기, 상태별 차이 확인을 전달했다. 앱 검증은 별도다. 공유 기준은 DEVELOPMENT_STYLE.md에 반영했다. 다음은 사용자 로컬 확인, 추가 요청 전 미커밋 유지.
- 최종 검사로 기공소 웹 19개 묶음 133건, DLOS 58개 묶음 528건, 아이콘 2건이 통과했다. Lab·치과·어드민·DLOS·아이콘 타입, 포맷, git diff --check 통과. Lab 린트 오류 0건, 기존 Header 훅과 추가금 목록 훅 의존성 경고 3건이 있다.

## 2026-12-15 · 기공소 웹 디자인 QA 전 대조 결과 · 미커밋

[기준 페이지](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360) · 웹 DL-17717 · `feat/DL-17717` @ `7f8ac83eb` · [작업 위치](/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client)

**현재 위치**. 누적 47개 파일(Lab 37, DLOS 6, 공용 UI 4)을 로컬에서 수정했다. 스테이지·커밋·푸시·PR·배포 없음. 사용자 포트 3005와 Chrome은 유지하고 검증용 탭과 3731 서버는 종료했다. 기공소앱 세션에 공통 검토 기준과 후속 발견 사항을 전달했다. 앱 결과는 별도다.

**방법**. 시안의 보이는 레이어·컴포넌트 변형·간격·색·타이포그래피, 기존 댓글과 후속 안내를 대조했다. 실제 Chrome에서 기존 로컬 주문을 읽기 전용으로 실측했다. 별도로 실제 React 컴포넌트에 모의 데이터와 동작을 연결하고 상태별 HTML과 스타일을 브라우저에서 검사했다. 이 검사는 실서버에서 모든 동작을 실행한 결과와 구분한다. 앞선 30개 화면 및 리메이크 19개 상태와 이번 21개 기본 상태는 중복이 있다. 긴 이름·파일 40건·긴 피드백·의사 빈 검색·대화·이력·달력과 폭별 사례를 추가 확인했다.

| 확인한 구역 | 결과와 근거 |
|---|---|
| [기본 화면](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104884) | 실제 본문 최대 1,300, 왼쪽 880, 사이 20, 오른쪽 400px. 배경 #F9F9F9. 가용 폭 1,920·1,670·1,190·900에서 모의 배치와 문서 가로 넘침 확인. 가용 폭 1,190에서 레일 개폐 전후 제품과 배송 위치 동일. |
| [헤더](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=792-54218) | 헤더 60px, 안쪽 여백과 액션 간격, 인쇄·상태 변경 진입점 대조. 인쇄물 출력은 하지 않음. |
| [주문 상단](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=790-43490) | 치과·의사 라벨은 한 줄, 긴 이름은 줄바꿈. 담당자·책임자는 선택 즉시 해당 역할만 저장. 중복 모달 삭제. 취소창 딤은 실제 Chrome에서 상단·본문·좌우 모두 덮는지 확인. |
| [책임자 없음](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1627-8362) | 미지정 트리거·체크·직원 우선순위·메뉴 높이 대조. 아바타 테두리와 자간 보정. 저장 실패 및 중복 방지 테스트. |
| [환자 정보](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=955-77087) | 본문 위 패널, 환자·케이스·주문 행 글자와 간격. 실제 주문 이동이나 수정은 하지 않음. |
| [상태 배너](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=698-24564) | 승인·거절·취소·보류 문구와 배지, 카드 겹침 10px. 기존 비포털 모달을 가두던 상위 레이어 격리 제거. |
| [리메이크](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=891-51345) | 회차·승인 배너·정보 행·승인 조건·첨부 진입 대조. 앞선 조건부 표본 858px. 이번에 회차 칩, 현재 회차 기본 표시와 파일 목록을 재확인. CAD 배너와 목록은 확인했고 실제 CAD 뷰어 조작은 후순위. |
| [제품 요약](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-55197) | 기존 TeethLayer 배율 유지. 카드 880에서 치식도 배경 400×344, 715에서 255×344 확인. 기존 덴처 단계는 별도 상태 표본과 테스트 참조. |
| [주문 의사](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1561-33650) | 선호사항 비선택 색상, 목록과 빈 상태 대조. 실제 렌더 420×514, 행 380×65 네 줄에서 불필요한 스크롤 0. 검색 결과 없음 420×475, 안내 영역 380×221. |
| [피드백](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=704-15036) | 실제 연관 카드와 모의 긴 글, 주문 번호·키워드·날짜·더보기 스타일 대조. 정적 표본으로 더보기의 실시간 높이 감지까지 판정하지 않음. 읽음·N·수정됨 정책 유지. |
| [배송·달력](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=971-29439) | 출고 후 요약, 일정, 이전 배송 2건과 아이콘·행 간격 대조. 5주·범례 4종은 280×396, 범례 구역 254×55. DLOS 기본 6주 보존, 주문 상세만 해당 월을 포함하는 주 표시. 4·5·6주 마지막 날짜 테스트. |
| [레일](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=718-16502) | 빈 상태, 선택·회차·파일 40건, 메모 대기·입력·첨부·목록, 타임라인, 추가금, 추가 정보·주문 요약 대조. 파일 패널 67px은 업로드 날짜·서비스 포함, 메모·타임라인은 52px 간소화. 미리보기 동작과 다운로드 구분 유지. |
| [링크톡](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104884) | 실제 대화의 글자 차이를 확인 후 주문 상세 데스크톱에서만 보정. 모의 대화로 날짜 10px 한 줄, 메시지 14px, 첨부 안내 12px, 전송 16px, 입력부 132px 확인. 기존 공용 링크톡의 동작·직원 날짜 형식은 유지. 공용 UI에 스타일 적용 대상을 식별하는 속성·구분용 span만 추가. |
| [튜토리얼](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1377-25492) | 첫 진입·재진입 구성, 닫기와 다시 보지 않기, 코치마크 기준 대조. 이전에 합의한 위치 자동 보정·그라데이션·움직임 유지. 이번 정적 표본의 CDN 이미지 및 실제 순회는 새로 검증한 것으로 세지 않음. |

**시안과 달리 유지한 기준**

- 오른쪽 본문은 합의한 400px 기준이다. 시안 398px과 달라 최대 왼쪽 카드 880px과 882px의 차이가 있다. 치식도는 [최신 지시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1154-33052) 255~420px을 적용했다. 이전 원본의 최소값 247px과 다르다.
- 메모 한도는 시안 예시 10MB와 달리 승인된 500MB를 유지했다. PVS 행 배송 조회는 디자이너 별도 댓글에 따라 13px, 상단은 14px. 튜토리얼 제목은 [검정 요청](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1372-27559#2046950932)을 재진입에도 적용했다.
- 책임자 메뉴는 원본 기호의 ‘담당자 변경’과 구분선 대신 실제 웹 예시 ‘책임자 변경’과 구분선 없음에 맞췄다. 의사 변경 검색 결과 없음에서 유효한 변경 대상이 없으면 완료 버튼은 비활성이다. 사진 없는 직원은 기본 아바타를 쓴다.

**FE 판단과 검증 한계**. 월별 주 수 조정, 치식도 중간 폭의 제품 옵션 우선 배분(420px), 긴 이름 줄바꿈은 시안을 구현하는 과정에서 정했다. 링크톡 영문은 Lato 우선, 없으면 기존 Pretendard로 표시한다. 신규 폰트·CDN 파일·DLDS는 추가하지 않았다. 기존 공용 링크톡·WebView와 특수 뷰어는 남아 있다. 메모 임시 첨부 배경 #F6F6F7과 책임자 점선 등 일치 토큰이 없는 색은 해당 영역에서만 사용했다. 실제 CDN 이미지의 원본 대조, 실주문 저장·전송·파일 업로드·출력, 모든 프레임의 픽셀 단위 동등성은 이번 검사로 증명하지 않았다.

**검사**. Lab 19개 묶음 132건, DLOS 58개 묶음 527건 통과. Lab·치과·어드민·DLOS 타입 검사, 영한 주문 키 일치, 포맷·git diff --check 통과. Lab Header의 기존 경고 1건. 공용 UI 린트는 상위 ESLint 플러그인 중복 때문에 패키지 설정을 지정해 검사했고 변경 전과 같은 경고 10건, 오류 0건이다.

**다음**. 사용자의 로컬 확인과 후속 요청을 기다린다. 이 변경은 스테이징에 없다. 동일 브랜치에서 미커밋 변경을 보존하고 후속 커밋·배포 요청을 별도로 받는다. 웹·앱 공통 사전 검수 원칙은 DEVELOPMENT_STYLE.md에 기록했다.

## 2026-12-15 · 웹 상단 모달 겹침, 담당자·책임자 즉시 변경, 리메이크 재검수 · 미커밋

- 웹 feat/DL-17717@7f8ac83eb 누적 34개 파일 로컬 변경. 스테이징 반영 전이다. 작업자가 실행한 localhost:3005 및 Chrome은 유지했고 별도의 모의 화면 서버는 종료했다. 실제 주문 취소, 상태 저장 또는 직원 변경은 실행하지 않았다.
- 주문 취소창의 딤 위로 좌측 메뉴·상단 헤더·우측 레일이 보이는 것을 사용자의 Chrome에서 확인했다. 직전 로컬 수정에서 배너를 10px 겹치려 HeaderStack에 isolation, TitleCard에 z-index를 둬 카드 안의 기존 비포털 모달(주문 취소·상태 변경)이 갇혔다. 레일·튜토리얼 또는 딤 색상 결함이 아니다. 헤더의 레이어 격리를 제거하고 배너 테두리를 inset으로 바꿨다. 공용 모달·딤·z-index는 유지했다. 실제 열린 취소창 수정 전후 같은 네 지점(메뉴/헤더/본문/레일) 최상단 요소를 확인했고 수정 후 딤이 모두 가렸다. 실제 상태 변경 컴포넌트에 모의 주문을 넣어 가용 폭 1670/1245에서 레일 위 딤을 확인했다. 승인 배너 10px 겹침 유지. OrderHeader.test에 모달 조상 스타일 회귀 검사 추가.
- 추가로 코드에서 의사 변경·QR 인쇄·파일 및 피드백 사진·추가금·환자 정보는 포털 사용, 기존 배송 일정·링크톡 선호사항 모달은 헤더 외부에 렌더링됨을 확인했다. 전부 실주문으로 동작시킨 것은 아니다. 추후 포털 없는 창을 새로 격리된 레이어 안에 넣으면 재발 가능하다.
- [웹 선택](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=717-16017) 및 [미지정](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1627-8362). 개편에서 드롭다운 선택 후 기존 통합 변경창까지 열던 중복을 삭제했다. 웹은 고른 역할만 바로 저장, 같은 값은 요청 없이 닫기, 책임자 해제 null, 저장 중 재선택 방지, 실패 시 기존 표시 유지. 책임자 알림은 역할에 맞게 한·영 구분했다. WebView의 기존 단일 변경창은 유지했다. 메뉴 선택 이후 확인이 실제 필요한 삭제·취소나 인쇄 옵션은 보존했다.
- [리메이크](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=891-51345), 승인 864:50243, CAD 864:50636, 조건 864:49115. 모의 주문 리메이크 19상태를 대조했고 승인 조건 화살표 간격 4px·자간, CAD 첨부 전 하단 10px, 제작 가능 인라인 아이콘을 수정했다. 대표 4회차 주문의 1차 이력은 높이 858px 일치. 우측 열 400px 합의로 해당 본문 폭은 880px(시안 882px). 현재 회차 기본 / 선택 회차 첨부 파일 연결 유지.
- Lab 15개 묶음 112개, DLOS 58개 묶음 524개 및 두 타입 검사, 포맷과 git diff --check 통과. Lab 린트 기존 Layout/Header.tsx:67 경고 1건. 기공소앱 세션 01a272c6-d15c-7913-9406-bf76d60c7c51에 중복 단계·리메이크와 고정 영역 위 모달·닫은 뒤 복구 점검을 전달했다. 앱 결과는 별도. 다음은 사용자 로컬 확인 및 추가 피드백 대기. 제품·개인 기록 미커밋 유지.

## 2026-12-15 · 웹 디자인 재대조 2차 및 책임자 미지정 시안 반영 · 미커밋

- [웹 주문 상세](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360) 13개 섹션의 구조와 변경점을 비교했다. 페이지 원댓글 69개와 연결 답글 54개 검토. 모든 인스턴스 픽셀 동등을 의미하지 않는다. 사용자 후속 지시로 책임자 보류 해제. 공통 실측 원칙을 DEVELOPMENT_STYLE.md의 Web and app visual verification에 정리하고 기존 기공소앱 세션에 원칙과 책임자 후속 요청을 전달했다. 앱 코드와 기기 검증은 앱 세션 소관.
- [책임자 없음](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1627-8362) 시안으로 편집 가능한 웹 주문에서 미지정일 때도 지정할 수 있다. 미지정이면 없음이 첫 줄에 체크, 지정 상태는 기존 본인 다음에 없음 유지. 두 경우 직원 중 본인 우선, 원주문/리메이크 변경 확인 모달과 기존 수정 제한 유지. 목록 DTO에 사진 주소가 없어 기본 사람 아이콘 사용. DLOS에 없는 점선 #c7c7cc는 미지정 아이콘에만 적용. 공용 ActionMenu 간격은 기존 기본값 유지, 주문 담당자·책임자만 10px 사용.
- [디자이너 제목 색상 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1372-27559#2046950932)과 첫 진입 변경 기준으로 재진입 제목도 검정으로 통일했다. 재진입 원본은 보라색이 남았고, 문구는 기존 확정본 유지. 상태 배너와 카드 10px 겹침, 추가금 그룹·요청 간격·버튼과 빈 패널 수, 리메이크 테두리·CAD 목록 여백, 파일명 자간 0.15px 반영. CAD 파일명은 Lato 우선, 번들에 없어 미설치 환경에서 기존 Pretendard 사용. 링크톡 공용 메시지·날짜의 기존 DLDS 구현을 교체하거나 신규 DLDS를 추가하지 않았다.
- 모의 데이터와 실제 컴포넌트로 생성한 30개 로컬 렌더링 결과를 본문 가용 폭 1670/1190에서 검사. 모두 상단과 본문 표시 및 문서 가로 넘침 없음. 대표 실측은 미지정 버튼 110×34, 후보 5명 메뉴 320×398, 여는 간격 10(모의 좌표로도 확인), 승인·거절 포함 상단 약 211, 취소·보류 234, 리메이크 858, 펼친 CAD 169, 로컬 표본 파일 썸네일 32×32. 링크톡은 모의 대화 및 실제 날짜·말풍선 부분, 팝업은 모의 주문에서 확인. 실제 앱 연동, STG 로그인 주문, 실데이터 대화·파일, 튜토리얼 CDN 이미지 최종 표시는 미검증. 사용자 제공 개발 S3 직접 링크는 쿼리 유무 모두 HTTP 403으로 CDN 실패로 해석하지 않는다.
- 웹 feat/DL-17717@7f8ac83eb 누적 27파일 미커밋. Lab 15개 묶음 111개와 DLOS 58개 묶음 524개, 양쪽 타입 검사, 변경 파일 포맷·git diff --check 통과. 린트 오류 없음, 기존 Layout/Header.tsx:67 경고 1건. 검증용 파일 제거와 전용 서버 종료. 커밋·푸시·배포 없음. 다음 점검은 위 실데이터 및 서체 차이와 사용자 확인 후 진행한다.

## 2026-12-15 · 기공소 웹 주문 상세 디자인 재대조 중간 기록 · 미커밋

- STG에서 폰트·간격 불일치 제보. [주문 상세 Figma](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360)의 시안·설명·댓글을 검토했다. 기존 앱 세션 01a272c6-d15c-7913-9406-bf76d60c7c51에 앱 기준 대조·수정·미커밋 요청을 먼저 전달했다. 앱 검증 결과는 별도다.
- 기존 웹 워크트리 feat/DL-17717@7f8ac83eb 기준 lab·shared·clinic·admin이 origin/stage@713616a4a와 같음을 확인한 뒤 24개 파일을 로컬에서만 수정했다. 주문 상세에서 DLOS에 Next 폰트를 연결하고 리셋에 의해 풀린 굵기, 헤더·카드 여백, 상태·담당자·의사 선택, 제품·배송·피드백·링크톡 헤더, 레일과 패널을 조정했다. DLOS ActionMenu는 선택 표시와 포털 스타일을 선택적으로 받는다.
- 제품 요약 전용 시안 우선으로 옵션은 왼쪽 정렬. 합의된 오른쪽 열 400px과 치식도 배경 255~420px 유지. 중간 너비에서는 옵션에 최대 400px까지 우선 배정하는 보간 방식을 FE에서 정했다. 레일을 열어 카드가 715px이면 치식도 배경 255px, 옵션 400px. 본인 우선·권한·기존 액션·직원 날짜 정책 유지.
- Lab 108개, DLOS 524개 테스트와 타입 검사, 변경 파일 포맷 및 diff 검사 통과. Lab 설정으로 검사한 린트는 기존 Layout/Header.tsx:67 의존성 경고 1개. STG는 로그인 화면까지만 확인. 실제 컴포넌트를 모의 데이터로 렌더링한 로컬 브라우저에서 대표 상태와 반응형을 측정했다. 검증용 임시 파일은 제품 저장소에서 제거하고 전용 서버 종료. 다음 확인은 로그인된 실제 주문의 파일 썸네일·링크톡 대화와 나머지 상태. 커밋·푸시·배포 전이다.

## 2026-12-14 · DL-17877 배송 E2E 후속 릴리즈·stage 병합 완료, 사용자 결과 확인 대기

- 사용자 요청으로 [#5065](https://github.com/Innvoaid/dentlink-client/pull/5065)를 승인 대기 상태에서 관리자 스쿼시 병합해 `release/v1.97.0@336bc1b57`에 반영했다. 기존 `feat/DL-17877@ea7614046`은 로컬·원격 그대로 두었다. 제품 저장소 워크트리 깨끗함.
- 이전 `stage@da4973e50`에 별도 변경·열린 PR·보호 규칙이 없음을 확인하고 `refs/recovery/stage-before-dl17877-shipment-price-20261214`에 보존했다. 원격 stage를 기존 SHA 조건으로 삭제하고 최신 master `d77c0b80d`에서 미존재 조건으로 다시 만들었다. 이전 #5064와 동일한 앱 변경 해시, 가드 NEEDS_RUN 기록 및 검사 통과. 기존 린트 경고가 있었고 푸시 훅 통과.
- [#5066](https://github.com/Innvoaid/dentlink-client/pull/5066) 302개 파일이 로컬 비교와 일치. 첫 300개에 clinic 10·lab 132·admin 35개가 포함되어 세 서비스 배포 트리거에 해당한다. 23:42 KST 일반 병합 후 원격 `stage@713616a4a`의 두 부모는 master·릴리즈 순서이고 최종 트리는 릴리즈와 작업 브랜치와 동일하다. 이전 stage와의 차이는 E2E·문서 9개뿐이다. 실제 4010 제외 코드도 원격 반영 확인.
- 사용자 지시로 **병합 확인에서 종료**. 배포·STG E2E·슬랙 결과는 사용자가 확인한다. 수동 배포·실서버 테스트·결과 추적은 하지 않았다. 내일 사용자 공유 결과로 재개한다. 가격 조회 오류로 인한 배송 6건 제외는 전체 검증 완료가 아니다. 정상 가격이면 자동 실행되며 가격표와 서버 조회 조건의 원인 구분은 여전히 미확정이다.
- 후속 참고. #5065의 경미한 CodeRabbit 의견 2건은 이번 병합 요청에서 수정하지 않았다. [팀용 E2E 가이드의 조건부 제외 설명](https://github.com/Innvoaid/dentlink-client/pull/5065#discussion_r4914047874)과 [판정기 화살표 함수 표기](https://github.com/Innvoaid/dentlink-client/pull/5065#discussion_r4914047893)다. README·백로그·코드·PR 본문에는 제외 근거가 이미 있다.

## 2026-12-14 · DL-17877 배송 가격 조회 불가 조건부 제외 · PR #5065까지

- [12/3 19:06 KST](https://github.com/Innvoaid/dentlink-client/actions/runs/47080934552)가 마지막 STG 전체 판정 통과(104 통과, 기존 허용 제외 5). [12/4](https://github.com/Innvoaid/dentlink-client/actions/runs/47321506513)와 [12/7](https://github.com/Innvoaid/dentlink-client/actions/runs/47770618143)은 각각 102 통과·1 실패·1 미실행·5 제외. 세부 리포트 보관 만료로 같은 원인인지 미확인. 12/3과 12/14 첫 실패 사이 주문 옵션 검증·저장 코드는 동일. 12/14 첫 실행은 필수값 누락, #5063 반영 후에는 저장 요청까지 진행한 뒤 서버 가격 조회 4010. 설정 변경 이력과 서버 결함은 구별되지 않음.
- 사용자가 전용 테스트 데이터 문제로 인한 실패를 구분하고 PR까지만 요청. 기존 작업 브랜치에 동일 트리인 릴리즈 이력을 통합하고 `feat/DL-17877@ea7614046` 푸시. [PR #5065](https://github.com/Innvoaid/dentlink-client/pull/5065) → `release/v1.97.0@27388f64d`, Ready, 9개 파일 확인. 제품 코드·계정·서버 설정·Jira 변경, 병합·배포·실서버 재실행 없음.
- STG 04 첫 주문 첫 시도에서 같은 주문 PUT과 Night Guards 2402의 정확한 옵션 4쌍, HTTP 400 및 4010 가격 메시지가 맞을 때만 연속 6건을 명시적으로 제외. 6개 사유·시나리오가 전부 일치하고 나머지가 통과하면 CI 통과, 알림에 사유 표시, staging_full_verified=false. 실제 실행 0건, 다른 오류·시도·환경은 허용하지 않음. e2e/README.md와 백로그에 반영. 다른 케이스로 확대하지 않는다.
- Playwright 격리 모의 실행 6가지(지정 오류, 정상, 500, 두 번째 주문, DEV, 재시도), E2E 회귀 252건, 타입 검사, 변경 코드 포맷, 가드 및 푸시 검사 통과(기존 lint 경고, 275건). 다음은 STG 전용 거래의 적용 가격표·유효기간 및 서버의 옵션 가격 조회 조건 확인. 가격 정상화 시 6건은 자동 재개되며 STG 전체 판정은 별도 확인. 사용자 지시 전 병합·배포하지 않는다.

## 2026-12-14 · DL-17877 STG E2E 후속 조사 · 배송 준비 주문 가격 오류 4010

- [Slack](https://innovaidhq.slack.com/archives/C09613TBE5A/p1797252828781869) · [실행 49288722735](https://github.com/Innvoaid/dentlink-client/actions/runs/49288722735) 판정·리포트·trace 확인. 시작과 종료 모두 `da4973e50`이고 세 서비스 BUILD_ID 유지. 109건 중 통과 98, 실패 1, 미실행 5, 허용 제외 5, flaky 0. 이전 6건 중 치과 틀니·ISV 2건 및 기공소 상태·피드백까지 5건은 첫 시도에 통과.
- `04_labShipment.spec.ts:105`는 이전 필수값 누락을 넘어 저장 단계에 도달했다. 3회 모두 Night Guards(2402)의 현재 카탈로그와 필수값 ID가 일치했지만 PUT /lab/orders/{id}/option에서 HTTP 400, 4010 Option value price is not found. 후속 주문·배송·픽업 5건은 미실행. 모의 검증으로는 실제 가격 적용을 확인하지 못했다.
- **전용 그룹 유지 확인**. 12/14 #5063 전후 두 실행의 trace 3회씩 모두 문서상 STG E2E Clinic 2158·Lab 2178, Night Guards 2402 및 필수 옵션 ID 동일. 이전 3회는 옵션 PUT이 없고 수정 후 3회는 4010이다. [12/3 전체 통과](https://github.com/Innvoaid/dentlink-client/actions/runs/47080934552)와 12/14 첫 실패의 배송 테스트·옵션 검증·저장 코드가 같다. 12/3의 상품 응답은 보관 기한이 지나 비교 불가. 전용 그룹 신설을 제안하지 말고 기존 그룹에서 상품 옵션·적용 가격 변경 이력과 서버 조회 기준을 확인한다.
- STG E2E 대상에 적용되는 가격표에서 CASE인 Durasoft (Hybrid) 4705와 테스트용으로 선택한 ondo° Standard 7005부터 확인한다. 응답은 문제의 옵션을 특정하지 않으며 Datadog 해당 시간대 조회로도 특정하지 못했다. INFORMATION 기본값·체크박스도 전송됨. 가격 설정과 서버 조회 조건 중 어디에 문제가 있는지 미확정.
- 사용자 요청은 조사만. 재실행·제품/테스트/설정·Jira 변경 없음. 다음 요청 시 고정 배송 품목의 유효 가격을 확인해 관리 가능한 조합을 유지한다. 임의 대체·skip·재시도로 숨기지 않는다. 별도 승인 후 04 전체와 스테이징 전체를 검증한다.

## 2026-12-14 · DL-17877 E2E 수정 #5063 · 릴리즈 → stage #5064 일반 병합 및 배포 시작

- 사용자 요청으로 [실패한 스테이징 E2E](https://github.com/Innvoaid/dentlink-client/actions/runs/49272235059)의 6건 모두 처리했다. 기존 웹 워크트리에서 `release/v1.97.0@3477ea46a` 기반 `feat/DL-17877@3c1825e63`을 커밋·푸시했다. [일반 PR #5063](https://github.com/Innvoaid/dentlink-client/pull/5063) 릴리즈 병합 완료. [DL-17877 댓글](https://innovaid.atlassian.net/browse/DL-17877?focusedCommentId=45660) 등록. Ready for Deploy 유지.
- 원인 분류를 바로잡았다. 기공소 3건, 치과 3건이다. 기공소 상태·피드백 2건은 주문 상세 방문 시 Playwright 페이지에 동작 줄이기를 적용해 안내의 실제 버튼을 클릭한다. 기공소 배송용 주문 1건은 STG 상품 조회 응답과 실패 화면에서 필수 타입과 체크박스 누락을 확인했다. 공통 주문 3단계로 Durasoft, Normal, ondo° Standard, 필수 옵션을 입력·검증한다. Standard는 테스트용으로 선택했다.
- 치과 틀니는 재료 버튼이 없어 현재 1-6 teeth 기본값과 A2를 사용한다. Insta Smile과 추가정보 UI 검증은 Natural과 Ideal로 맞췄다. E2E_ENV를 우선해 원격 DEV의 기존 값을 유지한다. 제품·워크플로·테스트 목록·허용 제외·재시도·제한시간 변경 없음.
- E2E 및 세 서비스 타입 검사, 회귀 검사 250건, 변경 파일 Prettier, 푸시 훅(기존 린트 경고, 공용 275건), 가드 통과. 격리한 Chromium 모의 화면에서 첫 방문·재방문 안내 처리와 3종 옵션 입력·다음 단계 이동을 확인했다. 실제 STG 통과 증거와 구분한다.
- 사용자가 승인 대기 중인 [#5063](https://github.com/Innvoaid/dentlink-client/pull/5063)의 관리자 스쿼시 병합을 지시했다. 21시 11분 KST `release/v1.97.0@27388f64d` 반영, 작업 브랜치와 트리 일치. 기존 원격 stage는 이전 릴리즈와 트리 동일, 별도 PR·보호 규칙 없음. `refs/recovery/stage-before-v1.97.0-dl17877-20261214`에 `d6e40be1c`를 보존하고 SHA 조건부로 삭제했다. 첫 재생성 시 zsh가 변수 뒤 콜론을 해석해 실패했다. 최신 master를 다시 확인하고 전체 SHA와 원격 미존재 조건으로 재생성해 `origin/stage=origin/master=d77c0b80d`를 확인했다.
- [릴리즈 전체 PR #5064](https://github.com/Innvoaid/dentlink-client/pull/5064) 변경 296개가 로컬과 일치. E2E 가드 NEEDS_RUN. 21시 14분 KST 일반 병합으로 `stage@da4973e50` 생성. 부모는 순서대로 `d77c0b80d`, `27388f64d`이고 최종 트리는 릴리즈와 동일하다. 이 SHA에 대한 [치과](https://github.com/Innvoaid/dentlink-client/actions/runs/49283734952)·[기공소](https://github.com/Innvoaid/dentlink-client/actions/runs/49283734864)·[관리자](https://github.com/Innvoaid/dentlink-client/actions/runs/49283734993) STG 배포 시작 확인. 이후 상태·기능 QA 미확인.
- 요청 시 치과 STG 배포 성공 후 연결되는 별도 E2E에서 이전 실패 6건 및 미실행 28건 포함 전체 판정을 확인한다. 별도 실행·폴링·수동 알림은 하지 않았다.

## 2026-12-14 · DL-17717 웹 빌드 오류 수정 PR #5060 병합, 치과·기공소 DEV·STG 배포 성공 후 QA 대기

- 실패한 배포는 [develop #5058](https://github.com/Innvoaid/dentlink-client/pull/5058)과 [stage #5059](https://github.com/Innvoaid/dentlink-client/pull/5059)다. 두 트리는 [PR #5055](https://github.com/Innvoaid/dentlink-client/pull/5055) 병합본 `release/v1.97.0@8bdbc4002`와 같다. 치과·기공소는 Next 타입 검사에서 중단, 관리자는 양쪽 성공. v1.94.0은 개편 이전이며 사용자가 실패한 버전부터 수정하도록 확인했다.
- [치과](https://github.com/Innvoaid/dentlink-client/actions/runs/49256683726)는 공용 링크톡·추가금을 통해 들어온 DLOS가 Docker builder에서 React를 찾지 못했다. DLOS 버튼·첨부 아이콘과 추가금 화면을 Lab에서 공급하고 shared/ui의 DLOS 의존성을 제거했다. 기공소 레일과 기존 웹뷰 추가금 탭, 일반 전송·서포트 모드 조건 유지.
- [기공소](https://github.com/Innvoaid/dentlink-client/actions/runs/49257019543)는 2GB 힙 소진. 인프라·Dockerfile·워크플로·메모리 한도·도구 버전 그대로 유지. Next 배포 빌드에서만 `lab/tsconfig.build.json`을 선택해 테스트와 테스트 전용 전역 타입은 별도 검사한다. 엄격 모드 유지. 전체 1,109개 진입 파일 중 191개 테스트만 분리했고 기존 개발·전체 타입 검사 설정은 유지했다.
- Node 20.19.5·TypeScript 5.0.4에서 Next 타입 검사 통과. 치과는 DLOS 의존성이 없는 조건에서 DLOS TSX 유입 0건, 기공소는 2,048MB와 1,984MB에서 통과. 기공소 전체 타입 검사 5,114파일 통과. 실제 설정 파일 로딩 없이 Jest 기공소 108·치과 37건 통과. 변경 파일 ESLint 신규 지적 없음(기존 오류 4·경고 48). 로컬 검증 시점에는 Docker 전체 빌드와 배포는 미확인. 이후 배포 결과는 아래 기록 참조.
- **후속 PR**. 기존 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`에서 릴리즈 동기화 `9e0ffca47`(트리 8bdbc4002와 동일), DLOS 분리 `95b4b6398`, 빌드용 검사 분리 `800c0b95f`를 푸시했다. [일반 PR #5060](https://github.com/Innvoaid/dentlink-client/pull/5060) `feat/DL-17717@800c0b95f` → `release/v1.97.0@8bdbc4002`. 생성 시 OPEN·병합 가능·자동 병합 없음. 로컬과 원격 일치, clean. 스쿼시된 #5055 이전 커밋까지 총 57개가 표시되지만 실제 차이는 Lab 12개, shared/ui 7개, 잠금 파일 1개다.
- **CodeRabbit #5060**. 12/14 [함수 선언 지적 1건](https://github.com/Innvoaid/dentlink-client/pull/5060#discussion_r4911613310)을 `7f8ac83eb`에 반영·푸시하고 검증 근거로 답변 후 해결했다. `lab/next.config.js`의 `getNextConfig` 선언만 분리했다. 실제 Next.js 로더로 변경 전후 설정과 배포 빌드·개발·서버·테스트의 tsconfig 선택이 같음을 검증했다. 세 서비스 타입 검사·푸시 훅·공용 275건 통과, 기존 린트 경고, E2E NO_IMPACT. 미해결 0건. 마지막 확인된 봇 리뷰는 800c0b95f이며 새 HEAD에 대한 추가 리뷰는 미확인이다.
- **추가 확인**. 세 서비스의 전체 타입 검사, 푸시 훅(기존 린트 경고, 관리자 DLOS 가드, 공용 테스트 275건) 통과. E2E 가드 NO_IMPACT, 배송·상태 변경·링크톡·피드백 흐름 정적 대조. 실제 E2E 미실행. [DL-17717 댓글](https://innovaid.atlassian.net/browse/DL-17717?focusedCommentId=45658) 등록 및 Ready for Deploy 확인. DL-17871은 앱 세션의 합의된 예외 포함 개발 완료 유지.
- **병합·배포**. 12월 14일 19시 43분 KST [PR #5060](https://github.com/Innvoaid/dentlink-client/pull/5060)의 최종 `7f8ac83eb`가 [release/v1.97.0의 3477ea46a](https://github.com/Innvoaid/dentlink-client/commit/3477ea46a8d2f4d47014f7e8264a35b2c0d17e5c)로 병합된 것을 확인했다. 사용자가 CodeRabbit 추가 리뷰를 기다리지 않고 병합·배포했다고 알렸다. 수정분만으로는 치과웹 자동 배포를 예상하지 않았으나 실제로는 양쪽 환경에서 두 서비스 모두 push로 실행됐다.
- **배포 결과**. 12월 14일 20시 8분 KST에 GitHub Actions 확인. `develop@eb17f82b2`([기공소](https://github.com/Innvoaid/dentlink-client/actions/runs/49268125743)·[치과](https://github.com/Innvoaid/dentlink-client/actions/runs/49268125736))와 `stage@d6e40be1c`([기공소](https://github.com/Innvoaid/dentlink-client/actions/runs/49268253993)·[치과](https://github.com/Innvoaid/dentlink-client/actions/runs/49268253914)) 모두 `3477ea46a`를 포함하고 소스 차이 없음. 네 건 모두 이미지 빌드·게시와 ECS 배포 성공. 치과 STG 서울·오하이오 모두 롤백 검사 통과. 일회 확인 예약 삭제. 기능 QA는 별도다.
- **배포 후 별도 E2E**. 12월 14일 20시 46분 [Slack](https://innovaidhq.slack.com/archives/C09613TBE5A/p1797248766918759) · [STG 실행 49272235059](https://github.com/Innvoaid/dentlink-client/actions/runs/49272235059) report.json 확인. 70 통과, 6 실패, 28 미실행, 5 허용 제외. 실행 절차는 master@d77c0b80d, 실제 테스트는 배포 커밋 stage@d6e40be1c. master를 포함하고 릴리즈의 #5055 테스트 변경도 들어 있다.
- 기공소 상태 변경·피드백 2건은 e2e/clinic/utils/lab.ts:66에서 튜토리얼의 ‘안내 닫기’ 클릭 시 위치가 안정되지 않아 90초 만료. shared/dlos/src/components/Tutorial.tsx에서 닫기 버튼을 포함한 말풍선이 계속 상하 이동한다. 치과 주문 작성 4건은 3단계에서 Co-Cr Frame 1건·Natural I 2건 버튼 표시 대기, 배송 테스트용 주문의 다음 단계 이동 대기 1건이 시간 초과했다. 치과 쪽 근본 원인은 미확정.
- **초기 조사 당시**. 사용자가 조사를 요청해 결과만 확인했다. 수정·재실행·모니터링 없음. 후속 요청 시 기공소 E2E에서만 동작 줄이기 설정으로 닫기 안정성을 검증하고 치과 4건은 별도 분리해 확인한다. 제품 QA는 접수 대기.
- **다음 공용 UI 변경 시**. 서비스 분기 안에서만 그리는 컴포넌트도 정적 import가 있으면 다른 앱의 타입 검사에 포함된다. 새 workspace 의존성이 들어오면 소비 서비스별 builder 복사 목록과 실제 배포 Node 한도에서 먼저 검사한다. 로컬 전체 의존성과 큰 힙으로 통과한 검사만으로 배포 가능하다고 판단하지 않는다.

## 2026-12-14 · DL-17718 기공소앱 개발 iOS TestFlight 1.1.1 (1)

- 19:39 KST 개발 iOS 앱에 `release/v1.1.1@64c110811`을 `yarn fastlane-ios:dev`로 업로드했다. App Store Connect에서 VALID 및 IN_BETA_TESTING 확인. 자동 배포 내부 그룹에 새 빌드가 포함됐다. [DL-17718 댓글 45659](https://innovaid.atlassian.net/browse/DL-17718?focusedCommentId=45659), READY FOR QA 유지.
- Match 복호화와 기존 배포 인증서·프로필 설치는 성공했다. 첫 아카이브는 자동 서명이 개발용 프로필을 찾지 못해 실패했다. 사용자 승인 후 이번 실행에만 `XCODE_XCCONFIG_FILE`로 DentlinkLabDevelopment 타깃에 수동 서명과 기존 Apple Distribution 및 Match App Store 프로필을 지정해 같은 스크립트로 성공했다. 빌드 직후 임시 파일을 삭제했고 당시에는 암호를 저장하지 않았다. 앱 코드·스크립트·프로젝트 설정은 그대로여서 다음 빌드 때 서명 선택을 다시 확인한다.
- 서명된 IPA의 앱 식별자·버전과 내장 JS에 주문 상세 탭, 연관 피드백 조회, 두 읽음 영역과 분석 코드가 포함된 것을 확인했다. iOS Development v56은 1.1.0 대상이고 빌드 이후 변경이 없어 별도 CodePush는 생략했다. 기존 iOS 스테이징 v86과 Android 개발·스테이징 1.1.1 (12)는 그대로다. 상용 배포 없음.
- 사용자 확인으로 iOS·Android 모두 개발·스테이징에서 반영된 앱이 실제 기기에서 정상 실행됐다. Android 두 환경과 iOS 개발은 1.1.1, iOS 스테이징은 v86 적용 시 1.1.1.86 표시가 정상이다. 추가 CodePush는 필요 없다.
- 12/14 후속 요청으로 이 Mac의 로그인 키체인에 Match 암호를 등록했다. Fastlane의 자동 조회와 배포 인증서 복호화를 검증했다. 같은 환경에서는 매번 재입력하지 않는다. 빌드 한정 프로필 지정과는 별개다.
- **브레이크포인트**. DL-17718 READY FOR QA. 관련 테스트 357건, 양쪽 모의 기기 점검, 사용자 실기기 실행 확인까지 완료했다. 주문 목록·알림 진입, 피드백 읽음과 배지, 첨부 저장, 역할별 승인·취소, 치과 수정 후 재접수 등 실제 기능 QA 결과를 기다린다. 상용 배포는 별도다. 추가 작업·모니터링 없이 QA 피드백 때 재개한다.

## 2026-12-14 · DL-17718 기공소앱 iOS 스테이징 CodePush v86 완료

- 사용자 요청으로 개발 iOS를 기다리지 않고 기공소앱 iOS 스테이징만 배포했다. `release/v1.1.1@64c110811`에서 `yarn codepush-force-ios:staging --mute`를 실행했다. 19:27 KST Revopush `Dentlink-Lab-iOS / Staging`의 v86이 1.1.1 대상, 필수 업데이트, 활성 100%이며 커밋이 일치함을 확인했다. 이전 v85의 대상은 1.1.0이다. Android는 앞서 개발·스테이징 빌드 1.1.1 (12)에 포함해 추가 CodePush를 하지 않았다. 상용·개발 iOS 변경 및 Slack 전송 없음.
- [DL-17718 댓글 45657](https://innovaid.atlassian.net/browse/DL-17718?focusedCommentId=45657)에 양쪽 스테이징 확인 방법과 미배포 환경을 남기고 READY FOR QA를 확인했다. DL-17871은 사용자 합의대로 Ready for Deploy 유지. 기존 양 기기 모의 점검·관련 테스트 357건에서 새 크래시는 발견되지 않았다. 실제 TestFlight 스테이징 1.1.1 (1)에서의 수신·적용 및 실기기 QA는 확인하지 않았다. 목록·알림 진입, N/NEW와 읽음 동기화, 첨부 저장·권한별 승인과 취소를 확인한다.
- **대기**. 개발 iOS는 사용자가 개발자에게 Match 설정을 문의 중이다. 사용자가 재개하면 당시 릴리즈와 배포 이력을 확인해 개발 iOS만 진행한다. 스테이징 재업로드·기기 모니터링·상용 배포는 하지 않는다.

## 2026-12-14 · DL-17718 앱 릴리즈 병합, Android 개발·스테이징 1.1.1 배포

- 사용자가 [PR #67](https://github.com/Innvoaid/dentlink-lab-app/pull/67)을 18:48 KST에 병합했다. `release/v1.1.1@64c110811`의 트리가 점검한 병합 예상본 `c5cd891c`와 일치한다. `feat/DL-17718@e31a112c`는 그대로 보존했다. 전용 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-lab-app-dl-17718`는 남은 배포를 위해 원격 릴리즈와 같은 `release/v1.1.1`로 두었다. 해당 버전의 react-native-video 패치를 로컬 의존성에 적용했다.
- **Android**. 위 릴리즈에서 arm64-v8a 서명 APK 1.1.1 (12)를 한 건씩 배포했다. Firebase App Distribution API에서 [개발](https://appdistribution.firebase.google.com/testerapps/1:350368677628:android:0e2324a30d52aefb80e179/releases/7ggac5nk2vr0o) 19:03, [스테이징](https://appdistribution.firebase.google.com/testerapps/1:471525816318:android:cb5441989e638ae02c32af/releases/26bv400u41jgg) 19:13 KST 등록을 각각 확인했다. 각 앱 식별자·서명 검증 통과. 기존 원본의 서명 키를 빌드 중에만 연결했고 임시 링크는 제거했다. 실제 단말 설치와 QA는 미확인이다. Slack 전송·상용 변경 없음.
- 개발 Android는 처음에 `bundle exec fastlane android development`로 직접 실행했다. 등록 성공 후 중복 업로드하지 않았다. 스테이징은 최초 직접 실행을 업로드 전에 중단하고 `yarn fastlane-android:staging`으로 빌드·배포했다. Slack 자동 발송만 해당 프로세스에서 차단했다. 앞으로 iOS·Android 모두 [지정된 패키지 스크립트](../SESSION_WORKFLOW.md#dentlink-app-release-and-delivery-policy)로 한 번에 한 건씩 실행한다. 사용자 지침을 `497ed35`에 반영했다.
- **개발 iOS**. 직접 실행 후 `yarn fastlane-ios:dev`로도 확인했다. App Store Connect 조회와 Match 저장소 접근은 성공했지만, 읽기 전용 Match에서 기존 인증서 복호화 암호 입력을 요구해 중단했다. 새 아카이브·업로드 없음. 1.1.0 (1)이 최신이다. 사용자가 앱 개발자에게 로컬 MATCH_PASSWORD 설정을 문의한다. 암호를 채팅·저장소·로그에 남기지 않는다. GitHub 워크플로의 참조는 주석 처리된 상용 배포 블록이다. Apple 계정 로그인이나 Android 서명 키로 해결할 수 없다.
- 이때의 개발 iOS 이후 스테이징 배포 계획은 사용자 요청으로 변경됐다. 스테이징 v86 완료 기록을 참고한다.
- **[DL-17871](https://innovaid.atlassian.net/browse/DL-17871)**. 12/14 사용자 재확인 후 Ready for Deploy로 상태만 바꾸고 재조회했다. 웹·앱 연관 토글과 최초 N 여부는 병합됐다. [노션 요청](https://app.notion.com/p/21ece072e82f808ba1cff20e603f89fe?d=8c9ce072e82f8308a15d834e8f424ecb&c=433ce072e82f8037b1da001d7f62d538)은 푸시의 템플릿 코드 또는 이벤트 기록이다. 기공소의 일반 주문 링크와 deliveryId로는 분류할 정보가 없어 `pushType`은 기존 All을 유지하는 **합의된 예외**다. 별도 카드·댓글 없이 개인 메모리에만 보존한다. 사용자가 제외로 확정한 항목은 처리가 끝난 범위로 판단한다. 새 요청이 없으면 미완료로 되돌리거나 추가 추적하지 않는다.

## 2026-12-14 · DL-17718 기공소앱 주문 상세 피드백 연동 및 병합 전 점검

- **앱 병합 후보**. [PR #67](https://github.com/Innvoaid/dentlink-lab-app/pull/67) `feat/DL-17718@e31a112c` → `release/v1.1.1`. 기존 전용 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-lab-app-dl-17718`. `c35b5c3` 피드백 조회·읽음·첨부·분석·테스트, `46f5bae` 직원 알림 설정과 번역·테스트, `e31a112` 문서. 원격·PR·로컬 일치, clean. PR 설명 갱신. **병합·배포 안 함**. 아래 과거의 ‘피드백 대기’는 종료.
- **동작**. [DEV 계약](https://innovaid.atlassian.net/browse/DL-17290?focusedCommentId=45645), [앱 펼침](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=412-48442#2043308714), [배지 해제](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-33922#2043361623)와 웹 최종 정책 대조. 내 기공소의 임시저장·삭제 외 주문에서 현재와 연관을 함께 조회한다. 현재는 기본 펼침, 연관은 NEW·CANCELED만 기본 펼침. 서버가 선정한 피드백을 같은 주문이라도 각각 표시한다. 첨부는 기존 사진·파일 UX를 사용한다. 기공소 직원 설정만 ‘치과 피드백’으로 표시한다. 일반 알림 읽음과 별개다.
- **읽음**. 비어 있지 않은 영역 최초 펼침에 N이 없어도 조회 후 현재 주문 ID로 POST한다. 같은 내용은 중복 방지. N과 NEW는 서버의 영역·카드 isNew를 따르며 접으면 숨기고 실패하면 복구한다. 작성·수정 시각이 다르면 수정됨은 유지한다. 재진입·직원 전환은 새 응답으로 판단한다. Android 재시도 직후 접으면 N이 남던 현상을 테스트로 재현해 렌더 직후 다음 입력 전에 읽음을 시작하도록 수정했다.
- **검증**. 관련 Jest 27묶음 357건 통과, 전체 44묶음 508건 통과. 기존 App.test.tsx는 RNGestureHandlerModule 누락으로 시작 실패. 변경 파일 ESLint 오류 0, 기존 경고 1. 일반 타입 오류 6건. PR의 과거 baseRefOid 대신 실제 원격 릴리즈 `9b10f26a`와 대조했다. 충돌 없이 병합 예상 트리를 만들고 TypeScript 입력을 메모리에서 치환해 릴리즈와 대조했다. 양쪽 동일한 기존 10건(릴리즈에서 Node 타이머 선언이 제외돼 setTimeout 4건 추가). PR Open / Ready / CLEAN, add-labels 성공, 사람·CodeRabbit 리뷰 0, 미해결 스레드 0. 자동 리뷰 통과를 의미하지 않는다.
- **기기**. 외부 iPhone 17 Pro·Android API 36 동일 Metro 8082, Reactotron 양쪽 연결. 피드백·알림 설정 모의 응답으로 첨부, N/NEW, 수정됨, 연관 이동 등 확인. 최종 코드에서 읽음 실패·재시도·빠른 접기·재진입·N 없는 최초 읽음·동일 내용 새로고침을 양쪽에서 점검했다. 확인 중 크래시 없음. 홈 복귀 후 임시 응답과 피드백 캐시 제거 확인. **이전 점검 중 Android DEV 9000010239에 실제 RELATED_FEEDBACK 읽음 성공 6회가 기록됨**. 당시 최초 N은 미확인이다. 같은 직원·주문을 웹과 함께 최초 읽음 검증에 쓰지 않는다. 화면 소스 변경 전 DEV 주문 상세에서 벗어나고 모의 응답을 먼저 격리한다.
- **정리**. [DL-17718](https://innovaid.atlassian.net/browse/DL-17718?focusedCommentId=45655) 범위·확인 항목 갱신, Ready for Deploy. [DL-17871](https://innovaid.atlassian.net/browse/DL-17871?focusedCommentId=45656) 앱 반영 댓글, 진행 중. 웹·앱 양쪽 구현 확인 후 노션 [relatedorder_toggle_click](https://app.notion.com/p/433ce072e82f80978cbdd7ca566a2e59) 진행률 개발 완료, [isNewRelatedOrder](https://app.notion.com/p/433ce072e82f80eabeddd2d0a7b9c04e) 작업 단계 완료로 변경·재조회. 최초 N은 읽음 전 값으로 한 번만, 미조회·실패는 생략, 정상 빈 배열은 false. 연관 영역 직접 토글만 open/close. 타 이벤트와 공유하는 actionType·pushType은 변경하지 않았다.
- **재개**. [pushType 요청](https://app.notion.com/p/21ece072e82f808ba1cff20e603f89fe?d=8c9ce072e82f8308a15d834e8f424ecb&c=433ce072e82f8037b1da001d7f62d538)은 [푸시 전송 코드](https://github.com/Innvoaid/dentlink-backend/blob/develop/src/main/java/com/innovaid/dentlink/message/application/service/PushService.java#L118-L143)상 deeplink·deliveryId만으로 일반 주문과 구분할 수 없다. 읽음 응답에도 종류가 없다. 일반 주문 링크의 기존 All을 유지하고 치과용 1st Feedback/Order Feedback을 유추하지 않는다. BE 구분값과 분석 표기 확정 후 별도 반영한다. 실제 알림 수신·저장, 웹·앱 직원별 읽음 동기화, 실기기 저장·승인·취소·리메이크 CAD와 파일 다운로드, Amplitude 실수집 및 Detox는 미검증이다. 병합·배포는 별도 승인 후 진행한다.

## 2026-12-14 · DL-17717 기공소 웹 릴리즈 병합 완료, QA 접수 대기

- 18:37 KST 사용자가 [웹 PR #5055](https://github.com/Innvoaid/dentlink-client/pull/5055)를 `release/v1.97.0`에 병합했다. GitHub와 원격 Git에서 [8bdbc4002](https://github.com/Innvoaid/dentlink-client/commit/8bdbc40026f75ab2c2164dc5f095ecf8cfad0d34) 확인. 관리자 VOC #5057이 반영된 부모 `e460fd9f3`에 웹 147파일이 추가된 결과로, 마지막 로컬 병합 예상 트리 `be5d51986`와 실제 전체 파일이 일치한다. 앞선 병합 전 기록은 이력이다.
- 웹 개발 완료. 12/14 사용자가 병합 후 직접 배포를 진행했다고 공유했다. 환경별 배포 성공 여부와 통합 QA 결과는 별도 확인하지 않았다. 배포 추적 없이 사용자가 QA 이슈를 전달할 때 해당 건부터 재개한다. 병합 시점 기준으로 [DL-17717](https://innovaid.atlassian.net/browse/DL-17717)·17876·17877은 Ready for Deploy 유지. [DL-17871](https://innovaid.atlassian.net/browse/DL-17871?focusedCommentId=45656)은 웹 반영 완료, 앱 푸시 구분값 확인은 앱 담당 범위다.
- **QA 재개**. 기존 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`의 `feat/DL-17717@ec7f5fb03`는 깨끗한 상태로 보존했다. QA 카드가 오면 대상 환경·배포본과 최신 릴리즈를 먼저 대조한다. 기존 기능 브랜치는 병합 전 코드이므로 그대로 배포본으로 간주하지 않는다. 재현 조건은 주문 상태·리메이크 회차·직원·소속·권한과 실제 조작을 기준으로 필요한 부분만 확인한다.
- **피드백 회귀 확인**. 관리자 대리 입력 및 내부 VOC도 기공소 피드백에 포함한다. 작성 경로와 작성자 이름은 관리자 화면에서만 구분한다. 기공소의 N·NEW는 서버 기준이며, 같은 직원이 웹과 앱에서 먼저 펼친 쪽이 읽음에 영향을 준다. 실제 주문·기기 간 읽음·이벤트 실수집 등 미검증 범위는 아래 기록 참조.

## 2026-12-14 · DL-17717 웹 병합 전 최종 점검

- [PR #5055](https://github.com/Innvoaid/dentlink-client/pull/5055) `feat/DL-17717@ec7f5fb03` 그대로가 웹 병합 후보. 작업 트리·원격·PR 일치, Open / Ready / Approved / Clean. 제품 코드 추가 변경·병합·배포 없음. GitHub PR 조회의 base SHA가 과거 값으로 나왔으나 실제 원격 `release/v1.97.0@e142f008a`와 [병합 예상 커밋](https://github.com/Innvoaid/dentlink-client/commit/31d38508a24803919d33312693a3a1f80a7d13ae)의 두 부모, 로컬 merge-tree와 GitHub 트리 `7772c1154`가 일치했다. 릴리즈 병합 자체로 개발·스테이징 자동 배포가 시작되지는 않는다.
- **리뷰 범위**. 기존 스레드 17건 해결, 미해결 0. 사람 승인은 `034e0b636`, 마지막 CodeRabbit 리뷰는 `0e7da93ba`. 최종 상태 성공 표기에도 설명이 `Review paused`이고 리뷰 커밋 수 한도 안내가 있다. 이후 호환성·피드백·알림·보류 테스트 4개 커밋은 직접 점검했다. 봇 재요청·외부 메시지는 보내지 않았다. GitHub guard·verify 성공, publish 생략.
- 병합 소스 112파일의 차이를 메모리에서 적용해 Lab·Clinic 타입 오류 0을 확인했다. 릴리즈에서 이동한 ZIP 의존성은 기존 jszip 3.10.1로 해석했다. 기공소 주문 상세·피드백 및 공용 알림 소스는 최종 브랜치와 일치하고 치과 소스는 릴리즈와 일치한다. 브랜치 관련 검사 Lab 186, Clinic 76, DLOS 519 통과. DLOS 테스트에서 jsdom navigation 경고가 있었고, Lab 전체의 기존 밀링센터 4건 실패는 matchMedia 호출 경로가 릴리즈와 동일하다. E2E 가드 재확인. 실제 주문·스테이징 E2E는 별도다.
- Figma 주문 상세 13개 섹션의 구조·주요 설명·최근 댓글과 피드백 시안, DEV API, Studio 기획서의 이전 대조 결과 및 현재 소스를 확인했다. 새 미반영 요구나 병합 차단 결함은 확인되지 않았다. PR의 피드백 연동 대기 및 E2E NO_IMPACT 안내를 실제 연동·IMPACT_FIXED와 검증 범위로 정정했다. DL-17717·17876·17877 개발 완료, DL-17871은 웹 반영·앱 별도 확인으로 상태와 기존 댓글 유지.
- **다음**. 웹 코드 또는 릴리즈가 바뀌면 바뀐 구간 중심으로 재확인한다. 같은 코드에서 남은 것은 필요 시 추가 리뷰, 별도 승인 후 병합·배포와 실제 주문 QA다.

## 2026-12-14 · DL-17717 웹 피드백 API와 읽음 처리까지 개발 완료, PR #5055 반영

- `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client` · `feat/DL-17717` → `release/v1.97.0` [PR #5055](https://github.com/Innvoaid/dentlink-client/pull/5055). 피드백 연동 `9176905e5`, 직원 알림 명칭 `2e1519fb2`, 보류 E2E `ec7f5fb03`. 원격·PR과 HEAD 일치. 병합·배포 전. [DEV 배포 댓글](https://innovaid.atlassian.net/browse/DL-17290?focusedCommentId=45645) 및 Swagger 재확인. 전체 생성 시 무관한 변경이 많아 기존 OrderFeedbackDto의 문항·답변·최초 작성 시각을 재사용하고 기공소 전용 타입·조회는 OrderTypes / OrderApisLab에 추가했다. 자동 생성 파일은 그대로다.
- **사용자 확정**. 본인 기공소 주문 상세 접근 허용 후 접힘에 관계없이 영역 2개를 조회한다. 현재 주문은 데이터가 있으면 기본 펼침, 연관은 NEW·CANCELED 기본 펼침. 읽음은 각 GET 성공 후 비어 있지 않은 영역이 처음 열릴 때(기본 펼침 포함) 현재 주문에 POST. N이 없어도 처음에는 기록하고 같은 조회 내용 반복 열기·렌더링에는 중복 전송하지 않는다. 제목 N·개별 NEW는 서버 isNew로 표시한다. 펼친 동안 유지, 다시 접을 때 바로 해제, 읽음 실패 시 복원하고 다시 열 때 재시도. 재진입은 새 응답 기준. 날짜 비교는 수정됨 표시에만 사용. 기기 영구 저장 없음.
- `orderFeedback.ts`, `useOrderFeedback`, `useOrderDetailView`, 상세 페이지·카드·파일 연결. 작성 당시 문항의 키워드, 서버 집계·정렬, 사진 확대/다운로드, 사진 외 기존 OrderFileRows 미리보기·다운로드. 같은 제작 단계에서 불필요한 재조회는 피하고 담당의·회차·목록 고정 전환 시에는 서버에서 다시 받는다. 직원 전환·타 기공소·기존 앱 WebView 차단. 기공소 직원 알림 설정에만 ‘치과 피드백’ 적용. [DL-17871](https://innovaid.atlassian.net/browse/DL-17871) 최초 연관 N을 진입 이벤트에 1회 반영(실패·미조회 시 속성 생략), 직접 토글만 클릭 기록.
- **검증**. 모의 HTTP 응답을 포함한 Lab 관련 114/114, Clinic 알림 12/12, Lab·Clinic·Admin 타입 검사·포맷·diff 검사 통과. ESLint 오류 0, 기존 경고 2개. 공용 UI는 Storybook 플러그인 중복으로 분리 검사했다. Lab 전체 1963/1967 통과, 기존 밀링센터 LocationDetail 테스트의 matchMedia 누락 4건은 해당 함수만 일시 모의하여 4/4 통과. 공용 테스트 설정은 건드리지 않았다. 푸시 훅에서 세 서비스 린트 오류 0, 관리자 DLOS 검사와 공용 커버리지 검사 통과.
- **E2E**. `05_labStatus.spec.ts`의 ‘New → Pending Order’에서 늦은 읽음 POST가 보류 성공으로 취급되는 문제를 모의 응답으로 재현했다. 사용자 승인 후 `statusChangeNewToPendingOrder`가 같은 주문의 `PATCH /lab/orders/{orderId}/pending` 200만 받도록 한정했다. 읽음·다른 주문·다른 메서드·실패 응답 제외 회귀 검사를 추가했다. 시나리오 증감 없음. E2E 타입 검사와 `pnpm e2e:check` 250/250 통과, `IMPACT_FIXED` 기록 및 푸시 전 가드 통과. 브라우저 E2E는 미실행. 이후에도 상세 진입 중 비동기 저장이 추가되면 상태 변경 테스트가 동일 주문·경로·메서드·성공 응답을 구분하는지 확인한다.
- **Jira**. [DL-17717](https://innovaid.atlassian.net/browse/DL-17717?focusedCommentId=45651) 개발 완료(Ready for Deploy). [DL-17877](https://innovaid.atlassian.net/browse/DL-17877?focusedCommentId=45652) 보류 테스트 보완 댓글, 개발 완료 유지. [DL-17871](https://innovaid.atlassian.net/browse/DL-17871?focusedCommentId=45653) 웹 반영 댓글, 앱 이벤트와 피드백 푸시 분류 확인이 남아 진행 중. DL-17876은 변경하지 않았다.
- **다음**. 웹 구현 대기 항목 없음. 앱의 피드백 연동과 `pushType`은 앱 담당 세션에서 별도 확인한다. 웹과 앱이 동일 직원·주문으로 검증하면 먼저 연 쪽에서 읽음이 저장된다. 피드백 실주문·브라우저·기기 간 읽음 동기화·Amplitude 실수집·알림 발송은 아직 검증하지 않았다.

## 2026-12-14 · DL-17718 앱 연동 전 기록 및 DL-17535 보류 주문 통합 QA

- **피드백 재개 조건**. 웹 DL-17717에서 먼저 진행한다. 이후 사용자 요청으로 앱도 연동했다. 최종 상태는 문서 상단에 있다.
- **치과앱과 연결되는 범위**. [치과앱 DL-17535 PR #385](https://github.com/Innvoaid/dentlink-app/pull/385)가 `release/v2.2.7`에 `6c5ec5d3`으로 병합됐다. 치과앱의 기존 주문 수정·보류 주문 옵션 수정 및 재제출과 기공소앱의 보류·해제·조회는 호출 경로가 분리돼 있다. 코드 대조에서 [기공소앱 #67](https://github.com/Innvoaid/dentlink-lab-app/pull/67) 추가 수정 필요성은 확인되지 않았다.
- **추후 확인**. 기공소에서 보류 → 치과에서 같은 주문의 옵션 수정·재제출 → 기공소 상세 새로고침 후 동일 주문 번호의 상태·옵션·납기 확인. 양쪽 앱을 연결한 실주문 검증은 아직 하지 않았다.

## 2026-12-14 · 기공소 웹 피드백 DEV 계약 확인 및 구현 전 계획

- 웹 `feat/DL-17717@87cde72ec`에서 조사만 진행. [DL-17290 배포 댓글 45645](https://innovaid.atlassian.net/browse/DL-17290?focusedCommentId=45645)과 [DEV Swagger](https://dev-api.dentlink.io/v3/api-docs)에서 DL-17757·17888 조회, DL-17795 읽음 확인. 실제 주문 조회·읽음 POST·런타임 검증·제품 변경은 하지 않았다. 앱은 별도 담당.
- 본인 기공소의 상세가 허용되고 활성 직원이 일치할 때만 현재 주문 번호로 `GET /lab/orders/{orderId}/feedbacks`와 `/related-feedbacks`. 영역 isNew는 제목 N, 항목 isNew는 카드 NEW. 영역을 열어 내용을 표시하기 전에 해당 GET 결과를 먼저 확보하고, 열린 영역에만 현재 보고 있는 주문 번호로 `POST /lab/orders/{orderId}/read` (ORIGINAL_FEEDBACK / RELATED_FEEDBACK). 연관 카드의 orderId는 그 주문을 새 창으로 여는 용도. 직원×현재 주문×영역의 마지막 읽은 시각은 서버가 저장한다. 카드별 영구 저장·접수일 자체 비교·localStorage 사용 없음.
- [Studio PRD](https://dentlink-studio.vercel.app/projects/DL-17290?tab=prd) main e7846b0 본문 212~232, QA 727~731. 닫힌 영역은 첫 펼침, 기본 펼침은 진입 시 확인. 현재 주문은 있으면 상태와 무관하게 펼침. 연관은 [검토 중과 취소 확정](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=412-48442#2043308714)만 기본 펼침. [웹 시안·기획 최종 답글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-33922#2043361623) 우선. 펼쳐 보는 동안 표시 유지, 다시 접으면 즉시 해제, 열린 채로 나가도 재진입·새로고침은 서버 재판정. 미확인 신규·수정 모두 NEW, 수정됨은 두 시각이 다를 때만 마지막 수정 시각 옆에 유지. [현재·연관 좁은 폭 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1139-30268) 둘 다 NEW 사용.
- 충돌 구분. PRD의 접수 이전 제외·다음 방문까지 표시·DB 미저장과 컴포넌트의 브라우저 저장 설명은 최신 [정책 정리](https://innovaidhq.slack.com/archives/C0C651ZAX2A/p1796965849549039)·기획 답글·실제 계약과 다르다. 첫 조회 기록이 없으면 모두 신규다. 담당의 변경 시 초기화하지 않는다. 12/14 Studio 03b2d61에서 배송 전 담당의 변경 시 기존 읽음 시각 비교, 배송 후 고정 유지로 정정(main 미반영). 연관 선정·스냅샷·샘플 예외는 서버 담당. 클라이언트의 작성일 재정렬, 주문별 묶기, 5건 재절단 제거. 현재는 작성순 전체, 연관은 수정순 최대 5건, 빈 영역 숨김.
- 구현 후보. 현행 페이지는 orderId만 전달해 데이터 미연동. questions와 answers 코드로 레이블 연결, ratingCount 사용. 카드 ID가 없어 같은 주문의 여러 항목·동시각·재정렬 시 상태 섞임 방지. [DL-17871](https://innovaid.atlassian.net/browse/DL-17871) [진입 속성](https://app.notion.com/p/433ce072e82f80eabeddd2d0a7b9c04e)은 읽기 전 연관 N으로 한 번만, 실패·미조회는 값 생략. [토글](https://app.notion.com/p/433ce072e82f80978cbdd7ca566a2e59)은 직접 동작만. [알림 설정](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-35033#2038391835)의 기공소 직원 FEEDBACK은 치과 피드백, 상세 표시와 알림 수신은 독립. [BE #2812](https://github.com/Innvoaid/dentlink-backend/pull/2812) 참고.
- 다음은 사용자 확인 후 구현. **제안 단계**인 N 없는 유효 영역도 첫 표시 시 읽은 시각 갱신(현재는 신규만), 사진 외 첨부의 파일명 다운로드 표현, Lab 알림 설정 문구 범위를 구분한다. 주문·구성원 전환, 늦은 응답·재조회·실패·닫은 뒤 재열기, 같은 주문 다건, 미열람 재진입, 타 기공소 차단을 검증한다.

## 2026-12-14 · 웹 주문 상세와 release/v1.97.0 호환 확인

- [PR #5055](https://github.com/Innvoaid/dentlink-client/pull/5055) `feat/DL-17717@87cde72ec` 푸시. 로컬·원격·PR head 일치. [치과웹 #5056](https://github.com/Innvoaid/dentlink-client/pull/5056)까지 포함한 릴리즈 `e142f008a`와의 GitHub 병합 예상 트리 `6fed849b6`는 로컬 계산과 일치한다. #5056의 20개 파일이 그대로 남는다. 실제 병합·배포는 하지 않았다.
- 텍스트 충돌은 없었지만 치과 웹뷰 정리로 삭제된 공용 훅을 기공소 헤더와 타이틀이 가져와 TS2307 두 건이 발생했다. 기공소 버튼 조건과 액션을 lab/src/components/OrderDetail/useOrderDetailTitleButtons.ts에 분리했다. 치과 납기 보존·웹뷰 정리 유지. 앞선 [링크톡 서포트 #5051](https://github.com/Innvoaid/dentlink-client/pull/5051)의 독립 분기에 필수 스타일 속성이 없어 발생한 TS2769도 해소했다. 일반 기공소 주문 전송 40px, 서포트 32px 유지.
- Lab 주문 159건 및 병합 기준 링크톡 임시 테스트 7건 통과. 병합 소스를 메모리에서 조합한 Lab·Clinic 타입 검사 오류 0건(릴리즈 ZIP 모듈은 해당 워크스페이스 경로와 로컬 jszip 3.10.1로 연결). 기본 타입·린트·커버리지, 정적 E2E 영향 가드 통과. 실제 브라우저·통합 E2E 미실행. 기존 CodeRabbit 해결 건과 이번 커밋 리뷰는 구분한다. 다음 개발 재개는 피드백 API 확인 시점이다.

## 2026-12-14 · 기공소 웹 CodeRabbit 후속 4건 처리 후 대기

- [PR #5055](https://github.com/Innvoaid/dentlink-client/pull/5055) `feat/DL-17717@0e7da93ba` → `release/v1.97.0`. 로컬·원격·PR head 일치, 작업 트리 깨끗함. [수정 커밋](https://github.com/Innvoaid/dentlink-client/commit/0e7da93ba7a7755ef16b2d42b50dcc63f9120506) 푸시 후 기존 4건에 답변하고 해결 처리했다. 마감 조회 시 총 17건 중 미해결 0건. 새 커밋의 자동 리뷰 완료나 PR 승인·병합·배포를 의미하지 않는다.
- [DLOS NumberInput](https://github.com/Innvoaid/dentlink-client/pull/5055#discussion_r4909158737)에서 빈 입력을 알린 뒤 0을 허용하는 폼의 값이 복구되지 않는 현상을 재현했다. 무효 입력을 알린 경우에만 표시값이 같아도 유효한 숫자를 한 번 전달한다. 포커스 이동·Enter·0 재입력과 추가금의 최솟값 1, 제출 차단을 검증했다. 다른 세미콜론 지적 3건은 파일별 Prettier 설정 semi=true를 확인해 형식을 유지했다.
- DLOS 전체 519건, Lab 주문 상세·폼 97건 통과. 타입·린트·커버리지 및 푸시 가드 통과. E2E는 정적 NO_IMPACT로 실행하지 않았다. 다음은 피드백 API 계약 확인 후 연동. 추가 요청까지 대기한다.

## 2026-12-14 · 기공소 웹 브레이크포인트 (DL-17717)

- [웹 PR #5055](https://github.com/Innvoaid/dentlink-client/pull/5055) `feat/DL-17717@a37b7acc8` → `release/v1.97.0` 열림. 전용 경로 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`의 로컬·원격·PR head가 같고 작업 트리는 깨끗하다. 이번 마감은 기록만 정리했다.
- **구현 범위**. 현재 요청 중 피드백을 제외한 웹 기능 개발 완료. [DL-17877](https://innovaid.atlassian.net/browse/DL-17877)과 [DL-17876](https://innovaid.atlassian.net/browse/DL-17876)은 Ready for Deploy. Amplitude 웹·앱 11개 행 모두 인쇄 포함 개발 완료로 확인했다. 아래 이전 진행률은 당시 기록이다. 특이사항은 아래 ‘Amplitude 예외 확정’과 ‘전송값’에서 요청자에게 필요한 미반영·제외·명세 누락 사유만 추린다.
- **리뷰와 기능을 구분**. 기존 13건 해결 후 추가된 미해결 리뷰 4건은 마감 시점에 읽기만 했다. [담당자](https://github.com/Innvoaid/dentlink-client/pull/5055#discussion_r4909158724)·[테스트](https://github.com/Innvoaid/dentlink-client/pull/5055#discussion_r4909158729)·[추가금](https://github.com/Innvoaid/dentlink-client/pull/5055#discussion_r4909158743) 세미콜론 삭제는 저장소 .prettierrc의 semi=true와 충돌한다. [NumberInput](https://github.com/Innvoaid/dentlink-client/pull/5055#discussion_r4909158737)은 onInvalidDraft를 쓰고 0이 유효한 경우 빈 입력 확정 시 표시와 폼 값이 달라질 가능성이다. 현재 유일한 호출부인 추가금 수량은 min=1이다. PR 리뷰 처리 요청 시 별도로 판정하고 대응한다.
- **재개**. [DL-17717](https://innovaid.atlassian.net/browse/DL-17717)·[DL-17871](https://innovaid.atlassian.net/browse/DL-17871)은 진행 중. 피드백 API가 준비되면 현재·연관 주문 피드백 조회, 읽음과 N 배지, orderdetail_view.isNewRelatedOrder를 실제 계약에 맞춰 확인한다. 앱은 별도 담당이다. 통합 QA·실수집·병합·배포는 별도이며 자동 모니터링 없이 대기한다.

## 2026-12-14 · DL-17876 노션 최종 상태 (웹·앱)

- 사용자 확정. Amplitude 진행률은 코드 반영을 기준으로 판단한다. 구현과 합의된 제외 처리가 모두 끝나면 개발 완료이고, 배포·실수집 QA는 별도다. 이전 기록의 개발 중 표시는 당시 상태다.
- [웹](https://app.notion.com/p/innovaid/1aece072e82f8082b52ce49e409d3f6d?v=1f4ce072e82f80e0a8ae000c4ea73a4c) 9종·[앱](https://app.notion.com/p/innovaid/1aece072e82f8082b52ce49e409d3f6d?v=200ce072e82f80d4b19d000c12b2d785) 10종의 중복을 제외한 11개 행 모두 진행률만 개발 완료로 변경하고 개별 재조회했다. 프로덕트·환경 구분은 유지했다. [인쇄](https://app.notion.com/p/1d7ce072e82f804c8fc6fb28ef373495)도 사용자 지시로 포함했다. 웹 a37b7acc8 상단 인쇄 메뉴 열기에서 orderId·remakeCount 전송 확인, OrderPrintActions 테스트 5/5 통과. 제품 코드와 Jira는 이번에 변경하지 않았다.

## 2026-12-14 · DL-17876 기공소앱 주문 상세 Amplitude 특이사항과 재개 지점 (DL-17718)

- **앱 최종 기준**. [PR #67](https://github.com/Innvoaid/dentlink-lab-app/pull/67) `feat/DL-17718` → `release/v1.1.1`, 코드·회귀 검사 [74de0d26](https://github.com/Innvoaid/dentlink-lab-app/commit/74de0d26d50b2e4e50d1b03d1240abff2851405b), 문서 [8434ef96](https://github.com/Innvoaid/dentlink-lab-app/commit/8434ef96e29869a53e43fb68e7a413dc84502655)까지 푸시. 로컬·원격·PR 일치, 작업 트리 깨끗함. [웹 #5055](https://github.com/Innvoaid/dentlink-client/pull/5055) `a37b7acc8`까지 대조. 피드백 외 요청된 개발을 마치고 대기한다.
- **개인 메모 전용 예외**. 취소·보류 사유는 클릭할 수 없는 안내라 집계하지 않는다. 리메이크 이력 탭은 [tabName](https://app.notion.com/p/436ce072e82f817089c0ebc2a65c084d)이 정해질 때까지 해당 탭 클릭만 제외한다. 실제 상태 변경 시트에서의 보류 요청·해제나 회차별 다운로드는 정상 집계한다.
- **피드백 푸시 집계 예외 · DL-17871**. 사용자 확정으로 처리 완료, 카드 Ready for Deploy. 일반 주문과 같은 링크로 수신해 Amplitude `push_click`의 `pushType`은 기존 `All`로 남는다. 피드백 푸시 클릭만 따로 집계할 수 없다. 주문 상세의 피드백 표시·읽음과는 별개이며 `isNewRelatedOrder`와 `relatedorder_toggle_click`은 반영됐다. 사용자 요청으로 개인 메모에만 남기고 마감한다. 추후 요청 시 푸시 구분값과 분석 명세부터 확인한다.
- **앱 10종**. [슬랙](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1797218248265759)과 [노션 앱 목록](https://app.notion.com/p/innovaid/1aece072e82f8082b52ce49e409d3f6d?v=200ce072e82f80d4b19d000c12b2d785) 및 개별 댓글 기준. 바로가기·배송 조회·승인 배너는 `sidepanel_click`·`shippingtracking_click`·`orderstatus_banner_click`으로 교체. `patientinfo_click`·`shippingschedule_click`·`orderdetail_tab_click` 추가. `linktalk_orderdetails_click`·`downloadsingle_click`·`downloadall_click` 보완. Jira 앱 목록에서 [change_orderstatus_click](https://app.notion.com/p/1f4ce072e82f807c85f9fe4eb37ace94)까지 추가 확인해 반영했다. 앱에 인쇄·ZIP·리메이크 요청은 만들지 않는다.
- **전송값**. 분석 키·값은 API에서 노션 형식으로 변환한다. 승인 배너 `productType=App`, UTC `requestedAt=yyyy:HH:mm`(월·일 없음), `responseAt=yyyy/MM/dd HH:mm`. 기존 상세 진입은 Q4 유지. 상태 변경은 ‘다음’을 제외한 요청 클릭에만 현재 회차 승인 정보·상품 ID 배열·영문 previousStatus/changedStatus를 기록한다. 다른 orderStatus와 선택한 배송 status는 코드값이다. 단일·일괄 fileExtension은 문자열 배열, 일괄은 downloadType=default, fileRound는 선택 회차(원주문 0). 미리보기는 현재 파일 기준이고 메모·타임라인에서 디자인 컨펌으로 잘못 기록하지 않는다.
- **앱 최종 확인**. [DL-17876 앱 댓글 45648](https://innovaid.atlassian.net/browse/DL-17876?focusedCommentId=45648)과 웹 45647. Jira는 Ready for Deploy다. 노션에서 앱 10종과 웹 전용 인쇄까지 11개 행의 개발 완료를 재확인했다. ‘확인 요청·미작업’ 목록에서는 완료 행이 보이지 않으므로 이벤트명으로 찾는다. 치과에서 계속 사용하는 이벤트의 미운영 전환은 없다.
- **앱 PR 검토**. 12/14 [#67](https://github.com/Innvoaid/dentlink-lab-app/pull/67) `8434ef96`에서 GitHub 리뷰·인라인 스레드·일반 댓글 모두 0건으로 CodeRabbit 대응 대상이 없었다. 앱의 분석 기준은 [네이티브 주문 상세 7절](https://github.com/Innvoaid/dentlink-lab-app/blob/8434ef96e29869a53e43fb68e7a413dc84502655/docs/migration/order-detail.md#7-분석-이벤트)이다. 12/9 Q20에서 보류한 상태 변경 클릭은 DL-17876에서 반영했다. 공통 지침 검토에서 추가 기능 수정은 없었다.
- **검증과 재개**. 주문 상세 Jest 19개 묶음 247건 통과. 전체 485건 통과, 기존 App.test.tsx의 RNGestureHandlerModule 로드 실패 1개 묶음, 기존 타입 오류 6건·미리보기 key 경고 1건. 변경 파일 ESLint 오류 0, Prettier·diff 검사 통과. 이번 변경은 이벤트 수집만으로 기존 양 기기 검증을 재사용했고 새 기기 실행·실수집 확인은 하지 않았다. [DL-17718 댓글 45649](https://innovaid.atlassian.net/browse/DL-17718?focusedCommentId=45649)과 DL-17871은 피드백 API 대기로 진행 중. 다음은 피드백 조회·연관 주문·N 배지 계약 확인 후 연동. 실기기 저장·승인·취소·다운로드 QA, 실제 수집, 병합·배포는 별도다. 기존 `~/Repository/worktrees/dentlink-lab-app-dl-17718`을 유지한다.

## 2026-12-14 · DL-17876 기공소 웹 Amplitude 특이사항과 재개 지점

- **웹 체크포인트**. [DL-17717](https://innovaid.atlassian.net/browse/DL-17717) `feat/DL-17717`은 `034e0b636`에 이어 `a37b7acc8`까지 푸시했다. [PR #5055](https://github.com/Innvoaid/dentlink-client/pull/5055) → `release/v1.97.0`의 head와 원격·로컬 일치. 피드백 API를 제외한 현 요청의 웹 구현은 여기서 멈춘다. 다음에는 조회 API와 N 배지 계약을 확인하고 연동한다. 병합·배포·실수집 QA는 별개다.
- **특이사항 검색어**. DL-17876, Amplitude, requestedAt, responseAt, previousStatus, changedStatus, fileRound. [노션](https://app.notion.com/p/innovaid/1aece072e82f8082b52ce49e409d3f6d?v=1f4ce072e82f80e0a8ae000c4ea73a4c)의 이벤트별 댓글과 연결 속성까지 대조했다. 아래 12/14 사용자 확정 예외 두 건은 웹·앱 공통이며 개인 기록으로만 보관한다.
- **전송값**. 기공소 새 상세에서만 상태 변경 전후는 공통 영문 명칭(New, Lab Processing 등)을 쓰며 디자인 업로드·제작 시작은 진행 중의 세부 단계로 처리했다. 다른 이벤트의 orderStatus는 기존 코드값이다. 승인 배너의 [requestedAt](https://app.notion.com/p/348ce072e82f80a08cd2f85a61aaaba4)은 명세 그대로 연도:시:분(월·일 없음), [responseAt](https://app.notion.com/p/348ce072e82f804fa8a0c8be2815baa1)은 정정 댓글대로 연/월/일 시:분이다. 웹은 UTC 기준이며 누락·오류 시각은 생성하지 않는다. 향후 요청 시각 명세가 정정되면 orderDetailAnalytics.ts와 OrderHeader.test.tsx를 함께 갱신한다.
- **중복·공용 영향**. 단일 다운로드 아이콘과 미리보기 안의 다운로드는 같은 처리 경로다. 일괄은 일반·ZIP과 사용자가 고른 회차를 기록한다. 레일 직접 클릭만 집계한다. 치과의 기존 승인·배송·타임라인은 유지했다. 기존 리메이크 요청은 유지한다.
- **앱 반영 전 기록**. [DL-17876 댓글 45647](https://innovaid.atlassian.net/browse/DL-17876?focusedCommentId=45647)에 웹 9건을 정리했다. 당시 앱 작업이 남아 공용 카드는 진행 중이었다. 노션 orderprint_click·downloadsingle_click은 개발 중으로 변경했다. [앱 요청 목록](https://app.notion.com/p/innovaid/1aece072e82f8082b52ce49e409d3f6d?v=200ce072e82f80d4b19d000c12b2d785)은 확인 요청·미작업만 표시하므로 WEB·APP 공용 7건은 확인 요청으로 유지했고 실제 목록에 남은 것도 확인했다. 앱 전용 2건은 건드리지 않았다. 이후 진행률은 위 ‘DL-17876 노션 최종 상태’에서 확인한다.
- **검증**. 주문 상세 93/93, Clinic·Lab·Admin 타입·린트 및 푸시 가드·커버리지 통과. E2E는 정적 NO_IMPACT. 공용 UI 린트는 Storybook 플러그인 중복으로 설정별 분리 검사, 기존 훅 경고 3개. Lab 전체 1,951개 중 1,947개 통과. 미변경 밀링센터 LocationDetail → McDetailPageLayout → Notifications → useMediaQuery의 테스트 환경에 window.matchMedia가 없어 4건 실패. 해당 브라우저 함수만 일시 모의한 분리 재검사 4/4 통과, 테스트 환경 수정은 커밋하지 않았다.

## 2026-12-14 · 기공소 주문 상세 Amplitude 예외 확정 (DL-17717·DL-17718)

- 사용자 확정. 웹·앱에서 클릭할 수 없는 취소·보류 사유는 클릭 이벤트를 수집하지 않는다. 수집을 위해 클릭 동작을 추가하지 않는다.
- 리메이크 이력 탭은 [노션 tabName](https://app.notion.com/p/436ce072e82f817089c0ebc2a65c084d) 값이 정해질 때까지 해당 탭 클릭만 제외한다. 웹도 같은 원칙을 따른다. 기존 리메이크 요청(`remake_click`), 회차별 파일 다운로드 등 별도 이벤트는 유지한다.
- 이벤트 이름·속성 키·타입·값은 [노션 분석 명세](https://app.notion.com/p/innovaid/1aece072e82f8082b52ce49e409d3f6d?v=1f4ce072e82f80e0a8ae000c4ea73a4c)에 맞춰 API 데이터와 화면 상태에서 변환한다. 데이터 자체를 얻을 수 없거나 해당 동작이 없을 때만 재검토한다. 치과가 쓰는 공용 이벤트의 전체 미운영 전환은 하지 않는다.
- 기록 시점에 웹 [#5055](https://github.com/Innvoaid/dentlink-client/pull/5055) `034e0b636`은 웹 대상 반영 완료. 앱 [#67](https://github.com/Innvoaid/dentlink-lab-app/pull/67) `c2cbde20`은 기존 기능 반영 완료, Amplitude 후속 9종은 대조만 완료했다. 기존 3종 교체·신규 3종·속성 보완 3종의 구현과 검증이 남았다. 피드백 API 대기는 별도다. 이번 결정은 개인 메모리에만 기록했다.

## 2026-12-14 · DL-17717 기공소 웹 Amplitude 반영

- [웹 PR #5055](https://github.com/Innvoaid/dentlink-client/pull/5055) · feat/DL-17717@034e0b636 푸시 및 PR 반영. [슬랙 원문과 답글 14개](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1797218248265759), [노션 이벤트](https://app.notion.com/p/innovaid/1aece072e82f8082b52ce49e409d3f6d?v=1f4ce072e82f80e0a8ae000c4ea73a4c), 개별 댓글·속성 기준으로 웹만 수정했다. 아래 조사 시점과 달리 교체·신규 5종이 WEB·APP 공통으로 표시된다. 앱 전달 문안은 사용자에게 제공했다. 앱 코드와 홈·연관 피드백은 범위 밖이다.
- **교체·신규**. 레일 직접 클릭은 `sidepanel_click`(file/additionalfee/memo/timeline/addinfo), 현재 출고·픽업의 배송 조회 링크는 `shippingtracking_click`(선택한 배송 상태), 열리는 승인·업로드 배너는 `orderstatus_banner_click`(requestedAt, 자동 처리 시 detailType=auto_approval 포함)으로 교체했다. 환자 정보와 달력은 `patientinfo_click`, `shippingschedule_click`. 새 배너 클릭은 원주문·리메이크의 해당 승인을 사용하며 기존 공용 호출은 유지한다.
- **범위 판단**. 취소·보류는 사용자가 클릭 동작이 없으면 제외하도록 지시했다. 비활성 SKIP도 집계하지 않는다. 레일 같은 항목을 다시 눌러 접어도 클릭 1회, 창 크기·직접 URL·리메이크 파일 안내가 패널을 열면 0회다. 일정 펼침·이전 배송 이력 카드는 배송 조회 링크 집계에서 제외했다. 인쇄는 상단 인쇄 메뉴를 열 때 한 번만 기록한다. QR 및 메뉴 안의 개별 선택은 중복 집계하지 않는다.
- **보완**. 파일 일괄 다운로드는 버튼을 누를 때 일반·ZIP 모두 downloadType, fileRound(선택한 회차, 원주문 0)를 전송한다. 단일·일괄 fileExtension은 평탄한 문자열 배열이다. 기존 상태 변경 이벤트는 선택 회차의 isDesignCheck와 승인 유형, 상품 ID 배열을 보완했다. 기존 remake_click은 유지했다.
- **노션**. 전송 중단 후 미운영 전환 요청은 서비스 전체에서 중단된 이벤트에만 적용한다. 승인과 배송은 이미 Office 전용, 타임라인은 Office·Lab 공용이고 기존 WebView도 사용하므로 미운영 처리한 행은 없다. 프린트 등 배포·QA 후 완료 요청은 아직 완료로 바꾸지 않았다.
- **검증**. Lab 269건, DLOS 516건, 타입·린트 및 정적 E2E 영향 점검 통과. 클릭 시 AMP_Track 인자와 호출 횟수 확인. 실제 수집, 실서버 QA, 병합·배포는 하지 않았다. 피드백 API는 별도 대기.

## 2026-12-14 · 주문 상세 Amplitude 추가 요청 조사 및 인계

[슬랙 논의](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1797218248265759)와 [노션 웹 요청 목록](https://app.notion.com/p/innovaid/1aece072e82f8082b52ce49e409d3f6d?v=1f4ce072e82f80e0a8ae000c4ea73a4c)을 웹 `098fd05b8`과 앱 `50f4bafb` 당시 작업 코드에 대조했다. [DL-17876](https://innovaid.atlassian.net/browse/DL-17876) 관련 후속이다. 홈 5건은 다른 담당이고 연관 피드백 DL-17871은 별건이다. 두 작업 채팅에 전달했으며 이 요청의 구현·실수집 검증·노션 상태 변경은 하지 않았다.

- **웹 교체 3건**. `timeline_click` → `sidepanel_click`(레일 직접 클릭, `panelName`은 file/additionalfee/memo/timeline/addinfo), `inshipping_card_click` → `shippingtracking_click`(주문 ID·주문 상태·배송 상태), `approval_status_click` → `orderstatus_banner_click`(기존 `requestAt`·`confirmRequestDetailType`과 명세 `requestedAt`·`detailType` 대조). 기존 치과·WebView 공용 경로는 보존한다. 전송 중단 확인 후 기공소에 한해 노션 미운영 처리 범위를 구분한다.
- **웹 신규 2건과 파일**. 환자 정보 `patientinfo_click`, 배송 달력 `shippingschedule_click`에 `orderId`·`orderStatus`. `downloadall_click`은 일반만 연결되어 ZIP과 `downloadType`(default/zip)·`fileRound`(선택 회차, 원주문 0) 보완 필요. `downloadsingle_click`은 이미 연결됨. 양쪽 다운로드의 `fileExtension` 중첩 배열을 명세 `String[]`과 대조한다.
- **기존 동작과 확인 사항**. 웹 리메이크 요청은 `OrderHeader`에서 `useOrderDetail.handlerCreateRemake`까지 `remake_click`이 연결돼 중복 추가 불필요. 취소·보류는 클릭 없는 안내이고 `orderprint_click`은 주문서 인쇄 메뉴 선택 시 호출된다. 클릭 가능한 배너만 수집할지, 프린트 아이콘과 실제 인쇄 선택 중 어느 시점으로 할지는 미확정이다. 사용자가 필요시 직접 문의한다. 슬랙에 게시하지 않았다.
- **앱**. 웹 확정 후 같은 이벤트를 요청할 예정이며 새 5종은 조사 당시 WEB 표기다. 기존 3종과 단일·일괄 다운로드는 연결돼 있다. 앱 바로가기 4종과 승인 이벤트의 `productType: "Web"`을 앱 명세와 재대조한다. 리메이크 요청 버튼·인쇄·ZIP은 기존 앱 범위에서 제외했다. 웹·앱 모두 추가 구현은 사용자 지시를 기다린다.

## 2026-12-14 · DL-17718 기공소앱 주문 상세 후속 수정과 기기 점검 완료

- **현재 상태**. [PR #67](https://github.com/Innvoaid/dentlink-lab-app/pull/67)은 `feat/DL-17718` → `release/v1.1.1`로 열려 있다. [c2cbde20](https://github.com/Innvoaid/dentlink-lab-app/commit/c2cbde209ccea3d51ed2d6d21e00044359bd846a)까지 로컬·원격·PR 일치, 작업 트리 깨끗함. 이번에 `f3ec3524` 첨부 미리보기, `24eabfc0` 담당자·책임자와 의사, `912a8b67` 메모·타임라인, `c2cbde20` 가격 요약을 푸시했다. 아래의 2ab153e 시점 인계·기기 검증 대기 기록을 갱신한다.
- **가격 요약 정정**. 개편 전 웹뷰 하위 행과 [웹 정정 24f7e6fcf](https://github.com/Innvoaid/dentlink-client/commit/24f7e6fcfaac848445c5144421a01cb3a2ef674d)를 확인하고 사용자가 승인했다. 앱 `7b42638f`의 표시 변경을 되돌려 기공소 가격 요약은 정산 유형과 무관하게 PVS 요금과 0원 행을 제외한다. 일반 추가금·할인, 추가금 요청 목록·건수의 PVS 제외, 배송·픽업은 그대로다.
- **기존 PR 후속**. `2ab153e4..50f4bafb`에서 자동 승인 1시간 미만 문구, 주문 응답 검증·타임라인 읽음 갱신, 소속에 따른 조회·변경 권한, 출고일 선택·저장 전 휴무일 확인을 보완했다. 인계받은 의사명 클릭·선호사항 이벤트와 첫 주문 배지, 수동 디자인 승인 대기 회수·자동 승인 대기 제한도 앱 코드에서 확인했다.
- **앱 결정**. [Figma 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=717-15779#2045377579)과 사용자 확인에 따라 담당자와 책임자는 로그인한 기공소 직원이 후보에 있을 때 첫 줄, 체크는 현재 지정자에게 둔다. 앱은 선택 시 즉시 저장, 책임자 미지정 시 진입점 숨김·지정된 경우 ‘책임자 없음’으로 해제를 유지한다. 치과의사는 [앱 시안](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=268-39223)에 따라 검색과 목록을 바로 열고 초기 선택은 없다. 현재 의사와 다른 사람이 선택되고 검색 결과에 보일 때만 완료할 수 있다.
- **메모·타임라인·파일**. 새 글과 메모별 수정 초안·첨부를 분리했다. 수정은 해당 카드에서 하고 시트 종료 시 미저장 초안을 비운다. iOS 파일 선택기 전환은 보존한다. 작성·수정 중에도 지원 파일은 URL이 있으면 미리본다. 공용 업로드 결과의 선택적 URL을 쓰고 저장에는 기존 파일 ID만 쓴다. 타임라인은 메뉴에서 순서를 고를 때만 바뀐다. 파일·메모·타임라인에서 이름과 URL이 있는 지원 형식은 ID 없이도 미리보기·이전/다음·개별 다운로드 가능하다. 일괄 선택은 ID 필수, 앱 3D는 STL·PLY만, OBJ·GLB와 iOS WebM은 다운로드로 유지한다.
- **기기 검증**. 외부 iOS 26.5·Android API 36에서 동일 DEV 주문으로 담당자·책임자 정렬 및 체크, 치과의사 선택 상태, 메모 수정 중 PNG 미리보기·복귀, 타임라인 정렬을 확인했다. Android는 새 글 입력 후 다른 메모 수정·취소, 의사 검색 결과 없음과 초기화도 확인했다. iOS 키 입력은 도구로 확인하지 못했다. 코드 교체 중 React 훅 오류와 Android 개발 번들 재로딩 중 검은 화면·로딩 지연이 있었다. 다시 불러온 iOS와 재실행한 Android에서 주문 상세·선택창·메모가 열렸고 훅 오류 재현, 크래시, Android ANR은 관측되지 않았다. 두 기기 Reactotron 연결 확인.
- **자동 검증**. PVS 정산 유형 미지정·정액·비율 3건은 수정 전 실패, 수정 후 통과했다. 일반 추가금·할인 순서도 검증했다. 주문 상세 Jest 17개 묶음 232건 통과, 전체 470건 통과·기존 `App.test.tsx` 제스처 핸들러 초기화 실패 1개 묶음. 변경 파일 ESLint·Git 공백 검사 통과, 전체 타입 검사는 기존 오류 6건 그대로, 저장소 전체 lint도 기존 오류가 남아 있다. 마지막 가격 필터 변경은 자동 검사로 확인했고 기기에서 PVS 주문을 재검증하지 않았다.
- **다음**. 피드백은 UI 구현, 조회 및 연관 주문 데이터 연결 대기. 앱 Amplitude 추가 요청은 확정·지시 대기. 실제 등록·저장·삭제, 신규 파일 업로드, 권한별 실제 승인·취소와 회차별 실서버 QA, Detox는 이번 검증에 포함하지 않았다. 병합·배포는 별도 지시를 기다린다. 기존 전용 워크트리 `~/Repository/worktrees/dentlink-lab-app-dl-17718`을 계속 사용한다.

## 2026-12-14 · 웹 PR #5055에서 담당자·책임자와 의사 변경, 입력·첨부 보완

- **완료**. [2f0fb8288](https://github.com/Innvoaid/dentlink-client/commit/2f0fb8288c4da9dcfa9d640392a51d3ed98a7e4d) 원격 `feat/DL-17717` 및 [#5055](https://github.com/Innvoaid/dentlink-client/pull/5055) 반영. 대상 `release/v1.97.0`. 아래 ‘선택창과 입력 동작 재점검’의 답변 대기 2건과 복구 항목을 처리했다. 앱, Jira, Figma, PR 병합·배포는 변경하지 않았다.
- **확정된 범위**. Figma 댓글·답글 124→139건. 새 15건의 주제는 [변경 후보 본인 우선](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=717-15779#2045377579)과 [치과 의사 변경창](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1561-33650#2045369006)이다. 사용자가 앱 의견을 반영해 웹의 담당자와 책임자 양쪽 모두 본인 우선으로 지정했다. 본인이 후보에 있으면 첫 줄, 기존 체크는 지정자에 유지한다. ‘책임자 없음’은 이때 둘째 줄이다. 기존 저장창을 유지해 책임자 미지정 주문도 담당자 메뉴에서 설정할 수 있다. 본인을 임의로 후보에 추가하지 않는다.
- **의사 변경**. DLOS 검색·라디오, 이름·이메일, [선택 상태](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1561-33452), [검색 결과 없음](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1561-33807), 화면 높이 80% 상한과 목록 안 스크롤 적용. 기존처럼 현재 의사가 있으면 첫 행에 선택해 열고 이름으로 검색한다. 다른 사람을 선택해야 완료 가능하고, 검색으로 선택이 가려져도 저장 대상을 보존한다. 닫았다 다시 열면 초기화한다.
- **복구**. 추가금 직접 입력·증감·최소 1과 정산액 강조, 인라인 메모 수정과 새 초안·첨부 분리, 첨부 클릭과 드롭·용량·URL 미리보기, 파일명 뷰어와 직접 다운로드 아이콘 분리, 미리보기 헤더 다운로드. 제품 규칙인 메모 500자와 첨부 한 개 500MB 유지. DLOS NumberInput은 라벨과 필수·유효하지 않은 입력 알림, Modal은 헤더 액션을 선택 옵션으로 확장했다. DLDS를 새로 도입하지 않았고 기존 공용 뷰어 내부는 유지했다.
- **검증**. Lab Jest 31개 묶음 261건과 DLOS 58개 묶음 516건, Lab·DLOS·Clinic·Admin 타입 검사, 한영 9키, E2E 정적 가드 NO_IMPACT 및 push 검사 통과. ESLint에서 주문 페이지 기존 경고 1건은 수정 전에도 확인했다. 인앱 브라우저에서 테스트 데이터로 본인 순서와 기존 체크, 변경 역할만 요청하는 값, 의사 18명 목록 내 스크롤 및 검색·선택·완료, 수량·정산액, 메모 초안 보존과 ZIP 동작을 확인했다. 테스트 서버 종료. 실서버 변경·실제 E2E 및 실물 QA는 수행하지 않았다.
- **다음**. 피드백 API 계약 확인 시 연동. 메인 세션이 전달한 12/14 Amplitude 추가 요청은 별도 지시 대기. 앱은 해당 세션에서 진행한다. 이번 범위에서 미반영된 새 웹 댓글이나 별도 질문은 발견하지 못했다.

## 2026-12-14 · 웹 PR #5055 선택창과 입력 동작 재점검

- 사용자 질문에 따라 웹 `feat/DL-17717@098fd05b8`과 `origin/master@d77c0b80d`, 주문 상세 Figma의 화면·안내·댓글을 대조했다. 코드상 확인한 미조치 건이며 실제 주문 조작과 제품 수정은 하지 않았다. 아래 이전의 '피드백 API만 대기' 판단을 보완한다.
- **디자이너 답변 대기** 사용자가 [담당자 순서](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=593-39940)와 [치과의사 변경](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=717-15862)을 이미 문의했다. 웹은 로그인한 본인·현재 담당자 우선 정렬 없이 후보 순서에 현재 담당자를 표시한다. 담당자·책임자 선택 후 양쪽을 편집하는 기존 저장창을 다시 띄우는 연결은 FE 판단이다. 책임자 미지정 시 담당자 메뉴를 거쳐야 한다. 치과의사 변경은 기존 검색창과 현재 의사가 맨 위인 라디오 목록을 검색형 드롭다운으로 바꿨다. 변경창 자체의 별도 웹 시안은 확인되지 않았다. 이 변경을 먼저 알리지 못했다.
- **복구 검토** [추가금 입력 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=618-6490)과 기존 화면의 수량 −/+가 웹 패널에 없다. DLOS NumberInput을 검토한다. `OrderMemos`는 개별 항목 인라인 편집을 작성란 재사용으로 바꿨다. 다른 메모 수정 진입이나 입력창 Esc가 작성 중 글과 임시 첨부를 지울 수 있다. 작성·수정 중 첨부는 이름·삭제만 있어 기존에 URL이 있으면 가능하던 미리보기와 [시안의 용량 표시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=618-6499)가 빠졌다. 저장된 목록은 별도다.
- **파일 이동·동작** `OrderFileRows`는 파일·메모·타임라인에서 미리보기 다운로드를 상단 아이콘에서 하단 버튼으로 옮겼다. ZIP 등 뷰어 미지원 파일의 이름을 눌러도 바로 받는다. 개편 전 `FileUI`는 이름과 URL이 있으면 본문 클릭은 안내 뷰어, 우측 아이콘은 다운로드였다. 피드백 사진 뷰어는 별도 시안이 있다.
- **재개** 제품 변경 승인 후 메모 초안 보존과 첨부, 수량 증감, 파일 클릭을 우선 검증한다. 디자이너 답변은 별도로 반영한다. 화면별 확인은 진입 버튼과 클릭 이후 화면을 구분하고 정렬·초깃값·저장 시점·취소 시 유지까지 대조한다. 기공소앱에는 사용자 전달용 조사 요청만 제공했으며 앱 시안과 기존 웹뷰가 기준이다.

## 2026-12-14 · 기공소앱 v1.1.1 리뷰 요청(PR #67)

- **PR**. [dentlink-lab-app #67 기공소앱 주문 상세 네이티브 전환](https://github.com/Innvoaid/dentlink-lab-app/pull/67)을 `feat/DL-17718`(`2ab153e`) → `release/v1.1.1`로 열었다. Draft 아님, 충돌 없음, 16커밋·174파일. 본문은 웹 `dentlink-client/.claude/skills/pr-create` 템플릿(Description·Issue·Changes·Task List·References·To Reviewers)으로 맞췄다. 앱 저장소에는 이 스킬이 없다. [DL-17718 댓글](https://innovaid.atlassian.net/browse/DL-17718?focusedCommentId=45637)에 링크와 검증 범위를 남겼고, 피드백 API가 남아 Jira는 진행 중을 유지했다(fixVersion 없음).
- **동기화**. `origin/main`(`7e58ef9`)은 이미 포함. 릴리즈에만 있는 DL-17804·17807·17801(#64~#66) 3건과 `merge-tree` 충돌 없음이라 병합하지 않았다. ios·android·package.json·Podfile 변경이 없어 CodePush 대상이다.
- **검증**. tsc 신규 0(기존 6건), 변경 파일 eslint 0, Jest 454건 통과(`App.test.tsx`는 기존 제스처 핸들러 목 누락). 앱 저장소에는 PR 전 E2E 가드가 없고 Detox는 실행하지 않았다. 피그마 최신 댓글 재대조: 앱 시안 마지막 댓글 12/11까지 모두 반영, 웹 12/14 배송 요약과 12/11 달력 점 규칙 반영. 웹 1:2989 Daniel의 "오늘 출고 예정 정보 없음" 질문은 주문 상세 밖이라 범위 제외.
- 사용자가 12/14 변경분의 기기 확인을 생략하기로 했다. 마지막 기기 확인은 12/11이다. 인계 시점에 이전 담당자가 최종 코드 리뷰·부작용 점검을 시작한 기록은 확인했으나 결과는 확인되지 않았다. 앱 전담 채팅에서 후속 작업 승인 시 기존 결과를 먼저 찾아 남은 범위만 점검한다. PR 병합과 CodePush는 별도 지시를 기다린다.
- **재개**. 다음 에이전트는 worktree `~/Repository/worktrees/dentlink-lab-app-dl-17718`(`feat/DL-17718`)에서 PR #67 리뷰를 확인한다. QA 포인트: AUTO 승인 미리보기·남은 시간 문구, 수동 승인 회수, 리메이크 회차 CAD 첨부, 배송 예정일+완료일 행, 디지털 주문 일정, 추가 정보 PVS·원주문 정보, 상태 변경 시트·취소(기존 웹뷰에 없던 쓰기 기능). 피드백 API가 나오면 `feedbackData` 연결.

## 2026-12-14 · 웹 PR #5055 리뷰 재점검과 첨부 미리보기 복구

- `d6763f9ad..24f7e6fcf` 제품 파일 13개와 테스트 파일 10개를 확인했다. 승인 안내, QR, 메모 권한, 타임라인, 추가금 수량, 가격 요약, 달력·레일·튜토리얼에서 PVS와 같은 추가 오판은 찾지 못했다. 정상 동작과 하위 소비 코드를 확인했고 PVS 요금 제외는 유지한다.
- **원인** 개편 전 `FileUI`는 이름과 URL이 있으면 파일명 클릭으로 뷰어를 열었다. [최초 개편](https://github.com/Innvoaid/dentlink-client/commit/d3da49af79b166fc370313df10dd3c6f7f68f791)에서 미리보기에 ID를 요구하고 썸네일 목록에 없는 OBJ·GLB를 다운로드로만 보냈다. 1차 리뷰에서는 ID 없는 항목으로 이전·다음 이동할 때 닫히는 문제만 고쳤다.
- **근거** Lab 117건, DLOS 관련 19건 통과. 임시 비교 테스트 12건으로 8개 형식의 직접 클릭 분기, ID 없는 파일로 이동, 세 가지 날짜 형식의 양방향 정렬을 확인했다. 모의 첨부와 뷰어·다운로드 대역을 썼다. 실제 서버 파일 조회·렌더링은 미검증이다. 임시 파일은 정리했다.
- **복구** [098fd05b8](https://github.com/Innvoaid/dentlink-client/commit/098fd05b824f41aae4f5da90fae17b163ba1b5ad)에서 파일 레일·메모·타임라인의 `OrderFileRows`가 실제 뷰어의 `getOrderApprovalPreviewVariant`를 사용한다. ID 없이도 이름·URL이 있는 지원 파일을 열고 OBJ·GLB를 3D 뷰어에 연결한다. 일괄 선택에는 계속 ID가 필요하며 미지원 형식은 다운로드한다.
- **수정 검증** 수정 전 5개 실패 재현 후 Lab 20개 묶음 124건(파일 11건) 통과. 뷰어의 분기와 3D 렌더러로 넘기는 URL·확장자를 검증했다. 3D 렌더러와 다운로드 요청은 대역을 사용했다. 실제 모델 렌더링과 서버 다운로드는 미검증이다. 웹 3개 서비스 타입·포맷·푸시 검사 통과, 기존 린트 경고만 있음. E2E 정적 판정 NO_IMPACT.
- **리뷰·재개** 한국시간 14시 16분 푸시. 사용자 요청으로 15분 대기를 앞당겨 14시 24분에 확인했다. CodeRabbit은 14시 20분 최신 커밋의 두 파일을 검토하고 새 지적 없이 종료했다. 기존 13건 해결, PR 승인·병합·배포 전. 피드백 조회·연관 스냅샷 API 대기.
- **앱** 앱 담당자에게 전달할 내용을 사용자에게 제공했다. 지원 형식의 미리보기에서는 ID 조건을 떼고 일괄 선택에만 유지할 사항이다. 앱 뷰어의 3D 지원은 STL·PLY로 한정되므로 OBJ·GLB는 별도 지원 전까지 다운로드를 유지한다. 웹 세션은 앱 코드를 변경하지 않았다.

## 2026-12-14 · 웹 PR #5055 추가 리뷰 및 PVS 요금 안내 정정

- **최종 기준** 기공소 주문 가격 요약에서는 PVS 요금과 0원 행을 제외한다. 이전 웹에서 상위 목록은 0원만 걸렀지만 [하위 가격 행](https://github.com/Innvoaid/dentlink-client/blob/aee7a84c8dad8151470a975c8833243175b391ab/shared/ui/src/OrderDetailUI/parts/BoxComponent/OrderDetailBoxSummary/OrderDetailBoxSummaryPriceItem.tsx#L28-L32)은 LAB과 PVS가 함께 오면 렌더링하지 않는다. 상위 필터만 보고 내린 1차 판단을 철회하고 [24f7e6fcf](https://github.com/Innvoaid/dentlink-client/commit/24f7e6fcfaac848445c5144421a01cb3a2ef674d)에서 복구했다. 추가금 요청 목록·건수와 배송·픽업의 PVS 표시는 변경하지 않았다.
- **검증** 정산 유형 누락·정액·비율과 본인·타 기공소를 조합한 테스트가 수정 전 실패하고 수정 후 통과했다. 일반 정산·할인·가림을 포함한 Lab 20개 묶음 117건, 웹 3개 서비스 타입, 변경 파일 린트와 포맷, 푸시 검사 통과. 전체 린트는 기존 경고만 있었다. E2E 정적 판정 NO_IMPACT, 실서버 E2E 미실행.
- **결과** 기존 답변을 정정하고 [추가 지적](https://github.com/Innvoaid/dentlink-client/pull/5055#discussion_r4908340707)에 답변해 해결했다. 한국시간 13시 41분 푸시 후 13시 56분에 최신 커밋 검토 완료와 추가 지적 없음, 13건 모두 해결을 확인했다. 리뷰 승인·병합·배포 전이다. 웹은 피드백 조회·연관 스냅샷 API 대기.
- **앱 인계** 앞서 전달한 PVS 요금 표시 안내를 철회했다. 앱 담당자는 가격 요약의 `getOrderDetailSummaryExtraFees`와 표시 테스트도 기존 PVS 제외 기준인지 확인한다. 웹 세션은 앱 코드를 수정하지 않았다.

## 2026-12-14 · 웹 PR #5055 CodeRabbit 처리

- **결과**. [리뷰 수정 5732968d6](https://github.com/Innvoaid/dentlink-client/commit/5732968d6abcaeab2b5c1d1498a3285ad76cdaf0)을 `feat/DL-17717`에 푸시하고 [PR #5055](https://github.com/Innvoaid/dentlink-client/pull/5055)의 HEAD와 일치함을 확인했다. 인라인 12건 중 11건 수정, 1건 시안 유지. 모두 근거를 답글로 남겨 해결 처리했다. 종료 시점 미해결 0건, 추가 지적 없음. 리뷰 승인·병합·배포 전이다.
- **기존 동작 복원** 추가금 수량을 지운 뒤 2를 입력하면 12가 되던 문제를 수정했다. 빈 입력은 요청을 막고 포커스가 빠지면 최소 1로 보정한다. 할인 행 테스트는 실제 통화 포맷을 쓴다. 이때 잘못 적용한 PVS 요금 표시는 후속 커밋 `24f7e6fcf`에서 되돌렸다.
- **표시와 동작**. 자동 승인 1시간 미만 안내, ID 없는 첨부로 넘어가는 미리보기, 조회 중 이미 열려 있던 QR 메뉴, 잘못된 타임라인 날짜·시각을 수정했다. 달력은 선택된 오늘의 흰 글씨와 날짜별 일정 접근성 이름을 보완했다. 레일은 URL과 선택은 유지하면서 실제 열린 항목만 눌림으로 전달한다. 튜토리얼을 닫는 입력이 자동 안내까지 닫지 않도록 검증을 강화했다.
- **판단**. [디지털 제작 완료](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1267-28216)는 두 회색 점과 보통 굵기다. [실물 배송 완료](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=958-29438)와 같은 강조를 넣지 않았다. 경미한 제안은 5건 중 4건 반영(메모 대기·오류 상태, 레일 1670px 기준 상수, 타임라인 시각, 튜토리얼 조건문). 목록 상태는 기존 `OrderListLabDto.status?`도 선택 속성이라 계약을 유지했다.
- **검증**. 수정 전 오류 재현 후 Lab 20개 묶음 115건과 DLOS 58개 묶음 515건 통과. 메모리에서만 Popover capture를 끄면 새 테스트가 실패함을 확인했다. 웹 3개 서비스와 DLOS 타입, 변경 파일 린트·포맷, 푸시 검사 통과(기존 경고 있음). E2E 가드는 NO_IMPACT. 실제 주문 변경 및 전체 E2E는 실행하지 않았다. 다음은 피드백 조회·연관 스냅샷 API 또는 추가 리뷰 요청이다.

## 2026-12-14 · 기공소 웹 v1.97.0 리뷰 요청

- **PR**. [#5055 기공소 웹 주문 상세 화면 개편](https://github.com/Innvoaid/dentlink-client/pull/5055)을 `feat/DL-17717` → `release/v1.97.0`으로 열었다. 생성 직후 OPEN, Draft 아님, 충돌 없음. [DL-17717 댓글](https://innovaid.atlassian.net/browse/DL-17717?focusedCommentId=45636)에 링크와 검증 범위를 남겼다. 피드백 조회·연관 스냅샷 API 연동이 남아 Jira는 진행 중을 유지했다.
- **동기화**. 기존 `63252ec19`에 릴리즈가 이미 포함한 최신 `origin/master`(`d77c0b80d`, 누락 24커밋)를 병합해 `d6763f9ad`로 푸시했다. 릴리즈에만 있던 4건은 유입하지 않았다. PR 126개 파일과 예상 병합 결과의 파일 목록·증감 일치. 릴리즈의 링크톡 서포트 전송과 주문 상세 전송 분기를 대조했다.
- **검증**. 웹 3개 서비스·DLOS·E2E 타입, Lab 주문 상세 관련 107건, DLOS 514건, E2E 도구 249건 통과. 린트는 기존 경고만 있고 푸시 검사 통과. PR 가드 `NO_IMPACT`. 기존 주문 상태·안내 헬퍼와 완료 확인 변경으로 대응된 부분 외에 추가 수정은 없었다. DEV 실주문 변경과 스테이징 전체 E2E는 실행하지 않았다.
- **다음**. 별도 요청 전까지 리뷰 처리·릴리즈 병합·배포는 대기한다. 피드백 조회 API가 나오면 기존 카드에 연결한다. 데이터가 없어도 첫 튜토리얼은 기존 정책을 따른다.

## 2026-12-14 · 기공소앱 배송 일정 시안 변경 반영(푸시 `2ab153e`)

- **근거**. 웹 `63252ec19`, 웹 시안 [958:29558 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=958-29558#2045233745). 앱 시안에는 새 댓글이 없다. 앱 시안 설명("예정일 유지 + 완료일 추가")과도 같아져 Q24를 갱신했다.
- **다섯 항목 대조와 조치**. 기준은 앱 `5608dc3`다.
  1. 펼친 일정에서 예정일을 완료일로 바꾸던 동작을 고쳐, 예정일을 남기고 완료일 행을 추가한다.
  2. 출고 완료일·배송 완료일 행을 굵게 강조한다.
  3. 출고 전 운송장 발급 시 요약에 남던 예정일을 없애고 배송 조회만 보인다.
  4. 실제 배송 완료일이 없을 때 주문 완료일로 대체하던 동작을 고쳐 대시로 표시한다.
  5. 달력에서 완료된 일정의 예정일을 빼고 실제 날짜만 보인다. 운송장 조회·이전 배송과 겹치지 않는다.
- **변경 파일**. `orderDetailDelivery.ts`, `orderDetailDeliveryDisplay.ts`(타임라인은 scheduleRows를 그대로 사용), `OrderDetailDeliverySection.tsx`, 테스트 2개, 문서.
- **상태**. tsc 신규 0, eslint 0, Jest 454건 통과(`App.test`는 기존 목 누락). 사용자 지시로 [2ab153e](https://github.com/Innvoaid/dentlink-lab-app/commit/2ab153e4dba208253e9900b2d31b8d5b034051d1)를 커밋·푸시했고 원격과 일치한다. PR은 미생성. 기기 확인은 하지 않았다.

## 2026-12-14 · 웹 배송 정보 최신 시안과 앱 참고

- **저장**. 웹 `feat/DL-17717` [63252ec19](https://github.com/Innvoaid/dentlink-client/commit/63252ec19b8a3e0890296d2c9e96cba9eaa80702) 푸시 후 원격 일치와 작업 트리 정리 확인. `OrderDelivery.tsx`와 테스트, 한영 `orders.json`만 수정했다. PR·배포·앱 변경 없음.
- **근거와 반영**. [12월 14일 Mimi 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=958-29558#2045233745)과 출고 완료·배송 완료 접힘/펼침 4개 시안에 맞췄다. 출고 후 요약은 실제 출고일, 수령 후에는 실제 배송 완료일이다. 이전 설명의 배송 예정일을 요약에 쓰지 않는다. 펼치면 예정일과 완료일을 각각 표시하고 최신 완료일을 강조한다. [개발 가이드](dentlink-lab-order-detail-development-guide.md)
- **기존 동작과 FE 판단**. 상태·배송 조회는 기존 모달, 날짜·화살표는 일정 토글을 유지한다. 선발급은 조회만 가능하며 실적일이 없는 완료 건은 ‘–’로 표시한다. 기공소 국가별 날짜 형식과 조회 달력의 일정 수는 유지한다. 주문 완료 시각을 배송 완료일 대신 쓰지 않는다.
- **검증**. Lab 19개 묶음 107건(배송 15건), 변경 파일 ESLint·한영 키, 웹 3개 서비스 타입 및 푸시 검사 통과. 전체 린트는 기존 경고만 있다. 내장 브라우저에서 모의 응답으로 실제 배송 카드와 조회 모달을 열어 최신 출고·배송 완료·선발급·이전 배송·PVS 픽업의 운송장 번호, 조회 정보 없음, 일정 토글, 한영 표시를 확인했다. 임시 서버·탭을 종료했다. 실제 DEV 운송사 연동은 검증 범위 밖이다.
- **앱 전달용**. 앱 `5608dc3` 기준 요약 완료일은 이미 구현돼 있다. `orderDetailDeliveryDisplay.ts`의 `getOrderDetailDeliveryTimelineRows`는 예정일을 완료일로 대체하고, `OrderDetailDeliverySection.tsx`는 선발급 시 예정일이나 실제 배송일 누락 시 주문 완료일을 요약에 쓸 수 있다. 앱 시안과 대조할 때 두 경우와 완료일 강조, 달력 중복을 확인한다. 웹의 회차별 이전 배송·상단 최신 출고·픽업 조회 구분은 유지했다.
- **재개**. 웹 배송 건은 완료했다. 피드백 조회·연관 주문 스냅샷 API는 별도 대기다.

## 2026-12-14 · 기공소앱 DEV 전 최종 점검 반영(푸시 `5608dc3`)

- **범위**. 앱 `feat/DL-17718`에 [5608dc3](https://github.com/Innvoaid/dentlink-lab-app/commit/5608dc382cf499630639386cde837675b7bebbfc) 커밋·푸시(사용자 지시, 26개 파일), 원격 일치. PR은 미생성이며 생성 여부는 사용자가 결정한다. 피드백은 BE 대기로 제외했다. 비교 기준은 웹 `7da30f26d`·`5021ec28a`·`9f86447e2`, 개편 전 웹뷰 `63be5b99e`, 앱 Figma 전체(설명·미해결 댓글 11건 확인)다.
- **반영**.
  - 일정 달력은 점만 표시한다.
  - 덴처 연결 치식을 표시한다.
  - 의사 이름은 선호사항이 있을 때만 누를 수 있다.
  - 추가 정보에 PVS(픽업) 행을 넣었다. 리메이크는 원주문 정보(디자인 승인·조건 메모)를 보여 준다.
  - 의사 디자인 승인은 현재 리메이크 회차 값을 쓴다.
  - 책임자 변경 시트의 제목과 안내를 바꿨다.
  - 디지털 주문(`isShippable === false`)은 웹 일정 규칙을 따른다.
  - 승인 배너:
    - AUTO 승인은 미리보기로 연다.
    - 남은 시간을 실제로 계산한다.
    - `approval_status_click`·`confirmation_order_detail_click` 이벤트를 복구했다.
  - 추가금 요청·삭제 이벤트 3종을 복구했다.
  - 리메이크 현재 회차에서 CAD 원본을 나중에 첨부할 수 있다.
  - 출고일 변경 달력의 '오늘'은 직원 시간대 기준이다.
  - 리메이크 승인 문구를 "필요할 때 요청"으로 통일했다.
- **수동 디자인 승인 회수**. 웹 `9f86447e2` 사용자 확정에 맞춰 앱도 AUTO 대기만 비활성으로 두었다. 수동 승인 대기 중에는 상태 변경 → 디자인 진행 중(EXPIRE_APPROVAL)으로 요청을 회수할 수 있다.
- **의도적 차이·남은 것**.
  - 할인 금액 줄은 앱 `OrderLabDto`에 `discountPrice`가 없어 제외한다.
  - 시안을 따른 차이:
    - 담당자는 고르면 바로 저장한다.
    - 책임자 프로필 카드가 없다.
    - 배송 그래프의 접수일·취소일 대신 헤더 진행 단계를 쓴다.
  - 시간대 안내 문구는 새 웹에서도 보이지 않는 설명이다.
  - 상태 변경·취소는 기존 웹뷰에 없던 쓰기 기능이므로 QA 대상이다.
- **검증**. tsc 신규 오류 0, 변경 파일 eslint 0. Jest는 452건이 모두 통과했다. 다만 `App.test.tsx`는 기존 제스처 핸들러 목 누락으로 실행되지 않았다. 기기·DEV 확인은 하지 않았다(로컬 실행 환경 종료 상태, 실행 전 사용자 확인 필요). Jira·PR·배포 변경 없음.

## 2026-12-14 · 웹 점검 세 건 완료, 수동 디자인 승인 요청 회수 유지 확정

- **저장**. `feat/DL-17717`의 `9f86447e2`까지 푸시, 원격 일치와 작업 트리 정리 확인. 푸시 검사 통과. 전체 린트는 기존 경고만 있다.
- **사용자 확정**. 기공소 주문 상세는 디자인 개편이다. 화면은 최신 그림을 따르고, 기존 기능과 권한은 유지한다. 아래 과거 기록의 수동 승인 대기 비활성 및 정책 확인 대기 내용은 이 결정으로 대체한다. [개발 가이드](dentlink-lab-order-detail-development-guide.md)
- **웹**. 의사명 클릭·Amplitude·첫 주문 배지 보완 `5021ec28a`에 이어 [9f86447e2](https://github.com/Innvoaid/dentlink-client/commit/9f86447e2b227f6f2bf220ff2beeba99adab5c63)에서 `OrderDetailStatusChange.tsx`의 새 버튼 전용 차단 조건을 제거했다. [Figma 비활성 안내](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=713-15297)와 달리 수동 디자인 승인 대기 중에는 ‘상태 변경 → 디자인 진행 중 → 변경’으로 현재 회차의 요청을 만료시킨다. 기존 모달·API와 DLOS 버튼을 유지했다. 자동 진행 대기는 계속 비활성이고 시술 승인과 타 기공소 주문에는 회수를 제공하지 않는다.
- **검증**. `OrderHeader.test.tsx`에서 실제 버튼·모달로 원주문과 리메이크 2회차가 수정 전 막히는 현상을 재현했다. 수정 후 확인 전에 호출하지 않으며 확인하면 해당 회차 ID로 한 번 호출함을 확인했다. 자동 진행 대기·시술 승인·타 기공소까지 5건 추가, Lab 19개 묶음 105건과 웹 3개 서비스 타입 검사 통과. 공용 UI의 ESLint 플러그인 중복으로 설정별로 검사했다. 기존 any 경고 1건 외 오류 없음. 실제 주문 만료 요청·실브라우저 통합 검증은 하지 않았다.
- **이후**. 웹에서 이번 점검의 미조치 건은 없다. 피드백 조회·연관 스냅샷은 API 대기다. 웹 튜토리얼 첫 안내는 데이터와 무관하게 기존 조건을 따른다. 앱은 따로 관리한다. 앱 담당자가 참고할 사항은 수동 승인 회수 유지다. 앱 코드·Jira·PR·배포는 변경하지 않았다.

## 2026-12-14 · 이전 점검 시점의 웹 헤더 두 건 수정

- 웹 `feat/DL-17717` [5021ec28a](https://github.com/Innvoaid/dentlink-client/commit/5021ec28a4417f915fa8177cca8bd26d83d2b345) 푸시 후 원격 HEAD 일치. 아래 조사에서 확인한 의사명 클릭과 첫 주문 배지를 수정했다. 앱·승인 로직·피드백 API·PR·배포 변경 없음.
- `OrderHeader.tsx`에서 기존 `hasCasePreference` 조건으로 선호사항 모달을 열고 `casepreference_dentistname_click`에 기존 dentistId와 orderId를 전달한다. 의사명과 치과명은 시안의 14px이다. FE 판단으로 기본 밑줄 없이 클릭 가능한 의사명에만 마우스 오버·키보드 포커스 시 밑줄을 표시한다. 첫 주문 표시는 DLOS Yellow/600, 원 14px, 흰 별 10px, 간격 3px, 굵은 글자 12px로 시안과 맞췄다.
- 수정 전 신규 회귀 테스트에서 두 문제를 재현했다. 수정 후 새 테스트 3건 포함 Lab 19개 묶음 100건, 변경 파일 ESLint, 웹 3개 서비스 타입 검사 및 푸시 검사 통과. 전체 린트 경고는 있으나 오류는 없다. 실제 브라우저와 운영 분석 이벤트 수신은 이번 검증에 포함하지 않았다.
- **수동 디자인 승인 요청**. 개편 전 기공소 웹은 ‘승인 대기 → 상태 변경 → 디자인 진행 중’ 선택 후 해당 요청을 만료 처리했다. 현재는 [시안 설명](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=713-15297)대로 상단 버튼이 비활성이다. 배너의 승인 상세나 링크톡에서 같은 회수 진입점을 확인하지 못했다. 공용 모달의 `expirePending`과 API 호출 코드는 남아 있다. 자동 진행 대기와 시술 승인 건은 별개다. **다음 확인**은 치과 응답 전 요청을 거두고 다시 디자인 작업을 할 수 있어야 하는지다. 웹·앱 모두 확정 전 변경하지 않았다.

## 2026-12-14 · 웹 반영 전 점검과 기공소앱 공유

사용자가 DL-17718 담당자도 확인할 수 있도록 요청한 **조사 결과**다. 웹은 개편 직전 `63be5b99e`부터 `feat/DL-17717@4f3036e0d`까지 비교했다. 앱은 `feat/DL-17718@011a423`과 점검 당시 작업 중인 달력·덴처 변경분을 참조했다. 앱 수정 지시나 정책 확정은 없다.

| 비교 항목 | 웹 결과 | 기공소앱 참고 |
| --- | --- | --- |
| 의사 이름 클릭 | 기존 `OrderDetailBoxTitleDesktop`은 선호사항이 있으면 모달을 열고 `casepreference_dentistname_click`을 기록했다. 현재 `OrderHeader.tsx`는 이름만 표시한다. 본문은 입력 완료 항목만 보여 준다. 기존 클릭과 이벤트 복원 권장. | 앱 `OrderDetailScreen.handlePressDentistName`은 시트와 이벤트를 유지한다(LOD-056·057). 개편 웹에 맞춰 제거하지 않는다. |
| 첫 주문 표시 | [시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=788-42627)은 14px 노란 원 안에 10px 흰 별과 노란 글자다. 웹은 원이 빠지고 글자가 주황이다. | 앱 `OrderDetailHeaderSection`에 배지와 흰 별이 있다. 웹 보완 사항이다. |
| 수동 디자인 승인 요청 회수 | 기존 웹은 시술 승인이 아닌 `OFFICE_APPROVAL_PENDING` + 디자인 요청 `PENDING`에서 상단 상태 변경으로 요청을 만료시키고 제작 중으로 복귀할 수 있었다. 개편 웹은 [승인 대기 설명](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=713-15297)대로 버튼을 비활성화한다. | 앱 `src/configs/utils/orderDetailStatusChange.ts`도 같은 비활성 조건이다. `EXPIRE_APPROVAL` 처리 코드와 실제 진입 가능 여부를 구분한다. 기존 회수 기능 자체를 없앨지, 다른 진입점이 필요한지는 미확정이다. |

- **대조 결과**. 달력은 하루 최대 두 점, 덴처의 연결 치식은 해당 주문 값이며 연결 치식만 있어도 빈 문구를 숨긴다. 앱 작업 중 변경과 웹 기준이 일치한다. 웹은 출고 예정일이 없어도 ‘이전 배송 조회’에서 픽업 운송장을 열 수 있다.
- **웹 범위**. 환자·담당자, 레일·링크톡, 배송, 리메이크·파일, 메모·추가금·타임라인·출력, 타 기공소 제한, 밀링·덴처를 비교했다. CAD 파일 개수는 설명에만 있어 시안대로 생략했다. 피드백 API 연동은 제외했다. 웹 튜토리얼 첫 안내는 피드백 데이터 없이도 기존 노출 조건을 따른다.
- **검증과 다음 순서**. 시안 캡처 28건, 페이지 댓글·답글 105건(피드백 포함), 웹·DLOS 관련 테스트 132건 통과. 실제 주문 쓰기·전 화면 브라우저 재검증·앱 실행은 이번 조사에 포함하지 않았다. 웹 수정은 승인 대기, 회수 정책은 기획·디자인 확인 대상이다. 제품 코드·PR·배포 변경 없음.

## 2026-12-11 · 튜토리얼 딤 색상 통일

- 기공소 웹 `feat/DL-17717`에 [4f3036e0d](https://github.com/Innvoaid/dentlink-client/commit/4f3036e0d288b5608052803f4eb23629285e7d49) 푸시 완료. 원격과 로컬 HEAD가 일치하고 작업 트리는 깨끗하다.
- 첫 모달과 이후 모든 강조 단계의 배경 딤, 스크롤 가장자리 그라데이션은 DLOS 모달의 공용 `dialogBackdropColor`를 사용한다. 사용자가 단계 간 차이를 확인해 통일을 요청했다. `shared/dlos/src/components/Tutorial.tsx`의 검정 50% 고정값을 제거했다. 현재 공용값은 Neutral Cool 900, 불투명도 48%다.
- DLOS 타입 검사와 모달·튜토리얼·위치 계산 테스트 23건, 웹 3개 서비스 타입 검사와 푸시 검사를 통과했다. 린트에는 기존 경고만 있었다.
- 다음 재개점은 피드백 조회와 연관 주문 스냅샷 API 계약 확인 및 웹 연동이다.

## 2026-12-11 · 공용 튜토리얼 말풍선 움직임 조정

- 사용자는 공간에 따라 말풍선 위치를 바꾸고 스크롤이 더 가능한 가장자리에 그라데이션을 표시하는 동작을 유지하기로 했다. 상하 움직임은 사용자 요청이며 이동 폭과 속도는 FE에서 정했다. 사용자가 디자이너에게 공유한다.
- 기공소 웹 `feat/DL-17717`에 [557159740](https://github.com/Innvoaid/dentlink-client/commit/55715974057aa29bca43eba9d25a91e847869bee) 푸시 완료. 원격과 로컬 HEAD가 일치하고 작업 트리는 깨끗하다. DLOS `Tutorial.tsx`의 이동 폭을 3px에서 6px로, 편도 시간을 1.8초에서 1.6초로 조정했다. 기준 위치에서 위아래 3px씩 움직인다.
- 튜토리얼·위치 계산 테스트 17건 통과. 격리 Chromium의 모의 대상에서 말풍선 좌우·상하 배치를 확인했다. 왕복 3.2초, 이동 폭 6px, 화살표와 강조 영역 사이 최소 5px를 측정했고 동작 줄이기 설정 시 애니메이션이 꺼졌다. 웹 3개 서비스 타입과 푸시 검사를 통과했다. 린트에는 기존 경고만 있었다.
- 다음 재개점은 피드백 조회와 연관 주문 스냅샷 API 계약 확인 및 웹 연동이다.

## 2026-12-11 · 첫 말풍선에서 안내 모달로 복귀

- 사용자가 기공소 웹에서 튜토리얼의 이전·다음 이동이 의도대로 동작하고 첫 단계 피드백 안내 모달에 교체한 이미지가 표시되는 것을 직접 확인했다. 이 동작과 표시를 이후 변경 시 검증 기준으로 삼는다.

- Frankie와 Mimi가 제품 요약·주문 의사 정보 첫 말풍선에 ‘이전’을 넣기로 했다. [댓글과 주문 상세 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1435-28751#2043610301)에는 ‘다음’만 보이며 [말풍선 원본](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1498-32454)에는 두 버튼이 있다.
- 기공소 웹 `feat/DL-17717`에 [0175a3e84](https://github.com/Innvoaid/dentlink-client/commit/0175a3e8406261882bf49c936d6295dcc1d0ae21)을 푸시했다. 원격과 로컬 HEAD 일치, 작업 트리 깨끗함. 주문 상태와 무관하게 노출 대상 직원에게 먼저 보이는 피드백 모달을 첫 단계로 취급한다. 사용자가 설명한 1~5는 순서 예시다. 실제 단계 수는 모달과 현재 보이는 안내 대상 수로 계산한다.
- DLOS `onBackToIntro`로 첫 유효 말풍선에서 모달에 돌아간다. 모달에서 다시 진행할 때 이전에 첫 항목이던 대상을 잘못 선택하는 경우를 재현해 현재 보이는 대상을 다시 찾도록 했다. 첫 진입·재방문 구분은 유지하고 ‘다시 보지 않기’ 체크를 복원한다. 돌아와 해제한 뒤 닫기·다음으로 확정하면 다음 진입에 다시 표시한다.
- DLOS 499건·주문 상세 51건과 격리 Chromium 6건 통과. 실제 모달·말풍선·링크톡 헤더를 모의 주문 화면에 렌더링해 단계 수 변화, 왕복, 체크 유지·해제, 좁은 화면, 종료 후 링크톡 안내와 스크롤 복원을 확인했다. DLOS와 웹 3개 서비스 타입, 푸시 검사 통과. 기존 린트 경고만 있었다. 다음 재개점은 피드백 조회·연관 주문 스냅샷 API 계약 확인과 연동이다.

## 2026-12-11 · 주문 상세 튜토리얼과 자동 안내 동작 확정

- 기공소 웹 `feat/DL-17717`에 [21c5cd558](https://github.com/Innvoaid/dentlink-client/commit/21c5cd558ffff4469c46c11c520702e8ca6ab367)을 푸시했다. 원격과 로컬 HEAD가 일치하고 작업 트리는 깨끗하다. PR·배포·앱 변경은 없다.
- 첫 모달 위에 링크톡 번역 안내가 겹치고 튜토리얼 클릭이 번역 안내까지 닫아 읽음으로 기록됐다. DLOS Tutorial은 `intro`부터 마지막 말풍선까지 활성 상태를 공유한다. 자동 안내만 `Popover deferDuringTutorial` 또는 `useTutorialActive()`로 보류한다. 일반 팝오버·경고의 레이어는 유지했다. 공용 사용법은 [DLOS README](https://github.com/Innvoaid/dentlink-client/blob/21c5cd558ffff4469c46c11c520702e8ca6ab367/shared/dlos/README.md#tutorial)에 있다.
- 주문 상세에서는 첫 진입·재방문 모달과 말풍선 모두 배경을 눌러도 유지한다. 첫 진입 모달은 다음만 가능하고 재방문에는 X·Esc도 가능하다. 종료일과 직원별 저장 정책은 주문 상세에 유지했다. 링크톡은 안내 종료 시점에 미열람·768px 이상일 때 표시한다. 튜토리얼 조작으로 `isLinkTalkFirstEntry`가 바뀌지 않는다.
- 실제 mousedown으로 기존 재방문 오류 3건을 재현한 뒤 회귀 테스트를 추가했다. 최종 코드에서 DLOS 498건·주문 상세 50건, 격리 Chromium 모의 주문 13건(배경 유지, X·Esc·완료, 첫 방문·재방문, 숨김·만료·기열람, 직원 로딩, 너비 변경 등)이 통과했다. DLOS와 웹 3개 서비스 타입, 푸시 훅의 린트·가드·커버리지 검사 통과. 린트는 경고만 있었다. 실제 DEV 통합 QA는 수행하지 않았다.
- 다음 재개점은 피드백 조회·연관 주문 스냅샷 API 계약 확인과 연동이다. 새 요청 전까지 대기한다.

## 2026-12-11 · 기공소 웹 튜토리얼 모달 최신 시안·이미지 버전 반영 완료

- 기공소 웹 `feat/DL-17717`에 [9cd0dc50d](https://github.com/Innvoaid/dentlink-client/commit/9cd0dc50ddcbe48291f51e45a624f81c474f780a)와 [4c472bfc0](https://github.com/Innvoaid/dentlink-client/commit/4c472bfc0bc4587497d30515cedf4b889600c7f6)를 푸시했다. 실제 원격 HEAD 일치, 작업 트리 깨끗함. 아래 16:13 댓글 미반영 기록을 대체한다. PR·배포·앱·Jira·Figma 변경 없음.
- [최신 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1498-32588#2043565522)과 회차별 시안을 다시 확인했다. 1회 화면 예시에만 남은 두 줄보다 댓글 대상인 모달 원본을 우선해 양쪽 모두 제목 DLOS Primary/600, 한영 본문 한 줄, 좁은 화면 한글 단어 단위 줄바꿈으로 변경했다. 기간·직원별 기록·버튼 동작과 공용 DLOS는 그대로다.
- 최신 1회 일러스트는 앞서 사용자에게 전달한 432×200 PNG와 동일했다. 2회 예시의 의견 글자 크기는 8px로 첫 회의 9px와 다르다. 사용자 요청으로 파일 변경·업로드는 사용자 담당이며 기존 이미지 하나를 두 회차에서 계속 사용한다. 사용자가 CDN 교체를 알린 뒤 해당 경로에만 `?v=20261211`을 추가했다. 공용 URL 헬퍼 변경 없음.
- 주문 상세 50건, 이미지 버전 추가 후 튜토리얼 6건, 양쪽 커밋의 웹 3개 서비스 타입 및 푸시 검사 통과. 전체 린트 기존 경고·오류 0건. 격리 Chromium에서 모의 주문과 이전 전달 PNG로 한·영 첫 회·재방문, 1440×900 및 390×540 8건, 새 이미지 쿼리 요청 확인. 데스크톱 480×424, 좁은 화면 두 줄로 가로 넘침 없음. 실 CDN 응답과 실제 업로드 환경은 별도 확인하지 않았다.
- 추가 FE 변경 요청 전 대기. 다음 개발 재개점은 피드백 조회·연관 주문 스냅샷 API 확인과 연동이다. 사용자 로컬 확인 결과가 오면 해당 항목부터 처리한다.

## 2026-12-11 · 웹 변경 일괄 푸시와 Figma 최종 검토 후 대기

- `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`의 `feat/DL-17717`에서 27개 파일을 [2900c4095](https://github.com/Innvoaid/dentlink-client/commit/2900c4095d1c79adfa382af3fdea56ea27fdf94f) 한 건으로 커밋·푸시했다. 로컬 HEAD·추적 브랜치·실제 원격 브랜치 일치, 작업 트리 깨끗함. 아래 웹 미커밋 기록을 대체한다. 열린 PR 없음. PR·배포·Jira·Figma·앱은 변경하지 않았다.
- 덴처 단계·치식과 배송·제작 달력 점, 검토 중·취소(NEW/CANCELED) 연관 피드백 기본 펼침, 피드백 안내 모달과 4단계 말풍선, 배송·상태 변경·피드백 E2E의 화면 기반 처리 포함. 튜토리얼은 시작일이나 강제 쿼리가 없다. 기공소 주문 상세에서만 한국 시간 12/29 0시 종료, 직원별 `lab:order-detail-tutorial:2026-12:<employeeId>`에 seen·hidden을 기록한다. 다른 사용처의 DLOS Tutorial에는 적용하지 않는다. 사용자 로컬 동작 확인.
- 최종 주문 상세 50건, DLOS 496건, 아이콘 2건, E2E 도구 249건 통과. 웹 3개 서비스와 DLOS·아이콘·E2E 타입 통과. 커밋·푸시 훅 통과, 세 서비스 린트는 경고가 있으나 오류 없음. Admin DLOS 가드와 공용 설정 115건·훅 92건 및 커버리지 통과. 실제 계정 E2E 및 통합 QA는 별도다.
- **푸시 후 확인만 한 변경.** 웹 [주문 상세 페이지](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360)의 완료·미완료 댓글과 답글 61→62건. 기존 댓글 내용·해결 상태 변화 없이 [16:13 KST 새 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1498-32588#2043565522) 1건이 추가됐다. 직전 페이지 메타데이터와 대조해 변경된 레이어·설명은 코치마크 구역에만 있었다. 체크 후 닫기·다음 모두 향후 안내를 숨긴다는 설명은 이미 반영했다. 4단계 말풍선 컴포넌트 설명·표시도 직전 구현 자료와 같다.
- [모달 원본](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1498-32588) 제목 색은 Neutral Mono/900에서 Primary/600으로 바뀌었다. 본문은 ‘주문 상세에서 의사가 남긴 피드백을 바로 확인할 수 있어요.’ 한 줄, 1·2회 480×424다. [첫 회 화면 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1500-32995)는 ‘의사가 원하는 기준과 지난 주문에서 받은 피드백이 있다면, 주문 상세에서 바로 확인할 수 있어요.’ 두 줄 480×448이다. [2회 화면](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1500-33030)은 모달 원본과 같다. 현재 코드는 양쪽 모두 진회색 제목과 ‘주문 의사가…’ 두 줄이다. 원본 예시 이미지 내 의견 글자도 첫 회만 8→9px, 상단 위치 21→19px로 변경됐다. 기존 432×200 PNG는 댓글 이전 내보내기다. 실제 사용자 CDN 교체 여부는 미확인이다.
- **재개점.** 사용자가 로컬 확인 중이므로 자동 수정·추적 없이 대기한다. 승인 시 댓글이 직접 가리킨 모달 원본을 기준으로 색상과 한영 본문을 조정하고 두 회차 일러스트 차이를 재확인한다. CDN 업로드는 사용자 담당이다. 별도 API 후속은 기공소 피드백 조회·연관 주문 스냅샷 연결이다. 읽음 POST는 이미 준비했다.

## 2026-12-11 · 웹 튜토리얼 시작일 정정

- 사용자 확인으로 시안의 21일은 배포 예정일이다. 코드에는 시작일이 없고 로컬·배포 환경 모두 즉시 노출된다. 한국시간 2026-12-29 00:00부터 노출을 종료한다. 아래 이전 기록의 21일 시작 조건을 대체한다. 별도 테스트 경로 없이 직원별 키를 삭제하거나 seen·hidden으로 바꿔 새로고침한다.
- OrderDetailTutorial과 테스트 수정. 12/11 최초·재진입과 29일 종료 포함 6건, ESLint와 diff 통과. 제품 미커밋.

## 2026-12-11 · 웹 튜토리얼 테스트용 강제 실행 제거

- 사용자 요청에 따라 수동 쿼리 두 종류와 이를 전달하던 prop·타입·초기 화면 분기·미리보기 전용 테스트를 제거했다. 아래 과거 미리보기 기록은 더 이상 유효하지 않다. 노출 기간·직원별 저장 및 E2E의 실제 안내 버튼 처리만 유지한다. 제품 브랜치 feat/DL-17717 미커밋.
- 주문 상세 Jest 9개 묶음 50건 통과. 타입 및 diff 통과. 변경 파일 ESLint 오류 0, 주문 페이지의 기존 style 미사용 경고 1건. 격리 Chromium의 모의 주문으로 기존 쿼리 유무와 한국 시간 시작 전·기간 중·종료 후 등 한영 8건을 확인했다.

## 2026-12-11 · 웹 연관 주문 피드백 펼침 기준 정정

- 사용자가 전달한 앱 시안 설명 `412:48442`(12/10)와 12/11 기획·디자인 확인에 따라 검토 중(NEW)·취소(CANCELED)는 리메이크 여부와 무관하게 연관 주문 피드백이 펼쳐진 상태로 시작한다. 12/8 웹 댓글의 취소 리메이크 주문은 현재 주문 피드백 기준이다. 두 카드의 노출과 접기 동작은 독립적이다.
- 웹 `feat/DL-17717`의 OrderFeedback.tsx와 OrderFeedback.test.tsx만 추가로 수정했다. 제품 미커밋, 앱 변경 없음. 일반 취소·취소 리메이크에서 기존 실패를 재현하고 수정 후 주문 상세 Jest 9개 묶음 51건, Lab 타입·해당 파일 ESLint·diff 확인 통과. 연관 읽음 처리와 현재 주문 카드 유지도 검증했다. 실제 피드백 조회 API 대기와 튜토리얼 이미지 확인은 아래와 같다.

## 2026-12-11 · 기공소웹 튜토리얼 1회·재방문 안내 구현

- 웹 `feat/DL-17717` 기준 `2bcd7eb7c` 이후 덴처·달력 변경과 함께 이 워크트리에 미커밋으로 저장했다. 이번 범위는 기공소 웹 구현·의견·보고다. 앱·Jira·PR·배포는 변경하지 않았다.
- [모달 최신 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1498-32588)과 [설명](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1488-33686)을 다시 읽었다. 앞선 건너뛰기 버튼은 X로 대체됐다. 첫 모달만 다음 필수이며 X·체크박스·배경 클릭·Esc 종료가 없다. 이후 X는 이번에만 종료한다. 다시 보지 않기를 체크하고 X 또는 다음을 누르면 향후 모달과 코치마크 전체가 숨겨진다. 체크 후 다음을 누른 현재 회차에는 4단계를 안내한다. [코치마크](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1435-29238)는 컴포넌트 설명에 따라 첫 안내에서도 X로 종료할 수 있다. 별도 다시 보기 버튼은 없다.
- 사용자가 지정한 한국 시간 2026-12-21 00:00 이상, 12-29 00:00 미만. 열린 자동 안내도 종료 시점에 닫는다. 상세 진입마다 브라우저·활성 직원 ID 기준으로 `lab:order-detail-tutorial:2026-12:<employeeId>`에 seen 또는 hidden을 기록한다. 주문·환자 데이터 저장 없음. 직원별 브라우저 저장은 FE 선택이며 기기 간 동기화는 없다. 저장소 차단 시 강제 안내로 주문 접근을 막지 않는다. 수동 `?tutorial=feedback`은 재방문 모달부터, `?tutorial=preview`는 말풍선부터 표시한다. 수동 미리보기는 기간과 무관하며 실제 노출 기록을 읽거나 바꾸지 않는다.
- LabOrderDetail·OrderDetailTutorial·FeedbackTutorialPopup, 한영 문구와 회귀 테스트, 공용 DLOS Tutorial 닫기 위치와 공용 SvgTutorialClose를 반영했다. 기존 전용 닫기 파일만 제거했다. 제작 정보·일정·사이드 메뉴·추가 정보 순서, 디지털 주문 전용 문구와 반응형 추적을 유지했다.
- 주문 상세 Jest 9개 묶음 50건, DLOS 58개 묶음 496건, 아이콘 생성 2건, Lab·DLOS·아이콘 타입 검사, 변경 Lab ESLint, 번역 키와 diff 확인 통과. 격리 Chromium에서 실제 LabOrderDetail과 DLOS에 모의 주문·주변 모듈을 넣고 미국 태평양 시간대에서 한국 시간 경계, 첫 모달 Esc와 배경 차단, 4단계·이전/완료·X, 같은 화면 갱신과 재진입, 체크+다음 및 체크+X, 직원 분리, 미리보기, 종료 시 열려 있던 말풍선을 확인했다. 1440px에서 480×448 모달, 320×160 말풍선, 390×540 좁은 화면 확인. 실제 DEV 통합 QA와 구분한다.
- 이전 로컬 일러스트의 ‘지난 주문 피드백’이 [최신 Figma 원본](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1498-32552)에서는 ‘주문 피드백’으로 바뀌었다. 안내 한 줄도 달라졌다. 업로드용 432×200 PNG는 `/Users/parkjongsun/.codex/visualizations/2026/12/03/01a23b6d-e06a-78f3-8fb3-203cb52d1506/20261211-onboarding/lab-order-detail-feedback.png`에 저장했다. 사용자 제공 S3 직접 주소는 403으로, 현재 실제 CDN의 원본 일치 여부는 확인하지 못했다. 격리 테스트에는 Figma 내보내기 파일을 사용했다. 개발·운영의 기존 `universal/assets/images/onboarding/lab-order-detail-feedback.png`가 이전 그림이라면 사용자 교체가 필요하다. 코드의 CDN 주소 조합은 유지했고 PNG는 저장소에 넣지 않았다.
- 사용자가 E2E는 기간 분기 없이 노출 시에만 처리하도록 지시했다. `e2e/clinic/utils/lab.ts`의 gotoLabOrderDetail에서 페이지당 한 번 Playwright 핸들러를 등록한다. 첫 안내는 다음을 누르고 말풍선에서 X를 누른다. 이후 모달에서는 X만 누른다. 체크박스·저장값·제품 날짜는 건드리지 않는다. 04_labShipment 주문 1·2 생성 후 상태 전환, 05_labStatus 기공소의 보류·제작·승인대기 전환과 최종 완료 상태 검사, 08_orderFeedback 승인 대기 전환에 적용했다. 05의 Review Order 등 치과 페이지는 제외한다. 기존 업무 assertion·테스트 목록·제외 범위는 유지했다.
- E2E 타입과 diff 통과. scripts/e2e-lifecycle.test.js에 헬퍼 회귀를 추가했고 격리 Chromium에서 실제 헬퍼와 주문 상세·모의 주문 버튼으로 한·영 첫 방문/재방문, 미노출, 별도 말풍선, 늦은 안내, 읽기 검증, 무관한 팝업 보존 등 11가지 확인. pnpm e2e:check 첫 실행은 새 헬퍼 테스트가 성공했으나 전체 종료 코드 1이었고 출력 필터로 실패 항목을 식별하지 못했다. 출력 확인을 위해 다시 실행한 결과 249건 모두 통과했다. 실제 계정 04·05·08 및 전체 STG 공식 E2E는 미실행이다.
- 다음은 최신 이미지의 개발·운영 CDN 교체 여부 확인과 사용자 승인 후 제품 코드 저장이다. 피드백 조회·연관 스냅샷 연결은 백엔드 대기다.

## 2026-12-11 · 웹 브레이크포인트 · 튜토리얼 설명과 시안 변경 조사

- 요청은 파악까지다. 웹 `feat/DL-17717` HEAD `2bcd7eb7c` 이후 덴처·달력 13개 로컬 변경과 새 아이콘들을 그대로 유지했다. 이번 점검에서는 제품 코드·Jira·Figma·앱을 수정하지 않았다. 구현을 재개할 때 이 작업 트리부터 대조한다.
- [주문 상세 페이지](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360) 직전 61개와 이번 61개 항목의 ID·본문·해결 상태가 같았다. 페이지 필터에서 빠지는 답글은 파일 전체의 최신 댓글로 보완했다. 오늘 확인된 타 기공소 배너·덴처 제품 요약·피드백 N 해제 기준은 이미 반영했다. 피드백 재진입 시 실제 읽음 결과 조회는 API 연동 단계다. [팝업 문구 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1372-27559#2043303883)의 제목 질문은 이후 시안의 ‘주문 피드백 확인 기능’을 우선한다. DL-17717·상위 DL-17321·[튜토리얼 디자인 DL-17830](https://innovaid.atlassian.net/browse/DL-17830)에서 추가 노출 기준을 찾지 못했다.
- [새 설명](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1488-33686)은 피드백 기능 안내와 개편 코치마크를 21일부터 28일까지 일주일 노출한다. [두 모달](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1498-32588)은 480×448, 닫기 X 없이 첫 노출은 ‘다음’만, 두 번째는 ‘다시 보지 않기’ 체크박스와 ‘건너뛰기’·‘다음’이다. 제목과 본문이 바뀌었다. 그림의 조건부 문구는 피드백이 있을 때 해당 정보를 볼 수 있다는 뜻이며 자동 안내 대상 제한으로 단정하지 않는다.
- [첫 번째 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1372-27559)와 [두 번째 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1500-32530), [기본 말풍선](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1435-28750)과 [건너뛰기 포함 말풍선](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1498-32454)을 확인했다. [제작 정보](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1435-29238) → [배송 일정](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1435-29742) → [사이드 메뉴](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1435-30246) → [추가 정보](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1435-30750)의 대상·순서는 유지된다. 최신 예시에서는 1~3단계에 노출 차수에 따른 건너뛰기 옵션, 마지막에는 이전·완료가 있다. 네 설명 문구와 두 번째 모달의 체크박스/버튼은 현 코드 미반영이다. 참고 화면에는 건너뛰기가 있으므로 첫 노출에는 설명의 명시적 예외를 적용한다.
- 현재 lab 주문 상세는 `?tutorial=feedback`과 `?tutorial=preview`만 지원한다. FeedbackTutorialPopup은 X와 확인으로 닫고 OrderDetailTutorial과 독립이다. 구현 승인 시 안내 모달의 ‘다음’부터 4단계를 연결하고 건너뛰기, 설명과 DLOS 모달·툴팁의 닫기 동작, 기존 미리보기, 디지털/제한 주문 분기를 확인한다. 피드백 API 없이 화면 작업부터 가능하다. 자동 노출은 정확한 시작·종료 시점(28일 포함 여부), 첫 노출 판정 단위·재노출 빈도, 두 번째 이후 미체크 시 반복 여부와 저장 범위를 확정해야 한다. ‘두 번째’와 ‘최대 두 번’을 동일시하지 않는다.
- [연관 주문 피드백](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1472-32018) 예시 높이는 601→559px다. 댓글 두 개가 각각 21px 낮아졌다. 현재 웹의 두 줄 말줄임·더보기와 맞아 별도 높이 변경은 필요 없다. 전체 페이지 구조·텍스트 비교와 변경 화면 확인 기준으로 이외 새 웹 수정은 확인되지 않았다. 전 화면 픽셀 비교나 DEV 통합 QA는 하지 않았다.

## 2026-12-11 · 웹 덴처·달력 최신 시안 적용 완료, 제품 코드는 로컬 미커밋

- 사용자 최종 기준은 기공소웹 주문 상세의 표현이 과거 논의와 다를 때 명백한 오류나 모순이 없다면 최신 실제 시안을 우선한다는 것이다. 동작·권한·데이터의 확정 정책을 예시 값만으로 바꾸지 않는다. 직전 기록에서 남긴 두 항목은 해소됐다. 웹에서 디자이너에게 다시 확인할 사항은 현재 없다.
- 웹 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`, `feat/DL-17717`의 기준 HEAD·원격은 `2bcd7eb7c`. 이후 변경 13개는 이 워크트리에 저장했다. 이번 추가 구현분은 별도 제품 커밋·푸시 지시가 없어 미커밋이다. PR·배포·Jira·앱 변경 없음.
- [덴처 웹 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1472-33456) 기준으로 DentureWorkflow·ProductSummary와 한영 orders 리소스를 조정했다. Proposed Workflow 247~400px, 20px 간격, 제품 최소 320px. 카드 내부 587px 미만에서 기존 가로 화살표 단계가 위로 간다. 실제 노트가 없을 때만 제목을 숨기며 요청은 유지한다. 현재 회차의 연결 치식은 주문 자체의 splintedToothNumbers만 사용한다. 일반 주문은 기존 product 우선이다. 표기는 기존 치식 순서·번호 변환과 Splinted Crown을 유지했다. 시안의 Splited Crown은 오탈자로 보았다. 제품명과 치식 굵기는 일반 제품과 덴처 공통이다.
- 두 14px 단계 표시는 Figma 원본으로 shared/icons의 SvgWorkflowStep·SvgWorkflowStepCurrent와 생성 결과를 추가했다. 별도 CDN 업로드나 DLDS 추가 없음. 추후 커밋 시 새 SVG 두 개·생성된 TSX 두 개 및 생성 목록 두 개를 포함해야 한다.
- [배송 달력](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=971-29439)과 [제작 달력](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1293-34012) 모두 OrderDeliveryCalendar에서 DLOS Calendar 날짜 아래 4px 점 하나, 겹치면 최대 두 개를 표시한다. 색 원 확인 요청은 철회한다. 월 이동 전용, 오늘 강조·범례 전체 표시는 그대로다. 앱도 이 기록을 참조할 수 있지만 구현은 앱 담당 범위다.
- 검증은 주문 상세 Jest 8개 묶음 43건, 아이콘 생성 2건, Lab·아이콘 타입 검사, 변경 파일 ESLint, 한영 키와 git diff --check 통과. 격리 Chromium에서 모의 주문과 실제 웹 컴포넌트로 카드 302·362·628·629·715·1050px, 긴 단계명·노트·요청, 현재 단계와 FDI, 달력 단일·복수 일정을 확인했다. 가로 넘침 없음. 715px 예시에서 단계 247×260, 간격 20, 공용 카드의 1px 실선으로 전체 높이 347px(시안 345px). 실제 DEV 주문 연동·통합 QA는 별도다.
- 재개 시 현재 워크트리의 미커밋 변경부터 확인한다. 웹의 확정 범위에서 추가 구현은 없다. 피드백 조회·연관 스냅샷 API와 사용자가 추후 결정할 튜토리얼 자동 노출 정책만 남았다.

## 2026-12-11 · 웹 튜토리얼 보완 완료와 Figma 후속 확인

- 웹 `feat/DL-17717` [2bcd7eb7c](https://github.com/Innvoaid/dentlink-client/commit/2bcd7eb7ce60afa1bf425adade6b8f445a792adf) 푸시 후 원격과 일치. 미커밋 변경 없음. 앞서 앱이 참고할 웹 권한·읽음 기준을 개인 기록 `7b53031`로 먼저 공유했다. 앱 코드·PR·배포·Jira 변경 없음.
- 공용 DLOS Tutorial은 긴 영역에서 실제로 남은 쪽의 경계만 흐리게 열고, 끝에 도달하면 둥근 테두리를 복원한다. 강조 여백만 잘린 경우는 유지한다. 낮은 화면에서는 강조 영역과 말풍선 설명을 따로 스크롤하고 이동 버튼은 유지한다. 사용법은 shared/dlos/README.md에 반영했다. 기존 `?tutorial=preview`와 `?tutorial=feedback` 유지. 앱 적용 대상 아님.
- 검증은 DLOS 58개 묶음 496건, DLOS와 웹 세 서비스 타입 검사 통과. 격리 Chromium에서 실제 웹 컴포넌트와 모의 주문으로 시작·중간·끝·Home, 화면 크기와 콘텐츠 변경, 위쪽 말풍선, 키보드 종료와 동작 줄이기를 확인했다. 720×250, 상단 60px 조건에서 본문이 보이는 높이가 2px에서 64px로 늘고 설명 스크롤 중 버튼과 본문 위치가 유지됐다. 실제 DEV 통합 검증과 구분한다.
- [웹 주문 상세](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360) 댓글 59→61개. [타 기공소 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=713-15290#2043480800)은 [상단 회색 잠금 배너](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1472-31848)와 기존 주문 상태 배너 유지로 이미 반영했다. 예시 화면만 보고 타 기공소 권한을 확대하지 않는다. [연관 피드백](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1472-32018)의 N·NEW, 건수, 주문 링크, 사진과 더보기, [리메이크 이력](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=891-51328)의 보라색 테두리는 웹에 있다.
- **재개 1 · 신규 웹 시안.** [덴처 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-55197#2043492527)과 [제품 요약](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1472-33456)을 확인했다. 현재 DentureWorkflow의 단계 폭 200px·간격 24px를 시안의 247~400px·간격 20px, 우측 최소 320px와 대조해 재배치하고 현재 단계의 원을 채운다. 노트가 비면 워크플로우 상세 제목도 감춘다. ProductSummary가 덴처에서 연결 치식 행을 제외하므로 실제 해당 회차에 값이 있을 때의 표시를 확인한다. 예시에서 생략된 실제 노트·요청은 제거하지 않는다. 좁은 화면의 줄바꿈과 긴 노트도 검증한다. 기존 544px는 변경 전 기준이다.
- **재개 2 · 디자인 확인.** 현재 [배송 달력](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=971-29439)과 [제작 달력](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1293-34012), 배송 팝오버 인스턴스 955:74136·985:30709는 날짜 아래 작은 점이다. 배송 달력 속성에서도 4px Indicator를 확인했다. 웹은 [이전 요청](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=971-29439#2038330753) 반영 후 단일 일정은 날짜 뒤 색 원, 복수는 아래 두 점이다. 현재 점으로 변경할지 이전 색 원을 유지할지 확인할 때까지 유지한다. 앱 측에도 같은 표현에 대한 미확정 논의가 있다.
- 이번 Figma 요청은 변경점 파악까지여서 위 두 항목은 미수정이다. 다음에 웹 덴처부터 진행하고 달력은 답변 후 반영한다. 별도 대기는 피드백 조회·연관 스냅샷과 튜토리얼 자동 노출 정책이다. 읽음 POST는 연결 준비 완료다.

## 2026-12-11 · 기공소앱 웹 인계 반영·타 기공소 배너 `91df858` 푸시

- 앱 `/Users/parkjongsun/Repository/worktrees/dentlink-lab-app-dl-17718` · `feat/DL-17718` [91df858](https://github.com/Innvoaid/dentlink-lab-app/commit/91df858) 커밋·푸시, 로컬=원격·작업 트리 깨끗함. PR 미생성.
- 공정 이력: 코드 `"1014"`(웹과 같이 코드만)일 때와 빈 목록이면 숨김, 그 밖 실패는 실패 문구. 403·1018은 상세 화면 단계에서 별도.
- 덴처: 워크플로 응답 전 일반 요약·치식도 보기 대신 로딩. 시안 466:26205대로 단계 박스 여백 8·간격 4·chevron 20(mono500), 노트 행은 공용 속성 행, 노트 없으면 "워크플로우 상세" 제목 숨김.
- mono900: Mimi 댓글 2043461599 범위(제품 요약)만. 다른 섹션 굵은 mono800 유지.
- 타 기공소: 새 앱 시안 [APP/페이지 배너/조회 전용 474:26184](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=474-26184)·예시 466:26206(Mimi 댓글 2043500903)대로 헤더 아래·상단 카드 위 전체 너비 배너(mono800, 흰 잠금 16 `SvgObjectLockFilled` 추가, 높이 44). 문구 웹과 같음(ko·en·registry). 상단 카드 안 회색 상자 제거. 예시 화면의 추가금·메모 바로가기와 상태 변경은 일반 화면 복사로 보고 숨김 정책 유지.
- 앱 문서 LOD-020 정정·변경 이력. 메모 조회 차단은 앱에 이미 있음.
- 검증: tsc 기존 6(신규 0)·eslint 0·Prettier·Jest 188. iOS 로컬 DEV에서 일반 제품 요약, 배너(임시로 강제 표시 후 원복)·배너 있을 때 앵커 탭 이동 확인. 덴처·실제 타 기공소 주문은 DEV 데이터 없어 미확인, Android·Detox 미실행.
- 웹 후속 대조(aade6bfa4·7b53031): 추가 앱 조치 없음. 피드백 읽음 `POST /lab/orders/{orderId}/read`(DL-17795)는 앱 models에 없음 → 피드백 API 연결 때 swagger 재생성과 함께.
- 후속 [6110099](https://github.com/Innvoaid/dentlink-lab-app/commit/6110099) 푸시(사용자 결정 "최신 시안 우선, 명백한 오류가 아니면 시안대로"): 본문 굵은 라벨(의사 정보·추가 정보·가격)도 mono900, 리메이크 이력 회차 영역 보라 테두리(382:28475). 타 기공소는 별도 화면이 아니라 일반 화면의 액션·영역 차단이라 웹 `isDifferentLab`·`getOrderAccess`와 전수 대조 → 앱에 모두 있음, 추가 수정 없음. 달력 원형 음영 제안은 웹·앱 모두 이미 일정 하나면 원 채움·여럿이면 점이라 변경 없음. 디자이너에게 물을 것 없음. 정적 검사(tsc 기존 6·eslint·Prettier) 통과, 기기 확인은 저위험 색·테두리라 생략(리메이크 DEV 데이터 없음).
- 12/11 최종 검토 [c8a8862](https://github.com/Innvoaid/dentlink-lab-app/commit/c8a8862)(문서 Q1·Q4·Q8 답 정리) 푸시. 앱 피그마 미해결 댓글 15건·최근 추가 노드(466:26205·466:26206·474:26184) 재확인 결과 모두 반영, 디자이너 확인 없음. **앱 FE 개발 완료, 남은 것은 BE 대기와 QA뿐.**
  - 개발(BE 대기): 피드백 조회 API 연결(N 뱃지 포함, LOD-091), 피드백 읽음 `POST /lab/orders/{orderId}/read`(swagger 재생성 후), 피드백 푸시 종류 구분.
  - QA: 덴처·타 기공소·리메이크 실데이터 기기 확인, 오늘 변경분 Android·Detox. PR 생성 시점은 사용자 결정.
  - 웹 차이 1건 사용자가 웹에 전달: 연관 주문 피드백 펼침은 앱 설명 412:48442(12/10)와 12/11 기획·디자인 확인대로 검토 중·취소. 웹은 NEW만(12/8 "취소 리메이크 펼침" 댓글은 현재 주문 피드백 이야기).
- [011a423](https://github.com/Innvoaid/dentlink-lab-app/commit/011a423) 푸시: 스크롤 위로 버튼을 다른 화면과 같은 공통 `ScrollTopButton`+`useListScroll`로 통일(사용자 지적). iOS 확인.
- 지침: DEVELOPMENT_STYLE "Figma And QA"에 특정 상태 예시 프레임 해석 규칙 추가.

## 2026-12-11 · 기공소웹 메모 조회 차단과 피드백 읽음 처리

- DL-17717 웹 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`의 `feat/DL-17717`에 [메모 168184d33](https://github.com/Innvoaid/dentlink-client/commit/168184d33c6b783058877fae1f84b689f1b67868), [읽음 요청 3ee852982](https://github.com/Innvoaid/dentlink-client/commit/3ee8529825c9ec71bf41a175a447b315f8d470c6), [화면 연결 aade6bfa4](https://github.com/Innvoaid/dentlink-client/commit/aade6bfa4b2ef4d5364ad40e207374464b35f69c) 푸시 완료. 로컬 HEAD와 원격 일치, 미커밋 변경 없음. PR·배포·Jira 변경 없음.
- 직전 기록에서 남긴 타 기공소 메모 요청을 차단했다. 기공소 전환이 끝나고 활성 직원 ID와 소속, 주문 기공소가 확인된 경우에만 목록과 개수를 조회한다. 메모 쿼리는 직원·기공소별로 분리하며, 불허 시 자동 조회·수동 재조회·캐시 표시·레일 진입을 막는다. 직접 URL은 기존 파일 대체 선택을 유지한다. 기공소앱의 OrderDetailScreen은 타 기공소에서 이미 개수 조회와 새로고침을 생략한다. 이 항목은 앱 추가 인계 불필요. 아래의 기존 공정 이력 등 앱 인계 사항은 별개다.
- [DL-17795](https://innovaid.atlassian.net/browse/DL-17795) Ready for Deploy와 [DEV 명세](https://dev-api.dentlink.io/v3/api-docs)를 재확인했다. `POST /lab/orders/{orderId}/read`의 필수 `sectionType`은 현재 주문 ORIGINAL_FEEDBACK 또는 연관 주문 RELATED_FEEDBACK이다. 두 경우 모두 보고 있는 주문의 ID를 사용한다. 웹 도메인 타입, OrderApisLab.readSection, useReadOrderSection, 카드 콜백을 연결했다. 자동 또는 직접 펼친 카드에 미확인 변경분이 있을 때만 기록한다. 동일 변경분은 재요청하지 않고 새 수정분은 다시 기록한다. 실패한 요청은 다음 펼침에서 재시도한다. 현 화면의 N은 접을 때 해제하고 사용자 클릭 이벤트는 자동 펼침과 구분한다. 미리보기 및 데이터가 없는 실제 화면에 임의 피드백을 추가하거나 서버에 읽음 요청을 보내지 않았다.
- 검증 결과 모의 주문·API를 사용하는 Jest 12개 스위트 59건, 실제 API 래퍼 두 요청의 경로·본문, 격리 Chromium의 타 기공소 MEMO/EXTRA_FEE 직접 진입·내 주문·소속 전환 및 화면 회귀 확인. 치과·기공소·관리자 타입 검사 통과. 푸시 전 115건·92건 및 훅 통과, 기존 린트 경고가 남아 있다. 실주문·실서버 쓰기와 재진입 시 실제 읽음 유지 확인은 하지 않았다.
- 다음 재개점은 [피드백 조회 DL-17757](https://innovaid.atlassian.net/browse/DL-17757)와 [연관 주문 스냅샷 DL-17816](https://innovaid.atlassian.net/browse/DL-17816)이다. 두 카드 진행 중이며 이번 DEV 명세에는 기공소 피드백 조회가 없다. 계약이 나오면 실제 조회 결과를 OrderFeedbackData로 연결하고, 구성원별 변경분·N·재진입·비동기 진입 이벤트 1회를 대조한다. 별도 튜토리얼 자동 노출 정책은 사용자 결정 대기. 그 전까지 웹 작업 대기.

## 2026-12-11 · 기공소웹 덴처 제품 요약·주문 타이틀·조회 전용 안내 반영 완료

- 웹 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client` · `feat/DL-17717`에 [덴처 제품 요약 7c91d64f7](https://github.com/Innvoaid/dentlink-client/commit/7c91d64f71cc3533cf50de893ae7f53df20bf9de), [타 기공소 안내 초안 207b33a04](https://github.com/Innvoaid/dentlink-client/commit/207b33a04cb48a4d259f5ea88fdca082735a3537), [타이틀과 최종 조회 전용 배너 4aa1cb086](https://github.com/Innvoaid/dentlink-client/commit/4aa1cb0862358b75ebb692e084a2cf0f8585fc16)를 푸시했다. 원격 HEAD와 일치, 작업 트리 깨끗함. PR·배포·Jira 변경 없음. 치과·앱·공용 코드 변경 없음.
- 덴처 전용 웹 시안은 없어 사용자와 디자이너의 합의대로 기존 구성을 유지했다. Lab ProductSummary에서 DLDS가 남던 공용 OrderDetailBoxWorkflow 경로를 DLOS 카드와 웹 전용 DentureWorkflow로 교체했다. 기존 세로형 점·연결선과 좁은 폭의 화살표 단계를 DLOS 토큰과 기존 아이콘으로 구성했다. 단계 200px, 간격 24px, 상세 최소 320px 합계인 내부 폭 544px 미만에서 위아래로 배치한다. 이는 웹 구현 기준이며 신규 시안이 나오면 대조한다. 단계가 일치할 때 치식도 대신 동시 단계·현재 단계 강조·노트·현재 주문 요청과 제품 옵션을 표시한다. 해당 단계가 없으면 기존 일반 요약을 유지한다.
- 환자 케이스 ID는 현재 주문에서 바로 구하고 주문 작성 화면의 기존 조회 훅은 유지했다. 조회 중 일반 치식도가 잠깐 뜨지 않도록 하고, 조회 전후 동일 카드에 튜토리얼 강조를 유지했다. 다단계 틀니 다음 단계 버튼은 디자이너 확인대로 기존 헤더 위치와 동작 유지. 밀링 공정 이력은 별도 시안 없이 현재 DLOS 표·상태 배지·가로 스크롤 유지.
- [일반 타이틀](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-89662), 완료·타 기공소 예시와 원본 593:38288에는 환자명과 환자 정보 버튼만 있다. 성별·생년월일의 개별 변형과 이전 설명은 남았지만 화면과 카드 원본을 우선했다. 두 정보는 [환자 정보 패널](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=955-77090)에 유지했다. 출력과 날짜 형식 정책은 유지한다.
- [타 기공소 주문 안내](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1472-31848)는 진행 중 파란 인스턴스 1472:31952가 새 조회 전용 배너 1484:31802로 교체됐다. 최종본은 헤더 위 10px 간격, DLOS mono800 회색 배경, 흰색 잠금 16px, 문구 간격 6px, 한 줄 높이 41px. ‘다른 기공소로 전송된 주문입니다. 조회만 가능합니다.’ 및 영문 적용. 이전 태스크의 파란색·주황색 안내 기록은 폐기한다.
- URL 직접 접근 비교. 개편 전 63be5b99e는 타 기공소 MEMO와 EXTRA_FEE 탭의 내용을 렌더링하지 않았고, 현재 웹은 허용된 레일 항목에 없을 때 주소를 유지하고 FILE을 선택한다. 두 탭과 내 기공소 대조군을 실제 URL 쿼리를 넣은 격리 브라우저로 검증했다. 추가금 조회는 getOrderAccess가 차단한다. 메모 목록은 이전과 같이 주문 ID가 있으면 탭과 무관하게 요청한다. 서버가 실제로 반환하는 데이터와 권한은 미검증이며 이번 변경에서 요청 정책을 바꾸지 않았다.
- 검증 결과 주문 상세와 공정 이력 Jest 9개 스위트 45건, Lab 전체 타입 및 커밋 시 치과·기공소·관리자 타입 검사 통과. 푸시 전 세 서비스 린트 오류 0. 변경 파일 ESLint 오류 0, 기존 주문 페이지 style 미사용 경고 1건. 격리 Chromium에서 실제 상세·카드·레일·튜토리얼과 모의 주문으로 창 폭 11종, 400px 잘림 해소, 카드 585/586px 경계, 긴 옵션, 내 주문·타 기공소 전환과 안내 크기, 강조 영역 높이 234→402px 및 여백 8px 확인. 웹과 치과앱 다음 단계 조건 및 성공 이동 11건 모의 대조. 실주문·실기기·실서버 통합 QA는 이번 범위 밖이다.
- 다음 웹 재개점은 피드백 조회·읽음 API 연결과 튜토리얼 자동 노출 정책 확정 또는 후속 시안이다. 이번에 피드백 연동과 노출 정책은 변경하지 않았다. 읽음 POST 사양은 아래 12/11 기록 참고.

### DL-17718 기공소앱 인계 · 사용자가 직접 전달

앱 `feat/DL-17718`의 `fa1cfc5` 기준이다. 이 세션은 앱을 수정하거나 메시지를 전송하지 않았다.

1. INTERNAL 타임라인의 OrderDetailProcessHistoryList에서 문자열 NOT_FOUND_ENTITY 대신 실제 오류 코드 "1014"를 판별한다. HTTP 400·1014와 빈 배열은 공정 이력만 숨기고 그 외 실패 안내는 유지한다. 상세 자체 조회 거절 403·1018과 구분한다. 별도 디자인 없이 앱 카드와 웹 표의 상태 의미를 맞춘다.
2. [덴처 최신 앱 시안과 댓글](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=466-26205#2043461262)을 이전 466:26063보다 우선한다. 단계에 현재 주문이 포함되면 치식도 보기 미노출은 이미 적용. 로딩 중 일반 치식도 노출 여부, 단계 줄바꿈과 현재 단계 강조, 노트·옵션·상하악·요청 배치를 확인한다. [일반 제품 요약](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=254-20383#2043461599)의 굵은 글자 mono900 요청에 대해 OrderDetailToothChipRow 제품명은 mono800이 남아 있다.
3. 다단계 틀니 다음 단계는 기공소앱에 주문 작성 화면이 없어 숨김 유지(LOD-019). 기공소웹과 치과앱은 지원한다. 밀링 의뢰는 공정 이력과 별개로 앱 제외 유지. docs/migration/order-detail.md LOD-020의 웹 진입 경로 없음은 정정 대상이다. 웹은 자체 또는 허용된 협력 기공소의 본인 기공소 주문에서 페이지 제목 우측에 의뢰 버튼을 제공한다.
4. 타 기공소 안내는 앱의 기존 시안·권한을 유지한다. 웹은 상단 카드 위 잠금 배너와 새 조회 전용 문구로 바뀌었다. 기공소앱은 기존 문구가 남아 있어 전용 시안과 대조한다. 웹 타이틀은 성별과 생년월일을 제거하고 환자 정보 패널에 유지했다. 링크톡 조회 가능·입력 차단, 추가금·메모 숨김, 정산 금액 가림, 주요 액션 제한과 파일·이력·추가 정보 조회를 점검한다. 별도 앱 시안이 있으면 그 시안을 우선한다.

## 2026-12-11 · 기공소 웹 E2E·Amplitude 후속 반영 및 Jira 정리

- 웹 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`의 `feat/DL-17717`, [기존 E2E 수정 53d9b8e69](https://github.com/Innvoaid/dentlink-client/commit/53d9b8e69)와 [Amplitude 30177f080](https://github.com/Innvoaid/dentlink-client/commit/30177f08092e35d20a601e8278cc401a80d2e066) 두 건을 푸시했다. 로컬과 원격 일치, 작업 트리 깨끗함. PR·배포 없음. 앱의 `95e6978` 인계와 기획 원문을 확인했고 앱 코드는 변경하지 않았다.
- DL-17877은 Ready for Deploy, 웹 댓글 45591. 새 시나리오를 만들지 않았다. 기존 04 배송 2건, 05 상태 변경 8건, 08 피드백 1건의 주문 상세 접근을 점검했다. `e2e/clinic/utils/lab.ts`에서 기공소 헤더 안의 상태 변경 버튼과 열린 모달의 선택지·입력만 사용한다. `05_labStatus.spec.ts`의 완료 확인은 `OrderStatusBadge`의 현재 단계(aria-current=step)만 읽는다.
- DL-17876·DL-17871은 피드백 API 연동이 남아 진행 중으로 변경했다. 사용자 12/11 정정에 따라 Jira의 ‘해야 할 일’은 미착수 업무만 해당한다. 일부 구현 후 API를 기다리는 카드는 진행 중으로 유지한다. 웹 댓글 45590·45592. 태그 없이 각 카드에만 추가했다. `OrderFeedback`의 연관 카드 직접 클릭에만 `relatedorder_toggle_click`(현재 orderId 문자열, actionType open/close)을 전송한다. 진입 시 `orderdetail_view.isNewRelatedOrder`는 웹에서 연관 목록이 있을 때만 Boolean으로 기록한다. 최근 5건의 신규·수정 N 표시 기준과 동일하며 빈 배열은 false, 미조회는 속성을 생략한다. 기존 진입 이벤트는 주문별 한 번만 유지한다. 앱 전용 pushType은 웹 제외.
- 검증은 Lab·E2E 타입 검사, 격리한 주문 상세 Jest 7개 스위트 35건, e2e:check 248건, 한·영 모의 DOM에서 Playwright 상태 변경 5경로씩 10건 및 현재 단계 판정 통과. Lab 린트 오류 0, 기존 style 경고 1. 실주문·스테이징 E2E와 Amplitude 실수신은 검증하지 않았다.
- 저장 전 주문 상세 35건, E2E 도구 248건과 E2E 타입 검사를 재확인했다. 커밋 시 치과·기공소·관리자 타입 검사와 푸시 가드·훅 통과. 린트 등 경고는 있었다.
- **다음 FE 작업 후보.** [DL-17795](https://innovaid.atlassian.net/browse/DL-17795) Ready for Deploy. [DEV 명세](https://dev-api.dentlink.io/v3/api-docs)에 구성원별 `POST /lab/orders/{orderId}/read`가 있다. 필수 `sectionType`은 `ORIGINAL_FEEDBACK` 또는 `RELATED_FEEDBACK`이다. 서버 호출은 아직 미연결이다. 다음 구현 시 이 계약의 타입·요청과 모의 테스트부터 선행할 수 있다. 사용자 요청은 이번 변경분 저장과 잔여 작업 보고까지였다.
- [12월 11일 기획 답글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-33922#2041842493)에 따르면 열고 닫으면 즉시, 열어 둔 채 새로고침·재진입하면 다시 들어왔을 때 N이 사라진다. 현재는 접을 때 화면 내 해제까지다. 자동 펼침과 직접 클릭을 구분하고, 조회 연결 시 초기 읽음과 중복 요청을 점검한다.
- [DL-17757](https://innovaid.atlassian.net/browse/DL-17757) 조회와 [DL-17816](https://innovaid.atlassian.net/browse/DL-17816) 연관 주문 스냅샷은 진행 중이다. 이번 DEV 명세에서는 기공소 피드백 조회를 확인하지 못했다. 조회 결과·읽음 표시와 진입 이벤트를 연결하고 비동기 응답 시에도 진입당 한 번만 기록한다. 별도의 치과 피드백 알림 키는 확정 전이다.
- 튜토리얼과 피드백 팝업은 쿼리 미리보기 유지. 자동 노출 대상·시점·횟수·순서는 별도 확인한다. 다단계 틀니 버튼 유지 확정. 팝업 제목에 관한 디자이너 질문은 변경 지시가 없어 현행 유지. 개발·운영 CDN 업로드는 사용자 확인 완료. 앱 후속은 앱 담당 범위다.

## 2026-12-11 · 네 가지 예외 검토, 구현 전 대기

- 사용자가 디자이너에게 확인한 결과 다단계 틀니의 다음 단계 버튼은 현재 방식으로 유지하고 시안을 추가할 예정이다. 치과 웹·앱은 지원, 기공소앱은 주문 작성 화면이 없어 기존 방침대로 미지원이다.
- 웹 Figma 주문 상세 232:35360과 앱 주문 페이지 8:43828의 텍스트·레이어 및 댓글(웹 59개·앱 11개)을 확인했다. 기공소앱에는 [워크플로우 전용 시안](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=466-26063)이 있다. 앱 구현은 단계·노트·제품·요청 사항을 보여 준다. 양쪽 앱의 단계 포함 조건 일치. 기공소앱 담당자에게 최신 시안의 단계 줄바꿈·강조와 노트 포함 시 배치만 대조 권장. 웹 전용 틀니 요약, 양쪽의 타 기공소 안내·밀링 공정 이력 전용 시안은 해당 범위에서 찾지 못했다.
- **웹 후속 후보, 아직 미승인**. `ProductSummary`의 현재 주문이 포함된 DENTURE 분기는 기존 공용 `OrderDetailBoxWorkflow`를 그대로 써서 DLDS가 남아 있다. 격리 Chromium에서 실제 LabOrderDetail·DLOS 레일·제품 요약·기존 단계 UI와 모의 주문으로 카드 폭 400px에서 358px 공간에 407px 내용이 들어가 상세 값이 잘림을 확인했다. 글꼴·표본에 따라 숫자는 달라진다. 단계 데이터 대기 중 일반 치식도 카드가 먼저 나오고 응답 뒤 전용 카드로 바뀌며 튜토리얼의 첫 강조 대상에서 제품이 빠지고 의사만 남는다. 웹 전용 DLOS 카드 전환·본문 폭 대응·조회 중 전환·강조 대상 보완 권장. 일반 틀니는 단계에 현재 주문이 없으면 기존 일반 요약 유지. 디자이너에게 웹 좁은 폭 단계 배치와 타 기공소 경고 강조만 확인 권장.
- 웹·앱 타 기공소 제한은 대화 조회 허용·입력 제한, 추가금과 메모 숨김, 정산 금액 가림, 주요 주문 작업 제한이다. 파일·타임라인·추가 정보 조회와 웹의 별도 출력 권한은 유지한다. 웹 공정·가격·배송·출력 25건, 기공소앱 단계·노출·배송·표시 74건 통과. 실주문 권한 통합 검증은 하지 않았다. 아래 앱 공정 이력 1014 인계 사항 유지. 검토만 진행했으며 사용자 요청대로 제품 수정 및 직접 전달 전 대기한다.

## 2026-12-11 · DL-17718 기공소앱 담당자 인계 및 웹 대조

- **앱에서 확인할 동작 1건**. 기공소앱 `fa1cfc5`의 `src/features/orderDetail/components/rail/timeline/OrderDetailProcessHistoryList.tsx:52`가 오류 코드와 문자열 `"NOT_FOUND_ENTITY"`를 비교한다. 웹 `30177f080`의 `lab/src/components/MillingCenter/common/mcApiError.config.ts:16`에서 이 상수의 값은 `"1014"`다. 앱 `docs/migration/order-detail.md:255`에도 다른 기공소 공정 이력 응답이 400·1014로 기록되어 있다. INTERNAL 기공소 타임라인의 공정 이력 컴포넌트에 HTTP 400, `response.data.code = "1014"`를 넣어 웹은 숨김, 앱은 ‘공정 이력을 불러오지 못했어요.’가 나오는 것을 재현했다. 앱 쪽에서 1014와 빈 배열은 숨기고 그 외 오류는 실패 문구를 유지하도록 보완할 대상이다. 상세 조회 자체가 거절되는 403·1018과 구분한다. 실제 계정에서 접근 가능한 다른 기공소 주문까지 확인한 것은 아니다.
- **앱 문서 참고**. LOD-019의 기공소앱 다음 단계 숨김은 의도대로다. 치과앱에는 다음 주문 작성 화면이 있어 버튼을 제공한다. LOD-020의 ‘기공소 웹 상세에서도 밀링 의뢰 진입 경로 없음’은 부정확하다. 웹은 자체 및 허용된 협력 기공소의 본인 기공소 주문에서 페이지 제목 우측에 밀링 의뢰를 제공한다. 기공소앱의 의뢰 제외 정책은 유지하고 문구만 구분하면 된다.
- **웹 점검**. 덴처는 치과앱 origin/main `a29d84bc`와 release/v2.2.7 `342cae6d`의 관련 코드 동일. 웹과 치과앱의 실제 표시 계산·클릭 함수에 모의 주문을 넣어 출고·완료, 다음 주문 기생성, 마지막 단계, 권한, 복수 제품 등 11건을 대조했다. 표시·단계명과 생성 성공 시 새 주문 ID로 각각 옵션 화면·OrderScreen 이동이 일치했다. API 응답과 이동은 대체했으며 실기기·실주문 검증은 하지 않았다.
- 웹 타임라인 공정 구분 8종과 앱 문구 일치. 웹 기존 DLOS 표·가로 스크롤과 앱 카드 유지. 타 기공소 안내 및 제한은 양쪽 적용. 웹 공정 이력·금액 표시 테스트 10건, 기공소앱 노출 조건 36건 통과. 웹·앱 제품 코드 변경 없음.

## 2026-12-11 · 타 기공소 주문 안내 확인

- 웹 `30177f080`에서 현재 기공소와 주문 기공소 ID가 다른 조회 가능 주문은 상단 카드 바로 아래에 기존 안내 문구가 표시된다. 개편 전 `63be5b99e`의 DLDS 주황색 경고 아이콘·강조 배경을 흰색 DLOS 카드로 변경한 것은 구현 시 선택한 표현이다.
- 격리 Chromium에서 실제 LabOrderDetail·OrderHeader·DLOS 레일과 모의 주문으로 내 기공소 → 타 기공소 → 내 기공소 전환을 확인했다. 버튼 표시 조건을 허용한 상태에서도 타 기공소일 때만 안내가 뜨고 리메이크·다음 단계와 추가금·메모가 숨겨졌다. 링크톡 입력 제한은 코드로 확인했다. 실계정으로 권한을 검증하거나 제품 코드를 변경하지 않았다.

## 2026-12-11 · 틀니 버튼 유지 확정 및 밀링 공정 이력 확인

- 사용자가 디자이너와 공유한 후 웹 ‘다음 단계로 진행’을 기존 조건대로 다른 주문 버튼과 함께 표시하기로 했다. 출고 완료·완료 상태에서 다음 단계 주문을 만들 수 있는 다단계 틀니에만 표시한다. 이 항목의 정책 확인은 끝났다.
- 기공소앱은 기존 웹뷰에서도 이 타이틀 버튼을 숨겼다. DL-17718 `fa1cfc5`도 제작 단계와 노트만 보여주고 다음 단계 주문 버튼은 숨긴다(LOD-019). 기공소앱 링크톡의 틀니 다음 단계 메시지는 모바일 이용 제한 안내를 연다. 치과앱 `a29d84bc`는 자체 버튼과 다음 주문 생성 기능을 제공한다. 앱은 코드 확인 기준이다.
- 웹 타임라인의 공정 이력(DL-17153)은 자체 기공소(INTERNAL)에서 이력이 있는 주문의 일반 타임라인 위에 표시한다. [타임라인 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=619-34084)와 페이지 설명·댓글에서 공정 이력 표 별도 시안을 찾지 못했다. 개편 전과 동일한 DLOS 표와 ‘구분’ 배지를 사용한다. 상태는 개별 공정의 주문·접수·시작·완료·출고·취소·폐기·재시도 이력이다.
- 실제 OrderTimelineList와 OrderProcessHistorySection, DLOS 레일·표를 격리 Chromium에서 모의 이력으로 검증했다. 1800px 고정과 1024px 겹침에서 400px 패널의 표 영역은 약 325px다. 일시·공정·구분이 보이고 830px 표를 가로 스크롤하면 제조 주문·LOT, 처리자, 사유를 볼 수 있다. 일반 타임라인은 테스트에서 대체했고 실계정 데이터는 사용하지 않았다. 기공소앱은 같은 이력을 카드로 표시한다.

## 2026-12-11 · 개편 전 틀니 ‘다음 단계 주문’ 버튼 확인

- 웹 기준은 DL-17717 첫 커밋 직전 `63be5b99e`. 주문 상세 타이틀 카드 우측의 `{다음 단계명} 단계로 진행` 버튼이다. DENTURE 주문에 환자 케이스 ID가 있고, 워크플로우 조회 완료 후 현재 주문 ID와 일치하는 단계 및 그보다 높은 priority의 다음 단계·표시명을 찾을 수 있어야 한다. 현재 주문은 SHIPPING 또는 COMPLETED이고 다음 단계의 orderId가 아직 없어야 한다. 클릭 시 다음 주문을 생성해 옵션 화면으로 이동한다.
- 기존 상세 **타이틀 버튼** 기준으로 기공소·치과 웹은 720px 이상에서 노출한다. 다른 기공소의 주문은 기공소에서 제외하고 치과는 주문 작업 권한을 적용한다. 720px 미만 일반 웹은 양쪽 모두 타이틀 버튼을 숨긴다. 당시 웹뷰의 모바일 버튼 묶음은 OFFICE 앱만 제공한다. 치과 앱(당시 main `1a5e6b463`)은 생성 후 네이티브 OrderScreen으로 이동한다. 기공소 앱(당시 main `b1ece9e99`) 상세 타이틀에는 노출되지 않는다. 과거 실제 기기 재현이 아닌 고정 리비전의 코드 확인이다.
- [완료 시안의 상단 카드](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-100947) 그림에는 리메이크·상태 변경·더보기가 함께 보인다. 반면 [디자이너 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=717-15779#2039629160)은 출고 완료·완료에서 리메이크만 남기라고 한다. 댓글에 틀니 다음 단계 버튼의 별도 언급은 없다. 개편 웹은 일반 주문에 댓글을 반영하고 틀니에는 기존 진입점을 유지했다. 치과나 앱 동작을 바꾸라는 요구는 없다.

## 2026-12-11 · E2E·Amplitude 후속 카드 (DL-17876·17877·17871) — 앱 완료, 웹 에이전트용 인계

카드: [DL-17876](https://innovaid.atlassian.net/browse/DL-17876) 주문상세 앱·웹 Amplitude 수정/추가(종선님 생성, 본문 없음) · [DL-17877](https://innovaid.atlassian.net/browse/DL-17877) 주문상세 앱·웹 E2E를 바뀐 UI에 맞게 수정, 원래 없던 건 제외(종선님 생성) · [DL-17871](https://innovaid.atlassian.net/browse/DL-17871) Amplitude 이벤트 추가/수정(기획 Yoonie, 상위 DL-17290 치과 피드백 전달).

**사용자 기준(12/11).** ① E2E: 주문 상세 전용 테스트가 원래 없으면 넘어가고, 있었거나 주문 상세를 거치는 기존 테스트는 바뀐 화면에 맞춰 수정. ② Amplitude: 기획이 넣으라고 준 것만 넣음(DL-17871). DL-17876은 본문이 비어 추가 요청 없음. ③ Jira 상태는 건드리지 않음. 앱 상황은 세 카드에 댓글로 남김(태그 없이 간단히, 댓글 45587·45588·45589). **상태 이동은 웹 작업까지 끝낸 뒤 웹 에이전트가 한다.**

**기공소앱 반영(`feat/DL-17718` `95e6978` 커밋·푸시).**
- E2E: `e2e/isvOrder.test.ts` 마지막 단계가 없어진 `order-detail-webview`를 기다리던 것 → `order-detail-scroll` 표시 확인. `e2e/linktalk.test.ts` 채팅 → 주문 상세가 `webview-error-page` 미표시만 보던 것(항상 통과) → `order-detail-scroll` 표시 확인. Detox 미실행.
- `relatedorder_toggle_click`: `OrderDetailFeedbackSection`의 연관 주문 피드백 헤더 토글 시 `{ orderId: string, actionType: "open" | "close" }`(펼칠 때 open, 접을 때 close). 피드백 데이터가 아직 비어 있어(BE API 대기) 화면에선 API 연결 후 보임.
- 대기: `isNewRelatedOrder`(orderdetail_view, N 뱃지 yes/no)는 피드백 API 연결 때. `pushType` 1st Feedback·Order Feedback은 앱 `push_click`이 딥링크 경로로 종류를 정하므로(`useNavigationConfig.ts`) 피드백 푸시 링크 형식 확정 후.
- 검증: tsc 기존 6(신규 0) · eslint 0 · Jest 180.
- 범위 밖으로 둔 것: 웹뷰 시절 웹이 대신 보내던 추가금 3·승인 배너·상태/출고일 변경 7 이벤트는 네이티브 앱에서 빠짐(요청 범위 아님, Q20과 같은 후속 후보).

**웹 에이전트가 볼 것(DL-17717 `feat/DL-17717`, 읽기 전용으로만 확인함).**
- `relatedorder_toggle_click`은 웹에도 아직 없음. 같은 이름·속성(orderId 문자열, actionType open/close)으로 맞추면 앱과 일치.
- `isNewRelatedOrder`·피드백 API는 웹도 같은 BE 대기.
- 웹 E2E(Playwright) 주문 상세 영향 여부는 이 세션에서 보지 않음. 같은 기준(기존 것만 바뀐 UI에 맞게)으로 웹에서 확인.
- 노션 Taxonomy: 이벤트 `relatedorder_toggle_click`(진행률 미작업, WEB·APP, Lab), 속성 `isNewRelatedOrder`·`actionType`·`pushType`. 진행률 갱신은 하지 않았다.

## 2026-12-11 · 웹 튜토리얼 위치 추적과 긴 묶음

- [기공소 웹 커밋 b62f3ce4c](https://github.com/Innvoaid/dentlink-client/commit/b62f3ce4c0e69c882093b0a7b85a3b6496dacef4) 푸시 완료. `feat/DL-17717` 로컬·원격 일치, 제품 작업 트리 깨끗함.
- 공용 DLOS Tutorial은 열려 있는 동안 현재 단계의 실제 경계를 추적한다. 카드가 교체되면 새 요소를 기준으로 삼고, 일부가 사라지면 남은 요소를 강조한다. 전부 사라지면 다음 유효 단계로 가고 이후 단계가 없으면 dismiss로 종료한다. 본문 클릭은 차단한다.
- 고정 헤더 아래 카드가 모두 들어가면 위아래 강조 여백을 줄여 한 번에 표시한다. 긴 묶음은 휠·터치·키보드로 읽고 좁은 화면에서 말풍선 공간을 확보한다. `?tutorial=preview`로 확인 가능하다.
- 전용 재현 화면에서 앞 영역 104px 증가 및 카드 교체 시 오차 0px, 그룹 일부·전체 제거와 복귀 확인. 원래 실측치 1905×873, 헤더 60px, 카드 431·360px, 간격 20px 재현 시 y=61~872에 두 카드가 들어왔다. 390×740에서 휠, 이전·다음, Esc 잠금 해제를 확인하고 긴 묶음의 Home·End도 검증했다. 현재 사용자 Chrome에서는 높이 1164px 상태의 1단계 여백을 확인했다. DLOS 489건·빌드·타입 검사와 푸시 훅 통과, 전체 린트 기존 경고만 있음.

## 2026-12-11 · 웹 코치마크 4단계와 피드백 안내 미리보기

- `feat/DL-17717` [코치마크·팝업](https://github.com/Innvoaid/dentlink-client/commit/c7fa1a6a66525125d91cfd4a216b9486db5a5a02), [승인 배경색](https://github.com/Innvoaid/dentlink-client/commit/f24e8bb97b6b5876f7338b3190cab1ff1996485c) 푸시 완료. 원격과 로컬 HEAD가 일치하고 제품 작업 트리는 깨끗하다.
- [시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1377-25492)대로 `?tutorial=preview`에서 제품 요약과 주문 의사 정보 → 배송·제작 정보 → 추가 정보를 제외한 레일 메뉴 → 추가 정보로 진행한다. 이전·다음·완료와 진행 표시, 툴팁 방향 및 그룹 강조를 DLOS Tutorial로 처리한다. 디지털 주문은 기존 제작 일정 안내를 사용한다. 사진·설명 페이지 지원은 공용 컴포넌트에 유지했다.
- `?tutorial=feedback`은 [피드백 안내 팝업](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1372-27376)의 독립 미리보기다. [12월 11일 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1372-27559#2043303883)의 피드백이 있을 때만 보인다는 문구를 반영했다. 자동 노출 대상·시점·횟수 및 두 안내의 연결 순서는 디자이너와 사용자 확인 대기다.
- [피드백 예시 이미지 CDN 적용](https://github.com/Innvoaid/dentlink-client/commit/5a945c2e6f84bb982621ced4b4e4fc3a98c899d9) 푸시 완료. `FeedbackTutorialPopup.tsx`에서 공용 CDN 함수로 `/assets/images/onboarding/lab-order-detail-feedback.png`를 읽는다. 사용자가 개발 이미지 표시를 확인했고 로컬 `tutorial-feedback.png` 삭제를 함께 반영했다. 임시 강제 노출은 제거해 기존 쿼리 조건을 복원했다. 화살표·닫기 SVG는 유지한다. 12/11 사용자가 개발·운영 CDN 양쪽 모두 이미지 업로드를 완료했다고 확인했다.
- DLOS 차이. 승인 배너와 승인 타임라인의 #E8FFF2는 웹 주문 상세 전용 색상으로 분리했다. 배송·피드백 배지는 DLOS #EEFEF3을 쓴다. 공용 팔레트 변경이나 신규 DLDS 의존성은 없다.
- DLOS 485건, 아이콘 2건, 주문 상세 33건, DLOS 빌드, 타입 검사와 푸시 훅 통과. 변경 파일 린트 오류 0건, 주문 상세 페이지 기존 경고 2건. 독립 Chrome에서 실제 Tutorial·RailLayout·팝업과 모의 카드로 1920·1440·1024·680·390px 너비, 한·영, 디지털 주문, 이전·완료·Esc·확인 및 팝업 480×442와 그림 432×200을 검증했다. 실주문 연동 QA는 별도다.
- 피드백 조회·읽음 저장 API, 다단계 틀니의 다음 단계 버튼 예외에 관한 새 결정은 없다.

## 2026-12-11 · 기공소 웹 Figma 재점검

- 웹 `feat/DL-17717` 기준 `6d9b9f266`. [주문 상세](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360) 13개 섹션, 원댓글 59개와 답글 32개를 확인했다. 12월 10일 16:31 이후 원댓글 1개 추가, 새 답글 0개. 코드와 시안은 읽기 전용으로 대조했다.
- [코치마크](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1377-25492)에 제작 정보(제품 요약과 주문 의사 정보 함께) → 배송 정보 → 레일의 파일·추가금·메모·타임라인 → 추가 정보 4단계 시안이 있다. [툴팁 명세](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1435-28750)는 진행 점, 이전·다음, 첫 단계 이전 숨김, 마지막 완료, 건너뛰기 없음. 현재 쿼리 초안은 제품 요약과 배송·제작 정보 2단계이고 설명 내 페이지 이동만 가능하다.
- [신규 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1372-27559#2043303883)은 10:13 KST Yoonie가 Mimi에게 남긴 [피드백 안내 팝업](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1372-27376) 본문 문구 제안이다. 피드백이 있는 경우에만 주문 상세에서 보인다는 취지다. 기존 본문 카드의 빈 데이터 숨김은 반영돼 있다. 별도 팝업과 코치마크 연결 여부, 노출 시점·빈도 및 디지털 주문 안내는 디자이너 확인 후 결정한다.
- 기존 차이로 승인 배너와 승인 타임라인은 시안 #E8FFF2, 웹 공용 Green 100은 #EEFEF3이다. 배송 판정·피드백 Good 시안도 #EEFEF3이다. 다단계 틀니 다음 단계 진입 예외와 피드백 서버 연동은 이전 기록을 참고한다. 나머지 섹션에서 이번 확인 범위의 추가 변경 요청은 찾지 못했다.

## 2026-12-10 · 웹 카드 튜토리얼 공용화

- `feat/DL-17717` [6d9b9f266](https://github.com/Innvoaid/dentlink-client/commit/6d9b9f2669c2b6d64fc7ced611cecd2721fe27fa). DLOS `Tutorial`이 대상 강조, 배경 조작 차단, 반응형 말풍선과 사진·설명 넘기기를 담당한다. 각 화면은 대상 선택자, 단계와 설명, 번역 문구, 열림 상태와 종료 처리를 전달한다. 사용 예시는 제품 저장소의 `shared/dlos/README.md`에 있다.
- 주문 상세는 계속 `?tutorial=preview`로 실행한다. 제품 요약 다음에 실물 주문은 배송 정보, 디지털 주문은 제작 정보를 안내한다.
- DLOS 빌드 및 타입 검사, 관련 단위 테스트 5건, 주문 상세 Jest 33건 통과. 독립 Chrome 테스트 화면에서 실제 주문 상세 튜토리얼의 두 주문 유형과 별도 화면용 카드, 이미지, 반응형 재배치, 배경 클릭·포커스·스크롤 차단, 완료·Esc를 확인했다. 3005번 서버는 종료 상태다.
- 재개 조건은 피드백 API 계약 수신 또는 디자이너의 튜토리얼 세부 디자인·노출 방식 확정이다.

## 2026-12-10 · 기공소 웹 반영 전 Figma 점검

**시안 점검 당시 대기 지점.** 현재 확정된 범위에서 FE가 단독으로 진행할 추가 구현이나 재검토는 없다. `feat/DL-17717`의 로컬·원격은 `c9c4ffce9`로 일치하며 작업 트리는 깨끗하다. 사용자가 피드백 API 계약 또는 디자이너가 확인한 튜토리얼 세부사항·노출 방식을 전달하면 해당 항목부터 재개한다. 로컬 정리 시점에 3005번 개발 서버와 모의 주문 서버는 이미 종료돼 있었다. Chrome의 작업용 로컬 탭과 전용 터미널은 없었다. 채팅 내장 브라우저에는 연결 오류 탭 하나가 남았고, 오류 페이지에 대한 브라우저 제어 제한으로 닫지 못했다.

- [주문 상세 페이지](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360)의 13개 섹션, 댓글 58개와 답글 32개를 검토했다. 기본·상태 배너·리메이크·피드백·파일 레일·환자 정보의 대표 화면을 비교했다. 최신 댓글은 16:31 KST 피드백 N 해제 요청이며 기존 구현에 반영돼 있다.
- [리메이크 화면](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=864-46133)에서 피드백이 이력보다 먼저 나온다. 회차 안은 승인 배너 → 리메이크 정보 → 해당 회차 CAD → 주문 정보 → 파일 목록이다. 승인 조건 문구 자체로 메모를 열며, 첨부 배너는 선택한 회차의 파일 레일을 연다. 일반 주문 및 원주문의 독립 CAD 카드는 주문 의사 정보 다음이다.
- CAD 제목 옆에 DLOS Badge로 ‘기공소 전용’을 표시했다. 반경만 시안에 맞게 지역적으로 확장했다. 승인 배너에 호버 색을 적용하고, 타임라인 시각을 기존 주문 상세와 시안의 12시간제 AM/PM으로 맞췄다. 날짜 구분선은 소속 기공소 국가 형식을 사용한다. 새 DLDS 의존성은 없다.
- **디자인과 설명 차이**. CAD 설명에는 업로드 후 파일 개수가 있으나 [접힘](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=712-15307)과 [펼침](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=712-15351) 시안에는 개수가 없다. 사용자 기준에 따라 시안의 제목·배지·화살표를 적용했다.
- 제품 [c9c4ffce9](https://github.com/Innvoaid/dentlink-client/commit/c9c4ffce93af3fb1e2005772f074c4fb22b63925)를 `feat/DL-17717`에 푸시하고 원격 SHA 일치를 확인했다. Clinic·Lab·Admin 타입 검사, 관련 Jest 9개 스위트 38건, 푸시 훅 통과. 변경 파일 린트 오류 0개. 주문 상세 진입 파일의 기존 경고 2개가 있다.
- 모의 주문을 같은 로컬 개발 서버에 연결한 별도 브라우저로 일반·리메이크의 카드 순서, CAD 배지·개폐·파일명, 원본 업로드 모달의 열기·닫기, 본문·회차 승인 배너 호버, 승인 메모 토글, 1회차 파일 레일에서 첨부 표시, 타임라인 시각을 확인했다. 실제 파일 전송·승인 저장은 통합 QA에서 확인한다.
- 배송 주문에서 일정 펼침과 달력 열기·Esc 닫기가 동작했다. 1920px·1440px 모두 환자 정보 패널을 열고 닫아도 제품 요약 폭, 배송 카드와 레일의 위치·폭이 같았다.
- 검토 당시 `localhost:3005`에서 확인했다. 튜토리얼 실행 쿼리는 `?tutorial=preview`다. 재개는 튜토리얼 디자인·노출 방식 또는 피드백 API 확정 시다. 기존 DLOS Green/100 공용 토큰 차이와 다단계 틀니 다음 단계 진입 예외는 기존 기록을 참고한다. 앱은 별도 담당이다.

## 2026-12-10 · 주문 상세 튜토리얼 초안 푸시 완료

실제 웹 주문 상세에 `?tutorial=preview`로 진입하면 제품 요약 → 배송 정보(디지털 주문은 제작 정보)를 안내한다. 제품 요약 말풍선에는 기본 설명과 크라운 예시 이미지·텍스트가 있다. 좌우 버튼이나 스와이프로 같은 카드의 설명을 넘기고, 어느 장에서든 ‘다음 카드’로 이동한다. 한 장짜리 안내에는 설명 넘김이 없으며 말풍선을 눌러 진행한다. 닫기·Esc로 종료한다. 강조한 카드와 배경은 안내 중 클릭·키보드 조작이 차단된다. 기존 카드 위치를 측정하고 뷰포트 여유에 따라 좌우·상하로 말풍선을 옮긴다. 동작 줄이기 설정에서는 애니메이션을 끈다.

`feat/DL-17717`에 튜토리얼 초안을 푸시했다. 로컬과 원격 HEAD는 [f51a77462](https://github.com/Innvoaid/dentlink-client/commit/f51a77462a1c3e2555b2f7cb71c71cee79731e1c)로 일치하고 미커밋 변경은 없다. 커밋·푸시 훅을 통과했다. 390·810·1000·1440·1800px 모의 주문 브라우저 검증, 배경 차단·다음·완료·Esc·스크롤 복구, Lab 타입 검사·주문 상세 테스트 33건 통과. 사용자가 열어 둔 localhost:3005 주문에서도 제품 요약 1/2 표시를 확인했다.

설명 넘김 추가 후 390px·1440px 모의 주문에서 화살표·양방향 터치 스와이프·사진 로딩·강조 위치·추가 설명 건너뛰기·한 장짜리 안내·키보드 종료를 확인했다. Lab 타입 검사와 변경 파일 린트를 통과했다.

사용자는 이 초안을 확인했다. **재개 시점**은 디자이너 확인 후 사용자가 이미지·문구 등 세부사항과 노출 방식을 알려줄 때다. 현재 실행 조건은 `?tutorial=preview`다. 최초 1회 노출이나 로컬스토리지 저장은 미정이다.

## 2026-12-10 · 웹 푸시 완료와 튜토리얼 재개 지점

- 웹 워크트리 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`의 `feat/DL-17717`에 두 커밋을 푸시했다. 주문 상세의 담당자·제작 일정·리메이크·타임라인·파일 표시를 [7da30f26d](https://github.com/Innvoaid/dentlink-client/commit/7da30f26d22c578a955d6843163b2dcb4727f946)에, 현재·연관 피드백 카드 분리와 읽음 표시를 [fd403bd53](https://github.com/Innvoaid/dentlink-client/commit/fd403bd5381e7b8a0e24cd9f512f86b5e8f8a532)에 저장했다. 로컬·원격 HEAD 일치, 미커밋 변경 없음. PR은 생성하지 않았다.
- Lab 타입 검사와 관련 Jest 8개 스위트 36건 통과. 커밋·푸시 훅 통과, 전체 린트에 경고가 남았다. 피드백 화면은 이전에 목데이터 7종으로 검증했다. 서버 조회·직원별 읽음 저장·알림은 API 계약 대기다.
- **다음 시작점**은 같은 웹 브랜치에서 사용자와 튜토리얼로 시험할 동작과 기대 결과를 정하는 것이다. 튜토리얼 개발은 아직 시작하지 않았다. 기존 [Figma 4단계](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1377-25492)는 참고 자료다. 기공소앱은 별도 담당이다.

## 2026-12-10 · 웹 피드백 카드 구현·목데이터 검증 완료

- 제품 `feat/DL-17717`, 원격 `0ff5b438e` 위 로컬 미커밋. 현재 주문과 연관 주문 피드백은 본문에 20px 간격의 독립 카드다. 현재 주문은 펼침, 연관은 검토 중에만 기본 펼침이다. 각 헤더에는 Good·Bad 수, 미확인 N, 화살표가 있다. 열었던 카드를 접으면 그 카드에서 본 리비전만 읽음 처리하고, 수정 일시는 남긴다. [완료 주문 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-100934)
- 420px 아이템에서 긴 키워드가 평가 배지를 밀어 Good이 잘리던 문제를 수정했다. 실제 렌더링에서 배지 내용 폭과 표시 폭은 각각 32px, 가로 넘침은 0px였다. 날짜는 다음 줄에 표시됐다. 긴 글은 기존 합의대로 두 줄 후 더보기로 펼친다. [좁은 폭 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1139-30268)
- 내장 브라우저에서 API 쓰기 없이 모의 주문 7종(완료의 양쪽·현재만·연관만·없음, 검토 중, 제작 중, 취소 리메이크)을 확인했다. 카드 개폐·읽음의 독립성, 원주문 링크, 5번째 사진에서 6번째 이동·확대·배율 초기화, 코멘트 펼침을 검증했다. Lab 타입·변경 TSX 린트·diff 검사, 관련 Jest 8개 스위트 36건 통과. 실제 주문 페이지에는 목데이터를 넣지 않았다.
- 피드백 디자인 선행 작업 완료. 서버 조회·직원별 읽음 저장·알림 설정은 실제 계약을 받으면 연결한다. Green 100 공용 토큰과 다단계 틀니 다음 단계 버튼의 기존 정책 확인 건은 별도다.
- **다음 공동 작업**은 사용자가 방향을 정해 함께 할 튜토리얼 테스트 개발이다. 이번 피드백 작업에서는 제외했고, 다음 단계는 Figma 튜토리얼 4단계를 그대로 구현하는 것으로 단정하지 않는다. 어떤 사용자 동작과 결과를 시험할지 먼저 맞춘다.

## 2026-12-10 · 웹 피드백 시안 재검토와 튜토리얼 제외

- 웹 Figma 주문 상세의 최신 댓글은 16:31 KST의 피드백 N 해제 요청이다. 직전 기록과 같다. 캔버스에는 별도 [튜토리얼 4단계](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1377-25492)가 추가돼 있다. 사용자 지시로 이번 웹 구현·검증 범위에서 제외한다. 이후 별도 착수 지시를 기다린다.
- [완료 주문 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-100934)의 ‘주문 피드백’과 ‘연관 주문 피드백’은 같은 열에 20px 간격으로 놓인 독립 카드다. 현재 주문은 펼침, 연관은 접힘 예시다. [현재 주문 접힘 변형](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1361-30821)도 있다. 실제 현재 주문 헤더에는 제목·N·Good/Bad 집계·화살표가 있다. 웹 기존 구현은 현재 주문을 항상 펼치고 제목 옆에 총 건수를 표시하며 연관을 그 안에 넣는다. 다음 웹 수정은 두 카드 개폐·N·집계·배치 및 기존 중첩 전제 테스트를 함께 맞춘다.
- [업데이트 설명](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-33923)의 ‘카드 왼쪽’ 안내와 개별 카드 그림이 다르다. [실제 아이템](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=704-15056)은 주문번호 왼쪽, NEW 오른쪽이다. 새 글·수정 글의 개별 NEW와 날짜 옆 수정 이력을 구분한다. 현재 코드가 오른쪽에 두므로 배지 위치 교체는 필요 없다.
- 주문 상세의 정상 경로는 주문 ID만 전달하고 피드백은 선택적 프로퍼티다. 로컬 전용 목데이터로 완료의 현재+연관/한쪽만, 검토 중·제작 중 기본 상태, 취소 리메이크, 빈 목록, 긴 글·420px 폭, 사진 6장·뷰어를 대조할 수 있다. 실제 주문에 가짜 의견을 넣지 않는다. 기존 피드백 Jest 7건을 재실행해 통과했다. 이는 최신 카드 배치의 시각 검증과 별개다.
- 앱 담당의 12월 10일 기록과 웹 시안을 대조했다. 확정 DLOS Green/100은 `#E8FFF2`. 웹 공용 토큰은 `#EEFEF3`이며 승인 배너·타임라인·DLOS Badge가 사용한다. 웹 Figma에서도 승인 배너는 `#E8FFF2`, 배송 ‘정상’과 피드백 Good 배지는 `#EEFEF3`이다. 공용 토큰의 다른 화면 영향과 배지 시안 동기화를 분리해 검토한다. 앱의 Q27 기록 중 ‘웹에 PVS 없음’은 직전 웹 변경으로 지난 기준이다. 웹은 현재 추가정보에 PVS를 표시한다. 앱 전용 피드백 앵커, 버튼 숨김 규칙은 웹 요구로 이관하지 않는다.
- 앱 코드는 별도 담당이다. 이번 재검토에서 제품 파일은 변경하지 않았다. 기존 `feat/DL-17717` 미커밋 작업은 그대로다. 웹 다음 순서는 독립 피드백 카드와 격리된 목데이터로 시각 검증, 이후 서버 조회·직원별 읽음 및 알림 계약 연동이다. 기존 다단계 틀니 다음 단계 버튼 예외는 별도 정책 확인 대상으로 유지한다.

## 2026-12-10 · DL-17717 웹 댓글 반영, 로컬 미커밋

- 웹 주문 상세 페이지의 12월 8일 저장 지점 이후 새 댓글 11건과 책임자 답글을 실제 컴포넌트·현재 구현에 대조했다. 마지막 댓글은 12월 10일 16:31 KST. Jira DL-17717의 추가 요구 변경은 없었다.
- 출고 완료·완료 주문은 상태 변경과 더보기를 숨기고 리메이크 버튼에 시안 아이콘을 적용했다. 다단계 틀니의 다음 단계 주문을 생성하는 기존 버튼은 유지했다. 이 진입점까지 숨길지 확인이 필요하다. [상단 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=717-15779#2039629160)
- 웹에서 책임자·담당자 아바타는 각각 역할 변경 메뉴를 연다. 선택 후 기존 저장 확인을 거치며 리메이크는 해당 회차에만 적용한다. 책임자 해제는 명시적인 null로 보낸다. 잠금·다른 기공소·공유 주문의 편집 제한을 보존했다. [책임자 답글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=717-15779#2041751314)
- 디지털 주문은 제작 정보와 제작 일정으로 표시한다. 달력 범례에는 색·항목명만 남기고 카드에 날짜를 표시한다. 보류·취소 사유 본문에 Mono 700을 적용했다. [제작 정보](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=958-29558#2039951288) · [달력](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=971-29439#2039679943)
- 추가정보 레일에는 플랫폼과 PVS를 표시한다. 리메이크에는 원주문의 디자인 승인 조건·메모를 추가하고, 본문의 의사 정보는 현재 회차 기준으로 표시한다. [비교 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1319-29540)
- 타임라인 카드 배경·글자색과 첨부 행을 수정했다. 공용 아이콘에 시안의 12px 정보 아이콘을 추가했다. 연관 피드백 제목은 DLOS N 배지, 개별 미확인 의견은 NEW로 표시한다. 열고 접으면 즉시 읽음 처리한다. 현재는 화면 내 상태다. [타임라인](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=891-59662#2041612043) · [피드백](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-33922#2041842493)
- Lab TypeScript 통과. 관련 Jest 8개 스위트 35건 통과. 모의 주문으로 내장 브라우저에서 제작 일정·달력, 두 역할의 후보 선택, 현재/원주문 승인 조건과 메모 펼침, 타임라인 PDF 행, 피드백을 접을 때 N 해제를 확인했다. 실주문 쓰기와 서버 읽음 저장은 검증 범위 밖이다.
- 재개는 같은 웹 워크트리 `dentlink-client-dl-17717/dentlink-client`의 `feat/DL-17717`에서 한다. 제품 원격은 `0ff5b438e`. 우선 틀니 예외를 확인하고, 기공소 피드백 조회·읽음 API나 ‘치과 피드백’ 설정 키가 확정되면 해당 부분을 연결한다. 12월 10일 DEV Swagger에는 기공소 피드백 경로가 없고 알림 설정에는 기존 FEEDBACK만 있다.

## 2026-12-10 · DL-17718 당시 상태 (최신은 문서 상단 참고)

- 앱 `feat/DL-17718` 최신 `fa1cfc5` 커밋·푸시 완료(로컬=원격, 미커밋 없음). PR 미생성. 현재 FE 완료(사용자 확인). Jira DL-17718 본문 갱신, 상태 진행 중.
- d0a4a64: 연관 주문 피드백을 시안 설명 412:48442대로 검토 중(NEW)·취소(CANCELED) 주문만 펼친 채 시작, 완료 등은 닫힘(`isOrderDetailRelatedFeedbackInitiallyOpen` + Jest). 사용자 결정 "디스크립션이 있으면 그게 맞다"(웹은 검토 중만 펼침). Jest 440·tsc 기존 6·eslint 0. 피드백 데이터가 비어 있어 기기 확인은 생략(단위 테스트로 확인).
- 12/11 피그마 재확인: 구조·문구는 12/10 18:44 점검본과 동일(변경 없음). 새 댓글 2건(디자이너 간 논의, 미확정): ① 412:48442 Yoonie→Mimi "In review, canceled 맞나요?"(d0a4a64로 반영한 연관 피드백 펼침 조건 — 답에 따라 수정 가능) ② 406:41168 배송 달력 날짜 아래 점 대신 날짜 뒤 원형 음영 제안. 확정되면 반영.
- 12/11 2fe28de: 하단 바 안전 영역 보완. 시안 여백 20은 시스템 하단 영역 0 기준(268:38881)이라 앱의 다른 하단 고정 버튼 바(밀링 생산 상세·재작업·출고)와 같게 iOS max(하단 영역, 20)·Android 하단 영역 + 20(전에는 iOS 20 고정이라 홈 바에 걸림, 사용자 제보). iOS·Android 로컬 DEV 확인, tsc 기존 6·eslint 0.
- 12/11 7597d75: 앵커 탭 "추가 정보" 이동 보완(사용자 제보). 마지막 섹션이라 내용이 짧으면 탭 바로 아래까지 못 올라가고, 맨 아래에서 접으면 화면이 튀고, 끝까지 내리면 탭이 먼저 바뀌던 문제. 추가 정보 영역에 화면 높이만큼 최소 높이(흰 배경)를 잡아 접혀도 다른 섹션처럼 이동(설명 406:35900, 구현 방식이라 디자이너 확인 불필요로 사용자 합의). iOS·Android 로컬 DEV 확인, tsc 기존 6·eslint 0·Jest 176.
- 7d4f943(12/10 반영 전 시안 최종 점검): 시트 하단 여백 max(30, 안전 영역+12)(268:38881), 담당자 목록 맨 위 현재 담당자(406:35871), 파일 행 406:38403(이름 1줄·메타 한 줄씩·썸네일 테두리), 피드백 코멘트 2줄+줄 끝 "… 더보기"/"접기"(시안·웹 2줄), 추가금 등록 버튼 보라 테두리·글자 40px. iOS·Android 로컬 DEV 확인, Jest 439(App.test 기존 실패)·tsc 기존 6·eslint 0. 나머지 프레임(배송·제품·의사·추가 정보·상태 변경·타임라인·메모·탑 버튼)은 일치 또는 기존 결정(Q23 비활성 버튼, Q29 타임라인 점, 시간 HH:mm 웹 기준).
- 3f03a14 포함: 12/10 시안 재확인 반영, 담당자 시트 현재 회차·안내, 주문 피드백 섹션·"피드백" 탭(데이터 비움, BE API 대기), 사진 확대 보기(기존 MediaPreviewModal, "+n"은 5번째부터), 연관 피드백 접힘 시작(시안대로, 사용자 결정·웹과 다름), DLOS 색 정리(새 소식 점 Red 600, 메모 링크 Blue 600 확정).
- 검증: tsc 기존 6, eslint 0, Jest 439 통과(App.test 기존 실패). 사진 확대(사진→그 사진, "+2"→5/6)는 iOS·Android(emulator-5554) 임시 모의로 확인 후 원복.
- 남은 것: PR(지시 대기), 피드백 API 연결(BE 후), 통합 QA(실주문 CAD·파일 선택 다운로드, 메모 등록, 상태 변경 최종 제출, 보류·승인·리메이크 주문 화면), 후속(Q9 웹 정리·Q4/Q20 Amplitude·Q28 ZIP).
- 메모만(수정 안 함): 시안 "정상"·피드백 Good 배지 배경 Color/Green100(234:28431, 374:21295·373:21152), 공용 TextInput 오류색 #FF5151, 그림자색(#121212 시안·#000 시안 없음), 웹 green 100 #EEFEF3, 메모 링크 DLOS Blue 600.
- 12/11 오후 Figma 재확인: ① 412:48442 연관 피드백 펼침 — Mimi 답글 "네네"로 In review·Canceled 확정, d0a4a64와 일치(작업 없음). ② 406:41168 배송 달력 점→원형 음영 제안 — 답 없음, 대기. ③ 신규 194:18574 APP/상단 카드(Mimi→Frankie, "나중에 반영"): 상태 줄을 웹처럼 지난 단계(✓ 이름 >) + 현재 단계로 표시. 웹 OrderHeader pastSteps 규칙(NEW←IN_PROGRESS·승인대기·출고·완료, IN_PROGRESS←출고·완료, SHIPPING←완료+배송 대상) 그대로 옮기면 됨. 반영 시점은 사용자 결정 대기.
- 12/11 7583fc9: 상단 카드 상태 줄을 주문 진행 단계로 변경(194:18574 · 459:25786, Mimi 댓글 반영). 현재 단계 앞에 지난 단계(체크 · 회색 · 꺾쇠). 규칙은 웹 OrderHeader pastSteps와 같게 configs/utils/orderDetailStatusStep. 체크 아이콘 SvgOrderStepCheck 추가. iOS(완료·제작 대기 중)·Android(완료) 로컬 DEV 확인, tsc 기존 6·eslint 0·Jest 180.
- 12/11 E2E·Amplitude 후속(DL-17877·17871): 기존 Detox 2곳 네이티브 화면 기준 수정, `relatedorder_toggle_click` 추가, `95e6978` 커밋·푸시. 상세는 파일 맨 위 절.
- 12/11 b17ce62(푸시): 추가 정보 하단 영역 정리(사용자 결정). 7597d75의 화면 높이 최소 높이(접어도 남던 흰 영역)를 없애고 하단은 공통 여백 60만 둔다. 탭 이동은 접힌 추가 정보를 펼친 뒤 이동(마지막 섹션이라 제목이 탭 바로 아래까지 못 갈 수 있음 — 사용자 감수, 요구는 "튀지 않기"). 맨 아래에서 접으면 줄어든 높이만큼 임시로 채운 채 끝 위치로 부드럽게 올리고, 도착(이벤트 없으면 1초) 후 영역을 없앰. 영역이 실제로 빠질 때까지 탭 선택 유지(Android는 직후 이전 높이로 스크롤 이벤트를 보내 끝 판단이 틀렸음). LayoutAnimation은 iOS에서 점프를 못 막아 미사용. iOS·Android 로컬 DEV 확인, tsc 기존 6·eslint 0·Jest 180.
- 12/11 fa1cfc5(최신 HEAD, 푸시): 앵커 탭 선택 규칙 하나로 통일(사용자 제보: 손 스크롤 시 의사 정보 건너뜀, "스크롤·클릭·접기가 유기적으로 맞아야"). 원인은 탭 아래 선 규칙 + 끝이면 마지막 탭 강제를 덧댄 구조. `getOrderDetailVisibleAnchor`(configs/utils/orderDetailAnchor + Jest 5)로 끝까지 한 화면 남았을 때부터 기준선을 화면 아래까지 비례 이동, 콘텐츠 높이 변화 때도 재계산(Android 보정 통합), 탭 클릭은 직접 끌기 전까지 고정, 추가 정보 직접 펼침·접힘 시 고정 해제. iOS·Android 로컬 DEV에서 손 스크롤 위·아래 순서, 의사 정보·추가 정보 탭, 맨 아래 접기 확인. tsc 기존 6·eslint 0·Jest 185. 같은 원칙을 DEVELOPMENT_STYLE "Layout, Table, And Scroll"에 지침화.
- 확인할 것: 406:41168 달력 표시 결론.
## 2026-12-10 DL-17718 담당자 안내·피드백 화면 (3f03a14에 포함)

- 담당자 변경 시트(428:49028): 담당자 시트 제목 아래 안내 "변경된 담당자는 해당 주문에만 적용됩니다."(웹 OrderAssigneeModal note). 리메이크 주문은 "{{round}}차 리메이크 담당자 변경"·회차 안내(noteRemake). 앱에 현재 회차 담당자 판단이 없어 웹 `shared/configs/utils/orderAssignees.ts` getCurrentOrderAssignees와 같은 `src/configs/utils/orderDetailAssignee.ts` 추가, 헤더 아바타·시트 선택값을 현재 회차 기준으로 바꿈. 책임자 시트는 웹처럼 안내 없음.
- 주문 피드백 화면: 데이터 형태·노출 조건은 웹 OrderFeedback 그대로(완료 또는 리메이크만 이 주문 피드백, 임시저장·삭제 숨김, 연관은 작성일 최근 5건, 검토 중 주문은 연관 펼침, 펼쳐 본 뒤 접으면 업데이트 확인). 모양은 앱 시안 373:21118대로 "주문 피드백"과 "연관 주문 피드백" 두 섹션(웹 시안 최신도 독립 카드). 코멘트 3줄+더보기/접기, 사진 5칸(넘치면 4장+"+n"), 연관 주문번호는 그 주문 상세로 이동. 앵커 탭 "피드백"은 배송 정보·리메이크 이력 다음(426:48720, 웹 순서).
- 데이터: 기공소 피드백 조회 API가 없어 화면에서 비워 둠 → 제품에는 섹션·탭이 나오지 않음(웹도 prop 미연결). 임시 목업으로 iOS·Android 확인 후 되돌림.
- 디자이너 알림 후보 추가: 피드백 Good 배지 배경(374:21295·373:21152)도 이전 변수 Color/Green100 #EEFEF3. 앱은 DLOS Green/100 #E8FFF2 적용.
- 웹과 다른 점·남은 것: 연관 피드백은 시안대로 접힘 시작(12/10 사용자 결정, 웹과 다름). 사진 확대 보기 연결 완료, API 연결은 BE 반영 후. 커밋·PR·Jira는 사용자 지시 대기.
- 검증: tsc 기존 6, eslint 0, Jest 전체 440 통과(App.test 기존 실패).

## 2026-12-10 DL-17718 시안 이탈 수정 (미커밋, 2553a0c 위)

- iOS: 시트에서 연 미리보기·공유창이 시트 뒤로 숨던 문제 → `CustomBottomSheetModal`에 `isFullWindowOverlay`(기본 true) 추가, 전체 높이 레일 시트 4개만 false. 원인은 시트에서 여는 모든 것(파일 미리보기 자체 아님). 치과앱은 파일·타임라인이 섹션이라 해당 없음.
- ZIP: 웹만 일괄 ZIP(JSZip), 앱·치과앱은 다중 다운로드만 → Q28 제외 유지.
- 디자인 감사 확정 이탈 13건 수정 + 치식도 시트 제목·닫기(시안 258:20462, 사용자 지적). 메모 첨부는 파일 시트 행 재사용(웹 OrderMemos가 OrderFileRows 사용) → 미리보기 가능하면 미리보기.
- 검증: tsc 기존 6, eslint 0, Jest 427, iOS·Android 로컬 DEV.
- 메모 ⋮ 메뉴(사용자 지적): 카드 안 펼침 → 웹 ActionMenu·화면 헤더 ⋮와 같은 위에 뜨는 메뉴(시안에 메뉴 상태 없음). 양 OS 확인.
- 판단 8건 반영(12/10 사용자 지시, 미커밋): ① 시안 색은 전부 DLOS 변수라 앱 팔레트에 DLOS 색상 체계를 새 이름으로 추가(neutralCool·dlosRed·dlosYellow·dlosGreen·dlosOrange·dlosBlue, 같은 이름의 기존 앱 red 등은 값이 달라 덮어쓰지 않음)·주문 상세의 red/yellow/green/orange/blue와 하드코딩 hex를 같은 단계 DLOS 토큰으로 교체, 만료·취소 배경은 Neutral/Cool 200. ② 상단 카드 위 여백 20. ③ 앵커 탭 "의사 정보"(i18n dentistInfoTab, 섹션 제목은 "주문 의사 정보" 유지). ④ 배송 조회 트럭은 시안 그림대로 제거(12/10 재지시). ⑤ CAD 행 좌우 16 유지. ⑥ 하단 바 아래 여백: iOS 20 고정(홈 바 기기 포함), Android는 시스템 내비 여백과 20 중 큰 값. ⑦ 아바타: 주문 응답(OrderManagerDto)에 사진 필드 없음 → 웹처럼 이름 첫 글자(없으면 기본 아이콘). ⑧ 메모 입력 포커스 링 3px Primary/200.
- 연두 100 정리(12/10 사용자 결정·디자이너 구두 확인 완료, 색 기준은 Figma DLOS): Figma DLOS Green/100 = #E8FFF2가 정본. 주문 상세 시안의 승인 배너(191:17314·191:17338)·타임라인 Approved(376:21352)는 DLOS Green/100으로 맞음. 예외는 배송 정보 섹션 타이틀 "정상" 배지 배경(234:28431 안 I234:28544;216:18897, 섹션 타이틀 컴포넌트 216:18895)만 이전 변수 Color/Green100 #EEFEF3 → 디자이너 수정 대상(Jira 코멘트는 사용자가 직접). 앱 팔레트 dlos-green 100을 #E8FFF2로 변경(웹 코드 shared/dlos green 100 #eefef3은 Figma와 다름, 웹 쪽 알림 필요). 나머지 디자이너 질문(트럭·CAD·하단 바)은 정리 완료.
- Figma 최신 확인(12/10 17시대): 새 노드 2개. ① 담당자 변경 시트 새 컴포넌트 428:49028(예전 234:27819 삭제) — 제목 아래 안내 "변경된 담당자는 해당 주문에만 적용됩니다." 추가(웹 OrderAssigneeModal managers.order.note, 리메이크는 noteRemake "{{round}}차 리메이크에만 적용…"). 앱 미반영 → FE 잔여. ② 주문상세 전체 화면 426:48720 — 앵커 탭에 "피드백"(배송 정보 다음) 포함, Q30 대기와 같은 범위. 새 댓글은 사용자의 "정상" 배지 green100 코멘트(234:28431)뿐, 배지는 아직 Color/Green100.
- 검증: tsc 기존 6, eslint 0, Jest 427(App.test 기존 실패). iOS: 상단 카드·첫 글자 아바타·탭 문구·하단 바·포커스 링 확인. Android: 메인 화면 확인. 색 교체가 보이는 보류·승인 배너·배송 타임라인은 해당 상태 주문으로 눈 확인 안 함.

## 웹·앱 공통 참조: 기공소 주문 상세 확정 결정 (2026-12-10 기준, 모든 에이전트용)

**12/11 웹 인계 기준 · `feat/DL-17717`의 `aade6bfa4`**

- 타 기공소·소속 확인 전에는 웹 메모 조회와 캐시 표시를 막는다. 앱도 타 기공소 목록 개수와 새로고침 요청을 이미 제한한다. 환자 성별·생년월일은 환자 정보 패널에 유지한다. 덴처 단계 조회 중에는 일반 치식도를 먼저 보이지 않는다. 밀링 공정 1014는 이력만 숨기며 주문 자체 조회 거절 1018과 구분한다.
- 12/14 웹·앱 피드백 연동 완료. 현재·연관 영역은 상세 진입 시 함께 조회한다. 각 영역의 첫 펼침(기본 펼침 포함)에 현재 주문 ID로 읽음을 기록한다. N이 없어도 전송하고 같은 내용 중복은 막는다. 영역 N과 항목 NEW는 각각 서버 isNew를 사용한다. 재진입할 때도 서버 응답이 기준이다. [두 영역별 기준과 첨부 처리](dentlink-lab-order-detail-development-guide.md#피드백-시안-조사와-새-api) · 웹 전용 튜토리얼은 앱 인계 제외.


기공소 주문 상세를 웹(DL-17717)이나 앱(DL-17718)에서 다시 만질 때 먼저 읽는다. 앱 결정이라도 웹 작업이 영향을 주거나 받을 수 있는 항목이다. 상세 근거는 기공소앱 repo `docs/migration/order-detail.md`(브랜치 `feat/DL-17718`)의 Q 표와 이 파일 아래 기록.

**기준**
- 디자인(Figma `Fq4EuqKyvylml1zHEancrn`, 앱 루트 `109:13089`)은 화면 모양 기준, 로직·정책·한도는 웹(`dentlink-client` `origin/feat/DL-17717`) 기준. 웹 변경은 앱 동작 기준을 바꾸므로 웹에서 주문 상세 로직을 바꾸면 앱 영향도 함께 적는다.
- 웹 컴포넌트 일부는 `isDentlinkApp`으로 앱 WebView 전용 모양을 따로 그린다(예: `OrderAssigneeBar workspace={!isDentlinkApp}`). 앱 네이티브 전환 후 이 분기는 웹 정리 PR(Q9: 앱 상용 확산 후 다음 웹 릴리즈) 대상.

**책임자·담당자 (12/10 사용자 확정, Figma 댓글 `401:33396`)**
- 앱: 상단 카드의 책임자 아바타 탭 → 책임자 변경 시트(맨 위 "책임자 없음"으로 비우기 가능), 담당자 탭 → 담당자 변경 시트. 담당자는 비울 수 없음.
- API는 웹과 같은 주문 담당자 변경 API(책임자 비우기는 `employeeId: null`, Swagger 누락이라 앱은 보충 타입).
- 웹 PC도 12월 10일 웹 시안에 따라 책임자 변경 메뉴를 연다(웹 로컬 반영).
- 책임자가 없는 주문은 책임자를 아예 노출하지 않고 변경 트리거도 없음(앱에서 새로 지정 불가, 웹 모달에서는 가능).
- 잠금 상태 DRAFT·CANCELED·DELETED에서는 변경 불가, SHARED 주문은 담당자 줄 숨김(웹과 동일).

**앱 주문 상세의 미지원 기능 = 버튼 숨김 (12/10 디자이너·사용자 확정)**
- 안내 팝업 대신 처음부터 숨김: 수정·리메이크 수정, 리메이크 요청(Q3·Q26), 틀니 다음 단계, 임시 주문 삭제, 밀링 의뢰, 출력물, ZIP 다운로드(Q28).
- 임시 주문 삭제는 기존 WebView 대비 앱에서 실제로 사라지는 기능.
- 규칙 범위는 주문 상세만. 링크톡(주문 상세에서 넘어가도 별도 기능)은 대상 아님.
- 주문 수정: 치과앱 최신 main에도 주문 수정 진입이 없고 기공소앱엔 주문 폼이 없어 숨김 유지(DL-17535 범위 재정의 필요).

**시안과 다르게 둔 것 (웹 기준 또는 사용자 결정)**
- Q21 메모 첨부 1개·500MB(웹 한도), Q22 메모 ⋮ 메뉴는 모든 메모(응답에 본인 여부 없음), Q23 비활성 버튼은 디자인 시스템 기본색, Q24 배송 일정 행은 웹 규칙(예정일 행이 완료일로 바뀜, 4행), Q25 치식도만(보철 목록 없음), Q26 보류 사유는 상태 변경 시트 안, Q27 추가 정보 항목은 웹 레일 기준(업로드 플랫폼·치과 주소·전화, PVS 제외), Q28 ZIP 제외, Q29 바로가기는 전체 높이 시트.
- 의사 선호 탭은 선호가 2개 이상일 때만(시안 설명).
- 리메이크 회차 디자인 승인 정책은 회색 주문 정보 박스 안의 한 행(웹 dt/dd 행 기준).

**대기·후속**
- Q30 주문 피드백 섹션(이 주문·연관 주문): 12/14 현재·연관 API와 직원별 읽음 연결 완료. 연관은 검토 중·취소 기본 펼침. 시안 노드 `424:25549`(현 주문 피드백 접힘/펼침), 완료 주문 화면 `412:46606`(연관 피드백은 접힘 `423:25605`).
- Amplitude(Q4·Q20) 미포함, 웹 정리 PR(Q9) 앱 확산 후.
- DEV에 CAD 파일 있는 주문이 없어 CAD 목록·파일 선택 다운로드는 통합 QA에서 확인.

**앱 로컬 확인 팁**
- 기공소 개발앱은 Metro 8082를 본다. 워크트리 기준 Metro는 `~/.local/share/dentlink-local-runtime/lab-metro-8082-<작업>.command`처럼 워크트리 경로로 따로 만든다(기존 `lab-metro-8082.command`는 원본 checkout 기준).
- Android 에뮬에 옛 빌드가 있으면 `workletsModuleProxy...` 오류가 난다. 그 워크트리의 debug APK를 `adb install -r`로 다시 설치(로그인 유지).
- 테스트 주문: 리메이크 9000009795, 일반 1000000151(frankieDevLab, DEV).

## 2026-12-08 · 웹 완료 범위와 다음 재개 순서

기공소가 자체 주문 상세를 제공하도록 웹 화면을 DLOS 기준으로 개편했다. 웹 브랜치 `feat/DL-17717`은 `0ff5b438e`까지 푸시했고 작업 트리는 깨끗하다.

| 완료 영역 | 결과 |
|---|---|
| 본문·레일·링크톡 | 화면 폭에 따라 두 열과 한 열로 배치한다. 레일 선택은 URL에, 개폐는 화면 상태에 둔다. 공간이 부족하면 열린 패널은 본문 위에 겹친다. 링크톡 높이와 날짜 구분줄을 조정했다. |
| 주문 정보·액션 | 환자 정보 패널이 본문을 밀지 않도록 했다. 제품·치식도·의사 정보와 승인·거절·보류 배너를 시안에 맞췄다. 파일은 현재 회차를 기본으로 열고, 리메이크 첨부 안내는 해당 회차 파일로 연결했다. |
| 배송·피드백 | 상단 배송 조회는 최신 출고 건, 이전 배송 카드는 개별 운송장을 연다. 조회용 배송 달력은 화살표로만 월을 이동한다. 현재 주문 피드백과 연관 피드백을 분리하고, 연관은 주문 수와 무관하게 작성 순 최신 5건을 표시한다. |

주문 상세 댓글 47개와 최근 답글을 직전 점검에서 확인했다. 배송 달력·배송·피드백 테스트 27건이 통과했고 월 이동과 최근 5건은 로컬 모의 주문으로 확인했다. 실주문 통합 QA와 기공소앱은 별도 단계다.

**재개할 때 먼저 챙길 일**

1. 이 워크트리와 기록을 동기화한 뒤 마지막 확인 시점 이후의 Figma 댓글·정책 변경과 새로 나온 계약을 대조한다. 현재 최우선은 기공소 피드백 조회·읽음 API다.
2. 피드백 API가 나오면 대상 환경의 응답에서 현재·연관 구분, 원 주문 식별자, 작성·수정 시각, 직원별 읽음·갱신 기준과 최근 5건을 구성할 수 있는지 확인한다. 기존 UI에 연결한 뒤 실제 응답으로 최신순·주문 링크·재진입 후 읽음 표시를 검증한다.
3. 알림 설정 키가 먼저 확정되면 ‘치과 피드백’ 문구, 구성원별 기본값·저장, 푸시·인박스 동작을 확인한다. 책임자·담당자 변경은 합의된 권한과 동작을 받은 뒤 재개한다.
4. 기공소앱은 후속 시안과 구현 승인이 오면 별도 체크아웃의 기능 대조표에서 시작한다. 실주문 배송일 저장·파일 업로드·역할별 승인·거절·실물 출력은 통합 QA 일정에 확인한다.

## 2026-12-08 · 배송 달력·연관 피드백 푸시 및 웹 댓글 재점검

**웹 작업 대기.** 현재 Frankie가 추가로 조치할 일은 없다. 새 피드백 조회·읽음 API, 치과 피드백 알림 설정 키, 책임자·담당자 변경 정책 중 하나가 확정되면 해당 항목부터 재개한다. 기공소앱과 통합 QA는 별도 일정이다.

- 웹 `feat/DL-17717`의 배송 달력 커밋 `f3331e38d`를 원격에서 확인했다. DLOS Calendar에 날짜 선택을 끄는 옵션과 색 원 표시를 추가했다. 월 이동은 헤더 화살표만 사용한다. 단일 일정은 최신 시안의 색 원, 같은 날 여러 일정은 기존 설명의 두 점을 적용했다. 3건 이상이면 기존 범례 순서의 앞 두 색을 쓰고 범례에는 전체 일정을 표시한다. [시안과 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=971-29439#2038330753)
- 푸시 후 웹 워크트리의 `OrderFeedback.tsx`와 테스트에 연관 피드백 최근 5건을 반영했다. 주문 수와 무관하게 피드백 작성 시각 내림차순으로 정렬한다. 원 주문 링크와 새 탭 동작을 유지하고, Good·Bad·업데이트 표시는 노출 5건을 기준으로 한다. 현재 주문 피드백에는 제한을 적용하지 않는다. 작성 시각이 없거나 유효하지 않으면 유효한 시각 뒤에서 입력 순서를 유지한다. 두 파일은 `0ff5b438e`로 푸시했다. 원격과 로컬 HEAD가 일치하고 작업 트리는 깨끗하다. [최종 답글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-33922#2038414212)
- DLOS 달력 11건, Lab 배송 9건, 피드백 7건 통과. 로컬 모의 주문에서 단일 날짜의 28px 색 원, 날짜 클릭 시 표시 월 유지, 12월↔1월 이동 및 다섯 주문의 피드백 여덟 건 중 최신 다섯 건·원 주문 링크·Good 3/Bad 2를 확인했다.
- 주문 상세 페이지 댓글 47개와 파일의 최근 답글을 다시 대조했다. 최신 답글은 최근 피드백 5건이고, 현재 확정된 웹 주문 상세 UI에 추가로 반영할 사항은 찾지 못했다. 피드백 조회·읽음은 새 API를 기다린다. 책임자·담당자 변경은 정책 논의 중이다.
- 별도 알림 설정에서 새 ‘치과 피드백’ 항목은 서버가 내려주는 구성원별 카테고리와 웹 채널 설정에 따라 표시된다. 현재 공용 `FEEDBACK`의 기공소 한글 표시는 ‘피드백’이다. 서버가 실제 사용할 키가 정해지면 설정 행의 ‘치과 피드백’ 문구와 기본값·저장·푸시/인박스 발송을 확인한다. [알림 설정 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-35033#2038391835)

## 2026-12-08 · 18:24 KST 답글까지 웹 댓글 재확인

제품 브랜치는 `feat/DL-17717@47e467915`다. 이번 요청은 확인 단계다.

- 연관 피드백의 최종 기준이 주문 수와 무관한 최근 피드백 5건으로 바뀌었다. 웹은 현재 최근 3개 주문의 의견을 모두 표시한다. [정책 답글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-33922#2038414212)
- 배송 달력 새 시안은 일정 날짜 숫자 뒤에 색 원을 채운다. 현재 웹은 날짜 아래 색 점을 최대 두 개 표시한다. 월 이동과 선택값 미저장은 지원한다. 날짜 버튼에는 포커스·호버와 인접 월 날짜 클릭 시 월 이동이 남는다. 새 읽기 전용 표현은 DLOS에서 구현 가능하다. [디자이너 문의와 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=971-29439#2038330753)
- 알림 설정의 ‘주문’에 ‘치과 피드백’이 추가됐다. 구성원별 기본 켜짐, 끄면 푸시·인박스 미발송, 주문 상세 피드백 표시는 유지한다. 알림센터는 서버가 내려준 카테고리를 표시하므로 설정 응답·저장과 발송 계약을 별도로 확인한다. [알림 설정](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-35033#2038391835)
- 책임자·담당자 변경 정책은 Mimi와 Mina가 논의를 제안했다. 댓글에는 결정된 변경 규칙이 없다. [논의](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=717-15779#2038124418)

## DL-17718 기공소앱 주문 상세 네이티브 전환 — 현재 상태 (2026-12-10 브레이크포인트: 커밋·푸시 완료, PR 미생성)

**브레이크포인트 (2026-12-10, 사용자 지시 "FE 더 할 것 없으면 브레이크포인트로 정리·커밋푸시")**
- 코드: 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-lab-app-dl-17718`, 브랜치 `feat/DL-17718` → `origin/feat/DL-17718` `2553a0c` 1커밋(150파일, origin/main `7e58ef9` 기준). 로컬=원격, 작업 트리 clean. PR은 만들지 않음(지시 대기).
- FE 확인: Figma 13:48 이후 새 댓글 없음(디자이너 10:12 "조금만 수정할게요" 이후 추가 변경 없음). 시안·설명 반영 끝, 추가로 할 FE 없음.
- 검증: tsc 기존 6건만, eslint 변경 파일 0건(전체 9건은 손대지 않은 파일의 기존 오류), Jest 427건 통과(App.test.tsx 스위트만 기존 실패). iOS 17 Pro·Android 에뮬 로컬 DEV 주요 흐름 확인.
- 남은 일: ① PR 생성(대상 브랜치 확인 필요) ② 피드백 섹션(Q30, 웹 피드백 API 대기) ③ 통합 QA: 실주문 CAD·파일 선택 다운로드, 메모 실제 등록, 상태 변경 최종 제출, 소프트웨어 키보드 ④ 앱 확산 후 웹 정리 PR(Q9) ⑤ Amplitude(Q4·Q20) ⑥ ZIP 후속(Q28) ⑦ Jira DL-17718 상태·댓글 갱신(미실행).
- 공유할 정보: 디자이너엔 시안과 다른 항목 Q21~Q29(리메이크 버튼 숨김·PVS 제외·의사 선호 탭 2개 이상·바로가기는 전체 높이 시트 등), PM/QA엔 앱에서 숨기는 미지원 기능 목록과 임시 주문 삭제가 WebView 대비 사라지는 점, BE엔 피드백 API 대기.
- 임의 판단: 회차 디자인 승인 정책을 주문 정보 박스 행으로(웹 기준), 첨부 배너 아이콘 클립(웹), 의사 선호 탭 2개 이상(시안 설명), CAD 확인용 임시 샘플 주입 후 원복, Android 에뮬에 워크트리 12/9 APK 재설치(기존 11/3 빌드 교체)·adb reverse 임시 변경 후 원복, docs/migration을 치과앱과 같은 형식으로 repo에 포함, 문서 LOD-016~020 Approved.
- 문제: DEV에 CAD 파일 있는 주문 없음, 기존 tsc·eslint·App.test 실패는 이 작업과 무관.
- 책임자·담당자(12/10 사용자 재확인 + Figma 댓글 15:13 `401:33396`, 사용자 작성): 책임자 아바타 탭 = 책임자 변경 시트, 담당자 탭 = 담당자 변경 시트, API는 기존(웹과 같은 변경 API) 그대로. 웹 PC의 책임자 프로필 카드 표시는 앱에서 사라짐. 현재 구현과 일치해 코드 변경 없음. 책임자가 없는 주문은 책임자를 아예 노출하지 않고 변경 트리거도 없음(사용자 확정, 현재 구현과 일치).
- 로컬 실행(12/10 사용자 직접 확인용, Claude 밖): Metro는 `~/.local/share/dentlink-local-runtime/lab-metro-8082-dl17718.command`(워크트리 기준 8082, 기존 `lab-metro-8082.command`는 원본 checkout 기준), Android는 `android-emulator.command` 창, iOS 17 Pro는 창 없이 부팅. adb reverse 8082→8082 원복 상태.
- Figma 사후 점검(12/10 브레이크포인트 직후): 2차 재확인 이후 새로 생긴 노드는 피드백 섹션뿐(`424:25549` "APP/현 주문 피드백" Expanded·Collapsed, 완료 주문 화면 `412:46606`에서 연관 주문 피드백은 접힘 `423:25605`). 피드백(Q30) 재개 때 반영. 기존 노드의 수정 여부는 ID로 확인할 수 없어 PR 전 한 번 더 눈으로 대조 권장. Jira DL-17718은 "진행 중" 유지, 본문·댓글은 PR 생성 후 갱신(규칙).


**12/10 시안 2차 재확인·양 OS 확인(최신)**: 사용자 지시 "안드로이드 전에 피그마 기준 누락 재확인, 있으면 시뮬부터, 없으면 안드로이드".
- 새 댓글: Mimi 12/10 13:48 하단 바 "앱에서 리메이크 안됨" → 기존 Q26(리메이크 버튼 숨김)과 같아 작업 없음.
- 누락 반영(미커밋): 리메이크 이력 있을 때 앵커 탭 "리메이크 이력"(가로 스크롤 탭), 추가 정보 접힘 섹션·탭 누르면 자동 펼침·주문 정보/치과 정보/주문 가격 묶음(PVS는 웹에 없어 계속 제외), CAD 프로젝트 파일 접힘 섹션+"기공소 전용" 배지+줄무늬 목록(OrderDetailSourceFileCard 삭제, List 신규, 쉐브론 SVG 2개 추가), 맨 위로 버튼, 리메이크 블록 순서(디자인 승인→리메이크 정보→CAD→주문 정보→파일 목록)·배너 아이콘 클립(웹 기준)·회차 디자인 승인 정책을 주문 정보 박스 행으로 이동, 의사 선호 탭은 2개 이상일 때만(시안 설명, 웹은 항상 칩), 주문 가격 굵기.
- 검증: tsc 기존 6건만, eslint 0, Jest orderDetail·utils 26스위트 336건. iOS 17 Pro 로컬 DEV(리메이크 9000009795·일반 1000000151): 앵커 탭·자동 펼침·접기·맨 위로·리메이크 블록. CAD는 DEV에 파일 있는 주문이 없어 임시 샘플로 모양만 확인 후 즉시 원복. Android 에뮬 Dentlink_API_36: 같은 흐름+바로가기 메모 전체 화면·펼침/취소(전송 없음).
- Android 메모: 에뮬에 남아 있던 앱(11/3 1.0.5 빌드)이 이 워크트리 JS와 worklets 버전이 안 맞아, 이 워크트리의 12/9 APK로 재설치. 앱 디버그 서버가 8082라 확인 동안만 adb reverse 8082→8081로 붙였다가 원래(8082→8082)로 복구.
- 앱 문서 docs/migration/order-detail.md: Q26·Q27 보충, 12/10 시안 2차 재확인 이력 행 추가.
- 재개: ① 커밋 지시 ② 웹 피드백 API 나오면 주문 피드백 섹션(Q30) ③ 실주문 CAD 파일·파일 선택 다운로드는 통합 QA.
- **12/10 디자이너·사용자 확정 규칙: 기공소앱 주문 상세에서 지원하지 않는 기능은 버튼 노출 후 안내창이 아니라 처음부터 숨긴다.** 해당 항목은 모두 이미 숨김: 주문 수정·리메이크 수정, 리메이크 요청(하단 바 포함), 틀니 다음 단계, 임시 주문 삭제(WebView 대비 유일하게 줄어드는 기능), 밀링 의뢰, 출력물, 파일 ZIP. 피드백 섹션은 API 대기라 미표시. 앱 문서 원칙·Adapt 문구 정리, LOD-016~020 Approved, 이력 행 추가. 규칙 범위는 주문 상세이며, 링크톡은 주문 상세에서 넘어가도 별도 기능이라 이번 작업과 무관(링크톡 틀니 템플릿 팝업은 손대지 않음, 사용자 12/10).
- 12/10 주문 수정 점검(DL-17535 관련): 기공소앱은 주문 화면이 없고, 네이티브 상세에 수정 버튼·수정 경로가 없다(LOD-017 버튼 숨김, 치과앱 #376과 같음). 상용 WebView는 수정 버튼이 보이지만 눌러도 웹 폼의 모바일 미지원 안내만 나와, 숨김으로 잃는 기능은 없다. 추가 코드 작업 없음. 치과앱은 네이티브 전환 후 상단 Edit 진입점도 사라져 수정 진입점이 전혀 없다(DL-17535 범위 재정의 필요, PR #5012·#375는 12/8 닫힘, 브랜치 feat/DL-17535 보존).


**12/10 Figma 재확인 반영(최신)**: 사용자 지시 "피그마 전반 재확인(변경·추가 디자인, description, 코멘트) 후 보고하고 바로 작업".
- Figma: Mimi 12/10 09:51 "다했어요" → 10:12 "잠시만요, 조금만 수정할게요"(시안 추가 변경 가능). 하단 여백 코멘트는 해결, 공통 시트 설명 max(30, inset+12)와 구현 동일. 컴포넌트 설명 42개·Description 7개 전체 목록은 side-session-notes `dl17718-figma-descriptions-20261210.md`.
- 구현(미커밋): 하단 바 = 링크톡·상태 변경(상단 카드 버튼 이동, 리메이크 버튼은 Q26대로 숨김), 상단 카드 아래 바로가기 줄(파일·추가금·메모·타임라인, 0건 회색·1건 이상 보라·새 소식 빨간 점), 앵커 탭(stickyHeaderIndices 고정·섹션 이동·현재 섹션 선택), 더보기 시트·RailBar 삭제, 바로가기 4개는 시트를 상단 안전 영역 아래 전체 높이·핸들 없음·X 닫기로 표시(새 화면 대신, Q29), 제목 줄 "제목 + 건수", 본문 순서 배송→리메이크 이력→제품 요약→주문 의사→CAD→추가 정보·가격, 환자 카드(메모 카드 안·이름 18px), 추가 정보 행 모양(항목은 웹 기준, Q27), 파일 다운로드는 선택 후에만(ZIP은 결정 대기, Q28), 타임라인 정렬 본문 오른쪽 위.
- 이미 시안과 같아 그대로: 환자 정보 전체 화면, 배송 정보 기본 접힘·이전 배송 건수, 상태 변경(희망 배송일 초과 검증·승인 대기→디자인 진행 중·상단 디자인 승인 정보).
- 보류: 주문 피드백 섹션(웹 피드백 API 대기, Q30), 보류 사유 전체 화면(Q26 유지).
- 검증: tsc 기존 6건만, eslint 0, Jest orderDetail·utils 26스위트 336건. 기기 확인 전(시뮬이 홈 화면이라 화면 점유 전 사용자 확인 필요).
- 12/10 iOS 17 Pro 로컬 DEV 확인(사용자 허락): 앵커 탭 이동 위치 오류(섹션 y가 본문 기준이라 본문 시작 위치 누락) 수정, 전체 화면 시트의 상태바 어두운 배경막 제거(backDropOpacity 0), 메모를 새 시안 353:17303(웹 메모 패널 구조: 위쪽 입력 카드 → 펼침·파일 첨부·취소·등록, 빈 상태 문서 아이콘 SvgEmptyMemo 추가)으로 교체하고 하단 입력 바·OrderDetailMemoFooter·"메모 수정 중" i18n 제거. 기기 확인: 앵커 탭 4개·스크롤 시 탭 선택·바로가기 4개 전체 화면·메모 펼침/취소·환자 정보. 미확인: 키보드(시뮬 하드웨어 키보드), 파일 목록 선택(파일 없는 주문), Android, 메모 실제 등록(전송 금지).
- 12/10 사용자 결정: 파일 화면 ZIP 다운로드는 이번 범위에서 제외, 앱 문서 Q28과 승인·변경 이력에 기록. ZIP은 라이브러리 추가가 필요한 후속 과제.
- 재개: ① 필요 시 Android·파일 있는 주문·키보드 확인 ② 커밋 지시 ③ 웹 피드백 API 나오면 주문 피드백 섹션(Q30).

### 이전 기록: 2026-12-09 시안 반영·사용자 결정 반영

**12/9 사용자 결정 반영(최신)**: 원칙 "시안은 디자인 참조, 로직·정책은 웹(또는 치과앱) 기준. 앱이 웹과 같게 하면 문제가 생길 때만 다시 알림".
- 치식도 시트 구현: 치과앱은 가로 카드형 선택기만 있고 아치형 치식도가 없어, 시안 SVG 32개(외곽선·무늬·위치)를 데이터로 옮겨 react-native-svg로 그림. 강조는 웹 TeethLayer 규칙(모든 그룹 케이스, 첫 그룹 차트 타입 ARCH·UPPER_ONLY·LOWER_ONLY, 브릿지는 묶음 치아가 모두 케이스에 있을 때). 제품 요약 타이틀 "번호 체계 · 치식도 보기"로 시트 열기, 워크플로 박스에선 숨김. Android에서 하악 악궁(1000000111)·브릿지/FDI 표본 확인(표본 주입은 즉시 원복).
- 메모 첨부 500MB(웹 기준, 앱 업로드는 이미 2GB 처리). 비활성 버튼은 디자인 시스템 기본으로 통일. 배송 일정은 웹 규칙(예정일 행을 완료일로 대체, 행 4개, 디지털 제작 완료일 행 삭제·i18n 키 completedOn 제거).
- 시안과 다른 항목은 앱 repo `docs/migration/order-detail.md` Q21~Q26에 체크(메모 500MB·메모 ⋮ 전체 표시·비활성 버튼·배송 일정·치식도 보철 목록/폰틱·리메이크 버튼/보류 사유).
- 남은 질문: 사용자가 "더보기는 어디를 말하는지" 물음 → 하단 바 오른쪽 "더보기"(추가금·메모·타임라인 진입) 시트. 시안 설명은 전체 화면 이동인데 그 화면 프레임이 없어 바텀시트로 둠. 답 대기.
- 검증: Jest 427건(App.test 기존 실패만), orderDetail 26건, tsc 기존 6건만, eslint 0. iOS는 이번 회차 미확인.

**12/9 앱 시안 전체 반영(최신)**: 사용자 지시 "피그마 새 디자인·코멘트 확인해 앱만 처리, DLOS는 무관·치과앱/기존 기공소앱 규칙, 개발 진도 우선".
- Figma `Fq4EuqKyvylml1zHEancrn` 109:13089에 앱 시안이 섹션별로 전부 들어옴(상단 카드 13종·배너·상태 변경 1·2단계·취소·담당자/의사 변경·배송 정보·제품 요약·치식도 시트·의사 정보·리메이크·CAD·공통 시트 헤더/푸터·하단 바·더보기·추가금·메모·타임라인·추가 정보/주문 가격·환자 정보 전체 화면). 댓글 2건: 하단 여백 규칙(홈 바+12, 없으면 30) 반영, "여기서 작업 중"은 해결 처리됨.
- 6개 영역 병렬 교체 후 메인에서 화면 연결·i18n 25키(orderDetail texts, `거절`은 전용 키 rejectedStatus)·rail/info 삭제. 하단 바 = LinkTalk·파일·더보기, 추가 정보·주문 가격은 본문 섹션으로 이동, 메모 첨부 1개(10MB, 시안 기준) 추가, 지연 확인은 가운데 Modal, 환자 정보는 전체 화면 Modal(외부 ref 인터페이스 유지).
- 유지·제외: 리메이크 요청 버튼 숨김(앱 미지원 원칙), 치식도 시트 제외(재사용 아치형 치식도 없음, 웹 TeethLayer 이식은 하루 이상·별도 작업 권장), 보류 사유는 시트 유지(전체 화면은 새 내비게이션 필요), 상단 카드 지난 단계 이력 줄 제거(시안 기준).
- 판단 대기(사용자 확인 필요): 치식도 별도 작업 여부, 메모 첨부 상한 10MB(시안) vs 웹 500MB, 더보기를 시트로(시안 설명은 전체 화면 이동·프레임 없음), 메모 ⋮는 본인 여부 응답 없어 전체 표시, 시트 비활성 버튼은 디자인 시스템 기본(어두운 회색)·상단 상태 변경 버튼만 시안 연회색, 녹색 계열 테마 색 차이, 배송 타임라인 "예정일 유지+완료일 추가"는 웹(예정일→완료일 대체)과 다름.
- 검증: tsc 기존 6건만, eslint 0, Jest 35/36 스위트·421건(App.test 기존 실패). Android 에뮬 DEV: 본문·더보기·환자 정보·추가 정보/가격·상태 변경 시트·메모 입력 키보드 확인(전송 없음). iOS 시뮬은 본문만 확인. 미확인: iOS 시트 상호작용, 지연 확인 Modal 전환, 메모 첨부 실업로드.
- 재개: ① 위 판단 대기 항목 답 ② 커밋 지시("시안 나오면 커밋" 결정에 따라 시안 반영 완료, 커밋 실행은 명시 확인 후).

**12/9 추가금 키보드 수정·액션 점검(최신)**: 사용자 지시 "Android 추가금 하단 버튼 가림은 바로 처리, 시안은 감안, 디자인 제외 액션을 실제 API 전송 직전까지 테스트".
- 키보드 수정(미커밋, 3파일): `OrderDetailExtraFeeBottomSheet`에 키보드 높이만큼 하단 여백·스크롤 ref, `OrderDetailExtraFeeContent`가 `onRevealActions` 전달, `OrderDetailExtraFeeForm`은 사유 입력에 포커스될 때만 버튼 위치를 재서 가린 만큼 스크롤(키보드가 이미 열린 채 옮겨 와도 `Keyboard.metrics()`로 처리). Android에서 사유 포커스·필드 이동 모두 버튼이 키보드 위로 보임, 위쪽 항목 입력은 밀리지 않음. iOS는 시트 열림 회귀만 확인(시뮬 소프트 키보드 없음).
- 액션 점검(Android, 최종 전송 버튼은 누르지 않음): 검토 중→디자인 진행 중 출고일 단계(희망 배송일 이후는 오류·비활성, 웹과 같음), 검토 중→보류 사유 입력 시 활성, 취소 시트(Other+사유) 활성, 치과의사 변경(다른 의사 선택 시 활성), 디자인 진행 중→승인 대기 업로드 단계(잘못된 URL 오류·올바른 URL 활성, 파일 선택기 열기·취소 후 유지), 제작 대기중→제작 중(미리 채운 과거일 오류, 희망일 이후는 경고만·활성, 웹과 같음), 보류→검토 중 선택 시 활성, 추가금(Others·항목·USD·금액·사유) 요청 활성과 정산액 표시, 출고 예정일 변경(희망일 이후 비활성, 웹 수정 모드와 같음).
- 누르지 않은 이유로 미확인: 담당자 시트는 행을 누르면 바로 저장되므로 현재 담당자만 눌러 닫힘 확인. 입력 없는 옵션(보류 해제·완료 등)은 선택 시 활성까지만.
- 데이터상 못 본 것: DEV 주문 희망 배송일이 대부분 과거라 "검토 중→디자인 진행 중" 정상 날짜 활성 경로, 승인 대기(9000010104)는 디자인 승인 대기라 버튼 비활성(규칙대로), 배송 상품 제작 중(1000000119)은 상태 변경 버튼 없음(규칙대로).
- 이번 회차 DEV 데이터 변경 없음. tsc 기존 6건만, eslint 0, Jest 34/35 스위트·415건 통과(App.test.tsx 기존 실패), `ios/Gemfile.lock` 변경 없음.
- BE 필요: 기공소 피드백 조회(LOD-091)만. 나머지는 FE만으로 가능.

**12/9 로컬 DEV 기기 확인(최신)**: 사용자 "확인 진행" 지시로 iOS 시뮬(iPhone 17 Pro)·Android 에뮬(API 36)에 DEV 빌드를 올려 DEV 테스트 계정으로 확인했다. Reactotron 두 OS 연결 확인.
- 확인한 것: 상세 진입(딥링크), 헤더·섹션·레일 5개 시트, 상태 변경(제작 대기중→제작 중, 출고 예정일 선택), 출고 예정일 변경 시트·달력, CAD 원본 첨부 시트와 iOS 파일 선택기 열기·취소 후 시트 복귀, 환자 주문 시트, Android 메모·추가금 입력 키보드.
- 고친 버그 4건:
  - 통화가 null일 때 "null 0.00"으로 나옴. 웹처럼 USD로 표시(`orderDetailInfoFormat`·`orderDetailExtraFee`, Jest 추가).
  - 바텀시트 5개가 헤더만 보이고 내용이 0높이. 동적 높이 시트 안의 `BottomSheetScrollView`를 RN `ScrollView`로 바꿈(상태 변경·출고 예정일 변경·운송장 상세·배송 이력·CAD 원본 첨부).
  - 환자 생년월일이 "MM/dd/yyyy"라 공용 `formatDate`가 오늘 날짜를 표시. 시트에서 먼저 읽고 못 읽으면 원문 표시.
  - 상태 변경 뒤 환자 케이스 목록 상태칩이 그대로. 취소만 무효화하던 환자 케이스 쿼리를 모든 상태 변경에 추가.
- 버그 아님(웹과 같음): 취소 사유 영어 코드, 옵션명 "null,null", 서버 영어 타임라인 문구, 배송 예측 성공 시 지연 확인 생략.
- 남은 것·미확인: iOS 소프트 키보드(시뮬 입력 불가), 실제 파일 업로드·메모/추가금 저장(DEV 데이터 추가 회피), Android 추가금 입력 중 하단 버튼 가림(→ 12/9 수정). 메모 시트는 내용이 적으면 85%보다 낮게 열림(동적 높이, 유지).
- DEV 데이터 변경: 주문 1000000119 상태 제작 대기중→제작 중, 출고 예정일 2026/12/14.
- 검증: tsc 신규 오류 0(기존 6), eslint 0, Jest 35개 중 34 통과·417건 통과(App.test.tsx 기존 실패, 수정 없는 App.tsx의 gesture-handler 네이티브 모듈).

**상태(최신)**: 사용자 지시(12/8 밤): "시안 참고해 가능한 것은 적용, 나머지는 추천대로. 디자인은 나중에 바뀌어도 기능을 최대한 빨리 따라간다. 판단이 필요한 것은 추천대로 먼저 하고 최종 보고 때 알릴 것." 이 지시로 2단계 네이티브 화면을 구현했다. 미커밋이며 커밋·push·PR 지시는 없다. 기기 확인은 위 12/9 기록.
**재개 시점**:
- ① 기기 확인 완료(12/9). 남은 미확인 항목은 사용자 QA 또는 다음 지시 때.
- ② 시안(DL-17788) 확정분이 오면 임시 UI를 교체한다.
- ③ 커밋: 사용자 결정(12/9) — 시안이 나와 임시 UI를 교체한 뒤 커밋한다. 그 전에는 미커밋 유지.

**결과(앱 워크트리 `src/features/orderDetail/`, 68파일, 약 1.37만 줄)**
- 화면: `screens/OrderDetailScreen.tsx`. `AllScreens.ts`가 이 화면을 가리킨다. 기존 WebView 화면 `orderList/screens/OrderDetailScreen.tsx`와 그 테스트는 삭제했다(치과앱과 같음).
- 섹션:
  - 헤더: 첫 주문 배지, 주문번호 복사, 환자, 치과·의사, 단계, 담당자·책임자, 사유, 승인 배너, 다른 기공소 안내, 상태 변경 버튼.
  - 본문: 리메이크 이력, CAD 원본, 배송, 제품, 의사.
- 레일: 하단 바에서 파일·추가금·메모·타임라인·추가 정보를 각각 85% 바텀시트로 연다.
- 액션 시트:
  - 상태 변경 전 흐름(출고 예정일 달력, 지연 확인, 보류 사유, 디자인·시술 업로드, CAD 원본)
  - 취소, 담당자·책임자, 치과의사, 환자 주문, 케이스 선호
  - 배송 상세·이력·달력, 출고 예정일 변경
- i18n:
  - `orderDetail` namespace에 240키를 ko·en 동일하게 넣고 registry도 함께 추가했다.
  - 기존 번역과 뜻이 겹치는 6단어(메모·승인·취소·취소하기·완료·제작 중)는 `configs/utils/orderDetailText.ts`의 `translateOrderDetailText`로 처리했다.
- 검증:
  - tsc 신규 오류 0(기존 6건), eslint 0.
  - Jest 33/34 스위트·413건 통과. App.test.tsx는 기존 실패다.
  - 기기 실행과 실제 쓰기 API는 확인하지 않았다.
- 임의 판단(Parity 문서 Q15~Q20):
  - 레일 85% 시트, 시안 없는 부분은 웹 기준 임시 UI, 겹치는 번역 처리
  - 지연 확인은 시트 안 단계, 파일은 문서 선택기만, 상태 변경 Amplitude 미포함
  - 담당자는 행을 누르면 바로 저장, 치식도 생략, 메모 첨부 없음, ZIP 대신 downloadFiles
  - 승인 배너는 모든 유형을 DesignConfirmationScreen으로 연결
- 후속:
  - 기기 확인: 시트 위 팝업, 키보드, iOS 파일 선택기
  - 정리할 것: `DentlinkWebView` 주문 상세 분기 잔존 코드, 삭제한 WebView 테스트가 덮던 인증·쿠키 검증
  - 확인할 것: 보류 해제 후 상태(Q11), 리메이크 승인·원본 카드 미연결

### DL-17718 1단계 기록 (2026-12-08, API·로직·진입)

**상태(최신)**: 사용자 "1단계 시작" 지시로 시안 없이 가능한 1단계(API·노출/계산 로직·진입 처리, UI 없음)를 구현했다. Jira DL-17718 진행 중. 미커밋(커밋·push·PR 지시 없음). Parity 문서 상태 In Progress, In·Adapt 42행 Approved.
**재개 시점**: ① Mimi 시안(DL-17788) 완료를 사용자가 알려주면 2단계(상태 변경 시트·화면 골격)부터, ② 사용자가 시안 없이 화면 골격 착수를 지시하면, ③ 커밋 지시가 오면 커밋.

**1단계 결과(앱 워크트리, 모두 untracked + queryKey.ts 19줄 수정)**
- API: `src/services/labOrderDetail.service.ts`·`labOrderDetail.types.ts`·`codes.service.ts`, `src/queries/useLabOrderDetailQueries.ts`·`useCodesQueries.ts`. 조회 키에 employer·employee 포함(isScopeCurrent), 무효화 맵 `LAB_ORDER_DETAIL_INVALIDATE_KEYS`(웹 대비 LAB_SEARCH_ORDER 추가). 임시 삭제·next-order·remake-draft·PATCH remake 제외.
- 로직+Jest: `src/configs/utils/orderDetailStatusChange.ts`·`orderDetailVisibility.ts`·`orderDetailDelivery.ts`·`orderDetailAccess.ts`·`orderDetailTimeline.ts`(치과 복사)·`orderDetailFile.ts`·`orderDetailWorkflow.ts`·`casePreferenceDisplay.ts`·`orderDetailEntry.ts`(tab 기본 DETAIL, tracking-details·Case Preference). `__tests__/utils/`에 테스트, deepLink.test.ts에 기공소 주문 상세 4건 추가.
- 검증: tsc 새 파일 오류 0(기존 무관 6건), eslint 통과, Jest 33/34 스위트·420건 통과(App.test.tsx는 RNGestureHandler 네이티브 모듈 부재로 기존 실패, 무관).
- DEV 403(앱 기공소 테스트 계정, 조회만): 자체 주문 하위 조회 15종 200. 다른 기공소 주문은 상세·추가금 403/1018, 공정 이력·승인 400/1014, 출고 예정일 400/4004, 나머지 200 → 로그아웃 403 없음, fetcher 수정 불필요. 접근 가능한 다른 기공소(isDifferentLab) 주문과 쓰기 API는 미확인.
- 열린 판단(문서 Q11~Q14): 보류 해제 후 상태 NEW(웹 표시) vs IN_PROGRESS(주석) → 2단계 DEV 실행 때 확인, 배송 없는 상품 제작 전환은 acceptOrder(웹 그대로), 미리보기 조건은 기공소 웹 기준, 덴처 productId 11종 상수 복사.
- 다음(2단계~): 화면 골격·상태 변경 시트 → 출고일·추가금·의사/담당자·취소·배송 → 표시 섹션·하단 5개·i18n → OrderDetailScreen.test 갱신·RootNavigator 제외 처리·정리.

### 플래닝 기준 (2026-12-08 플래닝 마감 내용, 계속 유효)

**상태**: 플래닝 마감. 시안(DL-17788, Mimi) 작업 중이라 사전 플래닝으로 진행했다. 제품 코드 변경 없음. 구현 지시 대기.
**재개 시점**: ① 사용자가 구현 착수를 지시하면(시안 없이 가능한 1단계부터) 또는 ② Mimi 시안 완료를 사용자가 알려주면.

**위치**
- 앱 워크트리 /Users/parkjongsun/Repository/worktrees/dentlink-lab-app-dl-17718, 브랜치 feat/DL-17718 (origin/main@7e58ef9, upstream 없음, docs/ untracked·미커밋). 원본 dentlink-lab-app(release/v1.1.0)은 건드리지 않는다.
- 웹 기준: /Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client feat/DL-17717@47e467915.
- 레퍼런스: 치과앱 #376 (Innvoaid/dentlink-app, origin/release/v2.2.6, 12/7 병합, 2.2.6 CodePush). src/features/orderDetail 32파일, docs/migration/order-detail.md.
- 정본 문서: 앱 워크트리 docs/migration/order-detail.md(Parity LOD-001~091, 전 행 Draft, 0·1·3·5·6·7·8·9·12·14·15절), README.md(규칙), _TEMPLATE.md.

**목표·원칙(사용자 확정)**
- 기공소앱 주문 상세의 WebView를 앱 화면으로 교체. 치과앱 #376을 레퍼런스로 구조·제한 처리를 같게 맞춘다. 혼합·fallback 없음.
- 앱에서 못 하는 액션(수정·리메이크 요청·틀니 다음 단계·임시 주문 삭제)은 치과앱처럼 안내창 없이 버튼 숨김. 임시 리메이크 생성 안 함.
- 팝업·모달은 모두 앱 자체 구현. 주문 상세에서 덴트링크 웹을 여는 곳 0.
- 미리보기 모달·파일 뷰어(exocad HTML·외부 링크 WebView 포함)·디자인 컨펌 화면·링크톡 FAB·downloadFiles는 기공소앱 기존 공용 기능 — 호출만, 변경 없음(작업 범위 아님).

**범위**
- 새로 만듦: 진입(조회·1018 접근 불가·실패 시 토스트 후 뒤로·딥링크/푸시), 헤더(배지·주문번호·환자·치과·의사 변경·담당자/책임자·상태), 상태 변경 7종(접수·보류·보류 해제(revisions)·승인 요청/업로드/CAD·승인 회수·제작·완료), 취소, 배송(일정·출고 조회·운송장(FedEx 외부 브라우저)·이전 배송·출고일 변경), 본문(제품 요약·덴처 단계 표시·의사 정보·선호사항·리메이크 이력·CAD·승인 배너), 하단 5개(파일·추가금·메모·타임라인·추가 정보), 권한·노출 조건 전부(Jest), Amplitude(웹과 같은 이름 1회, productType "Web", 애매한 것은 백로그).
- 숨김: 수정·리메이크 요청·틀니 다음 단계·임시 주문 삭제.
- 원래 안 되던 것: 출력·밀링 의뢰·웹 사이드바·링크톡 템플릿에서 상태 변경 바로 열기.
- 보류: 피드백(API 없음, BE Leo).
- 집계: Parity 52행 중 42 네이티브(In 39·Adapt 3), Drop 9, Defer 1.
- 범위 밖: 주문하기·주문 수정(기공소앱엔 주문 화면 없음), 보류 Review Order(DL-17535), 대시보드(DL-17719), 헬프센터·결제 등 주문 상세 밖 WebView.

**치과앱에서 가져올 것**: 미지원 숨김 방식, 403(fetcher 수정 없음, 특정 코드만 접근 불가), Amplitude(RootNavigator 제외 유지+화면 1회), 타임라인 변환 parseOrderDetailTimelineDescription(orderDetailTimeline.ts), 미리보기 대상 isOrderDetailPreviewableFile(orderDetailFile.ts: 이미지·동영상·html·pdf·ply·stl, iOS webm·obj·glb 다운로드), 바텀시트·배송 추적·선호사항·케이스 주문 구현 방식.
**치과앱과 다른 것**: 화면 기준은 새 시안, 상태 변경 7종+업로드(최대 작업), 하단 5개, 담당자·출고일 변경, 틀니 다음 단계 숨김, 피드백 보류, 접근 불가 코드 1018.

**구현 메모**: 웹 노출 조건 shared/ui/.../useOrderDetailTitleButtons.ts, 상태 전환 mutation lab/src/lib/OrderDetailForm/useOrderDetailForm.ts, 페이지 lab/src/pages/orders/[order_id]/index.tsx, 컴포넌트 lab/src/components/OrderDetail/. 앱 서비스는 주문 조회·파일·승인 조회·링크톡·유저뿐 → 나머지 서비스/쿼리 신규(Api.ts 생성 그대로). 앱 fetcher.ts:169-187은 403(1018·2005·2004 외) 로그아웃 → 노출 조건 가드 후 호출, DEV 확인 필요. 날짜는 user.countryCode. 일괄 다운로드는 기존 downloadFiles(). 기존 테스트 OrderDetailScreen.test.tsx·deepLink.test.ts 갱신. 새 i18n(ko/en·textRegistry). 새 네이티브 모듈 없음 → CodePush.

**진행 순서(목표 개발 4~5일 + 웹 정리 0.5~1일)**: 1 서비스·쿼리·노출 조건 Jest·골격·딥링크(시안 무관) → 2 상태 변경 시트(최고 위험) → 3 출고일·추가금·의사/담당자·취소·배송 → 4 표시 섹션·하단 5개·번역 → 5 정리, 사용자용 확인 체크리스트 전달(QA는 사용자 직접).

**남은 것(작업을 막지 않음)**: Q1 시안 공백·Q8 치식도 생략(Mimi), Q4 productType(기본 "Web"). 403 로그아웃 여부는 구현 때 DEV 확인. 디자이너 요구·배포/QA 논의는 사용자가 불필요하다고 함.
**위험**: 시안 1장·마감 12/21, 이후 웹 변경 시 앱 별도 반영, 웹 DL-17717 선배포 시 기존 앱 WebView에 새 웹이 좁게 보임, 하위 API 403 로그아웃.
**범위 밖 관찰**: 치과 네이티브 주문 상세는 RootNavigator 제외 상태에서 orderdetail_view를 안 보내 조회 이벤트가 빠진 것으로 보임 → 사용자에게 알림 완료.

**재개 절차**
1. ~/.claude·codex-personal-context pull, 이 블록과 Claude 메모리 project_dl17717_lab_order_detail.md 확인.
2. 앱 워크트리 git status(docs/ untracked 유지 확인)·origin/main 변화, 웹 feat/DL-17717과 치과 release/v2.2.6 이후 변경 여부 확인 → 바뀌었으면 order-detail.md 근거 줄 갱신.
3. 시안 상태 확인(사용자 전달 기준), Parity 행 Draft → Approved 전환(사용자 결정 반영), Jira DL-17718을 작업 중으로 이동.
4. 1단계부터 착수, 주요 단계마다 짧게 보고. 커밋·push·PR은 명시 지시 때만.

## 2026-12-08 · DL-17718 플래닝 중간 기록(통합 전)

**위치**: 워크트리 /Users/parkjongsun/Repository/worktrees/dentlink-lab-app-dl-17718, 브랜치 feat/DL-17718 (origin/main@7e58ef9, upstream 없음). 원본 dentlink-lab-app(release/v1.1.0)은 건드리지 않는다. 웹 기준은 /Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client feat/DL-17717@47e467915.
**정본 문서**: 워크트리 docs/migration/README.md(운영 규칙), _TEMPLATE.md, order-detail.md(Parity 대조표 LOD-001~091, 전 행 Draft, 웹 근거 path:line·API Api.ts 줄·이벤트·브릿지 대체·결정·Q1~Q10·웹 정리 후보). 제품 repo 미커밋(docs/ untracked). 재개 시 order-detail.md부터 읽는다.

**치과앱 #376 정렬(12/8 사용자 확정 — 최종 방향을 이 기준으로 갱신)**
- 치과앱 #376(release/v2.2.6, 12/7 병합, 2.2.6 CodePush)은 앱에서 못 하는 액션(Edit·Edit Remake·Remake·Delete Draft·크레딧·ISV)을 안내창 없이 버튼 숨김. 예외는 Review Order 팝업 하나(보류 안내 문구가 버튼을 가리킴). 기공소는 같은 예외가 없음(보류 해제는 상태 변경 시트로 지원).
- 기공소 적용: 수정·리메이크 요청·틀니 다음 단계·임시 주문 삭제 버튼 숨김(LOD-016~019 Drop). 미지원 안내창·새 문구 불필요. 임시 리메이크 생성 안 함.
- 403: 1018만 접근 불가 화면, 나머지 조회 실패는 토스트 후 뒤로, fetcher 수정 없음(치과는 2152).
- Amplitude: RootNavigator 주문 상세 제외 유지 + 화면에서 웹 orderdetail_view 1회. 웹과 같은 이름·속성, productType "Web".
- 타임라인 HTML: 치과앱 parseOrderDetailTimelineDescription 재사용(b·strong 굵게, br 줄바꿈, 나머지 제거).
- 미리보기 대상: 치과앱 isOrderDetailPreviewableFile과 같게(이미지·동영상·html·pdf·ply·stl, iOS webm·obj·glb는 다운로드). exocad HTML·외부 디자인 링크 WebView는 치과앱도 같은 MediaPreviewModal로 유지.
- 집계 갱신: Parity 52행 중 42 네이티브(In 39·Adapt 3), Drop 9, Defer 1. 지금보다 줄어드는 것: 수정·리메이크·틀니 버튼 안 보임, 임시 주문 삭제 불가, 임시 리메이크 미생성, obj·glb·iOS webm 다운로드만.
- 치과앱 관찰(범위 밖, 사용자에게 알림): 치과 네이티브 주문 상세는 RootNavigator에서 제외된 채 orderdetail_view를 보내지 않아 조회 이벤트가 빠진 것으로 보임.

**최종 방향(12/8 사용자 확인 — 앞으로 이 기준으로 진행)**
- 주문 상세 본문·모든 액션·간단한 팝업(미지원 안내 포함)은 앱 자체 구현. 보기만 하는 뷰어는 기존 방식(WebView 포함) 그대로. 주문 데이터를 바꾸는 덴트링크 웹 컴포넌트를 부분 WebView로 넣지 않는다(로그인 전달·브릿지·갱신·웹 앱 모드 코드 유지로 더 불안정).
- 앱 미리보기는 이미 대부분 네이티브: 이미지·PDF·동영상·STL·PLY. WebView로 남는 곳은 exocad 3D HTML 파일, AUTO 디자인 승인 외부 링크(앱 안에서 열기) 두 가지뿐. obj·glb는 앱 뷰어 미지원이라 다운로드만.
- (치과앱 정렬 전 집계) As-is/To-be: Parity 52행 중 47 네이티브(In 41·Adapt 6), Drop 4(사이드바·밀링·출력·링크톡 템플릿 상태 변경 — 모두 지금도 앱에서 안 되던 것), Defer 1(피드백, 웹도 API 대기). 줄어드는 것은 obj·glb 미리보기와 리메이크 임시본 생성(의도) 두 가지뿐. 달라지는 것은 디자인·속도·덴트링크 웹 비의존.
- 운영 주의: 이후 웹 주문 상세 변경 시 앱도 따로 맞춤(Parity 문서·노출 조건 Jest). 웹 DL-17717이 앱보다 먼저 나가면 기존 앱 WebView에 새 웹이 좁게 보임. 웹 앱 전용 코드는 앱 상용 확산 뒤 정리.
- 안정 개발: 위험도 순(상태 변경 시트 먼저 → 출고일·추가금·의사/담당자·취소/삭제·배송 → 표시 섹션), 치과앱 #376·기존 앱 컴포넌트 재사용, 웹 노출 조건 1:1 이식+Jest, 새 네이티브 모듈 없이 CodePush.
- 앱 전체 WebView 제거는 최종 목표지만 이번 작업 범위 밖. 앱 전체로는 헬프센터·결제수단(대체 가능), Eximbay 등록창(논외)·로컬 정책 HTML·위 뷰어(남음).
- 정본: 워크트리 docs/migration/order-detail.md 15절(As-is/To-be)과 9절(결정).

**범위(사용자 확정)**
- WebView 사용 기준(12/8 사용자): 주문 상세에서 대체 가능한 곳은 모두 앱 구현, 정말 대체할 수 없는 곳만 WebView 유지. 해당: exocad 3D 디자인 HTML 파일 보기(DesignConfirmFileListItem file:// WebView), AUTO 디자인 승인 외부 링크(approval.url, MediaPreviewModal) — 기존 컴포넌트 재사용, 외부 링크도 앱 안 WebView 유지. 덴트링크 웹 WebView는 주문 상세에 0. 이미지·PDF·동영상은 이미 네이티브. (Eximbay 등 주문 상세 밖은 논외)\n- 핵심 원칙(12/8): WebView가 하던 역할만 그대로 앱으로 옮긴다. 되던 것은 되게, 안 되던 것(모바일 미지원 안내)은 안 되게. 단 안내창 포함 모든 팝업·모달은 웹 화면을 열지 않고 앱 자체 구현(디자인시스템 Modal, 웹 문구를 앱 i18n ko/en·textRegistry에 추가 — 앱엔 미지원 문구 없음). 수정 버튼은 노출 조건 그대로 + 앱 미지원 Modal.
- 목표: WebView로 보이던 기공소 주문 상세 페이지(웹 주문 상세 한 장)를 앱 자체 화면으로 교체. 혼합·fallback 없음. 이후 주문 상세에서 WebView 안 씀.
- 표시뿐 아니라 그 페이지 안의 실제 액션 전부(상태 변경 7종, 취소, 임시 삭제, 의사·담당자, 출고일, 파일, 추가금, 메모, 타임라인, 추가 정보, 승인·CAD, 배송 조회) 개발. 권한·노출 조건 전부 이식.
- 원래 모바일 미지원(주문 수정·리메이크 작성 안내, 틀니·ISV 팝업)은 그대로 유지. 주문하기·주문 수정은 범위 아님(기공소앱엔 네이티브 OrderScreen 없음, 치과앱만 있음). 보류 Review Order는 DL-17535(웹 #5012·치과앱 #375) 별도.
- 제외: 출력물(스티커·주문서·QR·PDF), 밀링 의뢰. 보류: 기공소 피드백(API 없음, BE Leo).
- Amplitude는 가능한 것만 앱으로, 애매하면 제외 후 백로그. 웹의 앱 WebView 전용 코드도 정리(앱 상용 CodePush 확산 뒤 다음 웹 릴리즈 별도 PR).
- 테스트는 사용자가 직접(주문하기부터 전체). 에이전트는 개발 집중, 개발 완료 시 확인 체크리스트 제공.
- 디자인은 사용자가 알려줌(Figma Fq4EuqKyvylml1zHEancrn 109:13089, 기본 화면 1장, DL-17788 Mimi). 미확정 화면은 먼저 구현하지 않음.
- 공수: 에이전트 연속 작업·시안 확정·기존 API 전제로 목표 1주, 개발 약 4~5일 + 웹 정리 0.5~1일.

**열린 질문 결론(사용자 승인)**
- Q2 403: 기공소앱 fetcher.ts:169-187은 403(1018·2005·2004 외) 시 로그아웃. fetcher 수정 없이 노출 조건 가드 후에만 하위 API 호출. DEV에서 로그아웃 API 나오면 예외 코드 추가는 별도 승인.
- Q3 리메이크 요청: 앱 미지원 Modal만, 임시 리메이크 생성 안 함(웹은 useRemakeSelectCreate.tsx:108-124에서 생성하지만 그건 앱이 더 이상 열지 않는 웹 작성 페이지로 가기 위한 단계). 사용자 "안내창은 앱에서 만드는 게 맞다"로 유지 해석. remake_click 백로그.
- Q5 일괄 다운로드: 앱 기존 downloadFiles()(DentlinkWebView.tsx:695와 같은 함수).
- Q6 링크톡 템플릿: 앱 링크톡은 이미 네이티브(MessageTemplate.tsx:250, 294), 화면 이름 OrderDetailScreen 유지로 자동 연결. 상태 변경 창 바로 열기 안 넣음(LOD-037 Drop).
- Q7 날짜: 기공소앱 기존 user.countryCode 방식.
- Q9 웹 정리: 앱 상용 확산 후 다음 웹 릴리즈.
- Q10: 웹 #5012는 clinic/ 4파일뿐 → 겹침 없음. 기공소 보류 해제 = revisions(PENDING_ORDER→IN_PROGRESS).
- 남은 질문: Q1 시안 없는 화면·Q8 치식도 생략 이유(Mimi), Q4 Amplitude productType(데이터팀, 기본안은 치과앱 값).

**구현 메모**: 주문 상세에서 남는 WebView 연관: 결제 정책 이동은 기공소에서 실행 안 되던 코드(웹 예상 비용 패널이 serviceType !== LAB일 때만)라 대체 없음, MediaPreviewModal은 AUTO 디자인 승인 미리보기(LOD-022)에 그대로 사용(렌더러라 유지). 앱 전체 WebView 제외가 최종 목표지만 이번 작업은 주문 상세만 — 남는 것은 헬프센터·결제수단(바꿀 수 있음), Eximbay 등록창·로컬 정책 HTML·파일 미리보기(남음). 웹 상태 전환 mutation은 lab/src/lib/OrderDetailForm/useOrderDetailForm.ts, 노출 조건은 shared/ui/.../useOrderDetailTitleButtons.ts. 앱 서비스는 주문 조회·파일·승인 조회·링크톡·유저뿐이라 나머지 서비스/쿼리 신규(Api.ts는 생성 그대로). RootNavigator.tsx:187-200의 주문 상세 조회 이벤트 제외 복원. 기존 테스트 2개(OrderDetailScreen.test.tsx, deepLink.test.ts) 갱신. 네이티브 모듈 없음 예상 → CodePush. 치과앱 #376(src/features/orderDetail 32파일)과 docs/migration을 참고.

**다음 단계**: 사용자 구현 지시 대기 → Draft 행 승인 → 시안 확인 → 서비스·쿼리·노출 조건 계층부터(위험도 순). Mimi(Q1·Q8)·데이터팀(Q4) 답은 사용자 전달 대기. 상세 경위는 아래 12월 8일 절.

## 2026-12-08 · 기공소앱 DL-17718 파악·플래닝 (구현 전)

- 작업 위치: 전용 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-lab-app-dl-17718`, 브랜치 `feat/DL-17718`(`origin/main@7e58ef9`, upstream 없음, 제품 변경 없음). 원본 `dentlink-lab-app`(release/v1.1.0)은 건드리지 않았다.
- 앱 시안은 새 파일 [기공소 앱 라이브 · 주문 상세 디자인](https://www.figma.com/design/Fq4EuqKyvylml1zHEancrn/?node-id=109-13089)으로 옮겨졌다(웹 파일의 990:29364는 삭제됨). 12월 7일 Mimi 댓글 “주문 상세 앱은 여기서 작업 중”. 375×1535 기본 화면 1장뿐이다: 상단 카드(첫 주문·리메이크 배지, 주문번호, 환자명 >, 치과·의사(연필), 담당자·책임자, 상태 배지, 상태 변경 버튼), 배송 정보(달력 아이콘, PVS 픽업일·희망 배송일 요약, 타임라인 숨김), 제품 요약(치식도 없음, FDI), 주문 의사 정보(디자인 승인·메모·선호사항 세그먼트), 링크톡 FAB, 하단 바 5개(파일·추가금·메모·타임라인·추가 정보). 디자인 카드 [DL-17788](https://innovaid.atlassian.net/browse/DL-17788) Mimi 진행 중. 상위 DL-17321 fixVersion v1.97.0, 마감 12/21.
- 현재 앱 `OrderDetailScreen`은 웹 `/orders/{id}`를 WebView로 띄우고 링크톡 FAB만 네이티브다. 웹 DL-17717이 배포되면 앱 WebView에도 새 웹 화면이 좁은 폭으로 보인다. 앱 Api.ts에는 상세가 쓰는 API가 기공소 피드백을 빼고 모두 생성돼 있으나 앱 서비스는 주문 조회·링크톡·파일 업로드·승인 조회·언어 변경뿐이다. 상태 전환 7종·취소·삭제·출고일·배송 추적·메모·추가금·타임라인·담당자·의사·환자 케이스·선호사항·코드 등 서비스/쿼리를 새로 만든다. 웹 전용 동작(브라우저 인쇄·스티커/QR, 프록시 다운로드·ZIP, 새 탭, 웹 라우트 이동, 타임라인 HTML)은 앱 방식 결정이 필요하다. 네이티브 전환 시 RootNavigator의 주문 상세 조회 이벤트 제외를 복원하고, 딥링크 파라미터(tab, shipmentId/custom tracking-details, isCasePreferenceModalOpen)와 기존 테스트 2개를 함께 옮긴다.
- 예비 난이도 상, 1인 기준 대략 5~7주(시안 확정 전제, 출력 제외). 마감 12/21에 앱 전체는 어렵다고 판단했다. 착수 가능: 서비스·쿼리 계층, 시안에 있는 기본 화면 구조(라우트 미연결). 막힘: 하단 도구 5종·상태 변경·환자 패널·배송 상태별·리메이크/승인/CAD·피드백·출력·더보기·빈/오류 상태·영문 시안, 기공소 피드백 API(Leo).
- **사용자 결정(같은 날).** 목적은 주문 상세와 거기서 필요한 화면을 모두 앱 자체로 구현하고, 이 작업 이후 주문 상세 흐름에서 WebView를 완전히 없애는 것이다. 혼합 방식은 쓰지 않는다. 기본 화면은 정보 표시지만 웹 주문 상세의 실제 액션(상태 변경, 취소·삭제, 의사·담당자, 출고일, 추가금, 메모, 파일, 승인 요청·CAD, 리메이크·다음 단계 등)도 모두 개발한다. 지금은 플래닝만 한다.
- 이에 따른 범위: (A) 상세 본문과 시트·모달로 끝나는 액션, (B) 상세에서 이동하는 화면 — 주문 수정 위저드(PROFILE·PRODUCT·OPTION·ADDITIONAL·COMPLETE, 웹은 공용 주문 폼 UI 약 1.4만 줄 사용), 리메이크 작성(info·additional), 틀니 다음 단계 주문(OPTION부터), 디자인 확인(앱 designConfirm 대조), 출력(주문서·스티커·QR, 앱에 인쇄 라이브러리 없음 → 네이티브 추가 시 스토어 심사), (C) 링크톡 템플릿의 웹 URL·딥링크·알림 랜딩을 네이티브로 연결, 틀니·ISV ‘모바일 미지원’ 팝업 정책 재검토. (공수 정정) 처음 낸 A 5~7주·B 6~9주·합계 3~4개월은 보조 없는 개발자 기준이라 DEVELOPMENT_STYLE의 실제 1인+에이전트 기준에 어긋났다. 사용자 기준: 에이전트 연속 작업, 시안 전부 확정, 기존 API만 사용, 웹에 모든 레퍼런스 있음 → 목표 1주. 이에 맞춘 7일 계획: 1일 서비스·쿼리·골격·표시 섹션·딥링크, 2일 상태 변경·승인 업로드·CAD·취소/삭제·의사/담당자·출고일, 3일 하단 도구 5종·배송 추적·환자 패널·선호사항·리메이크 이력, 4~5일 주문 수정 위저드·리메이크 작성·다음 단계 주문, 6일 출력·링크톡 URL/알림 랜딩·틀니/ISV·ko/en, 7일 iOS·Android DEV 기기 검증과 수정. 1주 안의 위험은 주문 수정 위저드 규모, 출력의 네이티브 라이브러리(스토어 심사), 기존 API에 없는 기공소 피드백(이번 범위 제외 또는 BE 대기)이다. HelpCenter·결제(Eximbay) WebView는 주문 상세와 별개라 범위 확인 대상이다.
- **범위 최종 정리(같은 날 사용자).** 대상은 **주문 상세만**이다. 지금 WebView가 보여주던 주문 상세(앱 모드의 상세·파일·추가금·메모·타임라인 탭, 모달 액션, 다운로드·미디어 미리보기·운송장·디자인 확인 이동)를 새 시안대로 앱 자체 구현한다고 보면 된다. 주문 수정은 범위가 아니다. 스티커·주문서 출력·PDF 등 WebView에서도 안 되던 출력물은 제외한다. 확인 결과 웹의 주문 수정 폼(`OrderForm.tsx:166`)과 리메이크 작성(`remakes/[order_id]/info:243`)은 모바일에서 ‘모바일 미지원’ 안내만 띄우므로 지금 WebView에서도 동작하지 않는다. 앱에서는 해당 진입을 기존처럼 미지원 안내로 처리하는 것을 기본안으로 둔다(틀니·ISV 팝업과 같은 방식). 위 B 범위와 7일 계획은 이 정리로 대체되며, 남은 계획은 서비스·표시 → 액션 → 하단 도구·배송·환자·리메이크 이력 → 링크 연결·번역 → 양 OS 검증의 약 4~5일이다. 기공소 피드백은 기존 API가 없어 제외한다.
- **‘주문 수정’ 정의 보충.** 제외한 것은 타이틀의 ‘수정’ 버튼이 여는 별도 페이지(일반 `/orders/{id}/additional`, DRAFT는 해당 단계, 리메이크는 `/remakes/{id}/info`)다. 기공소에서 이 버튼은 DRAFT·NEW·IN_PROGRESS·OAP에서 보이고 PENDING_ORDER에서는 비활성이다(master `useOrderDetailTitleButtons.ts:83-95`). 보류 주문의 ‘수정하기’를 뜻한 것은 아니며, 보류 해제(`/revisions`)는 상태 변경 모달 안이라 범위에 들어간다. 타이틀 영역의 상태 변경·취소·삭제·의사 변경(연필) 등 페이지 안 모달 액션도 범위다. 웹 코드상 이동한 수정 페이지는 모바일 UA에서 미지원 안내를 띄우지만(`OrderForm.tsx:166`) 앱 기기에서 직접 확인하지는 않았다. 사용자는 WebView에서 타이틀 수정이 된다고 알고 있어 확인이 필요하다.
- **주문 수정 범위 확정.** 사용자가 보류 관련은 별도 작업(웹 [#5012](https://github.com/Innvoaid/dentlink-client/pull/5012)·치과앱 [#375](https://github.com/Innvoaid/dentlink-app/pull/375), DL-17535)이 있다고 알려 줬다. 두 PR 모두 치과앱의 Review Order·네이티브 OrderScreen 연결이다. 기공소앱에는 네이티브 주문하기·주문 수정 화면이 없다(`src/features/*/screens`·내비게이션 타입에 OrderScreen 없음). 사용자 기준에 따라 주문 수정·주문하기는 이번 범위에서 제외한다. 목표는 WebView로 보이던 기공소 주문 상세 페이지의 대체다.
- **구현 원칙 확정(사용자).** 기공소앱은 원래 모바일에서 지원하지 않던 동작(주문 수정·리메이크 작성의 ‘모바일 미지원’ 안내, 틀니·ISV 팝업 등)을 모두 그대로 유지하고, 오로지 WebView가 있던 곳만 앱 자체 화면으로 대체한다. 이번 대상은 `OrderDetailScreen`의 WebView다. 네이티브에서는 수정 버튼 등에서 지금 사용자가 보던 것과 같은 미지원 안내를 띄운다. 리메이크 요청은 현재 웹이 임시 리메이크를 만든 뒤 미지원 화면을 보여주므로, 같은 API 호출까지 유지할지는 구현 때 확인한다. HelpCenter·결제(Eximbay) WebView는 주문 상세가 아니라 이번 대상에서 제외했다.
- **12월 8일 사용자 결정 추가(아직 플래닝).** ① 디자인은 나오면 사용자가 알려준다. 지금은 문제 사전 파악·플래닝이 목적이다. ② Amplitude는 가능하면 앱으로 옮기고, 안 되거나 애매하면 제외한 뒤 작업 후 백로그로 남긴다. ③ 테스트는 사용자가 직접 한다(주문하기부터 전체). 에이전트는 개발에 집중하고 확인 체크리스트만 준다. ④ 주문 상세의 권한·노출 조건은 모두 이식한다. ⑤ WebView 제거와 함께 웹에서도 앱 WebView 전용 코드를 정리한다.
- **사전 파악 결과.** (a) 선례: 치과앱이 같은 전환을 했다. DL-17175 #341(11/13) → 롤백 #352(11/17) → #376(12/7, Joy, 2.2.6 CodePush)로 `src/features/orderDetail` 32파일을 네이티브로 바꿨다. `docs/migration/README.md`·`_TEMPLATE.md`·`order-detail.md`의 Parity Matrix(행별 웹 근거·처리 In/Drop/Defer·API·이벤트·브릿지 대체·Open Questions)를 기공소앱에도 같은 방식으로 쓰는 것을 제안한다. 치과의 결정(WebView fallback 없음, 미지원 진입은 팝업 유지, Amplitude는 웹과 같은 이름으로 1회·`productType` "Web" 유지·데이터팀 확인, 타임라인 HTML은 b·strong·br만 반영)과 바텀시트·트래킹·케이스 주문·선호사항 컴포넌트를 참고·이식한다. (b) 위험: 기공소앱 `fetcher.ts:169-187`은 403에서 1018(GET 주문 상세)·2005·2004 외에는 토큰 만료 처리로 로그아웃시킨다. WebView에서는 웹이 처리하던 하위 API 403(다른 기공소·권한 제한 주문의 타임라인·배송·메모·추가금 등)이 네이티브에선 로그아웃으로 이어질 수 있어, 호출 전 노출 조건 가드와 API별 403 코드 확인이 필요하다(치과는 fetcher를 바꾸지 않았다). (c) 웹 정리 후보: `lab/src/pages/orders/[order_id]/index.tsx`의 `isDentlinkApp`·RN 메시지(ORDER_DETAIL_ACCESS·NAVIGATION·openTrackingDetails), `lib/Order/useOrderDetail.ts`의 앱 기본 탭, 주문 상세 경로에서만 쓰는 `MemoTab`·`OrderTimelineList`·`useFileMultipleDownload`의 RN 분기. 치과앱도 네이티브가 됐으므로 `shared/ui/src/OrderDetailUI`의 앱 모드 분기(OrderDetailBoxTitleMobile·OrderDetailButtonsMobile 등 20파일)도 양쪽 앱 사용처를 확인한 뒤 정리 대상이다. `auth/redirect`·`help`·결제는 다른 WebView가 쓰므로 유지한다.
- 남은 결정은 위 원칙으로 정리됐다(출력물 제외, 미지원 유지, 주문 상세 WebView만 대체). 구현은 사용자 지시 후 시작한다.
- **Parity 문서 작성(12/8, 사용자 “문서부터 작성”).** 치과앱 `docs/migration/` 형식 그대로 기공소앱 워크트리에 `docs/migration/README.md`(운영 규칙, 규칙 13: fallback 없이 교체)·`_TEMPLATE.md`·`order-detail.md`를 만들었다. `order-detail.md`는 웹 `feat/DL-17717@47e467915`·앱 `origin/main@7e58ef9` 기준으로 LOD-001~091 행(전부 Draft)에 웹 근거 path:line·처리(In/Adapt/Drop/Defer)·앱 위치·API(Api.ts 줄)를 달았고, 화면 상태·권한(다른 기공소, canPerformOrderActions, SHARED, INTERNAL, priceView, 403 로그아웃)·API 계약·Amplitude·브릿지 대체·플랫폼 차이 결정·배포(CodePush, fallback 없음, 웹 정리는 앱 배포 확산 뒤)·검증·Open Questions Q1~Q10·웹 정리 후보를 담았다. 확인 중 상태 전환 mutation이 `lab/src/lib/OrderDetailForm/useOrderDetailForm.ts`에 있고, 기공소의 보류 해제가 `revisions`(PENDING_ORDER→IN_PROGRESS)임을 확인해 반영했다. 제품 repo는 미커밋(`docs/` untracked), 행 승인과 구현 지시 대기.
- **열린 질문 결론(12/8 사용자 승인, 다른 사람 답이 필요한 것 제외).** Q2 403: fetcher 수정 없이 노출 조건 가드 후에만 하위 API 호출, DEV에서 로그아웃되는 API가 나오면 예외 코드 추가를 별도 승인. Q3 리메이크 요청: 미지원 안내만, 임시 리메이크 생성 안 함(웹은 `useRemakeSelectCreate.tsx:108-124`에서 생성 후 모바일 미지원 페이지로 이동), `remake_click`은 백로그. Q5 일괄 다운로드: 지금 WebView가 쓰는 앱 `downloadFiles()`(`DentlinkWebView.tsx:695`) 그대로. Q6 링크톡 템플릿: 앱 링크톡이 이미 네이티브(`MessageTemplate.tsx:250, 294`)라 추가 매핑 없음, 상태 변경 창 바로 열기 안 넣음(LOD-037 Drop). Q7 날짜: 기공소앱 기존 `user.countryCode` 방식. Q9 웹 정리 PR: 앱 상용 CodePush 확산 뒤 다음 웹 릴리즈. Q10: 웹 #5012는 `clinic/` 4파일뿐이라 겹침 없음, 기공소 보류 해제는 revisions. 남은 질문: Q1 시안 공백·Q8 치식도(Mimi), Q4 productType(데이터팀). Parity 문서 반영, 제품 repo 미커밋.

## 2026-12-08 · 최신 Figma 댓글 반영 후 대기

현재 확정된 웹 작업은 모두 푸시했다. Frankie가 피드백 API 준비를 알려주면 웹의 실데이터·읽음 연동을, 기공소앱 후속 시안을 알려주면 해당 시안 검토를 재개한다. PR과 통합 QA는 별도 착수 전이다.

- 웹 `feat/DL-17717`의 본문·치식도 `99b23a581`, 피드백 `47e467915`까지 저장했다. [제품 커밋](https://github.com/Innvoaid/dentlink-client/commit/47e467915e0e9755f9cff8a46ea2391c7955e39a)
- 본문을 레일 옆 가용 영역에서 가운데에 배치하고 최대 1,300px, 좌우 최소 30px로 제한했다. 두 열의 배송·링크톡은 기존 400px, 링크톡 높이는 760~1,020px 정책을 유지한다. 치식도는 기존 TeethLayer 스케일을 유지하고 배경만 레일 상태와 독립적으로 255~420px 안에서 조절한다. 컴포넌트 레이어 자체에는 247~400px가 남았으나 새 안내가 255~420px를 명시한다. [본문](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1154-32748#2038059495) · [치식도](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-55197#2038062658)
- 같은 기공소·카테고리·의사의 연관 피드백은 최근 작성일 기준 최대 세 주문, 주문별 의견은 전부 표시한다. 현재 피드백이 있는 리메이크는 취소 등 상태에서도 펼쳐 보여준다. 연관 주문 번호는 카드마다 새 탭으로 열린다. 읽지 않은 등록·수정은 모두 NEW, 다시 접은 뒤에는 날짜 옆 수정 이력이 남는다. 좁은 폭에서는 키워드 단위로 줄바꿈한다. [정책](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-33922) · [취소 리메이크](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=698-32431#2036740309)
- 디자인과 안내의 차이. 최신 카드 그림의 오른쪽에 NEW를 두고 회색 일시 옆에 ‘· 수정됨’을 썼다. 안내의 ‘왼쪽’ 및 괄호 예시와 다르다. 펼친 연관 카드에는 시안에 있는 주문 링크를 넣고, 독립 섹션의 의사 안내는 한 번 표시한다. 새 UI는 DLOS 배지와 기존 공용 아이콘을 사용했다. [실제 카드](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1007-31873) · [좁은 폭](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1164-30252)
- 실제 로컬 주문 상세에 모의 응답을 연결했다. 2,200px 창에서 본문 1,300px·좌우 여백 각 81px, 1,455px 창에서 양쪽 30px·배송 열 400px·치식도 255px, 900px 창에서 한 열·치식도 420px였다. 세 경우 내부 치식 레이어 크기는 같았다. 취소 리메이크의 현재 피드백, 수정·신규 NEW와 새 탭, 재개폐 후 수정 날짜 유지를 확인했다. 주문 상세 테스트 29개 및 변경 파일 lint 통과.
- 웹 후속은 기공소 피드백 API와 서버 읽음 연결. 작성·수정 알림은 관리자·치과 작성 시 발생한다고 확인했고, 연관 목록 동기화로 별도 알림을 생성하지 않는다. 기공소앱 세부 시안·착수와 실주문 통합 QA는 별도 대기다.

## 2026-12-07 · 웹 커밋·푸시 후 브레이크포인트

- 기공소 웹 `feat/DL-17717`에 배송 이력 및 최신 발급 출고 조회 `d8c15d885`, 현재·연관 피드백 화면 `05d63f203`, 링크톡 날짜 줄바꿈 `ebb19a802`를 푸시했다. 로컬과 원격 HEAD 일치, 작업 트리 깨끗함. PR 생성 전에서 중단했다. [웹 저장 지점](https://github.com/Innvoaid/dentlink-client/commit/ebb19a802d0f2adf83fb8ca54ea8f1e1615c7f81)
- 주문 상세 테스트 27개 및 Clinic·Lab·Admin 타입 검사 통과. 변경 파일 ESLint 오류 0건, 기존 경고 2건. 푸시 훅에서 기존 lint 경고가 나왔고 Admin DLOS 가드와 공용 커버리지 검사까지 통과했다.
- **웹 후속.** 새 피드백 API로 실제 목록, 작성·수정 시각, 서버 읽음을 연결한다. 그전에는 실데이터가 없는 주문에서 피드백 영역을 숨긴다. 연관 피드백 정책 및 주문 번호 새 탭 여부는 이미 올라간 Figma 문의에 답변이 오면 반영한다. 배송 관련 추가 질문은 없다.
- **기공소앱 DL-17718.** 375×812 기본 시안은 확인했다. 상태별 패널·파일·출력 세부 시안과 구현 승인 후 별도 기공소앱 저장소에서 iOS·Android 주문 상세를 자체 구현한다. 웹에 대응하는 기능을 챙기고 치과가 사용하는 공용 WebView 경로를 보존한다.
- **통합 QA.** 실제 주문의 배송일 저장, 파일 업로드, 역할별 승인·거절, 실물 출력과 피드백 연동 후 재진입·기기 간 읽음 동기화를 확인한다.
- **대기 및 재개.** Frankie가 피드백 API 또는 기공소앱 후속 시안 준비를 알려주면 해당 범위부터 재개한다. 통합 QA는 미착수다. 대기 중 추가 구현·리팩토링·전수조사나 정기 확인은 필요하지 않다. PR 준비 시 브랜치 누적 변경 중 공용 DLOS·링크톡·주문 상세가 기존 치과 흐름에 미치는 영향과 E2E를 집중 검토한다. 앱은 별도 착수 지시에 따른다.

## 2026-12-07 · 배송 카드 글자 크기 반영 및 피드백 대기

- 15:39 Frankie가 상단 클릭 시 최근 배송을 연다고 전달했고 15:40 Mimi가 동의했다. 직전 구현과 일치한다. [댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-63239#2036459272)
- 배송 글자 두 건을 로컬 웹에 미커밋 반영했다. 모의 주문에서 검토 중 픽업·희망 배송 날짜 값 14px, 펼친 PVS 픽업일 행의 배송 조회 13px, 상단 조회와 트럭 아이콘 14px를 실측했다. 픽업 링크로 해당 픽업 운송장 상세가 열렸다. 주문 상세 테스트 27개, Lab 타입 검사와 변경 파일 ESLint 통과. [날짜](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=958-29558#2036390979) · [조회 글자](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=958-29558#2036391258)
- 연관 피드백 정책에 Yoonie·Leo의 검토를 요청했고, 주문 번호 클릭 시 새 창 여부는 Yoonie 답변 대기다. 현재 웹 구현은 새 탭이다. 안내에는 동일 기공소·카테고리·의사, 작성일 최신순 전체, 새 주문 출고 전까지 동기화, 별도 알림 없음과 작성·수정 시각 분리 저장 확인이 적혀 있다. [정책 검토](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-33922#2036368838) · [새 창 문의](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-33922#2036377194)

## 2026-12-07 · 최신 출고 운송장 선택 확정

- 사용자가 상단 조회 대상을 주문의 최신 발급 출고 한 건으로 확정했다. 회차별 대표 ID에 관한 이전 대기 건은 종료한다. 디자이너 공유는 사용자가 맡는다.
- 로컬 `feat/DL-17717`에 미커밋 반영했다. 더 최근의 픽업·미발급 출고를 건너뛰며, 다음 출고가 발급되면 상단에서 그 건을 연다. 이전 운송장은 이력 카드에서 계속 조회할 수 있다.
- 로컬 모의 리메이크 주문에서 픽업 100번, 출고 99번 생성 중일 때 상단은 95번 운송장을 열었다. 99번 발급 후 상단은 99번을, 이력 카드는 95번을 열었다. Lab 타입·변경 파일 ESLint·주문 상세 Jest 27개 통과. 웹의 남은 외부 의존성은 피드백 실데이터 및 읽음 연동이다.

## 2026-12-07 · 링크톡 날짜, 이전 배송 이력, 웹 피드백 UI

- 제품은 기존 `feat/DL-17717` 워크트리의 미커밋 변경이다. 원격 제품 브랜치는 `7a5f3b252`다.
- 열린 Chrome의 같은 주문에서 기존 DEV 날짜 구분선은 53px 한 줄, 수정 전 로컬은 20px 네 줄이었다. 주문 상세 오른쪽 열까지 상속된 `overflow-wrap: anywhere`가 날짜의 최소 폭을 줄였다. 오른쪽 열을 기존 줄바꿈 규칙으로 복원한 뒤 로컬도 53px 한 줄이었다. 링크톡 공용 날짜 컴포넌트·DLDS Typography·소속 국가별 날짜 형식은 그대로다.
- 배송 일정을 펼친 뒤 ‘이전 배송 조회 (n)’로 모든 이력 카드를 함께 열고 닫는다. 기존 조회 순서와 운송장별 클릭 동작을 유지했다. 단건으로 식별된 현재 출고는 이력에서 제외한다. 리메이크나 여러 출고 건에서 현재 건이 불명확하면 요약 링크 대상을 추정하지 않고 목록에서 선택한다. 회차 표시는 없다. [시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=985-29974)
- 웹 피드백은 완료 주문의 현재 피드백, 연관 주문 피드백, Good·Bad·키워드·두 줄 코멘트·첨부·업데이트 배지를 구현했다. 연관 항목은 검토 중에 기본 펼침이다. 데이터가 없으면 영역을 숨긴다. DLOS Card·Badge·Modal·IconButton에 주문별 UI를 조합했다. 사진은 기존 주문 파일 뷰어와 같은 10% 단위, 10~200%로 설정했다. [완료 주문](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-100948) · [연관 피드백](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-75519) · [배지 안내](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-33925)
- 검증은 임시 모의 응답을 연결한 로컬 주문 상세에서 했다. 배송 5건 모두 표시·접기 → 일정 펼침 유지, 다섯째 운송장 번호 일치, 검토·완료·빈 상태, 긴 코멘트 42px → 전체, 사진 6장 중 다섯째 열기·앞뒤 이동·확대와 배율 초기화, 열람 후 접을 때 배지 해제를 확인했다. 원본 사진 다운로드 호출은 컴포넌트 테스트에서 확인했다. 이번에 추가한 임시 모의 주문·데이터는 제품에 포함하지 않았다.
- 다음은 기공소 피드백 API에 표시 데이터를 연결하고 서버 기준의 신규·수정·열람 상태를 맞추는 일이다. 현재 배지 해제는 열린 화면에서만 유지된다. 재진입·기기 간 읽음 상태는 연동 후 확인한다. 복수 출고의 대표 운송장 선정 기준이 확정되면 상단 요약 링크를 보완한다. 기공소앱과 실주문 통합 QA는 별도 범위다.
- **상단 배송 조회 근거 확인.** 개편 전에는 추적 배열을 그대로 슬라이더로 보여주고 선택 카드별 ID(페덱스는 외부 링크)를 열었다. 백엔드 develop `6bea0950b`의 기공소 목록 조회는 주문 ID로 전체 회차를 조회해 배송 ID 내림차순으로 반환한다. 추적 코드가 있는 항목만 노출하고 배송별 회차는 응답에서 제외한다. 원주문의 단일 출고는 식별 가능하나 리메이크에서는 첫 출고가 이전 회차일 수 있다. 백엔드에 상세 회차는 이미 저장되어 있다. 현재 회차를 사용하는 관리자 최신 조회는 기공소용이 아니며 픽업·출고 방향을 구분하는 동일 정책도 아니다. UX 목표는 현재 출고이며, 남은 것은 해당 배송 ID 식별이다. [목록 조회](https://github.com/Innvoaid/dentlink-backend/blob/6bea0950b0e8bb36694f4f75f6bc9bba69391084/src/main/java/com/innovaid/dentlink/shipment/adapter/out/persistence/ShipmentRepositoryImpl.java#L182) · [기공소 응답](https://github.com/Innvoaid/dentlink-backend/blob/6bea0950b0e8bb36694f4f75f6bc9bba69391084/src/main/java/com/innovaid/dentlink/shipment/adapter/in/web/dto/v2/ShipmentTrackingListDto.java#L12)

## 2026-12-07 · 출고 운송장 발급 직후 조회와 시안 후속 반영

- `feat/DL-17717`에 배송 요약, 치료 계획 만료, 환자 패널 개폐 시 본문 이동 수정을 함께 푸시했다. [제품 커밋](https://github.com/Innvoaid/dentlink-client/commit/7a5f3b252d3b52e50b32fdfc6e7e59c569965127)
- 운송장 발급 전 요약은 출고 예정일과 남은 일수·경과 일수 및 날짜를 표시한다. 현재 출고 건이 식별되면 발급 직후 배송 조회, 실제 출고 후 배송 중, 배송 완료 후 배송 완료로 추적 상세를 연다. 생성 중, 픽업, 리메이크·복수 건은 현재 출고로 임의 연결하지 않는다. [댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=958-29558#2036317567)
- DLOS 버튼에 Figma 원본 달력 아이콘을 연결했다. 로컬 실측은 버튼 22px, 달력 18px, 요약 글자·트럭 14px였다. [치수 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=958-29558#2036319869)
- 실제 로컬 주문 상세 라우트에 모의 API를 연결했다. 제작 중 동일 주문에서 출고 예정일·2일 남음 → 운송장 발급 후 배송 조회 → 해당 운송장 모달을 확인했다. 만료·거절·배송 완료, 달력 열기도 확인했다. Lab 주문 상세 테스트 21개와 공용 아이콘 테스트 2개 통과. 한·영 치료 계획 만료 및 일수 번역 확인.
- 남은 웹 개발은 이전 배송 조회와 피드백이다. 먼저 현재 배송과 이전 배송을 구분할 기준을 논의한다. 피드백 UI는 나온 시안대로 진행하고 새 API·디자인 변경 시 보완한다. 통합 QA와 별도 기공소앱의 세부 시안·구현 승인 대기는 별도로 기록한다.

## 2026-12-07 · 환자 정보 패널 개폐 시 본문 이동 수정

- Frankie가 수정된 환자 패널을 직접 확인했다. 기존 날짜 정책을 유지한다고 확인했다. 개편 전후 코드를 대조해 주문 상세·링크톡 날짜 구분선의 기준이 선택된 소속 기공소 국가임을 확인했다. 개발 가이드의 ‘직원별’ 표현을 정정하고 디자이너 질문에서 제외했다. 배송 요약 노출도 12:02 KST Frankie의 [Figma 댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-63239#2036305489)로 확정됐다. 출고 전에는 출고 예정일이 있을 때만 표시하고 SHIPPING부터 숨긴다.
- 1920px 너비의 사용자 Chrome에서 재현했다. 환자 패널이 배경 스크롤을 잠그면 15px 스크롤바가 사라져 주문 상세 가용 폭이 1,657 → 1,672px로 늘었다. 1,670px 경계를 넘으면서 400px 레일 패널이 자동으로 열리고 본문은 1,582 → 1,197px로 줄었다.
- 기공소 웹 주문 상세 화면에만 문서 스크롤바 자리를 확보했다. 패널의 배경 스크롤 잠금과 레일 자동 개폐 기준을 유지한다. 전용 워크트리 `feat/DL-17717`의 `lab/src/components/OrderDetail/LabOrderDetail.tsx`에 로컬 미커밋이다. 원격은 `88f0de0a4`다.
- 같은 주문·같은 창에서 패널을 열기 전 / 열린 동안 / 닫은 뒤를 실측했다. 레일 닫힘은 세 상태 모두 본문 폭 1,582px, 링크톡 x=1,400px, 레일 x=1,830px였다. 레일 펼침은 본문 폭 1,182px, 링크톡 x=1,000px, 레일 x=1,430px였다. 각 요소의 y좌표도 동일했다. 창은 타임라인 선택·레일 닫힘으로 복원했다. Lab 타입 검사와 환자 패널·DLOS 레일·스크롤 잠금 테스트 6건이 통과했다.

## 2026-12-07 · 새 댓글과 배송 v2 반영

- 12월 4일 점검 뒤 새 원글 2개와 답글 1개를 확인했다. 환자 정보 버튼·패널, 링크톡 최소 760px·최대 1,020px를 반영했다. 회차 첨부 배너 → 해당 회차 파일 레일은 기존 커밋에 있다. [환자 정보](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=955-77090#2036230096) · [링크톡](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=846-27631)
- 12월 6일자 배송 v2에서 조회용 DLOS 달력·범례, 출고일 편집 진입, 일정 행·단건 추적을 반영했다. 원주문 이력만 있는 단건은 요약에서, 리메이크·여러 운송장은 기존 개별 경로에서 조회한다. [배송 v2](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=985-29812)
- 로컬 3005에서 전용 로그인 세션으로 실제 DEV 목록 → 상세 → 환자 패널(500px), 일정 달력(280px), Esc 닫기 확인. 창 너비 1920·1440·980px에서 링크톡 실측 874·874·840px, CSS 상·하한 1,020·760px 확인. 980px에서 달력 포인터 접근도 확인했다. 실제 한글 환자 버튼은 68×22px(내용 18px)였다. 제작 중 모의 응답에서 출고 예정일 옆 연필을 눌러 기존 편집 창이 열리고 가려지지 않는 것을 확인했다. Lab 주문 상세 Jest 20건, DLOS 달력 Vitest 26건과 DLOS·웹 3개 서비스 타입 검사를 통과했다. 실제 배송일 저장·역할별 승인 왕복·실물 출력은 별도 QA다.
- 제품은 `feat/DL-17717`에 푸시했다. [환자·배송·링크톡](https://github.com/Innvoaid/dentlink-client/commit/a18ea4221b116c9ea2cb18b6eeb87ed8e0c83a78) · [원주문 이력 회귀 보완](https://github.com/Innvoaid/dentlink-client/commit/38dc67180b2acb358e76918882aca275f70e056e) · [최종 HEAD · 버튼 실측 보정](https://github.com/Innvoaid/dentlink-client/commit/88f0de0a41c63d2438de0fbdc8e079aaf869e036)
- 다음 시작점은 BE의 회차별 운송장 구분이다. 회색 치료 계획 배너의 만료 문구는 12:13 KST Mimi의 댓글과 함께 수정된 원본에서 확인해 질문을 종료했다. 제품의 ‘만료’를 ‘치료 계획이 만료되었습니다.’로 반영하는 것이 남았다. 중복 PVS와 환자 정보 레일 제안은 메모로 두고 현행 시안을 따른다. 피드백 정책/API는 대기다. 시안에는 앱 기본 화면이 생겼다. 하단 도구의 상태별 설계와 native 구현 승인을 따로 확인한다. DLOS 확장·FE 선택·현재 적용 기준은 [개발 가이드](dentlink-lab-order-detail-development-guide.md) 맨 위에 있다.

## 2026-12-04 후속 확정 · 리메이크 첨부 배너

- Frankie가 디자이너 전달 목록 1번을 확정했다. 이력의 첨부 건수를 누르면 해당 회차 파일 레일을 연다. 이력 회차만 선택하면 레일은 그대로이며, 파일 메뉴 일반 진입은 현재 회차로 시작한다. [시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=891-51216)
- 기공소 웹 이력 카드의 첨부 목록을 시안의 건수 배너로 교체했다. 다른 도구에서 열기, 닫힌 파일 레일 다시 열기, 열린 레일의 회차 전환을 지원한다. 주문 파일과 이력에만 있는 첨부를 회차별로 함께 제공한다. [제품 커밋](https://github.com/Innvoaid/dentlink-client/commit/afb22178bf47e5b9beb037b17e41e5a7a0b7b017)
- 컴포넌트 테스트에서 세 진입 상태, 빈 회차 기본값, 수동 전환, 파일 중복·누락과 배너 여백·아이콘 크기를 확인했다. DLOS 레일 회귀와 타입 검사도 통과했다. 이번 변경의 실제 DEV 브라우저 검증은 별도로 남는다.
- 디자이너 전달 목록에는 치료 계획 만료 문구, 환자 정보 레일, 중복 PVS 운송장 표시 세 가지가 남았다. [웹 Jira 진행 기록](https://innovaid.atlassian.net/browse/DL-17717?focusedCommentId=45497)

## 2026-12-04 마감 · Figma와 Jira 재점검

- Figma 주문 상세 원글 26개·답글 19개와 페이지 레이어 목록을 이전 점검과 대조했다. 새 댓글은 없었다. 리메이크 첨부 건수 배너에는 클릭 목적지가 없고, 회색 만료·빨간 거절 변형의 본문은 같은 거절 문구다. 환자 정보·중복 PVS는 제안·재검토 단계다. 결정이 필요한 질문과 현재 웹 동작을 [개발 가이드](dentlink-lab-order-detail-development-guide.md) 첫 표에 모았다.
- 관련 VOC [DL-17362](https://innovaid.atlassian.net/browse/DL-17362)는 주문 내비게이션바 기본 표시 요청으로, 이번 개선에 필수로 포함할 필요가 없다는 PM 댓글을 확인했다. 적용 중인 환자 케이스·레일의 기본 개폐 정책을 변경할 근거는 없다.
- [웹 진행 중](https://innovaid.atlassian.net/browse/DL-17717?focusedCommentId=45497)에는 브랜치의 기능·검증·잔여 QA를, [앱 해야 할 일](https://innovaid.atlassian.net/browse/DL-17718?focusedCommentId=45498)에는 자체 구현 범위·시안 대기를 기록하고 양쪽 등록을 확인했다.
- 제품은 원격과 같은 `bd4acf827`, 작업 트리는 깨끗하고 열린 PR은 없다. 이번 정리에서 추가한 UX 결정은 없다. 다음은 테스트 주문·역할별 계정·프린터를 이용한 통합 QA 또는 디자인 답변·피드백 계약·기공소앱 시안 수신에 따른 후속 작업이다.

## 2026-12-04 로컬 동작 검증 완료 · 대기

- `feat/DL-17717`의 [bd4acf827](https://github.com/Innvoaid/dentlink-client/commit/bd4acf827b0ea144e072117c121b544ee756e704)를 푸시했고 원격 SHA 일치와 깨끗한 작업 트리를 확인했다. 직전 제품 구현은 `d3da49af7`이고 이번 커밋은 원주문에만 파일이 있을 때 현재 회차 기본 선택과 수동 전환을 지키는 Jest 테스트 1건이다.
- 실제 DEV 주문 목록 → 상세 진입에 성공했다. 인앱 브라우저는 로그인 화면까지, 인증된 별도 Chromium 세션은 같은 3731의 실제 상세와 회차·권한별 모의 응답 동작까지 확인했다. 파일 회차·빈 상태·선택 해제, 달력 색상·편집/조회 권한, 리메이크 이력의 승인·코멘트·첨부 미리보기·CAD 다운로드/등록 창이 통과했다. 서버 쓰기 없이 검증했고 검증용 개발 서버를 종료했다. 상세 결과는 [개발 가이드](dentlink-lab-order-detail-development-guide.md)에 있다.
- 회귀 테스트 통과. 커밋·푸시 훅의 세 웹 타입 검사, ESLint(오류 0, 경고 있음), 관리자 DLOS 가드 테스트 9건, 공용 테스트 207건 및 커버리지 비교 통과.
- **남은 일**은 실주문 저장·실제 승인 왕복·실물 출력과 디자이너/PM 결정(첨부 배너 목적지, 치료 계획 만료 문구, 환자 정보 레일, 중복 PVS), 피드백 API와 앱 시안이다. 이번에 추가한 UX 정책은 없다. PR·배포는 별도 지시를 기다린다.

## 2026-12-04 로컬 검증 전 코드·문서 저장

- 기공소 웹 주문 상세의 누적 변경 77개 파일을 [d3da49af7](https://github.com/Innvoaid/dentlink-client/commit/d3da49af79b166fc370313df10dd3c6f7f68f791)에 저장했다. `feat/DL-17717`과 원격 브랜치의 SHA 일치, 작업 트리 깨끗함, 열린 PR 없음까지 확인했다. 작업 경로는 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`다.
- 커밋·푸시 훅에서 치과·기공소·관리자 웹 타입 검사, 세 서비스 ESLint(오류 0, 경고 있음), 관리자 DLOS 가드, 공용 config와 hook 테스트 207개 및 커버리지 비교가 통과했다. 이 워크트리에 빠져 있던 Husky 보조 파일은 저장소 prepare로 설치하고, 무시되는 커버리지 비교 파일은 같은 기준 커밋의 메인 체크아웃에서 계승했다.
- **다음 시작점은 로컬 브라우저 검증**이다. 원주문·현재/빈 회차 및 수동 전환 → 배송 달력 색상·편집 가능/조회 전용 → 리메이크 회차별 승인·코멘트·첨부·CAD 다운로드/등록 진입 순으로 확인한다. 이전 상세 화면 로딩이 시간 초과됐고, 이번 저장 시 브라우저 QA는 재개하지 않았다. 이전에 통과한 관련 Jest 30개와 별개다.
- **확인 대기**. 리메이크 첨부 배너의 클릭 목적지, 회색 치료 계획 상태의 문구, 환자 정보 레일 제안과 PVS 중복 정책, 피드백 API·기공소 앱 시안. 실데이터 파일 저장·권한별 승인 왕복·실물 출력도 별도 QA다. 구체적 근거와 FE 판단은 [개발 가이드](dentlink-lab-order-detail-development-guide.md)에 있다.

## 2026-12-04 커밋 전 중단 당시 기록

- 사용자가 로컬 속도 저하로 정지를 요청했다. 제품은 기존 워크트리의 `feat/DL-17717`, HEAD `63be5b99e`, 미커밋·미스테이징이다.
- 저장한 코드와 Figma 근거는 [개발 가이드 후속 구현](dentlink-lab-order-detail-development-guide.md#12월-4일-후속-구현--파일-회차-달력-리메이크-이력)에 있다. 파일 패널의 현재 회차 기본값, 달력 cool 700, 웹 전용 리메이크 카드·승인 상세·CAD 순서와 DLOS Primary 회차 칩을 반영했다.
- 통과한 검사: Lab·DLOS TypeScript, 관련 Jest 7개 스위트 30개, 포맷·차이 검사. 브라우저에서 DEV 주문 목록까지 접근했다. 상세 라우트는 3731에서 HTTP 200을 받았으나 실제 상세 DOM 대기 중 시간 초과로 검증 스크립트가 모의 시나리오 전에 멈췄다. 이번 변경의 클릭·표시·저장 동작에 대해 통과 판정하지 않는다. 이번 QA 3731은 종료, 기존 사용자 서버 3005는 유지.
- **재개 시** 최신 파일·빈 회차·원주문 기본값과 수동 전환, 배송 달력 색·편집 가능/조회 전용, 이력의 회차별 담당자·승인 진입·코멘트 펼침·첨부 접근·CAD 다운로드/첨부 진입을 로컬에서 확인한다. 임시 검증 시나리오는 `dl17717-round.CvDnhMj4/verify.cjs`에 있다. 저사양 상황에서는 타입 검사와 개발 서버 컴파일을 동시에 돌리지 않는다.
- 첨부 개수 배너의 목적지, 회색 치료 계획 문구 등 가이드의 미정 항목은 확인 전 대기한다. 신규 FE 판단은 좁은 카드 라벨 최대 40%이고, 이력 기본 최신 회차와 단일 회차 칩 생략은 기존 동작이다.

## 2026-12-04 오후 Figma 업데이트 확인

[최신 댓글, 핀과 코드 대조](dentlink-lab-order-detail-development-guide.md#12월-4일-오후-figma-댓글-재점검). 파일 레일 현재 회차 기본값과 배송 달력 명암은 웹 수정 대상이다. 환자 정보 전환·복수 PVS 처리는 미확정, 모바일은 고려 지침이다. 링크톡 높이 연동은 바뀐 배송 예시와 일치한다. 이번 요청은 조사였으며 제품은 미커밋 상태 그대로다.

## 2026-12-04 반응형 작업 사용자 확인 후 잔여 점검

Frankie가 반응형 작업 결과를 확인했다. 새로 남은 FE 1순위는 기공소 웹 리메이크 이력 카드 원본(891:51328)과 기존 공용 카드의 회차별 표시·동작 대조 및 차이 반영이다. 현재 `LabOrderDetail`은 기존 공용 카드를 렌더링하고 카드 전체를 접을 수 있다. 일반 상태 배너 검증이나 리메이크 신청 버튼 확인이 이 화면 전체의 검증을 대신하지 않는다. 공용 DLDS 사용 경로와 승인색, 회색 거절/만료, 헤더의 과거 단계, 배송 시간대 안내·복수 운송장·기존 상단 액션 위치, 배송 스캔 바로가기 예외는 [개발 가이드](dentlink-lab-order-detail-development-guide.md)에 기록했다. 실서비스 파일·승인·계정 권한 및 실물 출력은 미검증이다. 피드백과 기공소앱은 별도 후속 범위다. DLOS 전달용 목록에도 신규 RailLayout을 반영했다. 제품 코드 수정 없이 점검했고 미커밋 상태다.

## 2026-12-04 반응형 UX 적용

[개발 가이드의 반응형 UX 기준](dentlink-lab-order-detail-development-guide.md#주문-상세-반응형-ux-기준)에 디자이너 정책, 글로벌 메뉴·본문·레일의 조작별 동작, 공용 레일의 공간 판정을 정리했다. 주문 상세의 두 열 배치에서는 오른쪽 열의 선호 폭을 테두리 포함 400px로 통일한다. 데스크톱 한 열에서는 링크톡의 기존 694px 대신 가용 높이를 사용한다. 둘은 FE 결정이며, 두 열의 동적 높이와 최대 1,020px은 디자이너 확인 사항이다. DLOS RailLayout과 주문 상세에 반영했다. DEV 목록에서 상세에 진입하고 모의 응답으로 경계·초안·스크롤·두 열/한 열 링크톡을 검증했다. 상세 수치는 위 가이드에 있다. 제품 미커밋, 사용자 로컬 3005 유지, QA 3731 종료. Frankie가 반응형 결과를 로컬에서 확인했다.

## 2026-12-04 로컬 최종 점검 전 인계

**상단 액션·복수 운송장 후속 점검.** 기존 웹 및 Figma와 대조했다. 더보기 크기·호버를 보정했다. 보류·취소 주문에 남은 운송장이 보이는 회귀를 재현하여 픽업·출고·보조 버튼 모두에서 차단했다. 모의 주문을 쓴 별도 로컬 브라우저에서 수정·취소·삭제 메뉴, 스캐너 임시 주문 제한, 출고·완료의 리메이크와 의치 다음 단계 노출, 타 기공소 제한, PVS 1건·출고 2건의 서로 다른 추적 목적지를 확인했다. 실제 주문 변경 요청은 실행하지 않았다. 더보기 원본의 가는 점 아이콘을 공용 아이콘에 추가했고, 로컬에서 도형 3×18px·호버 색을 확인했다. 관련 UI 테스트 4개·공용 아이콘 생성 테스트 2개·Lab 타입 검사 통과. 기존 ‘리메이크 시안은 제목만 확인’ 기록을 정정했다. 이력 카드·승인 배너·CAD 원본이 있다. 기존 공용 이력 카드 전체를 해당 시안과 대조하는 작업은 남아 있다. 버튼과 이력의 범위, 그림·설명 충돌, 다음 주 질문은 [개발 가이드](dentlink-lab-order-detail-development-guide.md)에 기록했다. 제품은 기존 브랜치에 미스테이징·미커밋이다.

- 웹 작업 위치는 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`다. 브랜치 `feat/DL-17717`, HEAD `63be5b99e`에서 기존 수정·신규 파일 모두 미스테이징·미커밋임을 확인했다. 피드백과 기공소 네이티브 앱은 대기다. 치과는 별도 담당이다.
- 웹에서 치과와 화면을 분리했다. 환자·담당자·제품·치식도·의사·배송·링크톡, 다른 주문 패널, 레일 5종, 상태·승인·CAD·출력 동작을 연결했다. DLOS 신규·확장과 기존 공용 DLDS 경로는 [개발 가이드](dentlink-lab-order-detail-development-guide.md)에 모았다.
- 이전 실행 근거는 1440·1920px 시안, 레일 반응형 경계, 상태 배너 12종, 빈 패널·24건 목록, 선호사항 완료·미입력, 배송 6조합이다. DEV 주문은 조회했고, 쓰기·역할 전환은 모의 응답으로 확인했다. 인쇄는 A4와 70×30mm 문서까지 확인했다. 실서비스 파일·승인 왕복, 실제 계정 권한, 실물 출력이 남았다.
- 최신 시각 기준은 실제 그림이다. 의사 카드 제목 옆 이름·연필과 접기를 제거했고, 배송의 점·색을 그림에 맞췄다. 의사 선호사항 3열·즉시 표시와 링크톡 높이는 디자이너 답변까지 반영했다. 아래 날짜별 이전 기록에서 이 항목을 다시 미결로 취급하지 않는다.
- **환자 주문 패널 추가 검토**. 이전 공용 패널의 ‘주문 정보’ 제목 옆 ‘주문하기’ 링크를 새 패널 하단 버튼으로 옮긴 근거가 없었다. Figma 전체 화면·패널 조합·상태표·댓글을 대조하고 웹 패널에서 제거했다. 같은 패널의 메모 강조선, 케이스 표시, 주문 행 상태 아이콘과 날짜·번호 정렬, 61px 헤더를 보정했다. 파일 선택 상태의 일반·ZIP 다운로드와 권한별 프린트·라벨·밀링 의뢰는 시안에서 근거를 확인했다.
- 수정 후 `localhost:3005`의 기공소 웹에서 모의 주문으로 패널 500px·헤더 61px·10개 상태 행 각 69px, 하단 버튼 부재, 현재 주문 강조, 케이스 접힘·키보드 펼침, Esc 닫기·다른 주문 이동을 검증했다. Lab 타입 검사와 상태·목록 관련 Jest 33개 통과. 테스트 수는 과거 기록과 중복될 수 있다.
- **링크톡 높이 확정**. Frankie가 디자이너의 의도를 확인했다. 두 열에서 왼쪽 높이가 바뀌면 배송 아래 남은 높이를 최대 1,020px까지 계속 채우고, 공간이 줄면 다시 줄어든다. 현행 구현과 일치해 두 열 동작에 관한 질문을 닫았다. 자동 개폐와 직접 링크 진입의 차이, 헤더 이전 단계 표시, 배송 시간대 안내를 포함한 FE 판단과 질문을 [개발 가이드 맨 위](dentlink-lab-order-detail-development-guide.md)에 정리했다.
- 다음은 Frankie의 로컬 최종 점검 → 다음 주 디자인·정책 확인이다. 실서비스 파일 저장·승인/거절 왕복·실계정 권한·실물 출력은 별도 QA다. 이미 대조한 화면·모의 쓰기 테스트를 반복하는 전수조사는 지금 필요하지 않다고 판단했다. 제품 커밋·푸시·PR·배포는 별도 지시를 기다린다.

## 2026-12-04 실제 시안 우선 재대조

Frankie가 보이는 문구·아이콘·위치·색은 Figma 그림을 1순위로, 설명은 동작과 UX 판단 근거로 지정했다. 마감 보고에 디자인과 안내 충돌, 적용 근거, DLOS 추가·확장, 기존 DLDS 경로와 미확정 사항을 함께 남긴다. [디자이너 공유용 특이사항](dentlink-lab-order-detail-development-guide.md)

- 주문 의사 정보 제목 옆에 남은 중복 의사명·연필을 로컬에서 재현 후 제거했다. 실제 1440·1920px 시안대로 의사명과 편집은 상단 주문의 ‘의사’ 행에 한 번만 있다. 클릭 후 기존 변경창 열기·닫기와 입력 완료·미입력 카드를 모의 주문으로 확인했다.
- 추가 정보의 중복 치과명 행, 업로드 플랫폼 중복 표기 가능성, 전화번호 국가·제품 요청사항 표기를 보정했다. 가격 조회 권한과 계산은 그대로다.
- 배송의 안내와 다른 디자인은 그림대로 이전 단계 회색 점, 배송 중 보라·완료 회색으로 적용했다. 배송 후 요약에서 날짜를 제거하고 실제 날짜는 펼친 행에 표시한다. 상태별 기호·아이콘·정렬과 일정 높이를 원본에 맞췄다. 모의 주문 6조합에서 데이터에 맞는 표시와 운송장 목적지 연결을 검증했다. 배송 중·완료 펼침은 PVS 있음 240px, 없음 211px였다. 추가 추적번호가 있으면 기존 조회 버튼을 유지한다.
- 제품은 `feat/DL-17717`에 미스테이징·미커밋이다. Lab 타입 검사와 관련 테스트 10개, Git 공백 검사 통과. 치료 계획의 회색 거절 배너 의미, 공용 DLDS 전환 범위, 실제 서비스 간 파일·승인 및 실물 출력은 남아 있다.

## 2026-12-04 디자이너 확인 후 의사 정보와 링크톡 높이 반영

Frankie가 공유한 두 Figma 댓글과 수정된 카드 본문을 확인했다. 이전 기록 중 의사 정보 접기·열 수 미확정·직접 입력 우선은 새 본문과 입력 완료 시안으로 대체한다. 디자인 승인 코멘트는 회색 박스에 바로 표시하고 선호사항은 접기 없이 기본 항목 순서로 3열 표시한다. 나란히 배치한 링크톡의 694px 고정 최소 높이를 없앴고 최대는 1,020px이다. [의사 정보 수정 설명](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-57464) · [링크톡 높이 확인](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034511688)

로컬 웹에서 모의 주문으로 첫 진입 시 표시, Universal·Implant Restoration 탭, 항상 요청과 미입력 상태를 확인했다. 1440·1920px에서 링크톡 높이가 왼쪽 남은 공간과 각각 1,017·997px로 일치했고 짧은 주문은 685px, 긴 주문은 1,020px로 제한됐다. 한 열 배치에서도 채팅 영역이 유지됐다. Lab 타입 검사와 Git 공백 검사 통과, 제품은 `feat/DL-17717`에 미커밋이다.

## 2026-12-04 승인 배너·레일·의사 선호사항 실화면 대조

- 웹 전용 워크트리 `feat/DL-17717`, HEAD `63be5b99e`에 미스테이징으로 저장했다. Figma 컴포넌트 원본·설명·대표 화면과 로컬 웹의 수정 전후 화면을 대조했다. 검증용 주문·응답을 교체해 서버 데이터를 변경하지 않았다.
- 디자인·치료 계획 각각 요청·승인·거절·만료, 자동 업로드 전환 2종, 보류·취소 사유를 실제로 표시했다. 한 줄 배너 10개 모두 51px였다. 모의 승인 1회와 상세 재조회, 거절 사유 재진입을 확인했다.
- 파일·추가금·메모·타임라인·추가 정보는 빈 상태 또는 최소 데이터와 24건 목록을 열었다. 다섯 패널 모두 가로 넘침 없이 내부 스크롤이 됐다. 파일 전체 선택·해제, 메모 수정 진입·취소와 다음 페이지, 타임라인 정렬, 추가금 취소 확인창을 확인했다. 출고 후 추가금이 없는 화면도 확인했다.
- 1440·1920px에서 Universal 6항목·Implant Restoration 7항목을 열어 3열 표시, 직접 입력 우선과 임플란트 주문의 기본 탭을 확인했다. 두 그룹 모두 작성 중인 경우 기존 미입력 표시를 확인했다.
- Lab·Clinic·DLOS 타입 검사와 관련 단위 테스트 23개 통과. [디자이너 전달용 변경 내역과 남은 결정](dentlink-lab-order-detail-development-guide.md)에는 의사 정보 열 수, 배송 단계 기호·문구 색상, 치료 계획 회색 거절의 의미와 DLOS 토큰 차이를 정리했다. 실제 서비스 간 파일 업로드·승인 왕복, 실물 출력은 이전 마감과 같이 남아 있다.

## 2026-12-04 배송 상태 디자인 검토

1440·1920px 대표 화면 검토만으로 상태별 웹 디자인 검증을 완료 처리할 수 없다. Figma의 출고 전·배송 중·배송 완료 펼침 시안과 작성 설명을 대조했다. 배송 완료 시 배송 예정일이 계속 현재 단계였음을 수정 전 로컬 브라우저로 재현했다. 수정 후 출고 전·배송 중·완료 각각 PVS 있음·없음 6개 모의 주문에서 현재·지난·예정 마커와 희망 배송일 마커 숨김을 검증했다. Lab 타입 검사 통과. 제품은 미커밋이며 날짜·운송장 처리 로직은 기존 기준이다. 남은 시각 검토는 승인·거절·보류의 배너, 레일 패널의 빈 상태·긴 목록 등 상태별 실제 렌더링이다. 배송 기호·색상의 원본과 설명 차이는 [디자이너 전달용 가이드](dentlink-lab-order-detail-development-guide.md)에 기록했다.

## 2026-12-04 대표 화면 실측과 레일 URL

- 기공소 웹 상세에서 쿼리가 없거나 FILE이면 파일, 명시한 DETAIL은 추가 정보다. MEMO·EXTRA_FEE·TIMELINE 링크를 유지한다. 선택은 URL 하나에서 읽고 열림은 레일의 수동 조작과 본문 폭 1,670px 경계로 결정한다. 직접 닫아도 DETAIL로 바꾸지 않는다. 기존 WebView의 기본 탭은 DETAIL이다.
- 로컬 브라우저에서 쿼리 없는 최초 진입, 파일·메모·추가 정보 선택, 같은 아이템과 화살표로 닫기·다시 열기, 메모 초안이 있는 1,669↔1,670px 전환, 좁은 창의 직접 링크·새로고침을 확인했다. 검색 결과 웹의 배송 스캔/등록 진입은 EXTRA_FEE를 명시하며 일반 주문 링크에 DETAIL을 강제하는 호출은 발견하지 못했다.
- 1440·1920px Figma 원본과 모의 주문 렌더링을 대조해 웹 헤더 60px, 파일 행 67px, 제품 치식 배지 13px/20px, 담당자 표시와 후보 목록, 메모 안내·빈 상태, 링크톡의 중립 스위치·첨부·전송 버튼을 보정했다. 두 폭에서 가로 넘침 없이 예시 치식 배지가 한 줄이며, 담당자 후보를 선택하면 기존 저장 확인창에 반영되고 다른 주문으로 이동한 뒤 링크톡 전송 및 번역이 해당 주문 컨텍스트에서 작동했다. 저장·메시지 변경의 실서비스 검증은 별도다.
- 690~2200px 범위의 페이지 상단에서 레일이 헤더와 맞닿았다. 짧은 DEV 주문에서 스크롤 끝 재배치 중 레일이 한 프레임 2px 겹친 표본이 있었고 다음 프레임 정상화했다. 긴 모의 주문에서 스크롤 후 11개 폭 모두 간격·겹침 0px였다. 공용 UI의 기존 DLDS, 의사 선호 2열/3열 충돌, 실서비스·출력 QA, 미정인 피드백과 앱은 이전 기록과 같다. [DLOS 적용 및 디자이너 확인 사항](dentlink-lab-order-detail-development-guide.md)
- 제품 feat/DL-17717 HEAD 63be5b99e 미커밋. 이번 확인은 대표 시안과 주요 상태에 한정했다.

## 2026-12-04 Figma 재대조와 레일 위치 보정

- **저장 상태**. 기공소 웹 전용 워크트리 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`, `feat/DL-17717`, HEAD `63be5b99e`. 제품 변경은 미스테이징·미커밋. 사용자의 로컬 서버 포트는 확인 당시 3005였다.
- **Figma 기준과 구현**. 주문 상세 19개 구역의 가시 텍스트와 댓글 원글 18건·답글 17건을 다시 확인했다. 대표 1440·1920 프레임, 컴포넌트 변형, 설명을 대조했다. 본문 #F9F9F9를 확인하고 환자·제품·의사·배송 카드의 구분선, 레일과 파일·메모·추가금·타임라인, 상태·승인 배너, 환자의 다른 주문 패널을 보정했다. 배송 396px, 링크톡 398px·최대 높이 1,020px. 치식 배경 247~420×344px, 기존 TeethLayer의 고정 scale을 쓴다. [배치 지시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=846-27586)
- **레일**. 수동 선택·닫기 이력을 가진 상태에서도 콘텐츠 폭 1,669→1,670px 경계에서 다시 펼쳐지고 반대 방향에서는 접힌다. 자동 접힘이 메모 입력이나 선택한 탭을 날리지 않도록 했다. 창을 줄일 때 헤더와 레일 사이에 51~72px의 여백이 생기는 현상을 재현했다. 기공소 웹 상세에서 Layout의 stickyContent 옵션과 실제 모바일·데스크톱 헤더 높이를 사용했다. 독립 브라우저에서 690~2,200px의 서로 다른 창 너비 27개를 점검했다. 위쪽에서 축소 25조건과 스크롤 후 11조건 모두 헤더 하단과 레일 상단이 일치했다.
- **검증 범위**. 실제 DEV 주문으로 배경·고정 폭과 레일 경계를 측정했다. 모의 주문으로 긴 링크톡의 높이 상한, 리메이크 첨부 조회, 날짜 편집·배송 추적, 추가금 요청, 승인 대기 버튼, 타 기공소 접근 및 다른 주문 전환을 검증했다. Lab 테스트 30개와 DLOS 테스트 479개, Lab·DLOS 타입 검사 통과. 실서버 쓰기·실물 출력은 별도다. 코드에 의존하는 디자인 시스템 표는 [개발 가이드](dentlink-lab-order-detail-development-guide.md)에 기록했다.
- **다음 확인**. 의사 선호사항 설명 2열과 대표 프레임 3열의 불일치는 디자이너 확인 대상이다. 대표 시안대로 3열을 적용했다. 좁은 창에서 수동으로 레일을 열 때 고정 폭과 치식도 최소 폭을 보장하기 위해 기존 겹침 패널 방식을 활용한다. DLOS 신규·대체·기존 DLDS 잔존 및 작업 중 특이사항은 Frankie가 디자이너에게 공유할 수 있도록 매번 같은 가이드에 누적한다. 기존 공용 DLDS 이관 범위와 실서비스 QA, 피드백 계약·앱 디자인 대기.

## 2026-12-04 새벽 마감 · 웹 첨부·승인·출력 추가 검증

- **결과**. DL-17717 웹은 같은 워크트리 `feat/DL-17717`, 제품 HEAD `63be5b99e`에서 미커밋·미스테이징으로 저장했다. 기공소앱과 피드백은 대기다.
- **수정**. 웹 메모에서 업로드 중인 파일을 지우거나 작성을 취소할 때 서버 파일 삭제를 호출해 업로드가 중단되지 않던 문제를 재현하고 수정했다. 파일 준비부터 완료까지 첨부 없이 메모가 먼저 등록되지 않도록 했다. 시안과 대조해 웹 상단의 ‘주문 상세’ 제목을 복원했다. 레일 때문에 열 너비가 바뀔 때 번역 안내가 스위치에서 떨어지던 위치를 수정했다. 디자인 승인 배너의 남은 시간 계산은 공용 표시 컴포넌트에서 분리해 재사용한다.
- **브라우저 액션**. 로그인한 DEV 목록에서 로컬 웹 상세에 진입한 뒤 모의 주문·API·파일 저장소를 사용했다. CAD·메모 모두 실제 파일 선택 → 분할 업로드 바이트 → 완료 요청 → 서버 파일 ID → 재조회 표시를 확인했다. CAD는 대상 주문·승인·치식 그룹을 검증했고, 등록 실패 후 바이트 재전송 없이 한 번 재시도했다. 메모는 업로드 중 등록이 막혔다. 디자인 승인은 상세에서 들어가 사유 입력 후 승인 요청 한 건과 승인 이력 재조회를 확인했다. 거절 응답에서는 거절 사유 표시와 해당 승인 상세 재진입을 확인했다. 실제 치과 승인을 생성하거나 DEV 데이터를 변경한 검증은 아니다.
- **시안·인쇄**. 1440·1920px 모두 가로 넘침이 없고 배송 아래 링크톡, 우측 레일을 확인했다. 두 폭의 기본 레일은 각각 닫힘·열림이다. 웹 제목과 번역 안내의 위치도 확인했다. 테스트 주문 A4 PDF 한 장에 해당 환자가 인쇄되고 웹 본문은 숨겨졌다. 브라우저 라벨 출력 문서에서 70×30mm QR 단독 한 장, QR+스티커 두 장 모두 내용 잘림이 없었다. 실물 프린터는 미검증이다.
- **검사·재개**. 이번 영향 범위 Lab 35개·DLOS 10개 테스트 및 Lab·Clinic·DLOS 타입 검사 통과. 이전 회귀 112개와 중복이 있어 합산하지 않는다. 남은 것은 실제 저장소·역할별 계정 통합 QA, 실물 출력, 공용 치식도·링크톡 입력·상태 모달의 DLDS 전환 범위 확인이다. 제품 커밋·공유·배포는 별도 지시 후 진행한다.

## 2026-12-03 마감 · 기공소 웹 구현 및 액션 검증

- **저장 위치**. 웹 구현 승인 범위는 DL-17717의 피드백을 제외한 주문 상세다. 제품 변경은 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`, `feat/DL-17717`, 기준 `63be5b99e88a2bf51127d7b488b72a9184e79452`의 로컬 미스테이징 상태다. 제품 커밋·푸시·PR·배포 전이다. 웹 카드는 진행 중, DL-17718 기공소앱은 디자인 대기다.
- **구현**. 웹 상세 진입점을 기공소 전용 화면으로 연결했다. 환자·주문 이력·담당자, 제품·치식, 의사 정보, 배송·링크톡, 파일·추가금·메모·타임라인·추가 정보, 출력 메뉴를 구성했다. 새 화면에 DLOS를 적용하고 DLOS에 Rail·SidePanel을 추가했다. 공용 주문 액션은 기존 치과와 WebView가 계속 사용한다. 미정인 피드백 UI·API는 보류했다.
- **실행 검증**. 로컬 웹에서 DEV 테스트 계정으로 주문 목록 → 상세를 열었다. 콘텐츠 폭 1669/1670px 접힘·펼침, 패널 선택·닫기·지정 탭 진입을 확인했다. 데이터 변경은 브라우저에서 테스트 응답으로 대체했다. 메모 등록·수정·삭제 후 재조회, 보류 → 검토 중 한 번만 요청, 의사 변경 요청·재조회, 추가금의 항목·수량·금액·사유, 선택 파일 이름·다운로드 내용, 다른 주문으로 전환한 뒤 링크톡 전송 대상과 번역 변경을 확인했다. 이 과정에서 URL의 문자열 주문 ID를 숫자로 정규화했다.
- **상태·권한**. 승인 대기 시 상태 변경 비활성, 403/1018 시 본문 숨김, 타 기공소의 상태·의사·출고일 편집과 링크톡 입력·메모·추가금 숨김을 모의 응답으로 확인했다. 배송 중 단건 운송장 목적지와 제작 중 출고일 편집창을 열어 확인했다. 출력 호출·스티커 URL·QR 두 모드와 공유 기공소 QR 제한, 정산 금액·다른 기공소 금액 마스킹은 테스트로 확인했다. 기공소 63개·치과 49개 테스트와 기공소·치과·DLOS 타입 검사가 통과했다. 변경한 Lab 파일 ESLint 오류 0개, 기존 경고 5개다.
- **재개 지점**. 같은 워크트리에서 `git status --short --untracked-files=all`로 신규 미추적 파일까지 확인한다. 실물 프린터, 실제 CAD·메모 첨부 업로드, 승인·거절 왕복과 실계정별 상태·권한 조합은 후속 통합 QA 대상이다. 기공소 전용 UI는 DLOS를 사용하되 기존 공용 치식도·링크톡 입력·상태/승인 모달 내부에는 DLDS가 남아 있어 커밋 전 전환 범위를 확인한다. 피드백은 정책과 Leo의 API 계약이 필요하다. 앱·치과 기능 개발은 이번 승인 밖이다.

## 2026-12-03 구현 전 조사 완료

- [기공소 전용 주문 상세 개발 가이드](dentlink-lab-order-detail-development-guide.md)에 Figma 19개 최상위 항목·댓글 17건과 답글 16건·대표 화면 17개, Jira/PM 문서, 웹·앱 코드와 DEV 주문 상세 실화면 대조 결과를 모았다. 사용자가 공유한 Figma 파일이 현재 디자인 자료의 전부다. 이후 질문은 조사를 마친 뒤 한 번에 모아 전달한다.
- Frankie의 구현 범위는 기공소 전용 DLOS 웹과 기공소앱 자체 주문 상세(iOS·Android)다. 웹 난이도 중상, 앱 상으로 판단한다. 두 Jira는 해야 할 일이다. 웹만 전용 워크트리 1개가 준비돼 있고 앱은 기존 저장소의 원격 main을 읽었다.
- 시안의 DLDS 원본 최소 23종을 확인했다. Frankie 결정에 따라 대응하는 DLOS 요소를 재사용하고 없는 요소는 DLOS에 추가한다. 날짜 계산·표기는 기존 규칙, 배치·강조는 디자인을 따른다. 메모는 Jira·현행 코드 근거로 500MB를 유지한다.
- 앱 디자인은 아직 나오지 않았다. 기공소앱 자체 구현 시 관련 웹 기능을 모두 챙기고, 전환으로 불필요해진 기공소 상세 전용 WebView 코드를 제거한다. 치과앱이 WebView에 의존하므로 해당 공용 코드와 브리지는 유지한다. 피드백 정책·계약은 미정이다. 현재 단계는 문서 정리이며 구현은 별도 승인 대기다.

## 2026-12-03 텍스트 검토 당시 기록

- **목적과 담당**. 전체 제품 방향은 각 앱이 주문 상세를 자체 구현하는 것이다. Frankie는 기공소 주문 상세 웹과 앱만 담당한다. 웹은 치과와 분리된 기공소 전용 화면, 기공소앱은 기존 WebView를 대체하는 앱 자체 화면으로 구현한다. 치과 웹·앱은 다른 담당이다. 기공소 홈 웹은 Tom, 홈 앱은 Daniel, 피드백 백엔드는 Leo, 그 외 백엔드 지원은 필요 시 Kyle이다. Jira 본문은 주문 목록·담당자 기능과 주문 상세·홈의 배포를 구분한다. 두 하위 카드는 조회 당시 모두 해야 할 일, 본문·댓글·첨부 없음. [상위 Jira 담당 논의](https://innovaid.atlassian.net/browse/DL-17321?focusedCommentId=45455) · [피드백 백엔드 확정 답글](https://innovaid.atlassian.net/browse/DL-17321?focusedCommentId=45457)
- **구현 원칙과 예비 난이도**. DLOS만 사용한다. 시안에 DLDS가 있거나 사용이 필요하면 사전 확인한다. 피드백은 새 API 예정이고, 그 외는 기존 기능 유지가 기본이다. 전체 난이도는 잠정 중상이다. 앱 자체 화면에서도 기존 주문 진입·상태별 동작을 제공하고 iOS·Android를 검증해야 한다. 데스크톱 레일·너비 기준의 앱 적용 방식과 피드백 API 계약은 미확정이다.
- **근거와 현재 단계**. Figma `L 주문 상세` 페이지 19개 최상위 구역·프레임 등의 텍스트와 댓글 원글 17건·답글 16건, 상위 Jira 본문·댓글 4건과 담당 카드 2건을 읽었다. 아래 수치와 상태는 화면에 적힌 설명 또는 댓글 근거다. 시각 디자인 점검은 사용자 승인 대기, 구현은 별도 승인 대상이다. [Figma 주문 상세](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360)

### 반드시 반영하거나 대조할 사항

| 영역 | 확인한 지침 |
|---|---|
| 웹 탐색과 레일 | 왼쪽 글로벌 사이드패널에서 케이스와 주문 상세 전용 자동 접힘을 제거한다. 환자의 다른 주문은 상단 주문 건수에서 DLOS 사이드패널로 열고 현재 주문을 표시한다. 환자 메모는 값이 있을 때만 노출한다. 오른쪽은 파일·추가금·메모·타임라인·추가 정보 5개 메뉴다. 콘텐츠 너비 1,670px 이상은 기본 펼침, 미만은 기본 접힘이다. 레일의 DLOS 추가·명칭은 Frankie 제안이며 탭별 최소·최대 상태 정리는 디자이너에게 요청된 상태다. [왼쪽 패널 댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033083224) · [다른 주문 패널](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033079890) |
| 제품 요약·헤더·의사 | 치식도에는 확대 기능을 사용하며 반응형으로 변하는 배경 크기는 247~420px라는 댓글이다. 주문 단계는 지난 단계와 현재 단계까지 표시한다. 의사 정보는 승인 조건·선호 사항의 유무에 따라 펼침 가능 여부를 나눈다. 헤더에는 프린트·라벨·QR 출력 문구가 있다. [치식도 기준](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033038978) · [확대 메모](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033078373) |
| 피드백 | 현재 주문 피드백과 같은 의사의 이전 주문 피드백을 구분한다. 검토 중에는 이전 피드백을 기본 펼침, 제작 중·완료에는 기본 접힘으로 설명한다. 완료 시 이전 피드백이 없으면 현재 주문 피드백만 노출한다. 캔버스의 ‘연간’·‘이전’ 문구와 달리 최신 답글에서 정한 명칭은 **연관 주문 피드백**이다. 주문번호·제품·안내 문구를 논의했고 카테고리 포함은 Mimi 결정 대기다. 키워드 설명 제목과 위치 조정도 댓글에서 논의했다. 새 API의 관련 주문 선정·반환 필드는 Leo와 계약 확인이 필요하다. [명칭 논의](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033005275) · [카테고리 답글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033003013) |
| 주문 상태·CAD 파일 | 디자인 요청 상태와 주문 상태를 구분하고 주문 상태가 바뀌어도 배너에서 디자인 상세에 재진입할 수 있어야 한다. 승인 대기·업로드 직후에는 상태 변경 비활성, 승인·자동 진행 후 활성으로 기재돼 있다. 자동 진행 시간은 시안 표기 `{24}`이며 기존 계약을 따른다. 디자인 거절 시 검토 중으로 돌아가도 사유 진입점을 유지하고, 기공소에 보류·취소 사유를 표시한다. 기공소 CAD 원본은 업로드 후 개수를 표시하고 기본 접힘, 펼치면 파일명·치식 번호·다운로드를 제공한다. [배너 설명](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=713-15290) |
| 배송 | 새 타임라인은 기본 접힘, 날짜는 YYYY/MM/DD, D-day는 연도가 바뀌어도 날짜 차이로 계산한다. PVS 유무를 반영하고 희망 배송일은 기준일로 취급한다. 당일은 ‘오늘 출고’, 미출고 지연은 경과 일수를 보여 준다. 배송 중·완료에서 운송장 추적으로 연결한다. 출고 예정일 편집·날짜 정렬 및 배지 관련 댓글은 현행 정책과 대조하고, 동시 배송에 대한 추측은 제약 조건으로 사용하지 않는다. [배송 설명](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-63237) |

레일 문구에는 파일의 빈 상태·선택 상태, 메모의 치과 비공개 안내·최대 500자·첨부 1개, 추가금 내역 없음·거절 사유·출고 후 상태가 있다. 시안의 10MB 첨부 문구는 이후 Jira와 코드 대조에서 이전 값으로 확인됐다. 현행 상한은 500MB다. [레일 텍스트](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=718-16502) · [500MB 반영 기록](https://innovaid.atlassian.net/browse/DL-17569?focusedCommentId=45396)

이 단계 이후 사용자가 시각 디자인·현행 코드·제품 화면 조사를 승인했다. 결과는 위 개발 가이드에 반영했다.

## 2026-12-03 초기 세팅과 기본 조사

- 목적은 치과 주문 상세와 분리해 기공소 자체 주문 상세를 웹과 기공소앱에 제공하는 것이다. 사용자 설명상 피드백은 새 API가 나올 예정이고, 그 외는 기존 기능을 유지하며 디자인을 변경하는 전제다. 디자인은 DLOS만 사용한다. 시안에 DLDS가 있거나 사용을 고려할 경우 먼저 사용자 확인을 받는다.
- [웹 DL-17717](https://innovaid.atlassian.net/browse/DL-17717)과 [기공소앱 DL-17718](https://innovaid.atlassian.net/browse/DL-17718)은 DL-17321 직속 하위로 Frankie(박종선) 담당이다. 조회 시 두 카드 모두 해야 할 일이고 본문에 기재된 내용이 없으며 댓글·첨부는 각 0건이다.
- 사무실 Mac 작업 폴더 프로젝트 `4a13e754-960d-4ca3-b716-8f7a19311b64`, 채팅 `01a23b6d-e06a-78f3-8fb3-203cb52d1506`. 웹 워크트리 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`는 Git 최상위·등록·채팅의 저장 cwd와 일치한다. 로컬 `feat/DL-17717`의 HEAD는 생성 시점 원격 master `63be5b99e88a2bf51127d7b488b72a9184e79452`. Git이 무시하는 로컬 env 6개 복사·동일성 확인, 제품 변경 없음.
- 웹 상세 진입점은 `lab/src/pages/orders/[order_id]/index.tsx`의 `OrderDetailPage`다. 기존 `/Users/parkjongsun/Repository/dentlink-lab-app`를 읽기 전용 확인했다. `src/features/orderList/screens/OrderDetailScreen.tsx`가 `/orders/{orderId}`를 WebView로 연다. 앱 원격 main과 release/v1.1.0은 조사 시점 `b1ece9e99`다. 앱 워크트리는 생성하지 않았다.
- 초기 세팅 시에는 Figma 링크·노드 식별과 목적 확인에서 멈췄다. 이후 승인된 텍스트 검토 결과는 위에 기록했다.
