# 기공소 전용 주문 상세 개발 가이드

2026-12-03 구현 전 조사 기준 · Frankie(박종선) · [웹 DL-17717](https://innovaid.atlassian.net/browse/DL-17717) · [기공소앱 DL-17718](https://innovaid.atlassian.net/browse/DL-17718) · [Figma 주문 상세](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360)

**웹 시안 최종 대조 · 2026-12-10.** 리메이크는 피드백 다음에 표시한다. 회차 CAD는 리메이크 정보와 주문 정보 사이에, 독립 CAD 카드는 주문 의사 정보 다음에 놓는다. 업로드 후 CAD 개수는 설명에만 있어 접힘·펼침 시안대로 생략했다. [CAD 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=712-15307) · [검증 기록](dentlink-lab-order-detail-dl-17717.md)

**웹 튜토리얼 · 2026-12-11.** DLOS Tutorial이 현재 단계의 카드 위치·교체를 추적한다. 일부가 사라지면 남은 카드, 전부 사라지면 다음 유효 단계로 이동한다. 긴 카드 묶음은 안내 중에도 스크롤할 수 있다. 주문 상세의 4단계 안내는 `?tutorial=preview`, 피드백 팝업은 `?tutorial=feedback`으로 확인한다. 피드백 예시 이미지는 공용 CDN의 `/assets/images/onboarding/lab-order-detail-feedback.png`를 사용한다. 개발·운영 CDN 업로드는 사용자가 완료했다. 개발 화면 표시 확인 완료. 자동 노출 대상·시점·횟수와 안내 순서는 미정이다. [검증과 재개 지점](dentlink-lab-order-detail-dl-17717.md)

**웹 피드백 · 2026-12-11.** 현재·연관 주문을 독립 카드로 표시한다. 목데이터 7종을 검증했다. [읽음 처리와 API](#피드백-시안-조사와-새-api) · [웹 저장 지점](dentlink-lab-order-detail-dl-17717.md)

**밀링 공정 이력 · 2026-12-11.** 자체 기공소의 공정 이력이 있는 주문은 타임라인 레일 맨 위에 기존 DLOS 표를 둔다. 구분 열의 배지로 공정별 사건을 확인하고 표를 가로로 스크롤해 제조 주문·LOT, 처리자, 사유를 본다. [검증 기록](dentlink-lab-order-detail-dl-17717.md)

**웹 E2E·Amplitude · 2026-12-11.** 배송·상태 변경·피드백에서 주문 상세를 거치는 기존 시나리오만 유지한다. 상태 변경은 현재 주문 헤더와 모달 안에서, 완료 판정은 현재 단계에서 확인한다. 연관 주문 피드백을 직접 열고 접을 때만 `relatedorder_toggle_click`에 현재 주문 ID 문자열과 `open` 또는 `close`를 보낸다. `orderdetail_view`의 `isNewRelatedOrder`는 표시 대상 최근 5건의 N 배지 여부다. 미조회와 빈 배열을 구분하고 조회가 늦어도 이벤트를 중복 전송하지 않는다.

**웹 푸시 완료 · 2026-12-10.** 주문 상세와 피드백 변경을 반영한 커밋은 [fd403bd53](https://github.com/Innvoaid/dentlink-client/commit/fd403bd5381e7b8a0e24cd9f512f86b5e8f8a532)이다. 책임자·담당자 아바타 변경, 디지털 제작 정보, 달력 범례, 리메이크의 원주문 정보와 현재 회차 승인 정책, 타임라인 첨부·색상, 피드백 N 배지를 반영했다. 출고 완료·완료의 일반 주문은 리메이크만 표시한다. 12월 11일 사용자 확정에 따라 다단계 틀니는 다음 단계 주문이 가능할 때 기존 버튼을 함께 표시한다. 피드백 조회·읽음과 알림 설정은 서버 계약 대기다. [웹 검증과 재개 지점](dentlink-lab-order-detail-dl-17717.md)

**이전 기록 · 2026-12-08.** 웹 본문 1,300px·최소 여백 30px, 치식도 배경 255~420px, 피드백 표시 정책과 리메이크 피드백을 반영했다. 배송 달력과 연관 피드백 최근 5건을 검증하고 원격 브랜치에 반영했다. 웹의 다음 단계는 기공소 피드백 API·읽음 연동이다. 기공소앱과 통합 QA는 별도 대기다. [12월 8일 커밋](https://github.com/Innvoaid/dentlink-client/commit/0ff5b438eee649bf2237bee8db4eea2060b08fe7) · [검증·디자인 차이 기록](dentlink-lab-order-detail-dl-17717.md)

## 다음 확인과 재개 기준

| 새로 확인한 기준 | 적용 범위 |
|---|---|
| 환자 정보 | 모든 주문에서 타이틀의 ‘환자 정보’ 버튼(한글 68×22px)을 누르면 배경이 어두워지고 500px 패널이 열린다. 이름, 등록된 성별·생년월일·메모, 케이스별 주문을 표시한다. 구형 주문은 저장된 환자 이름으로도 열 수 있다. 패널은 본문 위에 겹친다. 열고 닫을 때 본문 폭, 링크톡·레일 위치와 레일 개폐 상태를 유지한다. 기존 ‘주문 N건’ 안내는 새 댓글과 패널 그림으로 대체됐다. 레일 그림에는 여전히 ‘추가 정보’가 있다. [디자이너 답변과 패널](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=955-77090#2036230096) |
| 링크톡 | 데스크톱 두 열에서는 왼쪽 정보 하단과 배송 카드 높이에 따라 760~1,020px 안에서 변한다. 한 열에서는 기존 가용 높이 계산에 같은 범위를 적용했다. 한 열의 계산 방식은 FE 결정이다. [높이 안내](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=846-27631) |
| 배송 정보 v2 | 검토 중 픽업일·희망 배송일의 날짜 값은 14px다. 펼친 PVS 픽업일의 배송 조회 글자는 13px, 상단 배송 조회 글자와 두 트럭 아이콘은 14px다. 헤더 달력은 조회 전용이며 화살표로만 월을 이동한다. 펼친 출고 예정일의 연필로 기존 편집 창을 연다. 조회와 편집 권한을 구분한다. 일정 행에는 진행 단계만 표시하고, 출고·배송 완료 후에는 실제 날짜를 사용한다. 상단 배송 링크는 회차와 관계없이 가장 최근에 발급된 출고 운송장의 추적 상세를 연다. [배송 상태별 그림과 안내](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=985-29812) |
| DLOS와 FE 선택 | 시안의 달력 그림을 공용 아이콘 패키지에 추가해 DLOS IconButton에 연결했다(버튼 22px, 그림 18px). 기존 DLOS SidePanel·Button·IconButton·Compact Calendar를 사용했다. 조회 달력에서 한 일정은 날짜 뒤 색 원으로, 같은 날 두 일정은 날짜 아래 두 색 점으로 표시한다. 같은 날 3개 이상이면 범례 순서인 PVS → 출고 → 배송 → 희망 중 앞선 두 점을 표시한다. 범례에는 해당 일정이 모두 남는다. 기존 날짜 변경·운송장 상세는 DLDS를 내부에서 쓰는 공용 모달을 재사용한다. 이번에 추가한 UI에는 DLDS를 도입하지 않았다. |
| 연관 주문 피드백 | 주문 수와 무관하게 작성 시각이 최근인 피드백 최대 5건을 표시한다. 배지 집계는 표시한 의견을 기준으로 하고 각 의견은 원 주문을 새 탭으로 연다. 현재 주문 피드백은 별도로 표시한다. [최종 답글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-33922#2038414212) |
| 기공소앱 | 375×812 기본 시안에서 환자·배송·제품·의사 정보, 하단 5개 도구, 링크톡 플로팅 버튼을 확인했다. 앱의 상태별 패널과 파일·출력 동작은 후속 검토 대상이다. 앱 구현은 별도 승인 시 시작한다. [기공소앱 기본 화면](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=990-29364) |

**배송의 그림·안내와 확인할 사항**

- **배송 요약 확정 · 12월 7일 12:21~12:25 KST.** 출고 운송장 발급 전에는 왼쪽에 출고 예정일, 오른쪽에 남은 일수 또는 지난 일수와 날짜를 표시한다. 식별 가능한 현재 출고 운송장이 먼저 발급되면 제작 중이어도 요약의 날짜 자리에 배송 조회 링크가 나타난다. 실출고 후에는 배송 중, 배송 완료 후에는 배송 완료 링크를 쓴다. 픽업 운송장은 출고 판단에서 제외하며, 실제 일정의 단계와 날짜는 기존 주문 상태를 따른다. 배송 없는 제작 완료의 완료일 표시는 유지한다. 컴포넌트 설명에 남은 출고 후 요약 날짜는 최신 그림·댓글에서 빠졌다. [요약 정책](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=958-29558#2036317567) · [아이콘 변경](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=958-29558#2036317755) · [요약 글자·트럭 14px](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=958-29558#2036319869)
- **확정된 날짜 정책.** 주문 상세의 배송 일정·달력 범례·환자 정보·파일·메모 및 링크톡 날짜 구분선은 현재 선택한 소속 기공소의 국가코드(`activeEmployee.employer.countryCode`)로 표시 형식을 정한다. 개인이 선택한 날짜 설정을 읽는 경로는 없다. 12월 7일 예시로 한국은 2026/12/07, 미국·캐나다는 12/07/2026, 영국·호주 등은 07/12/2026이며 국가 정보가 없으면 미국식이다. 링크톡의 말풍선 시각은 기기 현지 시각 12시간제(3:05 PM), 메시지 메뉴의 발송 일시는 같은 국가 형식에 24시간제(15:05)를 붙인다. 달력 월·요일의 언어와 배송 항목 옆 치과 국가 표기는 숫자 날짜 형식과 별개다. 기존 날짜 형식과 배송 요약 줄 노출 기준 모두 확정됐다. [국가 선택](https://github.com/Innvoaid/dentlink-client/blob/88f0de0a41c63d2438de0fbdc8e079aaf869e036/lab/src/atoms/common.ts#L83) · [국가별 형식](https://github.com/Innvoaid/dentlink-client/blob/88f0de0a41c63d2438de0fbdc8e079aaf869e036/shared/configs/utils/dateFormat.ts#L41)
- **상단 배송 조회와 이력.** 원주문·리메이크 모두 최근 발급된 출고 운송장 한 건을 상단에서 연다. 기공소 조회의 배송 ID 내림차순에서 픽업·입고와 발급 전 출고를 건너뛴다. 새 리메이크 운송장 발급 전에는 직전 출고를, 발급 후에는 새 운송장을 연다. 상단에 표시한 건을 제외한 이력은 기존 순서대로 펼쳐 각각 조회한다. 회차 식별 API는 이 동작에 필요하지 않다. Mimi가 상단에서 최근 배송을 조회하는 방식에 동의했다. [이력 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=985-29974)

**확정된 첨부 안내 동작.** 리메이크 이력의 첨부 건수를 누르면 선택한 이력 회차의 파일 레일이 열린다. 다른 도구를 보거나 레일이 닫힌 상태에서도 같은 동작이다. 이미 파일 레일이 열려 있으면 해당 회차로 전환한다. 이력 회차 칩만 바꿀 때는 파일 레일을 움직이지 않는다. 일반 파일 진입은 주문의 현재 회차가 기본이다. [첨부 안내 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=891-51216)

**현재 디자이너 질문은 해결됐다.** 12월 7일 12:13 KST Mimi 댓글이 붙은 리메이크 시술 배너 원본에서 만료 문구가 ‘치료 계획이 만료되었습니다.’로 바뀌었다. 거절 배너에는 기존 거절·재요청 안내가 남는다. 웹 한·영 문구에 반영했고, 로컬에서 만료와 거절 배너가 각각 구분됨을 확인했다. [댓글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=864-50243#2036312329) · [만료 원본](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=864-50235)

FE 판단으로 추가 질문이 필요 없는 메모는 두 건이다. 중복 PVS는 디자이너의 재검토 메모로 두고 개별 운송장 조회를 유지한다. 환자 정보는 상단 버튼과 패널이 확정됐고 현재 오른쪽 레일 시안에 ‘추가 정보’가 있으므로 치과 정보·주문 가격을 유지한다. 별도 변경안이 나오면 다시 대조한다. [PVS 댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034646481) · [레일 제안](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034656037)

승인 배경은 시안의 초록과 배포된 DLOS 토큰 값이 달라 웹은 DLOS 값을 쓴다. 레일·패널 신규 요소, 기존 공용 화면의 DLDS 잔존 및 다른 FE 판단은 아래 ‘디자이너 전달용 DLOS 적용 내역’과 ‘다음 주에 모아서 확인할 일’에 있다.

실제 주문의 배송일 저장·파일 업로드, 역할을 바꿔 승인 요청부터 결과까지 확인하는 과정, 실물 출력은 통합 QA에서 진행한다. 통합 QA와 별도 기공소앱 개발은 웹의 남은 개발 목록에서 제외한다. 웹은 이전 배송 카드를 기존 주문별 조회에 연결했고 피드백 UI를 모의 데이터로 확인했다. 피드백의 실데이터·읽음 동기화는 새 기공소 API 이후 연결한다.

## 주문 상세 반응형 UX 기준

Frankie가 공유할 요약은 글로벌 메뉴, 레일 메뉴, 내용 패널 배치, 본문 축소, 링크톡 높이, 선택·스크롤의 여섯 항목이다. 이 기준을 기공소 웹에 반영하고 아래 경계에서 검증했다. 디자이너 공유는 Frankie가 직접 한다.

적용 대상은 기공소 웹 주문 상세다. **주문 상세 전체 폭**은 왼쪽 글로벌 메뉴 옆에서 화면 오른쪽 끝까지다. **본문**은 여기서 레일 메뉴와 본문 옆에 열린 패널 공간을 뺀 부분이며, 주문 정보 열과 배송·링크톡 열을 담는다.

| 상황 | 화면 동작 | 결정 근거 |
|---|---|---|
| 왼쪽 글로벌 메뉴 | 다른 기공소 페이지의 표시·접힘 동작을 따른다. 메뉴 폭이 변하면 주문 상세가 남은 공간을 다시 측정한다. 일반 기공소의 공통 메뉴는 창 폭 720px 이상에서 표시되며 펼침 248px, 수동 접힘 32px다. 공유 기공소는 공통 메뉴 폭 230px를 쓴다. | 서비스 공통 정책 |
| 진입·새로고침 | 오른쪽의 접힌 레일 메뉴(75px)는 모든 창 폭에서 남는다. 선택 항목의 **내용 패널**은 주문 상세 전체 폭 1,670px 이상이면 열림, 미만이면 닫힘이 기본이다. | 디자인 |
| 열린 패널의 위치 | 패널을 본문 옆에 두어도 주문·제품 정보와 배송·링크톡 두 열이 잘림 없이 들어가면 별도 공간을 쓴다. 부족하면 패널만 본문 오른쪽 위를 덮는다. 이때 카드 폭, 줄바꿈, 열 개수와 치식도 크기는 닫혔을 때와 같다. 패널은 400px를 쓰되 아주 좁으면 레일 메뉴를 제외한 공간 안에 맞춘다. | 디자이너와 재합의한 UX + FE 공간 판정 |
| 넓은 창을 줄임 | 왼쪽 주문·제품·의사 정보가 먼저 줄어든다. 두 열에서는 배송·링크톡을 담는 오른쪽 열의 선호 폭을 **테두리 포함 400px**로 두고 두 카드가 그 열을 채운다. 본문 자체에 두 열이 들어가지 않으면 **주문 정보 → 배송 → 링크톡** 순서로 쌓이며 각 카드가 본문 폭을 쓴다. 본문 최대 폭은 1,300px이고 양쪽 최소 30px를 두고 가운데에 놓는다. 치식은 기존 스케일을 유지하며 배경은 255~420px 안에서 조절한다. | 줄어드는 순서·단일 열은 합의, 400px 정렬은 FE 결정 |
| 링크톡 높이 | 두 열에서는 배송 아래에서 왼쪽 정보 하단까지 채운다. 왼쪽 카드나 배송이 펼쳐지거나 접힐 때도 계속 맞추며 높이는 760~1,020px이다. 데스크톱 한 열에서는 화면에서 채팅에 쓸 수 있는 높이에 맞춰 헤더·입력창이 보이도록 하고 메시지 목록 안에서 스크롤한다. | 두 열은 디자이너 확인, 데스크톱 한 열은 FE 결정 |
| 메뉴·화살표·창 크기 | 다른 항목을 누르면 해당 패널이 열리고, 열린 항목을 다시 누르면 닫힌다. 화살표는 선택을 유지하고 개폐한다. 같은 1,670px 구간에서는 수동 상태를 유지하고, 경계를 넘으면 기본 개폐를 다시 적용한다. 선택은 URL로 유지한다. 기본은 파일, 명시적 DETAIL은 추가 정보다. 메모에서 창을 줄여 패널이 닫혀도 같은 주문에서 다시 열면 메모와 작성 중 내용이 남는다. | 합의한 선택·개폐 분리 + FE 상태 처리 |
| 세로 스크롤 | 레일은 공통 헤더 바로 아래를 유지하고, 긴 패널 목록은 패널 안에서 스크롤한다. | 사용자 점검·기존 동작 |

**공용 DLOS와 주문 상세의 역할.** 재사용할 동작은 주어진 공간 안에서 메뉴를 유지하고, 패널을 옆에 열거나 겹쳐 여는 것이다. 사용하는 화면이 기본 개폐 기준, 패널 폭과 필요한 최소 본문 폭을 제공한다. 배치 판정과 렌더링에 같은 치수를 사용한다. 주문 상세의 1,670px 기준, 배송·링크톡 열의 선호 폭, 메뉴별 URL·권한·메모 상태는 주문 상세에서 관리한다. 본문 오른쪽 열과 레일 내용 패널은 각각 폭을 결정하는 별개의 영역이다.

**디자이너에게 공유할 FE 결정.** 1920·1440 시안 모두 오른쪽 열 외곽 398px, 배송 외곽 396px, 링크톡 외곽 398px였다. 두 카드 모두 안쪽 1px 테두리를 포함한 측정값이다. 같은 열의 두 카드 오른쪽 가장자리를 맞추기 위해 배송은 +4px, 링크톡은 +2px인 400px를 FE 기준으로 정했다. 원본 수치의 유래는 확인되지 않았다. 기존 데스크톱 한 열 링크톡의 694px은 대표 시안에서 정책 근거가 확인되지 않아 가용 높이 방식으로 대체한다. [1920 오른쪽 열](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104900) · [1440 오른쪽 열](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-106503) · [패널 배치 안내](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=846-27586) · [링크톡 높이](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034511688)

**12월 4일 구현·검증.** DLOS에 재사용 가능한 `RailLayout`을 추가했다. 화면은 기본 펼침 폭, 패널 폭, 본문에 필요한 최소 폭을 전달한다. 주문 상세에서는 제품 옵션 320px와 카드 좌우 테두리·여백, 열 간격, 오른쪽 열, 본문 여백을 더한 842px에서 두 열이 들어간다. 차트와 옵션은 더 좁은 카드에서 위아래로 배치할 수 있다. 현재 치수로 전체 폭 1,317px(본문 842 + 메뉴 75 + 패널 400)부터 옆에 열리며 1,316px에서는 겹친다. 이 수치는 이번 화면의 계산 결과다. 이전 구현의 1,242px, 로컬 창 1,505px를 공통 경계로 쓰지 않는다.

기존 개발 서버가 초기에 응답 지연을 보여 같은 워크트리의 별도 3731 포트에서 로그인한 DEV 주문을 열고, 긴 제품명과 메모 목록은 테스트 응답으로 검증했다. 전체 폭 1,669↔1,670px 자동 개폐와 메모 초안 유지, 기본 메뉴, 좁은 메모 직접 링크, 패널 독립 스크롤, 1,316↔1,317px 배치, 패널 닫힘 시 전체 폭 916↔917px 한 열·두 열 전환을 확인했다. 겹침 전후 본문·치식도 폭과 제품 행 높이가 같았고, 390px 창에서 메뉴 75px와 패널 315px가 표시됐다. 글로벌 메뉴 수동 접기와 세로 스크롤 후 헤더·레일 간격은 0px였다.

배송을 펼쳤다 접을 때 두 열의 링크톡은 973→864→973px, 왼쪽 하단과 차이는 0px였다. 긴 주문은 최대 1,020px였다. 데스크톱 한 열의 창 높이 780→960px에서 링크톡은 688→868px였고 입력창과 내부 스크롤을 확인했다. 모바일 전환 효과가 데스크톱 채팅 높이에 지연을 주던 부분도 바로잡았다. Lab·DLOS 타입 검사, 주문 상세 12개와 DLOS 기존 479개·신규 레일 회귀 테스트 1개 통과. 새 DLDS 사용은 없다. 검증 서버를 종료한 후 사용자 서버(3005)의 실제 DEV 목록에서도 주문 상세를 열었다. 전체 폭 1,672px에서 배송 카드 400px·레일 메뉴 75px를 확인했다. 제품은 `feat/DL-17717`에 미커밋 상태다.

## 12월 4일 후속 구현 · 파일 회차, 달력, 리메이크 이력

- **파일 레일**은 원주문에선 원주문, 리메이크 주문에선 주문의 현재 회차로 시작한다. 현재 회차에 파일이 없어도 빈 상태를 표시한다. 열려 있는 주문에서 직접 회차를 바꿀 수 있고 이력 카드 회차와 독립이다. [디자이너 댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034637088)
- **배송 달력**은 시안의 아이콘 크기 18px와 DLOS cool 700을 적용한다. 출고 예정일을 바꿀 수 있는 상태·소속 조건과 날짜 계산은 기존 로직을 쓴다. [디자이너 댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034646902)
- **리메이크 이력**은 기공소 웹 전용으로 분리했다. 카드 전체 접기를 제거하고 보라색 테두리, 회차 칩, 선택 회차 승인 배너, 리메이크 정보를 표시한다. 12월 10일 최종 대조 후 순서는 리메이크 정보 → CAD → 주문 정보 → 파일 목록이다. 담당자·사유·조건부 승인 상세·첨부·CAD는 선택한 회차의 응답을 쓴다. 첨부는 건수 안내에서 해당 회차의 파일 레일로 이동해 미리보기·다운로드한다. 승인 상세와 CAD 다운로드·최신 회차 원본 등록은 기존 진입과 권한을 유지한다. [이력 카드](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=891-51328) · [승인 상태](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=864-50243) · [승인 상세](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=864-49115) · [CAD](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=864-50636)
- **DLOS와 FE 판단**. DLOS ChipItem에 Figma Primary 변형을 추가했다. 선택은 primary 600, 미선택 호버는 primary 700이다. 기공소 전용 배지는 기존 DLOS Badge를 사용한다. 좁은 이력 카드의 라벨은 기존 제품 요약 표처럼 40% 이내로 줄이고 큰 화면에서는 시안의 200px를 사용한다. 이력의 첫 선택은 기존 최신 회차이며 단일 이력에서는 기존처럼 회차 선택기를 생략한다. 그림의 예시 1st를 고정 기본값으로 삼지 않았다. 이력의 공용 첨부 목록을 DLOS 토큰과 공용 클립·화살표 아이콘으로 구성한 배너로 교체했다. 공용 승인 처리와 레일에서 여는 기존 파일 뷰어 내부에는 DLDS가 남는다.
- **확인할 UX**. 첨부 배너 목적지는 Frankie가 해당 회차의 파일 레일로 확인해 반영했다. 회색 치료 계획 만료 변형의 거절 문구와 DLOS 승인색 차이는 아래 기존 확인 사항에 있다. 환자 정보 레일·중복 PVS·새 피드백·앱 시안은 대기한다. [첨부 배너](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=891-51216)

**로컬 검증 완료 · 12월 4일 재개분**

실제 DEV 목록에서 기공소 주문 상세로 진입한 후, 동일 화면의 응답을 검증용으로 바꿔 아래 조건을 확인했다.

| 대상 | 확인한 동작 |
|---|---|
| 파일 레일 | 2회차 주문은 2회차로 열리고 원주문으로 바꾸면 선택했던 파일이 해제된다. 현재 회차가 비면 그대로 빈 상태가 보이고 과거 회차는 직접 열 수 있다. 일반 주문은 원주문 파일만 보인다. |
| 배송 달력 | 제작 중 편집 가능 주문에서 실제 아이콘은 18px·cool 700이며 누르면 출고 예정일 편집 창이 열린다. 다른 기공소의 조회 전용 주문에서는 편집 버튼이 사라진다. |
| 리메이크 이력 | 파일 레일과 독립적으로 회차를 바꾸면 담당자·사유·코멘트·첨부가 해당 회차로 바뀐다. 첨부 PDF의 미리보기와 닫기, 과거 회차의 승인 상세 이동, 검증용 CAD 다운로드 파일명, 원본이 없는 최신 회차의 등록 창을 확인했다. 과거 회차와 조회 전용에서는 등록 버튼이 숨겨진다. |

현재 회차에 파일이 없고 원주문에만 파일이 있는 조건을 Jest 회귀 테스트로 추가했다. 브라우저 런타임 예외는 0건이었다. 실제 주문의 배송일 저장, CAD 업로드, 권한별 실제 승인 왕복과 실물 출력은 별도 QA다. 이후 확정된 첨부 배너 이동은 파일 레일의 개폐·다른 도구·회차 전환을 포함한 컴포넌트 테스트로 검증했다.

## 12월 4일 오후 Figma 댓글 재점검

주문 상세 페이지(232:35360)의 원글과 파일 단위 답글을 부모 ID로 연결해 원글 26개·답글 19개를 확인했다. 기존 링크톡 질문(15:42 KST) 이후 추가분은 17:04~17:23의 원글 5개·답글 2개다. 이 시간은 댓글 작성 시각이다. 제품 코드 수정은 이번 점검에 포함하지 않았다.

| 위치 | 최신 내용과 처리 상태 |
|---|---|
| 파일 레일 | ‘지금 회차가 디폴트’ 핀은 리메이크 회차 칩에 붙어 있다. 리메이크 주문은 현재 회차, 일반 주문은 원주문을 기본으로 열도록 수정했다. 현재 회차가 빈 경우와 수동 전환까지 검증했다. [댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034637088) |
| 배송 달력 | 강조 요청에 따라 편집 가능한 달력 아이콘을 원본의 18px·DLOS cool 700(#505366)으로 맞췄다. 편집 가능 주문에서 편집 창이 열리고 조회 전용 주문에서 버튼이 숨겨지는 것을 검증했다. [댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034646902) |
| PVS 배송 두 건 | 운송장이 생성됐으나 실제 배송 전인 중복 사례다. ‘최신껄로 업데이트’ 다음에 같은 작성자가 ‘여기 그냥 다시 고민’이라고 남겼다. 최신 1건만 남기는 처리는 보류한다. [마지막 답글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034646481) |
| 추가 정보 레일 | ‘환자 정보로 넣으면 어떨지’는 추가 정보 메뉴 근처에 남긴 제안이다. 명칭·포함할 데이터·기존 치과 정보와 주문 가격 처리까지 확정한 답글은 없다. [댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034656037) |
| 모바일 | 기본 화면에 모바일 고려 요청이 추가됐다. 전용 앱 시안이나 구현 승인은 확인되지 않았다. 기공소앱 자체 구현 시 웹 기능을 챙기는 기존 방침을 유지한다. [댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034628961) |

앞서 저장한 페이지 레이어 목록과 현재 목록을 비교했다. 출고 완료·PVS 있음 예시의 배송 카드는 134→240px로 펼쳐져 있고 바로 아래 링크톡은 1,007→901px로 줄었다. 두 높이의 변화량이 106px로 같아 확정한 링크톡 높이 연동과 일치한다. 이는 예시 상태이며 전체 배송 카드를 기본 펼침으로 바꾸라는 지시는 확인되지 않았다. 승인 배너 구역 타이틀 프레임 폭 7px 변화도 있으나 배너의 상태·문구 의미를 정하는 변경은 확인되지 않았다. [배송 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-97870)

## 12월 4일 인계 · 로컬 점검 전 판단과 질문

이 인계 당시 웹 구현은 피드백을 제외하고 미커밋 상태였다. 아래를 읽고 [체크포인트](dentlink-lab-order-detail-dl-17717.md)의 검증 기록을 이어 쓴다. 하단의 구현 전 브리핑은 당시 조사 기록이다.

**근거 없이 옮긴 UI와 조치**

- **‘주문 N건’ → ‘주문하기’**. 이전 공용 왼쪽 패널에서는 ‘주문 정보’ 제목 옆 링크였다. 새 기공소 패널 하단에 같은 액션을 버튼으로 옮긴 것은 FE 판단이었다. 새 패널의 실제 그림, 케이스별 상태표, 작성 안내와 연결된 댓글 어디에도 해당 버튼 지시가 없어 제거했다. 주문 생성 기능 전체의 폐지 여부는 이 자료로 판단할 수 없다. 같은 패널의 케이스 화살표·펼침 테두리, 메모 왼쪽 선, 상태 아이콘, 날짜·주문번호 오른쪽 정렬도 원본에 맞췄다. [전체 화면](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=806-73717) · [패널 조합 원본](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-62317) · [DLOS 사용 댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033079890)
- **의사 카드**. 이전 설명을 따라 붙인 두 번째 의사명·연필과 접기 처리는 이미 제거했다. 편집은 상단 의사 행에서 한 번, 선호사항과 조건부 승인 코멘트는 바로 표시한다. [수정 안내](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-57464)
- **함께 점검한 버튼**. 파일 선택 시 ‘다운로드’와 ‘ZIP 다운로드’는 선택 시안에 둘 다 있다. 프린트·라벨·밀링 의뢰도 헤더에 근거가 있다. 밀링은 기존 기공소별 사용 권한을 적용한다. [선택한 파일](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=718-17572) · [헤더](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=792-54218)

**그림만으로 결정할 수 없어 FE가 택한 처리**

| 항목 | 현재 동작과 근거 |
|---|---|
| 치료 계획·승인색 | 일반 배너 두 변형은 모두 ‘거절’이다. 리메이크 배너는 빨강 변형명이 ‘거절’, 회색 변형명이 ‘만료’인데 본문은 둘 다 ‘거절’이다. 실제 거절은 빨강, 만료는 회색·만료 문구로 연결했다. 승인 배경은 DLOS `#EEFEF3`, Figma의 같은 토큰은 `#E8FFF2`다. [리메이크 승인 배너](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=864-50243) |
| 링크톡 | 나란히 놓으면 옆 정보 열의 남은 높이를 채우고 높이는 760~1,020px이다. 왼쪽 카드 또는 배송 정보가 펼쳐지거나 접힐 때마다 남은 높이를 다시 채운다. Frankie가 디자이너의 의도를 확인했으며 현행 CSS가 이 동작을 적용한다. 데스크톱 한 열의 가용 높이 적용은 위 반응형 기준에 따른다. [기준 댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034511688) · [후속 질문](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034530786) |
| 레일·직접 링크 | 글로벌 메뉴를 제외한 주문 상세 전체 폭 1,670px 경계와 URL 선택·열림 분리는 확정이다. 패널을 옆에 열 공간이 부족하면 본문 위에 겹친다. 좁은 화면에서 `?tab=EXTRA_FEE` 등으로 진입해도 선택만 복원하고 패널은 닫혀 있다. 배송 스캔에서 추가금으로 들어와도 같다. |
| 헤더 지난 단계 | 현재 주문 상태와 배송 여부로 앞 단계를 구성한다. 레일의 타임라인은 실제 사건을 조회한다. 상단에 보류·재진행 등 실제 경로까지 재현할지는 별도 확인이 필요하다. |
| 환자 케이스·빈 데이터 | 다른 주문 패널은 현재 케이스를 처음 펼친다. 타임라인 전용 빈 시안은 확인하지 못해 기존 빈 안내를 사용한다. 사진·부서가 없는 담당자/메모는 이름 첫 글자로 표시한다. |
| 배송·기존 액션 | 시안에 보이지 않는 시간대 안내는 보조기기용 설명으로 남겼다. 복수 운송장은 배송 일정을 펼쳐 각각 조회한다. 리메이크 신청·의치 다음 단계는 기존 상단 액션과 노출 조건을 유지했다. 리메이크 이력 자체에는 별도 시안이 있다. |
| 그림과 서비스 정책 | 메모 500자·첨부 1개 500MB, 소속 기공소 국가별 날짜 형식, 실제 가격·수량·권한을 적용한다. 추가금 필수값 입력 전 요청 비활성, 승인 대기 중 상태 변경 제한, 임시 주문 링크톡 숨김, 한국어 ‘전송’은 기존 동작·번역이다. 배송 단계 점과 문구색, 의사 3열은 실제 그림·수정 안내로 결정됐다. |
| 디자인 시스템 | DLOS Rail·RailLayout·SidePanel 신규. ActionMenu 제목, Popover 위치, Switch 중립색, Checkbox 표시, EmptyState 간격 확장. 빈 메모 SVG는 공용 아이콘에 추가했다. 기존 DLDS 잔존 위치는 아래 표에 있다. |

**다음 주에 모아서 확인할 일**

1. 디자이너·PM에게 회색 치료 계획 ‘거절’의 실제 상태가 만료인지, 별도의 거절 상황인지 확인한다.
2. 디자인 시스템 담당과 승인색 토큰의 기준, Frankie와 공용 링크톡·파일 뷰어·상태/승인 모달·리메이크/의치의 DLOS 전환 범위를 확인한다.
3. PM·디자이너와 좁은 화면에서 배송 스캔 등 지정 패널 링크를 바로 펼칠지, 헤더의 지난 단계가 표준 순서인지 실제 이력인지, 배송 시간대 안내를 눈으로 읽을 위치도 필요한지 확인한다. 현재 동작은 위 표와 같다.
4. 후속 구현용으로 Mimi와 피드백 카테고리·표시 항목, Leo와 현재/연관 주문의 선정·응답·권한·사진·빈 상태를 확인한다. 기공소 앱은 전용 시안과 출력·파일 조작 방식이 필요하다. 앱으로 옮길 웹 기능과 치과 WebView 사용 경로를 보존한다.
5. 디자이너·PM에게 리메이크 신청과 의치 다음 단계의 버튼 위치, 여러 운송장 중 하나를 선택하는 위치를 확인한다. 수정·취소는 상단 더보기 시안에 있고 임시 주문 삭제는 이전 웹도 같은 메뉴에 있다. [더보기](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=722-17248)

**상단 액션·운송장 추가 대조**

- 더보기의 수정·취소는 그림과 이전 웹의 메뉴가 일치한다. 삭제·리메이크 수정은 이전부터 같은 메뉴에 있으며 각각 임시 주문·수정 가능한 리메이크에서 제공한다. 이번에는 40px였던 더보기 버튼을 24px로 맞췄다. 그림은 기본 회색에서 호버 시 진한 회색으로 바뀌며 배경이 투명하다. 안내는 배경색만 바뀐다고 적혀 있어 그림을 따랐다. DLOS IconButton을 재사용했다. 기존 공용 세로 점은 너비 4px이고 원본은 3px여서 공용 아이콘에 Figma의 가는 점 변형 `SvgObjectDots3Small`을 추가했다.
- 출고·완료 후의 리메이크 신청 버튼과 의치 다음 단계 버튼은 이전 웹에서도 상단에 있었다. 의치는 다음 단계가 있고 해당 주문이 미생성인 경우 제공한다. Figma에서 확인한 주문번호 옆 ‘리메이크’는 상태 표시다. 이력 원본에는 차수별 승인·사유·파일·CAD가 있다. 이 대조 당시의 공용 이력 카드는 전체 접기가 있었으며, 위 후속 구현에서 기공소 웹 전용 카드로 교체했다. [상단 카드](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=864-46147) · [이력 카드 원본](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=891-51328)
- 배송 중·완료의 단건 추적은 요약에서 연다. 복수 운송장의 선택 UI는 원본에서 특정할 수 없고 동시 배송 댓글은 사례에 관한 답변이다. 현재는 펼친 일정의 PVS 행과 개별 운송장 버튼을 쓴다. 보류·취소 주문의 남은 운송장이 노출되던 문제를 재현한 뒤 기존 웹과 같이 모든 추적 진입점을 숨겼다. [배송 원본](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=760-20699) · [동시 배송 댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2030782896)

**Frankie의 로컬 최종 점검 순서**

1. 주문 목록에서 상세 진입. 본문 배경·카드 구분선, 두 열에서 배송·링크톡 오른쪽 끝 정렬, 한 열에서 본문 폭 채움, 유동 폭 주문 정보와 치식도 확인.
2. ‘주문 N건’ 열기 → 현재 케이스·주문 구분 → 다른 케이스 펼치기 → 다른 주문 이동. 패널 하단에 ‘주문하기’가 없고 헤더·대화 대상이 함께 바뀌는지 보기.
3. 메모 초안을 쓰고 창 줄였다 키우기. 왼쪽 전역 메뉴가 접히는 순간에도 헤더와 레일이 붙는지, 선택·초안이 남는지 보기. 파일·메모·추가금·타임라인·추가 정보의 빈 상태와 긴 목록 중 보유한 데이터로 점검.
4. 상단 의사 편집, 아래 제목만 있는 의사 카드, 완료 그룹 3열·미입력·조건부 코멘트 확인. 배송을 펼쳐 추적 링크, 일정 날짜, 링크톡 높이 변화 확인.
5. 상태별 승인·거절 상세와 사유, 보류·취소 배너, 추가금·담당자·CAD·출력 메뉴 확인. 권한별 실제 승인 왕복·파일 저장·실물 출력은 테스트 주문·계정·프린터를 쓰는 통합 QA로 남긴다.

## 디자이너 공유용 특이사항 · 2026-12-04

보이는 문구·아이콘·배치·색은 실제 그림을 우선한다. 동작·권한·표시 조건은 설명과 확인된 제품 정책을 따른다.

| 위치 | 차이와 조치 |
|---|---|
| 주문 의사 정보 | 이전 설명에는 카드 헤더에도 의사명과 연필이 있었다. 1440·1920px 그림과 카드 원본에는 제목만 있다. 중복 이름·연필을 제거하고, 상단 주문 카드의 ‘의사’ 행에 편집을 한 번만 둔다. 입력 완료는 3열, 미입력은 회색 ‘입력 안함’이다. [의사 카드](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-57468) · [상단 주문 카드](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104884) |
| 배송 | 안내의 회색 체크·초록 문구와 그림의 회색 점·보라/회색 문구가 달랐다. 그림대로 적용했다. 배송 중·완료의 요약 행에는 트럭과 상태를, 펼친 일정에는 날짜를 표시한다. 기존 시간대 안내는 보조기기용 일정 설명에 남긴다. 출고 전 요약 날짜, 소속 기공소 국가별 날짜 형식, 단건·복수 운송장 조회 권한과 동작은 유지한다. [배송 중](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=760-20699) · [배송 완료](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=760-21175) |
| 추가 정보·제품 | 치과명은 상단에 있고 추가 정보 시안의 치과 정보에는 업로드 플랫폼·주소·전화번호 세 행만 있다. 레일에 중복 표시했던 치과명을 제거했다. 제품 요약의 ‘주문 요청 사항’도 원본 표기로 맞췄다. [추가 정보](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=619-36755) |
| 디자인과 제품 규칙 | 메모 첨부는 이전 시안의 10MB와 달리 확정된 500MB다. 추가금 빈 양식 시안은 요청 버튼이 진하지만 필수 입력 전에는 기존 검증에 따라 비활성이다. 링크톡 시안의 Send는 한국어 서비스에서 ‘전송’으로 번역한다. 파일 수·가격·날짜는 실제 데이터와 권한에 따른다. [추가금](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=718-17810) |
| 확인 대기 | 치료 계획 빨강·회색 배너가 모두 ‘거절’로 그려져 회색의 서버 상태를 그림만으로 구분할 수 없다. 현재 실제 거절은 빨강, 실제 만료는 회색이다. [두 배너](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=698-24564) |

DLOS 신규·확장 내역, 시안의 DLOS 토큰 값 차이, 치과와 함께 쓰는 기존 DLDS 경로는 아래 표에 기록한다. 공용 경로 전환 범위는 별도 확인 사항이다.

## 2026-12-04 디자이너 전달용 DLOS 적용 내역

기공소 웹 DL-17717 구현 기준이다. 아래 표는 디자인 파일에서 연결한 원본과 실제 FE 적용 결과를 함께 확인할 때 사용한다. 앱·피드백은 각각 시안과 API가 확정될 때 같은 방식으로 추가한다.

| 화면·요소 | FE 적용 및 디자이너에게 전달할 점 |
|---|---|
| 오른쪽 레일 | DLOS에 메뉴를 그리는 `Rail`과 공간에 따라 패널을 옆에 두거나 겹쳐 여는 `RailLayout`을 추가했다. 75px 메뉴 영역, 54×58px 메뉴 항목의 기본·호버·선택과 수량, 32px 열기·닫기 버튼을 제공한다. 기공소 웹이 파일·메모 등의 실제 권한과 수량을 결정하고, 공용 레이아웃에 패널 폭과 자동 열림 기준을 전달한다. 주소의 tab은 선택을, 내부 상태는 가시성을 나타낸다. 쿼리 없음·FILE은 파일, 명시적 DETAIL은 추가 정보다. 현재 항목이나 화살표로 닫아도 주소와 작성 중 메모를 유지한다. 새로고침 시 선택은 URL, 열림은 주문 상세 전체 폭 1,670px 경계로 복원한다. [레일](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=619-27942) |
| 환자의 다른 주문 | DLOS에 `SidePanel`을 새로 추가했다. 주문 수를 누르면 500px 패널에 환자명·주문 수, 값이 있는 환자 메모, 케이스별 주문을 표시한다. 키보드 포커스·닫기는 공용 패널이 담당한다. [환자 주문 패널](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=806-73717) |
| 상단·제품·의사·배송 카드 | DLOS `Card`와 색 토큰을 재사용했다. 제목 아래 선을 일괄 적용하던 기본 카드와 달라, 주문 전용 조합에서 환자·상태 사이, 요청 사항 위, 의사 정보의 두 행 사이에 필요한 선을 배치했다. 의사 변경은 DLOS 아이콘 버튼·선택·모달을 사용한다. 배경은 #F9F9F9다. 배송 카드 폭의 최종 FE 기준은 위 반응형 정책에 기록했다. [기본 화면](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104884) |
| 담당자·책임자 | DLOS Avatar와 ActionMenu를 조합하고 메뉴 제목을 지원하도록 했다. 책임자는 기존 프로필을, 담당자는 후보 목록을 연다. 후보 선택 후 기존 확인창에서 책임자 변경·저장을 처리한다. 주문 응답에는 이름·ID만 있어 아바타는 이름 첫 글자를 쓰며 부서·사진은 추정하지 않는다. [담당자 상태](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=593-39941) |
| 제품 치식도 | 디자이너 댓글과 Frankie 지시에 따라 공용 `TeethLayer`와 기존 번호·선택·스플린트 표시를 재사용했다. `scale`로 치열을 확대하고 고정했다. 배경만 247~420px로 변하며 높이는 344px다. `TeethLayer`의 DLDS 전체 선택 버튼은 이 화면의 표시 모드에서 그리지 않는다. 제품 옵션은 공용 값 계산을 재사용하되 기공소 웹 전용 행과 DLOS 색 토큰으로 표시한다. 제품명과 치식 번호는 서로 다른 열이며 배지는 13px/20px다. [제품 요약](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-55197) |
| 파일·메모·추가금·타임라인 | 기공소 전용 화면은 DLOS Checkbox, ChipItem, Button, 입력·선택 필드, Modal, EmptyState와 토큰을 조합했다. 파일 행은 67px, 체크박스는 18px다. 빈 메모 및 안내는 시안 원문을 반영했다. 파일 선택과 원주문·리메이크 차수, 메모 포커스·작성, 추가금 입력·상태와 요청 목록, 타임라인 날짜·연결선이 주문 전용 조합이다. 기존 DLDS 파일 미리보기 뷰어가 열리는 경로가 있다. 기존 추가금 공용 컴포넌트의 웹 패널 분기는 DLOS로 그리며 기존 호출자의 분기는 따로 유지한다. [패널 상태](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=619-27942) |
| 링크톡 | 기공소 상세 헤더는 DLOS Switch, IconButton, Popover와 공용 아이콘을 사용한다. 레일 개폐로 열 너비만 변해도 번역 안내가 버튼에 붙도록 DLOS Popover를 보완했다. 두 열에서 링크톡은 배송과 같은 열을 사용한다. 높이는 배송 카드 아래부터 왼쪽 정보 열 하단까지 채우되 최대 1,020px이다. [높이 확인 댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034511688) 번역 스위치에는 DLOS Switch 중립 색상을 추가했다. 데스크톱 상세의 첨부는 원형 +, 전송은 DLOS 72×40px 버튼을 사용한다. 메시지·입력창·템플릿·메시지 수정에는 공용 링크톡 내부의 기존 DLDS 구현이 남는다. 모바일 오버레이에도 기존 DLDS Backdrop이 있다. [배치 설명](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=846-27586) |
| 주문 상태·CAD·출력 | 상단 상태·승인 배너와 출력 메뉴는 DLOS 토큰·버튼·ActionMenu를 사용한다. 기존 Lab CAD 원본 업로드·파일 카드와 QR 인쇄 설정은 DLOS다. 상태 변경·승인 상세 모달, 파일 레일의 기존 미리보기와 의치 워크플로 카드에는 공용 DLDS UI가 있다. 디자이너와 Frankie가 공용 화면 전환 범위를 확인할 대상이다. [상태 배너](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=698-24564) |

**배송 상태별 대조.** 펼친 배송 카드의 완료 상태에서 배송 예정일에 보라색 현재 단계가 남던 문제를 수정했다. 완료 시 일정은 모두 지난 단계이고 희망 배송일은 기준일로 남는다. 원본 세 상태는 지난 단계를 회색 점으로 그리지만 디자이너 설명은 회색 체크를 지정한다. 배송 중·완료의 요약 문구도 원본의 보라·회색과 설명의 초록이 다르다. Frankie가 지정한 그림 우선 원칙에 따라 지난 단계는 회색 점, 배송 중은 보라, 배송 완료는 회색으로 확정했다. [출고 전](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=760-18763) · [배송 중](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=760-20699) · [배송 완료](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=760-21175) · [설명](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-60459)

**의사 정보·좁은 화면.** 12월 4일 수정된 디자이너 설명에서 의사 선호사항 3열이 확정됐다. 완료한 선호사항은 처음부터 보이고, 필요한 경우의 디자인 승인 코멘트도 회색 상자에 바로 표시된다. 좁은 창에서 레일을 수동으로 열어 본문 두 열이 잘림 없이 들어갈 공간이 부족하면 패널만 본문 위에 겹친다. [주문 의사 설명](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-57442) · [1440px 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-106487)

피드백 관련 새 댓글의 긴 코멘트는 웹·앱 모두 두 줄 후 ‘더보기’로 펼치는 지시다. 구현은 피드백 정책과 새 API 확정 후 진행한다. 날짜 표시·계산은 Frankie가 정한 기존 서비스 규칙을 사용한다. 헤더와 레일 사이가 벌어지는 현상은 기공소 웹의 페이지 스크롤 기준과 헤더 높이를 맞춰 수정했다. 이후 추가·대체·유지되는 요소와 디자인 간 불일치는 이 표에 화면, 근거, 조치 및 미확정 사항을 함께 기록한다.

### 상태별 웹 화면 대조와 디자이너 확인 사항

- **승인·보류 배너**. 디자인·치료 계획·자동 업로드의 아이콘, 문구, 여백과 테두리를 원본에 맞췄다. 한 줄 배너 높이는 51px이고 보류·취소 사유는 줄 수에 따라 높아진다. 거절 배너를 누르면 해당 승인 상세에서 실제 사유를 읽는다. 승인 배경의 Figma `green/100`은 `#E8FFF2`, 현행 DLOS `green[100]`은 `#EEFEF3`다. 웹은 DLOS 값을 사용한다. [배너 원본](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=698-24564)
- **레일**. DLOS `EmptyState`에 작은 간격 옵션, `Checkbox`에 미선택 체크 표시 옵션을 추가했다. 파일·메모 패널에서 사용하고 빈 메모 그림은 Figma의 SVG를 공용 아이콘에 추가했다. 목록에는 DLOS Avatar·ActionMenu를 사용한다. 메모 작성자 응답에는 이름만 있어 목록 사진 자리에 이니셜을 표시한다. 추가금은 관리자 안내·요청 양식·승인/요청 내역을 구분하고 기존 취소 권한과 확인창을 유지한다. 타임라인 정렬은 패널 제목 오른쪽에 있다. 추가 정보는 업로드 플랫폼을 먼저 표시한다. 전용 빈 타임라인 시안은 찾지 못해 기존 빈 안내를 유지했다. [패널별 원본](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=619-27942)
- **의사 선호 사항**. 수정된 설명과 원본의 입력 완료 상태에 따라 Universal 6개와 Implant Restoration 7개 항목을 접기 없이 3열로 표시한다. 분류 안의 항목은 시안과 같은 기존 제품 순서를 사용한다. 주문 제품에 따른 기본 탭, 미입력 처리를 유지한다. [수정 댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2034510764) [의사 정보](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=795-57442)
- **남은 결정**. 치료 계획의 빨간색·회색 거절 변형이 각각 어떤 서버 상태인지 확인한다. 치료 계획은 현재 서버의 거절은 빨간색, 만료는 회색과 기존 만료 문구를 쓴다. [빨간 거절](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=852-41590) · [회색 거절](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=864-48069)

## 2026-12-04 검증 업데이트

브라우저 모의 주문으로 CAD·메모 파일 업로드와 저장, CAD 등록 실패 후 재시도, 디자인 승인과 거절 사유 재진입, 1440·1920px 배치, 주문서·QR·QR+스티커 인쇄 레이아웃을 확인했다. 새 메모는 첨부가 준비·업로드 중이면 등록을 막고, 취소는 진행 중인 업로드를 중단한다. 실제 서비스 간 통합과 실물 출력은 별도다. [마감 기록](dentlink-lab-order-detail-dl-17717.md)

## 2026-12-03 웹 구현 후 확인할 일

피드백을 제외한 웹 구현의 현재 커밋은 문서 상단에 있다. 액션 QA는 **선택한 주문과 실제 요청 대상, 변경 후 재조회**까지 확인한다. 주문을 바꾼 뒤 링크톡을 보내거나 의사를 바꿀 때 이전 주문 ID가 남지 않아야 한다. 메모·추가금·상태 변경은 테스트 응답으로 검증했다. 실제 파일 업로드·승인 왕복·실물 출력과 기존 공용 UI 내부의 DLDS 처리는 후속 확인 대상이다. 앱 디자인과 피드백 계약은 대기 중이다. [검증 결과와 작업 위치](dentlink-lab-order-detail-dl-17717.md)

## 작업 전 브리핑

기공소가 치과와 독립적으로 주문 상세를 운영하고, 기공소 사용자가 주문 내용·상태·링크톡·파일에 바로 접근하게 하는 작업이다. 인터뷰 8명 중 6명은 제품 정보를 보고 싶다고 했고 5명은 링크톡을 먼저 확인했다. 제작 전담자와 태블릿 사용성은 이번 인터뷰로 검증되지 않았다. 웹에서는 주문 목록·링크톡 양쪽에서 들어오는 동선을 유지한다. [PM 조사·기획 원문](https://app.notion.com/p/41ace072e82f809cbd49cb1460ad44a5) · [11월 3일 논의](https://app.notion.com/p/409ce072e82f8044bf1ec99ff8567924)

| 대상 | 신규·개편 UI | 기존 기능과 착수 조건 |
|---|---|---|
| 기공소 웹 · **중상** | 환자·주문 카드, 상단 주문 건수로 여는 ‘다른 주문’ 패널, 파일·추가금·메모·타임라인·추가 정보 레일. 제품·치식도·의사 정보, 디자인 승인 배너, 배송 일정·링크톡을 새 배치에 맞춘다. | **승인 후 피드백을 제외한 웹 상세부터 착수 가능.** 기공소 전용 레이아웃을 분리하고 기존 주문 조회·상태 변경·승인·파일·메모·출력 로직을 연결한다. 주문 상태와 직원 권한에 따라 가능한 동작을 보존한다. |
| 기공소앱 iOS·Android · **상** | 주문 상세를 앱 자체 화면으로 전환한다. 12월 7일 확인한 375×812 기본 시안이 있다. | **승인 후 화면 배치와 무관한 기능 이관부터 준비 가능.** 관련 웹 기능 전체를 목록화하고 앱의 주문 조회·링크톡·파일 처리·딥링크에 대응시킨다. 메모·추가금·타임라인은 웹의 API와 권한을 대조한다. 기본 배치는 앱 프레임을 참조하고, 하단 도구별 상세 동작은 개별 시안과 함께 확인한다. |
| 피드백 | 웹에서 현재 주문·연관 주문 피드백, 사진 뷰어와 배지를 구현했다. | 실제 데이터 및 화면 재진입 후 읽음 상태는 새 기공소 API와 표시 정책이 확정되면 연결한다. |

**구현 시 지킬 기준**

- DLOS 대응 요소를 먼저 재사용하고 없는 범용 요소는 DLOS에 추가한다. 주문 데이터·권한·행동은 주문 상세에서 조합한다. 레일과 사이드패널이 첫 대조 대상이다.
- 웹 레일 기본 펼침 기준은 콘텐츠 너비 1,670px이다. 날짜 계산·소속 기공소 국가별 표기 형식은 기존 로직을, 배치·강조는 시안을 따른다. 메모는 비공개·500자·첨부 1개 500MB 기준을 적용한다.
- 기공소 전용 WebView 코드 제거 전 치과앱·구버전 기공소앱의 사용처를 확인한다. 치과가 쓰는 공용 코드를 보존하고, 릴리스 전에는 iOS·Android에서 알림의 지정 탭, 다른 주문으로 이동한 뒤의 링크톡, 파일 저장·뒤로가기, 주문 조회 이벤트 1회 수집을 확인한다.

두 카드는 상위의 직속 하위이고 조회 당시 모두 **해야 할 일**, 본문·댓글·첨부가 비어 있었다. 상위 댓글에서 Frankie의 범위와 Leo의 피드백 담당을 확인했다. 기공소 홈·대시보드, 치과 웹·앱, 밀링센터 상세는 다른 작업이다. 전체 앱 자체 구현 방향은 배경이며 이번 구현 승인은 별도다. 관련 디자인 카드와 이전 VOC는 참고 자료다. 다른 주문을 확인해야 한다는 VOC를 근거로 모든 케이스를 상시 펼치지는 않는다. [상위 역할 분담](https://innovaid.atlassian.net/browse/DL-17321?focusedCommentId=45455) · [피드백 담당 답글](https://innovaid.atlassian.net/browse/DL-17321?focusedCommentId=45457) · [관련 디자인](https://innovaid.atlassian.net/browse/DL-17432) · [관련 디자인 완료 카드](https://innovaid.atlassian.net/browse/DL-17494) · [다른 주문 VOC와 PM 답변](https://innovaid.atlassian.net/browse/DL-17362?focusedCommentId=44977) · [이전 앱 지원 범위](https://app.notion.com/p/405ce072e82f81258a94efb5735b8086)

## 웹 화면별 구현 기준

| 영역 | 화면에서 해야 할 일과 지킬 조건 |
|---|---|
| 첫 화면 | 왼쪽은 평소의 글로벌 메뉴다. 기존 상세 전용 자동 접힘·왼쪽 케이스 목록을 제거한다. 가운데는 환자·주문 상태와 담당자 → 제품 요약·주문 요청 사항 → 주문 의사 정보 순이다. 옆 열은 배송 정보 아래 링크톡, 맨 오른쪽은 레일이다. 주문 상태가 달라져도 상태·담당자·출고일을 찾는 위치를 유지한다. [1920 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104884) · [1440 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-106487) · [Frankie 댓글](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033083224) |
| 환자의 다른 주문 | 상단 주문 건수를 누르면 배경 위에 DLOS 사이드패널을 연다. 케이스별 목록에서 현재 주문을 구분하고 다른 주문으로 이동한다. 환자 메모는 값이 있을 때만 보인다. 뒤로가기·닫기, 주문 전환 후 데이터와 링크톡 대상이 함께 바뀌는지 본다. [다른 주문 패널](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=806-73717) · [DLOS 지시](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033079890) |
| 출력·주문 헤더 | 프린트 메뉴의 주문 출력·주문 스티커 출력, 라벨 메뉴의 QR 라벨 출력·QR 라벨+스티커 출력을 구분한다. 기존 출력 양식과 권한을 유지한다. 주문 이력은 지난 단계와 현재까지만 표시한다. 공유 기공소는 현행 담당자 기능 대상에서 빠진다. ‘나한테 할당하기’·정렬 동작이 오래 걸린다는 댓글은 관찰 사항이다. [헤더와 메뉴](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=792-54218) · [담당 관련 의견](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2030794154) · [웹 상세 진입점](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/lab/src/pages/orders/%5Border_id%5D/index.tsx) |
| 제품·의사 | 제품별 치식·재료·옵션·주문 요청 사항을 확인한다. 치식도는 기존 scale 기능을 쓰고 반응형 배경 너비를 247~420px로 맞춘다. 치식 표기 체계를 유지한다. 의사 변경 진입점을 보존한다. 디자인 승인 ‘항상 요청’은 문구만, ‘필요할 때 요청’은 코멘트가 있으면 바로 표시한다. 완료한 선호사항 탭과 3열 목록은 즉시 표시하고, 완료 그룹이 없으면 입력 안 함을 표시한다. [치식 최소](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-91134) · [치식 최대](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-92767) · [치식 확대](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033078373) · [의사 정보](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-94282) · [기존 치식도](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/shared/ui/src/OrderUI/TeethLayer/TeethLayer.tsx) |
| 링크톡 | 배송 옆에서 대화, 번역, 입력, 첨부, 시스템 메시지의 기존 연결을 유지한다. 현행 첨부 안내는 최대 10개·파일당 128MB다. 메모의 한도와 다르다. 일부 시안은 임시 주문서에도 대화를 채웠지만 현행 웹·앱은 DRAFT에서 링크톡을 숨긴다. 타 기공소 주문의 입력 제한도 유지한다. [기본 화면](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104884) · [웹 상세 진입점](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/lab/src/pages/orders/%5Border_id%5D/index.tsx) · [앱 상세 진입점](https://github.com/Innvoaid/dentlink-lab-app/blob/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/features/orderList/screens/OrderDetailScreen.tsx) |
| 상태·디자인·CAD | 디자인 요청 배너와 주문 상태는 별개다. 승인 대기·디자인 업로드 직후는 상태 변경 비활성, 승인·자동 진행 후 활성이다. 일부 버튼의 어두운 색보다 시안의 상태 설명과 기존 전환 조건을 우선한다. 업로드 후 자동 진행까지의 시간은 서버 계약을 따른다. 거절 후 검토 중으로 돌아가도 디자인·거절 사유에 재진입할 수 있어야 한다. 보류·취소 사유를 기공소에 표시한다. CAD 원본은 업로드 전 버튼 → 업로드 후 기본 접힘 → 펼치면 파일명·치식·다운로드다. 12월 10일 대조한 시안은 파일 개수를 표시하지 않는다. 리메이크 이력·승인 배너·CAD 시안은 위 추가 대조에 반영했다. 리메이크 신청 버튼의 위치는 확인할 사항이다. [상태별 설명](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=713-15290) · [승인 대기 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-110334) · [보류 사유](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2030788799) |
| 배송 | 일정 미등록·출고 전·지연·출고 완료·배송 완료와 PVS 유무가 있다. 요약은 기본 접힘이다. PVS 픽업일 → 출고 예정일 → 배송 예정일 순, 희망 배송일은 v2의 테두리 점으로 표시하는 기준일이다. 당일은 ‘오늘 출고’, 미출고 지연은 경과 일수, 연말에도 실제 날짜 차이를 표시한다. 배송 중·완료는 운송장 추적에 연결한다. 출고 예정일 편집·날짜 정렬·기공소 배지 댓글을 함께 본다. 동시 배송 사례가 없어 보인다는 답변을 단건 보장으로 사용하지 않는다. 날짜 계산·판정·표기 형식은 기존 로직을 따르며, 표기 형식은 소속 기공소 국가를 기준으로 한다. 날짜의 위치·정렬·강조는 시안을 따른다. 시안의 YYYY/MM/DD를 고정 형식으로 적용하지 않는다. [36가지 배송 조합](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=760-21651) · [일정 미등록](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-97853) · [편집·날짜](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2030778680) · [배지 답변](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2030776098) · [현행 날짜 처리](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/shared/ui/src/OrderDetailUI/parts/BoxComponent/OrderDetailBoxDeliverySchedule.tsx) |

### 오른쪽 레일

**콘텐츠 영역** 1,670px 이상은 펼침, 미만은 접힘이 기본이다. 좁은 상태에서도 다섯 메뉴를 유지하고 클릭한 패널을 연다. 글로벌 메뉴 폭까지 포함한 브라우저 너비로 판정하면 경계가 달라진다. 시안에는 접힘 포함 패널 6상태와 메뉴 5종×3상태가 있다. 숫자는 실제 응답으로 표시한다. 샘플에는 레일과 패널 내부 개수가 다른 예가 있다. 탭별 최소·최대 화면을 모아 달라는 댓글은 디자인 요청으로 남아 있다. [레일 전체](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=619-27942) · [레일 제안](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033081022) · [탭별 상태 요청](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033063373)

| 패널 | 상태와 동작 |
|---|---|
| 파일 | 빈 목록·목록·선택 상태, 전체·개별 선택, 지원 형식별 미리보기와 다운로드를 유지한다. 파일, CAD 원본, 메모 첨부, 링크톡 첨부는 각각의 정책을 따른다. [파일 패널](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104884) |
| 추가금 | 내역 없음, 등록·승인 요청, 만료·승인·거절 및 관리자 거절 사유, 출고 후 허용 동작을 구분한다. 표기된 안내처럼 치과 사전 안내와 관리자 승인을 구분한다. 지정 링크의 `tab=EXTRA_FEE`는 추가금을 선택한다. 현재 웹에서 패널의 처음 열림은 본문 폭으로 정한다. [추가금 패널](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=619-31448) |
| 메모 | 기공소 내부 비공개, 최대 500자, 첨부 한 개. 입력 전·포커스·작성·등록, 첨부 미리보기, 취소·수정·삭제·페이지 이동을 보존한다. **첨부 상한은 현행 500MB**다. Figma 10MB 표기는 이전 값이다. 완료된 Jira, 백엔드 스테이징 반영 답글, Lab에서 실제 전달하는 업로드 한도가 일치한다. [메모 시안](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=618-6499) · [500MB 변경·반영](https://innovaid.atlassian.net/browse/DL-17569?focusedCommentId=45396) · [관련 BE](https://innovaid.atlassian.net/browse/DL-17640) · [Lab 업로드 제한](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/lab/src/lib/useFileUpload/useFileUpload.tsx#L91) |
| 타임라인 | 최신순 이력과 사건별 아이콘을 표시한다. 주문 변경 후 이전 주문의 이력이 남지 않게 한다. [타임라인](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=619-34084) |
| 추가 정보 | 치과 정보, 업로드 플랫폼, 주소·전화번호, 주문 가격을 표시한다. 직원 가격 조회 권한과 주문 상태에 따른 기존 노출 조건을 보존한다. [추가 정보](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=619-36755) · [공용 상세의 가격 조건](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/shared/ui/src/OrderDetailUI/OrderDetailLayout/OrderDetailLayout.tsx#L247) |

### 피드백 시안 조사와 새 API

**12월 11일 기준.** 화면과 클릭 이벤트는 구현했으며 서버 저장은 연결 전이다. [기획 답글](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=1036-33922#2041842493)에 따라 해당 카드를 열고 닫으면 N이 즉시 사라져야 한다. 열린 채 새로고침하거나 재진입해도 이전에 본 N이 남지 않아야 한다. 현재는 접을 때 화면에서만 해제한다.

- [읽음 저장](https://innovaid.atlassian.net/browse/DL-17795)은 [DEV Swagger](https://dev-api.dentlink.io/v3/api-docs)의 `POST /lab/orders/{orderId}/read`를 사용한다. `OrderSectionViewReadDto.sectionType`은 필수이며 현재 주문은 `ORIGINAL_FEEDBACK`, 연관 주문은 `RELATED_FEEDBACK`이다. 구성원별 읽음 시각을 저장한다. 두 카드 독립 처리, 자동 펼침과 직접 클릭, 다시 들어왔을 때의 배지와 신규 수정분을 검증한다.
- [조회](https://innovaid.atlassian.net/browse/DL-17757)와 [연관 주문 스냅샷](https://innovaid.atlassian.net/browse/DL-17816)은 진행 중이다. DEV 공개 명세에서 기공소 조회 계약은 확인되지 않았다.

- **이 주문**은 완료 화면에서 주문 헤더와 제품 요약 사이에 놓인다. Good·Bad 건수, 키워드·설명, 본문·작성 시점, 사진 썸네일과 초과 개수를 구분한다. 내용이 적거나 사진만 있는 조합도 있다. 데스크톱 사진 뷰어에는 확대·이동·다운로드가 있다. 뷰어의 레이어 이름만으로 휴대폰 화면 규격을 확정하지 않는다. [완료 화면](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-100934) · [사진 뷰어](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104573) · [키워드 제목·배치 논의](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2030772309)
- **연관 주문 피드백**은 같은 의사가 이전 주문에 남긴 피드백이다. 최신 디자인 댓글에서 이 제목으로 정리했다. 검토 중에는 기본 펼침, 제작 중·완료에는 기본 접힘이다. 완료인데 과거 피드백이 없으면 현재 주문 영역만 보인다. 현재 피드백 없음과 과거 피드백 있음 조합도 시안에 있다. 주문번호·제품·안내 문구가 논의됐고 카테고리 포함 여부는 Mimi 결정에 맡겼다. [검토 중 예시](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=662-5141) · [최종 제목](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033005275) · [카테고리 결정](https://www.figma.com/file/ym8uOJWIJevDHW3D2FhNNt#2033003013)
- **Leo와 계약 확인 후 연결**한다. 현재·연관 조회 단위, 동일 의사 필터와 조회 기간·정렬·페이지 단위, 집계와 항목의 관계, 사진·키워드·시간·주문/제품 식별값, 빈 목록·권한 거절·오류 응답을 확인한다. 기존 치과·관리자 조회 API를 기공소 계약으로 사용하지 않는다. [Leo 담당](https://innovaid.atlassian.net/browse/DL-17321?focusedCommentId=45457) · [DEV API 명세](https://dev-api.dentlink.io/v3/api-docs)

## DLOS 검토 결과

공식 DLOS·DLDS 라이브러리의 발행 컴포넌트 키를 시안의 원본 키와 대조했다. 조사한 주문 상세 페이지에서 **DLDS 원본 최소 23종**이 일치했다. 구성 요소와 아이콘의 서로 다른 원본 수이며 반복 배치의 수와는 다르다. DLOS 원본 Button 등도 함께 쓰였다. **Frankie 결정에 따라 기공소 주문 상세는 DLOS를 사용한다. 시안의 DLDS 요소는 대응하는 DLOS 요소로 교체하고, 대응 요소가 없으면 DLOS에 새로 추가한다.** [DLOS 원본](https://www.figma.com/design/apteYeX90bCNnU95XwflLv/) · [DLDS 원본](https://www.figma.com/design/syQbfe4vTWUz87SYqa5Kvx/)

| DLDS 원본이 연결된 예 | 확인 위치 |
|---|---|
| `M.ButtonTuch`, `button-box` | 기본 헤더 내부와 링크톡 전송 영역. 화면에 보이는 구성 안에서 원본 키가 일치했다. [헤더](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104889) · [링크톡 포함 화면](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104884) |
| `Stepper`, `Avatar`, 소문자 `checkbox` | 피드백 사진 뷰어 아래, 메모 패널, 파일 선택 구성. 조사한 파일 체크박스 예는 숨겨진 레이어 안에 있고 DLOS `Checkbox` 원본도 함께 있다. [뷰어](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104573) · [메모 Avatar](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=619-35565) · [파일 checkbox](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104955) |
| 아이콘·치식 표기 자산 18종 | 화살표·달력·검색·상태·파일·다운로드·번역·FDI 표기 등. 라이브러리에서 일치한 원본 기준이다. 아이콘·치식 자산에도 같은 DLOS 대응·추가 기준을 적용한다. [기본 화면](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=808-104884) |

웹 DLOS 공개 내보내기에서 Modal, Overlay, Tabs, Tooltip 등을 확인했다. 이 기준 커밋에서 주문 레일·SidePanel 이름의 공개 컴포넌트는 확인되지 않았다. 공용으로 추가할 UI와 주문 전용 조합의 경계를 지킨다. 앱은 기존 RN 디자인 컴포넌트가 있고 웹 DLOS는 React DOM 의존성이 있다. iOS·Android에서는 DLOS 모습·상태에 맞는 RN 구성으로 검토한다. [DLOS exports](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/shared/dlos/src/index.ts) · [웹 패키지 의존성](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/shared/dlos/package.json) · [앱 디자인 컴포넌트](https://github.com/Innvoaid/dentlink-lab-app/tree/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/components/design-system)

## 현재 코드와 구현 후 검증할 경로

앱에는 주문 목록·상세 조회, 링크톡 메시지·번역, 디자인 승인 이력 조회, 직원 파일 업로드·취소 API가 이미 있다. 확인한 앱 서비스·쿼리에서 상세 메모·추가금·타임라인 전용 호출은 식별되지 않았다. 이 영역은 웹에서 쓰는 요청·응답과 권한 조건을 따라 앱 연결을 준비할 수 있다. 피드백만 신규 백엔드 계약 대상으로 잡는다. [앱 주문 서비스](https://github.com/Innvoaid/dentlink-lab-app/blob/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/services/lab.service.ts) · [링크톡](https://github.com/Innvoaid/dentlink-lab-app/blob/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/services/linktalk.service.ts) · [승인 이력](https://github.com/Innvoaid/dentlink-lab-app/blob/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/services/confirm.service.ts) · [파일](https://github.com/Innvoaid/dentlink-lab-app/blob/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/services/file.service.ts)

| 경로 | 지켜야 할 기존 동작 |
|---|---|
| 웹 상세 분리 | Lab과 Clinic이 같은 `OrderDetailLayout`을 호출한다. Lab 진입점에서 전용 화면으로 연결하고 공통 코드를 바꿀 때 치과 호출부를 확인한다. Lab 주문 조회·수정, 승인·CAD·배송, 메모·파일·타임라인의 기존 호출을 재사용한다. Lab 정적 문구는 en·ko locale을 함께 관리한다. [웹 상세 진입점](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/lab/src/pages/orders/%5Border_id%5D/index.tsx) · [치과 상세](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/clinic/src/pages/orders/%5Border_id%5D/index.tsx) · [Lab 상세 훅](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/lab/src/lib/Order/useOrderDetail.ts) · [Lab i18n](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/lab/i18n/catalog/README.md) |
| 앱 진입과 복귀 | 현재 앱은 주문을 조회한 뒤 WebView로 열고 링크톡은 별도 앱 화면으로 연다. 목록·환자·QR·알림·배송 딥링크의 주문 ID, 지정 탭, 소속 전환 후 랜딩, 다른 주문 선택 후 채팅 대상을 유지한다. 통화별 정산 정책 화면 및 Denture·ISV 편집 제한도 보존한다. 자체 화면 전환 후 불필요해진 기공소 주문 상세 전용 WebView·브리지 코드는 제거한다. 삭제 전 사용처를 확인하고 구버전 기공소앱이 쓰는 웹 경로·브리지는 필요한 동안 유지한다. 치과앱은 계속 WebView를 사용하므로 치과가 의존하는 공용 코드와 브리지를 보존한다. [앱 상세 진입점](https://github.com/Innvoaid/dentlink-lab-app/blob/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/features/orderList/screens/OrderDetailScreen.tsx) · [딥링크 설정](https://github.com/Innvoaid/dentlink-lab-app/blob/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/libs/useNavigationConfig.ts) · [앱 주문 API](https://github.com/Innvoaid/dentlink-lab-app/blob/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/services/lab.service.ts#L94) |
| 권한·빈 상태 | 본인 기공소, 타 기공소, 가격 제한 직원, 공유 기공소를 나눠 본다. 403/1018이면 이전 조회 데이터가 있어도 주문·링크톡을 노출하지 않는다. 웹 404, 앱 일반 조회 실패의 안내·복귀는 별도다. 실제로 내역 없음, 로딩, 오류, 권한 거절을 같은 화면으로 처리하지 않는다. [웹 상세 진입점](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/lab/src/pages/orders/%5Border_id%5D/index.tsx) · [앱 상세 진입점](https://github.com/Innvoaid/dentlink-lab-app/blob/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/features/orderList/screens/OrderDetailScreen.tsx) |
| 앱 조작·파일 | 기공소 웹 주문 상세의 레일 다섯 기능, 다른 주문 보기, 상태 변경 등은 앱에서도 빠짐없이 대조한다. 화면 배치·조작 방식은 앱 디자인이 나온 뒤 반영하고, 피드백은 정책 확정 후 대조한다. 모바일에서 hover에만 의존하지 않는다. iOS·Android 각각에서 안전 영역·키보드·뒤로가기, 시트와 이미지 뷰어 닫기, 파일 선택·미리보기·저장 권한, 원래 목록으로의 복귀를 본다. 주문·QR 출력도 웹 기능 대조 목록에 포함한다. 앱에서 제공하는 방식은 아직 정해지지 않았다. [파일 다운로드](https://github.com/Innvoaid/dentlink-lab-app/blob/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/hooks/useFileDownload.ts) · [파일 업로드](https://github.com/Innvoaid/dentlink-lab-app/blob/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/libs/useFileUpload.ts) |
| 분석 이벤트 | 현재 웹은 실제 주문 ID를 받은 뒤 `orderdetail_view`를 한 번 기록한다. 앱 내비게이터는 WebView와 중복되지 않게 상세를 명시적으로 제외한다. 자체 구현 후 조회 성공 주문별로 한 번 기록하고 주문 ID·상태·카테고리·리메이크 횟수·디자인 여부·상세 상태·요청 유형을 보존한다. 실패·재렌더·다른 주문 전환에서 누락·중복을 확인한다. [웹 이벤트](https://github.com/Innvoaid/dentlink-client/blob/63be5b99e88a2bf51127d7b488b72a9184e79452/lab/src/pages/orders/%5Border_id%5D/index.tsx#L358) · [앱 제외 조건](https://github.com/Innvoaid/dentlink-lab-app/blob/b1ece9e99491fefff6746259fe1d51a42472e7a3/src/navigations/RootNavigator.tsx#L184) |

**검증할 조합.** 웹은 1440·1920 예시와 콘텐츠 폭 1669/1670 경계, 레일을 열고 닫은 뒤 치식도·채팅 폭, 환자 주문 전환을 본다. 상태는 임시·검토·승인 대기/거절·제작·보류/취소·출고 전/지연·배송·완료, 데이터는 PVS 유무·희망일만 있음·피드백 현재/과거 유무·첨부 유무를 대상으로 한다. 앱은 기본 진입과 특정 패널 딥링크, 권한 거절, 원래 주문 목록 복귀를 iOS·Android에서 확인한다. 이는 구현 뒤 수행할 검증 항목이다.

## 조사 증거와 남은 결정

- **디자인.** 공유 파일에서 주문 상세 페이지의 최상위 19개 항목, 캔버스 문구와 해당 페이지 댓글 원글 17건·답글 16건을 확인했다. 실제 화면은 서로 다른 대표 노드 17개를 렌더링해 대조했다. 페이지 목록·프레임 탐색에서 휴대폰 전용 전체 주문 상세는 식별되지 않았다. 작은 패널·이미지 뷰어의 존재는 확인했다. [디자이너 작업 원본](https://www.figma.com/design/ym8uOJWIJevDHW3D2FhNNt/?node-id=232-35360)
- **현행 제품.** 웹 전용 워크트리 `feat/DL-17717`·`63be5b99e`에서 로컬 DEV를 실행했다. 채팅 브라우저는 로그인 화면까지, 별도 전용 테스트 계정의 브라우저에서는 실제 주문 목록에서 상세 한 건을 열어 DEV 주문 상세 API 성공과 링크톡·파일·메모·추가금·환자·담당자·배송·제품·출력 문구를 확인했다. 주문 변경, 출력 실행, 전체 상태별 실사용 검증은 조사 범위에 포함하지 않았다. 앱은 기존 저장소 `origin/main b1ece9e99`의 코드 기준으로 확인했다. [워크트리와 세션 기록](dentlink-lab-order-detail-dl-17717.md)
- **남은 자료.** 기공소앱 기본 프레임에 연관 웹 기능을 대응시키고, 상태별 시안과 구현 승인을 확인한다. 피드백은 정책과 새 API 계약이 정해지면 가이드에 반영한다. 제품 구현은 Frankie의 별도 승인 후 시작한다.
