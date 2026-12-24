# DL-17236 · 치과 웹 주문 2단계 결제수단 안내

**12/24 마감** · [#5128](https://github.com/Innvoaid/dentlink-client/pull/5128)이 최종 `release/v1.97.1@1f8c537b1`에 병합됐다. 상용 서울·오하이오 배포와 1.98.0 통합, Jira 완료 확인. 전용 작업본과 로컬 브랜치를 제거하고 웹 원격은 보존했다. [최종 정리](dentlink-clinic-dl-17014.md).

## 접수 및 구현 당시 기록

2026-12-24 · [상위 하단 To-be](https://innovaid.atlassian.net/browse/DL-17103)와 [담당자 댓글 45935](https://innovaid.atlassian.net/browse/DL-17236?focusedCommentId=45935) 검토 후 홈 자동 선택 생략 방안을 구현했다. 커밋·푸시·PR 승인으로 [#5128](https://github.com/Innvoaid/dentlink-client/pull/5128)을 열었다. 병합·배포·Jira 변경은 하지 않았다.

- 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-17236`
- 브랜치 `feat/DL-17236` · `origin/master@867da7245` 기준. Git 등록과 환경 파일 6개 상속 확인.
- 홈 URL 카테고리를 주문에 넣으면 2단계가 카테고리를 접는다. 제목 토글만으로는 선택값이 사라지지 않아 상품 입력 후 Next에서 저장을 요청할 수 있었다. 공통 4xx 문구와 제보는 일치하지만 실제 서버 응답은 미확인이다. 치과앱 main@8d203e53은 등록 필요 시 비샘플 상품과 Next를 숨긴다.
- `clinic/src/components/Order/OrderForm.tsx`에서 일반 DRAFT는 직원 조회 완료 후 홈 카테고리 적용 여부를 결정한다. 결제수단 미등록·주문 불가이고 서버 카테고리가 비어 있으면 홈 선택을 생략해 기존 등록 안내와 샘플을 표시한다. 저장된 선택·주문 정책·공용 UI와 오류 처리는 유지했다.
- 같은 폴더의 새 `OrderForm.test.tsx`에서 수정 전 자동 선택과 조회 지연 시 상품 노출을 각각 재현했다. 모의 데이터로 펼침·재토글, 샘플, 권한별 경로, 정상 주문, 저장값, 제한 사유와 우선 팝업을 검증했다. 신규 13건 포함 관련 Jest 11개 스위트 123건, 치과 웹 타입 검사, 포맷 및 diff 검사 통과. ESLint 오류 0, 원본과 같은 경고 2건.
- 수정본을 내부 브라우저에서 DEV 치과 두 곳(미사용 샘플, OWNER)으로 검증했다. 로그인과 소속 목록 우선순위 등은 로컬에서 처리하고, 결제·주문 가능 상태와 임시 주문·카탈로그는 DEV를 사용했다. 수정 전 브라우저 재현과 상품 저장 이후는 검증하지 않았다.
- 결제 미등록·주문 불가 치과에서 홈 Restorations 클릭 → 환자 입력 → Next로 2단계까지 categoryId가 전달됐다. 처음부터 Category가 펼쳐지고 등록 안내와 Add Now가 보였다. 접으면 안내도 숨고 다시 열면 복원됐다. 상품 선택·Next와 상품 조회는 없었다. Order List → Place Order에서도 2단계 안내를 확인했다.
- 주문 가능 치과는 홈 퀵메뉴에서 Restorations 상품이 자동으로 열렸다. 일반 Place Order는 Category부터 열리고 수동 선택 시 같은 상품이 보였다. Crown & Bridge 선택 후 Teeth 및 Next 노출 확인. 검증용 DEV 임시 주문 5건 삭제, 로그아웃과 서버 종료 완료.
- 접기 외에 치과 정보를 다시 조회해도 홈 값이 복원되지 않음을 확인했다. 별개로 기존 차단 안내가 포인터만 막아 Tab → Enter로 상품 선택창이 열렸다. 사용자 추가 승인 후 일반 카테고리 버튼에도 기존 차단 조건을 적용했다. 샘플·안내 버튼과 개별 비활성 스타일은 유지했다.
- 추가 검증에서 관련 Jest 11개 스위트 126건, 타입 3종·lint·DLOS·공용 커버리지 통과. 공용 UI는 Storybook 플러그인 충돌로 루트·패키지 ESLint 설정을 따로 실행해 각각 기존 경고 1건, 오류 0건. E2E 정적 NO_IMPACT, 전체 실행 안 함.
- 같은 내부 브라우저·DEV 조건에서 홈 퀵메뉴와 일반 주문을 재검증했다. 제한 치과는 일반 버튼 13개를 건너뛰고 샘플 ↔ Add Now로 포커스 이동, 샘플 선택과 등록 화면 진입 확인. 정상 치과는 키보드로 Restorations 선택 후 상품·치아·Next 표시, 홈 자동 선택 유지. 이번 임시 주문 4건도 삭제하고 서버 종료. 실제 등록·주문은 하지 않았다.
- `c161fe80a`와 `f1dd88b79`를 같은 [#5128](https://github.com/Innvoaid/dentlink-client/pull/5128)에 푸시했다. `release/v1.98.0` 대상(상·하위 Jira fixVersion 미지정, master 이후 유일한 웹 릴리즈). OPEN, 검토·병합 가능, 4개 파일, 로컬·원격·PR HEAD 일치. 사용자 요청으로 PR 본문에 홈 자동 선택·키보드 차단 수정과 검증 결과를 반영하고 저장본을 확인했다. 병합·배포·Jira 변경은 하지 않았다.
- [CodeRabbit 검토](https://github.com/Innvoaid/dentlink-client/pull/5128#issuecomment-8020779148)가 최신 `f1dd88b79`까지 완료됐다. Merge Risk Minimal, 조치 요청·스레드·사람 승인 0건. 봇 환경에서 ESLint 3개 파일이 생략돼 로컬 변경 4개 파일을 확인했다(오류 0, 기존 경고 3). 기존 `.coderabbit.yml`의 reviews.guidelines 인식 경고는 이번 변경 범위 밖이다. 후속 제품 수정·병합·배포 없이 종료.
