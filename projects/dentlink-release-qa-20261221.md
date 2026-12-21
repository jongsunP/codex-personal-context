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
- 제안은 ←·↑ 이전, →·↓·Enter 다음 또는 마지막 완료, Esc는 X와 같은 조건으로 첫 방문에는 중단 차단·재방문에만 종료다. 긴 내용 스크롤과 Tab으로 선택한 버튼 동작도 보존한다. FE 난이도 중간. 구현 승인 대기. 제품·Jira·PR·배포 변경 없음.
