# 내가 챙길 일

요청할 때만 [work-todo](../skills/work-todo/SKILL.md)를 실행한다. 기본 출력은 아래 활성 업무 전체이며, 새 요청·답변을 업무별로 합친다. 종결 또는 이관 근거가 확인되면 해당 행을 뺀다.

## 현재 챙기는 업무 · 2026-11-30 11:31 KST

사용자가 확인한 최근 업무 표에서 9개 기능을 복원했다. Jira의 현재 단계와 릴리즈 PR의 병합 대상을 다시 확인했다. 아래의 앱 설치 빌드와 환경 배포는 기재한 기존 확인 시점 기준이다.

| 기능과 Jira | 서비스 | 현재 단계와 남은 일 |
|---|---|---|
| 회원 상세 알림 읽음 표시 · DL-17643 → [DL-17644](https://innovaid.atlassian.net/browse/DL-17644) | 어드민 웹 | [PR 4990](https://github.com/Innvoaid/dentlink-client/pull/4990) 웹 v1.95.0 병합. 개발·배포는 사용자 완료 보고, Jira QA 대기. |
| PVS·픽업일 변경 시 납기 재선택 · [DL-17665](https://innovaid.atlassian.net/browse/DL-17665) · [DL-17671](https://innovaid.atlassian.net/browse/DL-17671) | 치과 웹·치과앱 | QA 대기. 웹 PR 4987 → v1.95.0, 앱 PR 368 → v2.2.7 병합. [11/27 설치 빌드 미등록 확인](dentlink-order-pvs-tat-dl-17665.md). |
| 라벨·스티커 일괄 출력 · [DL-17582](https://innovaid.atlassian.net/browse/DL-17582) · [DL-17583](https://innovaid.atlassian.net/browse/DL-17583) | 기공소 웹 | QA 대기. PR 4983 → v1.95.0 병합, [스테이징 반영 사용자 확인](dentlink-lab-batch-label-print.md). |
| 배송·픽업 화면 업데이트 패널 · [DL-17625](https://innovaid.atlassian.net/browse/DL-17625) | 기공소 웹 | QA 대기. PR 4951 → v1.95.0 병합, [스테이징 반영 사용자 확인](dentlink-lab-shipment-panel-visibility.md). |
| 피드백 알림 설정 사용자 단위 전환 · [DL-17674](https://innovaid.atlassian.net/browse/DL-17674) | 치과, 웹·앱 범위 미확정 | 착수 대기. 상위 DL-17672 v1.96.0, 디자인 DL-17673 완료, BE DL-17675 할 일. FE 범위와 [12/7 포함 가능 여부 검토](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1795766683311269). |
| 리메이크 통계 표·CSV에 이전 회차 주문 스캐너 표시 · [DL-17588](https://innovaid.atlassian.net/browse/DL-17588) | 어드민 웹 | 착수 대기. 상위 DL-17205 v1.96.0, [기획 확정 댓글](https://innovaid.atlassian.net/browse/DL-17205?focusedCommentId=45267). |
| 회원가입 국내 주소 검색 API 도메인 변경 · [DL-17594](https://innovaid.atlassian.net/browse/DL-17594) | 기공소 웹 | 착수 대기, 상위·하위 카드 수정 버전 미지정. |
| LBX 운영 전환 · [DL-16279](https://innovaid.atlassian.net/browse/DL-16279) · DL-16387 · [DL-17121](https://innovaid.atlassian.net/browse/DL-17121) | 어드민 웹 | [PR 4966](https://github.com/Innvoaid/dentlink-client/pull/4966) stage 병합, 스테이징 반영. 운영 전환 보류, 전환 시 기공소 고정. |
| 알림센터 후속 정리 · [DL-17469](https://innovaid.atlassian.net/browse/DL-17469) | 웹·치과앱·기공소앱 | 후속 카드·우선순위 관리 중. 개발 재개는 별도 결정. |

## 마지막 조회와 다음 시작점

- 2026-11-30 11:31:59 KST까지 확인. 직전 조회와 겹치는 11:22부터의 Jira 멘션·배정, Slack 개인 멘션·업무 DM·피드백 대기 스레드 2개, 회사 Gmail에서 추가 요청·답은 확인되지 않았다. 연결된 Notion 댓글과 Figma 파일의 최근 본인 멘션에도 이 구간의 새 항목은 없었다. 전체 Notion·Figma 알림함을 조회한 범위는 아니다.
- 다음에는 이 시각부터 겹쳐 새 소식을 확인하고, 위 활성 목록은 그대로 출발점으로 사용한다. 피드백 BE·기획은 DL-17675 및 DL-17672의 후속 답을 확인한다. 첫 실행의 과거 DM·자동 메일 일부 미조회 범위는 아래 기록과 같다.

## 2026-11-30 첫 실행

조회 구간은 2026-11-27 00:00 KST부터 2026-11-30 11:24:21 KST까지다.

| 소스 | 확인 범위와 재개 위치 |
|---|---|
| Jira | 본인 멘션·배정 활동 11개 카드 조회. 피드백 상위·FE·디자인·BE 카드 확인. 다음은 위 종료 시각부터 겹쳐 조회한다. |
| Slack | 자동 미러 채널을 제외한 직접 멘션과 DL-17672 두 스레드 확인. 업무 DM 첫 15개만 조회. 이전 DM을 더 볼 때는 같은 구간의 두 번째 페이지부터, 새 메시지는 종료 시각부터 확인한다. |
| Gmail | 회사 계정의 직접·참조 메일과 도구 알림 확인. GitHub 발신 제외 검색은 마지막 페이지까지, GitHub 자동 알림이 섞인 최초 검색은 첫 16건까지 확인. GitHub 리뷰 전체 목록은 이번 범위 밖이다. |
| Notion | 연결된 order_main_click 댓글 463ce072e82f837eafad03289d83a60e 확인. 최신 답은 조회 기간 전 본인 답변. 다른 페이지는 새 알림 링크가 들어오면 확인한다. |
| Figma | 알림 설정 관련 파일 QLIzKYWzFFlptCYzN36Iq4의 멘션 첫 페이지에 해당 기간 항목 없음. DL-17672·17673의 Jira 웹 링크 조회 결과는 비어 있었고 신규 디자인 반영 사실은 디자이너의 Slack 답글로 확인했다. |
