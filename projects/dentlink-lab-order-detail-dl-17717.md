# 기공소 전용 주문 상세 · DL-17717·DL-17718

## 2026-12-03 초기 세팅과 기본 조사

- 목적은 치과 주문 상세와 분리해 기공소 자체 주문 상세를 웹과 기공소앱에 제공하는 것이다. 사용자 설명상 피드백은 새 API가 나올 예정이고, 그 외는 기존 기능을 유지하며 디자인을 변경하는 전제다. 디자인은 DLOS만 사용한다. 시안에 DLDS가 있거나 사용을 고려할 경우 먼저 사용자 확인을 받는다.
- [웹 DL-17717](https://innovaid.atlassian.net/browse/DL-17717)과 [기공소앱 DL-17718](https://innovaid.atlassian.net/browse/DL-17718)은 DL-17321 직속 하위로 Frankie(박종선) 담당이다. 조회 시 두 카드 모두 해야 할 일이고 본문에 기재된 내용이 없으며 댓글·첨부는 각 0건이다.
- 사무실 Mac 작업 폴더 프로젝트 `4a13e754-960d-4ca3-b716-8f7a19311b64`, 채팅 `01a23b6d-e06a-78f3-8fb3-203cb52d1506`. 웹 워크트리 `/Users/parkjongsun/Repository/dentlink-client-dl-17717/dentlink-client`는 Git 최상위·등록·채팅의 저장 cwd와 일치한다. 로컬 `feat/DL-17717`의 HEAD는 생성 시점 원격 master `63be5b99e88a2bf51127d7b488b72a9184e79452`. Git이 무시하는 로컬 env 6개 복사·동일성 확인, 제품 변경 없음.
- 웹 상세 진입점은 `lab/src/pages/orders/[order_id]/index.tsx`의 `OrderDetailPage`다. 기존 `/Users/parkjongsun/Repository/dentlink-lab-app`를 읽기 전용 확인했다. `src/features/orderList/screens/OrderDetailScreen.tsx`가 `/orders/{orderId}`를 WebView로 연다. 앱 원격 main과 release/v1.1.0은 조사 시점 `b1ece9e99`다. 앱 워크트리는 생성하지 않았다.
- 사용자가 이번에는 목적 확인까지로 확정했다. [Figma 주문 상세](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360)는 링크·노드만 식별했다. 재개 시 ① Figma의 화면 문구·설명 등 텍스트와 댓글만 읽고 반영할 요청 정리 ② 그다음 시각 디자인을 확인해 웹·앱 작업 범위 및 확인할 점 정리 ③ 작업 전 브리핑 순서로 진행한다. 텍스트·댓글·시각 디자인 검토는 대기 중이며 구현은 별도 승인 후 시작한다.
