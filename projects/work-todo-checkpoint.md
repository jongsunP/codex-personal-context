# 내가 챙길 일

요청할 때만 [work-todo](../skills/work-todo/SKILL.md)를 실행한다. 기본 출력은 아래 활성 업무 전체이며, 새 요청·답변을 업무별로 합친다. 종결 또는 이관 근거가 확인되면 해당 행을 뺀다.

## 현재 챙기는 업무 · 2026-11-30 17:09 KST

Jira에서 완료된 FE 업무는 [배포 전 최종 대조](dentlink-fe.md)에 남겼다. 아래는 계속 확인할 업무다. 채널별 마지막 조회 시각은 기존 확인 시점을 유지한다.

| 기능과 Jira | 서비스 | 현재 단계와 남은 일 |
|---|---|---|
| Urgent 탭 예상출고일 조회 범위 확대 · [DL-17713](https://innovaid.atlassian.net/browse/DL-17713) | 어드민 웹 | 12/3 전용 세션에 조사 배정. [상위 DL-17707](https://innovaid.atlassian.net/browse/DL-17707) 댓글과 조회 코드를 대조한다. |
| 피드백 알림 설정 사용자 단위 전환 · [DL-17674](https://innovaid.atlassian.net/browse/DL-17674) | 치과, 웹·앱 범위 미확정 | 12/3 전용 세션에 웹·앱 영향 범위 조사 배정. 상위 [DL-17672](https://innovaid.atlassian.net/browse/DL-17672) v1.96.0, 디자인 DL-17673 완료, BE DL-17675 진행 중. FE 범위와 [12/7 포함 가능 여부 검토](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1795766683311269). |
| 리메이크 통계 표·CSV의 회차별 스캐너·사유 표시 · [DL-17588](https://innovaid.atlassian.net/browse/DL-17588) | 어드민 웹 | 12/3 구현·웹 검증·푸시 완료. PR 생성 대기. [작업 체크포인트](dentlink-admin-remake-statistics-dl-17588.md) |
| 회원가입 국내 주소 검색 도메인 변경 · [DL-17594](https://innovaid.atlassian.net/browse/DL-17594) | 기공소 회원가입, 웹·앱 범위 조사 | 12/3 전용 세션에 코드 조사 배정. [댓글 사진](https://innovaid.atlassian.net/browse/DL-17594?focusedCommentId=45458)에 따라 주소 검색 호출과 웹뷰 재사용 여부를 확인한다. |
| LBX 운영 전환 · [DL-16279](https://innovaid.atlassian.net/browse/DL-16279) · DL-16387 · [DL-17121](https://innovaid.atlassian.net/browse/DL-17121) | 어드민 웹 | [PR 4998](https://github.com/Innvoaid/dentlink-client/pull/4998) stage 병합, 스테이징 반영. 운영 전환 보류, 전환 시 기공소 고정. |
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
