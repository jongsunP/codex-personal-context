# 치과 웹 리메이크 임시 주문 납기일 · DL-17014

## 2026-12-24 상용 반영 및 정리 완료

- 웹 [#5144](https://github.com/Innvoaid/dentlink-client/pull/5144)로 `master@c91ecce71`에 반영했다. 상용 1.97.1 태그 `8fa0a71df`와 트리가 같다. [치과 서울·오하이오](https://github.com/Innvoaid/dentlink-client/actions/runs/51551450879)와 [기공소](https://github.com/Innvoaid/dentlink-client/actions/runs/51551661580) 배포 성공을 확인했다. #5127은 치과 납기일, #5126·#5142는 기공소 리메이크와 주문 상세다.
- 기공소앱 1.1.1 상용 iOS·Android v26은 `b9493189`로 필수·100% 활성 상태다. [#96](https://github.com/Innvoaid/dentlink-lab-app/pull/96)으로 `main@be12c3b5`에 병합했고, [v1.1.1.26](https://github.com/Innvoaid/dentlink-lab-app/releases/tag/v1.1.1.26) 태그와 정식 릴리스가 생성됐다. 상용 코드와 최종 트리가 같다. [#91](https://github.com/Innvoaid/dentlink-lab-app/pull/91)로 1.1.2에도 반영했다. 프로필은 앱 버전에 실행 중인 CodePush 라벨 번호를 붙인다. 상용에서 1.1.1.26 표시는 v26을 뜻한다. 1.1.2 배포나 기기 직접 점검은 하지 않았다.
- 사용자가 최종 병합한 [웹 #5145](https://github.com/Innvoaid/dentlink-client/pull/5145)는 `release/v1.98.0@9eaf5bcce`다. 상용 태그 이후 버전 충돌만 해소한 `c39508b16`이 포함됐다. 이번 FE 기능 PR은 전부 병합됐고 미해결 스레드가 없다. #5145의 [공급망 관제 리뷰 10건](https://github.com/Innvoaid/dentlink-client/pull/5145/files)은 #5130·5137·5143 관련 별도 작업이다. [ECS 설정의 키 처리 지적](https://github.com/Innvoaid/dentlink-client/pull/5145#discussion_r5044498113)을 포함해 코드·리뷰 상태를 그대로 뒀다.
- DL-17014·17236·17717·17718·18006·18097·18099의 제목·설명·상태·개발 이력 확인. 모두 완료다. 기공소 [웹](https://innovaid.atlassian.net/browse/DL-17717?focusedCommentId=45969)·[앱](https://innovaid.atlassian.net/browse/DL-17718?focusedCommentId=45970) 주문 상세에 복원 범위와 구현 기록을 보완했다. 상위 카드·기존 댓글·상태는 유지했다.
- [기공소앱 RevoPush 정리](dentlink-lab-app.md)와 앱 원격 작업 브랜치 3개 삭제 완료. 공용 릴리스와 타인 브랜치를 보존했다. 원격에 남은 11개는 동일하다. 웹 원격은 변경하지 않았다.
- 배포본과 패치 또는 트리를 대조한 뒤 웹 DL-17014·17236·18006·18097, 앱 DL-18099 전용 워크트리 5개를 제거했다. 무시 환경 파일은 원본과 같았고 전용 프로세스가 없었다. 제품 원본만 남았으며 웹 master, 기공소앱 release/v1.1.0 체크아웃을 유지했다. 로컬 master·main은 원격과 동기화했다.
- 웹 로컬 12개와 앱 로컬 5개를 정리했다. 웹은 DL-17014·17236·17535·17717·17765·17896·17999·18006·18097과 `feat/v1.97.0-qa-6`, `feat/v1.97.1-qa`, `release/v1.97.1`이다. 앱은 작업 브랜치 4개와 로컬 `release/v1.1.1`이다.
- [링크톡 실험](dentlink-lab-order-detail-dl-17717.md#링크톡-스티키-보관과-재개) 등 기존 스태시와 QA 증거를 보존했다. 사무실 Mac의 `~/.local/share/codex-closeout/20261224-lab-orders/`에 기존 저장소용 Git 번들 3개와 원격 비교 기록이 있다. [세션별 정본](dentlink-fe.md)을 확인해 후속 요청만 진행한다.

## 12/24 진행 이력 · 아래 작업 경로와 대기 상태는 당시 기준

2026-12-24 · [상위 요청](https://innovaid.atlassian.net/browse/DL-17013)과 [담당자 댓글 45934](https://innovaid.atlassian.net/browse/DL-17014?focusedCommentId=45934). 사용자 승인에 따라 치과 웹 임시 주문 재진입·Next만 로컬 구현했다. Done, 기존 주문 수정, 기공소·관리자 동작은 범위 밖이다.

- 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-17014`
- 브랜치 `feat/DL-17014` · `origin/master@867da7245` 기반, `a73e20e8f` 커밋·푸시. Git 등록·루트와 환경 파일 6개 상속 확인.
- `RemakeInfoUI`의 OFFICE·CREATE에서 조회 순서 및 사유 목록 reset으로 만료일이 복원되거나 재선택한 날짜가 덮이는 문제를 수정했다. 재진입 시 최신 상세를 기다리고, `remakeTurnaroundDate.ts`에서 DLDS 달력과 같은 현지 날짜·최소일·주말·휴일 기준을 사용한다.
- `clinic/src/pages/remakes/[order_id]/info`와 `useRemakeInfoCreate`에서 Next에 최소일과 휴일을 재조회한다. 불가일은 Not selected와 기존 필수 오류로 막고 조회 실패 시 선택값을 유지해 재시도할 수 있다. 픽업 처리 중에는 Next를 막는다.
- 재선택 보완 후 관련 테스트 41개 통과, RemakeInfoUI 15개는 LA 시간대에서도 통과. 치과 웹 타입 검사·diff 검사 통과, ESLint 기존 경고 11건 유지.
- 12/24 실제 로컬 치과 웹을 이 채팅의 앱 내 브라우저에서 확인했다. 로그인·주문·달력 API는 로컬 모의 응답(OWNER)이며 실계정·DEV 연동은 미확인. 재진입 시 과거 날짜는 Not selected로 바뀌고 사유는 유지됐다. 1/12 선택 후 최소일을 1/11에서 1/13으로 변경하자 Next에서 초기화·필수 경고·이동 차단. 1/13 재선택 후 Next에서만 PATCH 1회, Additional Info 이동·재진입 시 날짜 유지. Done 미클릭.
- 12/24 추가 승인으로 유효일을 다시 고르면 `RemakeInfoUI`가 납기일 오류만 즉시 해제하도록 수정했다. 같은 로컬 화면에서 날짜 미선택과 Next 시 최소일 변경 두 경우 모두 재선택 직후 빨간 테두리·경고가 사라졌다. 조치 내용이 비면 해당 테두리와 공통 경고는 유지됐다. 유효일로 Next 후 재진입까지 재확인했다.
- 12/24 [PR #5127](https://github.com/Innvoaid/dentlink-client/pull/5127) Ready for review. Jira 양쪽 fixVersion 미지정으로 최신 master를 포함한 유일한 웹 릴리스 `release/v1.98.0`을 대상으로 선정했다. 원격 head, 대상, 커밋 1개와 파일 9개 일치 확인.
- 3개 웹 타입·lint 통과(경고 있음). 첫 푸시에서 로컬 커버리지 기준 파일이 없어 중단됐다. master와 동일한 shared/configs·hooks의 테스트 결과로 로컬 기준을 생성하고 재검사 통과(333개). 기존 E2E에 리메이크 접수 경로가 없어 가드 NO_IMPACT, DEV·STG E2E 미실행.
- 12/24 [CodeRabbit 검토](https://github.com/Innvoaid/dentlink-client/pull/5127#issuecomment-8020725930) 완료. 최신 `a73e20e8f`와 검토 커밋 일치, 수정 요청·미해결 스레드 0건. 공통 설정 `reviews.guidelines` 인식 경고는 대상 브랜치에도 있어 변경하지 않았다. 추가 제품 커밋 없이 동료 승인 대기.
- 12/24 [DL-17014](https://innovaid.atlassian.net/browse/DL-17014?focusedCommentId=45960) 제목·본문·구현 댓글 및 Ready for Deploy 확인. #5127은 최종 `release/v1.97.1@f70760028`로 병합됐다. 해당 커밋을 포함한 웹 STG·DEV 배포 실행 중 확인 후 추적 종료. 치과앱에는 동일 접수 경로가 확인되지 않았다.

## 2026-12-24 이 채팅에서 별도 요청한 기공소앱 DL-18099 핫픽스

- [배송 정보 작업](dentlink-remake-shipping-dl-18097.md) [#90](https://github.com/Innvoaid/dentlink-lab-app/pull/90) 사용자 머지. `release/v1.1.1@fabffbe`와 검증본 `4520e51`의 트리 일치, 버전 검사와 배송 정보 테스트 27개 통과. 네이티브 변경 없음. 기존 `dentlink-lab-app-dl-18099` 워크트리는 배포 후 `feat/DL-18099`로 복귀.
- `yarn codepush-force:staging --mute` iOS v99·Android v98 활성 확인 후 `yarn codepush-force:dev --mute` iOS v64·Android v63. 개발에는 기존 DL-18031 문구 수정도 포함. 네 건 모두 1.1.1 한정 필수·활성 100%, 설명 fabffbe 확인. 소스 빌드 번호 iOS STG 152·DEV 151, Android 12. 실기기 수신 미확인. 상용·1.1.2 배포 및 Slack 발송 없음.
- [#91](https://github.com/Innvoaid/dentlink-lab-app/pull/91) 자동화가 바꾼 main 대상을 복구해 `release/v1.1.1@fabffbe` → `release/v1.1.2@c27e976` 확인. 배송 정보 파일 1개·커밋 1개, 미병합, 자동 머지 꺼짐. 생성까지만 승인.

## 2026-12-24 별도 후속 · 기공소 웹·앱 주문 상세

- 사용자가 개편 범위 밖으로 지적한 ‘이전 배송 조회’ 카드 가운데 줄만 로컬 복구했다. `~/Repository/worktrees/dentlink-client-dl-18097`의 `feat/DL-18097@ec7c25cdd`와 `dentlink-lab-app-dl-18099`의 `feat/DL-18099@4520e51`에 미커밋 상태다. 기존 핫픽스와 #91에 포함되지 않으며 추가 수정·커밋·푸시·배포 승인은 없다.
- 개편 전 `e460fd9f3`의 FedEx 번호 우선, 그 외 IN_TRANSIT·DELIVER_TO_CARRIER는 ‘운송장 생성’ 문구, 나머지 위치 → 설명 → 대시 순서다. 번호 필드 누락 시 원본의 `FEDEX undefined` 가능성도 동일하다. 양 언어 1,890조합 일치, 웹 163·앱 308 테스트 및 변경 파일 lint 통과. 웹 타입 통과, 앱은 기존과 같은 오류 22건. 실제 주문·기기 미실행.
- [개편 전후 검토서(사무실 Mac)](/Users/parkjongsun/.codex/visualizations/2026/12/24/01a2a615-2216-7551-8cb2-e5b114dd2943/lab-order-detail-review.md). 웹 생년월일 오표시와 앱 승인 URL 검사 차이는 함수로 재현했다. 모바일 웹에서 미지원 안내 전에 주문 생성 가능성, 앱 배송 조회 실패 시 대기 상태 오표시는 코드상 위험이다. 환자 주문하기·케이스, 제품 요약, PVS 국가, 카드 상단 상태, 취소 사유는 변경 지시 미확인. 이력 시각과 최신 FedEx 클릭은 시안 근거가 일부 있다. 모두 검토만 했다.

## 2026-12-24 기공소 주문 상세 후속 · 12건 로컬 반영

- 사용자가 3·11·12까지 포함해 오늘 픽업 조회 복원과 같은 기준을 재확인했다. 웹·앱 모두 새 시안·기획에 구체적으로 있는 부분은 따르고 다루지 않은 동작·예외는 기존 제품 기준을 유지한다. 시안에 보이지 않는 것만으로 기존 기능을 없애지 않는다. 위 검토서는 수정 전 비교다.
- 기존 작업본에 이어 웹 1·2·3은 생년월일 원문, 720px 미만 상단 버튼 숨김, 같은 환자 주문하기 복원(데스크톱, 작업 가능한 기공소 주문). 앱 4·5·6은 승인 URL 검사, 운송장 성공 시만 열기·재시도, 기타 사유 확인 시 빈칸 오류. RN의 URL 파싱 차이를 보완하고 이미 잠긴 JS 패키지 punycode 2.3.1을 직접 명시했다. 네이티브 변경 없음.
- 양쪽 7~12는 일반 주문 제품·치식·요청 원본, 추가 정보 픽업일 국가 코드, 환자 케이스 단일 펼침·현재 주문 이동, 배송 상태 두 가지, 발급 문구에는 시작 시각·일반 이력에는 마지막 추적 시각·FedEx 시각 숨김, 최신 건도 FedEx 링크가 있으면 외부 연결. 기존 덴처 워크플로 예외와 시안의 일반 배송 내부 상세는 유지했다.
- 최종 웹 168건·앱 304건, 변경 코드 ESLint 및 diff 검사, 웹 타입, 양 플랫폼 주문 상세 Metro·Hermes 컴파일 통과. 앱 테스트 파일은 명시 요청 없이 수정하지 않는 지침에 따라 앞서 직접 추가했던 45줄을 회수했다. 타입은 기존 22건 그대로. 카드 문구 1,890조합·시각 7,560조합과 URL 67개, 모의 응답·렌더로 재시도/시트/환자 이동 확인. 실기기·실주문 미확인. 원본 FedEx 번호 누락 시 undefined 가능성 유지.
- 두 제품 작업본은 위와 같은 브랜치에서 미커밋이다. 기존 PR·배포·Jira는 변경하지 않았다. 후속 전달 요청 시 이미 병합된 원작업과 현재 릴리즈를 구분하고 실제 기기에서 시트 전환·스크롤·외부 조회를 확인한다.

## 2026-12-24 기공소 주문 상세 12건 실화면 확인

- 웹 `feat/DL-18097@ec7c25cdd` 11개 및 앱 `feat/DL-18099@4520e51` 20개의 로컬 미커밋 변경은 검증 전후 동일하다. 기공소 웹(모바일 웹 포함)과 기공소앱만 해당한다. [12건 결과와 시뮬레이터 캡처](/Users/parkjongsun/.codex/visualizations/2026/12/24/01a2a615-2216-7551-8cb2-e5b114dd2943/screen-qa/results.md).
- **미해결은 웹 9번**. 환자 정보 긴 목록에서 현재 케이스는 펼쳐져도 행 이동이 간헐적으로 빠진다. 1440×900, 18개 중 15번째 케이스 9번째 행. 실패 시 scrollTop 0, 텍스트 y 1742. 성공 899, y 843. `PatientOrders.tsx:41–51`에서 펼침 반영 전에 한 번만 대상을 찾아 이동이 빠진 실행 순서를 기록했다. 수정 승인 시 실제 펼침 반영 후 최초 1회만 이동하도록 하고 재진입·수동 접기·다른 케이스·폭별 동작을 재확인한다. 앱은 양쪽 현재 주문 스크롤과 선택·재진입 정상.
- 웹은 채팅 브라우저에서 Next 실제 상세 페이지에 모의 사용자·주문 API를 연결했다. 1~3 및 7~12의 위 예외 외에 모바일 경계·다른 기공소·생성 경로·리메이크 픽업·달력·배송 이력 확인. 앱은 iOS 26.5 DEV 1.1.0(151)과 Android API 36 DEV 1.1.1(12)에서 현 작업본의 실제 구성요소와 모의 응답으로 4~12를 확인했다. 오류 토스트 후 조회 재시도, 승인·취소 입력, 덴처·픽업·카드 분기 정상. FedEx 로컬 링크는 웹·iOS 도착, Android는 Chrome 첫 실행 약관 전환까지만 확인했다. 정식 진입·실서버·운송사·iOS 1.1.1 바이너리는 미검증.
- 하네스 초기 재로드와 포트 문제 해소 후 제품 크래시 미관찰. Android 구버전 설치 전 시작 ANR 2건과 신 버전 0건을 구분했다. iOS 개발용 Reanimated 경고 확인. 이번 검증용 실행과 가상 기기 종료. 제품 수정·커밋·배포·Jira 작업 없음.

## 2026-12-24 기공소 웹 주문 상세 · 9번 보완 완료

- 위 웹 9번 미해결 항목을 사용자 승인으로 기존 `feat/DL-18097@ec7c25cdd` 작업본에 보완했다. `PatientOrders.tsx`에서 패널을 열거나 주문·초기 케이스가 변경될 때 목록을 해당 케이스가 펼쳐진 상태로 만들고 DOM 연결 시 현재 행으로 한 번만 이동한다. 같은 목록 재조회와 수동 선택·접기는 유지한다. `PatientOrders.test.tsx`에 진입·동일 케이스 주문 변경 회귀 검사를 추가했다. 다른 파일과 앱은 그대로다.
- [이전 검증서에 재확인 결과 반영](/Users/parkjongsun/.codex/visualizations/2026/12/24/01a2a615-2216-7551-8cb2-e5b114dd2943/screen-qa/results.md). 채팅 브라우저의 실제 Next 상세와 모의 주문에서 1440·720·375px 각 3회 모두 현재 행 전체 표시, 추가 조건 포함 17회 진입 모두 정상. 3.4초 지연·다른 케이스 선택과 접기·일치 케이스 또는 행 없음·주문 81501 전환·타 기공소 제한 확인. 최초 실패 조건에서 스크롤 899px로 이동. 신규 테스트 수정 전 실패, 수정 후 주문 상세 169건·Lab 타입·ESLint·diff 통과. 서버 종료. 제품은 미커밋이고 공유·배포·Jira 변경 없음.

## 2026-12-24 기공소 주문 상세 복구 12건 · 리뷰 요청

- 사용자 승인으로 12건과 웹 9번 보완을 커밋·푸시하고 기존 병합 대상에서 QA 브랜치를 만들었다. 기존 워크트리 두 곳 그대로다. [웹 #5142](https://github.com/Innvoaid/dentlink-client/pull/5142) `feat/v1.97.1-qa@23f546778` → `release/v1.97.1@500d984cf` 5커밋 11파일, [앱 #93](https://github.com/Innvoaid/dentlink-lab-app/pull/93) `feat/v1.1.1-qa-6@898f391d` → `release/v1.1.1@fabffbe` 7커밋 20파일. 앱 자동화가 1.1.2로 돌려 1.1.1로 복원했다. 둘 다 OPEN·리뷰 가능·충돌 없음, 원격과 로컬 HEAD 일치, 미커밋 없음. [커밋·파일과 위험 검토](/Users/parkjongsun/.codex/visualizations/2026/12/24/01a2a615-2216-7551-8cb2-e5b114dd2943/screen-qa/pr/commits.md).
- QA 기준으로 웹 169건·앱 304건과 변경 소스 lint 통과. 웹 관리자 의존성은 동결한 잠금 파일로 로컬 보완 후 3개 웹 타입과 푸시 검사 통과. 웹 E2E 정적 영향 없음, 실서버 미실행. 앱 기존 타입 오류 22건은 파일·코드·메시지 동일. 검증 코드와 PR 변경 일치.
- 승인·취소 API와 주문 ID 유지, 배송 발급 요청 추가 없음. 네이티브 변경 없이 기존 JS 의존성을 직접 명시했다. 웹 주문 작성 경로는 기존처럼 환자 객체가 URL에 들어간다. 앱 비표준 승인 URL 수신과 외부 링크 실패, iOS 1.1.1 실바이너리는 별도 확인점이다. 사용자 검토 대기. 병합·배포·Jira 변경 없음. [앱 #91](https://github.com/Innvoaid/dentlink-lab-app/pull/91)은 그대로이며 열려 있는 동안 #93이 1.1.1에 병합되면 1.1.2 반영 범위에도 들어간다.

## 2026-12-24 기공소 주문 상세 · CodeRabbit 후속

- [웹 #5142](https://github.com/Innvoaid/dentlink-client/pull/5142) `feat/v1.97.1-qa@b10cfb8da` → `release/v1.97.1`. 23f546778의 지적 3건 모두 수정·푸시했다. 모바일에서 상단 버튼만 숨겨 링크톡 상태 변경 모달을 유지하고, 캐시된 케이스에 현재 행이 늦게 도착하면 사용자 선택 전 한 번만 이동한다. FedEx 번호 누락은 웹에서만 `FEDEX -`로 보완했다.
- 수정 전 실패와 수정 후 통과를 컴포넌트 테스트로 확인했다. 주문 상세 173건, 변경 소스 lint·포맷, 3개 웹 타입·푸시 검사 통과. 웹 E2E는 정적 영향 없음, 실화면·실서버 재실행 없음. 3건 답변·해결 확인, 미해결 0. 최신 커밋 봇 재검토와 필수 승인 대기. 머지·배포 없음.
- [앱 #93](https://github.com/Innvoaid/dentlink-lab-app/pull/93)은 사용자가 1.1.1에 머지한 상태 확인. 앱 리뷰 없음. 번호가 없을 때 앱의 기존 `FEDEX undefined` 가능성은 이번 웹 수정과 별개로 남아 있다. 앱 변경·CodePush 없음.

## 2026-12-24 기공소앱 1.1.1 · 웹 리뷰 3건 대조

- 앱 #93 머지 후 `origin/release/v1.1.1@eeae0da9`의 소스 트리는 검증한 `898f391d`와 같다. 링크톡 디자인 확인은 별도 화면·미리보기로 열려 웹 상단 모달 숨김 경로가 없다.
- 실제 배송 함수에 모의 픽업 이력을 넣자 번호 누락 시 `FEDEX undefined`가 나왔다. 환자 정보 컴포넌트를 모의 조회·레이아웃으로 실행하면 현재 행이 있는 첫 조회와 초기 로딩 후 표시는 정상이고, 캐시된 동일 케이스의 제목까지 먼저 이동한 뒤 현재 행만 뒤늦게 추가되면 선택 표시만 되고 재이동하지 않는다. 직접 접은 뒤에는 의도대로 자동 이동하지 않는다. 앱 2건은 확인만 했고 실기기 재현·수정·배포 없음.

## 2026-12-24 기공소앱 1.1.1 · 공통 2건 후속 PR

- 위 앱 2건을 승인받아 같은 `dentlink-lab-app-dl-18099` 작업 폴더에서 `release/v1.1.1@eeae0da9` 기준 `feat/v1.1.1-qa-7`로 수정·푸시했다. [앱 #95](https://github.com/Innvoaid/dentlink-lab-app/pull/95) 자동화 완료 후 1.1.2에서 1.1.1로 대상을 복원했다. 원격·로컬 HEAD 동일, 2커밋·2파일 일치, OPEN·리뷰 가능·충돌 없음.
- `a390089e` 이전 배송 FedEx 번호 누락·공백 시 `FEDEX -`. `e2aede16` 캐시된 케이스 제목 다음에 현재 주문이 늦게 들어오면 한 번 더 이동한다. 재조회·직접 접기 후 이동을 막고 이미 바뀐 행의 측정 결과를 무시한다. 링크톡·네이티브·API 변경 없음.
- 주문 상세 304건, 변경 파일 ESLint·Prettier·diff 통과. 전체 타입 오류는 기존 22건과 진단 내용까지 동일. 모의 배송 자료와 환자 컴포넌트에서 정상·지연·수동 접기·재진입·늦은 측정까지 확인했다. 기기 재실행·실서버 검증 없음. 머지·CodePush·Jira 변경 없이 사용자 검토 대기.

## 2026-12-24 오늘 목표 완료 · 웹 릴리즈 충돌, 기공소앱 1.1.1 배포와 1.1.2 반영

- [웹 #5145](https://github.com/Innvoaid/dentlink-client/pull/5145) `release/v1.97.1` → `release/v1.98.0`. 이미 #5144로 master에 들어간 8fa0a71df 위에 `c39508b16`으로 admin·clinic·lab package.json의 version 3줄만 1.98.0으로 정리해 푸시했다. GitHub가 직접 푸시를 보호 규칙 예외로 허용한 것으로 표시. 관리자 의존성 유지, 대상 기능 역병합 없음. 타입·푸시 검사 통과, 웹 E2E 정적 영향 없음. GitHub 충돌 해소 확인 당시 필수 승인 대기. 웹 PR은 직접 머지하지 않았다. 작업본은 feat/v1.97.1-qa로 복귀.
- 사용자 머지 [앱 #95](https://github.com/Innvoaid/dentlink-lab-app/pull/95) 포함 `release/v1.1.1@b9493189`는 검증한 e2aede16과 트리 일치. v1.1.1.25 태그 이후 #90·#93·#95, 직전 STG·DEV 이후 #93·#95. 네이티브 변경 없음. 버전 일치, 기존 JS 의존성 punycode 2.3.1 확인. 소스상 iOS 상용·개발 151, STG 152, Android 12.
- 사용자 지정 순서로 1.1.1 한정 양 OS 필수·활성·100% 확인. 상용 양쪽 v26 비활성 업로드 후 라벨별 활성화, Staging iOS v100·Android v99, Development iOS v65·Android v64. 배포 설명 b9493189. 격리한 TMPDIR에서 순차 빌드했고 Slack 전송 없음. 단말 수신·실서버 화면은 미확인.
- [앱 #91](https://github.com/Innvoaid/dentlink-lab-app/pull/91) 사용자 지시로 18:17 KST `release/v1.1.1@b9493189` → `release/v1.1.2@5f663359` 병합 완료. GitHub 시험 병합본 b73fdaab와 최종 26a4f12e의 트리 19a937ff 일치. 1.1.2 네이티브·버전·의존성 업그레이드·파일 업로드 유지. 같은 로컬 의존성에서 시험 병합본 버전 검사와 주문 상세 304건 통과, 타입 오류 대상과 동일 20건. 1.1.1 원격 그대로, 1.1.2 CodePush·스토어·태그 작업 없음. 앱 작업본 feat/v1.1.1-qa-7로 복귀. 요청 범위 완료.
