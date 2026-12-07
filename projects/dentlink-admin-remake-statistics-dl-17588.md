# 관리자 웹 기공소 리메이크 통계 · DL-17588

## 2026-12-07 병합 및 채팅 보관

Jira 완료. [웹 PR #5005](https://github.com/Innvoaid/dentlink-client/pull/5005)가 `release/v1.96.0`에 병합됐다.

## 2026-12-03 master 대상 Draft PR

- CodeRabbit의 표시명 우선 제안 1건은 Jira의 플랫폼 코드 미입력 규칙과 충돌해 기존 동작을 유지했다. 표에 전달되는 이력 값과 CSV 직렬화·재파싱 결과를 입력 8건에서 대조했다. [판정 근거와 답변](https://github.com/Innvoaid/dentlink-client/pull/5005#discussion_r4780006857)을 남겨 해결했고 최종 미해결 0건을 확인했다. 추가 제품 커밋 없이 Draft 상태다.

- 담당 하위 카드 DL-17588을 개발 완료 상태인 Ready for Deploy로 전환했다. [Jira 댓글 45460](https://innovaid.atlassian.net/browse/DL-17588?focusedCommentId=45460)에 회차별 표시 예시, 모의 주문 7건의 표·CSV 일치, 실제 DEV 검증과 PR 병합·배포가 남았음을 기록했다.

- 관리자 웹 [Draft PR #5005](https://github.com/Innvoaid/dentlink-client/pull/5005)를 `feat/DL-17588@aa5d092d34`에서 `master`로 열었다. GitHub Draft 상태·`DRAFT` 라벨·`[WIP] ` 제목을 확인했다. [CodeRabbit 리뷰 시작 응답](https://github.com/Innvoaid/dentlink-client/pull/5005#issuecomment-7366374538)을 확인했다.
- 기존 웹 E2E는 관리자 통계 표나 Export를 사용하지 않아 영향 없음으로 판정했고 PR 생성 전 가드를 통과했다. 모의 응답 7행의 표·CSV 대조는 통과했다. 실제 DEV 주문은 로그인한 탭에 다시 연결하지 못해 대조가 남아 있다.

## 2026-12-03 관리자 웹 구현 및 검증

- 같은 커밋에서 사용자가 검증 과정을 볼 수 있도록 브라우저를 실시간으로 공유하고 별도 재검증했다. 로컬 테스트 주문의 2차·3차 행을 확인한 뒤 실제 Export로 내려받은 CSV 7행을 읽어 표와 일치함을 재확인했다.
- `feat/DL-17588`의 [웹 커밋 aa5d092d34](https://github.com/Innvoaid/dentlink-client/commit/aa5d092d34a9b724acd85fb75886cfab30cd5605)를 푸시했고 원격 HEAD 일치 및 로컬 clean을 확인했다. 요청한 단계 완료. PR 생성·배포는 별도 지시 대기.
- 저장소 훅에서 웹 3개 서비스 타입 검사와 lint, Admin DLOS 가드 및 가드 테스트, 공통 패키지 테스트와 커버리지 비교를 통과했다. 신규 워크트리에 필요한 Next 타입은 각 앱의 typegen으로 생성했고, 커버리지 기준은 같은 경로에서 변경 전 master로 측정했다. 공통 패키지 커버리지 증감은 0이다.
- 사용자가 권장 표시안을 안내받고 커밋·푸시까지 구현을 요청했다. 관리자 웹 ‘리메이크율 관리’ 하단 표와 CSV에 같은 ‘리메이크 히스토리’ 열을 추가했다. PVS 단독은 `PVS`, 둘 다 없으면 `스캐너 미입력`, 둘 다 있으면 스캐너 표시명과 PVS를 함께 출력한다.
- 회차별 줄바꿈과 복수 사유의 쉼표 구분을 표와 CSV에 같이 적용했다. 취소 회차를 건너뛴 서버 번호를 유지하고, 빈 이력·기존 응답의 누락 필드는 `-`로 표시한다. 현재 회차의 사유·자유 입력은 기존 열에서 계속 확인할 수 있다.
- 작업 파일은 관리자 웹의 통계 행 변환 `toRemakeOrderRow.ts`, 열 정의 `useStatisticsRemakeRateFields.tsx`, 페이지 `remake-rate.tsx`, 소비 타입 `statistics.types.ts`다.
- 전용 로컬 서버와 headless Chromium에서 모의 API 응답 7행으로 실제 관리자 페이지와 Export를 실행했다. 내려받은 CSV를 파싱해 표와 7행 전체가 일치함을 확인했다. 큰따옴표·쉼표·줄바꿈, PVS 단독·동시 선택·미선택, 회차 누락과 빈 이력, 현재 사유 분리, 읽기 권한이 없는 역할의 미노출을 확인했다. 실제 DEV 계정의 주문 데이터나 배포 환경은 이번 검증 범위에 포함하지 않았다.

## 2026-12-03 조사 결과

대상은 관리자 웹 ‘리메이크율 관리’ 하단 주문 표와 Export CSV다. 상위 카드는 진행 중이며 수정 버전은 v1.96.0이다. Frankie의 FE 카드는 해야 할 일, Leo의 BE 카드는 Ready for Deploy였다. 이번 요청 범위는 조사와 전용 세션 준비다. [상위 DL-17205](https://innovaid.atlassian.net/browse/DL-17205) · [FE DL-17588](https://innovaid.atlassian.net/browse/DL-17588) · [BE DL-17587](https://innovaid.atlassian.net/browse/DL-17587)

- 상위 댓글 11개와 11/3·11/30 첨부 두 개를 확인했다. 11/24의 ‘직전 회차 스캐너’에서 11/30 시안은 표 오른쪽에 ‘리메이크 히스토리’ 한 열을 두고 이전 회차 전체를 함께 보는 형태로 구체화됐다. 12/2에 사유 키워드와 CSV 포함을 합의했고 요청 주체 토큰은 PM 결정으로 제외했다. 기존 ‘책임’과 현재 행의 ‘리메이크 사유’는 별도 열이다.
- N차 행에는 원주문(0)부터 N−1차까지 서버가 준 회차 순서대로 표시한다. 예를 들어 2차 행은 원주문의 스캔 정보와 1차의 스캔 정보·1차 요청 사유를 보여준다. 2차 요청 사유는 기존 열에 남는다. 원주문에는 사유가 없다. 취소·삭제된 회차 또는 원주문 기록이 빠져도 번호를 다시 매기지 않는다. 히스토리 전체가 빈 배열인 경우와 사유가 없거나 빈 경우를 구분한다.
- DEV OpenAPI에서 `GET /admin/statistics/remake` → `data.remakeOrders[].remakeHistories[]`와 `remakeCount`, `uploadPlatform`, `uploadPlatformName`, `isPvs`, `remakeReasons`를 직접 확인했다. 플랫폼과 표시명, 사유는 nullable로 선언되어 있고 필수 필드 목록은 없다. `OTHERS`의 표시명은 입력 원문이다. 복수 키워드는 쉼표로 구분하며 스캐너와 PVS 동시 선택은 둘 다 표시한다. [DEV Swagger](https://dev-api.dentlink.io/swagger-ui/index.html#/관리자%20지표%20API/findRemakeStatistics) · [BE 최종 댓글](https://innovaid.atlassian.net/browse/DL-17205?focusedCommentId=45454)
- PVS 단독은 11/30 첨부와 BE PR 예시에서 ‘PVS’로 표현한다. 최종 Jira 댓글에는 플랫폼 null이면 ‘스캐너 미입력’, isPvs가 true면 ‘PVS’라고 개별 규칙을 적어 이 조합에서 두 문구를 병기할지가 명시되지 않았다. 권장안은 PVS 단독은 ‘PVS’, 둘 다 없을 때만 ‘스캐너 미입력’이다. 실제 적용 전 확인할 문구다. [BE PR #2782](https://github.com/Innvoaid/dentlink-backend/pull/2782)
- `admin/src/pages/statistics/remake-rate.tsx`의 하단 표와 Export는 같은 조회 결과와 열 정의를 받는다. `admin/src/lib/Statistics/useStatisticsRemakeRateFields.tsx`의 기존 사유 열은 현재 회차의 선택 사유와 자유 입력 설명을 보여준다. `admin/src/components/DataGrid/DataFunctions.tsx`의 CSVLink는 `csvKey` 또는 `field`의 원시 값을 읽는다. FE는 `shared/models/src/statistics/statistics.types.ts`의 소비 타입을 반영하고 히스토리를 표와 CSV 한 셀에 같은 내용으로 포맷해야 한다. 별도 CSV API는 없다.
- DEV에서 확인한 것은 공개 스키마다. STG의 같은 스키마 주소는 HTTP 404였고 실제 관리자 응답·STG/운영 반영은 미확인이다. BE PR #2782는 확인 시 develop 대상 OPEN이었다. 제품 코드·Jira·PR 변경이나 배포는 수행하지 않았다.

## 세션 준비 및 다음 시작점

- 소유 채팅 `DL-17588 기공소 리메이크 통계 표·CSV 개선` (`01a2399f-b342-7011-ba0e-ce5e3ba6b2a5`), 기존 프로젝트 `4a13e754-960d-4ca3-b716-8f7a19311b64`, 사무실 Mac local 호스트. 첫 요청 수신 및 등록 확인.
- 최신 웹 `origin/master@023057ab6109e54d263079a6c64c139407f02a6b`에서 detached HEAD로 전용 워크트리를 생성했다. 메인 checkout에서 Git-ignored 로컬 env 6개를 값 노출 없이 상속하고 동일성·ignore·작업 트리 clean을 확인했다.
- 웹 워크트리는 `/Users/parkjongsun/Repository/dentlink-client-dl-17588/dentlink-client`다. 12/3 채팅에 저장된 경로와 실제 Git 워크트리가 일치하는 것을 확인했다.
