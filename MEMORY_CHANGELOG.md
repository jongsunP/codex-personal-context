# Memory Changelog

최근 지침·체크포인트 변경의 요약입니다. 현재 정책/상태의 정본은 해당 문서이며, 이 로그 전체를 매 시작에 읽지 않습니다.
[2026-10-16 이전 변경 이력](archive/memory-changelog-through-2026-10-16.md)은 필요한 과거 경위를 찾을 때만 읽습니다.

## 2026-12-17 관리자 VOC 안내 후속

- [DL-17999](projects/dentlink-notion-api-research.md)의 등록·수정 로딩과 조회·재시도 안내를 함께 정리했다. 릴리즈 PR #5098과 Ready for Deploy를 확인했다. 리뷰 후속으로 재조회 표시를 수정하고 두 스레드를 해결했다. 병합·배포 대기.

## 2026-12-17 주문 수정 PM 전달 및 대기

- [DL-17535](projects/dentlink-unified-notification-center.md) 사용자 답글 45837과 웹 배포 완료, 앱 별도 CodePush 미실행을 기록했다. PM 답변 후 사용자 요청으로 재개한다.

## 2026-12-17 치과앱 수정 조건 정정

- [DL-17535](projects/dentlink-unified-notification-center.md)에서 웹과 일치하는 현 배포본과 앱에만 보류 상단 Edit를 추가하는 #389를 구분하고 머지 권고를 철회했다. 사용자 요청으로 #389를 머지 없이 닫았다.

## 2026-12-17 치과앱 보류 주문 상단 Edit

