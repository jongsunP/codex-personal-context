# DL-17236 · 치과 웹 주문 2단계 결제수단 안내

2026-12-24 · [상위 하단 To-be](https://innovaid.atlassian.net/browse/DL-17103)와 [담당자 댓글 45935](https://innovaid.atlassian.net/browse/DL-17236?focusedCommentId=45935) 검토 후 사용자가 홈 자동 선택 생략 방안의 구현을 승인했다. 치과 웹 로컬 구현 완료. 제품 커밋·푸시·PR·배포와 Jira 변경은 하지 않았다.

- 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-17236`
- 브랜치 `feat/DL-17236` · `origin/master@867da7245` 기준. Git 등록과 환경 파일 6개 상속 확인.
- 홈 URL 카테고리를 주문에 넣으면 2단계가 카테고리를 접는다. 제목 토글만으로는 선택값이 사라지지 않아 상품 입력 후 Next에서 저장을 요청할 수 있었다. 공통 4xx 문구와 제보는 일치하지만 실제 서버 응답은 미확인이다. 치과앱 main@8d203e53은 등록 필요 시 비샘플 상품과 Next를 숨긴다.
- `clinic/src/components/Order/OrderForm.tsx`에서 일반 DRAFT는 직원 조회 완료 후 홈 카테고리 적용 여부를 결정한다. 결제수단 미등록·주문 불가이고 서버 카테고리가 비어 있으면 홈 선택을 생략해 기존 등록 안내와 샘플을 표시한다. 저장된 선택·주문 정책·공용 UI와 오류 처리는 유지했다.
- 같은 폴더의 새 `OrderForm.test.tsx`에서 수정 전 자동 선택과 조회 지연 시 상품 노출을 각각 재현했다. 모의 데이터로 펼침·재토글, 샘플, 권한별 경로, 정상 주문, 저장값, 제한 사유와 우선 팝업을 검증했다. 신규 13건 포함 관련 Jest 11개 스위트 123건, 치과 웹 타입 검사, 포맷 및 diff 검사 통과. ESLint 오류 0, 원본과 같은 경고 2건.
- 실제 브라우저·DEV 계정 재현은 미실시. 다음은 사용자 승인 범위에 따라 화면 검증 또는 제품 Git·Jira 후속 진행. 제품 변경은 로컬 두 파일에만 있다.
