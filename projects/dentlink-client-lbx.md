# Dentlink Admin LBX — DL-16279 / DL-16387

## 현재 체크포인트 — 2026-12-08 LBX 개발·스테이징·상용 배포 완료 및 마감

개발 Swagger와 [백엔드 PR #2808](https://github.com/Innvoaid/dentlink-backend/pull/2808)에서 Mother 번호 목록의 0 기반 page, size 기본 10, totalElements를 확인했다. 어드민 LBX Baby·Mother 생성 모달은 각 상태 필터를 유지하고 기존 환자 선택에서 쓰는 공용 useIntersectionObserver로 열린 메뉴의 마지막 번호가 보일 때 다음 페이지를 가져온다. 다음 페이지 실패 시 이미 조회한 번호 선택과 재시도가 가능하다. 사용자는 이번 페이지네이션에 기존 무한 스크롤 패턴을 명시했다.

원본 feature/DL-16387에 dde229207로 푸시했다. #5037이 스쿼시 병합되어 동일 워크트리에서 릴리즈 기준 전달 브랜치 feat/DL-16387-mother-pagination@79c9b1de5를 사용했다. [PR #5043](https://github.com/Innvoaid/dentlink-client/pull/5043) → release/v1.96.1, 이번 변경 6개 파일만 포함한다. 개발·운영 설정별 모의 검사 각 21건, Chromium 컴포넌트의 실제 스크롤로 10→20→23개 누적 및 마지막 번호 선택, 타입·푸시 검사 통과. 웹 E2E 영향 없음. 실제 서버 생성·수정 요청 없이 검증했다. 12월 8일 15:23 KST에 릴리즈 병합(7168511c3)을 확인했고, 사용자가 release/v1.96.1 기준으로 개발·스테이징·상용 세 환경 모두 배포 완료했음을 확인했다. 무한 스크롤 후속분까지 포함해 이번 LBX 작업을 마감했다. 원본·병합 커밋·전달 브랜치의 파일 트리가 동일함을 확인하여 로컬 전달 브랜치를 삭제했다. 최종 정리 요청에 따라 원격 원본과 릴리즈의 파일 트리 일치 및 미커밋 변경 없음을 확인하고 로컬 원본 feature/DL-16387과 전용 워크트리도 제거했다. 원격 브랜치는 유지했다. 전담 채팅은 보관 대상으로 마감하며, 새 이슈가 생기면 메인 채팅에서 이 기록과 당시 최신 Git 상태를 기준으로 새 작업을 연다.

## 이전 체크포인트 — 2026-12-08 어드민 1.96.1 병합 및 배포 완료

[PR #5037](https://github.com/Innvoaid/dentlink-client/pull/5037)이 12월 8일 11:54 KST에 release/v1.96.1로 병합됐다. GitHub의 병합 커밋 74efd2d7b와 동일한 원격 릴리즈 HEAD를 확인했다. 어드민 1.96.1 배포 완료는 사용자가 확인했다. 원본 feature/DL-16387은 로컬·원격 모두 aacc8c302이며 기존 워크트리는 깨끗하다. 후속 작업은 사용자가 문제를 알려주면 이 원본과 병합 커밋을 기준으로 재개한다.

## 이전 체크포인트 — 2026-12-08 release/v1.96.1 대상 검토

[PR #5037](https://github.com/Innvoaid/dentlink-client/pull/5037)은 사용자 retarget 및 Ready for review 후 원본 feature/DL-16387@15a54f4c3 → release/v1.96.1이다. 사용자 선택으로 Admin만 1.96.1, Clinic·Lab은 1.95.0 유지. 공용 DLOS DateField 변경에 따른 lockstep 규칙으로 icons·DLDS·DLOS 버전만 0.1.12로 함께 갱신했다. 최종 GitHub verify 및 guard 통과, publish는 PR이라 skipped. 확인 당시 CodeRabbit 재검토 진행·리뷰 승인 대기. 병합·배포는 사용자 결정.

사이드이펙트 검토: Admin·Lab의 DLOS 날짜 입력 사용처와 별도 DLDS 날짜 입력을 구분했다. 공용 DateField·Calendar·Dialog·ComboBox 51건, 어드민 날짜·시간 입력과 Lab 밀링센터 재료 입고 유효기간 셀을 포함한 실제 컴포넌트/모의 API 검사 8건을 각 환경에서 통과했다. 과거 로컬 합성 설정의 development 강제 덮어쓰기를 발견해 외부 검사 설정에서 제거하고 환경값을 대조한 뒤 개발·스테이징·운영을 각각 재검증했다. CRM 편집기 Escape 캡처는 기존 동작. 배포 화면 E2E는 수행하지 않았다.

12월 8일 후속 리뷰. PR #5037의 Mother 번호 조회가 업무 오류를 빈 목록으로 표시하는 문제를 재현했다. 원본 feature/DL-16387@aacc8c302에 LBX 조회 응답 코드 검사를 추가해 푸시했다. Baby·Mother 모달의 업무/네트워크 오류, 정상 빈 목록, 재조회 성공 후 선택 복구를 검증했고, 오피스·기공소·픽업 대상 조회에도 동일한 업무 오류가 재현되어 함께 적용했다. 로컬 모의 API 테스트 17개와 타입·푸시 검사 통과. [리뷰 답변](https://github.com/Innvoaid/dentlink-client/pull/5037#discussion_r4835274155) 후 미해결 0건, PR OPEN·필수 승인 대기. 병합은 사용자가 진행한다.

## 이전 체크포인트 — 2026-12-08 운영 기공소 고정 및 master 대상 Draft PR

원본 `feature/DL-16387@798cc800a`에 `origin/master@d55ad8dd4`를 병합했다. 배송 필터 충돌은 기공사 검색과 LBX 스위치의 편집 값이 모두 유지되도록 해결했다. [DL-17121](https://innovaid.atlassian.net/browse/DL-17121)에 따라 운영에서 Baby·픽업의 IDS (129) 선택을 잠그고 표시·조회·제출에 같은 고정값을 사용한다. 개발·스테이징에서는 선택한 기공소 ID를 사용한다. 세 환경 × 두 폼의 모의 API 검사, Clinic·Lab·Admin 타입 검사, push 훅과 E2E 정적 가드를 통과했다.

[Draft PR #5037](https://github.com/Innvoaid/dentlink-client/pull/5037)은 원본에서 master로 열었으며 [CodeRabbit 전체 리뷰](https://github.com/Innvoaid/dentlink-client/pull/5037#issuecomment-7502766444)를 요청했다. Jira 하위 카드는 Ready for Deploy. 이번 변경은 원본에만 푸시했고, 마지막 사용자 확인 어드민 스테이징 배포는 12월 4일 PR #5021이다. 운영 배포는 보류 중이다.

2026-12-08 CodeRabbit 리뷰 후속. PR #5037의 지적 6건을 원본 feature/DL-16387@1ef6f78ee에 반영하고 푸시했다. 배송 조회 페이지 종료 조건, 배송 필터 포커스, 픽업 주말 날짜·전화번호 검증, 세 폼 제출 오류 초기화 및 DLOS 달력 Escape를 보완했다. DateField 18개, 세 환경의 모의 폼·페이지 조회 15개 및 필터 포커스 1개 통과. 세 서비스 타입 검사와 푸시 훅 통과, 린트 경고만 있음. 리뷰 댓글 6개에 답변·해결 후 미해결 0건 확인. master 대상 Draft 및 운영 보류 유지. 다음 단계는 사용자 검토 또는 별도 배포 요청이다.

## 이전 체크포인트 — 2026-12-04 LBX 픽업 DLOS 적용 및 어드민 스테이징 배포 완료

원본 `feature/DL-16387@0b8405672`에 최신 `origin/master@63be5b99e`를 병합하고 푸시했다. 배송 목록의 표와 LBX Baby·Mother 모달은 기존부터 DLOS를 사용한다. 픽업 모달에 남아 있던 기공소용 날짜·시간, 위치, 연락처, 이메일 입력을 어드민 DLOS로 교체했다. 기공소 공용 UI에는 최종 변경이 없다.

[스테이징 PR #5021](https://github.com/Innvoaid/dentlink-client/pull/5021)은 원본에서 `stage@26060ab44`로 직접 열었다. 준비 당시 예상 병합 결과의 변경이 원본의 master 대비 변경과 일치했다. Admin 11개 파일이 stage push의 어드민 배포 경로 조건을 충족하며 나머지는 공용 모델 5개다. Clinic·Lab·Admin 타입 검사와 모의 데이터 테스트 8개 통과, E2E 정적 가드 NO_IMPACT. 실제 업무 API 생성 요청과 브라우저 E2E는 수행하지 않았다. 12월 4일 11:45 KST에 stage 병합 완료(8cba99e08). 어드민 스테이징 배포 완료는 사용자가 확인했다. 원본 브랜치의 로컬·원격 HEAD가 일치하며 워크트리는 깨끗하다. 운영 적용은 보류하고 원본과 워크트리를 유지한다. 다음 요청 시 이 원본에서 재개한다.

## 이전 체크포인트 — 2026-11-30 LBX 어드민 스테이징 반영

[PR #4998](https://github.com/Innvoaid/dentlink-client/pull/4998)은 14:17 KST에 stage로 병합됐다. 병합 커밋 `466563e6`의 Admin Stage 배포 워크플로우가 성공했다. 원본 브랜치·워크트리는 유지하며 운영 전환은 계속 보류한다.

### PR 준비 당시

[PR #4998](https://github.com/Innvoaid/dentlink-client/pull/4998)은 원본 `feature/DL-16387@5237f2c6d`에서 `stage@ed26d6059`로 직접 열었다. GitHub에서 OPEN·MERGEABLE, Admin 11개와 공용 9개를 확인했다. 기존 stage에 LBX 변경만 적용되는 것을 검증했고, 원본 자동 삭제 설정은 꺼져 있다. 별도 브랜치나 stage 초기화 없이 준비했다. 어드민 자동 배포 조건과 E2E 정적 가드를 통과했다. 다음 단계는 사용자 병합·배포이며 운영 릴리즈는 보류한다.

## 이전 체크포인트 — 2026-11-26 PR #4966 병합·사용자 배포 완료 / 원본 보존·대기

- **최종 확인·경계:** 사용자가 PR #4966을 직접 머지·배포했다고 확인했다. GitHub에서 MERGED(2026-11-26 14:06:19 KST), merge commit `c2c9d51743ec8b11aac92cf80610e5e45023f3fd`를 확인했다. 배포 완료는 사용자 보고이며 Actions 결과·실서비스·화면 QA를 별도로 조회하지 않았다. 원본은 그대로 유지한다. 운영 릴리즈는 계속 홀드이며, 앞으로 릴리즈 반영 없이 DEV/STG 배포가 필요하면 사용자가 요청한다. 그때 원본 기준으로 별도 전달 브랜치/PR과 실제 서비스 배포 조건을 확인하고, 별도 승인 없는 병합·배포·감시는 하지 않는다.
- **원본 유지·최신화:** 로컬/원격 `feature/DL-16387@5237f2c6d2dd5eb4ed73f5721ba12af52f3eb2cc` (`chore: 최신 마스터 병합 및 LBX 전용 API 타입 유지`). 부모는 이전 원본 `04934b153713628d798fe133a57ce518a8c9346e`와 최신 `origin/master@023057ab6109e54d263079a6c64c139407f02a6b`. stage/release 통합 이력은 원본에 역병합하지 않았다. 향후 운영 릴리즈 때 그 시점 master를 다시 확인하는 기준 브랜치다.
- **병합 조치:** DataFilters key 구분자 충돌 1건은 master 방식으로 해결하고 LBX switch 상태 처리를 유지했다. master API 생성 파일에서 삭제된 LBX DTO 10개 때문에 첫 타입 검사가 실패해 원본의 실제 소비 계약 10개만 복원했다. AST로 원본과 정확히 같은 선언이며 master의 기존 모든 명명된 선언이 유지됨을 확인했다. API 재생성 시 보류된 LBX 타입이 다시 사라지는지 확인할 것. Baby/Mother/픽업 모달과 조회 로직은 기존 원본을 보존했다.
- **별도 전달:** `feat/DL-16387-stage-20261126@4ff9816c68e01545631b36fa526b3a124ad02a01`. 최신화한 원본에서 분기하고 현재 stage `9aef3b3cf7a0ea4b02a049e6e1a020b9d9079662`를 이 브랜치에만 병합했다. 충돌 없음, 최종 tree `d142d428ed117298d4794016d4bef9001ff4ef6a`. 기존 stage의 v1.95.0 코드와 E2E를 유지하면서 원본의 master 대비 LBX patch와 파일별 stable patch-id가 모두 같음을 확인했다.
- **[PR #4966](https://github.com/Innvoaid/dentlink-client/pull/4966):** `feat/DL-16387-stage-20261126 → stage`, 사용자 병합 후 MERGED 확인(생성 시 일반 PR / MERGEABLE). GitHub 최종 base/head SHA와 실제 20파일(+2005/-26), Admin11/shared9/Clinic0/Lab0 확인. 원본과 전달 브랜치 모두 정상 push 완료. 이번 stage에는 LBX가 없어 실제 Admin diff가 발생하므로 삭제/재생성 불필요했다. 이전의 admin diff 없는 상태를 수동 dispatch로 대체한 실패 사례와 다르다.
- **배포 조건:** 실제 `.github/workflows/admin_stg_build_and_deploy.yml`의 `push stage` + `admin/**`에 11개 경로가 해당하고 job에 추가 실행 조건이 없다. workflow 파일은 바꾸지 않았다. 이 PR의 Lab/Clinic 경로 변화는 0개로 두 서비스 자동 배포는 기대하지 않는다. 조건과 근거를 PR 본문에 기록했다. 이후 사용자가 병합·배포 완료를 전달했다. 배포 결과는 사용자 확인으로 기록하며 에이전트의 실서비스 검증과 구분한다.
- **검증:** 원본·전달본 각각 정상 pre-commit의 Clinic/Lab/Admin 타입 검사와 pre-push 통과. lint 오류0(원본 경고 Clinic226/Lab186/Admin396, 전달226/180/396), DLOS guard9, shared config77/hooks92 테스트·기존 coverage 비교 통과. Next typegen으로 새 worktree 타입 환경 준비. 실제 wrapper/query/Baby 폼/DLOS Select를 사용한 합성 테스트 각각7/7 통과. E2E 가드 독립 정적 검토 NO_IMPACT, 최종 guard `eba397934db90870b29ed1ee9e73a0c56ce7eb3b` 및 PR 직전 검사 통과. 실제 브라우저 E2E·업무 API 요청·STG 백엔드 확인·배포 QA는 수행하지 않았다.
- **작업 위치·증거·다음 시작:** `/Users/parkjongsun/Repository/dentlink-client-lbx/dentlink-client`의 관리 worktree를 이 LBX 채팅에 연결했고 실제 경로/Git 등록/채팅 persisted cwd 일치 확인. 기존 메인·다른 작업 checkout은 유지했다. 새 worktree의 ignored env6개는 허용된 opaque 복사·동일성 검증만 했고 값을 열지 않았다. PR 생성 후 checkout을 원본 `feature/DL-16387`으로 복귀하고 clean·remote sync 확인. 증거는 `/Users/parkjongsun/.local/share/codex-closeout/20261126-lbx-master-stage/`의 state/patch/guard/합성 검증/정상 hook 로그. 마감 시 원본 로컬/원격 `5237f2c6d` 일치와 clean을 재확인했다. 원본 브랜치와 현재 연결된 worktree를 유지하며, 새 수정 또는 별도 환경 배포 요청 전까지 자동 리뷰·CI·배포 감시 없이 대기한다.

## 이전 체크포인트 — 2026-11-03 PR #4826 stage 병합 / 사용자 Admin 배포 중·원본 보존·대기

- **최종 확인/종료:** 사용자가 PR #4826 병합 후 **어드민 스테이징 배포 중**이라고 전달하고 원본 보존·메모리·정리 후 대기를 지시했다. 배포 중은 사용자 보고이며 이번 종료에서 Actions 최종 성공·실서비스·화면 QA는 조회하지 않았다. 반복 방지 기준은 이 세션 기록뿐 아니라 공통 `AGENTS.md`와 `SESSION_WORKFLOW.md`의 **Deployment Preparation And Monorepo Triggers**에 필수 지침으로 반영했다. 공통 지침과 병합 체크포인트는 `db2da7d`로 커밋·푸시했고, `setup-local-codex.sh`로 로컬 공통 지침에 적용한 뒤 두 문서의 `cmp` 일치를 확인했다. 마지막 대기 요청에서도 원본 로컬·원격 SHA, 기본 checkout clean, LBX 임시 worktree 없음, 로컬/정본 지침 일치를 재확인했다. 사용자는 배포가 계속 진행 중임을 재전달했으며 배포 결과는 조회하지 않았다. 추가 구현·Git/PR 변경·배포 실행/감시·QA 없이 대기한다.
- **사용자 정정 우선:** 앞선 PR #4825는 코드 내용은 원본과 같아도 `admin/**` 차이가 없어 병합 시 Lab만 배포 대상이었다. 사용자는 이것이 요청한 Admin 스테이징 배포 준비가 아니며 **원격 stage 삭제 → 최신 master 재생성 → 서비스별 변경 경로를 가진 PR**이 원래 프로세스라고 명시했다. 이전의 “stage 삭제 불필요·Admin 수동 dispatch” 안내는 이번 지시로 대체한다. 모노레포 배포 준비 완료 여부에는 코드/tree 정합성뿐 아니라 **요청 서비스의 실제 PR 경로 차이와 workflow 조건**을 반드시 포함한다. 요청한 reset/PR 프로세스를 임의의 수동 배포 안내로 대체하지 않는다.
- **원본 그대로 보존:** 로컬·원격 `feature/DL-16387@04934b153713628d798fe133a57ce518a8c9346e`, tree `2f46e14bfbf1fc55da54deab4392cbc8bd480e1e`. 최신 master+LBX를 유지하는 향후 운영 릴리즈 기준 브랜치라는 합의는 그대로다. 이번 정정에서 제품 코드·원본 SHA 변경이나 환경 이력 역병합은 없다. 운영 릴리스 홀드와 STG 백엔드 확인 제외를 유지한다.
- **삭제 전 검증/복구:** 이전 stage `1d28154aa26abb2754ef7a6f4949618d8c440545`의 전체 tree가 원본과 같고 최신 master는 `5452871eac0e23a429995381abf673c580d236b9`임을 확인했다. stage를 base/head로 하는 열린 PR은 0개, branch protection=false, 유효 rules=[]였다. 이전 stage를 **`refs/recovery/stage-before-lbx-reset-20261103`**에 보존하고 Git bundle 생성/verify도 통과했다.
- **원격 stage 재생성 완료:** 사용자 명시 승인으로 기존 stage SHA를 조건으로 한 lease 삭제 후, 브랜치 부재를 조건으로 최신 master SHA에서 stage를 재생성했다. 두 push 모두 정상 hook을 통과했고 보호 우회·hook 건너뛰기는 없다. 재생성 직후 `git ls-remote`와 GitHub branch 조회에서 **stage=master=`5452871eac0e23a429995381abf673c580d236b9`**, 이름 `stage`, 원본 SHA 불변을 재확인했다. 수신 메시지의 과거 stage→main 이름 변경 안내와 별개로 실제 ref/API의 이름과 SHA가 올바른 것을 확인했다.
- **[PR #4826](https://github.com/Innvoaid/dentlink-client/pull/4826) 병합 확인:** 재생성한 `stage`를 대상으로 **원본 `feature/DL-16387`에서 직접 PR**을 생성했고 사용자가 병합했다. GitHub에서 **2026-11-03 17:08:24 KST MERGED**, merge SHA **`d139845a362d80694437b9202249fba77bc5468b`**를 확인했으며 병합 후 조회한 원격 stage와 일치했다. 원본은 로컬·원격 모두 `04934b153713628d798fe133a57ce518a8c9346e`로 그대로 보존돼 있다. **19파일(+1534/-28), Admin 11/shared 8/Clinic 0/Lab 0**이다. 별도 새 전달 브랜치나 원본 커밋은 필요하지 않았다. 원본 유지 요구와 delete_branch_on_merge=false 확인은 유지한다.
- **배포 조건:** PR #4826 병합은 Admin STG workflow의 `stage` push + `admin/**` 조건을 충족한다. Lab/Clinic 경로 변경은 이번 LBX PR에 없으며 그 서비스의 자동 배포를 의미하지 않는다. 예상 병합 tree는 검증한 원본과 정확히 같다. **에이전트는 이 PR 병합·workflow dispatch·태그 생성·배포 결과 감시를 하지 않았다.** stage 재생성 push 자체의 Actions 발생 여부나 성공은 조회하지 않았으므로 “아무 배포도 시작되지 않았다”라고 단정하지 않는다. 사용자가 실제 Admin 배포 중이라고 보고했다. 병합은 완료됐고 최종 실행 결과/배포 성공 확인은 사용자 요청 시 별도로 진행한다.
- **검증 범위:** 같은 원본 SHA·tree에서 오늘 수행한 Clinic/Lab/Admin 타입, lint 오류0·기존 경고, DLOS guard, shared coverage 및 LBX 합성7/7 기록을 재사용했다. 이번 제품 코드 변경이 없어 같은 런타임 검증을 새로 반복하지 않았다. 새 base(master→원본19파일) 기준 E2E 독립 검토는 `NO_IMPACT`; 기존 Lab 픽업의 기본값/라벨/접근 이름/검증/값 전달 및 Admin 로그인/결제/정리 API 접점 유지 확인. 가드 `a0b615dd3f283ba6c09cfdfd753e3f9158c71e40`와 PR 직전 검사 통과. 실제 E2E·업무 조회·생성/수정 요청·배포/화면 QA는 없다.
- **정리/증거/재개:** 원본/원격 보존과 clean 확인 후 이번 임시 worktree 및 설치 의존성을 제거했다. 기본 checkout의 다른 작업은 그대로다. `/Users/parkjongsun/.local/share/codex-closeout/20261103-lbx-stage-reset/`에 state, 검증한 `stage-before.bundle`, 삭제/재생성 정상 push 로그, 새 기준 guard JSON, PR 본문을 보존한다. 이전 #4825/전달 브랜치는 병합 이력으로 유지하며 현재 Admin 스테이징 전달은 병합된 #4826 기준이다. 원본 및 다른 작업 checkout/worktree는 보존한다. 이번 종료에서도 기본 checkout clean과 LBX 임시 worktree 없음 확인, 추가로 삭제할 task 산출물은 없다. 사용자 후속 지시 전까지 추가 변경·리뷰/CI/배포 감시를 시작하지 않는다.

## 이전 체크포인트 — 2026-11-03 최신 master 반영 / PR #4825 stage 병합·원본 보존

- **최종 합의/마감:** 원본 `feature/DL-16387`은 **최신 master 코드 위에 LBX 작업을 보존하고, 나중에 운영 릴리즈에 반영할 기준 브랜치**로 유지한다. 앞으로 릴리즈에 넣을 때 그 시점의 최신 master와 대상 release 차이를 확인해 다시 최신화·검증한 뒤 전달한다. 자동으로 미래 변경을 추종한다는 뜻은 아니다. 오늘 별도 브랜치의 stage 전달은 이 운영 릴리즈 목적과 별개인 테스트 환경 반영이다. 원본에 환경 전용 이력을 역병합하지 않는다. 사용자가 PR 병합을 알리고 이 합의와 병합 상황을 기록한 뒤 원본 보존·정리·대기를 지시했다. 운영 릴리스 홀드와 STG 백엔드 확인 제외를 유지하고, 추가 구현·Git/PR 변경·배포 실행/감시·QA를 시작하지 않는다.
- **라이브 기준:** `origin/master@5452871eac0e23a429995381abf673c580d236b9`는 2026-11-02 18:06:47 KST의 release/v1.91.0 → master [PR #4824](https://github.com/Innvoaid/dentlink-client/pull/4824) 병합이다. `origin/stage@2d585af2bef1463739c67522c5811dc800cf7adb`에는 기존 LBX #4811/#4812가 남아 있으나 마지막 상용 QR 배송·설비 유형 API 등의 master 변경이 빠져 있었다. 기존 LBX Admin 코드가 유지된 것을 확인했으므로 stage 삭제/재생성은 하지 않았다.
- **원본 최신화 완료:** 로컬·원격 `feature/DL-16387@04934b153713628d798fe133a57ce518a8c9346e`, `chore: 최신 마스터 반영 및 LBX API 중복 선언 정리`. 부모는 기존 원본 `407798e712dd8d01389ae6664256c0551f4dac2a`와 최신 master `5452871ea`다. 원본에 stage/develop/release 환경 이력을 역병합하거나 리모트를 강제 교체하지 않았다. 최신 master 대비 LBX 변경은 **19파일(+1534/-28)**이며 기존 기능 patch가 파일별 stable patch-id로 모두 동일하다.
- **의미상 병합 수정:** Git 자동 병합 자체는 충돌이 없었지만 최신 master의 생성 `Admin.ts`/`data-contracts.ts`에 기존 `getShippableOffices`가 이미 들어 있었다. 원본과 master의 메서드 및 DTO/응답 타입 3개를 TypeScript AST로 대조해 동일함을 확인하고, 두 generated 파일은 최신 master의 단일 선언으로 통일했다. 실제 LBX wrapper/query/form과 조회·제출 흐름은 유지했다. 단순 merge 성공만으로 중복 선언 회귀를 놓치지 않도록 검사했다.
- **별도 전달:** 원본을 stage에 직접 병합하는 시뮬레이션에서 옛 stage 생성 선언 345줄이 다시 들어오는 문제를 확인했다. 따라서 갱신한 원본에서 **`feature/DL-16387-stage-20261103`**을 만들고 stage를 통합한 뒤 위 generated 2파일을 원본과 같게 정리했다. 로컬·원격 HEAD `d7d31e4b0bc7be61e4ed3708ef2f66a89cb62219`, 전체 tree `2f46e14bfbf1fc55da54deab4392cbc8bd480e1e`는 최신화한 원본과 정확히 같다. 원본을 별도 유지한다.
- **[PR #4825](https://github.com/Innvoaid/dentlink-client/pull/4825) 병합 확인:** `feature/DL-16387-stage-20261103 → stage`, GitHub에서 **2026-11-03 16:57:16 KST MERGED**, merge commit **`1d28154aa26abb2754ef7a6f4949618d8c440545`**를 확인했고 현재 원격 stage와 같다. 원본 로컬·원격은 `04934b153713628d798fe133a57ce518a8c9346e`, 전달 원격은 `d7d31e4b0bc7be61e4ed3708ef2f66a89cb62219`로 보존됨을 재확인했다. 병합 diff **56파일(+2990/-642)**은 최신 master의 상용 Lab 변경과 생성 선언 정리이며 새 LBX 기능/화면 변경이 아니다. 에이전트는 PR 준비만 했고 병합은 사용자가 수행했다. CodeRabbit/CI를 자동 감시하거나 리뷰 처리하지 않았다.
- **배포 상태/시작점:** 이번 종료에서 배포 실행 여부·최종 성공·실서비스/화면 QA는 확인하지 않았다. 이번 stage diff에는 `admin/**` 변경이 **0개**여서 PR 병합만으로 Admin STG 자동 배포가 시작되지 않는다. 담당자가 PR 병합 후 [Admin Stage Environment Deployment Workflow](https://github.com/Innvoaid/dentlink-client/actions/workflows/admin_stg_build_and_deploy.yml)에서 **Run workflow → Branch: stage → jira-key: DL-16387**로 실행해야 한다. Lab은 `lab/**` 변경이 있어 자동 배포 대상이다. PR 본문에 이 절차를 명시했으며 에이전트는 workflow dispatch·tag 생성·stage 직접 push·병합을 하지 않았다.
- **검증:** 원본·전달본의 정상 commit/push hooks, Clinic/Lab/Admin 타입 검사, 전체 lint 오류0·기존 경고226/185/393, DLOS guard60/60·guard tests9, shared configs21/hooks32 및 기존 coverage 기준 비교 통과. 최신화한 최종 tree에서 Baby 실제 wrapper/query/form/DLOS Select를 사용한 합성 검증 **7/7** 통과. 전달본의 전체 tree가 같은 것을 확인해 같은 코드의 합성 테스트를 불필요하게 반복하지 않았다. 네트워크/폼 외곽/생성 mutation은 대역이며 실제 업무 API·브라우저 QA 증거가 아니다. 설치는 offline/frozen-lockfile/ignore-scripts, Next typegen을 사용했으며 실제 env 값 접근은 없다.
- **E2E 가드:** 독립 읽기 전용 검토 `NO_IMPACT`, 기존 Lab 배송/픽업의 selector·메뉴/라우트·기본값/검증·payload·API 대기 유지 확인. 새 QR 스캔/설비 유형 화면은 기존 E2E 흐름과 분리된다. 가드 `8023624b31c4bf70bc04358d157fd1016817825f`와 PR 직전 검사 통과. E2E 코드 수정·실제 E2E/생성/수정 요청은 없다. 검토 JSON과 로그는 기기 한정 증거 아래에 있다.
- **보존/다음 시작점:** 원본을 그대로 보존한다. 병합된 전달 브랜치도 이력 확인을 위해 유지하며 이번 종료에서 추가 브랜치 삭제는 하지 않았다. 검증용 임시 worktree와 설치 의존성은 clean·원격 SHA 일치 확인 후 제거했다. 기본 checkout의 다른 작업 `feature/DL-17125@e8e15ed66629f3aa389e484215116ed90fa21f13`와 다른 worktree는 변경하지 않았다. 기록/원본 사전 bundle/기능 patch/합성 harness/검증 로그는 `/Users/parkjongsun/.local/share/codex-closeout/20261103-lbx-master-stage/`에 있다. 이번 종료에서도 기본 checkout clean 및 LBX 임시 worktree가 없는 상태를 재확인했다. PR 병합은 완료됐고 Admin STG 수동 배포 실행 여부는 미확인이다. 에이전트는 새 요청까지 대기한다. 다음 재개 때 원본·stage·필요한 대상 release를 실조회하고, 배포 결과 확인은 사용자가 요청할 때 별도로 진행한다. 스테이징 병합/배포 성공/화면 QA/운영 릴리즈를 각각 구분한다.

## 이전 체크포인트 — 2026-10-30 배송 가능 치과 조회 교체 / PR #4812 stage 병합·사용자 배포 중·대기

- **최종 사용자 확인:** 사용자가 PR #4812를 병합했고 **스테이징 배포 중**이라고 전달한 뒤, 원본을 그대로 유지하고 메모리 저장 후 대기하도록 지시했다. DEV API 규약을 기준으로 원본부터 수정하고 필요할 때만 별도 환경 전달 브랜치를 만든다는 원칙을 유지한다. STG 백엔드 배포 확인은 이번 범위/진행 조건에서 제외한다. 배포 중은 사용자 보고이며 workflow 최종 성공·실서비스 반영·실제 화면/API QA는 확인하지 않았다. 추가 코드/PR 변경·CI/배포 감시·QA 없이 대기한다.
- **요청/계약:** [DL-16279 댓글 44750](https://innovaid.atlassian.net/browse/DL-16279?focusedCommentId=44750), Leo의 18:00:30 KST 요청은 LBX Baby 생성 치과 목록을 기공소 배송 가능 치과와 같은 조건으로 조회하도록 신규 API로 바꾸는 것이다. DEV Admin OpenAPI에서 `GET /admin/shipments/consolidations/offices` / `getShippableOffices`, 필수 `labId`, 선택 `officeName`, 응답 `ShippableOfficeResponseDto[]`의 `id/name` 계약을 직접 확인했다. 인증된 업무 API 결과 확인과는 구분한다.
- **원본 완료:** 로컬·원격 `feature/DL-16387@407798e712dd8d01389ae6664256c0551f4dac2a`, `fix: LBX Baby 배송 가능 치과 조회 API 변경`. 이전 원본 `8a860f080fea9574c5da5db5907d513529bba7ee`에 이번 수정만 누적했다. 원본에 stage/release/develop 이력을 역병합하지 않았다. 운영 릴리스 홀드·원본 유지 원칙은 그대로다.
- **변경 6파일:** Baby 폼의 office ID/표시명 매핑, consolidation query의 신규 wrapper 호출·캐시 키 분리·AbortSignal 전달, shipment wrapper/type, DEV Swagger에서 생성한 `Admin.ts`/`data-contracts.ts`의 해당 신규 계약만 반영했다. 기존 기공소→Office→주문 선택·초기화·빈 목록·오류·submit UX는 유지한다. `officeName`은 계약에 지원하되 기존 이름 검색은 클라이언트 필터 그대로다. 다른 generated 변경이나 실데이터 생성/수정 차단은 추가하지 않았다.
- **별도 전달/PR:** 갱신한 원본에서 `feature/DL-16387-stage-offices-20261030`을 만들고 `origin/stage@155acfbfe3c301727c4b5c25380e6ae05e9e0b99`를 통합했다. 기존 LBX 스쿼시 이력으로 난 충돌 4파일은 stage 내용이 수정 전 원본과 같음을 확인한 후 이번 수정으로 해결했다. 전달 HEAD는 `3617d914654863776af4f3a1b8533f02e944bd0d`, tree `6c723b69bcedfc3266f3aa05b29de6ecff125b08`이며 **현재 stage에 원본 수정 patch만 적용한 전체 tree와 정확히 같다**. 두 브랜치 원격 SHA 일치를 확인했다.
- **[PR #4812](https://github.com/Innvoaid/dentlink-client/pull/4812) 병합 확인:** `feature/DL-16387-stage-offices-20261030 → stage`, 6파일(+375/-14). GitHub에서 **2026-10-30 18:22:03 KST MERGED**, merge commit `6a15b0733d2a93bb836ee6748adf0aae792131b2`를 확인했고 현재 원격 stage와 같다. 원본 로컬/원격 `407798e712dd8d01389ae6664256c0551f4dac2a` 및 전달 원격 `3617d914654863776af4f3a1b8533f02e944bd0d`도 재확인했다. PR 생성 당시 diff/전체 tree 검증은 위 기록대로이며 이번 종료에서 테스트를 새로 돌린 것은 아니다. 에이전트는 병합·배포·Jira 댓글/상태 변경을 하지 않았고, CodeRabbit 전체 리뷰나 CI 최종 통과를 주장하지 않는다.
- **검증:** 원본 및 최종 전달본 정상 commit/push hooks 통과. Clinic/Lab/Admin 타입, 전체 lint 오류0·기존 경고226/184/393, DLOS guard60/60 및 guard tests9, configs21·hooks32 테스트와 기존 coverage 기준 비교 통과. 변경 ESLint/Prettier/diff 검사 통과. 실제 wrapper/query/Baby 폼/DLOS Select를 사용하는 외부 로컬 합성 검증 각각7/7: 기공소 선행조건, 신규 GET·labId·캐시 분리, 변경 시 취소/늦은 응답 제외·선택 초기화, id/name 선택과 주문/payload 연결, 빈 목록, 오류/재시도. HTTP adapter·폼 외곽·기공소 입력·생성 mutation은 대역이며 실제 서비스/브라우저 QA 완료가 아니다.
- **E2E 영향:** 스킬에 따른 독립 검토와 최종 전달 checkout 근거 재확인으로 `NO_IMPACT`; 기존 E2E의 Lab shipping 및 Admin 로그인/결제/직원정리 경로에 영향 없음. 가드 기록 `a7450f26252a8e857c9927dbb5c7c6f005e5831d` 및 PR 직전 검사 통과. 실제 브라우저 E2E·인증된 업무 조회·생성/수정 요청은 수행하지 않았다. 초기에 STG Swagger에서 신규 경로 부재를 관찰했지만, 사용자 후속 지시로 STG 백엔드 배포 확인/감시는 이번 작업에서 제외했으며 요청 실패로 단정하지 않는다.
- **정리/재개점:** 검증용 임시 worktree와 설치 의존성은 clean·원격 보존 확인 후 제거했다. 기본 checkout `feature/DL-17125@e8e15ed66629f3aa389e484215116ed90fa21f13` 및 다른 작업 worktree는 보존했다. 원본과 병합된 전달 브랜치는 유지한다. 이번 요청에서는 추가 브랜치 삭제를 하지 않았다. 증거/로컬 harness/log는 `/Users/parkjongsun/.local/share/codex-closeout/20261030-lbx-shippable-offices/`에 보존했고 harness 경로는 제거된 임시 checkout을 가리키므로 재실행 때 경로를 갱신해야 한다. 이번 종료에서도 기본 checkout이 위 SHA·clean이고 LBX 임시 worktree가 없는 상태임을 확인했다. 다음 시작점은 사용자 후속 요청이며 원본·환경 최신 refs부터 갱신한다. 배포 결과 확인을 요청받으면 #4812의 stage SHA에 대응하는 workflow를 확인한다. 현재 stage 병합 및 사용자 보고 배포 중을 배포 성공으로 기록하지 않는다. 운영 릴리스 홀드는 유지한다.

## 이전 체크포인트 — 2026-10-30 v1.91.0 위 LBX 재반영 / 배포 시작 확인·정리 완료·대기

- **사용자 확인 및 마감:** 사용자가 새 어드민 배포가 진행 중임을 직접 확인했고, 기존 어드민 배포 취소 완료 후 LBX만 PR #4811로 **스쿼시 머지**했다는 순서를 확인했다. 이어 정리 후 대기를 지시했다. 이번 요청 처리는 완료로 마감하며 추가 배포 결과 조회·감시·QA·Git/PR 변경은 시작하지 않는다. 최종 배포 성공·화면/API QA는 아래의 미확인 상태를 유지하고, 추후 명시적으로 재개하면 해당 run과 최신 refs부터 확인한다.

- 메인세션에서 stage를 최신 master로 재생성하고 release/v1.91.0 → stage [PR #4810](https://github.com/Innvoaid/dentlink-client/pull/4810)을 준비했다. 사용자가 16:41:47 KST 병합한 stage는 `4fc1d2f75ecb7cf0f50d1e7585199e48a3044184`이며, 이 초기화로 앞선 LBX #4804는 제외된 상태였다.
- 사용자가 **진행 중인 어드민 배포만 중지 → LBX만 stage에 재추가 → 그 코드로 어드민 배포**를 명시했다. 이번 추가 지시에 따라 메인세션이 병합·배포 시작까지 수행했다. 이전 Admin [run 41021662707](https://github.com/Innvoaid/dentlink-client/actions/runs/41021662707)은 취소 요청 후 `completed/cancelled`를 확인했다. Clinic/Lab 실행은 취소하거나 다시 실행하지 않았다.
- [PR #4811](https://github.com/Innvoaid/dentlink-client/pull/4811), **feature/DL-16387 → stage**, 19파일(+1518/-28)을 생성·첨부하고 guard/add-reviews 성공, CodeRabbit 상태 success, MERGEABLE/CLEAN 및 정확한 base/head·파일 목록을 확인한 뒤 squash 병합했다. CodeRabbit 상태만으로 정식 전체 리뷰 완료를 주장하지 않는다.
- **최종 원격 stage:** `155acfbfe3c301727c4b5c25380e6ae05e9e0b99`, tree `e30129eeaa626042cc7d1b8e6f1c1d3736892f84`. 예상 병합 tree와 정확히 같다. release `4dd8f4097bde14838c2fab5b8a706c0609d4fc84`가 조상으로 포함되며 release 변경과 LBX 19파일의 교집합은 0개다. LBX 추가 patch는 이전 #4804와 byte 단위로 동일하다.
- **배포 시작 확인:** [Admin STG run 41022675810](https://github.com/Innvoaid/dentlink-client/actions/runs/41022675810), 16:51:42 KST, stage push, head SHA `155acfbfe3c301727c4b5c25380e6ae05e9e0b99`. 최초 조회 `in_progress`. Admin 경로 변경으로 자동 시작되어 별도 dispatch는 하지 않았다. 이번 기록은 **배포 시작**이며 최종 workflow 성공·실제 서비스 반영·화면/API QA는 미확인이다. 결과 확인은 공통 15분 규칙에 따라 **17:06:42 KST 이후**, 이후 조회 간격은 3분 이상이다.
- **이번 검증:** E2E 가드 독립 재검토 `NO_IMPACT`; 새 stage의 기존 E2E·공용 픽업 소비자를 대조해 기본값·라벨·검증·제출 및 Admin 결제/직원 정리 API가 유지됨을 확인했다. 가드 marker `8dc2d530fab488cea6f58c2c25cb418a4e3834bb`와 PR 전 검사를 통과했다. 이 판정은 LBX 추가분에 한정하며 v1.91.0 자체의 `NEEDS_RUN`을 해제하지 않는다. 이전 동일 LBX patch의 타입/lint 검증은 아래 이력이며 이번 v1.91.0 통합본에서 새 전체 검사나 실제 E2E를 실행한 것은 아니다.
- **보존/다음 확인:** LBX 원본 로컬·원격 `feature/DL-16387@8a860f080fea9574c5da5db5907d513529bba7ee`, release와 master는 변경하지 않았다. 제품 기본 checkout은 다른 작업 `feature/DL-17125@e8e15ed66`·clean 그대로다. 새 worktree·제품 코드 수정·원본 신규 커밋은 없다. LBX 운영 릴리스 홀드는 유지한다. 남은 확인은 새 Admin 배포 결과와 별도 실데이터 QA이며, 배포 시작을 배포 성공으로 간주하지 않는다. 기기 한정 증거는 `/Users/parkjongsun/.local/share/codex-closeout/20261030-lbx-stage-reapply/`에 있다.

## 별도 QA 검토 — 2026-10-30 DL-17157 코드 반영 확인 / 사용자 확인 후 대기

- 사용자가 [DL-17157](https://innovaid.atlassian.net/browse/DL-17157)을 메인 전달 작업과 별도로 검토 요청하며 이전 구현 여부를 물었다. 카드의 요청은 스테이징 `/shipments`의 **LBX Mother 번호 검색 / LBX Baby만 보기** 미작동이며, 보고 시각은 2026-10-30 15:48 KST, 댓글은 0개였다. Jira 상태·댓글·제품 코드는 변경하지 않았다.
- 두 필터는 이전에 구현된 범위다. 2026-09-22 커밋 `b815f4e7c`에서 Mother 번호와 Baby 필터 위치/표시를 정리했고, 9월 최종 검토에 필터·query 검증 이력이 있다. 현재 원본 `8a860f080`과 stage `155acfbfe`의 필터·배송 목록·API wrapper·목록 query hook은 동일하며 `motherNumber`, `isConsolidated` 연결이 유지된다. 과거 검증을 이번 STG 실제 성공 증거로 사용하지 않는다.
- **첨부 로그 근거:** 15:47:19 및 15:47:23 KST에 `GET /admin/shipments?motherNumber=240843484`가 실제 전송되어 HTTP 200을 받았다. 따라서 해당 기록에서 프런트의 Mother query 누락은 아니다. 로그에 응답 본문은 없으므로 서버 필터링 결과가 맞았는지는 확정하지 못한다.
- **토글 동작:** 현재 공용 필터는 토글로 입력 state를 변경한 뒤 **Search 또는 Ctrl+Enter**로 적용한다. 첨부 로그에는 배송 목록 `/admin/shipments`에 `isConsolidated=true`를 적용한 요청이 없다. `/admin/shipments/collectible`의 같은 파라미터 요청은 픽업 모달용이므로 목록 필터 검증으로 혼동하지 않는다. 사용자가 Search를 누르지 않았다고 단정하지 않고, 토글 적용 후 요청/결과를 확인해야 한다.
- 같은 첨부 로그의 15:22:47 KST Mother 생성 요청은 `/mothers/240843484%0D/waybill`로 번호 끝에 CR 문자가 포함되어 실패했다. Mother 생성 폼은 조회 응답의 번호를 그대로 선택/전달한다. 서버 번호 데이터의 숨은 개행과 일반 숫자 검색값 불일치 가능성은 있으나, 응답/저장 데이터 미확인으로 **필터 오류의 확정 원인은 아니다**. 이번 카드의 두 필터 문제와 별도로 구분한다.
- **경계/재개:** 신규 기능 누락보다는 기존 필터의 STG 동작 QA다. 실제 STG Mother 검색 응답/데이터와 Baby 토글 후 Search 요청을 대조하면 FE/BE 원인을 더 좁힐 수 있다. 이번에는 Jira·첨부 스크린샷/로그·Git/코드만 읽었고 브라우저·업무 API·생성/수정 요청·테스트·코드 수정·PR 작업은 하지 않았다. 첨부 근거는 기기 한정 `/Users/parkjongsun/.local/share/codex-closeout/20261030-dl17157-review/`에 있다. 원본과 메인 작업 checkout `feature/DL-17125`를 보존했다.
- **사용자 최종 확인·마감:** 사용자는 두 필터의 코드/API 연결 누락이 없고 stage 브랜치에 반영되어 있다는 설명을 확인한 뒤, 코드가 반영된 상태라면 추가 작업 없이 대기하도록 지시했다. 이어 메모리/정리를 요청했다. 검토 요청은 이 확인 범위로 마감하며, 실제 스테이징 필터링 성공이나 QA 카드 해결 완료로 확대하지 않는다. Jira 상태·댓글은 그대로 유지하고 추가 재현·API 조회·백엔드 원인 조사·구현·배포 감시는 새 요청 전까지 시작하지 않는다.
- **종료 재확인:** 로컬·원격 원본은 `8a860f080fea9574c5da5db5907d513529bba7ee`, 원격 stage는 `155acfbfe3c301727c4b5c25380e6ae05e9e0b99`로 유지된다. 이번 검토가 만든 제품 변경·브랜치·worktree·실행 서버는 없으며 다른 작업 checkout도 clean 상태다. 별도로 삭제할 작업 산출물은 없고 검토 첨부 근거는 로컬에 보존한다. 다음 시작점은 사용자의 후속 QA/수정 요청이다.

## 이전 체크포인트 — 2026-10-30 오전 stage 병합 완료 / 원본 보존

- 사용자가 LBX 스테이징 반영을 요청하면서, 필요하면 별도 전달 브랜치를 만들고 필요 없으면 직접 PR을 생성하도록 승인했다. **PR 머지는 사용자가 직접 한다.** 운영 릴리스 홀드는 유지한다.
- 라이브 원본 `feature/DL-16387`은 로컬·원격 모두 `8a860f080fea9574c5da5db5907d513529bba7ee`다. 최신 `origin/master / 57bb759ca08e3752140ceffdae2a5421934ec242`와 `origin/stage / b3dedd8482283635880a1000c1aaa24bf35349d4`는 전체 코드 tree가 동일했다. 공통 기반 `c597f1fb3` 이후 stage 변경 129파일과 LBX 변경 19파일의 교집합은 0개이며, 병합 충돌과 추가 호환 수정이 없다.
- 이번에는 사용자가 허용한 직접 PR 방식을 선택했다. [PR #4804](https://github.com/Innvoaid/dentlink-client/pull/4804), **`feature/DL-16387` → `stage`**, 제목 `[DL-16387] LBX 배송 기능 스테이징 반영`, 생성 시 OPEN·일반 PR·MERGEABLE을 확인했다. LBX 2커밋·19파일(+1518/-28)만 포함한다. 별도 전달 브랜치와 제품 신규 커밋은 만들지 않았고 원본을 변경·삭제하지 않았다. 원본은 master의 최신 이력을 아직 흡수하지 않았지만, stage 병합 결과에는 최신 master 코드와 LBX 변경이 함께 보존된다.
- **사용자 병합 후 확인:** GitHub에서 PR #4804가 **2026-10-30 10:55:21 KST MERGED**임을 확인했다. merge commit은 `dcc32cd5dc73cc32c8118ce5bf8729f0b4c7c9ba`이며 현재 원격 stage와 같다. 원본 `feature/DL-16387`은 로컬·원격 모두 기존 `8a860f080fea9574c5da5db5907d513529bba7ee`로 유지됨을 재확인했다. 사용자는 **스테이징 배포 중**이라고 전달하고 메모리 저장 후 대기를 요청했다. 배포 완료·workflow 성공·실제 화면/API QA는 이번 종료에서 확인하지 않았으며 완료로 기록하지 않는다.
- 원본 유지 요구를 PR 본문에 명시했고 저장소 `delete_branch_on_merge=false`도 확인했다. 이번 직접 PR 허용은 호환 수정이 필요 없는 이번 전달의 판단이며, 기능 수정은 원본 먼저, 환경별 호환 변경은 별도 전달 브랜치에서 처리하는 기존 원칙을 폐기하지 않는다.
- **검증:** stage에 LBX patch를 적용한 임시 detached checkout의 tree가 `git merge-tree` 결과 `e8a5f0faeaf9912d7daf5e9f7fbfb7d96e04909c`와 정확히 같았다. 이 최종 병합 코드에서 Clinic/Lab/Admin 타입 검사, Admin 전체 lint(오류0·기존 경고393), DLOS guard60/60, 변경 공용8파일 ESLint(오류0·기존 경고2), 변경19파일 Prettier·diff 검사를 통과했다. 공용 ESLint CLI의 기존 Storybook 중복 plugin 해석 충돌은 동일 설치 plugin을 주입해 검사했으며 저장소 설정·규칙은 바꾸지 않았다.
- **E2E 영향 가드:** 독립 정적 검토 `NO_IMPACT`. 공용 pickup의 기존 기본값·라벨·검증·제출 경로와 Admin 결제/직원정리 API 접점이 유지됨을 실제 E2E helper와 대조했다. 가드 기록과 PR 생성 직전 검사를 통과했다. E2E 코드 수정·브라우저 실행·실제 업무 API 요청은 없으며 스테이징 화면/실데이터 QA 완료를 뜻하지 않는다.
- **정리:** 제품 기본 checkout은 clean `master / 57bb759ca`를 유지했다. 검증용 임시 checkout은 patch/tree 일치와 사용자 추가 변경 없음 확인 후 제거했다. 다른 feature worktree는 건드리지 않았다. 기기 한정 근거는 `/Users/parkjongsun/.local/share/codex-closeout/20261030-lbx-stage-pr/`의 `state.json`, `lbx.patch`, `e2e-guard-result.json`, PR 본문과 검사 로그에 있다.
- **남은 일/재개:** 현재 원본을 보존하고 대기한다. 스테이징 배포 완료와 실제 LBX 목록·상세·세 모달 조회/UI QA는 아직 별도 확인 대상이다. 에이전트는 배포 완료 감시·CodeRabbit/CI 조회·추가 테스트나 구현을 자동으로 시작하지 않는다. 이후 사용자가 요청하면 최신 refs와 배포 상태를 확인해 재개하며, 운영 릴리스 홀드와 테스트 중 실제 생성·수정 요청 금지 기준을 유지한다.

## 이전 체크포인트 — 2026-10-26 문서 표시명 develop 병합·사용자 배포 완료 / 원본 보존·대기

### 최신 수정·전달 상태

- [DL-16279 댓글 44647](https://innovaid.atlassian.net/browse/DL-16279?focusedCommentId=44647)의 문서 표시명 요청을 확인하고 사용자가 진행을 승인했다. 배송 상세 **LBX Mother 문서**의 `COURIER_INVOICE`를 `Mother invoice`, `COURIER_LABEL`을 `Mother Label`, `PACKING_LIST`를 `packing list`로 수정했다. 내부 `invoice`·`declaration`, URL·파일명·권한·다운로드 동작·fallback은 유지한다. 일반 배송 문서 영역은 변경하지 않았다.
- **원본 반영 완료:** `feature/DL-16387 / 8a860f080fea9574c5da5db5907d513529bba7ee`, `fix: LBX Mother 문서 표시명 구분`. 기존 `f389c13cf` 위에 1파일·3줄만 수정해 정상 커밋·push했고 로컬/원격 일치를 확인했다. 원본은 계속 master `c597f1fb3`를 기반으로 LBX 변경을 유지하며 develop을 역병합하지 않았다.
- **개발 전달:** 원본 새 커밋에서 `feature/DL-16387-develop-documents-20261026`을 만들고 develop `2b79d9198`을 병합했다. 이전 표시명 3줄 충돌은 새 표기를 유지해 해결했다. 전달 HEAD `703e422d26f44bf88be57ff1b66723066eae83c7`의 부모는 원본 `8a860f080`과 develop `2b79d9198`이다. [PR #4787](https://github.com/Innvoaid/dentlink-client/pull/4787), 제목 `[DL-16387] LBX Mother 문서 표시명 수정`, base `develop`, diff는 **1파일 +3/-3**, 원본 수정 patch와 완전히 같다. 에이전트는 당시 요청대로 PR 생성에서 멈췄다.
- **사용자 병합·배포 후 종료:** 사용자가 원본 수정과 별도 전달 방식이 의도에 맞음을 확인하고 **머지 및 개발서버 배포 완료**를 전달했다. GitHub에서 **2026-10-26 18:15:37 KST MERGED**, merge `8e40e9cb6487e0b983065c0bd4a250a6d1293bd5`를 확인했고 종료 조회 시 원격 develop과 같았다. 병합 전체 tree `2856ac21b97971e59a12309cde3cc0b0f5fba9e5`는 검증한 전달본과 동일하다. 원격 원본 `8a860f080`과 master `c597f1fb3`는 유지됐다. 배포 완료는 사용자 전달 기준이며 에이전트가 workflow·실제 화면/API QA를 별도로 확인한 것은 아니다.
- **검증:** 원본·전달본 모두 정상 pre-commit의 Clinic/Lab/Admin 타입 검사, 정상 pre-push의 lint(오류0·기존 경고226/184/393), DLOS guard60/60·가드 테스트9개, shared configs21개·hooks32개와 기존 2026-04-23 coverage baseline 비교를 통과했다. 변경 파일 ESLint·Prettier·diff 검사도 통과했다. 별도 테스트 코드는 추가하지 않았다.
- **E2E 영향 가드:** 독립 정적 검토 `NO_IMPACT`. 기존 배송 E2E는 Lab shipping/pickup 흐름이며 Admin Mother 문서 표시명에 의존하지 않고, 결제 E2E의 Admin 접점도 결제 API다. 최종 전달 patch를 대조한 후 가드 기록과 PR 생성 직전 검사까지 통과했다. 원본/전달 ref에 가드 스크립트가 없어서 기본 checkout의 현재 가드 스크립트를 절대 경로로 실행했으며, 가드 파일을 제품 변경에 추가하지 않았다. 실제 E2E·업무 API 요청·브라우저 QA는 수행하지 않았다.
- **종료 경계:** 사용자 요청에 따라 정리·메모리 저장 후 대기한다. 에이전트는 추가 구현·CodeRabbit 처리·CI/배포 모니터링·실제 업무 요청을 시작하지 않는다. 운영 릴리스 홀드는 유지하며 개발서버 반영을 운영 릴리스 승인으로 해석하지 않는다.
- **정리/다음 시작점:** 임시 worktree와 의존성은 이미 제거했다. 병합 전체 tree 일치·열린 PR 없음·worktree 미점유·원격 보존을 확인하고 `delivery-703e422d2.bundle` 전체 백업을 생성·검증한 뒤, 사용 완료된 **로컬** 전달 브랜치만 삭제했다. 원본 `feature/DL-16387 / 8a860f080`은 로컬·원격 모두 유지하고 원격 전달 브랜치·PR 이력도 보존했다. 기본 checkout의 다른 작업 `feature/DL-17011 / 9dcb644d5`와 기존 detached worktree는 그대로다. 기기 한정 증거는 `/Users/parkjongsun/.local/share/codex-closeout/20261026-lbx-document-labels/`의 `state.json`, bundle, `final.patch`, `e2e-guard-result.json`, commit/push 로그와 PR 본문이다. 다음 사용자 요청 때 최신 master와 원본을 확인하고 원본에서 수정한 뒤 필요한 테스트 환경에 별도 전달한다.

### 계속 유지할 기준

- **원본 `feature/DL-16387`은 최신 master의 코드를 따라가되 LBX 작업 코드를 살려 유지한다.** 특정 시점의 master에 동결하거나 master로 덮어써 LBX 변경을 지우는 것이 목적이 아니다. 재개 시 최신 원격 master와 원본을 비교해 master의 공통 변경을 보존하고, 실제 LBX 변경만 남는지 확인하며 필요한 호환 조정을 한다. 이 기준은 무단 force-push나 자동 동기화·배포 승인이 아니다.
- LBX 코드는 필요하므로 원본을 계속 보존하지만 **운영 배포는 홀드이며 release에 넣지 않는다.** 테스트가 필요할 때만 `develop` 또는 `stage`에 별도로 반영한다. 테스트 환경 반영·테스트 완료와 운영 릴리스 승인을 구분한다.
- **사용자가 재확인한 순서:** 기능 수정은 먼저 원본에 반영·검증·커밋·push하고, 그 원본에서 별도 개발/스테이징 전달 브랜치를 만들어 해당 환경의 충돌·호환 조정과 PR을 처리한다. develop/stage의 다른 기능을 원본에 역병합하지 않는다. 앞선 #4786의 원본 → develop 직접 PR은 당시 이력이고, #4787에서 사용한 **원본 수정 → 별도 전달 브랜치 → 테스트 환경 반영**이 사용자가 확인한 의도다. 원본은 계속 보존한다. 저장소 자동 브랜치 삭제 설정도 꺼져 있음을 확인했다.

### 앞선 develop 전달 #4786과 확인 범위

- 사용자가 만든 [PR #4786](https://github.com/Innvoaid/dentlink-client/pull/4786)을 검토했다. head `feature/DL-16387 / f389c13cf`, base `develop / d19d3e217`이며 실제 patch는 master 대비 LBX **19파일(+1518/-28)**과 동일했다. 커밋 목록의 master 병합 커밋은 공통 조상과 파일 내용이 같아 별도 릴리스 코드를 추가하지 않는다. develop 고유 변경 60파일과 LBX 변경 파일은 겹치지 않아 기존 develop 기능을 보존한다.
- **2026-10-26 15:04:34 KST 사용자/팀 병합 완료**를 GitHub에서 확인했다. merge commit은 **`2b79d9198fa9569c0936df7c3b55d3468cf4f5a6`**이며 이번 종료 확인 시 원격 develop과 같다. 원격 원본은 `f389c13cf`, master는 `c597f1fb3` 그대로다. 에이전트가 PR을 생성·병합하거나 배포를 실행한 것은 아니다.
- 병합 전 Admin DLOS Guard와 Auto Assign은 성공했고 충돌이 없었다. CodeRabbit의 success는 **develop 자동 리뷰 비활성화에 따른 Review skipped**이므로 실제 CodeRabbit 검토 완료로 해석하지 않는다.
- 사용자는 **머지 및 배포되도록 했음**을 알리고 메모리 정리 후 대기를 지시했다. develop의 Admin 변경 push는 개발 배포 workflow 대상이다. 이번 종료에서는 배포 run을 조회하지 않았으며 **배포 최종 성공·실제 개발서버 화면/API QA는 미확인**으로 남긴다. 배포 감시·추가 테스트·생성/수정 요청을 시작하지 않는다.
- **현재 대기.** 다음 사용자 요청 때 이 정본과 실제 Git/API 상태를 갱신하고 원본에서 이어간다. 테스트 환경 배포가 필요하면 해당 환경과 최종 diff를 확인하며, 운영 전달은 별도 재개 지시를 따른다. 개발서버 배포 후 검증 요청이 오면 workflow 완료와 실제 화면·조회 QA를 구분해서 확인한다.

### 같은 날 완료한 최신 master 기반 원본 재구성

- 사용자가 로컬 `feature/DL-16387`을 **지금 최신 원격 master에서 다시 만들고 필요한 LBX 변경만 준비**하도록 명시했다. 앞선 '원본 보존 후 재개 시 준비' 단계를 이번 요청으로 완료했다. 기본 저장소에서 master pull/fetch 후 `c597f1fb3e7f5c03a76237926c3effad5bb84983`를 기준으로 같은 로컬 브랜치를 재구성했다.
- **재구성 당시 로컬·원격 HEAD:** `f389c13cfbe497e0b864aa9399efafd9ecae305d`, `chore: 최신 마스터 기준으로 LBX 작업 재구성`. 부모는 위 master이며 master 대비 1커밋·19파일(+1518/-28)이다. 원격 재조회에서 master `c597f1fb3`, LBX `f389c13cf`, 로컬/원격 차이 0/0을 확인했다. 사용자의 목적은 **최신 master 위에 실제 LBX 작업 변경만 남기는 것**이며 이 상태로 원격까지 반영했다. 이후 표시명 수정으로 원본 HEAD는 위 `8a860f080`으로 진행했다.
- **선별 범위:** 기존 개발서버 전달본 `9f0479318`의 DLOS 대응 Baby/Mother/Pickup 폼, 조회/제출 연결, 배송 목록·상세·필터, order/shipment wrapper·도메인 타입과 필요한 선택적 공통 props만 가져왔다. 최신 `COURIER_LABEL` 계약을 기존 label 표시와 연결했다. master에 이미 있는 generated Admin/API 계약, DLDS/DLOS 패키지, 구형 공통 Dropdown/hook, package/lock/env는 덮어쓰지 않았다. 기존 Lab 번역 key·문구·사용 경로는 그대로여서 번역/시트 쓰기는 없었다.
- **검증:** Clinic·Lab·Admin typecheck와 정상 pre-commit hook, DLOS guard60/60, 변경19파일 ESLint 오류0/경고7, Prettier·diff 검사 통과. ESLint CLI의 기존 Storybook/react-hooks 중복 plugin 경로 충돌은 같은 설치 plugin을 preload하는 검사 실행으로 해결했으며 저장소 설정·룰은 바꾸지 않았다. 변경된 DatePicker의 기존 불필요한 string 타입 주석3개는 제거했다.
- **합성 통합9/9:** 현재 query/form과 DLOS Select를 사용해 주문 전체 페이지·중복제거·오류, 픽업 조회 선행 조건·페이지 추가·기공소 전환 시 취소/늦은 응답 제외, Mother 선택/제출, Baby/Pickup 초기 제출 차단을 확인했다. API·DataForm 외곽·기공소 선택·공용 픽업 입력은 대역이므로 실제 API·전체 입력·브라우저 QA 증거가 아니다. 실제 업무 요청·새 배포는 없다.
- **원격 교체:** 처음에는 로컬만 준비되어 원격이 옛 `b69dd84b6d2590449c2f6887330b4e8285b2ab63`에 남아 있었다. 사용자가 이를 확인한 뒤 **원격을 삭제하고 같은 이름으로 다시 올리도록 명시 승인**했다. 기존 full bundle·열린 PR 없음·배포 workflow 트리거 제외를 확인하고, 옛 SHA를 지정한 lease로 원격을 삭제한 다음 원격 부재를 조건으로 새 `f389c13cf`를 같은 `feature/DL-16387`에 push했다. 로컬 upstream도 새 `origin/feature/DL-16387`로 연결했다. 다른 기기의 옛 로컬 브랜치를 새 원격에 일반 pull해 다시 섞지 말고, 로컬 고유 작업 유무 확인 후 새 원격 기준으로 복구한다.
- **push 검증:** 정확한 LBX 커밋의 임시 detached worktree에서 정상 pre-push 검사를 통과했다. Clinic/Lab/Admin lint 오류0·기존 경고226/184/393, DLOS guard60/60·가드 테스트9개, shared configs21개·hooks32개 및 커버리지 비교 통과. 최초 삭제 시도는 임시 폴더의 baseline 누락으로 hook이 중단되어 원격은 그대로였다. 기존 `2026-04-23T01:36:07.538Z` baseline을 내용 변경 없이 복사한 뒤 삭제·재생성 모두 정상 hook으로 완료했다. 검사 우회나 새 기준 생성은 없었다.
- **복구/증거:** `/Users/parkjongsun/.local/share/codex-closeout/20261026-lbx-master-rebuild/`에 검증한 `original-lbx.bundle`, 초기 로컬 재구성 `manifest.json`, lint 결과와 `integration-audit/` 합성 검증9개, 원격 교체 최종 기록 `remote-replacement.json`과 `remote-*.log`를 보존했다. 옛 원본은 이 full bundle과 기존 개발 전달 원격 이력에서 복구할 수 있다. `manifest.json`의 local-only 값은 초기 준비 당시 이력이며 현재 상태는 `remote-replacement.json`을 따른다.
- **정리:** push용 임시 worktree와 설치 의존성은 제거했다. 이번 종료 시에도 기본 checkout은 다른 작업 `feature/DL-17011 / 9dcb644d5`의 clean 상태이며, 기존 detached `dentlink-client-dlds`도 보존했다. 원본 재구성·원격 재생성 당시에는 새 PR·merge·배포·실제 업무 API 요청을 수행하지 않았고, 이후 사용자가 위 #4786을 생성·병합했다.
- 아래 10/16의 원본 SHA·개발서버 전달·원본 누적 기준은 당시 이력이다. 현재는 위 10/26의 master 추종·LBX 코드 유지와 develop 테스트 전달 기준을 우선한다.

## 이전 구현 체크포인트 — 2026-10-16, 구현 완료 / 운영 배포 홀드 / 개발서버만 반영·대기

### 현재 상황 요약 — 사용자 최종 합의

LBX는 원본 `feature/DL-16387`에서 합의된 기획·백엔드 요구사항에 맞춰 구현을
완료했으나, 운영 배포가 홀드된 상태다. 2026-10-16 개발서버에서 필요해 원본을
기반으로 별도 배포용 브랜치를 만들었고, 개발서버에만 반영했다. 원본 브랜치는
계속 유지하며, 추가 요구사항도 원본에서 작업하고 필요할 때 별도 브랜치로 배포한다.
운영 반영 시에는 그때의 릴리스와 백엔드 상태에 맞춰 최종 검토 후 전달한다.
구현 완료와 실제 업무 API·화면 QA의 확인 범위는 아래 검증 기록처럼 구분한다.

### 원본·전달 브랜치 운영 기준 — 사용자 정정 우선

- 사용자의 뜻은 **기능 구현·수정을 원본 `feature/DL-16387`에서 계속 누적하고,
  개발서버 배포가 필요할 때 원본을 기반으로 별도의 전달 브랜치를 만들어 배포용으로만
  사용한다**는 것이다. 원본을 유지한다는 말을 코드 수정 금지나 브랜치 동결로 해석하지 않는다.
- 최신 develop의 DLOS 등 환경별 호환 수정은 전달 브랜치에서 처리한다. 운영 릴리스도
  그때의 기준과 필요한 호환 변경을 검토해 전달하며 develop 전체를 원본/release에 섞지 않는다.
- 이번에는 처음 develop 기준 로컬 후속 브랜치에 구현했으나 사용자가 이 기준을 정정했다.
  커밋·push·PR 생성 전이었으므로 같은 임시 작업 공간을 원본으로 전환하여 API 변경만
  적용했고, 불필요해진 로컬 `feature/DL-16387-pickup-api-20261016`은 고유 커밋 0개와
  `origin/develop` 동일 HEAD를 확인 후 제거했다. 원본에 DLOS 변경은 가져오지 않았다.

### 요청·구현·검증

- 요청은 [DL-16279 댓글 44464](https://innovaid.atlassian.net/browse/DL-16279?focusedCommentId=44464)의
  LBX 픽업 생성 대상 배송 조회 API 교체다. 운영 배포 보류 후 개발서버에만 별도로
  전달한 상황도 재확인했다. Office/Lab 앱은 이번 수정 범위가 아니다.
- DEV OpenAPI의 `GET /admin/shipments/collectible`은 필수 `labId`, 선택
  `id/officeName/isConsolidated/page/size/sort`, 페이지 응답
  `ApiPageResponseListCollectibleShipmentAdminDto`를 사용한다. API가 운송장 발급·
  픽업 미요청·출고 전인 DHL 배송을 조회하며, LBX 모달은 `labId`, `isConsolidated=true`,
  `page/size`로 요청한다. 치과명은 기존 `receiverName` 대신 `officeName`이다.
- 원본 수정 6파일: 생성 `Admin.ts/data-contracts.ts`에 해당 신규 계약만 같은 generator로
  생성해 반영하고, shipment 도메인 타입/wrapper, consolidation query, 픽업 폼의
  치과명 표시를 연결했다. 기존 원본 `ComboboxDropdown`과 페이지 추가 조회, 선택/초기화,
  빈 목록/오류 UX, 픽업 POST, 일반 배송 목록은 유지했다. queryKey를 구분하고
  AbortSignal을 wrapper까지 연결했다.
- **원본 기준 Clinic·Lab·Admin 타입 검사, 변경 파일 ESLint·Prettier·diff 검사 통과.**
  원본의 실제 ComboboxDropdown/폼/query/wrapper를 사용하고 HTTP adapter 및 폼 외곽,
  기공소·날짜 입력을 대체한 로컬 통합 검증 **8/8 통과**: 필수 기공소, GET 계약,
  페이지 추가 조회, 기공소 변경 시 이전 요청 취소/응답 제외, officeName·복수 선택,
  빈 목록/실패, 재조회 후 부적격 선택 제출 차단. 독립 코드/계약 검토 추가 지적 없음.
- 최초 develop 기반 검증도 8개와 타입/린트/DLOS guard 60/60을 통과했지만 이는
  별도 이력이다. 최종 원본에는 DLOS 의존성이나 guard를 추가하지 않았다.
  임시 검증 초기의 모듈 경로·비동기 대기를 수정했고 기존 Icon Vite 경고는 남아 있다.
- 실제 업무 GET 결과와 개발서버 화면 QA는 이번 범위에서 확인하지 않았으며,
  테스트 중 실제 백엔드 생성·수정 요청은 0건이다. 코드에서 업무 API를 막지는 않는다.

### 현재 저장 상태·다음 시작점

- 사용자가 **원본 커밋·push 후 그 원본에서 별도 개발서버 전달 브랜치를 만들어 develop
  PR을 생성**하도록 명시 승인했다. 원본 `feature/DL-16387`의 커밋은
  **`b69dd84b6d2590449c2f6887330b4e8285b2ab63`**,
  `fix: LBX 픽업 대상 배송 조회 API 변경`이며 로컬·원격이 일치한다.
- 원본의 이 커밋에서 **`feature/DL-16387-develop-pickup-20261016`**을 만들고
  당시 최신 develop `8d725079dacf4472fd272b3a2e08725bc6255af9`를 충돌 없이 병합했다.
  전달 HEAD **`9f0479318b58e1f2947765a39209ce000745ca41`**의 첫 부모는 원본
  `b69dd84b6`, 두 번째 부모는 develop `8d725079d`다. 원본에는 develop을 역병합하지 않았다.
- [PR #4709](https://github.com/Innvoaid/dentlink-client/pull/4709)는 위 전달 브랜치에서
  **develop** 대상으로 생성했고 **2026-10-16 17:19:40 KST 병합 완료**를 확인했다.
  merge commit은 `9f87150f9095f7e59ee81427a230606e56f7a84e`이며 현재 origin/develop과 같다.
  병합 결과 전체 tree는 검증한 전달본과 정확히 같고, PR의 develop 대비
  **6파일 +149/-9**로 이번 API 변경만 포함한다. 기존 #4705의 DLOS/개발서버 변경은 유지된다.
  예상 merge-tree와 실제 전달 tree `72d1d5dc2d797d93155d01fc552b3ac719ee7ede`가 같다.
- 두 브랜치 모두 정상 commit/push hooks를 통과했다. 원본 전체 lint는 기존 경고
  Clinic 223/Lab 189/Admin 410, 오류 0; configs 21개·hooks 32개 및 coverage 비교 통과.
  전달본은 타입 3앱, 기존 lint 경고 222/186/393·오류 0, DLOS guard 60/60와 guard 테스트,
  configs 21개·hooks 40개 및 같은 2026-04-23 coverage baseline 비교를 통과했다.
- 병합된 전달본에서도 실제 DLOS 픽업 폼/query/wrapper를 사용한 로컬 통합 검증
  **8/8 통과**했다. 앞선 원본 8/8과 구분하며 실제 업무 서버 요청 성공이나 브라우저 QA는 아니다.
- PR의 Auto Assign은 성공했고 CodeRabbit은 develop 설정 때문에
  **`Review skipped: reviews are disabled for this base branch`**로 success다.
  새 CodeRabbit 리뷰 통과로 보고하지 않는다. GitHub Admin DLOS Guard도 성공했고,
  PR 생성 검증 시 `OPEN / MERGEABLE / CLEAN`이었고 이후 사용자/팀이 병합했다.
- 두 브랜치의 원격 저장과 tracked clean 확인 후 임시
  `/tmp/dentlink-lbx-pickup-api-20261016` worktree를 제거했다. 테스트는
  `/tmp/lbx-pickup-api-20261016-evidence/delivery-final/`로 복사했고 원본/전달 로그는
  `/tmp/lbx-pickup-api-20261016-{original,delivery}-*.log`에 있다. 이 자료는 기기 한정이다.
  기본 checkout은 계속 `feature/DL-16796 / 3aac1dff0005706e78015cb5f23f255712696911`,
  clean 상태이며 다른 작업의 브랜치/worktree는 변경하지 않았다.
- 사용자가 개발서버 배포를 알리고 **정리·메모리 저장 후 대기**를 지시했다.
  원본 `feature/DL-16387`을 계속 유지하며, 필요한 후속 구현을 원본에 누적하고
  개발서버 반영이 필요할 때 별도 전달 브랜치로 배포하는 기준을 다시 확인했다.
- [이번 개발서버 배포 run 38872943654](https://github.com/Innvoaid/dentlink-client/actions/runs/38872943654)의
  source는 위 merge `9f87150f9`이며 후속 상황 확인에서 **completed/success**를 직접 확인했다.
  사용자 배포 전달과 workflow 성공을 확인했으며, 실제 업무 API·화면 QA는 별도다. 이번 종료 요청으로
  추가 QA·생성/수정 요청·배포 재실행·자동 모니터링을 시작하지 않는다.
- 병합·원격 보존 확인 후 사용 완료된 **로컬** 전달 브랜치
  `feature/DL-16387-develop-20261016`과 `feature/DL-16387-develop-pickup-20261016`을
  제거했다. 원격의 `73082ae5a`·`9f0479318` 및 PR #4705/#4709 이력은 유지한다.
  #4709는 squash 병합이라 전달 commit 자체는 develop 조상이 아니지만 전체 tree가
  동일하고 remote에도 저장되어 있어 로컬 삭제 후 복구 가능함을 확인했다.
- 독립 읽기 전용 감사에서도 원본 local/remote `b69dd84b6`, clean 기본 checkout,
  LBX 임시 worktree/디렉터리 없음, 다른 작업 보존을 확인했다. 현재 추가 LBX 로컬 정리 대상 없음.
- **현재 대기 상태.** 다음 사용자 요청 시 정본과 원격을 갱신하고 원본에서 이어간다.
  원본 유지라는 말을 코드 동결로 해석하지 않는다. 운영 릴리스 전달은 별도 지시를 따른다.
- 기존 [개발서버 배포 run 38849971928](https://github.com/Innvoaid/dentlink-client/actions/runs/38849971928)은
  앞선 조회에서 **completed/success**, source `dd6388ff976928e72f0de2d8521688977db2013b`였다.
  이는 이전 #4705의 배포 성공이며 이번 신규 API 교체의 배포 성공은 아니다.

## 이전 체크포인트 — 2026-10-16, 날짜별 전달 브랜치로 develop 병합 완료

### 최신 요청과 결과

- 사용자가 오래된 개발서버 전달 브랜치를 삭제하고 원본은 보존한 채, 날짜가 있는
  별도 브랜치로 현재 `develop` 대상 PR을 생성하도록 요청했다. 이후 사용자가
  [PR #4705](https://github.com/Innvoaid/dentlink-client/pull/4705)를 직접 병합했다.
- GitHub에서 2026-10-16 13:18:44 KST `MERGED`, base `develop`, merge commit
  **`dd6388ff976928e72f0de2d8521688977db2013b`**를 확인했다. 현재 원격 develop과
  동일하며 병합 결과 전체 tree가 검증한 전달 HEAD와 정확히 같다.
- 원본 **`feature/DL-16387 / 347909945b091324e7134673525203de14e122fd`**는
  로컬·원격에 그대로 보존했다. 원본을 develop 또는 release에 직접 병합하지 않았다.
- 새 전달 브랜치는 **`feature/DL-16387-develop-20261016`**, HEAD는
  **`73082ae5ade30e1c33deb281abbe83039545ab7d`**다. 원본에서 분기하여 당시 최신
  develop `7c29721f939ccd766da88785ccc103279adee25a`를 병합했다. 커밋 제목은
  `chore: LBX 개발서버 전달 브랜치에 최신 개발 변경 반영`이며 정상 hooks로 push했다.
  현재 날짜별 전달 브랜치도 로컬·원격에 보존돼 있다.
- 이전 전달용 원격 **`feature/DL-16387-develop`은 사용자 지시로 삭제**했다.
  삭제 전 head `b95a27a36`가 기존 PR #4624의 squash `792bb396f`와 전체 tree가
  같음을 재확인했다. 이 옛 이름을 재사용하지 않는다. PR #4624의 병합 이력은 남아 있다.

### 현재 develop 호환 수정과 검증

- 충돌 파일은 기공소 검색, 배송 목록, API 생성 타입 3개였다. 최신 develop의
  Autocomplete/기공소 필터와 최신 Mother 문서 enum(`STATEMENT_OF_REASON` 포함)을
  보존했다. 문서 타입 enum 확장은 최신 develop에서 이미 제공하던 계약이며
  기존 합의에서 제외한 사유서 신규 기능을 이번에 추가한 것이 아니다.
- develop의 Admin DLOS 전환에 맞춰 LBX 폼의 Select/복수 선택·Typography·Button과
  Modal을 맞췄다. 원래 기능·문구·선행 조건·빈 목록 안내·초기화·조회/제출 차단을
  유지하고 메뉴가 비활성화될 때 닫히도록 제어했다. 기공소 검색의 라벨 숨김·Escape
  처리와 문서 링크의 현재 DLOS Button API를 맞췄다. DLOS baseline을 늘리지 않았다.
- 변경은 **전달 브랜치와 develop에만** 있다. 원본 `347909945`에 이 호환 수정을
  역반영하지 않았다. 이후 운영 릴리스 준비 시 원본만 그대로 전달하거나 develop
  전달 브랜치 전체를 다른 release에 병합하지 말고, 그때의 기준과 필요한 변경을 검토한다.
- Clinic·Lab·Admin 타입 검사와 정상 commit/push hooks 통과. 앱 lint는 기존 경고
  222/186/393개, 오류 0. Admin DLOS guard 60/60, guard 테스트, shared configs
  21개·hooks 40개 테스트 및 기존 coverage baseline 비교 통과.
- 로컬 jsdom 컴포넌트 통합 검증 **7/7 통과**: Baby 초기 선행 조건 및 Mother 빈 목록,
  Lab→Office→복수 주문→선택 초기화, Mother 선택 후 제출 활성화/메뉴 Escape,
  Pickup 초기 제출 차단/연락처 조기 오류 없음, 메뉴 비활성화/재활성화, 기공소 검색
  라벨·Escape를 확인했다. 실제 DLOS와 폼을 사용하되 조회 응답·DataForm 외곽은 대역이다.
  브라우저 전체 UI QA나 실제 백엔드 성공 증거가 아니며 실제 서버 업무 요청은 보내지 않았다.
- PR의 Admin DLOS Guard·Auto Assign 성공. **CodeRabbit은 develop 대상 자동 리뷰가
  비활성화돼 `Review skipped: reviews are disabled for this base branch`**로 success였다.
  실제 새 CodeRabbit 검토를 완료한 것으로 해석하지 않는다. 조회 당시 리뷰 스레드는 0개다.
- 초기 타입 검사는 새 checkout의 자동 생성 `next-env.d.ts` 부재로 실패했다.
  각 앱의 공식 `next typegen` 후 정상 hooks를 통과했으며 제품 소스 우회나 hook 생략은 없다.
  임시 테스트 초기 로더/대역 key 문제도 수정 후 최종 7개를 실행했다. 기존 Icon의
  Vite 동적 import 경고는 남았으며 최종 React 중복 key 경고는 없었다.

### 배포 경계·정리·다음 시작점

- **사용자 최종 합의(2026-10-16): 이번 develop 반영 작업은 완료하고 대기한다.**
  사용자가 배포가 진행 중임을 확인했다. 배포 후 실제 개발서버 화면 확인은 남아 있으며,
  배포 완료·QA 통과로 기록하지 않는다. 이번 메모리 요청으로 추가 확인이나 구현을 시작하지 않는다.
- **향후 릴리스 전달 기준:** 사용자가 필요한 시점에 릴리스 반영을 요청하면 원본
  `feature/DL-16387`을 기준으로 그때의 릴리스 코드·API 계약을 비교한다. 이번 날짜별
  전달 브랜치의 DLOS/최신 develop 호환 수정도 검토해 필요한 변경을 반영하고,
  충돌·최종 diff·타입·관련 회귀를 확인한 뒤 해당 릴리스 대상으로 전달한다.
  원본 브랜치를 무검토로 직접 병합하거나 develop 전달 브랜치 전체를 release에
  일괄 병합하지 않는다. 향후 release 대상과 PR/병합/배포 실행은 그때의 지시를 따른다.
- 병합 후 자동 실행된 [Admin 개발서버 배포 run](https://github.com/Innvoaid/dentlink-client/actions/runs/38849971928)은
  종료 확인 시 **`in_progress`**다. 직접 배포를 실행하거나 성공 완료·실제 화면을 확인한 것은 아니다.
- 이번 승인으로 개발서버 전달을 진행했지만, 과거 백엔드 문제의 해결 여부·새 API
  계약·실제 생성/배송사 접수 성공과 운영 release 배포는 별도 확인이 필요하다.
  기존 #4623은 미병합 종료 상태를 유지한다. 테스트를 위한 실제 생성·수정 요청 금지도 유지한다.
- 기본 checkout이 다른 작업 `feature/DL-16796 / 3aac1dff0`이라 그대로 두고,
  임시 `/tmp/dentlink-lbx-develop-20261016` worktree에서만 작업했다. 앱 worktree
  도구가 `Not a git repository`를 반환해 수동 Git worktree를 사용했다. push·병합
  보존 확인 후 필요한 테스트 자료를 밖으로 복사하고 임시 worktree/의존성을 제거했다.
  원래 checkout은 branch·HEAD 그대로 clean이며 다른 작업 worktree는 변경하지 않았다.
- 기기 한정 자료: `/tmp/lbx-develop-20261016-tests/`의 최종 결과·테스트 대역,
  `/tmp/lbx-develop-20261016-{commit,push,lint}.log` 등. 이 원본들은 Git으로 이동하지
  않으며 영구 복구를 보장하지 않는다. 재개 시 아래의 기기 준비 조건을 적용하고
  이 체크포인트의 검증 요약·커밋·PR을 근거로 삼는다.
- 다음 시작점: 사용자 요청에 따라 위 배포 run의 완료와 실제 개발서버 조회/화면을
  확인한다. PR 병합과 배포·QA 성공을 구분한다. 추가 구현/운영 릴리스/실제 생성 검증은
  별도 지시를 따른다. 현재 추가 자동 감시는 예약하지 않고 대기한다.

## 이전 체크포인트 — 2026-09-29, 백엔드 문제로 보류 유지 / 다른 기기 인수인계

### 현재 목적·상태·승인 경계

- 목적은 기존 Admin 배송 목록·상세에 LBX 정보를 표시하고 LBX Baby 생성,
  LBX Mother 생성, LBX 픽업생성 모달을 제공하는 것이다. 별도 신규 페이지나
  Lab/Clinic/네이티브 앱 기능 추가는 범위가 아니다. 요구사항은 사용자 최신 합의,
  Jira DL-16387 텍스트, 참고 화면 순으로 해석한다.
- **현재는 백엔드 문제로 배포 보류·사용자 재개 지시 대기 상태다.** 구현과 앞선
  프론트 검토는 저장됐지만 제품 업무를 진행 중이거나 배포 가능한 상태로 보고하지 않는다.
  백엔드 문제의 구체적 원인, 해결 여부, 변경된 계약, 다음 배포 대상은 아직 미확정이다.
- 이번 요청은 다른 기기에서도 이 상태를 복구할 수 있도록 이 개인 정본만 갱신하고
  commit/push하는 것이다. 제품 수정·Git 변경, PR/Jira 변경, 구현·빌드·테스트·배포를
  재개하지 않는다. 기존 세션과 제품 branch/worktree를 유지한다.
- 제품의 조회·생성·수정 코드는 실제 API에 정상 연결돼 있다. 제한은 **테스트를 위한
  실제 서버 생성·수정 요청 금지**이며 제품 API를 막거나 성공 응답을 임시 처리하라는
  뜻이 아니다. 실제 생성/배송사 접수 검증은 별도 사용자 지시 없이는 실행하지 않는다.

### 2026-09-29 읽기 전용으로 재확인한 저장 상태

| 항목 | 확인 결과 |
| --- | --- |
| 제품 저장소 | `https://github.com/Innvoaid/dentlink-client` |
| 보존한 작업 브랜치 | `feature/DL-16387` |
| 로컬·원격 HEAD | `347909945b091324e7134673525203de14e122fd` 일치 |
| 이 기기의 제품 checkout | `/Users/parkjongsun/Repository/dentlink-client`, tracked/untracked 변경 없음 |
| LBX 전용 추가 worktree | 없음. 다른 기능의 `dentlink-client-dlds`는 LBX 복구/정리 대상이 아님 |
| 릴리스 전달 PR | [#4623](https://github.com/Innvoaid/dentlink-client/pull/4623): `CLOSED`, `mergedAt=null`, base `release/v1.87.0` |
| 기존 개발서버 전달 PR | [#4624](https://github.com/Innvoaid/dentlink-client/pull/4624): 2026-09-22 MERGED, head `b95a27a36`. 이후 최종 LBX 수정본 전체가 develop에 있다는 증거는 아님 |
| 개인 정본 저장소 | `https://github.com/jongsunP/codex-personal-context`, 이 파일 `projects/dentlink-client-lbx.md` |

- 원격 ref와 PR 상태만 조회했다. 제품 fetch/pull/checkout을 수행한 것은 아니다.
  원격 feature와 로컬 HEAD의 직접 비교로 보존을 확인했으며 별도 미커밋 제품 작업은 없다.
- **릴리스 기준은 전날 이후 변경됐다.** 이번 조회의 원격 `release/v1.87.0`은
  `8a612494737db71c93e1e25a9cd8e3a9c337f2e8`, `master`는
  `9bed1f7bd753e229478302413c0ec9a7e7a11dc2`다. LBX에 반영했던 `c07fc181a`는
  2026-09-28 당시 기준이며 현재 기준이 아니다. 당시의 충돌 해결/`MERGEABLE` 판정을
  재사용하지 않는다. 다음 전달 대상과 반영 방법은 재개 때 확인한다.
- PR #4623의 미병합 종료와 #4624의 과거 develop 병합을 구분한다. 이번 조회에서
  운영/개발 서버 배포 성공이나 실제 서비스 화면을 확인하지 않았다.

### 과거 검증과 현재 남아 있는 증거

- 아래 2026-09-28 기록의 DEV 조회, UI 37개+후속 2개, 타입/정상 hooks,
  충돌 반영 후 목록 4개 검증은 **각 기록에 적힌 당시 커밋과 환경의 완료 이력**이다.
  이번에 다시 실행하거나 백엔드 문제 해결을 입증한 것이 아니다.
- 최신 보존 커밋 `347909945`의 CodeRabbit은 중단 당시 `PENDING`이었다.
  당시 기존 스레드 4개 resolved와 직전 `5cab2e5ae` 검토 완료를 보존하되,
  최신 커밋의 재검토 완료로 확대하지 않는다. Vercel 차단도 2026-09-28 확인 이력이다.
- **2026-09-29 확인 결과 `/tmp/dentlink-lbx-final-review-20260928`와
  `/tmp/dentlink-lbx-conflict-review-20260928`는 현재 이 기기에 없다.** 아래의
  원본 보존·파일 경로 표현은 당시 이력이다. 이 파일에 남긴 범위·판정·커밋별 요약과
  GitHub PR 기록은 보존돼 있지만, 원본 로그·스크린샷·브라우저 fixture 스크립트를
  이 경로나 Git clone으로 되살릴 수 있다고 가정하지 않는다. 필요한 재검증 시
  검증 절차를 다시 준비하고 새 결과를 남긴다.
- 실제 서버 생성·수정과 배송사 발급/접수 성공은 검증하지 않았다. fixture 성공,
  GET 조회 성공, 로컬 운영 빌드 성공은 그 증거를 대신하지 않는다.

### 새 기기 또는 첫 대화에서 복구하는 순서

1. 먼저 `codex-personal-context`를 clone 또는 안전하게 pull하고 `BOOTSTRAP.md`,
   `SESSION_WORKFLOW.md`, 이 파일의 현재 체크포인트를 읽는다. **문서 복구 요청만으로
   보류를 해제하지 않는다.** 공통 지침의 기기 설정은 저장소의 `setup-local-codex.sh`를 따른다.
2. 구현을 재개하라는 사용자 지시가 오면 제품 저장소와 원격 `feature/DL-16387`을
   복구한다. 기존 checkout이 있으면 먼저 branch/dirty/worktree 점유를 확인해 보존하고,
   해당 브랜치를 안전하게 갱신한다. 새 기기에서는 원격 브랜치를 추적하는 checkout을
   준비한다. `347909945`는 저장 기준점이며 원격이 앞섰다면 과거 SHA로 되돌리지 않는다.
3. 개인 정본과 제품은 별도 Git 저장소다. 이 기기의 컨텍스트 폴더는
   `/Users/parkjongsun/Documents/ChatGPT/LBX 프로젝트`이며 제품 폴더가 아니다.
   `/Users/parkjongsun/Documents/ChatGPT/LBX`는 이번 확인에서 존재하지 않았다.
   옛 cwd나 task ID가 다른 기기에서도 유효하다고 가정하지 말고, 모든 명령에 실제로
   존재하는 절대 workdir을 사용한다. 기존 세션 유지가 원칙이며 복구를 이유로 중복
   작업 세션·worktree를 자동 생성하지 않는다.
4. 의존성·인증·실행 환경은 별도 준비다. 보존 브랜치의 `packageManager`는
   `pnpm@8.6.9`, 확인한 CI Node는 24다. 실제 재개 기준의 README/CI/lockfile을 확인하고
   제품 루트에서 `pnpm install --frozen-lockfile` 등 문서화된 준비를 수행한다.
   Admin의 `.env.development`, `.env.staging`, `.env.production`은 Git 추적 파일이라
   clone으로 복구되지만 로컬 전용 override·비밀 값·로그인/브라우저 세션은 별도다.
   비밀 값은 이 문서에 저장하지 않는다.
5. `node_modules`, 브라우저 설치/인증, 개발 서버, 빌드 캐시와 미추적 테스트 산출물은
   Git으로 이동하지 않는다. 화면 검증이 필요해진 뒤 기존 서버/포트를 확인하고
   제품 루트의 `pnpm dev:admin`을 사용한다(보존 브랜치 기본 Admin 포트 3002).
   과거 검토 포트 3102나 `/tmp` 스크립트가 실행 중/존재한다고 가정하지 않는다.
6. **다음 업무의 첫 단계는 백엔드 문제 해결 여부·새 계약·다음 release 대상 확인**이다.
   확정된 변경에 맞춰 보존 브랜치/API 타입을 비교한 뒤 필요한 구현·실제 조회·화면 상태
   회귀 범위를 정한다. 과거 전체 검토를 이유 없이 반복하거나 과거 성공을 새 결과로
   간주하지 않는다. PR 재개/생성·병합·배포, 실제 생성 테스트는 별도 지시 범위를 따른다.

## 이전 체크포인트 — 2026-09-28, 백엔드 문제로 이번 배포에서 LBX 제외 / PR #4623 종료

- **최신 사용자 결정: LBX 백엔드에 문제가 발생하여 이번 배포에서 제외하고 사용자가 PR을 취소했다.** GitHub에서 [PR #4623](https://github.com/Innvoaid/dentlink-client/pull/4623)의 `CLOSED`, `mergedAt=null`, 종료 시각 2026-09-28 11:35:40 KST를 확인했다. 배포 보류가 아래의 기존 준비 완료 판정보다 우선한다. 백엔드 문제의 구체적인 원인/해결 조건은 아직 전달받지 않았다.
- 이전 요청의 CodeRabbit 리뷰·충돌 처리 중 최신 결정을 받아 후속 리뷰 대기를 중단했다. 기존 `feature/DL-16387` 체크아웃과 원격 브랜치는 보존한다. 별도 worktree, develop 변경, PR 재개/병합, 배포는 하지 않았다.
- 최신 `origin/release/v1.87.0` **`c07fc181a810d6528b948d792c956fb77cb1d5b6`**을 feature 브랜치에 반영했다. 제품 HEAD는 **`347909945b091324e7134673525203de14e122fd`**, 커밋 제목은 `chore: 릴리스 변경 반영 및 LBX 타입 충돌 해결`이며 push 완료했다. 부모는 기존 feature `5cab2e5ae`와 release `c07fc181a`이다.
- 실제 충돌은 `shared/models/src/data-contracts.ts` 한 파일의 세 블록이었다. 제조 옵션의 예시 JSON은 release를 유지하고 Mother 문서의 enum과 예시는 최신 **`COURIER_INVOICE`**를 유지했다. 최종 파일은 release 버전에서 이 enum/예시 두 줄만 변경한 결과와 완전히 동일함을 대조했다. LBX 폼·조회·제출 구현은 직전 검토본과 같다.
- PR 종료 확인 전 GitHub `MERGEABLE`을 확인했다. base는 `release/v1.87.0`이며 최신 release가 feature HEAD의 조상이다. PR 설명에도 릴리스 반영과 타입 보존 내용을 추가했다. 이는 **release 변경을 feature에 반영한 것**이며 LBX PR을 release에 병합한 것이 아니다.
- Clinic·Lab·Admin 타입 검사 및 commit/push hooks 통과. 앱 lint는 기존 경고 223/189/410개, 오류 0; shared configs 21개 + hooks 32개 및 coverage check 통과. 독립 계약/코드 검토에서 추가 확정 결함은 없었다.
- release의 공용 `DataTableRow` 변경과 LBX의 교차 영향을 확인하기 위해 데스크톱·모바일 배송/픽업 목록 **4/4 fixture 회귀 검증 통과**. Mother 값/빈칸, 첫 행 초기 펼침, 다른 행 접힘/펼침, 객체형 수신인, 상세 링크·실제 화면 이동을 확인했다. 런타임/중복 key 오류 및 처리되지 않은 fixture 요청 0개. 실행 전후 HEAD와 빈 tracked diff 동일.
- 이번 회귀는 브라우저 fixture 검증이며 실제 API 조회·인증·생성·수정 요청 0건이다. 아래 이전 전체 검토의 실제 DEV 조회 및 37+2 UI 상태 검증과 구분한다. 초기 모바일 두 실패는 기존 첫 행 자동 펼침을 빠뜨린 테스트 기대값 오류였고 별도 보존 후 올바른 기대값으로 최종 4개를 재실행했다.
- CodeRabbit 마지막 확인은 최신 `347909945` 재검토 `PENDING`, 기존 전체 스레드 4개 resolved/미해결 0개다. 사용자의 배포 제외·PR 종료 결정에 따라 watcher를 종료했으며, 이 최신 커밋에 대한 CodeRabbit 완료를 주장하지 않는다. 직전 `5cab2e5ae`의 재검토 완료 기록은 아래에 유지한다.
- Vercel 최신 check는 `FAILURE`, 설명은 **`Deployment was blocked`**이다. 이전 커밋에서 확인한 Vercel 팀/작성자 접근 권한 오류 이력은 아래와 같으며, 최신 차단 원인을 별도로 확정하거나 권한/배포 설정을 바꾸지는 않았다. 충돌 해결·로컬 검증 성공과 Vercel 실패를 구분한다.
- 증거 루트: `/tmp/dentlink-lbx-conflict-review-20260928`. `SUMMARY.md`, `final-smoke/report.json`, desktop/mobile 스크린샷 4개, `commit-checks.log`, `push-checks.log`, `final-review-threads.json`에 결과를 보존했다. 검토용 3102 서버 종료 및 이번에 생성한 `admin/.next-lbx-conflict-review`만 정리했고 제품 작업 트리는 clean이다.
- 사용자 후속 정리 요청까지 처리했다. 제품 `fetch --prune` 및 현재 브랜치 `pull --ff-only` 후 `feature/DL-16387`의 로컬/원격 `347909945` 일치(ahead/behind 0/0), 미커밋 파일 없음 확인. 미병합 작업은 재개를 위해 로컬·원격 모두 보존하며 현재 체크아웃도 유지한다. LBX 검토용 서버/watcher가 없고 `.next-lbx-final`, `.next-lbx-build`, `.next-lbx-followup`, `.next-lbx-conflict-review`가 모두 정리된 것을 재확인했다. 검증 로그/스크린샷은 증거로 남겼다.
- 이미 완료된 개발서버 전달 PR #4624는 2026-09-22 병합됨을 확인했다. squash 결과 `792bb396f5d895587644117ea8cdcc45c8717f35`와 전달 브랜치 `b95a27a36830268e58d0c916e65ec337855c0d22`의 전체 트리가 동일하고 원격 `origin/feature/DL-16387-develop`에 보존된 것을 확인하여 **로컬 `feature/DL-16387-develop` 참조만 삭제**했다. 원격 브랜치/develop 환경은 변경하지 않았다. 다른 작업의 DLDS worktree/브랜치와 master도 그대로 유지한다.
- 다음 시작점: **사용자가 LBX 재개를 지시하기 전까지 보류한다.** 재개 시 백엔드 문제 해결과 변경된 계약, 새 배포 대상 브랜치를 먼저 확인하고 보존된 `feature/DL-16387`을 최신 기준에 맞춘다. 필요한 범위의 실제 조회/UI 회귀 검증 및 새 CodeRabbit 결과를 확인한다. 실제 서버 생성 검증·PR 재개/생성·병합·배포는 별도 사용자 지시를 따른다.

## 이전 체크포인트 — 2026-09-28, 배포 전 전체 검토 완료 / CodeRabbit 미해결 0

### 이번 요청의 범위와 현재 코드

- 사용자 요청: develop·미병합 여부는 논외로 두고 **합의한 전체 요구사항·UI/UX·실제 조회 흐름과 CodeRabbit/코드 전반을 배포 전에 최종 검토**한다.
- 제품은 기존 `/Users/parkjongsun/Repository/dentlink-client` 체크아웃의 `feature/DL-16387`을 사용했다. 불필요한 worktree를 추가하지 않았다.
- 릴리스 대상은 [PR #4623](https://github.com/Innvoaid/dentlink-client/pull/4623), base `release/v1.87.0`이다. develop 브랜치/PR 조작, 병합, 배포는 실행하지 않았다.
- 제품 보완 커밋 `8a5a367a2af837a9ebe1770c24fd4d0391925d22`에 이어 최종 커밋 **`5cab2e5ae20eadda5362c4cdd72ac2c650c8276b`** (`fix: 드롭다운 접근성 연결과 문서 타입 예시 정정`)을 push했다. 로컬/원격 HEAD 일치, 작업 트리 clean 확인.
- 사용자의 CodeRabbit 검토 요청에 따른 전체 처리 권한으로 유효 지적 수정·검증·commit/push·답변/resolve를 수행했다. 기존 모바일 검색 접근성 스레드 `PRRT_kwDOJnA7-86kooEC`는 처리 완료했다. **최신 `5cab2e5ae` CodeRabbit 재검토 SUCCESS, 전체 스레드 4개 모두 resolved, 미해결 0개를 최종 재조회로 확인했다.**

### 요구사항 및 발견 사항 처리

- 최신 사용자 합의 → Jira DL-16387 텍스트 → 예시 화면 순으로 28개 계약/화면 항목을 대조했다. 필수 API 미정 항목은 없다.
- 최신 개발 Swagger에서 Baby 생성 주소는 **단수 `POST /admin/shipments/consolidations/baby`**임을 확인했다. 제품 wrapper는 이미 맞게 연결되어 있었다.
- Mother 문서 enum이 `LABEL`에서 **`COURIER_INVOICE`**로 바뀌어 기존 화면에 빈 다운로드 버튼이 생길 수 있는 문제를 수정했다. 최신 타입을 동기화하고 새 값/기존 LABEL을 label로 표시하며 미지정 타입은 파일명 또는 문서 다운로드로 표시한다.
- CodeRabbit 지적: `isLabel=false`인 기공소 검색의 모바일 drawer 검색창에 접근성 이름을 전달했다. Office/주문/배송 모바일 trigger와 검색창에도 placeholder/검색 안내를 연결했다.
- 실제 재현 후 수정: 열린 드롭다운이 백그라운드 재조회로 disabled되어도 메뉴가 남는 문제, 드롭다운 Escape가 전체 생성 모달까지 닫는 문제.
- 처리 중 clear/키워드/옵션 변경을 차단하고, Tab으로 옵션 접근 및 포커스 이탈 시 닫힘을 지원했다. 기존 `useOutsideHandler` 소비자의 기본 Tab/Escape 동작은 유지했다. 회귀 테스트 8개를 추가했다.
- CodeRabbit 후속 지적 3개 중 모바일 `aria-controls` 자기 참조 제거와 DTO `@example`의 최신 enum 정합성을 수정했다. 동일 document 리스너까지 Escape를 막자는 지적은 ChartDropdown의 실제 Clinic 소비 구조와 LBX의 window 부모 Modal 리스너를 검토하고 미적용 근거를 답변했다. 전역 capture 우선 소비로 바꾸는 범위 확장은 하지 않았다.
- 독립 코드 리뷰에서 최종 diff의 추가 확정 결함은 없었다. 중간 Combobox blur containment 지적은 전체 JSX 확인 후 오판으로 정정했고 불필요한 변경을 남기지 않았다.

### 검증 증거

- **실제 DEV 조회**: 새 run의 Admin 인증으로 직접 GET 23회 및 브라우저 GET 23회 전부 HTTP 200. 인증 POST 외 업무 쓰기 요청/시도 0건.
- Mother의 Baby용 AVAILABLE+BABY_REGISTERED 및 Mother용 BABY_REGISTERED 상태 필터, 기공소→Office 16건→대상 Office의 shippable 주문 1건, `isConsolidated=true + shipperId`의 배송 1건, 배송 상세 consolidation, 기존 픽업 목록·상세를 확인했다.
- 실제 로컬 화면+DEV 데이터 확인 10개: 배송목록, Baby 의존 조회, 세 모달 초기 submit 비활성, 픽업 초기 연락처 오류 없음/기공소 조회, 배송 및 픽업 상세 등. 런타임 오류 0건.
- **UI 상태/제출 fixture**: 개발 bundle 35/35, 운영 production build의 IDS129 고정 분기 2/2, 총 **37/37 통과**. 이 전체 실행과 운영 빌드는 `8a5a367a2` 기준이며 실패/미실행 0, 전후 HEAD와 빈 tracked diff 동일. 최종 `5cab2e5ae`의 변경은 접근성 속성 1줄·DTO 예시 1줄이며 3앱 타입 검사 및 push hooks를 다시 통과했다. 후속 접근성 UI 2/2도 통과했으며 별도 `final-followup`으로 기록했다. desktop의 실제 listbox/trigger ID 연결 및 모바일 Combo·Select의 잘못된 자기참조 제거/검색·선택을 확인했다.
- 목록의 접힌 Mother/Baby 필터와 실제 query, 상세의 값 표시/빈칸/문서 링크, 3개 모달 선행 선택·로딩·빈 목록·오류·검색 결과 없음·재시도·선택 초기화·복수 선택·페이지 추가 조회, 생성 실패/재시도/성공 후 이동, 중복 제출/처리 중 닫기·clear 차단을 포함했다.
- 1440×1000 및 1366×768에서 모달/입력/제출 영역을 시각 확인했다. 390×844 모바일 emulation에서 검색 drawer의 접근성 이름/안내/선택과 viewport를 확인했다. Admin 전체 모바일 레이아웃 재설계나 모든 브라우저/OS 검증은 아니다.
- 운영 분기는 `.env.production` 및 `NEXT_PUBLIC_ENV=production`으로 **Admin production build 성공 후 next start**한 localhost에서 검증했다. 실제 운영 API는 전부 fixture 차단하여 호출하지 않았다. IDS (129) disabled 표시, 검색 요청 없음, Office/shippable/배송 query가 129를 사용하는 것 확인.
- Clinic·Lab·Admin 타입 검사 통과. 변경 파일 lint/Prettier/diff 검사 통과. commit/push hooks 정상 실행: 전체 앱 lint는 기존 경고 222/189/410개, 오류 0; shared configs 21개 + hooks 32개 테스트 및 coverage check 통과.
- 공용 UI의 일반 ESLint 명령은 기존 root/subpackage Storybook/react-hooks 중복 설정 문제로 실패한다. 제품 설정을 임의 수정하지 않고 루트 config를 명시해 변경 파일 검사를 통과했다.
- **Vercel 미리보기는 계정 권한으로 실패**한다. 최신 커밋 status의 실제 설명은 `Git author jongsunP must have access to the project on Vercel to create deployments.`이다. 로컬 Admin 운영 빌드 성공과 구분하며 권한 변경이나 별도 배포를 시도하지 않았다.

### 증거 위치와 경계

- 로컬 결과 루트: `/tmp/dentlink-lbx-final-review-20260928`.
- 계약 대조: `contracts.md`, `contract-spec.json`; 실조회: `lbx-live-1790560854011-f18a16e6/summary.json`; UI: `final-development/report.json`, `final-production/report.json`, `README.md`, `SUMMARY.md`; 운영 빌드: `admin-production-build.log`; push: `push-checks.log`.
- 초기 harness 실패(PWA 차단/Workbox 충돌, locator 및 fixture 경로 누락)와 수정 전 실제 dropdown 실패는 별도 run에 보존했다. 최종 통과와 혼합하지 않는다. 서비스워커 차단은 테스트 context에만 적용하며 제품 기능은 변경하지 않았다.
- 기존 Employer 검색은 HTTP 오류를 별도 오류문구 대신 No Result로 표시한다. 미선택/submit 차단과 다음 검색 시 복구를 확인했으며 기존 검색 UI 전반을 재설계하지 않았다.
- **실제 서버 생성·수정, 배송사 접수/발급 결과는 사용자 지시에 따라 실행하지 않았다.** 테스트의 생성 성공은 실제 거래 성공 증거가 아니다. 제품 코드는 실제 API를 그대로 호출한다.
- 검토용 dev/prod 서버를 종료하고 이번에 만든 `.next-lbx-final`/`.next-lbx-build`/`.next-lbx-followup`만 정리했다. 다른 서버·checkout은 건드리지 않았다.
- 최종 판정: 요청한 요구사항·코드·전체 UI/UX 상태·실제 조회 흐름의 배포 전 프론트 검토는 완료했으며, 검토 범위의 미해결 코드 이슈는 없다. Vercel 권한 오류와 실제 서버 생성/배송사 처리 미실행은 별도 경계로 유지한다.
- 다음 시작점: 새 API/코드 변경이 없다면 이번 검토를 근거로 사용자의 별도 배포 지시를 따른다. 실제 생성 검증은 새로운 사용자 지시가 있을 때만 실행한다. 임시 산출물과 인증 상태는 기기 간 전달되지 않으므로 위 검증 범위/커밋 기록을 정본으로 삼고 필요 시 새 run으로 재검증한다.

## 이전 체크포인트 — 2026-09-22, 릴리스·개발 대상 PR 각각 생성 / 배포 전 전체 검토 대기

- `feature/DL-16387`를 `release/v1.87.0`에 맞춰 갱신하고
  [PR #4623](https://github.com/Innvoaid/dentlink-client/pull/4623)을 열었다.
  원격과 로컬 HEAD는 `90302a9369b5a3450bf23c9af135760cfd0c7779`로 일치하며
  제품 작업 트리는 clean이다. PR은 열려 있고 병합·배포는 하지 않았다.
- 개발 서버 검증용으로 `origin/develop`에서 별도 `feature/DL-16387-develop`
  브랜치를 만들고 [PR #4624](https://github.com/Innvoaid/dentlink-client/pull/4624)를
  열었다. HEAD `b95a27a36830268e58d0c916e65ec337855c0d22`, 원격과 일치하며
  작업 트리는 clean이다. 릴리스 PR #4623과 개발 PR #4624 모두 OPEN이다.
- 2026-09-21 구현 후 요청받은 배송 필터 위치·LBX 명칭·픽업 연락처 초기 오류
  표시를 수정했다. 전체 UI·UX/실제 흐름 검토는 여전히 배포 전 필수 다음 작업이다.
  실제 서버로 LBX 생성·수정 테스트 요청을 보내지 않는 조건도 유지한다.
- `isConsolidated`에 이어 Baby 대상 주문 API도 개발 Swagger에서 확인했다.
  사용자 안내대로 **`GET /admin/orders/shippable`**이며 `labId`와 `officeId`가
  모두 필수다. Lab의 shippable DTO와 페이지 응답 구조를 재사용한다.
- `admin/src/services/shipment/consolidation.orders.ts`를 실제 Admin GET으로
  교체하고 예시 주문 5개를 제거했다. 여러 페이지를 모두 모아 기존 로컬 검색과
  복수 선택 UI에 제공하며 기공소/Office 변경 시 진행 중 조회를 취소한다.
  기존 임시 주문 캐시가 남지 않도록 query key도 분리했다.
- **사용자가 요청 금지의 의미를 명확히 정정했다:** 제품의 조회·생성·수정 코드는
  실제 API에 정상 연결한다. Codex가 테스트를 위해 생성·수정 요청을 실제 서버에
  보내지 말라는 뜻이다. 조회는 정상 수행하고 제품 코드에서 API를 막지 않는다.
  신규 주문 조회까지 연결해 현재 제품에 임시 주문 데이터는 없다.
- 초기에 이 제한을 넓게 해석해 만든 제품 모의 transport/fixtures는 모두 제거했다.
  별도 QA 스크립트의 네트워크 fixture는 `/tmp`에만 두며 제품에 포함하지 않는다.
- 현재 범위는 Admin이다. 별도 Lab/Clinic 페이지나 네이티브 앱 기능은 추가하지 않는다.

## 출처, 작업 위치와 권한

- 상위 Jira: [DL-16279 — LBX 작업](https://innovaid.atlassian.net/browse/DL-16279)
- 우선 요구사항: [DL-16387 — 어드민 UI 초안 작업](https://innovaid.atlassian.net/browse/DL-16387)
- **사용자의 최신 합의 → Jira에 적힌 텍스트 → 참고 화면** 순으로 해석한다.
  PM의 예시 화면은 실제 사양이 아니며 Office나 픽업 흐름이 빠질 수 있다.
- 별도 Admin 디자인을 기다리지 않는다. 기존 Admin의 UI와 코드 작성 방식 모두를
  따른다. 실제로 없는 기능만 새로 만들고 폼·모달·검색·테이블을 최대한 재사용한다.
- 제품 저장소: `https://github.com/Innvoaid/dentlink-client`
- 읽기 검토한 제품 체크아웃: `/Users/parkjongsun/Repository/dentlink-client`
- 현재 등록된 컨텍스트 폴더: `/Users/parkjongsun/Documents/ChatGPT/LBX 프로젝트`
  — 제품 저장소가 아니다. 2026-09-28 사용자가 폴더와 프로젝트 연결을 정리했다.
- 기능 작업: **LBX세션**(생성 당시 `DL-16279 요구사항 검토`), task ID
  `01a0c2c0-3e4d-7a42-867d-9c80f3fee241`. 기록된 cwd에는 옛 `FE`가 남아 있어
  재개 시 명령의 workdir에 새 컨텍스트 폴더 또는 제품 checkout을 명시한다.
- 개인 기록의 정본은 이 파일이다. FE 전체 기록은 [dentlink-fe.md](dentlink-fe.md)에
  연결만 유지한다. 공유 제품 저장소에 개인 세션 기록을 만들지 않는다.
- 과거 사용자는 구현·검증·별도 브랜치·commit/push와 후속 PR 생성/리뷰 처리를
  단계별로 승인했다. `codex/` 접두사를 지적했으므로 저장소 관례인 `feature/`를 따른다.
  이 과거 승인만으로 현재 보류를 해제하지 않는다. 현재 허용 범위와 재개 조건은
  파일 맨 위의 체크포인트를 따른다.

## 환경별 기공소 정책

- **prd: IDS, `labId=129` 하드코딩·고정.** UI도 IDS 선택 상태로 사용한다.
- Baby/픽업 모두 운영에서는 같은 검색 입력 UI에 **`IDS (129)`를 disabled로 고정**한다.
  초기의 일반 텍스트 표시를 후속 사용성 요청에 따라 입력 UI로 맞췄다.
- **그 외 환경: 기공소 제한 없음.** 기존 이름 검색·선택 UI로 기공소를 선택한다.
- 코드의 운영 환경 구분 관례는 `NEXT_PUBLIC_ENV === "production"`이다.
- 선택/고정한 기공소 ID가 Baby 생성과 픽업 조회·요청에 반영된다.
- `129=IDS`는 사용자가 지정한 값이다. 실제 기공소 데이터를 조회해 검증한 것은 아니다.

## 페이지와 표시 규칙

| 기존 페이지 | 추가/재사용할 내용 |
| --- | --- |
| `/shipments` | Baby 생성, Mother 생성, **LBX 픽업생성** 버튼과 각각의 폼 모달; Baby만 보기 필터; Mother 번호 컬럼 |
| `/shipments/[shipment_id]` | 기존 상세 폼에 Mother 번호·문서·생성 시각·연결 Baby 항목 추가 |
| `/pickup/outbound` | LBX 픽업 생성 성공 후 이동할 기존 픽업 목록 |
| `/pickup/outbound/[pickup_outbound_id]` | 이후 픽업 상세를 조회할 기존 화면 |

- 신규 독립 페이지를 만들지 않는다. 신규 UI 단위는 배송 목록에서 여는 폼 모달 3개다.
- 목록은 기존 Layout/DataFilters/DataList/DataPagination, 상세는 기존 DataForm
  항목 형식을 따른다. 버튼·검색·다운로드·ID 링크도 기존 방식에 맞춘다.
- Mother 관련 값이 있으면 기존 UI 방식으로 표시하고 **없으면 해당 칸은 빈칸**이다.
  일반 배송과 LBX 배송은 같은 목록·상세 화면을 사용한다.
- **Mother 무상 대체 사유서는 사용자 지시로 범위에서 제외했다.** 문서 타입에
  없다는 점을 미결 질문이나 구현 차단 사유로 다시 올리지 않는다.
- 기존 상세의 주문 ID 표시와 기존 배송 자체 문서는 그대로 활용한다. 기존 배송의
  무상 대체 사유서를 Mother 문서로 바꿔 표시해서는 안 된다.

## 모달별 확정 흐름

### Baby 생성

1. 환경 정책에 따른 기공소와 해당 Office를 선택한다. Office는 ID 직접 입력이
   아니라 **이름 검색/선택 → ID 보관** 방식이다.
2. 선택한 기공소·Office의 **Baby 생성 가능 주문**을 별도 신규 API로 조회하고
   여러 주문을 선택한다. 현재 `GET /admin/orders/shippable?labId=...&officeId=...`에
   연결됐으며 대상 여부는 서버 응답을 따른다.
3. Mother 번호 목록 조회에 `statuses: ["AVAILABLE", "BABY_REGISTERED"]`를 적용한다.
4. `motherNumber`, `labId`, `officeId`, `orderIds`로 Baby 생성 계약을 구성한다.
5. 성공 흐름은 모달을 닫고 기존 배송 목록으로 돌아간다. 목록 반영은 기존 재조회
   패턴과 Jira의 생성 후 새로고침 안내를 기준으로 구성한다.

### Mother 생성

1. Mother 번호 목록 조회에 `statuses: ["BABY_REGISTERED"]`만 적용한다.
2. 선택한 Mother 번호로 운송장을 생성한다. 요청 body는 없다.
3. 성공 흐름은 모달을 닫고 기존 배송 목록으로 돌아간다.

### LBX 픽업생성

1. 기존 배송 목록의 버튼 이름은 정확히 **`LBX 픽업생성`**이다. 현재 이 기능은
   LBX 전용이며 일반 픽업 생성 기능으로 범위를 넓히지 않는다.
2. **기존 기공소에서 쓰는 픽업 UI/폼을 재사용**한다. Office 선택은 필요하지 않다.
3. 기존 배송 목록 API에 **`isConsolidated=true` + `shipperId=labId`**를 적용해
   해당 기공소의 Baby 배송을 조회한다. **`receiverId`/Office 필터는 넣지 않는다.**
4. 배송을 여러 개 선택하고 기존 픽업 폼의 날짜·시간·픽업 위치·연락처를 사용한다.
   연락처는 기존 기공소 픽업 UI의 전화번호 초기값/동작을 따른다.
5. `labId`, `shipmentIds`, `pickup`으로 요청 계약을 구성한다. Office ID는 없다.
6. 성공 후 **`/pickup/outbound`로 이동**한다. 이후 목록·상세 조회는 현재 화면과
   흐름을 사용하며 LBX 전용 픽업 목록·상세 페이지를 만들지 않는다.

## API 계약과 확인 범위

2026-09-21 이 대화에서 개발 서버의
[OpenAPI 명세](https://dev-api.dentlink.io/v3/api-docs)를 읽기 전용 GET으로 조회해
HTTP 200과 아래 계약을 확인했다. 이는 **명세 반영 확인**이며 업무 API를 호출한
실동작 검증이나 운영 배포 확인은 아니다. 신규 shippable 연결 시 명세를 재조회했다.

| 기능 | 계약 | 핵심 내용 |
| --- | --- | --- |
| 배송 목록 | `GET /admin/shipments` | 선택적 boolean query `isConsolidated`; `shipperId`, `receiverId`, `motherNumber` 등 기존 필터 유지 |
| Mother 번호 조회 | `GET /admin/shipments/consolidations/mother-numbers` | query 이름은 복수형 `statuses`; `AVAILABLE`, `BABY_REGISTERED`, `USED` |
| Baby 생성 | `POST /admin/shipments/consolidations/baby` | `motherNumber`, `labId`, `officeId`, `orderIds`; 응답에 `shipmentId`, `trackingCode`, `pieceTrackingNumber` |
| Mother 생성 | `POST /admin/shipments/consolidations/mothers/{motherNumber}/waybill` | body 없음; 응답에 `motherNumber`, `closedAt`, `documents` |
| Baby 픽업 | `POST /admin/shipments/consolidations/pickups` | `labId`, `shipmentIds`, `pickup`; 응답에 `pickupRequestNumber` |
| Baby 생성 대상 주문 | `GET /admin/orders/shippable` | 필수 `labId`, `officeId`; 선택 `patientName`, `orderId`, `page`, `size`, `sort`; `ShippableOrderDto[]`와 페이지 메타데이터 |

- `isConsolidated`는 로컬 `shared/models/src/Admin.ts`에도
  `isConsolidated?: boolean`으로 반영됐다. 일반 목록의 Baby만 보기와 픽업 대상
  조회에서 재사용한다. boolean `false`의 서버 의미를 추가로 추정하지 않는다.
- `statuses`를 생략하면 전체 상태를 조회하는 계약이므로 각 생성 모달에서 위 조건을
  명시한다. `USED`는 두 생성 모달의 선택 목록에 포함하지 않는다.
- 목록 DTO의 `motherNumber`와 상세 DTO의 `consolidation`이 추가됐다.
  상세 `consolidation`에는 `motherNumber`, `status`, `waybillCreatedAt`,
  `documents`, `shipmentIds`가 있다. 일반 배송의 consolidation은 null이다.
- 상세의 `consolidation.shipmentIds`는 같은 Mother에 연결된 **다른 배송 ID**이며
  조회 중인 배송 자체는 제외한다. 화면에서 현재 배송을 임의로 중복 추가하지 않는다.
- 2026-09-28 최신 Mother 문서 타입은 `COURIER_INVOICE`, `COMMERCIAL_INVOICE`, `PACKING_LIST`, `DECLARATION`이다. 기존 `LABEL`은 화면 표시만 호환한다.
  생성 전 문서 목록은 비어 있고 생성 시각은 null일 수 있다.
- `PickupDto`는 `pickupDate`, `pickupTime`, `locationType`, `location`,
  `contactPhone`, `contactEmail` 필드를 가진다. 현재 타입의 optional/null 선언과
  UI 검증은 구분하고 기존 기공소 폼을 참고한다.
- 기존 `POST /admin/orders/search`는 `labId`, `officeId`, 상태 검색과 배송 주문
  추가에 쓰인다. 그러나 Baby 생성 적격 여부를 보장하는 계약은 아니다. 예전
  `NEW/IN_PROGRESS` 조건이나 일반 `isShippable` 응답을 LBX 정책으로 임의 채택하지 않는다.

## 재사용할 코드 출발점

아래 경로는 모두 `/Users/parkjongsun/Repository/dentlink-client` 기준이다.
재개 시 실제 코드와 최신 계약을 다시 대조하며 generated 이름 변경을 수기 wrapper의
자동 변경으로 오해하지 않는다.

- Admin 화면: `admin/src/pages/shipments/index.tsx`,
  `admin/src/pages/shipments/[shipment_id].tsx`,
  `admin/src/lib/Shipment/useShipmentFields.tsx`.
- 기공소/Office 이름 검색: `admin/src/components/EmployerFindDropdownList/`,
  `admin/src/lib/EmployerFindDropdownList/`. LAB/OFFICE 이름을 표시하고 ID를 값으로 보관한다.
- 기공소 기준 Office 목록 후보:
  `admin/src/lib/OfficeFindDropdownList/useEmployerFindDropdownList.ts`와
  `shared/models/src/order/order.apis.admin.ts`의 `getOrderOffices1`
  (`GET /admin/orders/offices?labId=...`, 주문 이력 있는 Office 목록).
- 기존 주문 추가 사례: `admin/src/components/Shipment/ShipmentAddOrderForm.tsx`,
  `admin/src/queries/order.queries.ts`. 다중 선택 primitive는
  `shared/ui/src/DropdownUI/ComboboxDropdown.tsx`의 `multiple`을 참고한다.
- 기존 픽업 폼 본문:
  `shared/ui/src/ShippingPickupUI/PickupRegisterUI/PickupRegisterUIModalBody.tsx`.
  배송 복수 선택·날짜시간·위치·연락처를 조합하며 Office는 `officeList`가 있을 때만 표시한다.
- 픽업 날짜·연락처:
  `shared/ui/src/ShippingPickupUI/CommonUI/ShippingPickupRegisterDatePicker.tsx`,
  `shared/ui/src/ShippingPickupUI/CommonUI/ShippingPickupRegisterPhoneNumber.tsx`.
  전화번호 초기값은 `PickupRegisterUI/PickupRegisterUI.tsx`의 기존 동작을 참고한다.
- 기공소 픽업 폼 검증과 payload 변환: `lab/src/lib/Pickup/usePickupList.tsx`.
  `pickupTime`은 `HH:mm`; 선택값 `{id, orderIds}[]`에서 전송용 `shipmentIds:number[]`로
  맞추는 기존 흐름을 참고한다. **Lab hook을 그대로 가져오면 Lab API/SSE가 실행되므로
  UI/폼 패턴을 재사용하고 데이터 연결은 Admin 계약에 맞춘다.**
- 기존 Admin 픽업 화면: `admin/src/pages/pickup/outbound/index.tsx`,
  `admin/src/pages/pickup/outbound/[pickup_outbound_id]/index.tsx`.
- API/모델 연결은 현재 프로젝트의 `shared/models/src/shipment/`와 Admin query/hook
  패턴을 따른다. 생성 파일에 필드가 있다고 수기 API wrapper/types까지 연결된 것은 아니다.

## 제품 연결과 테스트 기준 — 사용자 정정 반영

- 제품의 기공소/Office 조회, Mother 번호 조회, 배송 조회와 상세/픽업 조회는 기존
  실제 API에 연결한다. Baby/Mother/픽업 생성 wrapper도 정상 HTTP 호출 코드다.
- 제품에 요청 차단용 Axios interceptor/adapter, fixture 데이터나 모의 저장소를
  넣지 않는다. 테스트를 수행할 때만 생성·수정 요청의 실제 서버 전송을 피한다.
- 주문 조회도 실제 shippable GET으로 연결했다. 기존 `/admin/orders/search`는 사용하지
  않는다. 빈 목록·오류를 예시 데이터로 대체하지 않는다.
- 로컬 자동 UI 검증은 별도 Playwright context에서 요청을 관측하고 테스트 fixture로
  응답한다. 이는 테스트 도구에만 있는 처리이며 실제 서버 연동 QA 증거는 아니다.
- Lab 픽업 hook을 통째로 가져오면 Lab API/SSE가 실행되므로 UI primitive와 검증
  패턴만 재사용하고 데이터/생성은 Admin 계약으로 연결했다.

## 구현 파일과 동작

- 기존 변경: `admin/src/pages/shipments/index.tsx`,
  `admin/src/lib/Shipment/useShipmentFields.tsx`,
  `admin/src/components/DataGrid/DataFilters.tsx`,
  `shared/models/src/shipment/shipment.apis.admin.ts`,
  `shared/models/src/shipment/shipment.types.ts`,
  `shared/models/src/order/order.apis.admin.ts`, `order.types.ts`.
- 신규: `admin/src/components/Shipment/ConsolidationBabyForm.tsx`,
  `ConsolidationMotherForm.tsx`, `ConsolidationPickupForm.tsx`,
  `admin/src/lib/Shipment/useConsolidationForm.ts`,
  `admin/src/services/shipment/consolidation.query.ts`, `consolidation.orders.ts`.
- 후속 모달 보완으로 `admin/src/components/EmployerFindDropdownList/EmployerFindDropdownList.tsx`와
  `shared/ui/src/ShippingPickupUI/CommonUI/`의 DatePicker/Email/PhoneNumber/PickupPlace
  4개 컴포넌트도 수정했다. `isLabel` 선택 prop의 기본값은 기존과 같고 Admin LBX에서만
  false를 전달해 표의 항목명과 내부 라벨/placeholder가 겹치지 않게 했다.
- 모달 3개는 기존 DataForm/검색/ComboboxDropdown을 재사용한다. 기공소·Office
  변경 시 하위 선택을 초기화하고 필수값/선택 목록 검증, 중복 클릭 방지와 오류
  표시를 적용했다. 제출 중에는 모달 닫기와 재진입에 의한 중복 요청도 방지한다.
- 기존 공유 filter switch가 검색 전 입력값을 반영하지 않는 문제를 수정했다.
  switch만 현재 입력 state를 읽도록 최소 변경했고 다른 필터 형식은 유지했다.
- 후속 사용자 제보의 React 중복 key 경고도 수정했다. 펼친 배송 필터의 ID 입력과
  이름 검색이 동일한 `shipperId`/`receiverId`를 사용하므로 렌더 key를
  `field + label`로 구분했다. API 검색 field와 요청 파라미터는 유지한다.
  별도 브라우저 검증에서 필터 펼침/접기 반복, ID 검색, 초기화, 입력란 중복/누락
  없음과 duplicate-key console 경고 0건을 확인했다. GET 6개를 테스트에서만
  응답했고 생성·수정 요청은 0건이었다. 증거는
  `/tmp/dentlink-lbx-qa/2026-09-21T09-26-25-469Z-development-95210/report.json`이다.
- Mother 목록 컬럼은 너비 140px와 빈 React fragment로 값 없는 칸의 기본 `-`
  대체 표시를 피했다. 상세에는 기존 필드 정의를 통해 네 항목이 표시된다.
- Mother 상태 배열은 `statuses=AVAILABLE&statuses=BABY_REGISTERED`처럼 반복
  쿼리로 직렬화한다. 성공 시 관련 목록/상세/query cache를 재조회하고 픽업은 기존
  `/pickup/outbound`로 이동한다. 기존 픽업 페이지 자체를 새로 작성하지 않았다.
- 모달 3개는 폭 900px, 최소 높이 720px 기준으로 통일했다. 높이는 화면 높이에서
  108px을 뺀 값으로 제한해 작은 화면에서는 본문을 스크롤할 수 있다.
- Baby/Mother 번호 선택은 API 응답 목록을 쓰는 **검색 없는 SelectDropdown**이다.
  최신 UX 정정으로 **빈 목록·조회 상태·선행 선택 안내는 드롭다운 밖에 한 번만
  표시**하고, 선택할 수 없는 상태에서는 드롭다운을 비활성화한다. Baby의 Mother와
  Mother 생성 모달도 동일하다. 검색어 불일치만 목록 안에서 검색 결과 없음으로 표시한다.

## 제품 Git 상태와 검증 경계

- 2026-09-21 구현 시 로컬 제품 checkout은 `master`, HEAD
  `de2ffdd9e3025cb758632788cd6086c170e4974e`였다. 시작 시 개인 컨텍스트와 제품
  저장소를 `git pull --ff-only`로 갱신했고 당시 제품은 Already up to date였다.
- 사용자는 Swagger 생성 스크립트를 실행했다고 알렸다. 현재 수정된 제품 파일은
  `shared/models/src/Admin.ts`, `Lab.ts`, `Office.ts`, `data-contracts.ts` 4개다.
  생성 diff에는 LBX 외 변경도 섞여 있다. 위 4개 생성 파일의 사용자 변경
  1968 insertions / 268 deletions를 보존했고 FE 구현/모달 보완은 별도 21개 파일에 있다.
- 생성 파일을 덮어쓰거나 되돌리지 않았다. 종료 시 사용자의 명시적 요청으로
  `master`에서 `feature/DL-16387`을 만들고 25개 파일(사용자 생성 4개 + 구현 21개)을
  한 커밋에 보존했다. 별도 worktree는 만들지 않았으며 master와 다른 DLDS worktree는 유지했다.
- 코드/타입/로컬 UI 검증과 실제 백엔드 연동·배포 증거를 구분한다. 테스트에서
  실제 서버로 LBX 생성·수정 요청을 보내지 않았다. 운영 build/배포/실연동 QA는
  이번 완료 범위가 아니다.

### 초기 로컬 검증 — 모달 사용성 보완 전

- Admin 전체 `tsc --noEmit --incremental false --pretty false`: exit 0, 진단 0.
- 구현 11개 파일 ESLint: exit 0, 오류 0. 기존 `DataFilters.tsx`의 미사용 변수와
  effect dependency 경고 5개는 남아 있으며 이번 변경이 만든 경고는 없다.
- 구현 파일 Prettier 검사와 `git diff --check`: 통과. 사용자의 generated 파일은
  포맷팅·재생성하지 않았다.
- 별도 Playwright 테스트의 개발 조건 10개 + 운영 환경 변수 조건 10개, **20개 통과**.
  목록/상세 빈칸, Mother 번호 표시, 필터 on/off/Reset/URL 복원, IDS 고정/다른
  기공소 선택, 주문 API 준비 안내/빈 선택/필수 검증, Mother 상태 필터와 문서,
  픽업 Office 없음/복수 선택/기존 목록·상세/새로고침 재조회를 확인했다.
- Mother POST 응답을 테스트에서 잠시 보류하고 Esc/X/취소와 연속 클릭을 확인했다.
  처리 중 모달은 유지됐으며 POST는 한 번만 발생했다. 테스트 PDF 4종도 다운로드했다.
- 제품 코드의 정상 GET/POST 요청을 테스트 route에서만 응답했다. 개발 38회,
  운영 조건 35회를 테스트 내부 처리했고 실제 업무 서버 전송과 런타임 예외는 0건이다.
  운영 서버·실사용자 데이터에 대한 검증이 아니다. 외부 폰트 CSS는 테스트에서 차단했다.
- 이 초기 검증 당시에는 주문 연결부가 빈 목록이어서 Baby 생성 성공을 확인하지
  못했다. 이후 사용자 요청으로 목데이터를 제공하고 아래 후속 UI 검증을 완료했다.
  실제 적격 주문 API 연동 검증은 계속 대기다.
- 로컬 증거:
  `/tmp/dentlink-lbx-qa/2026-09-21T09-10-46-220Z-development-81988/report.json`,
  `/tmp/dentlink-lbx-qa/2026-09-21T09-10-46-220Z-production-81989/report.json`.
  테스트 스크립트/fixture/스크린샷은 `/tmp/dentlink-lbx-qa/`에만 있으며 다른 장치로
  전송되는 체크포인트가 아니다. 제품 저장소에 테스트 전용 모의 코드가 들어있지 않다.
- 검증용 Next 서버 3004/3005와 테스트 브라우저는 종료했다. 기존 사용자 3002
  서버와 다른 DLDS worktree는 건드리지 않았다.

### 후속 모달 사용성 검증 — 2026-09-21

- Admin 전체 타입 검사 exit 0. 수정한 Admin 6개 및 공유 UI 4개 파일 ESLint 오류·경고 0,
  Prettier/diff 검사 통과. 루트와 공유 UI의 Storybook lint plugin 중복 로딩 때문에
  각 영역의 설정으로 나누어 검사했다. 공유 UI는 `--no-eslintrc --config shared/ui/.eslintrc.cjs`
  사용. DatePicker에 남아 있던 불필요한 string 타입 표기 3개도 제거했다.
- 개발/운영 조건 각 5개 + 기타 픽업 위치 1개, **후속 UI 검증 11개 통과**.
  세 모달 공통 크기, 검색 focus 시 라벨 겹침 없음, 운영 고정 입력, Office 후
  예시 주문 복수 선택, Mother 검색 입력 없음/상태별 목록/빈 안내 제거를 확인했다.
- Baby 생성 payload, Mother 생성, 픽업의 Office 제외/기공소 Baby 복수 선택/날짜시간/
  전화/이메일/기타 위치와 기존 목록·상세 이동을 테스트 응답으로 검증했다.
  실제 서버 생성·수정 요청은 0건, 런타임 예외와 중복 key 경고도 0건이다.
- 최종 증거:
  `/tmp/dentlink-lbx-qa/2026-09-21T09-48-09-829Z-development-14109/report.json`,
  `/tmp/dentlink-lbx-qa/2026-09-21T09-48-11-543Z-production-14140/report.json`,
  `/tmp/dentlink-lbx-qa/2026-09-21T09-50-02-216Z-development-15747/report.json`.
- 예시 주문은 실제 적격 주문이 아니다. 생성 wrapper에 별도 요청 차단을 추가하지
  않았으며, 테스트의 POST 성공 응답만 브라우저 외부 QA route에서 대체했다.

### 신규 shippable 연결 검증 — 2026-09-21

- 개발 OpenAPI 읽기 전용 조회로 실제 Admin 경로, 필수 labId/officeId 및 Lab과
  동일한 DTO/페이지 응답을 확인했다. 업무 주문 API의 서버 결과를 검증한 것은 아니다.
- Admin 전체 타입 검사 통과. 변경 5개 파일 ESLint 오류 0, 기존 수기 order wrapper의
  미사용 import 경고 2개는 그대로다. Prettier 및 diff 검사도 통과했다.
- 네트워크 없는 wrapper/adapter 검증: GET 경로·필수 query·모든 페이지·중복 제거·
  이름 없는 주문·빈 응답·오류·AbortSignal 전달을 확인했다.
- 브라우저 fixture 검증 3개 통과: 3페이지 5개 주문 전체 표시와 마지막 페이지 검색/선택,
  Office 변경 시 선택 초기화/빈 목록, 생성·수정 요청 및 런타임 오류/중복 key 경고 0건.
  첫 실행은 입력 value를 텍스트 노드로 찾은 테스트 locator만 실패했고 이를 수정했다.
- 증거: `/tmp/dentlink-lbx-qa/2026-09-21T10-02-25-971Z-development-26827/report.json`.
  검사 스크립트는 `/tmp/dentlink-lbx-qa/shippable-unit.cjs`, `shippable-browser.cjs`다.
  테스트용 서버 3004는 종료했고 기존 사용자 서버 3002는 건드리지 않았다.

### 모달 상태·제출 조건 통일 — 2026-09-21 (빈 안내 위치는 아래 최신 UX 정정 우선)

- Baby/Mother 번호 목록이 비면 드롭다운 내부에 '선택할 수 있는 Mother 번호가
  없습니다.'를 표시한다. 조회 중/오류와 빈 목록을 구분하고 검색 없는 선택 UI를 유지한다.
- Baby는 기공소·Office·복수 주문·Mother가 현재 조회 목록에 존재하고 필수 조회가
  완료됐을 때만 활성화된다. Mother는 현재 목록에 존재하는 번호 선택 후 활성화된다.
- 픽업은 배송 선택과 기존 일시/위치/연락처 검증이 모두 유효해야 활성화된다.
  기타 위치·연락처를 비우면 다시 비활성화한다. 조회/더 보기 중에는 제출을 막고
  불러오는 상태를 표시한다. 제출 중 spinner/중복 방지/실패 시 입력 유지 흐름은 유지한다.
- `DataForm.confirmDisabled`를 기존 BaseForm disabled로 전달하고 공용
  SelectDropdown/ComboboxDropdown에 선택적 `emptyMessage`를 추가했다. 데스크톱
  빈 목록은 두 드롭다운 모두 짧은 안내 영역으로 표시한다. 모바일 기존 간격은 유지한다.
- Admin 전체 타입 검사, 변경 6개 파일 ESLint, Prettier와 diff 검사 통과.
  생성 코드 4개 사용자 변경은 그대로 보존했다. 제품 commit/push/배포는 하지 않았다.
- 별도 브라우저 fixture 검증 7개 통과: 두 Mother 빈 목록, Baby 필수 선택/초기화,
  Mother 선택 전후 버튼, 조회 중/오류, 픽업 빈 목록, 픽업 필수값 입력/삭제,
  생성·수정 요청과 런타임 예외/중복 key 경고 0건. 실제 백엔드 QA는 아니다.
- 초기 테스트 2회는 기존 영문 Others와 readonly input을 잘못 찾은 locator 실패였고
  테스트만 정확한 레이블/placeholder로 수정했다. 최종 증거:
  `/tmp/dentlink-lbx-qa/2026-09-21T10-08-28-243Z-development-32099/report.json`.
  스크립트는 `/tmp/dentlink-lbx-qa/form-state-browser.cjs`에만 있다.

### 최신 UX 정정 — 빈 안내 중복 제거, 모든 모달 동일 기준

- 사용자는 주문/Baby 배송 안내가 드롭다운 밖과 안에 중복되는 점을 지적했고,
  Mother 생성까지 같은 UX로 맞추라는 의도임을 재차 명확히 했다. 일부 필드만
  맞추지 말고 세 모달에서 같은 상태를 같은 방식으로 처리한다.
- Baby Office/주문/Mother, Mother 생성의 번호, 픽업 Baby 배송 모두 선행 선택/조회 중/
  오류/빈 목록은 **밖의 caption 한 번 + 선택 불가능 시 드롭다운 disabled**로 통일했다.
- 검색 가능한 실제 목록에서 검색어만 일치하지 않을 때는 내부에 '검색 결과가 없습니다.'를
  표시한다. 전체 대상 없음과 검색 결과 없음을 구분한다. 필수값 충족 시 제출 활성화 유지.
- 변경 3개 모달 타입·ESLint·Prettier/diff 검사 통과. 별도 fixture 브라우저 검증은
  안내 중복 제거/선행 선택/빈 Office·주문·배송/검색 불일치 3개, Mother 포함 통일된
  상태/정상 선택/필수값 검증 7개 통과. 실제 생성·수정 요청 0건.
- 증거: `/tmp/dentlink-lbx-qa/2026-09-21T10-15-03-192Z-development-37793/report.json`,
  `/tmp/dentlink-lbx-qa/2026-09-21T10-15-55-393Z-development-38564/report.json`.
  Mother 빈 상태 스크린샷에서 외부 안내 1개, 비활성 드롭다운/버튼도 확인했다.
- 검증 서버 3004는 종료했고 사용자 서버 3002는 건드리지 않았다. 제품은 계속 미커밋이다.

## 오늘 종료 시 Git 저장과 필수 검사

- 원격: `origin/feature/DL-16387`, commit `458ca7153cb17400ea4a3c2b18acb71da7f0e201`.
  25 files, 3372 insertions / 303 deletions. 사용자 Swagger 생성 변경도 함께 보존했다.
- 최초 만들었던 로컬 `codex/dl-16387-admin-lbx`는 사용자의 접두사 정정에 따라
  `feature/DL-16387`로 이름을 바꿨다. `codex/` 브랜치는 원격에 푸시하지 않았다.
- commit hook의 Clinic/Lab/Admin 타입 검사 모두 통과. push hook의 각 앱 린트는
  오류 0, 경고 Clinic 229/Lab 189/Admin 410이었다. 기존 경고와 변경 검증을 구분한다.
- push hook의 공용 coverage 검사 통과: configs 3개, hooks 24개 테스트 통과.
  coverage diff 기준 파일은 2026-04-23 baseline이며 이번 기능 전체의 UI 검증을 뜻하지 않는다.
- hook을 끄거나 우회하지 않았다. push 성공 후 origin ref와 작업 트리 clean을 확인했다.
  로그는 `/tmp/dentlink-lbx-commit.log`, `/tmp/dentlink-lbx-push.log`로 로컬에만 있다.
- 제품 PR/병합/배포는 하지 않았다. 오늘 추가 구현은 종료하고 아래 전체 검토를 다음 시작점으로 둔다.

## 2026-09-22 후속 수정과 PR

- 배송 목록의 `LBX Mother 번호`와 `LBX Baby만 보기`를 접힌 필터로 배치했다.
  배송 목록·상세와 세 모달에서 Baby/Mother 사용자 표시 앞에 `LBX `를 붙였다.
  픽업 모달의 기공소 연락처 초기값 적용 시 검증을 강제로 실행하지 않도록 바꿔,
  진입 직후 빨간 필수 오류가 뜨지 않게 했다. 로컬 Chrome 화면에서 확인했다.
- 후속 수정 커밋 `b815f4e7c690bd19154b1c3ceef687b2714235c0`
  (`fix: LBX 배송 필터와 생성 화면 표시 정리`).
- `origin/release/v1.87.0`의 5개 선행 커밋을 병합했다. Swagger 생성
  `shared/models/src/data-contracts.ts`의 충돌 두 곳은 feature의 신규 타입을 유지해
  해결했고 병합 커밋은 `a7c45172d51f98fb837b52551bbd2c9aa4106a1d`이다.
- 변경 파일 ESLint·Prettier, Clinic/Lab/Admin 타입 검사, commit/push hook이 통과했다.
  전체 린트에는 기존 경고가 있었지만 실패하지 않았다. push hook 공용 coverage도 통과.
  실제 생성·수정 API 요청과 배포 전 전체 UI·UX 검토는 수행하지 않았다.
- [PR #4623](https://github.com/Innvoaid/dentlink-client/pull/4623)은
  `feature/DL-16387` → `release/v1.87.0`, OPEN. 원격 HEAD와 작업 트리 clean 확인.

## 2026-09-22 개발 서버 검증용 develop PR

- 이후 사용자 요청으로 개발용 worktree는 clean 상태와 원격 HEAD 일치를 확인한 뒤 제거했다.
  로컬 `feature/DL-16387-develop` 브랜치, 원격 브랜치, PR #4624는 유지한다.
  이후 개발용 수정은 필요 시 기존 제품 checkout에서 해당 브랜치로 전환해 작업한다.
- 원래 `release/v1.87.0` 대상 PR #4623은 변경하지 않았다. 개발용 브랜치는
  별도 worktree `/Users/parkjongsun/Repository/dentlink-client-lbx-develop`에서
  `origin/develop` (`b15c2c492`)을 출발점으로 만들었다.
- 릴리스 병합 커밋은 제외하고 LBX 기능/후속 수정 커밋만 cherry-pick했다.
  `develop`의 생성 API 파일은 필요한 타입이 이미 있어 대량 생성 diff가 PR에 남지 않았다.
  `Admin.ts`에는 `isConsolidated` 필드만 추가하고, `data-contracts.ts`는
  기존 예시 주석을 유지해 충돌을 해결했다.
- `develop`의 DLOS Button API에 맞게 배송 문서 다운로드 버튼을 조정했다.
  새 worktree의 Clinic/Lab 타입 검사를 위해 PNG ambient 타입 선언을 보완했다.
  개발용 브랜치 커밋: `044dea007`, `f7e384e6d`, `5beef2133`.
- Clinic/Lab/Admin 타입 검사, 변경 파일 ESLint/Prettier, pre-push 전체 lint와
  공용 coverage 검사가 통과했다. 기존 전체 lint 경고는 남아 있지만 오류 0이다.
  worktree에 없는 Git 제외 `coverage-baseline.json`은 기존 checkout의 같은
  기준 파일(2026-04-23)을 복사해 검사했고 새 기준을 생성하지 않았다.
- [PR #4624](https://github.com/Innvoaid/dentlink-client/pull/4624)는
  `feature/DL-16387-develop` → `develop`, OPEN. 실제 개발 서버 배포,
  DLOS 리디자인 UI 전체 확인, LBX 생성·수정 API 실제 요청은 수행하지 않았다.
  두 PR의 향후 보완을 혼동하지 않도록 대상 브랜치별로 갱신해야 한다.

## 2026-09-22 마무리 — 최신 Swagger 반영 및 두 PR 갱신

- 마무리 점검에서 제품 checkout에 사용자가 갱신한 Swagger 생성 파일 2개가
  미커밋으로 남아 있는 것을 발견했다. `Admin.ts`에는 Baby 생성 경로가
  `/admin/shipments/consolidations/babies`에서 단수 `/baby`로 바뀌고
  `GET /admin/orders/shippable` 선언이 추가돼 있었다. 생성 diff의 피드백·결제
  관련 변경도 임의로 삭제하지 않고 보존했다.
- 실제 API 요청은 보내지 않고 수동 Admin 배송 wrapper의 Baby POST 경로만 새
  규약에 맞췄다. 릴리스 브랜치 커밋 `90302a936`을 푸시하고 개발용 브랜치에
  cherry-pick한 커밋 `b95a27a36`도 푸시했다. PR #4623과 #4624는 각각
  `release/v1.87.0`, `develop` 대상으로 OPEN, GitHub의 mergeable 판정이다.
- 각 브랜치의 Clinic/Lab/Admin 타입 검사와 pre-push hook이 통과했다.
  브랜치 전환 시 로컬 증분 타입 캐시가 남아 Admin에 허위 오류가 났고,
  해당 캐시를 지운 뒤 통과했다. 전체 lint에는 기존 경고가 있었지만 hook 실패는 없다.
- 최종 로컬 제품 checkout은 `feature/DL-16387`, 원격 HEAD와 일치하고 clean이다.
  개발용 별도 worktree는 없으며 로컬/원격 `feature/DL-16387-develop`는 유지한다.
  개인 컨텍스트도 푸시한다. 두 PR은 병합되지 않았고 개발 서버/운영 배포도 하지 않았다.
  전체 UI·UX/실데이터 조회 검토와 실제 생성·수정 결과 QA는 남아 있다.

## 과거 재개 계획 — 2026-09-22, 배포 전 전체 검토 요청 당시

아래는 당시의 계획이다. 전체 검토는 이후 수행했고 PR 상태도 변경됐으므로 현재
미완료 목록으로 실행하지 않는다. 현재 보류와 다음 시작점은 파일 맨 위가 정본이다.

1. 재개 시 개인 컨텍스트를 pull하고 제품 `feature/DL-16387`의 원격/HEAD/작업 트리를
   확인한다. 다른 기기의 로컬 인증·의존성·실행 서버·`/tmp` 테스트 파일은 별도 준비다.
2. **전체 구현을 사용자 관점에서 UI·UX까지 다시 검토한다.** 배송 목록/상세와
   Baby/Mother/LBX 픽업 3개 모달, 기존 픽업 목록/상세를 한 흐름으로 비교한다.
   오늘 고친 필드만 재확인하고 끝내지 않는다. 점검 범위:
   - 모달 크기, 화면 높이별 배치, 스크롤/드롭다운 겹침, 라벨/placeholder, 키보드·닫기 동작.
   - 선행 선택, 조회 중, 실패, 빈 목록, 검색 결과 없음, 선택/초기화가 모달 사이에서 일관되는지.
   - 필수값/제출 활성화, 중복 제출 방지, 처리 중 표시, 성공 후 목록/상세 이동과 재조회.
   - 운영 IDS 129 고정/다른 환경 선택, 기존 배송 값 없는 칸, 공유 UI 소비 화면의 회귀.
   - 조회/재조회 도중 disabled로 바뀔 때 이미 열린 메뉴가 적절히 닫히는지도 실제 확인한다.
3. 코드와 현재 API 규약/실제 읽기 결과를 대조하고 발견된 문제를 보완한 뒤 관련 회귀를
   확인한다. 지금까지의 브라우저 검증은 fixture 기반이며 실제 업무 서버 성공을 뜻하지 않는다.
   실제 생성·수정 테스트 전송은 기존 금지 조건을 유지한다. 제품 API를 임시로 막지 않는다.
4. 전체 검토/보완 후 PR #4623과 #4624를 대상 브랜치별로 갱신하고 필요한 리뷰·QA를 진행한다. 병합·배포는
   별도 승인과 검증 이후에만 진행한다. 이번 commit/push/PR 요청을 생성·수정 테스트 허용으로
   확대하지 않는다.

## 결정 이력 — 2026-09-21

- 초기 예시 화면 대신 Jira 텍스트를 우선하고 별도 Admin 디자인은 만들지 않기로 했다.
- 사용자의 Swagger 생성 후 Baby/Mother/픽업/번호 목록 계약을 확인했다.
- 기공소 고정은 모든 환경이 아니라 **prd IDS 129만**, 나머지 환경은 제한을 풀었다.
- Baby 필터의 임시 명칭 `isLbxBaby`는 **`isConsolidated`**로 확정·명세 반영됐다.
- Mother 무상 대체 사유서 공백은 추가 요구가 아니라 **범위 제외**로 해소됐다.
- 주문 목록은 기존 Admin 검색도 검토했으나 최종적으로 별도 신규
  `GET /admin/orders/shippable`로 확정해 연결했다.
- 픽업의 Office 선택/받는 그룹 필터 제안은 사용자 정정으로 폐기했다. 기존 기공소
  픽업 UI와 `isConsolidated + shipperId` 조회를 사용하고 기존 outbound 화면으로 이어진다.
- 따라서 초기의 필터명·문서 종류·픽업 Office/독자 규칙 관련 미결 기록보다 이 파일의
  최신 합의가 우선한다. 마지막으로 기다리던 Baby 대상 주문 API도 명세와 연결이 확인됐다.
- 구현 중 사용자가 실제 요청 제한을 세 차례 정정했다. **제품 API는 정상 연결,
  테스트 시 생성·수정 실전송만 피함, 임시는 미완성 주문 API 한 곳뿐**이라는 최종
  지시가 이전의 모든 요청 차단/모의 성공 흐름 해석보다 우선한다.
- 후속 모달 피드백: 크기 통일/확대, 내부 라벨 겹침 제거, 운영 IDS를 검색 UI와
  같은 고정 입력 형태로 표시, 주문 조회는 빈 응답 대신 목데이터, Mother는 검색 없는
  선택형 드롭다운, 불필요한 빈 목록 안내 제거. 이 요청에 맞춰 수정/검증했다.

- 신규 API 사용자 안내 후 개발 OpenAPI를 확인해 `labId`/`officeId` 필수 query와
  페이지 응답을 확인했다. 기존 generated 변경은 보존하고 수기 Admin wrapper와
  params type을 추가해 주문 예시 데이터를 실제 GET으로 교체했다.
