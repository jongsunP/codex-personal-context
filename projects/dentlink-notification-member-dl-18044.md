# 치과 알림 설정 멤버 병원명 · DL-18036

## 2026-12-18 인수 및 조사

- 작업 폴더 세션 `01a2888c-e8df-7953-8225-02af693f6a57`. [상위](https://innovaid.atlassian.net/browse/DL-18036) 첨부 32248의 Office 탭에서 멤버일 때 첫 설정 카드 위 병원명만 불필요하다. 본인 통합 하위를 [웹 DL-18044](https://innovaid.atlassian.net/browse/DL-18044)로 사용하고 중복 확인 후 [앱 DL-18045](https://innovaid.atlassian.net/browse/DL-18045)를 분리했다. 양쪽 진행 중. 병합·환경 브랜치 변경·배포·CodePush·Slack 발송 제외.
- 웹 `~/Repository/worktrees/dentlink-client-dl-18044` feat/DL-18044, master d77c0b80d → release/v1.97.0. 앱 `~/Repository/worktrees/dentlink-app-dl-18044` feat/DL-18045, main a29d84bc → release/v2.2.7. 양쪽 Git 루트와 등록 경로 및 로컬 env 독립 상속 확인.
- Clinic PC·모바일은 동일 팝업, 앱은 네이티브 NotificationCenterScreen이다. 선택지 한 개인 MEMBER에서 설정 범위 선택은 이미 숨지만 병원명이 따로 남는다. 설정 화면의 활성 소속 기준으로만 수정하고 DLDS 및 앱 Typography·탭·범위 선택·토글·저장과 다른 병원 목록을 보존한다. 기공소 웹·앱은 해당 병원명 행이 없다.