- [DL-17535](projects/dentlink-unified-notification-center.md)에 상위 카드의 QA 제보, 상단 Edit와 본문 Review Order 연결, 변경 전후 검증, Ready for Deploy와 스테이징 미반영 범위를 기록했다. [치과앱 #389](https://github.com/Innvoaid/dentlink-app/pull/389)의 2.2.7 대상과 단일 커밋을 확인했다.

## 2026-12-17 치과앱 2.2.7 스테이징 재빌드

- [DL-17535](projects/dentlink-unified-notification-center.md)에 TestFlight·Firebase 등록, 양쪽 주문 수정 코드 확인, 이번 빌드에 적용한 서명·영상 모듈 대응과 READY FOR QA 전환을 기록했다. 개발 배포는 제외했다.

## 2026-12-17 관리자 VOC 후속 QA

- [관리자 VOC](projects/dentlink-notion-api-research.md) 릴리즈 PR #5092 병합과 사용자 배포 완료 확인 후 DL-17952·17998·17999를 READY FOR QA로 전환했다. 자동 확인은 종료했다.

## 2026-12-16 기공소 웹·앱 주문 상세 QA 배포

- [웹 #5084·앱 #72](projects/dentlink-lab-order-detail-dl-17717.md) 병합 확인. 웹 사용자 배포, 앱 1.1.1 스테이징·개발 CodePush 완료. 27건 READY FOR QA 전환. DL-17962 이미지 교체 및 DL-17978 기획 답변 대기.

## 2026-12-16 관리자 VOC QA 마감

- [관리자 QA 세 건](projects/dentlink-notion-api-research.md)의 PR #5085 최신 커밋까지 CodeRabbit 수정 요청은 없었다. 18시 40분 회차를 마지막으로 Jira 확인 예약을 삭제했다. 이후 릴리즈 병합을 확인하고 사용자 배포 완료 공유에 따라 세 건을 READY FOR QA로 전환했다.

## 2026-12-16 기공소앱 주문 상세 QA 누적 PR 개설

- [앱 QA 재개 지점](projects/dentlink-lab-order-detail-dl-17717.md#기공소앱-qa-재개-지점)에 DL-17944 거절 카드 색상, DL-17936 승인 대기 리메이크 배송 요약, DL-17947 출고·배송 완료 조회 링크와 일정 색상, DL-17955 피드백 알림 이동·푸시 링크 확정과 프로젝트 한정 기기 검증 지침, DL-17956 달력 표시 및 기존 당일 선택 차이, DL-17958 디지털 제작 완료일 강조와 이번 QA의 단위 검사 승인, DL-17959 피드백 배치, DL-17960 iOS 메모 한글 조합, DL-17961 짧은 주문의 탭 이동 및 임시 여백, DL-17968 피드백 수정·작성 최신순, DL-17970 CAD 원본 업로드 제외, DL-17973 이전 회차 추가금 이력, DL-17974 선택 시트, DL-17975 직원 글자 크기, DL-17976 배송 조회 밑줄 실측, DL-17977 상단 현재 상태만 표시와 승인 대기 CAD 제외 재확인, DL-17956 상태 변경 달력 새 시안, DL-17980 치과 의사 완료 터치와 오류 안내, DL-17981 상단 미지정 아이콘, DL-17982 제작 시작 달력·경고·지연 후 재선택, DL-17984 실물·디지털 조회 달력 희망일 월 진입, [PR #72](https://github.com/Innvoaid/dentlink-lab-app/pull/72)를 기록했다.

## 2026-12-15 기공소앱 리메이크 주문 배정 문구

- [DL-17718](projects/dentlink-lab-order-detail-dl-17717.md)에 담당자·책임자 변경 문구의 시안 대조, PR #71 병합, 스테이징·개발 양 OS CodePush 결과를 기록했다. 사용자가 수정 반영을 확인했고 정식 QA 결과를 기다린다.

## 2026-12-15 기공소 웹 주문 상세 릴리즈 병합 및 스티키 분리

- [웹 QA 재개 지점](projects/dentlink-lab-order-detail-dl-17717.md#기공소-웹-qa-재개-지점)에 #5072 병합본 일치, 사용자 배포 진행, 튜토리얼 검증과 별도 스태시 복원 기준을 정리했다.
- [스크롤 의존성 기록](DEVELOPMENT_STYLE.md#layout-table-and-scroll)과 [단계 안내 이동 검증](DEVELOPMENT_STYLE.md#interaction-components)을 보완했다. 기공소 주문 상세의 위치·시간 정책은 해당 화면에만 적용한다.

## 2026-12-15 기공소앱 주문 상세 시안 보완 배포 완료

- [PR #70 병합과 CodePush 배포 기록](projects/dentlink-lab-order-detail-dl-17717.md)을 남겼다. 1.1.1 대상 스테이징 iOS v87·Android v86, 개발 iOS v57·Android v56 활성 100% 확인. [플랫폼별 배포 확인 및 중복 실행 방지](projects/dentlink-app-onboarding.md#기공소앱-개발스테이징-codepush-순차-실행) 절차를 보완했다. 실기기 QA 대기.

## 2026-12-15 기공소 웹 DL-17717 시안 보완과 PR #5072 브레이크포인트

- [웹 검수·기존 기능·재개 지점](projects/dentlink-lab-order-detail-dl-17717.md)에 [PR #5072](https://github.com/Innvoaid/dentlink-client/pull/5072)와 링크톡 전체 스티키 검토를 기록했다. 웹 작업 브랜치 푸시·정식 PR 생성 완료. 병합·배포 전이다. 링크톡 고정은 미구현이다.
- [시안·QA 공통 기준](DEVELOPMENT_STYLE.md#web-and-app-visual-verification-2026-12-15)을 보완했다. 디자인 시스템 매핑, 실제 렌더링, 시안과 기존 조건부 기능 양방향 대조, 임의 판단과 미검증 범위 공개를 포함한다.

## 2026-12-15 기공소앱 릴리즈 병합 후 QA 브랜치 기준

- [작업 브랜치 유지 기준](SESSION_WORKFLOW.md#same-task-worktree-and-branch-continuity)에 병합 후 QA의 출발점과 PR 대상을 명시했다. [DL-17718 PR #70](https://github.com/Innvoaid/dentlink-lab-app/pull/70)은 이전 이력과 실제 차이를 구분해 확인했고 그대로 유지했다.

## 2026-12-15 기공소앱 DL-17718 시안 보완 PR #70 브레이크포인트

- [기공소앱 후속 검증과 조건별 표시 결정](projects/dentlink-lab-order-detail-dl-17717.md)을 기록했다. [PR #70](https://github.com/Innvoaid/dentlink-lab-app/pull/70)은 릴리즈 통합 후 112개 파일을 확인하고 리뷰 가능 상태로 열었다. 기존 배포본과 분리해 병합·CodePush 전 대기한다.

## 2026-12-14 기공소앱 DL-17718 실기기 실행 확인 및 QA 대기

- [양 OS 개발·스테이징 실행 확인](projects/dentlink-lab-order-detail-dl-17717.md)은 사용자 확인 범위로 기록했다. [이 Mac의 Match 자동 조회 절차](projects/dentlink-app-onboarding.md#기공소앱-ios-개발-testflight-서명)를 갱신했다. 추가 배포 없이 기능 QA 결과를 기다린다.

## 2026-12-14 기공소앱 개발 iOS 서명 절차

- [앱 배포 지침](projects/dentlink-app-onboarding.md#기공소앱-ios-개발-testflight-서명)에 Match와 아카이브 서명 오류 구분, 빌드 한정 프로필 지정·정리, 내부 테스트 확인 및 CodePush 재배포 판단을 기록했다.

## 2026-12-14 기공소앱 DL-17718 개발 iOS TestFlight

- [개발 iOS TestFlight 1.1.1 (1) 내부 테스트 가능](projects/dentlink-lab-order-detail-dl-17717.md). 이번 빌드 한정 서명 설정과 추가 CodePush 생략 근거를 기록했다.

## 2026-12-14 기공소앱 DL-17718 iOS 스테이징 배포

- [스테이징 v86 활성화 확인 및 QA 안내](projects/dentlink-lab-order-detail-dl-17717.md). DL-17718 READY FOR QA. 개발 iOS만 서명 설정을 기다린다.

## 2026-12-14 기공소앱 DL-17718 릴리즈 병합 및 Android 배포

- [공통 앱 지침](SESSION_WORKFLOW.md#dentlink-app-release-and-delivery-policy)에 패키지 지정 Yarn 명령과 순차 배포를 명시했다. [기공소앱 기록](projects/dentlink-lab-order-detail-dl-17717.md)에 Android 개발·스테이징 배포와 iOS 서명 재개 지점, DL-17871의 승인된 예외 및 개발 완료를 반영했다.

## 2026-12-14 기공소앱 DL-17718 피드백 연동 및 병합 전 점검

- [앱 PR #67과 검증 기록](projects/dentlink-lab-order-detail-dl-17717.md) `e31a112c`까지 푸시. DL-17718 개발 완료, DL-17871 푸시 유형 구분은 진행 중이다. 피드백 읽음·빠른 접기·기기 간 QA 주의사항을 [개발 가이드](projects/dentlink-lab-order-detail-development-guide.md)에 반영했다. 병합·배포 전.

## 2026-12-14 기공소 웹 DL-17717 릴리즈 병합

- [웹 PR #5055](https://github.com/Innvoaid/dentlink-client/pull/5055) 병합 커밋 `8bdbc4002`와 최종 검토본 일치를 확인했다. [QA 재개 기준](projects/dentlink-lab-order-detail-dl-17717.md)과 관리자 VOC 표시 원칙을 갱신했다. 사용자가 배포를 직접 진행했다고 공유했다. 웹은 QA 이슈 접수 시 재개한다.

## 2026-12-14 기공소앱 주문 상세 DL-17718 · Amplitude DL-17876

- 앱 #67 `8434ef96`까지 푸시, [분석 이벤트 10종·사용자 확정 예외·검증과 재개 지점](projects/dentlink-lab-order-detail-dl-17717.md)을 기록했다. DL-17876은 Ready for Deploy, 피드백은 별도 대기.
- [공통 지침](DEVELOPMENT_STYLE.md#dentlink-amplitude-events)에 맞춰 [앱 가이드](projects/dentlink-lab-order-detail-development-guide.md)와 이전 진행률 기록을 정리했다. 노션 11개 행은 개발 완료이며 앱 PR에 CodeRabbit 지적은 없었다.

## 2026-12-14 DL-17535 릴리즈 PR 생성

- 12/10의 머지 기록을 정정하고 [치과웹 #5056·치과앱 #385의 검증 결과와 재개 지점](projects/dentlink-unified-notification-center.md)을 기록했다.

## 2026-12-14 기공소앱 DL-17718 후속 수정과 검증

- 기공소앱 주문 상세 [PR #67](https://github.com/Innvoaid/dentlink-lab-app/pull/67) 후속 4건을 `c2cbde20`까지 푸시했다. 두 역할 본인 우선, 치과의사 검색, 첨부·메모·타임라인, 기공소 PVS 요금 제외를 반영했다. [기기·테스트 결과 및 남은 QA](projects/dentlink-lab-order-detail-dl-17717.md)를 기록했다.

## 2026-12-14 기공소앱 DL-17718 PR #67 생성

- 기공소앱 주문 상세 [PR #67](https://github.com/Innvoaid/dentlink-lab-app/pull/67)을 `release/v1.1.1` 대상으로 열었다. [검증 범위와 후속 작업](projects/dentlink-lab-order-detail-dl-17717.md)을 앱 전담 채팅에 인계했다.

## 2026-12-11 기공소앱 DL-17718 웹 인계 반영·타 기공소 배너 91df858 · 지침 추가

- 공정 이력 1014, 덴처 로딩·시안, 제품 요약 mono900, 타 기공소 조회 전용 배너(새 앱 시안), LOD-020 정정 푸시. DEVELOPMENT_STYLE "Figma And QA"에 특정 상태 예시 프레임 해석 규칙 추가. 후속 6110099(굵은 라벨 mono900·리메이크 보라 테두리) 푸시, 타 기공소·달력은 웹 대조 결과 변경 없음. DEVELOPMENT_STYLE에 "최신 시안 우선"·"타 기공소는 웹 조건 대조" 규칙 추가. 12/11 최종 검토(c8a8862): 앱 FE 개발 완료, BE 대기·QA만 남음, 연관 피드백 펼침 웹 차이는 웹에 전달. 상세는 체크포인트 맨 위.

## 2026-12-11 기공소앱 DL-17718 앵커 탭 선택 규칙 통일 fa1cfc5 · 지침 추가

- 손 스크롤 시 의사 정보 건너뜀 → 끝 한 화면에서 기준선을 비례 이동하는 단일 규칙, 탭 클릭은 끌기 전까지 고정. DEVELOPMENT_STYLE "Layout, Table, And Scroll"에 스크롤 연동 탭 원칙 추가. 상세는 projects/dentlink-lab-order-detail-dl-17717.md.

## 2026-12-11 기공소앱 DL-17718 추가 정보 하단 영역 b17ce62

- 사용자 결정: 하단 최소 높이 제거, 탭 이동 시 펼쳐 공간 확보, 마지막 탭 제목 위치는 감수·튐 없음이 요구. 임시 채움+부드러운 스크롤로 구현, iOS·Android 확인. 상세는 projects/dentlink-lab-order-detail-dl-17717.md.

## 2026-12-11 기공소앱 E2E·Amplitude 후속 DL-17876·17877·17871

- 앱: 주문 상세를 거치는 기존 Detox 2곳을 네이티브 화면 기준으로 고치고 `relatedorder_toggle_click` 추가(95e6978 푸시). 세 카드에 앱 상황 댓글, 상태는 웹 에이전트가 이동. 웹 인계는 projects/dentlink-lab-order-detail-dl-17717.md 맨 위.

## 2026-12-11 기공소앱 DL-17718 상단 카드 진행 단계 7583fc9

- Mimi 194:18574 댓글 반영: 상태 줄에 지난 단계 표시(웹 pastSteps 규칙). 412:48442 펼침 조건은 Mimi 답글로 확정. 상세는 projects/dentlink-lab-order-detail-dl-17717.md.

## 2026-12-11 기공소앱 DL-17718 앵커 탭 추가 정보 이동 7597d75

- 마지막 섹션(추가 정보)에 화면 높이만큼 최소 높이를 잡아 탭 이동 위치·접을 때 튐·탭 선택을 보완. 구현 방식이라 디자이너 확인 불필요로 사용자 합의. 상세는 projects/dentlink-lab-order-detail-dl-17717.md.

## 2026-12-11 기공소앱 DL-17718 하단 바 안전 영역 2fe28de

- 주문 상세 하단 바를 앱의 다른 하단 고정 버튼 바와 같은 방식(iOS max(하단 영역, 20), Android 하단 영역 + 20)으로 바꿔 커밋·푸시. 홈 바에 걸리던 문제 해결.

## 2026-12-10 기공소앱 DL-17718 연관 피드백 펼침 d0a4a64

- 사용자 결정 "시안 설명이 있으면 설명이 맞다"에 따라 연관 주문 피드백을 검토 중·취소 주문만 펼친 채 시작하도록 바꿔 feat/DL-17718 d0a4a64 커밋·푸시. 확인할 것 없음.

## 2026-12-10 기공소앱 DL-17718 시안 최종 점검 7d4f943

- 반영 전 시안 최종 점검(그림·설명·댓글): 시트 하단 여백·담당자 순서·파일 행·피드백 코멘트 2줄·추가금 등록 버튼 보완 후 feat/DL-17718 7d4f943 커밋·푸시. 412:48442 연관 피드백 펼침 조건은 사용자 확인 대상.

## 2026-12-10 치과앱·치과웹 DL-17535 대기

- [작업 기록](projects/dentlink-unified-notification-center.md)에 리메이크 제한, Jira 최종 댓글, 전용 기기·터미널 종료와 QA·배포 재개 조건을 정리했다.

## 2026-12-10 기공소앱 DL-17718 커밋·푸시 3f03a14

- 시안 재확인·담당자 안내·피드백 화면·사진 확대·연관 접힘·DLOS 색을 feat/DL-17718 3f03a14로 커밋·푸시. PR 미생성. 프로젝트 파일 "DL-17718 현재 상태"로 최신 메모 정리.

## 2026-12-10 기공소앱 DL-17718 색 DLOS 정리·남은 것 메모

- 바로가기 점·메모 링크 DLOS 적용, DLOS 아닌 곳은 메모만. 남은 것·확인할 것은 프로젝트 파일 최신 메모.

## 2026-12-10 기공소앱 DL-17718 담당자 안내·피드백 화면

- 미커밋: 담당자 시트 안내(리메이크 회차 포함)·현재 회차 담당자 판단, 피드백 두 섹션·"피드백" 탭(데이터는 BE 대기라 제품 미노출). 현재 FE 범위 완료.

## 2026-12-10 Figma 시안 그림 우선 원칙

- DEVELOPMENT_STYLE.md Figma And QA에 추가: 그림(프레임·컴포넌트 변형)이 기준, 컴포넌트 설명은 부수적·초안일 수 있음. 모든 작업 적용.

## 2026-12-10 기공소앱 DL-17718 판단 8건 반영

- 미커밋: DLOS 색상 체계 앱 팔레트 추가·주문 상세 적용, 여백·탭 문구·하단 바·첫 글자 아바타·포커스 링. 디자이너 재확인 4건 위치는 프로젝트 파일 참조.

## 2026-12-10 기공소앱 DL-17718 시안 이탈 수정

- 미커밋: iOS 시트 위 미리보기 수정, 디자인 이탈 13건과 치식도 시트 헤더 수정, 양 OS 확인. 판단 대기 8건은 프로젝트 파일 참조.

## 2026-12-10 기공소 주문 상세 웹·앱 공통 참조 섹션

- projects/dentlink-lab-order-detail-dl-17717.md 맨 위에 모든 에이전트용 확정 결정 요약 추가(책임자·담당자 탭 트리거와 책임자 없음 처리, 미지원 기능 숨김, Q21~Q30, 로컬 확인 팁). PROJECTS.md에 읽기 지시 추가.

## 2026-12-10 브레이크포인트 정리 형식 지침화

- 사용자 "지금 정리 아주 좋아, 계속 유지": SESSION_WORKFLOW.md Wrap-Up 아래 Breakpoint 절 추가(FE 잔여 확인 → 작업 브랜치 커밋·푸시 → 정해진 제목의 요약 → 기록 원격화, PR은 사용자 결정).

## 2026-12-10 기공소앱 DL-17718 브레이크포인트

- `origin/feat/DL-17718` `2553a0c` 커밋·푸시, PR 미생성. 남은 일·공유 정보·임의 판단은 projects/dentlink-lab-order-detail-dl-17717.md 브레이크포인트 블록.

## 2026-12-10 기공소앱 주문 상세 미지원 기능은 숨김(디자이너 확정)

- 주문 상세에서 지원하지 않는 기능은 안내창 대신 버튼을 숨긴다. 반영 완료. 링크톡은 별도 기능이라 이번 작업과 무관. 상세는 projects/dentlink-lab-order-detail-dl-17717.md.

## 2026-12-10 기공소앱 DL-17718 시안 2차 재확인·Android 확인

- 시안 설명·새 프레임 기준 누락 반영: 리메이크 앵커 탭, 추가 정보 접힘·자동 펼침·묶음, CAD 접힘+기공소 전용 배지, 맨 위로 버튼, 리메이크 블록 순서. "앱에서 리메이크 안됨" 댓글은 Q26과 같음.
- iOS·Android 로컬 DEV 확인 완료, 미커밋. 상세는 projects/dentlink-lab-order-detail-dl-17717.md.

## 2026-12-10 기공소앱 DL-17718 iOS 기기 확인·보완

- 앵커 탭 위치 오류·전체 화면 상태바 배경막 수정, 메모를 새 시안(위쪽 입력 카드, 웹 메모 패널 구조)으로 교체. 미커밋.
- 사용자 결정: ZIP 다운로드는 이번 범위에서 제외(앱 문서 Q28·이력 기록).

## 2026-12-10 기공소앱 DL-17718 Figma 재확인 반영

- 12/10 시안(바로가기 줄·앵커 탭·하단 바 링크톡+상태 변경·바로가기 4개 전체 화면)을 반영, 더보기 시트 제거. 추가 정보 항목·ZIP·전체 화면 방식·피드백 보류는 앱 문서 Q27~Q30. 미커밋, 기기 확인 전.

## 2026-12-09 기공소앱 DL-17718 사용자 결정 반영

- "시안은 디자인 참조, 로직·정책은 웹/치과앱 기준" 원칙으로 치식도 시트 구현, 메모 첨부 500MB, 비활성 버튼 통일, 배송 일정 웹 규칙 적용. 시안과 다른 항목은 앱 문서 Q21~Q26. 더보기 위치 질문 답 대기, 미커밋.

## 2026-12-09 기공소앱 DL-17718 앱 시안 전체 반영

- Figma 앱 시안이 섹션별로 전부 들어와 임시 UI를 교체(6개 영역 병렬 후 통합, i18n 25키). 치식도 시트·리메이크 요청 버튼은 제외, 판단 대기 항목과 재개 순서는 체크포인트 "현재 상태" 맨 위. 미커밋.

## 2026-12-09 기공소앱 DL-17718 추가금 키보드 수정·액션 점검

- 사용자 지시로 Android 추가금 사유 입력 시 하단 버튼이 키보드에 가리던 문제를 고치고(미커밋 3파일), 디자인 제외 주문 상세 액션을 최종 전송 직전까지 Android에서 점검했다. 웹과 다른 동작이나 새 버그 없음, DEV 데이터 변경 없음. 체크포인트 “현재 상태” 절 맨 위와 PROJECTS.md 한 줄 갱신.

## 2026-12-09 기공소앱 DL-17718 로컬 DEV 기기 확인

- 사용자 "확인 진행" 지시로 iOS 시뮬·Android 에뮬 DEV 빌드에서 주문 상세를 확인하고 버그 4건(통화 null 표시, 바텀시트 5개 0높이, 환자 생년월일, 상태 변경 후 환자 케이스 상태칩)을 고쳤다(미커밋). DEV 주문 1000000119 상태를 제작 중으로 바꿈. 체크포인트 “현재 상태” 절과 PROJECTS.md 한 줄 갱신.

## 2026-12-09 기공소앱 DL-17718 2단계 화면 구현

- 사용자 자율 진행 지시로 주문 상세 네이티브 화면 전체(섹션·레일 시트·상태 변경 흐름·액션 시트·i18n)를 앱 워크트리에 구현했다(미커밋, 기기 확인 전). 임의 판단은 Parity 문서 Q15~Q20과 체크포인트 맨 위 “현재 상태” 절에 기록. PROJECTS.md 한 줄 갱신.

## 2026-12-08 기공소앱 DL-17718 1단계 구현

- 사용자 "1단계 시작" 지시로 시안 없이 가능한 API 계층·노출/계산 로직(Jest)·진입 파라미터·딥링크 테스트를 앱 워크트리에 구현했다(미커밋). DEV 테스트 계정 조회로 하위 API에 로그아웃 403이 없음을 확인했다. Parity 문서 In Progress·42행 Approved·Q11~Q14 추가. 체크포인트 “현재 상태” 절 맨 위와 PROJECTS.md 한 줄 갱신.

## 2026-12-08 기공소앱 DL-17718 플래닝

- **플래닝 마감.** 흩어진 결정을 체크포인트 맨 위 “DL-17718 기공소앱 주문 상세 네이티브 전환 — 현재 상태” 한 절(상태·재개 시점·위치·원칙·범위·치과앱 레퍼런스·구현 메모·순서·남은 것·위험·재개 절차)로 통합하고, 이전 중간 기록은 아래로 내렸다. PROJECTS.md에 한 줄 추가. 제품 repo 변경 없음.

- [기공소 주문 상세 체크포인트](projects/dentlink-lab-order-detail-dl-17717.md) 맨 위에 앱 시안 새 파일, 현재 WebView 구조, API·웹 전용 동작 차이, 예비 공수와 결정 대기 3건을 기록했다. 이어서 사용자가 전체 네이티브·주문 상세 흐름 WebView 제거·웹 액션 전부 개발로 결정해 범위(A 상세·액션, B 이동 화면, C 링크 연결)와 예비 3~4개월을 갱신했다. 제품 변경 없음, 구현 지시 대기.
- 같은 날 공수를 에이전트 연속 작업 기준(목표 1주, 개발 4~5일)으로 정정하고, 범위를 주문 상세 WebView 대체만으로 확정했다. 기공소앱 워크트리에 치과앱과 같은 형식의 Parity 문서 3개(`docs/migration/`)를 작성했다(전 행 Draft, 제품 repo 미커밋). 이어서 열린 질문 7건(Q2·3·5·6·7·9·10) 결론을 사용자 승인으로 반영했고, Q1·Q4·Q8만 디자인·데이터팀 답을 기다린다. 재개용으로 프로젝트 파일 맨 위에 “현재 상태 · DL-17718 재개 요약”(위치·정본 문서·범위·결론·구현 메모·다음 단계)을 추가했다. 이어서 핵심 원칙 “WebView 역할만 앱으로, 안내창 등 팝업은 앱 자체 구현”을 추가했다. WebView는 대체 불가한 다른 회사 뷰어(exocad 3D HTML·외부 디자인 링크)에만 남긴다는 기준도 추가했다. 최종 방향(본문·액션·팝업 네이티브, 보기 전용 뷰어만 기존 WebView, obj·glb 다운로드만, as-is/to-be 52행 중 47 네이티브)을 사용자 확인으로 “앞으로의 방향”으로 확정해 프로젝트 파일 재개 요약과 Parity 문서 15절에 남겼다. 이어서 치과앱 #376 방식으로 정렬했다(미지원 액션 버튼 숨김, 403·이벤트·타임라인·미리보기 대상 동일, 52행 중 42 네이티브).

## 2026-11-27 동일 작업의 워크트리·정식 브랜치 유지

- 사용자 명시 지시: 같은 기능의 릴리즈 PR·충돌 해결을 이유로 별도 작업 폴더나 릴리즈 접미사 정본을 만들지 않는다. 기존 작업 폴더 하나와 정식 브랜치를 계속 사용하며, 실제 별도 작업이 필요할 때만 이유 설명 후 승인받는다. 백업 ref와 별도 checkout을 구분한다.
- AGENTS·SESSION_WORKFLOW의 **Same-Task Worktree And Branch Continuity**·DEVELOPMENT_STYLE에 반영했다. 정리 완료는 코드/브랜치뿐 아니라 실제 폴더·Git 등록·PR·채팅 persisted cwd까지 확인한다. 기본 경로 보호를 삭제·DB 수정·가짜 폴더로 우회하지 않으며 도구 제한은 미완료로 기록한다. DL-17583의 구체적 진행은 해당 프로젝트 정본에 기록한다.

## 2026-11-26 LBX 스테이징 병합·사용자 배포 완료 후 대기

- [LBX 체크포인트](projects/dentlink-client-lbx.md)에 PR #4966 MERGED(`c2c9d5174`)와 사용자 보고 배포 완료를 반영했다. 원본 `feature/DL-16387@5237f2c6d` 로컬/원격 일치·clean 확인. 운영 홀드와 원본 보존을 유지하고, 앞으로 별도 환경 배포는 사용자 요청 시 준비한다. 배포 결과 추가 조회 없이 대기하며 Claude 메모리도 갱신했다.

## 2026-11-26 LBX 원본 최신화 및 별도 스테이징 PR 준비

- [LBX 체크포인트](projects/dentlink-client-lbx.md)에 원본5237f2c6d, 별도 전달4ff9816c6, [PR #4966](https://github.com/Innvoaid/dentlink-client/pull/4966) OPEN/MERGEABLE과 검증을 기록했다. 최신 master를 원본에 병합하고 삭제된 LBX DTO10개만 복원했다. 실제 Admin11개 변경으로 자동 배포 조건을 확인했으며 현재 stage 삭제는 불필요했다. 원본 보존·운영 홀드·사용자 병합/배포 경계를 유지하고 Claude 메모리에도 기록했다.

## 2026-11-23 앱 미지원 조사 세션의 DL-17202 내용 갱신

- Jira 본문·댓글을 다시 읽고 기존 Credits·Statements에 추가된 Payment History 조회와 Statements View 연결을 [앱 기능 차이 조사 기록](projects/dentlink-mobile-web-app-parity.md)에 반영했다. Jira 상태 완료를 확인했으며 Claude 메모리에도 같은 범위를 기록했다. 실제 구현·외부 문서 변경 없이 대기한다.

## 2026-11-23 이번 릴리즈 로컬 정리(상용 배포 전환)

- 머지 완료된 worktree 4개(내 웹 알림센터 1, Codex 3)·로컬 브랜치 14개 삭제, 시뮬레이터 종료. 세 저장소 메인 checkout만 남음. 정본 [dentlink-fe](projects/dentlink-fe.md).

## 2026-11-23 DL-17533 QA 보완 배포

- 밑줄색·탑 버튼(결제 내역·Statements)·검색/필터 함께 스크롤. 앱 #360 머지, CodePush STG v362/v361·DEV v160/v160. 정본 [통합알림센터](projects/dentlink-unified-notification-center.md).

## 2026-11-23 DL-17533·DL-17590 배포 마감

- 웹·치과앱 release 머지, 치과앱 CodePush STG v361/v360·DEV v158/v158. Jira 댓글·DL-17202 제목/설명 갱신, 로컬 worktree·브랜치 정리. 정본 [통합알림센터](projects/dentlink-unified-notification-center.md).

## 2026-11-23 앱 기기 테스트 기본 환경 = 로컬 DEV

- 사용자 지시: 따로 지시가 없으면 앱 시뮬·에뮬 확인은 항상 로컬 DEV 빌드·DEV API·DEV 테스트 계정. STG는 배포·QA 대상 기준으로 유지. 정본 SESSION_WORKFLOW Local Development And User Preview.

## 2026-11-23 DL-17533·DL-17590 PR

- 치과 앱 결제 내역 조회 화면·Statements View·딥링크(PR dentlink-app#359 → release/v2.2.5), 마침표 통일(앱 동일 PR, 웹 dentlink-client#4940 → release/v1.94.0). 미머지·미배포. 정본 [통합알림센터](projects/dentlink-unified-notification-center.md).

## 2026-11-23 DL-17548 QA 확인

- 앱 주문 상세 표시는 웹 배포 후 정상(사용자 확인), 코드 수정 없음.

## 2026-11-23 알림센터 이번 release FE 작업 마감

- DL-17557·DL-17548 READY FOR QA(사용자 변경). 이번 release FE 작업 완료, DL-17548 worktree·로컬 브랜치 정리. 정본 [통합알림센터](projects/dentlink-unified-notification-center.md).

## 2026-11-23 알림센터 앱 CodePush·로컬 정리

- 치과 STG v360/v359·DEV v157/v157, 기공소 STG v76/v76·DEV v54/v53(release 기준, DL-17548 치과 포함). 웹 배포는 사용자. 머지된 로컬 브랜치 정리. 정본 [통합알림센터](projects/dentlink-unified-notification-center.md).

## 2026-11-23 알림센터 FE 관리 타입 pushEnable 정리

- 웹 PR #4938(→ release/v1.94.0, 머지 620d0187e): user/employer/api.types.ts의 pushEnable 8곳·pushEnable 전용 미사용 DTO 제거. 앱은 대상 없음. 정본 [통합알림센터](projects/dentlink-unified-notification-center.md).

## 2026-11-23 새 worktree 로컬 env 자동 복사

- 사용자 재확인: worktree를 새로 만들면 묻지 않고 메인 worktree의 로컬 `.env*`(Git 무시·미추적, example·산출물 폴더 제외)를 내용 비공개로 같은 경로에 복사. SESSION_WORKFLOW Local Env Inheritance 보강, Claude는 `~/.claude/scripts/copy-worktree-env.sh` 사용. DL-17548 웹·치과앱 worktree에 적용(웹 6개·앱 1개). 팀 env 규칙의 나머지는 그대로.

## 2026-11-23 DL-17548 CP Retention Type SCRP 분리 (release 머지)

- 웹 PR #4936(feat/DL-17548 → release/v1.94.0, 7d26fd299), 치과앱 PR #358(feat/DL-17548 → release/v2.2.5, bfd56b90, main 포함 확인한 release 기준). 사용자가 release에 머지(웹 dfc69f578 15:27, 앱 ebb4febfd 15:26 KST), 배포 전. Jira DL-17548 제목 "[FE] Case Preference Retention Type SCRP 선택지 분리 (웹·치과앱)"로 변경, 상태 Ready for Deploy("요구사항에 대해 개발 완료"), 결과 댓글 45248 작성. 사용자 지시로 E2E 가드 SKIPPED 기록.
- 두 SCRP 모두 주문 옵션 "SCRP (Screwmentable)" 연결(기본안), 기존 SCRP는 Crown Cemented로 표시. 생성 모델 미재생성(FE 타입 계층). 웹 카드 제목 480px 이상 nowrap(디자인 400px 카드에서 1px 초과).
- API: DEV에서 새 값 저장·조회 확인, STG는 400(BE #2744 develop 대상 미머지). BE와 함께 배포 필요.
## 2026-11-23 구 알림 API 잔여 정리

- BE 삭제 예정 10개 API 실제 호출 없음 확인, 미사용 코드 정리 PR: 치과 #357, 기공소 #53, 웹 #4935(feat/DL-16140-api-cleanup). 생성 파일은 BE 삭제 후 재생성.

## 2026-11-23 DL-17557 구현

- 권한 OFF에도 푸시 실제 값 기존 색 표시, 양앱 PR #356·#52(release/v2.2.5·v1.0.6), 미배포. 기공소 appServiceIsolation 테스트 기존 실패(DL-17541 여파) 발견·보고.

## 2026-11-20 Lab 번역 시트 운영 중단 확정

- 사용자 확정(모든 에이전트): 시트 미운영, 기존 ko/en JSON이 정본 데이터, generate/check/audit 미사용. `generate:i18n`은 JSON 2,086 key를 지우므로 실행 금지. dentlink-client 시트 코드 제거안 검토 완료(구현은 지시 대기), Lab 앱은 해당 없음. SESSION_WORKFLOW·PROJECTS·dentlink-client-i18n 갱신.
- 이어서 사용자 지시로 웹 시트 연동 제거 PR #4928(→release/v1.94.0, c0cb9b998) 생성. 빌드·타입 통과, E2E 가드 NO_IMPACT. 리뷰·머지 대기.
- 사용자가 PR #4928 머지(16:41, squash 471e4032b → release/v1.94.0). worktree·로컬 브랜치 정리, 원격 브랜치는 유지. Jira 없음.

## 2026-11-20 DL-17557 검토

- 권한 허용 후 푸시 전부 ON 제보 = 서버 ON 값이 권한 OFF 중 회색 표시되던 것. 기획서상 기획된 동작. 권장 표시 수정, 기획자 답변 대기, 수정 보류.

## 2026-11-20 DL-17541 후속

- 소속 목록 재확인 보완 양앱 PR #355·#51, CodePush STG→DEV(치과 v359/v358·v156, 기공소 v75·v53/v52). BE 답변으로 원인 후보 정리. 대기.

## 2026-11-20 알림센터 마감 (브레이크포인트 2)

- 양앱·웹 release 머지, 앱 STG·DEV 배포, Jira 최종 확인 이상 없음. FE 할 일 없음, QA 대기 DL-17541·17542, 의도적 보류 DL-17535·17533·17469. 대기.

## 2026-11-20 알림센터 이후 STG만

- 사용자 지시: 웹·앱 DEV는 신경 쓰지 않고 이제 STG만. 웹 PR #4927 머지, 웹 STG(release/v1.94.0)는 사용자 직접.

## 2026-11-20 양앱 PR 머지·release STG 배포

- PR #354→release/v2.2.5, #50→release/v1.0.6 머지(사용자). release에서 STG만 CodePush: 치과 v358/v357, 기공소 v74/v74. 웹 PR #4927 대기.

## 2026-11-20 DL-17542 보완·리뷰 반영

- 모두 읽음 낙관적 업데이트(치과 fbead3ea·기공소 d485f19·웹 PR #4927), PR #354 CodeRabbit 4건 반영(4a821c24, 기공소 fc18c7d). 이번 분 미배포.

## 2026-11-20 DL-17545·17541·17556 구현

- 양앱 feat/DL-16140 커밋·푸시(치과 cf078f94, 기공소 f7cf609), 이후 CodePush 치과 STG v357/v356·DEV v154, 기공소 STG v73·DEV v51/v50, PR 본문 갱신. DL-17542는 Jira 정리 댓글. 바텀시트 최대 높이 공통 85% 상수 도입.

## 2026-11-20 DL-17541·17542 검토

- 17542는 앱 코드 동기화 문제 없음(BE count 지연 후보, 정리만), 17541은 첫 시도 실패 후 재시도 성공 추정 → 재현 후 single-flight 수정 예정. 둘 다 재개 지시 대기.

## 2026-11-20 DL-17545 원인 확인·앱개발자 공유

- 안드로이드 홈 벨 클릭 취소 원인을 RN sticky 헤더·Pressability 코드로 확인, 사용자가 Slack으로 앱개발자에게 공유. 수정(홈 헤더 스크롤 분리)은 응답 후 사용자 지시 시 재개.

## 2026-11-20 Claude 세션 기본 폴더

- 사용자 지시(Claude Code): 따로 지정하지 않으면 조사·구현 포함 모든 새 세션 cwd는 `~/Repository`(집 `~/repository`). 구현 세션 예외 권고에도 전체 적용 선택. 구현은 Git으로 만든 `feat/<Jira>` worktree 절대경로를 브리프에 적고, repo CLAUDE.md·PR 전 E2E 가드는 세션이 직접 수행. AI_WORKFLOW Claude Code Mapping·Claude 개인 CLAUDE.md/메모리 반영.

## 2026-11-20 디자인 Reject 캡처 exocad 제보 조사

- Slack 제보(New York DMD) 조사: Amplitude상 Windows Firefox160에서 HTML 복제 캡처(captureHtmlIframePreview)가 바로 성공해 exocad WebGL 모델이 빠진 이미지가 됨을 로컬 승인1834로 재현. Chrome158은 blob foreignObject 오염으로 복제 실패→화면공유 허용 시 모델 정상 캡처(단순 data URL 전환 금지). 사용자 실제 Mac Firefox159 재현 확인 후 DEV Team/Development Documents에 팀 공유 노션(https://app.notion.com/p/41ece072e82f816c8172eb1abe39a91f, 재현 사진·Amplitude 근거·후보) 작성. 수정·커밋·배포 없음, 방향은 사용자가 팀 회의 후 결정. Claude 메모리 project_design_reject_capture_exocad_20261120.

## 2026-11-16 알림센터 Swagger 후속 마감

- displayAuthorities 실제계약 연결을 Web/Office/Lab에 검증·커밋푸시. 기존PR/Jira 작업정의 정리, 배포없음. 사용자 최신 요청대로 필요한검증만 수행하고 리뷰폴링/기기전체QA 반복없이 오늘종료. 새디자인과 내일리뷰 재개점은 통합알림센터 정본에 기록.

## 2026-11-13

- 해외 포털 홈 대응안 마감: 사용자 요청으로 최종 노션을 1회 점검, 추가 수정 없이 유지. 상황 3행·FE 작업 5행·관련 GET 3개·원인 미확정·사전 검토 결론 확인. 취소/수정 후 목록은 개발 시 필요한 경우만 보완하며 실제 개발·실행 검증 없이 대기. Git·Claude·Codex에 최종 상태 기록.

- 공유 문서 공통 지침 확정: 상세 요청 전까지 최종 홈 대응 노션처럼 짧고 쉽게 작성하며, 누락은 기존 형식으로 간단히 보완한다. 노션 요청은 실제 노션에 저장하고, 사용자가 직접 게시할 댓글·슬랙 스레드 등은 별도 요청 없이도 전체 완성본을 코드블록 하나로 제공한다. AGENTS·SESSION_WORKFLOW와 Claude/Codex 메모리에 반영. 외부 발송 권한은 확대하지 않음.

- 브라우저 지침 전달 대상 정정: 사용자 의도는 통합알림센터와 해외 포털 API 조사였다. 누락된 통합알림센터세션에 추가 전달 완료. 이미 보낸 마케팅 동의 메시지는 사용자 요청대로 유지하며 메모리의 대상/조사 한계를 정정했다.

- 브라우저 표시 지침 보완(사용자 승인): 일반 조사·자동화는 이용 가능한 인앱/비표시 우선. 외부 visible은 직접/실시간 관찰 요청 또는 실제 기술적 필요 시 사용한다. 기존 CfT 우선은 격리 선택이며 창 표시 의무가 아님을 AGENTS·SESSION_WORKFLOW·AI_WORKFLOW에 명시했다. 반복 생성/종료·포커스 이동을 피하고 visible:false와 실제 OS 표시를 구분한다. 두 최근 세션에 지침만 전달하며 업무 재개/진행 폴링은 하지 않는다. 상세 확인 한계는 FE 조율 기록에 둔다.

- 오전 재개/추가검토: 세제품원격일치·clean, 구필터API 활성호출0·AsyncStorage 분리/권한유지 확인. Figma최신댓글·실제일반/알림선택대조에서 미반영2건(일반소제목 Your Other Offices, 알림숫자999표시기준) 확인, 공통레이아웃은기반반영됨. 프로필토글은디자이너명시보류. Jira parent/설정/본인하위19개 신규변경없고BE45009/44994대기. 제품수정/실행/배포없음,개인·Claude에다음작업기록.

- 사용자 오늘작업 마감 지시: 최신3제품 clean/원격추적일치 재확인, 완료범위와 BE45009 실제발송/44994노출키 답변대기·재개순서 명시. 후속재배포없음, 기존PR/별도잔여경계유지. 개인·Claude·Codex 마감기록후자동감시없이대기.

- 11/12 요청 후속 마감: Figma의 기존 확정 UX대로 알림설정 상위 OFF/ON에 하위전체값도 동시변경하도록 Web17699c5e6/Officef152f6c/Labdd1368c 수정·검증·push. 대상외값보존·실PUT기반하위readback확인, 웹2서비스/양앱양OS 실제저장과전체원복, 관련29/57/14 tests. 정상channels[]가아닌 생략/손상처리를지적한이전리뷰원문구분, 사용자Jira45009공유확인. 저장가능확인/실제발송BE답변구분. PR유지·재배포없음, 개인/Claude/Codex기록후대기.

## 2026-11-12

- 알림센터 후속 사용자 승인: Office 조회필터를 기존 로컬 저장소로 분리·구 API 호출/고아 체인 제거, 계정·소속 경계와 늦은 복원 보완 후9d3b54e push. 관련29 tests·양OS실제 OWNER/제어MEMBER 검증, 알림 설정 쓰기0·서버값불변. PR유지·미배포. channels[]정상단독/플랫폼키대기를 명확히 하고 상위OFF의 전채널발송차단은 BE확인1건으로 구분. 개인·Claude·Codex 기록 후 대기.

- 알림센터 실제 설정 GET/PUT/화면 대조 및 이전 resolved 리뷰의 유사 누락 확장 감사. 웹2종/양앱 양OS 실제 저장·전체 값 원복 확인. Office 금융 null 행 통과를 발견·수정해 Retry복구 양OS 확인 후94334d2a push, Web테스트500줄규약 분리2a65e8eec push, Labd018b85 추가수정없음. 빈 알림 helper Figma원문 확인, 플랫폼키44994·FILE통합17420 대기. 배포없음. 공통 Feedback And Completion에 같은 실패유형 확장검토 원칙 추가; 개인/Claude/Codex 기록 후 대기.

- 통합알림센터 감사 후 사용자 승인 DEV 전달 마감: 웹 #4884→develop e72bbafbee, Clinic/Lab Actions 시작1회 확인. Office2.2.4 양OS v143, Lab1.0.5 iOSv42/Androidv41 활성화. 기존 검토 PR 유지. CodePush 공용tmp 충돌은 격리 재발행으로 복구, Lab iOSv41 롤백 금지·기기 수신 미확인. SESSION_WORKFLOW에 기본순차/TMPDIR 격리 규칙. Jira 설정 본문·하위 진행 기록, 실제 후속6건 DL17415~17420 To Do, SP/타인/부모 무변경. 개인/Claude/Codex 기억 갱신 후 대기.

- 통합알림센터 사용자 승인 전체 규약/요구사항 감사 후 Web7e23e709b·Officea624b598·Labd018b85 push. 임의 문구/구조·앱 StyleSheet·헤더/배송 랜딩 누락 보완 및 최종 웹/양OS 확인. 최신 Jira 설정 계약 대조, Lab 리뷰 resolve, 밀링 FILE 별도 통합1건/BE 노출키 보류. 기존 PR 유지·배포 없음. 웹 models와 UI 경계 지침 보완, 개인/Claude/Codex 기록 갱신. 상세는 프로젝트11/12 review 문서.

- 다음 앱 작업 에이전트가 먼저 할 일: 앱 개발자 리뷰 기준으로 기공소앱·병원앱 작업 지침 재점검(AGENT_INBOX "모든 에이전트", 정본 최상단).
- 알림센터 리뷰 대응 세 브랜치 push 완료(웹 E2E 가드 SKIPPED, 사용자 지시).
- 알림센터 저녁 마감: 웹 리뷰 대응 로컬 커밋 7968ad66b(push 전), 앱 리뷰 대응 미커밋(검증 완료·패치 백업), 남은 일 6개를 정본 최상단에 기록.
- 사용자 지적: 앱 미리보기를 띄울 때 Reactotron 실행·Android `adb reverse tcp:9090`·iOS/Android 두 연결 확인이 빠졌다(알림센터 작업 세션). 기존 지침(`projects/dentlink-app-local-development.md`, AGENTS.md)대로 Metro·기기와 한 세트로 처리한다. 사무실 Mac에서 메인이 바로 켜고 두 연결을 확인했다.

- 알림 설정 user 영역 먼저(사용자 결정)·세 브랜치 push 완료, 시뮬·에뮬은 클로드 앱 밖 실행 지침 추가.
- 모든 에이전트 공통 작업 방식(사용자): 메인은 일반 메인(작업·PR에 묶지 않음), 큰 기능은 상시 하위 세션이 전체 담당, 넘긴 뒤 추적·폴링·재검증 금지. SESSION_WORKFLOW·AGENTS 반영, AGENT_INBOX 모든 에이전트 항목 추가. 사무실 Claude는 알림센터 상시 하위 세션 local_62b33d4f… 지정.

- 알림 설정 새 API 이전·세 제품 공통 렌더 규칙 로컬 커밋(Office 0947399·Lab 901cfa1·Web 75ac63b90, push 전). 다국어 실태·기기 OFF 대조 기록. 정본은 `projects/dentlink-unified-notification-center.md` 상단.
- 알림센터 세 작업 브랜치 최신화(앱 origin/main merge, 웹 차이 없음)·dev 스웨거 생성 결과 커밋·FE 타입 정리 로컬 커밋 완료(Office cfa55ec·Lab 7cb252d·Web 27c549f79, tsc 기준선, push 안 함). 다음은 알림 설정 API 추가 작업.

- 스웨거 생성 파일 원칙(사용자, DEVELOPMENT_STYLE): 생성 결과는 계속 갱신되므로 그대로 쓰고(손수정 금지), FE가 그 위에 가공한 타입·매퍼·기능 코드에만 필요한 변경을 넣는다.

- 알림센터 dev 스웨거 재생성(commit 없음): 알림 설정 GET 응답이 `{view, setting}`→`NotificationSettingDto`(카테고리에 domain·toggleChannel·channels[{channel,enabled}], employee에 orderScopeOptions)로 바뀌어 세 제품 설정 코드가 옛 구조라 추가 작업 대상. appLandingUrl은 이미 사용 중. 로컬 Android 에뮬 설치본은 Notifee 호환 패치 미포함(11-10 설치, 패치는 release/v2.2.5·v1.0.6에만). 상세는 통합알림센터 정본 최상단.

- 에이전트 전달함 `AGENT_INBOX.md` 신설(사용자 지시, 방향 무관: Codex↔Claude·기기 간·모든 에이전트, `.gitignore` 허용·`setup-local-codex.sh` 동기화 목록 추가): 사용자가 "다른 에이전트도 이렇게 하래"라고 한 것을 에이전트별 섹션에 남기고, 각 에이전트는 동기화 때 자기 항목을 적용·완료 표시(AGENTS.md·BOOTSTRAP 반영). 첫 항목: 집 Claude 메인 폴더 아래 전체 제어 방식, 사무실 Codex 지침 반영, 집 Codex 메인 지정, 모든 에이전트 11-12 구조 확인.
- 에이전트별 메인세션 구조 확정(사용자): 사무실 Codex·사무실 Claude·집 Codex·집 Claude(이후 추가 포함)마다 메인 1개, 각자 운영, 공통 기록은 이 저장소, 회사 저장소(~/.codex·~/.claude)는 에이전트 실행용만. 사무실 Claude 메인 `local_322c0b9d…`를 `~/Repository`로 옮겨 지정. `projects/dentlink-fe.md` Session Ownership·세션 표, `AI_WORKFLOW.md` 대응표, `SESSION_WORKFLOW.md` 메인 유지 절 반영.
- 동기화·기록 시점 명확화(AGENTS.md, 모든 에이전트): 새 세션·재개 시 필요한 범위를 자동 동기화(고정 일과 아님), 기록은 요청 작업이 끝날 때 요청이 없어도 남길 가치가 있는 것만 양쪽에.
- 알림 설정 라벨 매핑 반영 push(Office 8d9dfd5·Lab 2f6cb2d·Web 0b4cbab4f), 개발 배포는 추가 개발 후로 보류. Notifee 패치 PR #348/#44는 11-11 머지 확인. 상세는 통합알림센터 정본 최상단.
- 사무실 Mac 동기화: ~/.claude 원격 23커밋 반영(로컬 i18n 메모리 수정은 새 메인 메모리 위치에 보존), 사무실 Claude 세션 전용 메모리 7개를 메인 메모리 폴더로 통합.

## 2026-11-11

- 번역 지침 변경 확정(모든 에이전트 공통): 시트는 동기화하지 않고 그대로 두며 추가되는 ko/en JSON만 잘 관리한다. 기존 시트 스크립트·코드는 지우지 않고 작업 지침만 정리. SESSION_WORKFLOW·PROJECTS·앱 온보딩·FE 조율·i18n 관련 프로젝트 문서에 반영.

- 사용자 결정: (1) Lab i18n은 코드의 ko/en 리소스만 넣고 번역 시트 동기화는 더 이상 필수 아님 → SESSION_WORKFLOW Lab 번역 절 정본 개정. (2) CodePush Webhook 커밋은 팀 방식 그대로 둠. (3) env는 dentlink-client 팀 규칙이 기준, 오늘 env 작업은 1회성 사용자 지시.

- 남은 인증 정리: CodePush 알림 설정은 이미 커밋돼 있어 준비 불필요(팀 저장소 Webhook 노출은 미변경), Revopush 로그인은 보류, 웹 Lab 시트 인증은 사용자가 '이제 시트에 추가 안 해도 된다'고 해 미준비. dentlink-client CLAUDE.md의 env 팀 규칙(에이전트 env 조작 금지)과 오전 env 작업의 충돌을 기록하고 이후 팀 규칙 준수.

- 마감: 집 Mac 세팅·Claude 메인세션 지정을 `projects/dentlink-fe.md` 최상단 체크포인트로 정리(목적·완료·결정·배운 점·다음 시작점). 실행 환경은 사용자가 종료.

- Claude Code 메인세션 지정·세팅: 핵심 지침 전부 정독 후 Claude Code 대응표를 `AI_WORKFLOW.md`에 정본으로 추가, AGENTS·PROFILE의 "Claude 미사용" 문장에 갱신 표기, `projects/dentlink-fe.md` Session Ownership에 메인세션 기록. 집 Mac env를 Git에서 채운 일은 사용자 1회 예외로 `SESSION_WORKFLOW.md` Local Env Inheritance에 명시.

- GitHub 실조회: Office PR345·Lab PR41은 11/10 main 머지 완료(11/09 "머지 대기" 기록은 지난 상태). 알림센터는 웹 PR4862→release/v1.94.0 OPEN, Office PR346·Lab PR42 →main Draft OPEN. 집 Mac 앱 완료 worktree4개·로컬 브랜치 정리, 앱은 main+알림센터 브랜치만 남음.

- 집 Mac 웹 정리: 진행 작업은 통합알림센터뿐. 완료 worktree5개·로컬 브랜치10개(원격 포함 확인) 정리, 기본 checkout을 master로. 남은 웹 = master + 알림센터 worktree + LBX 보류 브랜치2. studio·컨텍스트 저장소와 사무실 Mac은 무변경.

- 집 Mac 2차 맞춤(사용자 지시: env는 example 키·Git 값으로 채우고, 그 외는 기록의 현재 상태대로): 웹 서비스·e2e env를 Git 직전본 값(GitHub DEV Variables와 일치)으로 생성·기동 확인, 앱 env는 원래 Git 추적이라 정정. 웹·Office·Lab·studio 기본 checkout과 worktree 9개·보존 브랜치를 기록 SHA로 복원(미커밋 변경은 재현 불가), Colima/Docker 격리 프로필·Chrome for Testing 추가, Office·Lab Android 개발 앱 설치. 상세는 `projects/dentlink-fe.md`.

- 집 Mac(보조) 작업환경을 사무실 Mac과 맞춤(Claude Code, 업무 재개 아님): 웹 master v1.92.0 동기화·의존성, Office·Lab·Studio clone·의존성·pods, Ruby3.4/JDK17/Android SDK·AVD `Dentlink_API_36`/Reactotron. 웹은 구형 추적 env 백업 후 `.env.development`3개만 복원(키 차이 있음), 앱 env와 `lab/.env.local`·e2e env는 사무실에서 복사 필요. 상세는 `projects/dentlink-fe.md` 다른 기기에서 이어가기, 설치 함정은 `dentlink-app-local-development.md`.

## 2026-11-10

- 알림 설정 주문 범위 매핑을 기존 리소스(All Orders/전체 주문, My Orders Only/내 주문만 보기)로 치과앱·웹에 반영(미커밋). 코드당 한 문구 최종 매핑표 제안을 조사 문서 8절에 둠(확정 후 4제품 정렬). Figma API 토큰 만료.
- 알림 설정 서버 순서 렌더 변경 commit·push: Office `b50a8d5`, Lab `0a8245d`, Web `bad9e697c`(각 feature 브랜치, 원격 일치). PR·배포 변경 없음, 화면 실행 확인·매핑 반영 대기.
- 알림 설정 서버 GET 배열 그대로 렌더 구현(미커밋): 3개 repo에서 employee→user 순서·연속 묶음만 합침·displayName FE 사용 제거(주문 범위는 코드 매핑, 없으면 코드)·웹 PUSH 항목/채널 노출. 관련 테스트·타입 통과, 화면 실행 확인과 commit은 대기. 실제 사용 값만 추린 매핑 검토표를 조사 문서 7절에 둠.
- Claude 메인 세션 마감·대기: 남은 작업은 알림 설정 조사 별도 세션에서 진행.

- iOS 푸시 탭 후 배너 재표시: 사용자 실기기(CodePush v142/v40)에서 치과·기공소 해결 확인, 완료.

- Slack 읽기 전용 지침(AGENTS.md). Android Notifee 패치 건 최종 마무리(PR 위험도 문장 정정, 로컬 브랜치·임시 파일 정리).

- 알림 설정 확정 기준(사용자): 서버 view를 employee→user, categories 순서 그대로 그리고 displayName은 서버에서 제거 예정, FE가 대문자 코드로 매핑(없으면 코드 그대로), 기공소는 다국어 따라 영/한. 누락: 치과앱·치과웹 orderScope(ALL_ORDERS/MY_ORDERS_ONLY) 매핑 없음 → displayName 제거 시 주문 범위 선택 사라짐, 치과앱 도메인 사전(ORDERS 외) 없음, employee/user 영역 제목 없음. 수정 승인 대기.
- Android Notifee 패치 실기기 대조(패치 없는 release 빌드): 두 앱 모두 백그라운드 탭 실패(홈/멈춤)·완전 종료 탭은 초기 알림 경로로 이동 → 실제 문제는 백그라운드, 패치가 해결. PR 문구 정정·대조 행 추가. 이 건 마무리.

- 알림 수신 설정 렌더 방식 조사(조사만): 4개 제품 모두 서버 view 순서·채널·값을 따르나 이름은 FE 사전, 묶음 규칙 제품별 상이, `view.user` 미표시, 웹 PUSH 항목·채널 제외. 수정은 승인 대기. 상세는 통합알림센터 `settings-render-audit-2026-11-10` 문서.

- 커넥터 현황: Slack·Figma·Notion 연결·동작 확인, Jira(Atlassian Rovo)는 관리자 승인 대기(AGENTS.md 반영).

- 다니엘 요청 지침화(DEVELOPMENT_STYLE + 앱 프로젝트 상단): 앱 PR 제목 `[DL-xxxxx]`/티켓 없는 release 수정 `[QA]`, 스쿼시 머지는 PR 제목, release 네이티브 PR은 머지 전 재설치·빌드·실기기 확인. Android 패치 PR 제목 `[QA]`로 변경. Slack 스레드 결과는 Android 후속 문서. Jira(Atlassian Rovo) 커넥터는 연결됐으나 접근 가능한 사이트 목록이 비어 있음(innovaid 권한 미부여 추정).

- 지침 추가(AGENTS.md): 외부 도구 접근이 막히면 커넥터(MCP) 직접 연결을 먼저 제안. Slack 커넥터 연결 완료.

- Android Notifee 패치 PR 브랜치로 재설치·빌드 후 실기기(Galaxy S23) 테스트: 치과·기공소 모두 백그라운드/완전 종료 상태 Notifee 알림 탭 → 주문 상세 이동 성공, logcat 오류 없음. PR 검증 표 갱신.

- Android Notifee 패치 PR(#348/#44) 내용을 사용자가 앱 개발자에게 Slack으로 공유했다(스레드 링크는 Android 후속 문서).

- 기록 규칙 추가(AGENTS.md): 모든 기록은 Claude 메모리와 codex-personal-context 양쪽에 남긴다. 오늘 마감: Android 패치 PR(#348/#44) 완료 처리(반영·심사는 앱 개발자), 웹 알림센터 노출 페이지 현황 별도 문서화(기획자 공유·결정 대기), 루트 `patches/` 미적용 건은 고려하지 않기로 함.

- iOS 배너 재표시 2차 JS 수정(Notifee 탭 경로 messageId 기록)을 Office `d4de608`/Lab `e9108b8`로 push하고 Development v142/v40 게시. Android 패치 PR #348/#44 본문에 요약(필요 이유·위험도 판단) 추가. 웹 알림센터 페이지별 노출 현황(별도 세션 조사)은 사용자가 기획자에게 공유했다.

- Android Notifee ReactHost 패치를 알림센터와 분리해 release PR(dentlink-app#348→release/v2.2.5, dentlink-lab-app#44→release/v1.0.6)로 올렸다. 또 v141에서 iOS 배너 재표시가 계속돼 원인을 재조사: Notifee가 최상위 delegate이고 RNFB로 넘기는 루트 iOS 패치가 새 설치에서 빠져 Firebase 탭 핸들러가 안 불릴 수 있음 → 기존 수정이 Notifee PRESS 경로를 놓침. 코드 수정은 승인 대기. 웹 알림센터 페이지별 노출 현황은 별도 세션으로 분리.

- 통합알림센터 iOS 푸시 탭 후 배너 재표시를 조사했다. 원인은 탭 시 iOS 재전달→RNFirebase가 Inactive를 foreground로 보고 `onMessage`→Notifee 로컬 배너 재생성으로 확인(소스 근거, 실기기 미재현). 사용자 승인으로 양 앱 `fcmHandler.ts`에 JS만 수정(탭한 messageId의 로컬 표시 생략)·테스트5건 추가, 이후 사용자 승인으로 Office `fab7708`/Lab `f0e2bc7` commit/push(PR 본문·상태 불변) 및 Development CodePush Office v141·Lab v39를 게시했다. iOS 실기기 확인은 사용자 몫으로 대기.

## 2026-11-09

- 배포의 기본 완료 기준을 사용자가 항상 적용할 공통 지침으로 명시했다. 앱은 CodePush 게시·활성화 성공, 웹 개발/스테이징은 승인된 환경 브랜치 머지 후 의도한 GitHub Actions가 해당 revision으로 시작한 것까지만 확인하고 `배포 시작 정상`으로 보고한다. 별도 요청 없이는 결과 대기·Actions/서버/실기기수신 폴링·E2E 후속 추적을 하지 않으며 이후 결과는 사용자가 확인한다. 기존15분 후 자동 확인 해석을 폐기하고,15분/3분 간격은 명시적인 지속 결과 확인 요청에만 적용하도록 AGENTS/SESSION_WORKFLOW를 정리했다.

- 신규 업무는 동일 기능·버그를 하나의 세션에서 관리하는 것을 기본으로 명확히 했다. 웹·Office·Lab 또는 제품별 Jira 카드가 다르다는 이유만으로 세션을 나누지 않으며, 목적·요구사항·일정·독립 책임 때문에 필요한 경우만 분리한다. 제품 저장소·branch/worktree·검증·PR·배포 경계는 유지한다. 기존 지연 라벨 웹/앱 세션은 그대로 두고 AGENTS/SESSION_WORKFLOW/AI_WORKFLOW와 FE 조율 기록·색인을 정합화했다.

## 2026-11-06

- 앱 크래시·런타임 우려는 Codex가 관련 시뮬레이터/에뮬레이터 검증을 먼저 수행하고, 이후에도 사용자 기기나 직접 관찰이 필요한 구체적인 공백이 남을 때만 이유·화면·행동·예상 결과를 안내하도록 `SESSION_WORKFLOW.md`의 App Deployment Handoff를 보완했다. 선행 검증·최종 코드 증거 재사용 규칙은 이미 DEVELOPMENT_STYLE에 있어 중복 추가하지 않았다. 이번 Office/Lab isDelayed 코드 검토에서는 새 크래시 경로를 발견하지 못해 추가 사용자 실기기 확인 항목은 없었다.

- 환경별 API 반영 순서와 Swagger 판단 기준을 AGENTS/DEVELOPMENT_STYLE에 명시했다. DEV→STG는 보통의 순서이며, STG 선반영 시 DEV Swagger의 필드 부재를 백엔드 미제공·계약 미확정으로 단정하지 않는다. 대상 환경 Swagger·백엔드가 확인한 계약/실제 응답을 근거로 FE가 실제 소비하는 복사·생성·도메인 타입을 필요한 범위에서 맞춘다. 필드 존재와 필수/nullable 여부는 구분한다. 계기는 기공소 목록 isDelayed가 STG에는 있고 DEV에는 없다는 사용자·백엔드 확인이며, 웹 작업의 PR4843/대기 상태는 전용 체크포인트에 기록했다.

## 2026-11-05

- 시뮬레이터·에뮬레이터를 제품별로 같은 작업본/브랜치/소스·개발 환경에 맞추고 작업 전환도 함께 하도록 공통 지침을 추가했다. 단독·병행 작업 모두 적용하며 Clinic/Office와 Lab 작업은 분리할 수 있지만 기기별 업무 분리는 사용자 명시 지시가 있을 때만 허용한다. 공유 기기 쌍은 전환을 조율하고 실제 연결·화면을 함께 확인한다. 실행 환경 일치와 코드 영향에 따른 QA 범위는 구분한다.

- 앱 배포 후 사용자가 묻기 전에 배포 결과·코드 기반 크래시/회귀 판단·사람이 실제 확인할 화면/행동/기대 결과를 먼저 안내하도록 공통 App Deployment Handoff 지침을 추가했다. 관련 없는 역할·경로 QA를 늘리지 않으며 사용자 배포 확인은 그 범위의 사용자 확인으로 기록하고, 정리·대기 요청 후 추가 감시를 하지 않는다. DL-17248 Staging v343 배포는 사용자가 확인했다고 전달했고 PR merge는 사용자 직접 수행 방침을 유지한다.

- 모든 프로젝트에서 확정된 정책을 1순위로 두고 BE 확정 요구·계약을 디자인보다 우선하도록 공통 지침에 추가했다. 디자인은 표현의 기준으로 따르되 중복·미갱신 시안을 새로운 기능/설정으로 해석하지 않는다. 최신 정책/계약으로 해소되면 진행하고 남는 실제 충돌만 질문한다. AGENTS/DEVELOPMENT_STYLE에 반영했다.

- 앱 실제 실행 검증은 유지하되 코드 영향과 실제 오류 가능성에 맞춰 범위를 조정하도록 정정했다. 단순 UI 숨김/표시는 관련 조건·주변 표시 유지만 대표 계정으로 확인하며, 무관한 권한·진입경로·전체 흐름 반복은 하지 않는다. 권한 분기 변경은 해당 역할을, null 접근·훅 순서·상태/데이터 흐름·네이티브 변경 등은 관련 크래시/회귀 경로를 검증한다. 줄 수만으로 안전을 단정하지 않으며 충분한 최종 코드 증거가 있으면 마감한다. AGENTS/DEVELOPMENT_STYLE/SESSION_WORKFLOW에 반영했다.

- 창 배치 보존을 모든 에이전트 화면 조작의 공통 원칙으로 명확히 했다. 적절한 기존 화면을 재사용하고 창 위치·크기·모니터/데스크톱·창/탭 구성을 가능한 유지한다. 필요한 내부 조작은 허용하되 편의를 위한 재배치·중복 창 생성을 피한다. 통합알림센터의 `/api/qa-users` 로그는 사용자 별도 언급 전까지 조사·수정·반복 보고에서 제외하고 로컬 실행 상태를 유지한 채 대기한다.

- 로컬 개발 실행 방식을 공통 지침으로 구분했다. Codex 단독 개발은 내부 터미널/웹 실행 허용, 사용자 직접 확인은 정확한 IDE/worktree+하단 통합 서비스 터미널+외부 브라우저·기기창을 사용하며 IDE 내장 브라우저는 불필요하다. 사용자 배치·기존 실행·명시적 서비스별 예외를 보존하고 앱 실제 화면·권한·크래시 검증은 양쪽 모두 동일하다. 과거 IDE 터미널 일괄 금지를 대체하고 앱 운영 가이드의 충돌 문구도 정리했다. 현재 알림센터의 Cursor 웹3000/3005, 외부 Chrome 양 서비스, iOS/Android 화면을 확인했으며 제품 수정·전체 QA로 확대하지 않았다.

## 2026-11-04

- 다른 PC에서 기존 Mac을 원격 제어하기 위한 현재 페어링 PIN을 화면에서 확인해 전달했고 사용자가 연결 완료를 확인했다. 실행 호스트·기존 세션을 유지하는 연결이며 PC로 환경을 옮긴 것이 아니다. PIN·QR 값은 저장하지 않고 FE 조율 정본의 원격 접속 문구와 완료 사실만 기록한 뒤 추가 작업 없이 대기한다.

- 통합알림센터 산정 역추적에서 실제 Jira13개 합계31SP·기존13일 공유를 확인했다. 산술과 재사용 반영은 맞지만 SP 측정대상/사람시간/병행일정 연결, 최장 제품기간만 사용하는 가정, 카드별 시간 근거, QA 차감 후 필수 개발 검증 배분이 약하다고 판단했다. Tom의 실제 의도·과다 산정으로 단정하지 않는다. 사용자 지시에 따라 원문/기존점수는 그대로 두고 공통 산정 지침에 단위 일치·실제 병행 가능성·검증 공수 보존을 보완했다. 관련 정본에 결과와 추가 작업 없이 대기하는 경계를 기록한다.

- Slack 원문3개와 채널 후속 확인에 따라 신규 Dentlink 브랜치 기본값을 feature/→feat/로 변경했다. Web/Admin·Office·Lab에 적용하며 PR 제목 및 기존 branch/PR/history는 유지한다. 공통 지침·세션준비/배포전략 예시·앱 온보딩·알림센터 운영 규칙을 정합화했다. AI 스토리포인트는 항상 검토용 초안으로 두고 실제 시간·재사용·완료/공통 중복·버퍼·AI 활용 근거를 점검하도록 보완했다. 1SP=6h와 공수/병행 일정 구분은 유지하며 카드 분할의 합계 보존을 재산정의 고정값으로 쓰지 않는다. 통합알림센터 지적/과다 산정은 미확인 추측으로 남기고 Jira 점수·기존 브랜치·제품 코드는 변경하지 않았다.

## 2026-11-03

- LBX PR4826의 17:08:24 KST stage 병합(d139845a3)과 원격stage 일치·원본04934b153 로컬/원격 보존을 확인했다. 사용자는 Admin STG 배포 중을 보고하고 메모리/정리/대기를 요청했으며 배포 최종 성공·QA는 미확인이다. 재발 방지 규칙을 세션 한정이 아닌 공통 AGENTS.md 및 SESSION_WORKFLOW의 Deployment Preparation And Monorepo Triggers 필수 지침으로 명시: 서비스별 최종 PR 경로/실제 workflow 조건 확인, 요청 reset/PR을 수동 dispatch로 임의 대체 금지, 원본/복구 및 merge/deploy 권한 경계 유지. 공통지침 db2da7d 커밋·푸시와 로컬 setup/cmp 일치까지 완료했고, 마지막 대기 요청에서 원본/clean/임시worktree 정리 상태를 재확인했다. 배포는 사용자 보고 진행 중으로 유지하며 결과 조회·추가 작업 없이 대기한다.

- LBX 스테이징 준비 정정: 사용자는 Admin 차이가 없는 PR4825/수동배포 안내가 의도와 다르며 stage삭제→최신master재생성→서비스경로차이 PR 프로세스를 명시했다. 이전stage1d28154aa 복구ref/bundle 보존 후 lease삭제·부재lease재생성, stage=master5452871ea 확인. 원본04934b153 유지, 직접 stage PR4826 OPEN·MERGEABLE(19파일/Admin11) 준비·E2E NO_IMPACT. 서비스별 실제 PR path가 자동배포조건을 충족해야 준비완료라는 기준을 공통 지침에 추가했다. 병합/dispatch/배포감시는 하지 않는다.

- LBX PR4825의 stage 병합(11/3 16:57:16 KST, 1d28154aa)과 원격stage 일치를 확인했다. 원본04934b153은 로컬/원격 유지, 원본은 최신master+LBX를 보존하는 미래운영릴리즈 기준이며 필요시 그때master/대상release를 재확인해 최신화하고 오늘stage전달은 별개라는 사용자 합의를 기록했다. 임시worktree 없음·다른checkout clean 재확인, 배포실행/성공 미확인 상태로 추가작업·감시 없이 대기한다.

- LBX 원본에 최신 master5452871ea를 병합하고 이미 상용에 포함된 동일 API 생성 선언 중복을 제거해04934b153으로 정상푸시했다. 기존 LBX19파일 patch보존 확인. 별도stage전달d7d31e4b0은 원본과 전체tree동일, PR4825 OPEN·MERGEABLE(56파일). stage삭제불필요, admin경로변경0이어서 병합후 Admin STG workflow를 stage/jira-key DL-16387로 수동실행하도록 PR에명시했다. 타입/정상훅/합성7·E2E NO_IMPACT 검증, 병합·배포·감시는 사용자후속영역으로 유지한다.

## 2026-11-02

- 앱 미지원 원 조사는 Notion 정리 완료로 유지하고, 10/29 후속 회의와 통합알림센터의 DL-17179 병행 후보 인계를 원 조사 정본에 연결했다. 사용자 정정에 따라 이 세션은 보관하지 않고 계속 유지한다. Office native 비밀번호 찾기 정정·기존 WebView 랜딩/전환 구분·조건부 조회 후보·최신 Notion 우선순위 보존과 다음 시작점을 기록했다. 현재 주력은 통합알림센터이며 이번은 개인 Git 기록만 갱신하고 외부 문서·제품·추가 구현 없이 대기한다.

## 2026-10-30

- DL-17101 원본PR4817의 release/v1.91.0 병합(19:39:37 KST, merge1d99edfde)을 GitHub 조회와 사용자 확인으로 기록했다. 개발/스테이징 릴리스 통합·배포는 사용자가 직접 진행하며 이번 릴리스 배포 결과는 미확인이다. 이전 PR4805 DEV 배포 성공과 구분하고 원본/배포 브랜치·worktree 보존, 추가 제품/PR/Jira/배포/감시 없이 마감·피드백 대기로 정리했다.

- DL-17101 사용자의 원본 기반 릴리스 전달 요청으로 feature/DL-17101@a7aa540a2 → release/v1.91.0@ffd4f05c8 PR4817을 생성했다. OPEN·MERGEABLE·미병합·원본5커밋/32파일, 병합예상결과 기능32파일 원본동일·충돌없음·E2E NO_IMPACT mark/check 확인. 개발배포브랜치 사용/제품추가수정/병합/배포 없이 하위댓글44751 및 정본 갱신 후 리뷰·사용자병합·후속스테이징QA 대기한다.

- LBX PR4812가 18:22:03 KST stage에 병합된 사실과 merge/원격stage6a15b0733 일치를 확인했다. 사용자는 스테이징 배포 중이라고 보고하고 원본 보존·메모리 후 대기를 요청했다. 원본407798e71 로컬/원격 일치·다른 checkout clean·임시worktree 정리 상태 확인, 배포 성공/QA 미확인과 STG백엔드 확인 제외를 유지하고 추가 감시 없이 대기한다.

- LBX 댓글44750의 배송 가능 치과 API를 DEV 계약으로 원본407798e71에 반영·푸시하고 별도stage 전달3617d914로 PR4812를 준비했다. 원본에 환경이력 역병합 없이 stage+이번수정 전체tree 동일, 양쪽 정상훅·합성7/7 및 E2E NO_IMPACT 확인. 사용자 정정으로 STG백엔드 확인은 범위/진행조건에서 제외하고, 머지·배포는 사용자 직접 진행한다. 임시worktree 정리·원본/열린PR브랜치 보존 후 대기.

- DL-17101 최종PR4805 merge80411ee78의 Lab DEV 배포run40999077849·job123878994955와 Docker/ECS 단계 success(12:53:04 KST 완료)를 확인했다. 최종패치 이후 제품추가변경없고 열린관련PR0개이므로 추가PR불필요. 사용자가 배포완료 메모리 정리·대기를 요청해 정본을 갱신하고 추가배포/감시없이 대기한다. 실물프린터/전체QA/staging·운영완료와 구분한다.

- DL-17101 모델 변경 후 읽기 전용 재검토에서 신규 회귀 finding 없음,120tests 재통과·원본/배포 패치동일을 확인했다. PR4805 develop병합(12:44:42 KST,80411ee78)은 실조회했고 배포결과는 미확인이다. 사용자는 기존 단건/일괄 수출코드문구 차이도 보존하며 부착용 하나만 추가한다는 범위를 재확인하고 병합·배포 직접진행/정리·대기를 요청했다. 제품/Jira/PR은 무변경, 전용worktree둘 clean·보존, 메인worktree의 다른3005서버는 유지한다.

- DL-17101 최종 요구를 공통 라벨·스티커 + INTERNAL 부착용 추가로 변경하고 신규 설정/미리보기는 부착용만 유지했다. 원본a7aa540a2·별도develop46bb74fd6 정상푸시, 패치동일, PR4805 하나 OPEN·MERGEABLE·미병합 확인. 양쪽120tests/타입/정상push검사와 원본Chrome 목록·일괄·상세·기존스티커설정·native부착용2장/통합라벨4장 확인. 하위설명/댓글44725 갱신·상위무변경, 검증서버/탭정리 및 원본/배포worktree보존. 실제프린터/번역시트/병합·배포는 별도, 사용자후속요청까지대기한다. 이전3종 분리/유지결정은 이 최종합의로 대체됐다.

- DL-17101의 사용자 지정 출력 조정 접근을 Adobe/Shopify/ShipStation 공식 사례와 대조해 요구에 맞는 방향으로 평가했다. 현재 검토에서 필수 추가 수정은 확인되지 않았으며 프리셋/고급 설정은 선택 후보로 구분했다. 사용자가 추가 수정 없이 현재 상태 유지, 실제 프린터 확인 후 문제가 있으면 전달하기로 확정했다. 실물 검증 완료로 확대하지 않고 논의/재개점만 저장하며 제품·PR·Jira 변경 없이 대기한다.

- DL-17101의 출력물 labType 분기를 유지하면서 설정 패널·실시간 미리보기만 다른 기공소에도 공통 적용할 수 있는지 검토했다. 공통 UI 재사용은 가능하지만 통합 라벨의 페이지 나눔과 스티커의 기존 치수/배율/저장 호환은 분리해 보존해야 한다. 사용자 지시로 구현하지 않고 검토 결과·localStorage 범위·재개 지점을 저장했다. 원본/배포 worktree clean 및 3005 listener 없음 확인, 제품/Jira/PR 변경 없이 공통 적용 또는 기존 구현 개선 요청 대기다.

- DL-17101 사용자가 최종 로컬 확인 완료/정상 판단 후 모든 진행 작업 종료를 요청했다. PR4802가00:22:59 KST develop에 병합된 사실(61da80eae)을 별도 확인하고, 해당 원본worktree의3005서버와 부모프로세스를 종료·listener없음 확인했다. 브라우저 노출탭0개, 협업에이전트completed. 원본3132e836f/배포9e64614a8 및 worktree 보존, 하위댓글44710·Ready for Deploy 유지, 상위무변경. 배포결과/실물인쇄/번역시트는 자동 재개하지 않는 후속 범위로 기록했다.

- DL-17101에 출력물별 가로·세로 정렬, 저장 전 실시간 미리보기/취소, 부모 창보다 작은 확장 출력창을 반영했다. 기존 저장 위치는 보존하고 새 설정은 가운데/위로 시작한다. 원본3132e836f·배포9e64614a8를 푸시, PR4802 하나를 최신화했으며 하위 설명/댓글44709·Ready for Deploy를 유지했다. 타입/82tests/양쪽훅과 최종 Chrome3종각1건1장·2건2장, 저장/취소/새창·반응형을 확인했다. 실물 인쇄/번역시트는 별도, 서버와 원본·배포 worktree를 유지해 사용자 로컬 확인/병합·배포 대기로 기록했다.

## 2026-10-29

- DL-17101의 최종 목적을 특정 프린터 고정 없이 출력물별로 사용자 환경에 맞는 설정을 저장하는 기반으로 명확히 했다. 용지·여백·위치 기준 배치로 A4100% 2장 밀림을1장으로 수정하고 작은 용지/3종각2건 인쇄를 확인했다. 원본3a1efad6f·배포e34c1b805를 커밋·푸시, 열린PR4802 하나 갱신, 하위설명/댓글44708·Ready for Deploy 유지.56tests/타입/훅통과, 실물인쇄와 번역시트는 별도이며 서버/워크트리를 유지해 사용자배포후 피드백대기로 기록했다.

- DL-17101 출력물별 설정·회전 기준 수정은 원본2945333b9/별도develop025919c0a 및 PR4802로 보존했다. 하위 카드만 Ready for Deploy로 정리하고 사용자 로컬 QA 대기로 기록했다. 메인 서비스 env를 새 세션/워크트리에 값 열람 없이 상속하는 사용자 상시 승인을 공통 Local Env Inheritance와 AGENTS 진입점에 정리했으며, 기존 전역 지침을 Git 정본으로 동기화하고 일치를 확인했다. 실제 값 관리·배포·실물 QA 완료 권한과 구분한다.

- 통합알림센터 푸시 클릭 후 읽음 처리와 자체 BE 클릭 이력 저장을 양 앱 클릭→딥링크 코드·웹 실제 읽음 호출·DEV Swagger로 검토했다. 둘 다 REST 연동 가능하지만 앱 알림센터 읽음은 미구현이며 발송 건-알림 식별과 클릭 수집 계약이 필요하다. 사용자 Slack13:11:21 공유(1793247081.230939)와 부모+답글4개를 확인했고, 클릭 시점/랜딩 실패 시 읽음 정책은 질문 상태·후속 PM/BE 응답 없음으로 구분했다. 일반 API 실패 설명을 기획 논점으로 확대하지 않고 최종 사용자의 짧은 실패 문구는 보존했다. 10/29 랜딩 시트 보완·미지원/추가예정 공란은 즉시 문의 불필요라는 정정과 남은 FE 경로/소속 검증도 기록했다. 외부 읽기 전용·제품 구현 미착수·기존 일정/SP 유지, 자동 감시 없이 대기한다.

## 2026-10-28

- 사용자가 현재 Mac을 기본 실행 PC로 두고 휴대폰·다른 컴퓨터에서 그 Mac의 기존 세션과 환경을 원격 제어하는 구성이 의도대로 연결됐다고 확인했다. `SESSION_WORKFLOW.md`에 기본 호스트 유지와 실행 환경 이전의 구분, **설정 → 연결 → 이 Mac 제어 → 추가 → 컴퓨터**에서 현재 PIN을 읽는 절차, 제어 기기의 **다른 기기 제어 → 추가** 입력 경로와 공식 딥링크를 기록했다. PIN은 임시 페어링 코드이므로 실제 값은 저장하지 않고 확인 방법을 남긴다. 연결 설정 세션 `01a18013-9fa6-7f80-9d70-a53b180cc1c0`(Mac 제어 연결 PIN 입력)은 사용자 요청으로 기록 푸시 후 보관하는 대상이며, 별도 FE 메인세션은 유지한다. 제품 코드·실행 호스트·기존 연결 권한 변경은 없다.

## 2026-10-27

- 사용자가 팀 Notion으로 옮긴 통합알림센터 API 제안서와 Slack 공유 스레드를 읽기 전용으로 확인했다. 새 기준 페이지는 `406ce072-e82f-805e-b69c-f4405d5d4808`(DEV Team / Development Documents, FE Planning)이며 단일 표20항목·7컬럼의 최종 내용이 보존됐다. 이전 개인 페이지는 삭제 상태로 기록하고 기준 링크를 교체했다. Slack 부모+답글4개(마지막22:56:51)에는 현재 화면·Swagger의 AS-IS와 FE 예상 TO-BE, 실제 BE 설계와 달라질 수 있다는 취지가 명확해 즉시 정정할 문제는 없었다. 공유 완료와 BE 답변·계약 합의 대기를 구분하며 외부 문서 수정·제품 구현·자동 감시는 하지 않는다.

- 사용자 요청대로 통합알림센터 Notion API 제안서를 단일 표(20항목·7컬럼)로 정비했다. 표 밖 설명은 없애고 AS-IS(API/현재), TO-BE(구분/제안), 요청·응답(기존/추가·변경 후보), 비고(처리 기준/확인 필요)의 셀 구조를 통일했다. 필요한 설명은 길이를 억지로 줄이지 않고 각 행 안에 넣어 LinkTalk·모두읽음·서버설정/OS·구버전 호환의 맥락을 이해할 수 있게 했으며 상세 Word는 이력으로 보존했다.

- 통합알림센터 API 제안서를 사용자 요청으로 Notion 개인 페이지 `406ce072-e82f-814f-a01f-ea33d85f1c90`에 이전했다. 표15개/73행/196셀과 요청·응답 예시·출처를 보존하고 원문 대조했으며, 기존 PRD·공유 권한·제품은 변경하지 않았다. 전달 링크를 기능 체크포인트에 저장했다.

- 통합알림센터 FE→BE API 제안서를 현재 웹/Office/Lab 실제 호출과 DEV Swagger에 대조해 8쪽 표 중심 DOCX로 정리했다. 웹 개선·앱 인박스 신규·Employee 공통 설정을 기준으로 기존 목록/읽음 재사용, 집계 및 공통 설정 신규 후보3동작, 삭제 FE 미사용·구버전 API 유지, OS/전환 UX의 별도 API 불필요를 구분했다. 가칭 계약·남은 질문·정적 검증 한계를 체크포인트에 보존하며 제품 구현·외부 쓰기·일정 변경은 없다.

- 통합알림센터 저녁 사전검토 마감: Sheet의Web/App컬럼분리와 아직미기재인APP랜딩을 구분하고, 인박스/푸시별목적지·미정/무이동 구분만 FE의견으로 유지했다. 밀링은웹앱모두orderNo조회여서 기획질문에서제외하고사용자Slack취소선을확인했다. 연관Slack3개·첨부3개에서10/29자료정리→API규약다음주선공유→11/10BE완료→11/16·19QA→11/23배포목표,신규알림운영기준,알림설정/인박스/아이템용어를정리했다. Jira44666의사용자18:45수정과PM44669구두싱크를재조회했다. **잔여12일은FE선행/BE병행포함이며BE·디자인완료후추가12일이아니다.** 현재계획재산정이필요한새문제는없고규약지연/중요변경시영향만판단한다. 외부읽기전용·제품미구현을유지하고개인기록만저장후사용자요청까지대기한다.
- 통합알림센터 최종 마감: 사용자 허가로 상위 기존댓글44666의 ‘총13SP’를 ‘병행 기준 총약13작업일/남은약12일’로 바꾸고 공통+제품별 카드 공수합계31SP와 구분했다. 기존멘션·범위·QA제외·전제를 보존하고 수정시각18:23:07·댓글수3·다른댓글불변을 재확인했다. 하위13개(UX완료1/공통설계·개발해야할일12)와 점수·본문을 대조해 현재 범위의 Jira 정리를 마쳤다. 색인정합·기록저장 후 새자료/착수요청까지 대기하며 제품구현미착수다.
- 통합알림센터 개발 카드를 실제 완료 판단이 가능한 단위로 분할했다. 기존17058/17059/17060을 목록·읽음 카드로 재사용하고17061~17068을 추가해 웹3/Office4/Lab4, 제품별8.5/11.5/9.5SP를 유지했다. 각 카드의 범위·완료 기준·연결·SP·부모·담당자·해야할일을 재조회했고 UX완료와 타담당자15카드는 보존했다. 공통설계 댓글44668로 경위를 남긴 뒤 추가 지시에 따라 상위 사용자댓글44666은 읽기만 재확인했다. 남은병행12일/QA제외는 유지하고 구현미착수, 개인 정본을 최신 카드 기준으로 갱신했다.
- 웹 v1.90.0 배포 기준을 실조회했다. release와 Clinic/Ohio/Lab/Admin 태그4개 및 세 PRD Actions head가 모두4168fba5로 일치하고 exact workflow/Dockerfile이 같은 코드를 빌드·전달함을 확인했다. 18:06 KST 조회는 진행 중 메타데이터이며 최종 배포 성공·안정화·QA 확인이 아니다. 제품 변경이나 자동 결과 감시 없이 기준 일치 근거만 FE 조율 문서에 기록했다.
- 통합알림센터는 QA 제외·오늘UX 포함으로 총13작업일/남은약12일의 병행 일정 추정을 공유했다(사용자 게시 Jira44666 재확인). 승인받아 UX DL-17048을1SP·완료로 바꾸고 완료댓글44667을 추가했으며, 공통설계 DL-17057(0.5)·웹17058(8.5)·Office17059(11.5)·Lab17060(9.5)을 본인 담당 하위카드/해야할일로 생성·재조회했다. 제품별 공수합계31SP와 병행13일을 구분하고 옛37SP/23일 산정을 과거로 표시했다. 설계/검토 포함·완료분과 잔여분·QA제외 산정 원칙을 공통 지침에 보완했다. 사용자는 개발용 카드 크기를 후속 질문했으며 적정 분해 검토는 별도이고 추가 카드 변경·제품 구현은 미착수다.
- 개인 컨텍스트 유지보수: 최신 체크포인트와 과거 상태가 섞인 FE·Office 앱·권한관리·웹 피드백 문서를 정리하고 전체 원문은 projects/archive에 보존했다. HANDOFF/PROJECTS의 중복 변동 상태를 줄이고 담당 문서에 맞췄으며, 공통 시작 경로에서 무관한 개인 주제·전체 변경 로그/보관 이력의 무조건 읽기를 제거했다. 중요 권한·브랜치·앱 실검증·메인 유지·원격화 지침은 보존한다. 이번 작업은 문서 정합성 개선이며 제품/외부 상태를 새로 검증하거나 구현·배포·세션 정리를 재개한 것은 아니다.
- '원격화'는 같은 Mac의 기존 Codex 세션을 휴대폰에서 이어 쓰는 뜻으로 정리하고, 다른 PC로 실행 환경을 옮기는 경우와 분리했다. 신규 세션의 정상 등록·프로젝트/호스트·초기 턴 확인과 초기 개인 기록 저장/푸시를 기본 절차로 연결했으며 같은 의미를 반복 질문하지 않는다. 메모리 저장 후 모바일에 보였다는 경험은 인과 미확인 관찰로 남긴다. 연결 설정·제품·세션 이동/보관은 변경하지 않는다.
- Dentlink FE 메인세션은 상시 최상위 조율 세션으로 보관하지 않고 유지한다. 보관/영구 종료 요청 또는 다른 세션용으로 보이는 대상 불명확 마감은 실행 전 대상을 재확인하고, 일반 정리·대기는 별도 질문 없이 수행한다. 이 확인 규칙은 메인세션에만 적용한다. 사용자가 철회한 직전 배포완료·보관 요청은 어떤 작업의 배포/완료 근거로도 사용하지 않는다.
- 통합알림센터 본인 메모 6개 모두 Chrome의 현재 댓글·답글·핀 화면까지 재대조했다. 메일 초안과 달리 상하위 토글은 수정된 본문과 PM 확인 답변이 있어 미정 기록을 정정했고, 읽음/삭제 제외·카드 구조·채널 정책·제품별 노출 메모의 위치를 연결했다. 같은 세션에서 사용자1명+Codex로 독립 저장소를 병행하는 산정 기준을 추가하고, 제품별 합산 공수37SP(Office→Lab 재사용 포함)와 병행 일정 초안23작업일을 구분했다. 구현/Jira 변경은 없다.
- PM 와이어프레임→디자인 리뷰→파트별 SP→BE/FE 개발→BE 완료 공유→FE 연동/개발→QA→배포 순서를 공통 세션 지침에 기록했다. 1SP=1작업일=6시간(8시간 중 회의 약2시간 제외), 잠정/확정 공수·누적 노력/대기·개발/검증/배포를 구분한다. 통합알림센터는 계속 사전 준비이며 제품 구현을 승인한 것은 아니다.
- Figma 본인 메모도 댓글·후속 정정·핀 위치의 화면을 함께 확인하도록 기록했다. 댓글 도구의 공백은 로그인된 Chrome의 정확한 창을 CoreGraphics ID로 찾아 캡처하는 방법으로 보완 가능함을 검증했다. AppleScript JavaScript 허용 설정은 바꾸지 않는다. 지정 댓글의 날짜/시간 메모와 위치를 직접 확인했으며 전체 댓글 전수 확인으로 확대하지 않는다.
- 앱 검증 순서를 사용자 정정에 맞춰 엄격히 했다. 에이전트가 최종 코드를 시뮬레이터/에뮬레이터에서 영향 화면·권한별로 모두 검증한 뒤에만 사용자 최종 QA로 인계한다. 중간 코드/일부 화면/사용자 테스트로 대체하지 않으며 후속 수정의 영향 범위를 최종 코드로 재검증한다. 기존 'available checks'와 사용자 QA 대체 해석을 제거하고 AGENTS·세션·앱 가이드에 연결했다. 제품과 종료한 런타임은 변경하지 않는다.
- 사용자 마감 요청에 따라 Office 재현 원인·수정본 검증·QA 지침과 확인 한계를 저장하고, main 조상6b0c6e3의 테스트용 로컬 feature/DL-17038-crash-repro만 안전 삭제했다. main7f58679·원격동일·clean/기존branch유지, 시뮬레이터Shutdown·Device Hub/Metro/Reactotron종료·8081/9090 listener없음 확인. 앱 데이터·의존성·env와 다른 작업은 유지하며 추가 QA/배포 없이 대기한다. 아래 임시브랜치 보존 기록은 마감 전 이력이다.
- Office 수정 전 컨펌 화면의 반복 갱신 Render Error 재현과 권한관리5c9e57e/PR329 유입을 확인했다. 실제 hook/store를 mock으로 대체해 놓친 검증 공백을 기록했다. 최신main7f58679로 전환해 PR338 수정의 관련36테스트와 iOS/DEV/Member 컨펌 진입·첨부 표시를 확인했으며 승인/반려 전송·전체 권한/플랫폼 QA는 별도다. 임시 브랜치는 보존한다.
- 앱 지침에 영향 화면·진입 경로·권한·기대 동작을 먼저 특정하고 에이전트 실제 검증 후 사용자 최종 실기기 QA 체크리스트를 전달하도록 보완했다. agent/user 확인을 분리하며 미검증을 완료로 보고하지 않는다.
- 앱 작업의 영향 화면 전체와 권한별 동작을 실제 실행해 검증한 뒤에만 머지 가능으로 보고하는 필수 지침을 추가했다. 공통 코드의 간접 영향·플랫폼별 증거·사용자 QA 재사용·미검증 차단 기준은 DEVELOPMENT_STYLE에 두고 AGENTS/SESSION_WORKFLOW/앱 개발·온보딩 문서에서 참조한다. 현재 크래시 재현 여부와 독립된 상시 규칙이며 사용자 테스트 환경은 유지한다.

## 2026-10-26

- 새 업무 시작 전 최종 마감: 기본 저장소5개, 웹 master clean/worktree1개/로컬 master·재구성 LBX2개, 메인·LBX·디자인시스템·통합알림센터 세션 유지를 재확인했다. 로컬 env6개 존재·Git 제외와 example4개 추적, 이번 임시 env 백업 잔여0을 확인했다. 제품/IDE 설정은 추가 변경하지 않았고 별도 기능 후속은 자동 재개하지 않는다. 신규 웹 요청은 최신 origin/master에서 담당 세션·새 작업 브랜치로 시작한다.
- 실제 배포 값은 GitHub에서 관리한다는 사용자 지시에 따라 직전에 안내한 `20261026-web-local-env/files/`의 env 백업11개를 삭제했다. 값 없는 검증 기록·coverage baseline은 남겼고 기본 웹 저장소의 활성 DEV/E2E/Lab local env6개는 메타데이터 불변으로 보존 확인했다. 제품 코드·GitHub 설정·세션 변경은 없으며, 이전 env 백업 보존 안내를 삭제 완료로 갱신했다.
- 사용자 후속 명시 요청으로 최신 원격 master c597f1fb3를 pull한 뒤 로컬 feature/DL-16387을 같은 이름으로 재구성했다. DLOS 대응 전달본에서 필요한19파일만 선별해 f389c13cf로 로컬 저장했고 generated 계약·공통 디자인시스템·env는 유지했다. 타입3서비스/정상 commit hook·DLOS60/60·lint 오류0/경고7·format·합성 통합9/9 통과 후 master clean으로 복귀했다. 옛 원본 b69dd84b6은 원격/bundle로 보존하며 새 로컬 upstream은 해제, 제품 push/PR/배포는 하지 않았다. 앞선 재개 시 준비 예정 상태를 완료로 갱신했다.
- 메인 정리 최종 지시에 따라 웹 기본 master를 c597f1fb3로 fast-forward하고 DEV/E2E env와 의존성을 준비했다. 3서비스 로그인 페이지 HTTP200/env 로드 후 임시 서버 종료를 확인했다. 전용 env worktree와 완료 로컬 브랜치2개를 제거해 기본 worktree1개·master/LBX만 남겼다. 원격 refs·제품 코드·PR·배포 변경은 없다.
- LBX 코드와 LBX/디자인시스템 세션은 유지하고, 이후 최신 master에서 필요한 변경만 준비한다. env 세션은 보관했다. 메인이 정리 범위를 넓게 해석해 보관했던 통합알림센터는 이번 작업과 무관하다는 사용자 정정에 따라 보관 해제해 미착수·대기로 유지한다. 설정 백업·한 차례 DEV 파일 부재와 복구/재검증·로그인 이후 QA/E2E 미실행 경계를 env 정본에 기록했다. 아래 같은 날 초반의 env 유지·master40behind 상태를 대체한다.
- 사용자 승인으로 디자인시스템/env 세션·폴더는 유지하고 완료된 권한관리의 웹/Office 전용 및 과거 PR4700 리뷰 worktree3개를 제거했다. Billing 전용 폴더는 없어 기본 제품 저장소를 유지했다. 미커밋/미추적·활성 작업 없음과 운영 코드 보존을 확인했으며 이번 branch/ref 삭제는 없다.
- env21·debug keystore1·로컬 설정1·coverage baseline2를 내용 조회/복사 없이 제한 권한 로컬 closeout 폴더에 rename 보존하고 inode/크기/mtime를 검증했다. 두 permission watch만 해제했으며 기본 앱 의존성·다른 감시/워크트리·원본 refs/복구 bundle은 유지했다. 복구 위치와 재개점은 담당 정본에 저장했다.
- 웹 원격 master c597f1fb3의 PR4776 및 release a5e465561 포함을 확인해 어제 남아 있던 원격 통합을 완료로 정정했다. 로컬 master는 clean/40behind로 유지했으며 제품 코드·PR·Jira·배포 변경은 없다. 개인 기록·색인을 저장·푸시 후 대기한다.

## 2026-10-25

- 메인 세션이 오늘 배포된 Billing/env/DLDS/권한관리 4세션에 점검·정리·보관을 위임했다. 각 담당자가 웹 v1.89.0 운영SHA a5e465561의 변경 보존, 3서비스 Actions 성공과 공개 응답을 확인하고 복구 자료 검증 후 웹 로컬15개·원격14개 refs를 정리했다. 실제 env가 있는 worktree·현재 refs와 앱 원본·미완료 하네스는 보존했으며 worktree 삭제·제품 코드 수정·추가 배포는 없다.
- 담당 개인 기록02e8520/9b39b9e/843fe09/936dde2 원격 보존과 4세션 실제 보관을 확인했다. env DL16821은 완료 처리, DLDS DL16830의 과거 실패 설명은 정정, 나머지 완료 Jira는 유지했다. 메인은 PROJECTS/HANDOFF/FE 공통 색인을 최신화했다.
- Office Productionv84/2.2.4·Labv17/1.0.5 양OS 활성은 확인했으나 OTA exactGitSHA·전 기기 QA로 확대하지 않는다. 웹 master8772d6882 통합 미실행·해당 열린PR 없음, 조회 당시 Jira v1.89.0 released=false를 공통 후속으로 남겼다. 정식 npm/Studio/하네스·번역Sheet·DEV ISV/별도 보안 과제는 재개하지 않고 대기한다.

## 2026-10-22

- 기존권한Jira미커밋수정을보존/보류하고특정치과선택초기화조사. DEV Leo/Daniel초기화·Joy유지, 로컬master Leo유지및동일DEV검색응답을실측했다. 검색응답에선택ID가빠져label을잃는기존Combobox판정과PR4692의focus복귀가맞물린FE회귀로판단, 선택ID/label보존방향만정리했다. 이번턴제품수정/외부쓰기없음.

- DL16317 미완료4카드 확인 뒤 QA제외 FE 보완: 웹 feature/DL-16882(최신release1.89)에서 치과변경시 초기빈환자상태해제1파일, Lab QA/DL-16907(최신release1.0.5)에서 타기공소읽음POST/입력제한과 템플릿간격4px 2파일. 웹타입/변경lint·Lab30tests통과, Lab전체타입기존5진단동일·전체lint기존실패. 모두제품미커밋/미배포, 실제제보원인/QA미확정. 16881은기존v39 QA대기이며 다음제품전달/QA순서를보존했다.

- 사용자 승인으로 통합release c240548의 Lab1.0.5 Staging CodePush를 완료했다. Yarn/Pods설치와54tests·버전검사·양OS번들/업로드 성공, 전체타입기존5오류는유지. iOS/Androidv39 활성100%·대상1.0.5·소스SHA read-back확인, v38활성유지. 원래QA브랜치clean복귀·제품수정/외부쓰기없음, 실제기기수신·기능QA는남음.

- Lab 재개 전 확인: 최신 release c240548의 PR19+PR20 포함 및 동료 최종 head56128917 보존을 tree 비교로 확인했다. 차이는 우리2파일뿐이며 모두1.0.5로 버전 정합. 기존 Stagingv38/1.0.4 활성은 유지되고1.0.5 새OTA는 없다. 설치·배포는 하지 않았으며 다음은 통합release의 yarn/Pods·검증 후 승인 범위의 전달이다.

## 2026-10-21

- 사용자 요청으로 Lab Slack 새댓글만 확인했다. Daniel은18:34 작업branch를release1.0.5에병합했다고 알렸고, 배포전 yarn && yarn pod를 안내했다. 동료보고로기록하되 실제원격/PR/버전은미검증이며 설치·제품변경·배포는실행하지않았다. 사용자재개시 최신release의동료작업/PR19포함·버전확인부터시작하도록저장했다.

- Lab 최종 합의를 저장했다. 우리권한수정을1.0.5에포함하는확정결함은없고, 동료최신코드가빠진번들로덮는것을피해통합소스로전달하는방향이다. 사용자가명시적으로재개할때만동료커밋/설치본/PR포함관계를다시확인하고필요한조치를한다. v38활성복구상태와1.0.4실행불가미확정은유지, 추가작업없이마감한다.

- Lab 인계 후 사용자가 “지금 기다리지 말고 내용만 인지, 실제 후작업은 내가 지시하면”으로 경계를 명확히 했다. Slack 추적/답변 대기/자동재개 없이 기록만 유지하고 사용자 명시지시시에만 후속한다.

- Lab 인계 Slack 본문+댓글6개를 읽고 기록했다. 우리릴리즈수정과 동료밀링작업의 배포전통합 필요가 전달됐고 Daniel은 개발중이며 곧커밋후알리겠다고 응답했다. 이세션은 코드/배포/외부쓰기없이대기.1.0.4실행불가는해당스레드에없어별도원인미확정으로유지하며통합완료/QA완료로과장하지않는다.

- Lab1.0.4 실행불가 제보 후 읽기전용으로 release의Camera5/Nitro와 기존main Camera4 차이를 재확인했으나 기기로그/플랫폼 미확인으로 원인미확정이다. 사용자가 앱 개발자와 진행하겠다며 종료·대기를 지시했다. 양OS Staging v38(target1.0.4)은 복구된 활성상태 그대로이며 이번제보후 rollback/비활성화/추가배포/코드/Jira 변경없이 인계기록만 저장했다.

- Lab 최종 사용자 합의: PR19 릴리즈 병합과 양OS Staging v38(target1.0.4, 활성 복구완료)을 그대로 유지한다. 배포만 사용자가 앱 개발자에게 QA 설치본 빌드source와 적용대상을 확인하며 기능 QA는별도대기. 동료 미병합branch·제품코드·배포를 더 건드리지 않고 개인기록저장후중단한다.

- Lab 배포 설명 정정: release1.0.5 소스의 실제버전/OTA대상은1.0.4이고, 동료 최신25커밋·1.0.5 버전변경은 feature/DL-16833에만 있었다. agent가 v38을 수동비활성화한 뒤 사용자 중단/복구지시에 따라 양OS v38만 다시활성화·기타 metadata 불변을 확인했다.1.0.5실제빌드source는미확인, 추가병합/배포중단. 이정정과 동료코드보존 재개조건을 두체크포인트에 기록했다.

- 권한관리 사용자가 Lab1.0.5 배포 후 앱 실행을 확인했다고 보고했다. 이번 권한 기능 QA는 미실시이며 결과 대기로 기록했다. 기존 v38 target1.0.4와 새 설치본 실행/OTA 적용은 구분하고, 추가 조사·제품 변경·재배포·외부 상태 변경 없이 개인 기록만 정리한다.

- 권한관리 Lab 전달 보류 해소: 사용자가 실기기 앱 버전을 직접 맞추기로 하여 PR19의 기존 두 파일/리뷰·체크를 독립 재확인하고 release/v1.0.5에 squash 병합(b04be101)했다. 최종 merge 소스로 양OS Staging v38/1.0.4/active/mandatory100% CodePush와 source SHA를 read-back 확인했다. Slack 알림은 보내지 않았고 DL-16881은 READY FOR QA로 상태만 변경했다. QA 브랜치/worktree 보존·clean, 웹 재배포/실기기 QA/버전 변경은 없으며 QA 결과 대기로 정리했다.

- 권한관리 사용자 최종 마감 요청에 따라 웹 전달 완료·Lab PR19/native 호환 확인 대기·Sheet 별도 보류를 재개 지점으로 확정했다. 제품 브랜치/worktree를 유지하고 새 요청 전 추가 변경·배포·QA·모니터링 없이 대기한다.

- 권한관리 2차 QA 접수4건을 구현·검증·PR로 전달한 후 사용자 승인으로 웹 PR4747/4750을 CodeRabbit 처리·스쿼시 병합하고, master 기준 stage 재생성/PR4751 병합으로 최종 Staging을 전달했다. PM 국문·Figma 영문을 재확인해 불필요한 리뷰봇 영문 변경을 복원했다. Clinic 양리전 deploy와 Lab/Admin workflow 성공·공개 번들 반영을 확인하고 웹16855/16880/16882는 READY FOR QA, Lab16881은 진행 중으로 상태만 변경했다. Lab PR19 두 파일은 확정 결함이 없지만 기반 Nitro/카메라 native와 실제 설치본 호환이 미확인이라 병합·CodePush는 보류한다. Jira39카드/42댓글·Slack·Figma 알림을 재대조했고 DL16874는 BE 설명을 PM이 수용한 DONE이다. Office 신규 변경 없음, Sheet 전체 동기화는 기존 무관 행 제거/충돌로 별도 보류이며 기능 QA는 사용자 후속으로 남긴다.

## 2026-10-20

- 환경변수 세션에서 사용자 승인 설치한 Colima/Docker 도구의 재사용 정보를 메인에 인계받아 AI_WORKFLOW 공통 지침으로 정리했다.
  전용 프로필·격리 context/config·최소 마운트·다른 세션 자원 보존·실제 env 수동 관리와 권한 경계를 명시했다.
  버전/사양/Stopped 전달 시점과 Dockerfile.web 합성 검증 이력은 기존 환경변수 체크포인트에 보존했다.
  메인에서는 문서만 변경하며 도구 시작·추가 테스트·제품 코드·배포·다른 대기 업무 재개는 없다.

- FE env 최종 절차 대조·대기: 회의 정책/문서 → GitHub/CI·Git 추적 해제 → 검증/릴리즈 병합 → STAGE/수정/전체 E2E까지 완료한 것을 재확인했다. 지금 추가 env 코드 작업은 없으며, DEV/운영은 추후 배포 확인·로컬은 팀원 수동 준비로 구분한다. 사용자 요청에 따라 완료한 실행의 자율 배포 위임을 새 실행에 재사용하지 않고 대기한다.

- FE env PR4713 사용자 릴리즈 병합 후 stage reset/PR4738 배포의 pnpm 자동 캐시 오류를 PR4740/4741로 수정해 Admin·Clinic·Lab 스테이징 배포를 완료했다. 후속 가입 E2E의 비밀번호 중복 선택도 PR4743/4744로 수정하고, 기존 E2E 전용 run39414265695에서 104통과/0실패/0flaky/0미실행/기존 허용제외5·staging_full_verified:true를 확인했다. 공식 액션 원인 재현·정상hook·3서비스 합성 amd64 Docker/실행·locator 합성2·회귀233 검증 완료, 전용 Colima 종료. 최신 사용자 위임에 따라 PR 병합까지 자율 수행했으며 release685eab699/stage602071d40이다. 실제값/DEV/운영/Notion은 변경하지 않았다. Jira 하위 댓글44531과 프로젝트 체크포인트에 최종 결과·별도 남은 범위를 기록했다.

- FE env 파일 접근 제외 보완: 사용자 승인 범위에서 `.claude/settings.json`·`.cursorignore`만 수정해 env 이름/백업 변형·envbundle·E2E 인증/원본 산출물·Next 빌드 결과를 제외하고 빈 `.env.example`은 공식 negation 예외로 허용했다. 합성135경로·JSON/Read/Edit 대칭·독립 리뷰·정상 타입/lint/guard/coverage를 통과했고 `d44384e91`을 기존 Draft PR4713/release1.89에 push했다. 실제 값/전역권한/Notion/Jira 변경과 병합·배포는 없으며, 파일 규칙 검증과 모든 도구의 기술적 격리는 구분한다.

- FE env PR4713 최종 접근 감사:9647f12a4 clean/동일head, 수동 값 관리 정책·로컬자동화 제거·CI 공급 연결 유지를 정적으로 확인했다. 실제 값/제품/외부문서 변경 없음. Claude deny의 임의 env 변형·인증/trace 경로 누락을 추가 발견했고, Cursor/Claude/Codex의 파일 제외와 모든 terminal/MCP/인증 접근 격리는 다르다는 공식 문서상 한계를 확인했다. 수동 운영 반영은 맞지만 완전 접근 차단 완료로 보고하지 않으며 경로 보완/격리를 후속으로 남긴다.

- FE env 문서/카드 구조 재정리: 사용자 선택에 따라 기존 Notion URL은 상위 모음으로 유지하고 최종 본문을 새 하위3ffce072e82f811b8613ddace02c1221로 이동, 기존 이력3본문과 새 최종본문 불변·계층을 확인했다(모음1+최종1+이력3). 완료한 일 단위를 분리하려는 요청으로 DL-16871 회의 결과 반영·전환 준비 카드를 생성/완료하고 댓글44526에 결과를 남겼다. 진행 중 DL-16821의 본문/상태는 유지, 상위 DL-16818 링크/역할만 갱신. 제품 코드/설정/PR/배포 변경 없음.

- FE env 전환 준비용 로컬 정리: 실제 값 재조회 없이 `.env-management`76파일과 서비스 staging/production6개를 프로젝트 밖 제한 권한 백업으로 이동하고 빈 옛 도구/skill 폴더도 제거했다. 서비스 development3개/E2E2개와 빈 example은 유지했으며 실제 파일 권한600을 확인했다. 최신 release d43389f96 시험 병합 충돌0·실제 env 추적0·새 공급 경로 유지 확인, 제품9647f12a4 clean·추가 코드 변경 없음. Jira DL-16821 댓글44521 기록, Notion 운영 정본 유지. Docker/팀원 실사용·복구 검증과 별도 병합·배포는 남겨둔다.

- FE env 문서 정리 후속: 기존 Notion 모음 URL을 최종 운영 가이드1개로 전환하고 기존3문서는 본문 보존+이력배너/제목+하단토글로 묶었다. 새 페이지 없이 최종1/이력3 구조와 보존을 read-back 확인했다. Jira 상위는 최종 가이드만 연결, 완료회의 DL-16819는 초기 이력으로 표시하고 실행 DL-16821/진행댓글은 유지했다. 코드/설정 변경 없이 PR4713의 Draft/release/v1.89.0/9647f12a4 상태를 재확인했다.

- FE env 회의 결과를 반영해 실제 값을 사람이 직접 관리하도록 전환 코드를 마무리했다. feature/DL-16821@9647f12a4 commit/push, env9개 Git 추적 해제·로컬/백업 보존, agent env 스킬·자동 전달 도구·manifest·공유 분류표 제거, CI 공급/E2E 수동 파일 연결 유지. GitHub235 Variables 값 불변/개별 Secrets98 등록·미사용 묶음8 제거를 확인했다. 최초 push workflow scope 차단은 사용자 인증 승인 후 해소했다. 합성12/E2E233/정상hook·3서비스 합성native빌드/standalone env0·release시험병합을 확인했다. 노션 기존3문서 구조와 Jira 정의를 수동 운영으로 정리했고, 실제 접근 차단의 도구별 한계·Docker/실사용 미검증·병합/배포 별도 승인 경계를 기록했다. 분류 이력은 값 없이 개인 기억에만 보존한다.

- 권한관리 앱 QA 요청으로 permission worktree에 최신 origin/develop43f7879 기준 `feature/DL-16317-qa`를 생성했다(upstream 없음·diff0·clean). DL-16851의 앱 동일 증상은 원격 웹 주문상세 WebView이고 별도 native 구현이 없으므로 웹 커밋 b8233cb9a로 공통 대응한다. 앱 추가 코드/빈 커밋/CodePush 없이 준비만 완료했으며 제품 push는 일괄 진행 요청 전까지 보류한다. 웹 배포 후 실제 앱 경고 QA 및 이후 앱 고유 QA를 같은 브랜치에서 이어간다.

- DLDS 세션의 당일 QA3건(PR4730/4731/4732)을 모델 변경 후 실제 diff로 재검토했다. 레드닷만 DLDS 회귀, 리메이크는 master에서도 재현한 기존 잘림, CP는 기존 DONE-only 표시 조건 문제라는 결론을 유지했다. CP 모달 높이·내부 스크롤 잘림 수정이 아님을 사용자에게 설명하되 제보 주문의 실제 상태 미확인 한계를 보존했다. 제품 추가 수정·테스트 재실행·Jira/PR 변경 없이 기록만 정리하고 대기하며, 남은 QA는 권한관리 세션에서 진행한다. 인계 색인의 과거 OOM 실패 상태도 현재 checkpoint 안내로 갱신했다.

- 권한관리 웹 QA 2건을 `feature/DL-16317-qa`에 각각 로컬 커밋했다. DL-16751 제목 위치 조정 `1db28a295`, DL-16851 Member 담당 변경 경고 수정 `b8233cb9a`. 경고 표시를 위한 환자·타 주문 추가 조회/로딩을 제거하고 기존 권한 guard를 유지했다. 앱은 같은 웹 상세 WebView를 사용한다. 관련51tests·Clinic/Lab/Admin 타입 검사 통과 및 모델 변경 후 재검토 완료. 제품 push/PR/배포/Jira 변경 없이 보류하며 실제 화면 QA는 별도다.

- 권한관리 세션으로 DL-16751 웹 QA를 인수했다. permission checkout의 feature/DL-16317-qa@f1dab1b1e/upstream 없음과 Lab 환자목록 헤더 padding 한 줄 미커밋 수정을 직접 확인했다. 이후 웹 QA를 같은 브랜치에 모으는 인계 지침과 화면 최종 확인 미완료를 기록하고 대기한다. 제품 추가 수정·커밋/푸시/PR·Jira 변경은 없다.

- FE env 사용자 변경에 따라 PR4713의 실제 base release/v1.89.0·Draft/47308a557·clean을 재확인하고 1.89 동시 반영 결정을 저장했다. GitHub9환경 Variables235개는 전체 페이지 기준 기존 공개 값과 일치·검사 통과, Secrets8묶음 등록 확인(원문 조회 불가). 병합 뒤 별도 설정 수정/수동 스위치는 예정되지 않으며, 사전 백업·env9 Git 추적 해제 등 코드 마무리·빌드 검증 후 승인된 병합/배포·동작 확인이 남는다. 검증은 자동 빌드와 QA를 포함하고 준비 완료 후 배포 순간 사용자 참석은 필수가 아니다. 제품/외부 설정·문서는 변경하지 않고 회의 결과 대기로 마감했다.

- FE env 명령별 역할·유지 이유를 기존 소스 주석/가이드 3파일에 보완했다(`47308a557`). env77·실행 코드 불변·구문/형식 검사를 통과했다. 사용자가 요청한 회의 후 정리 후보로 bootstrap·독립 prepare·미사용 diff를 기록하고, 전환/팀원 복구 확인 및 apply 내부 로직 보존 조건을 명시했다. 현재 명령/값/환경 설정/전환/배포는 변경하지 않았다.

- 사용자 요청으로 기공소 Notion의 일반 기능 8개와 공유기공소 도입 기능 2개를 요약·표에서 구분했다.
  소속 전환은 INTERNAL/SHARED + 유효 소속 2개 이상, 전용 목록·조회는 SHARED 전용으로 표시했다.
  소속 전환 행을 마지막 조건부 표로 이동하고 5개 표·10항목·3열 및 치과/개요 불변을 재조회 검증했다.
  직전 확인의 Notion 미반영 항목은 해소했으며 제품 변경·실기기 QA는 없다.

- 사용자 지적으로 기공소 소속 전환의 웹 제공 조건을 재확인했다. 일반 EXTERNAL은 제외되며 INTERNAL/SHARED + 유효 소속2개 이상 조건이다.
  공유기공소 DL-16092 이력(d7c308f27/caf918b24)에서 추가됐고 기존 Profile은 정보 표시뿐이었다. 기존 조사에서 조건을 누락한 점을 정정했다.
  이번 질문은 읽기 전용으로 처리했으며 Notion의 조건부 분류 수정은 아직 미반영이다. Git 이력을 실제 배포·계정QA 증거로 확대하지 않는다.

- 기공소 Notion 표를 사용자 요청에 따라 3열(기능/앱에서 안 되는 것/현재 가능한 범위·조건)로 정리했다.
  요약10개·5개분야·웹경로·지원예외를 보존하고 현황/우선순위/사용빈도 열을 제거했다. 치과·개요·표 밖 요약/제목 불변과 10행/3열을 재조회 검증했다.
  기존 조사 내용의 가독성 정리이며 제품 재조사·실기기QA·제품변경은 없다.

- FE env 회의 전 추가 준비 요청으로 옛 env의 E2E 자동 보충 제거·공통 필수값 조기 안내를 별도 feature/DL-16821에 구현했다. 77개 env·222개 E2E 도구·E2E/3서비스 타입 및 정상 push 검사 통과, 1e3e66441 commit/push와 Draft PR4713 갱신 완료. 노션 회의/사용 가이드만 짧게 보완·재조회하고 Jira DL-16821 댓글44500에 기록했다. 강제 파일 삭제·GitHub 설정 추가 변경·실계정 실행·병합/배포/9env 추적 해제는 하지 않았다. 팀원 사전 백업·복원, Docker/실사용 검증, 최초 로컬 갱신과 환경별 전환·복구 확인을 회의 후 재개 순서로 저장하고 대기한다.

- FE env 코드 흐름·로컬 파일 동작 설명 후 사용자 요청으로 최종 전환 후속을 저장했다. 동료 PC의 옛 env 강제 삭제는 추가하지 않고 최초 로컬 설정 갱신을 안내한다. E2E의 기존 env 자동 보충은 새/옛 값 혼합 가능성이 있어, 회의 후 전환 요청 시 Codex가 제거하고 필수값 누락 시 안내·중단하도록 보완·검증한다. 지금은 제품/설정/문서 변경 없이 개인 기록만 저장하며 실제 전환·배포는 미실행이다.

- DL-16796을 사용자 요청으로 작업 완료·세션 종료 상태로 정리했다. Admin 포함 문서/다운로드 명칭 변경, 기존 검증·CodeRabbit 완료 이력을 보존하고 PR4699의 release/v1.89.0 병합 상태와 SHA를 재확인했다.
  스테이징 배포는 10/19 사용자 보고 기준이며 실제 QA 통과·운영 배포와 구분한다. 개인 기록 commit/push 후 세션 보관, 새 요청 전 추가 작업 없음. Jira 댓글·상태와 제품 코드·브랜치·PR·배포는 변경하지 않는다.

## 2026-10-19

- FE env 사용자가 회의 전 준비 완료를 최종 확인하고 정리·대기를 지시했다. 구현/설정/문서는 유지하고 개인 체크포인트에 회의 후 전환 재개·Google/Eximbay 미해결 후속·추가 작업/모니터링 없음 경계를 저장했다.

- FE 환경변수 보안 보완: Google Admin3키를 Secrets로 이동, 공식 Places SDK로 호출 변경, 849df9256 정상push·Draft4713 유지. 9환경 Variables235/Secrets8·키값일치·env75/SDK4 확인, 노션2문서/Jira44488 반영. 사용자 빠른마무리 요청으로 Google프로젝트 미식별 추가조사 종료; Eximbay서버서명·키교체와 실제전환은 별도후속으로 기록.

- Jira와 유사한 작업 카드의 공통 원칙을 사용자 요청으로 확정했다. 본문은 목적·범위·요구사항·초기 준비/합의, 이후 진행·검증·남은 일은 필요할 때 담당 하위 카드 댓글, 공통 문서 링크는 상위 카드에만 둔다. 모든 프로젝트와 향후 작업에 적용하며 잘 정리된 본문은 가볍게 다듬고 반복 링크·진행 내역을 다시 붙이지 않는다. 기존 댓글은 보존하고 다른 카드 일괄 변경은 승인 범위가 아니다. AI_WORKFLOW와 AGENTS에 반영했다.

- DLDS 사용자가 stage PR#4722 병합·웹재배포 후 메모리/Jira정리·QA직접확인·대기를 요청했다. stagef38ad84936 tree=release 확인했으나 세웹Actions39232399325/3322/9261가 Docker Next.js heap out of memory로 모두실패했다. 실패를 즉시 알리고 DL-16830 본문을 병합완료·배포실패·QA대기로갱신·readback했다. Ready for Deploy 유지, 하네스16471진행중확인·미변경. 코드수정/재배포/추가QA/모니터링은하지않고대기하며 다음재개는배포빌드실패해결부터다. 이번웹통합으로앱CodePush/스토어배포는필요없다.

- 모바일웹·앱 비교의 후속 범위를 기공소만으로 확정했다. 클리닉은 건드리지 않고 과거 검토 메모를 활성 후속 작업에서 제외한다.
  Notion 기공소 10항목과 검토본 일치·웹 master/Lab main 원격 SHA 불변을 재확인했으며 추가 Notion 변경은 없었다.
  사용자 확인으로 검토 완료 처리하고 추가 문서·제품 작업 없이 대기한다.

- 모바일웹·앱 차이 Notion을 클리닉 담당자 작성 완료 후 다시 대조했다. 사용자 본래 담당은 Lab이며 Clinic 조사는 사전 확인이었다.
  동료의 Clinic 새 표·기존 접힌 사전 표·개요는 보존하고 Lab10개 항목을 동일6열·5개 주제 표로 변경했다.
  우선순위/빈도는 미정, 지원 예외와 Owner/SHARED·배포/실기기 조건을 유지하고 소개 편집 담당자 조건을 보완했다.
  수정 전후 재조회로 Clinic/개요 불변·Lab 구조/내용 일치를 검증했다. Clinic의 모바일웹 범위·비밀번호찾기/사진편집 표기 불일치는 원문 수정 없이 별도 기록했다.

- DLDS PR#4692 사용자 release병합(f9a45fe02)을 확인했다. 승인된 기존 stage 삭제·최신 master8772d6882 재생성 후 전체 release→stage PR#4722를 준비·attach했다. 이전 stage4b28c28a6 복구ref, lease삭제/재생성, 전체diff 및 GitHub 병합시험 tree=release를 확인했다. 제품코드·feature checkout은 변경하지 않았고 정상push hook을 통과했다. stage PR 미병합·신규배포/QA/정식npm/Studio/하네스 미완료이며 다음 단계는 PR병합과 세앱배포 확인이다.

- 권한관리 앱 PR329의 사용자 develop 병합을 확인했다(43f7879, 18:13:16 KST). develop과 v336 feature소스 전체tree동일·차이0파일을 확인했다. 기존 feature기준 Stagingv336은 유지하고, 이후 QA 수정은 작업브랜치→develop 병합→develop 전체 Staging CodePush로 전달한다는 사용자 지침을 저장했다. 지금 추가 제품 수정·배포 없이 QA 대기하며 기존브랜치/worktree를 보존한다.

- DLDS Jira 정리 요청으로 상위 DL-16437의 제목·진행 흐름을 맞추고, 통합 전용 하위 DL-16830을 신설했다. 후속 요청으로 코드·검증 완료에 맞춰 Ready for Deploy로 옮겼으며 병합·정식 npm·Studio 확인은 남겨뒀다.
  DL-16471은 하네스 본래 목표와 시험 이력을 보존해 분리하고 DL-16466의 후속 연결을 변경했다. 최초 ON HOLD는 사용자 후속 요청으로 진행 중으로 바로잡고 댓글·메모리도 맞췄다. 하네스 실제 개발은 통합 후 보완 예정으로 유지한다.
  신규 Atlassian으로 내용·부모·담당·상태·이력 보존을 재조회했다. 제품 코드·PR·병합·배포는 변경하지 않고 리뷰·병합 소식 대기를 유지한다.

- 권한관리 사용자가 추가 조치 없음·앱 Stagingv336 전달을 확인하고 정리·메모리화 후 대기를 지시했다. 앱PR329 승인/미병합·실기기QA 별도, 웹배포 마지막 관측 진행 중을 유지하고 QA 결과/후속 지시를 재개점으로 저장했다. 제품 추가 조회·수정·배포 없이 개인 컨텍스트만 정리했다.

- 권한관리 앱 PR329 리뷰 요청을 처리했다. 최신f037c80에 앱 개발자 myungjael LGTM/APPROVED, MERGEABLE/CLEAN 및 전체 리뷰스레드/인라인댓글0건 확인. CodeRabbit은 develop 대상 제외로 skipped여서 사용자 지시대로 재실행하지 않았다. 추가 제품 수정·커밋·병합·CodePush 없음, Stagingv336 및 별도 기기QA 경계를 보존했다.

- 권한관리 종료 확인 중 사용자가 웹 PR4720을 병합했다. stage4b28c28a6와 releasefef630005 tree일치, 최신Office/Lab/Admin배포3건 in_progress까지 확인했다. 앱v336 완료와 웹배포진행을 분리해 정본/색인을 갱신했으며 최종웹성공·QA로 확대하지 않는다.

- 권한관리 사용자 PR4719 release병합(fef630005) 후 웹 Staging 재전달을 승인했다. 기존stage413ed3564를 복구ref로 보존하고 master8772d6882에서 lease삭제/재생성, 전체release PR4720→stage를 준비했다. 사용자병합/웹배포는아직이다.
  이어 명시재승인으로 Office feature/DL-16317@f037c80 양OS Stagingv336/2.2.4 mandatory100%enabled CodePush 완료, 서버readback·소스맵341개일치확인. PR329본문최신화·미병합유지.
  임시격리source만삭제하고산출물보존, 원본worktree/Member시뮬레이터/Metro유지. Production/Development/Lab·태그/스토어·Jira/Slack변경없고기기적용/QA는별도다.

- 권한관리 사용자 Git 전달 승인으로 웹 API 권한 보완4파일을 5bdad60e6로 커밋·푸시하고 PR4719→release/v1.89.0 생성·attach·head/diff 검증을 완료했다.
  관련28tests 및 세앱type·정상push hook 통과(기존lint warning). 앱 배너 주석1파일은 f037c80로 기존feature/PR329에 반영·본문 정리했다.
  두worktree clean·원격일치, 앱 런타임 변경 없어 CodePush 불필요·기존 Stagingv335소스5c3504d 유지. 제품 병합/배포/추가 리뷰/Jira/메시지 전송 없이 전달용 설명을 제공했다.

- 메인세션에서 Atlassian 공통 지침 후속 정리를 완료했다. 신규 연결의 Innovaid 사이트와 DL-16471 조회를 확인하고,
  신규 세션 전달·재개 절차에 정본 참조를 추가했으며 setup-local-codex.sh 동기화 후 공통 지침 원본 일치를 확인했다.
  사용자 전파 요청 원문을 확인해 활성 권한관리세션에 지침만 전달했다. 다른 대기 세션은 재개 시 적용하며 제품·PR·배포·Notion·Jira 내용은 변경하지 않았다.

- 권한관리 Editor 403 후속: Staging OWNER/EDITOR 실제 비교와 배포 backend cbafdde2 계약을 확인해 웹 count2개·v2 결제목록 GET를 OWNER/PAYMENT_MANAGER 전용으로 보완했다.
  직원·역할별 캐시 분리, 기존 배너 제한 주석 및 역할별 API 표를 남겼다. 새 테스트1파일을 포함한 웹4파일, 앱은 직접 호출 없어 주석1파일만 로컬 수정.
  28tests·Clinic type·lint·독립 scoped 리뷰 통과. 제품 커밋/푸시/PR/배포 전이며 기존 Staging·앱v335·PR329·Jira는 변경하지 않았다.
  Git 전달 및 웹 반영 후 재확인을 다음 시작점으로 정리했다. 일반 주문·환자·크레딧 조회와 기존 주문 가능 판단은 유지한다.

- 사용자 요청으로 신규 Atlassian 사용·Legacy 제외·Innovaid 사이트 확인·재연결 검증 절차를
  AI_WORKFLOW 공통 지침과 AGENTS 진입점에 반영했다. 메인세션으로 경험과 전파 요청을
  전달해 기존·신규 세션에서도 같은 인증 혼선을 진단하도록 한다. 제품 작업 재개와는 별개다.

- 모바일웹·앱 비교 Notion 표의 앱 현황 문장을 상태 강조·줄바꿈으로 정리했다. 22개 항목과 지원 예외·조건을 유지했고,
  다른 열·순서·조사자·우선순위·표 밖 내용 및 기존 분류가 그대로임을 재조회 검증했다.

- DLDS PR#4692에 최신 release89@8d209ada9를 반영해 충돌12개·신규 import/mock 경로를 정리하고 f027171bd로 정상 커밋·푸시했다.
  릴리스 유입385경로 누락없음·제품308개 본문동일/import만 변경 확인, 관련595테스트·세앱 타입/lint·패키지/Admin CI 통과.
  기존 navigation15실패는 최신release원본과 동일하며 PR은 MERGEABLE·리뷰필요·미병합으로 유지한다.
  처음에는 Atlassian 플러그인 대상사이트 승인 문제로 Chrome에서 Jira3본문·기존 진행댓글을 직접 정리·재조회했다.
  이후 사용자 승인으로 웹 플러그인 설정에서 Innovaid 재연결을 수락하고 신규 플러그인의 사이트 목록·DL-16471 실제 조회 성공을 확인했다. Legacy는 별도이며 신규 연결을 사용한다.
  제품 병합·하네스·재배포 없이 대기하고, 실제 확인한 재연결 경로와 재개기준을 프로젝트 정본/HANDOFF에 남겼다.
  최종 확인으로 이번 통합 범위의 추가 필수 코드 작업은 없으며, 사용자가 리뷰·병합 진행을 알려줄 때까지 자동 조회 없이 대기한다. 전체 서비스 QA·후속 하네스 완료와는 구분한다.

- 권한관리 웹·앱 QA 요청을 사용자가 완료했으며 결과가 나오면 재개하기로 했다. 추가 개발·배포·조회·모니터링 없이 대기하며 기존 브랜치/worktree·앱 PR329 미병합 상태를 보존한다.

- 권한관리 사용자 추가승인으로 Office feature/DL-16317@5c3504d를 양OS Stagingv335(target2.2.4,mandatory100%enabled)로 직접CodePush했다.
  기존PR329는 앱개발자리뷰를위해 develop대상미병합유지하며 이번한정예외로기록했다. 양명령exit0·서버history·제품source map각339파일일치확인.
  웹DL-16319·앱DL-16752 모두READY FOR QA·전달댓글 및 PR본문정리완료. 웹Staging반영은사용자확인기준이며추가조회중단지시로polling종료했다.
  Lab/Admin성공·Clinic마지막독립조회진행중을구분해보존하고Actions최종성공을독립검증했다고기록하지않는다.
  Developmentv139/Production/Lab·제품코드/브랜치변경없음. Staging실기기적용·전체QA와운영출시는별도이며QA결과가다음재개점이다.

- DL-16796은 사용자가 스테이징 배포 완료를 알렸으며 QA 대기로 갱신했다. QA 이슈가 전달되면 대응하고 없으면 현 구현으로 마무리할 예정이다.
  현재 추가 작업·조회·모니터링 없이 대기한다. 사용자 배포 보고와 독립 배포 검증·QA 통과·운영 출시를 구분하고 Jira 댓글 미작성·사용자 상태 관리 결정을 유지했다.

- 권한관리 웹stage삭제/재생성 및release→stage PR4717생성후사용자병합(413ed3564)을확인했다. 원래stage복구ref·lease보존,release와tree동일.
  앱최종리뷰에서틀니워크플로구캐시갱신누락과채팅타입오류를586381f/5c3504d로보완·푸시·PR329본문정리했다.
  기존테스트회귀2건추가(새파일없음),관련235tests/lint/diffPASS,exact의존성type는develop과기존6진단동일.
  웹최근수정/앱연동은추가수정없음. 이후배포는사용자담당이며Developmentv139에최신두커밋미포함,Staging앱환경필요조건을명시했다.

- 사용자 재확인: `codex/` 등 에이전트 접두사 금지는 신규 기능뿐 아니라 QA·후속·임시·백업·전달·동기화·worktree 생성 브랜치 전부에 적용한다.
  주어진 이름/저장소 허용 패턴 안에서만 생성하고 생성 전후 실제 이름을 확인하도록 공통 지침과 세션 전달 절차를 보강했다.
  Draft PR은 GitHub Draft 상태 + `DRAFT` 라벨(#4713 확인) + 제목 앞 `[WIP] `(#4712 확인, 닫는 괄호 뒤 공백 한 칸 포함)를 모두 적용·재조회한다.
  이번 요청은 지침 정리이며 제품 브랜치·기존 PR 변경이나 타 세션 재지시는 수행하지 않았다.

- 권한관리 웹 브랜치의 기존 feature 접두사 규칙 누락을 사용자 지적으로 정정했다.
  로컬·원격 feature/DL-16317-payment-banner@20be3ee65 및 PR4716→release/v1.89.0으로 동일 SHA/diff를 확인했다.
  PR4715는 교체 링크 후 닫고 잘못된 codex ref만 삭제했다. 제품 코드·원본 feature/worktree·앱 배포에는 변경이 없다.
  배포 후 사용자 앱 홈 오류 해소·필터 디자인 적용 확인도 기록했다. Action Required 0/0/0과 기존 카드 표시 조건은 유지한다.

- 모바일웹·앱 기능 차이를 한 차례 독립 재검토했다. 기존 19항목은 유지하고 양쪽 초대 수락 2항목과 SHARED 목록·조회 1항목을 보완했다.
  SHARED 정산의 준비 중 화면·모바일 숨김 버튼을 실제 기능과 구분해 기록을 정정하고 Notion 최종 치과12행·기공소10행/Frankie22개 및 표 밖 보존을 확인했다.

- 권한관리 Member 앱 QA를시뮬레이터·Reactotron으로재현했다. 홈결제배너GET403(code2005)과정상주문요약0/0/0을구분했다.
  기존결제API는이번에추가한것이아니며backend보안코드3868da78에서OWNER/PM허용목록을확인했다. 사용자지시로기존전체권한까지웹/앱동일조건적용.
  앱필터50:50·배너권한보완13b28d6/87cc46b/최종be332c5커밋·푸시·PR329본문갱신,양OSDevelopmentv139배포·서버read-back완료.
  앱실제MemberQA·필터3+최종배너임시10검증(삭제)통과. 웹QA브랜치codex/dl-16317-payment-banner@20be3ee65/PR4715→release/v1.89.0생성,
  기존3파일·14tests·3서비스type·정상push검사PASS. jsqr누락설치후재검증했고package/lock/env변경없음.
  웹미병합·미배포,앱실기기OTA적용/전체QA별도. 임시진단복원/receiver종료·배포source정리,Member시뮬레이터/Metro·모든브랜치/worktree보존.

- 사용자 요청에 따라 모바일웹 대비 앱 기능 차이 조사를 Notion 기존 치과 11행·기공소 8행 표에 반영했다.
  확인자 `Frankie`, 미지원/부분지원 및 코드 조사 한계를 표시하고 우선순위·빈도는 비워두었다. 표 밖 내용과 기존 양식 보존을 재조회 검증했다.

- 메인세션에서 Clinic/Lab 모바일웹 대비 Office/Lab 앱 기능 차이를 읽기 전용으로 조사했다.
  앱 정상 진입이 없는 관리 기능과 기공소의 검색/집계·소속전환 차이를 기록하고, WebView/네이티브 대체 및
  모바일웹 자체 제한 기능은 제외했다. 두 앱 main·진행 release/권한관리 차이를 분리해 비교 문서와 색인을 저장했다.
  제품 수정·Jira·PR·배포·실기기 QA는 수행하지 않았으며 구현은 사용자 후속 결정 대기다.

- 권한관리 사용자의 명시적 진행 승인으로 Office feature/DL-16317@6437dbb를 iOS·Android Development v138에 배포했다.
  2.2.4·mandatory·100% 활성·설명/SHA를 read-back 확인. PR329는 미병합이며 웹/Lab·Staging/Production·태그·제품 코드는 변경하지 않았다.
  공용 node_modules가 lock과 달라 별도 HEAD archive+immutable install에서 번들·Hermes 생성했고 양 OS 업로드 exit0.
  실제 기기 적용/QA는 미실행이며 사용자 후속 요청까지 대기. 임시 빌드 소스/의존성을 정리하고 증거·재개 기준을 저장했다.

## 2026-11-16 앱 검증 범위 변경

2026-11-16 사용자 최종 변경: 앱 코드 변경마다 시뮬/에뮬 검증을 필수로 반복하지 않는다. 최초 기능 개발·사용자 요청·크래시/랜딩/권한/네이티브 등 구체 위험이 있을 때 필요한 범위만 실행한다. 저위험 리뷰/타입/문구 정리는 관련 테스트·정적검사 중심이고 미변경 동작의 기존 근거를 재사용한다. 단순 SHA/PR base 변경만으로 기기 재검증하지 않는다. 기존 공통 지침의 일괄 필수 문구를 정본에서 교체했고 제품코드/배포 변경은 없다. 이번 준비는 마감, 추가 리뷰·BE 후속 대기.

## 2026-11-16 CodeRabbit 안전 대응·유한 마감 지침

사용자 요청으로 전 프로젝트 CodeRabbit 대응을 기존 기능 보존·실제 요구사항 우선으로 명문화했다. 현재 코드에서 타당한 지적만 최소 수정하고 실제 호출/소비 흐름의 정상·실패 경로를 검증한 뒤 푸시한다. 이미 올린 리뷰 수정의 안전성을 물으면 요청 범위만 재검토한다. 미적용/별도 소유는 이유를 남기고 처리한 스레드를 Resolve하되 결함 해결로 과장하지 않는다. 끝없는 개선/봇 재요청/폴링은 금지하며 리뷰가 없으면 넘어간다. 요청된 cadence만 사용하고 마감 시 종료. AGENTS/DEVELOPMENT_STYLE/SESSION_WORKFLOW의 무제한 반복 문구를 교체, Claude 메모리와 Codex 로컬 지침도 동기화. 제품코드/PR/배포 변경 없음.

## 2026-11-19 앱 배포 경로 보고 지침

사용자 지침(항상): 앱 작업을 논의할 때는 스토어 심사가 필요한 네이티브 빌드 변경(새 네이티브 의존성·권한·네이티브 설정·바이너리)만 챙겨 알린다. CodePush 반영 시차, 아직 업데이트 안 된 사용자, 옛 앱 버전 과도기 동작은 개발 중 당연한 상태이므로 언급하거나 대비를 넣지 않는다(사용자가 물을 때만). DEVELOPMENT_STYLE의 Dentlink App Implementation Boundaries에 추가. DL-17505 논의 중 확정, 제품코드 변경 없음.

## 2026-11-19 방향 결정 근거 넘겨짚기 금지

사용자 지침: 방향을 정하는 근거(기존 선례·팀 약속)는 코드·자료로 확인한 적용 범위만 말하고, 일부 사례를 전체 규칙으로 일반화하거나 추정을 사실처럼 말하지 않는다. 계기: DL-17505에서 결제수단 5곳 전용 `useAppAwareToast`를 웹뷰 전체 약속으로 설명했으나 상용 주문상세는 웹 토스트(`useToast`). DEVELOPMENT_STYLE Requirement And Design Scope에 반영.

## 2026-11-19 QA 브랜치 양앱 STG·DEV CodePush

사용자 지시로 PR 유지, QA feat/DL-16140 양앱 Staging→Development CodePush. Office 8209ebec: STG iOS v353/Android v352, DEV v150/v150. Lab bbf1d96: STG v71/v71, DEV iOS v49/Android v48. 전부 활성·필수·100%. 웹은 사용자가 배포. 디자인 QA 4건(DL-17496/17501/17505/17506) 코드 완료, 사용자 QA 대기.

## 2026-11-19 오후 치과앱 2차 CodePush

DL-17521(청구서 목록 헤더 Billing Statements)·DL-17501 2차(Auto-apply 스위치) Office dcfe7aa3 → Staging iOS v354/Android v353, Development v151/v151 활성. Lab·웹 조치 없음. 사용자 QA 대기.

## 2026-11-19 시뮬·에뮬 실행 전 확인 지침

사용자 지침: 시뮬레이터·에뮬레이터·Metro를 띄워 확인하려면 먼저 묻고, 그 환경에 확인할 데이터가 있는지부터 확인한다. 데이터가 없거나 실기기 CodePush 후 사용자가 보는 편이 나으면 그렇게 제안한다. 계기: DL-17501 3차에서 묻지 않고 기기를 띄움. 같은 날 Office 7f43cd45(프로필 방식 토글) push, CodePush 미실행.

## 2026-11-19 저녁 치과앱 3차 CodePush

DL-17501 3차(Office 7f43cd45, 유저 크레딧 Auto-apply 프로필 방식 토글) → Staging iOS v355/Android v354, Development v152/v152 활성·필수·100%. Lab·웹 조치 없음. 사용자 실기기 확인 대기.

## 2026-11-19 마감 — DL-17524만 대기

본인 카드는 DL-17524 외 완료(17488·17477 QA 대기). 웹 PR4903 머지, Office PR354(7f43cd45)·Lab PR50(bbf1d96) 미머지, CodePush 소스=PR head. STG 최신 Office iOS v355/Android v354, Lab v71/v71. DL-17524는 사용자 DEV 데이터 세팅 알림 후 시뮬·에뮬 측정부터 진행.

## 2026-11-19 밤 브레이크포인트

양앱 CodePush(치과 348b7fe0 STG v356/v355·DEV v153, 기공소 116f77f STG v72·DEV v50/v49), PR #354·#50 본문에 오늘 카드 추가. 다음: DL-17535 → DL-17533(사용자 재개 지시 대기).

## 2026-11-19 앱 서버 저장 토글 지침 추가

DL-17501/DL-17524 결과를 DEVELOPMENT_STYLE "Dentlink App Implementation Boundaries"에 정리: Switch 컴포넌트 자체는 정상, 화면·저장 흐름에서 원인. 즉시 표시·저장 중 입력 허용·필드별 마지막 선택 순차 저장, 다음 값은 마지막 선택 기준, 저장 직후 확인 GET이 이전 값이면 0/200/500/1000ms 재확인, 토글 상태는 작은 컴포넌트로 분리, RefreshControl은 사용자 당김만, 재마운트 목록은 animateOnMount false·hitSlop 10, 공용 Switch 기본값은 범위 결정 없이 변경 금지, 양OS 첫/연속/되돌아감 확인(임시 로그 방법 포함, 시뮬·에뮬 실행 전 확인).

## 2026-11-19 작업 마감(브레이크포인트 1)

사용자 지시로 11/19 작업 마감. 치과 PR354 e7bc78e1·기공소 PR50 dca6220 미머지, 웹 PR4903 머지·배포. 남은 개발: DL-17535 → DL-17533. 다음은 11/20 작업 준비.
