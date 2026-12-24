# 치과 웹 리메이크 임시 주문 납기일 · DL-17014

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
