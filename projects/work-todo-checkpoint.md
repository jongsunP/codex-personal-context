# 내가 챙길 일

요청할 때만 [work-todo](../skills/work-todo/SKILL.md)를 실행한다. 기본 출력은 아래 활성 업무 전체이며, 새 요청·답변을 업무별로 합친다. 종결 또는 이관 근거가 확인되면 해당 행을 뺀다.

## 현재 챙기는 업무 · 2026-12-07

Jira에서 완료된 FE 업무는 [배포 전 최종 대조](dentlink-fe.md)에 남겼다. 아래는 계속 확인할 업무다. 채널별 마지막 조회 시각은 기존 확인 시점을 유지한다.

| 기능과 Jira | 서비스 | 현재 단계와 남은 일 |
|---|---|---|
| 기공소 주문 상세 개편 · [DL-17321](https://innovaid.atlassian.net/browse/DL-17321) | 기공소 웹·기공소앱 | 12/16 웹 사용자 배포, 앱 스테이징·개발 CodePush 완료. [주문 상세 QA](dentlink-lab-order-detail-dl-17717.md)에서 DL-17962 CDN 교체 후속과 [DL-17978](https://innovaid.atlassian.net/browse/DL-17978?focusedCommentId=45766) 피드백 펼침 정책 답변만 대기. |
| 관리자 VOC 등록 · [DL-17765](https://innovaid.atlassian.net/browse/DL-17765) | 어드민 웹 | [Draft PR #5030](https://github.com/Innvoaid/dentlink-client/pull/5030) 열림. 전담 채팅 유지. |
| 보류 주문 수정 연동 · [DL-17535](https://innovaid.atlassian.net/browse/DL-17535) | 치과 웹·앱 | 12/14 [치과웹 #5056](https://github.com/Innvoaid/dentlink-client/pull/5056) → 1.97.0, [치과앱 #385](https://github.com/Innvoaid/dentlink-app/pull/385) → 2.2.7. 웹 승인, 앱 리뷰 수정 17c7280a 반영. 앱 승인·실기기 QA·릴리즈 머지·배포 대기. [정정 기록](https://innovaid.atlassian.net/browse/DL-17535?focusedCommentId=45646) |
| 국내 주소 검색 도메인 변경 · [DL-17594](https://innovaid.atlassian.net/browse/DL-17594) | 기공소 웹 | 웹 v1.96.0에 병합. Jira는 READY FOR QA. 채팅과 로컬 작업본은 정리했고, 새 QA 수정 요청은 [작업 기록](dentlink-lab-signup-postcode-dl-17594.md)에서 재개한다. |
| 알림센터 후속 정리 · [DL-17469](https://innovaid.atlassian.net/browse/DL-17469) | 웹·치과앱·기공소앱 | 후속 카드·우선순위 관리 중. 개발 재개는 별도 결정. |

## 사용자 직접 처리

| 카드 | 사용자가 챙길 일 | 시점 | 에이전트 후속 |
| --- | --- | --- | --- |
| [DL-17962 기공소 웹 튜토리얼](https://innovaid.atlassian.net/browse/DL-17962?focusedCommentId=45736) | 새 안내 이미지를 개발·운영 CDN에 교체 후 알림. [본인 태그 기록](https://innovaid.atlassian.net/browse/DL-17962?focusedCommentId=45778) | 배포 전 | 교체 확인 후 해당 PNG의 `?v=20261211` 숫자 갱신·검증. 이미 전달했으므로 반복 안내하지 않음 |

## 마지막 조회와 다음 시작점

- 2026-11-30 11:31:59 KST까지 확인. 직전 조회와 겹치는 11:22부터의 Jira 멘션·배정, Slack 개인 멘션·업무 DM·피드백 대기 스레드 2개, 회사 Gmail에서 추가 요청·답은 확인되지 않았다. 연결된 Notion 댓글과 Figma 파일의 최근 본인 멘션에도 이 구간의 새 항목은 없었다. 전체 Notion·Figma 알림함을 조회한 범위는 아니다.
- 다음에는 이 시각부터 겹쳐 새 소식을 확인하고, 위 활성 목록은 그대로 출발점으로 사용한다. 첫 실행의 과거 DM·자동 메일 일부 미조회 범위는 아래 기록과 같다.

## 2026-11-30 첫 실행

조회 구간은 2026-11-27 00:00 KST부터 2026-11-30 11:24:21 KST까지다.

| 소스 | 확인 범위와 재개 위치 |
|---|---|
| Jira | 본인 멘션·배정 활동 11개 카드 조회. 피드백 상위·FE·디자인·BE 카드 확인. 다음은 위 종료 시각부터 겹쳐 조회한다. |
| Slack | 자동 미러 채널을 제외한 직접 멘션과 DL-17672 두 스레드 확인. 업무 DM 첫 15개만 조회. 이전 DM을 더 볼 때는 같은 구간의 두 번째 페이지부터, 새 메시지는 종료 시각부터 확인한다. |
| Gmail | 회사 계정의 직접·참조 메일과 도구 알림 확인. GitHub 발신 제외 검색은 마지막 페이지까지, GitHub 자동 알림이 섞인 최초 검색은 첫 16건까지 확인. GitHub 리뷰 전체 목록은 이번 범위 밖이다. |
| Notion | 연결된 order_main_click 댓글 463ce072e82f837eafad03289d83a60e 확인. 최신 답은 조회 기간 전 본인 답변. 다른 페이지는 새 알림 링크가 들어오면 확인한다. |
| Figma | 알림 설정 관련 파일 QLIzKYWzFFlptCYzN36Iq4의 멘션 첫 페이지에 해당 기간 항목 없음. DL-17672·17673의 Jira 웹 링크 조회 결과는 비어 있었고 신규 디자인 반영 사실은 디자이너의 Slack 답글로 확인했다. |
