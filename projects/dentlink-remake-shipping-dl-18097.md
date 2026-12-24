# 기공소 웹 리메이크 주문 배송 정보 · DL-18097

## 2026-12-24 읽기 전용 조사 완료 · 구현 승인 대기

- **상용에서도 같은 조건이면 발생 가능.** 기공소 웹 GitHub Actions 최신 성공 배포는 [상용 12/21 `1deff5d84`](https://github.com/Innvoaid/dentlink-client/actions/runs/50765839557)와 [STG 12/23 `1cfb5d411`](https://github.com/Innvoaid/dentlink-client/actions/runs/51289756850). 두 실행의 ECS 배포 단계 성공을 확인했다. 두 커밋과 `feat/DL-18097@867da7245`의 `lab/src` 및 배송 모델 트리가 각각 일치한다. 상용 주문 접근·실재현은 하지 않았고 STG 제보 주문의 실제 응답과 운송장 회차는 미확인이다.
- **원인.** 주문과 [배송 추적 목록](https://github.com/Innvoaid/dentlink-client/blob/1deff5d840d63ca085a4dad71b08c36d35b4f6bb/lab/src/services/shipment/shipping.query.ts#L122-L134)은 따로 조회한다. [기존 예외](https://github.com/Innvoaid/dentlink-client/blob/1deff5d840d63ca085a4dad71b08c36d35b4f6bb/lab/src/components/OrderDetail/OrderDelivery.tsx#L68-L82)는 실물 리메이크 검토 중(희망 배송일)과 승인 대기(출고 예정일)만 포함한다. 디자인 진행 중(`IN_PROGRESS` + `DESIGN`)에는 회차 필드가 없는 목록에서 [발급된 첫 출고 건](https://github.com/Innvoaid/dentlink-client/blob/1deff5d840d63ca085a4dad71b08c36d35b4f6bb/lab/src/components/OrderDetail/OrderDelivery.tsx#L240-L257)을 요약에 쓰고 이력에서 뺀다. 목록이 나중에 오면 출고 전 요약 날짜·일수가 사라진다. 이 분기에 3초 타이머는 없다.
- **확인.** 각 배포 SHA의 OrderDelivery를 메모리에서 변환해 React·날짜 등 의존성을 모의 처리하고 9가지 입력씩 비교했다. 2회차 디자인 진행 중에 과거 배송 완료 출고 1건을 추가하면 ‘출고 예정일 4일 남음 2026/12/28’ → ‘배송 조회’, 클릭 시 그 운송장 ID가 전달됐다. 펼친 일정에는 예정일이 남았다. 픽업만 있거나 운송장 생성 중이면 예정일 유지. 검토 중·승인 대기는 과거 건을 이력에 유지한다. 제작 중 선발급 및 출고 후에는 최신 건을 조회한다. 브라우저·실서버 검증은 하지 않았다.
- **수정 제안(난이도 낮음).** 웹 OrderDelivery의 `beforeRemakeShipment`에 실물 리메이크 디자인 진행 중만 추가해 예정일·일수와 일정·달력을 유지하고 운송장은 이전 배송 조회로 보낸다. 일정이 없을 때는 승인 대기의 기존 처리 유지. 회차를 날짜로 추정하지 않는다. OrderDelivery.test.tsx에서 지연 응답 전후·이력 클릭·제작 중 선발급을 구분한다. 제작 대기·제작 중·출고 후 조건은 임의로 바꾸지 않는다. [기공소앱 main 976ac31](https://github.com/Innvoaid/dentlink-lab-app/blob/976ac318a4f6892befb9dc12042c80ebe38a481c/src/configs/utils/orderDetailDelivery.ts#L181-L187)도 같은 조건이라 가능성만 확인했다. 앱 배포·재현은 미확인이다.
- **재개.** 담당 하위 DL-18097의 웹 구현 지시 대기. 제품 작업본 clean, Jira·Slack·제품 코드·PR·배포 변경 없음.

## 2026-12-24 메인 인계

- [작업 DL-18097](https://innovaid.atlassian.net/browse/DL-18097) · [상위 DL-18096](https://innovaid.atlassian.net/browse/DL-18096) · [슬랙 제보와 영상](https://innovaidhq.slack.com/archives/C04T5SU6A2U/p1798076696500919). 자동 생성된 하위 카드 담당자를 사용자가 Frankie로 변경한 뒤 Jira에서 확인했다. 상위는 근거로만 유지한다.
- 작업 폴더 세션 `01a2a5dd-e2db-7e02-b33a-01037d9d17c7` · `~/Repository/worktrees/dentlink-client-dl-18097` · `feat/DL-18097` · `origin/master@867da7245`. 처음 사용한 상위 번호를 동일 작업본에서 하위 번호로 정정했다. 기존 폴더·로컬 브랜치 중복 없음. 등록·HEAD·clean·환경 파일 6개 일치 확인.
- 스테이징 웹 주문 7000004653, 리메이크 2회차 디자인 진행 중. 영상 새로고침 뒤 4.65초에 출고 예정일이 보이고 6.67초에는 배송 조회로 바뀐다. [DL-17936](https://innovaid.atlassian.net/browse/DL-17936)은 승인 대기, [DL-18027](https://innovaid.atlassian.net/browse/DL-18027)은 검토 중 관련 이력이다.
- 조사 시점의 Git 후보는 기공소 상용 태그 prd/lab/v1.97.0@1deff5d84, origin/stage@1cfb5d411이다. 전담 세션에서 실제 배포본·발생 조건을 대조하고 상용 가능성과 실재현을 구분해 보고한다. 수정·배포 승인 전이다.
