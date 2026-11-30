# 치과 웹 병원 전환 조사 · DL-17683

## 2026-11-30 사용자 확인 · 조사 종료

- 사용자가 확인한 상황은 같은 브라우저 프로필에서 창 1에 A 병원을 열어 두고 창 2에서 B 병원으로 전환하는 경우다. 같은 서비스 주소의 창들은 로그인 정보와 활성 소속 ID(`activeEmployeeId`)를 localStorage에서 공유하고, 일반 요청은 이 소속을 사용한다. 두 창에 병원을 독립적으로 고정하는 동작은 현재 구조에서 지원하지 않는다.
- 이 제약만으로 창 2 자체의 전환 실패나 JWT 내부의 병원 고정 여부까지 확정되지는 않는다. 앞선 재조회 순서 관찰은 별도 기술적 사실이다. 사용자 요청으로 추가 조사 종료. 창별 병원 지원은 별도 제품 결정 사항이다.

## 초기 조사 결과

- 제보 첨부의 활성화 요청(`PATCH /office/employee/activates`) 8건 모두 HTTP 200. 마지막 시도(11:46:23 KST)에서는 현재 소속 조회가 .878초, 병원 정보 조회가 .883초, 활성화가 .890초에 완료됐고 이후 현재 소속 조회도 200이었다. 첨부 구간에 HTTP 401·403 또는 토큰 갱신 요청은 없다. 스크린샷은 전환창이 닫힌 Office 관리 대시보드 한 장이어서 선택 대상은 알 수 없다.
- 배포 코드에서 병원 행 클릭 시 소속 ID를 로컬에 쓰고, 전환 API에는 ID를 직접 넘기지 않아 요청 헤더는 저장된 ID에서 결정된다. 전환 응답을 기다리기 전에 팝업을 닫고 직전 화면의 소속·병원·크레딧을 재조회한다. 성공 시 응답 소속을 비교하지 않고 다시 조회한다. 병원 이름은 현재 소속 조회 결과에서 표시한다. 이 경로에는 문서 새로고침 호출이 없고 QA 위젯의 메모리 로그는 여러 시도에 걸쳐 이어졌다. [선택 처리](https://github.com/Innvoaid/dentlink-client/blob/8e6b3df3504723460aa71af38abcccfa98b7d8ab/clinic/src/components/Office/OfficeSelectListModal.tsx#L29-L48) · [재조회](https://github.com/Innvoaid/dentlink-client/blob/8e6b3df3504723460aa71af38abcccfa98b7d8ab/clinic/src/pages/office/managed/index.tsx#L79-L83)
- 두 정상 소속 A·B의 모의 응답으로 배포본 선택 컴포넌트·조회 훅·Jotai 저장·Axios 요청 경로를 격리 실행했다. A→B 클릭 시 PATCH 헤더는 B였고, 응답 전에 실행된 조회가 A용 캐시에 B 데이터를 넣는 것을 확인했다. 정상 응답 후와 같은 저장소에서 상태·캐시를 새로 만든 뒤에는 B가 표시됐다. 실제 제보 계정에서 A가 계속 보이는 원인, 다른 화면·환경의 영향은 미확정이다.

## 2026-11-30 접수 및 조사 기준

- [상위 DL-17683](https://innovaid.atlassian.net/browse/DL-17683) 담당 Frankie, [하위 DL-17684](https://innovaid.atlassian.net/browse/DL-17684) 담당 Tom. 11:47 KST 스테이징 Chrome의 `/office/managed`에서 다른 병원 선택 후 기존 병원이 보인다는 제보. 범위는 조사까지다.
- 사무실 Mac의 전담 세션 `01a22a86-3720-7cf0-8c40-08dc30afd893`. 작업공간 `/Users/parkjongsun/Repository/dentlink-client-dl-17683/dentlink-client`의 실제 폴더·Git 등록·저장된 채팅 cwd 일치 확인. 원본의 허용된 로컬 env 6개를 값 노출 없이 상속·동일성 확인했다.
- fetch한 `origin/stage`는 `ed26d6059`. 제보 전 마지막 치과 웹 배포 `8e6b3df35`에서 detached 상태로 조사한다. 서울·오하이오 배포 및 verify-deployment가 모두 성공했다. [배포 실행](https://github.com/Innvoaid/dentlink-client/actions/runs/45978283689)
