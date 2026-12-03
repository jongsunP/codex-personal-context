# DL-17594 기공소 회원가입 국내 주소 검색

2026-12-03 사무실 Mac에서 전용 작업본을 준비하고 사용처를 조사했다. [Jira 댓글](https://innovaid.atlassian.net/browse/DL-17594?focusedCommentId=45458)

- 기공소 웹에서 초대 없이 가입할 때 공통 `SignupForm`의 주소 돋보기가 `lab/src/pages/auth/signup.tsx`의 모달을 연다. `react-daum-postcode@3.1.3`의 기본값이 `t1.daumcdn.net`을 가리키고 라이브러리가 script를 삽입한다. 같은 패키지를 쓰는 `Certification.tsx`의 기공소 정보 수정 모달에는 여는 동작이 연결되어 있지 않다.
- 치과 웹은 별도 가입 단계와 병원 검색을 사용한다. Office 앱 `origin/main 1a5e6b46`과 Lab 앱 `origin/main b1ece9e9`의 로그인·라우팅 소스에서 이 회원가입으로 들어가는 네이티브 화면이나 웹뷰 경로는 발견되지 않았다.
- 승인 후 기공소 웹에서 `scriptUrl`에 새 주소를 지정할 수 있다. [카카오 공식 가이드](https://postcode.map.kakao.com/guide)의 새 스크립트 응답에서 라이브러리가 찾는 `window.daum.Postcode` 호환 코드도 확인했다. 실제 가입 화면의 스크립트 요청과 주소 선택 후 우편번호·한글 및 영문 주소 반영은 구현 후 검증한다.
- 작업 폴더 프로젝트 `4a13e754-960d-4ca3-b716-8f7a19311b64`, 채팅 `01a239cb-3989-75b0-aec5-6b612aafeb54`, 로컬 호스트. 저장 cwd와 Git 등록 경로는 `/Users/parkjongsun/Repository/dentlink-client-dl-17594/dentlink-client`로 일치한다. 웹은 조사 시 최신 `origin/master 023057ab6`의 detached HEAD이고 로컬 env 6개를 상속·대조했다. 구현 지시 대기.
