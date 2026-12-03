# 관리자 웹 기공소 리메이크 통계 · DL-17588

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
- 지정 경로 `/Users/parkjongsun/Repository/dentlink-client-dl-17588`로 Git 이동 완료. 앱이 옮긴 체크아웃에 대해 “The checkout exists but is not a managed worktree.”를 반환해 채팅에 저장된 기본 경로가 기존 하위 `dentlink-client`를 가리킨다. 지정 경로를 보존할지 앱 기본 배치로 되돌려 채팅 연결을 맞출지 사용자 선택 대기.
- 다음 작업은 사용자가 구현을 요청할 때 PVS 단독 표기를 정한 뒤 DEV 계약을 소비 타입과 표·CSV에 연결하는 것이다.
