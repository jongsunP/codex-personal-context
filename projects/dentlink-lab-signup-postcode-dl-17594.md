# DL-17594 기공소 회원가입 국내 주소 검색

## 2026-12-07 병합 및 채팅 보관

[웹 PR #5004](https://github.com/Innvoaid/dentlink-client/pull/5004)와 [후속 #5008](https://github.com/Innvoaid/dentlink-client/pull/5008)이 `release/v1.96.0`에 병합됐다. Jira는 `READY FOR QA`다. 새 수정 요청이 오면 해당 PR과 이 기록에서 재개한다.

## 2026-12-03 릴리즈 후속 작업

- [PR #5004](https://github.com/Innvoaid/dentlink-client/pull/5004)는 `release/v1.96.0`에 병합됐다. 같은 작업본에서 사용자 요청으로 릴리즈 커밋 `e6c1de077` 기준 `feat/DL-17594-certification-postcode` 브랜치를 만들었다.
- 웹과 Office·Lab 앱의 기본 브랜치 및 최신 릴리즈 코드에서 구 CDN과 우편번호 이미지 경로를 직접 참조하는 곳은 없었다. 웹에서는 가입 화면과 현재 열 수 없는 기공소 정보 수정 모달이 같은 라이브러리를 쓰며, 기존 버전의 기본 로더가 이전 주소를 가리켰다.
- 후속 브랜치의 `lab/package.json`, `pnpm-lock.yaml`에서 `react-daum-postcode`를 3.1.3에서 4.0.0으로 갱신했다. 설치한 라이브러리의 두 실행 번들에서 구 CDN 참조 0건, 두 호출부의 새 URL, Lab 타입 검사 통과를 확인했다.
- 인앱 브라우저의 실제 로컬 가입 화면에서 4.0.0 로더가 `t1.kakaocdn.net` 스크립트를 불러왔다. 서울시청 도로명 주소 선택 후 영문 표시 `04524, Sejong-daero, Seoul`과 우편번호 `04524`를 확인하고 제출 전에 마쳤다. 정보 수정 모달은 호출 설정과 기본 로더로 검증했다. 후속 커밋 `2e67399ef`를 푸시하고 `release/v1.96.0` 대상 일반 [PR #5008](https://github.com/Innvoaid/dentlink-client/pull/5008)을 열었다.
- E2E 가드는 `NO_IMPACT`로 통과했다. 치과·기공소·관리자 타입 검사, 푸시 전 린트와 커버리지 검사를 통과했으며 기존 린트 경고가 있다. [CodeRabbit 자동 리뷰](https://github.com/Innvoaid/dentlink-client/pull/5008#issuecomment-7368932651)는 최신 커밋에서 수정 요청과 미해결 스레드 0건으로 완료됐다. 패키지 선언을 검토했고 잠금 파일은 봇 필터에서 제외됐다.
- 본인 담당 하위 카드 DL-17594는 `Ready for Deploy`이며 [댓글 45472](https://innovaid.atlassian.net/browse/DL-17594?focusedCommentId=45472)에 검증 결과와 후속 PR을 기록했다. 병합 대기 중이다.

## 2026-12-03 Draft PR

- 본인 담당 하위 작업 DL-17594를 개발 완료 상태인 `Ready for Deploy`로 전환했다. [진행 댓글 45462](https://innovaid.atlassian.net/browse/DL-17594?focusedCommentId=45462)에 검증 결과, Draft PR과 남은 병합·배포 단계를 멘션 없이 기록했다. 상위 DL-17589는 수정하지 않았다.
- 기공소 웹 [PR #5004](https://github.com/Innvoaid/dentlink-client/pull/5004)를 `feat/DL-17594` → `master`로 열었다. HEAD `a4a45228d`, 가입 페이지 한 파일, GitHub Draft 상태·`[WIP] ` 접두사·`DRAFT` 라벨을 확인했다. 기존 치과 E2E에 영향이 없어 가드를 통과했다.
- [CodeRabbit 전체 리뷰](https://github.com/Innvoaid/dentlink-client/pull/5004#issuecomment-7366371649)가 최신 커밋 `a4a45228d`의 가입 페이지를 검토했고 수정 요청과 미해결 스레드는 0건이었다. `master`에 있던 공통 설정 `reviews.guidelines`를 봇이 인식하지 못한다는 경고가 있었다. 웹 PR은 Draft이며 병합·배포 대기 중이다.

## 2026-12-03 구현·검증

- 기공소 웹 일반 회원가입에서 우편번호 스크립트를 `t1.kakaocdn.net`에서 불러오도록 변경했다. `feat/DL-17594`에 [a4a45228d](https://github.com/Innvoaid/dentlink-client/commit/a4a45228d524fca04d3c3821c75073ef68050741)를 푸시하고 원격 SHA를 확인했다. PR·배포는 대기 중이다.
- 실제 카카오 검색에서 ‘서울 중구 세종대로 110 (서울특별시청)’을 선택했다. 이 채팅의 인앱 브라우저에서 로컬 `/auth/signup`을 직접 열어 화면의 영문 `04524, Sejong-daero, Seoul`과 우편번호 `04524`를 확인했다. 같은 작업본의 폼 값으로 `localCity=중구`, `localAddress1=세종대로 110`도 확인했다. 영문 필드는 기존 도로명 표시 방식에 따라 건물번호를 포함하지 않는다. 가입 제출 전까지 검증했다.
- 사용자가 화면을 확인한 뒤 같은 가입 페이지에서 `세종대로 209`를 추가 검색했다. 정부서울청사를 선택하자 영문 주소란에 `03171, Sejong-daero, Seoul`, 우편번호란에 `03171`이 표시됐다. 계정 생성을 누르지 않고 마쳤다. 로컬·원격 커밋 일치와 PR 미생성을 확인하고 사용자 지시로 대기한다.
- Clinic·Lab·Admin 타입 검사와 푸시 훅을 통과했다. 새 작업본에 필요한 Next 타입 선언은 생성했고, 커버리지 비교에는 기본 작업본의 기존 기준 파일을 사용했다.

## 최초 조사

2026-12-03 사무실 Mac에서 전용 작업본을 준비하고 사용처를 조사했다. [Jira 댓글](https://innovaid.atlassian.net/browse/DL-17594?focusedCommentId=45458)

- 기공소 웹에서 초대 없이 가입할 때 공통 `SignupForm`의 주소 돋보기가 `lab/src/pages/auth/signup.tsx`의 모달을 연다. `react-daum-postcode@3.1.3`의 기본값이 `t1.daumcdn.net`을 가리키고 라이브러리가 script를 삽입한다. 같은 패키지를 쓰는 `Certification.tsx`의 기공소 정보 수정 모달에는 여는 동작이 연결되어 있지 않다.
- 치과 웹은 별도 가입 단계와 병원 검색을 사용한다. Office 앱 `origin/main 1a5e6b46`과 Lab 앱 `origin/main b1ece9e9`의 로그인·라우팅 소스에서 이 회원가입으로 들어가는 네이티브 화면이나 웹뷰 경로는 발견되지 않았다.
- 승인 후 기공소 웹에서 `scriptUrl`에 새 주소를 지정할 수 있다. [카카오 공식 가이드](https://postcode.map.kakao.com/guide)의 새 스크립트 응답에서 라이브러리가 찾는 `window.daum.Postcode` 호환 코드도 확인했다. 실제 가입 화면의 스크립트 요청과 주소 선택 후 우편번호·한글 및 영문 주소 반영은 구현 후 검증한다.
- 작업 폴더 프로젝트 `4a13e754-960d-4ca3-b716-8f7a19311b64`, 채팅 `01a239cb-3989-75b0-aec5-6b612aafeb54`, 로컬 호스트. 저장 cwd와 Git 등록 경로는 `/Users/parkjongsun/Repository/dentlink-client-dl-17594/dentlink-client`로 일치한다. 웹은 조사 시 최신 `origin/master 023057ab6`의 detached HEAD이고 로컬 env 6개를 상속·대조했다. 구현 지시 대기.
