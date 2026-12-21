# 치과앱 Case Preference 푸시 첫 진입 화면 오류

## 2026-12-21 메인 인계

- [버그 DL-18051](https://innovaid.atlassian.net/browse/DL-18051) · [본인 하위 DL-18052](https://innovaid.atlassian.net/browse/DL-18052). 배포 QA와 분리한 신규 건이다. 접수 시 수정 버전 미지정.
- 작업 폴더의 별도 세션 `01a29763-611e-7003-9244-19a0b1e12716`. `~/Repository/worktrees/dentlink-app-dl-18052` 자체가 Git 루트다. 치과앱 `origin/main@a29d84bc` 기준 `feat/DL-18052`. 초기 상태 clean, 로컬 환경 파일 1개 상속 확인. 메인과 모델·추론·실행 권한 일치 확인.
- 상위 첨부 32255·32256을 비교하면 USER_CASE_PREFERENCE_REQUEST 푸시 첫 진입에서 안내 문구가 보이지 않고 Start 버튼과 이미지가 겹친다. Android 화면이며 앱의 실행 상태와 실제 푸시 URL은 미확인이다.
- 치과앱 `casePreference/:employerId` 경로는 CasePreferenceScreen으로 연결된다. CasePreferenceIntroSection과 일반 진입 경로를 대조한다. 접수 당시 main과 v2.2.7의 src/features/casePreference에는 차이가 없었다. 원인·재현·플랫폼별 영향은 전담 세션에서 확인한다.
- 첫 단계는 조사 후 사용자 보고다. 구현과 Jira 변경은 승인 전이며, 세션 생성과 로컬 준비 외에 메인에서 제품 코드·원격·Jira 변경은 하지 않았다.
