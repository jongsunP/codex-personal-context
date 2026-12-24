# DL-17236 · 치과 웹 주문 2단계 결제수단 안내

2026-12-24 · [상위 하단 To-be](https://innovaid.atlassian.net/browse/DL-17103)와 [담당자 댓글 45935](https://innovaid.atlassian.net/browse/DL-17236?focusedCommentId=45935) 대조. 세션·조사만 승인. Jira 해야 할 일 유지. 제품 변경 및 화면·서버 재현 없음.

- 워크트리 `/Users/parkjongsun/Repository/worktrees/dentlink-client-dl-17236`
- 브랜치 없음. `origin/master@867da7245` detached HEAD. Git 등록과 무시된 환경 파일 6개 상속 확인.
- 홈 일반 카테고리 ID가 1단계를 거쳐 2단계 URL에 남는다. OrderForm이 서버 카테고리가 비면 이 ID를 채우고, 공용 OrderCategoryForm은 originCategoryId가 있으면 펼침 요청보다 접기를 우선한다. 상품 선택은 따로 열려 있고 카테고리 제목 토글은 선택값과 제한을 바꾸지 않는다. 펼치면 일반 카테고리 위의 기존 안내가 보인다.
- 일반 상품과 치식을 입력한 후 Next는 별도 결제 검사 없이 상품 저장 PUT을 호출한다. 4xx 공통 안내가 제보 문구와 일치한다. 실제 응답과 원인은 미확인. 치과앱 origin/main@8d203e53은 등록이 필요한 비샘플에서 카테고리를 열고 하위 상품·Next를 숨긴다.
- 구현 승인 대기. 두 값(hasPaymentProfile, isOrderEnabled)이 모두 꺼진 치과의 홈 일반 상품 진입에서 URL 자동 선택보다 기존 등록 안내를 우선한다. 샘플·저장된 주문·주문 가능 치과·카드 등록 후 제한·미수금·권한별 버튼과 샘플 사용 후 선행 팝업은 유지한다. 공통 오류와 주문 정책 변경은 제외한다.
