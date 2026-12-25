# Action Sports Journal

## Purpose

This file is the user's personal ASJ configuration, checkpoint, and history in
`codex-personal-context`. It owns ASJ-specific Codex workflow rules and personal
continuity without adding personal AI state to the shared repository.

The shared project repository remains the source for live code and stable
team-owned product and technical documentation:

```text
/Users/parkjongsun/Repository/action-sports-journal-app
```

At resume, read this file first, then verify every time-sensitive checkpoint
against the live project Git state and relevant team-owned docs. At meaningful
closeout, update the personal progress and history here. Update the shared
project documentation only when stable information needed by the team changes.

## Repository

- Repository: `https://github.com/jongsunP/action-sports-journal-app`
- Local path: `/Users/parkjongsun/Repository/action-sports-journal-app`
- Platform: iOS-first React Native / Expo app
- Current Expo SDK: `~54.0.35`

## ASJ 메인세션 운영 (2026-12-24 사용자 결정)

- 당장은 병행 개발 계획이 없어 기존 `ASJ 메인세션` 하나에서 기획, 기술 판단,
  승인된 앱·서버 구현과 검증, QA, 기록을 맡습니다. 사용자가 제품 방향을 정합니다.
  이전의 CTO·개발 세션 분리 방식과 부트스트랩 예시는 병행 작업이 필요해져
  사용자가 분리를 요청할 때만 적용합니다. 재개할 때 별도 대화를 만들거나
  보관된 세션을 자동으로 복원하지 않습니다.
- 개발을 이 대화에서 진행하더라도 아래 실행 승인 기준은 유지합니다.
  이 결정은 ASJ에만 적용합니다.
- 회사 메인·작업 대화와 개인 앱의 배정, 보고, 정리, 브랜치, 환경변수, 계정,
  서명 자산과 실행 프로세스를 섞지 않습니다. 회사 업무 도구 및 배포 절차는
  ASJ에 적용하지 않습니다. 포트가 겹치면 ASJ 전용 포트를 선택하며, 소유자가
  확인되지 않은 프로세스는 종료하지 않습니다.
- 공통 작업 지침과 개인 기록은 기존 `codex-personal-context` 한 곳을 사용합니다.
  ASJ 세션 이력과 결정은 이 문서에, 제품 현황·작업 목록은 ASJ 저장소의
  정본 문서에 유지합니다. 다른 프로젝트의 기록은 ASJ 업무에 가져오지 않습니다.
  같은 Mac과 계정에서 운영 범위를 구분하며 접근 권한 자체는 공유됩니다.

## 개인 게임 분리 (2026-12-24, 재개 준비 이후)

- 게임은 [SUWONJSPARK88](wake-ride.md)의 별도 소스에서 작업합니다. 이 대화에서 함께 진행하며
  현재 공개 범위는 게임 웹페이지뿐입니다. ASJ 분석 기능과 계정은 제외합니다.
- 게임에서 정리한 [웨이크보드 관찰 기준](wake-ride.md#asj-영상-분석용-웨이크보드-관찰-기준)은 향후 영상 분석 설계 시 참고합니다. 실전 영상 검증과 분석 엔진 반영은 별도입니다.
- 아래 준비 당시와 달리 현재 로컬 `master`의 `c755d6f` 위에 초기 게임 메뉴와
  연결 작업이 남아 있습니다. `App.tsx`, `package*.json`, `src/features/settings/SettingsScreen.tsx`,
  `src/navigation/types.ts`, `src/features/wakeRide/`를 그대로 보존했습니다.
  타입 검사 통과 후 시뮬레이터에서 계정 설정 부재로 로그인 화면까지 확인했습니다.
  웹 전용으로 전환해 앱 쪽 변경은 커밋·푸시하지 않았고 네이티브 빌드를 실행하지 않았습니다.
  앱 내 게임 문서는 공개 웹보다 이전 버전입니다. 추후 앱 연동을 재개할 때 다시 확인합니다.

## 재개 준비 기록 (2026-12-24, 기본 Mac)

- `ASJ 메인세션`(`01a2a67f-a070-75b0-bad8-61e18ff533bd`)이 ASJ의 유일한
  활성 대화입니다. 사이드바에서 이동한 후 메인의 작업 경로가 위 Git 루트와
  일치합니다. 고정은 해제했습니다.
- `ASJ 개발세션`(`01a2a68f-f3a3-7863-8bd3-e04270e8b40a`)은 2026-12-24에
  보관 목록에서 확인했습니다. 초기 설정 확인에서 멈췄고 인계할 개발 변경은 없습니다.
- 사용자가 변경한 데스크톱 프로젝트명 `ASJ`와 메인 소속을 확인했습니다.
  프로젝트 소스에는 상위 `~/Repository`도 연결돼 있어 경로 접근이 격리되지는
  않습니다. 앱 작업은 위 ASJ 경로로 한정합니다.
- 원본 워크트리 한 개, 로컬 `master`와 `origin/master` 모두 `c755d6f`입니다.
  미커밋 변경과 로컬 stash는 없습니다. 기존 원격 prototype 브랜치는 보존합니다.
- `mise exec node@22 -- npm ci`로 설치했습니다. Mac 기본 Node 24가 npm
  하위 명령에 잡히면 ASJ 명령에만 Node 22의 bin 경로를 PATH 맨 앞에 지정합니다.
  Node 22.24.0, npm 10.9.9에서 직접 의존성 40개가 잠금 파일과 일치했습니다.
  타입 검사, 오프라인 Expo 설정(SDK 54, iOS 106), 웨이크보드 지식 규칙과
  코칭 프롬프트의 로컬 예제 테스트가 통과했습니다. 실제 영상 정확도는 미검증입니다.
- `npm run qa:local-readiness`에서 분석 서버 주소 누락으로 실패했습니다.
  앱 실연동 전에 ASJ 전용 `.env.local`의 `EXPO_PUBLIC_AI_ANALYSIS_ENDPOINT`,
  `EXPO_PUBLIC_SUPABASE_URL`, `EXPO_PUBLIC_SUPABASE_PUBLISHABLE_KEY`를
  승인된 출처에서 복원하고 대상 환경을 확인합니다. Supabase 두 값은 이 점검 명령에서
  검사하지 않습니다. 푸시 QA에는 `EXPO_PUBLIC_ENABLE_ANALYSIS_PUSH_NOTIFICATIONS`
  설정도 확인합니다. 과거 예제 주소를 그대로 사용하지 않습니다.
- 재점검에서 iPhone을 감지했고 유효한 Apple Development 인증서 한 개의 팀이
  `SETUP.md`의 개인 팀과 일치했습니다. 과거 회사 팀의 기기 등록 예시는 사용하지
  않습니다. 실제 빌드 시 선택할 팀과 프로비저닝은 별도 확인합니다.
  앱 실행, 서버·DB 접속, 빌드, 결제 재개 및 유료 AI 호출은 하지 않았습니다.
- 제품 작업은 아직 재개하지 않았습니다. 다음 판단은 `docs/HANDOFF.md`의
  기준 영상 세트와 TS/HS 근거 검토 범위입니다. 실제 분석 실행은 별도 승인합니다.

## Start/Resume Read Order

When resuming ASJ work, first pull both repositories, then read this exact
order. Do not skip, reorder, or replace it with a chat summary unless a file is
genuinely missing:

1. `codex-personal-context/AGENTS.md`
2. `codex-personal-context/SESSION_WORKFLOW.md`
3. This file
4. `action-sports-journal-app/README.md`
5. `action-sports-journal-app/AGENTS.md`
6. `action-sports-journal-app/docs/PROJECT_MEMORY.md`
7. `action-sports-journal-app/docs/CURRENT_STAGE.md`
8. `action-sports-journal-app/docs/HANDOFF.md`
9. `action-sports-journal-app/docs/TECH_DEBT_AND_REFACTOR_TODO.md`

## Canonical List Rule

The ASJ stable workstream list must be read from:

```text
action-sports-journal-app/docs/PROJECT_MEMORY.md
```

Use the current grouped list (the `Current grouped listup view` block at this
checkpoint) in that file. Do not use the detailed historical list or maintain
or answer from a duplicated list in this personal-context file.

When the Founder asks for the list, list-up, "리스트업", "현재 리스트업",
"리스트", "전체 리스트", or "현재/남은 것", treat it as a request for the
full project workstream list unless the Founder explicitly narrows the scope.
Keep the project format:

```text
완료:
현재 남은 과제:
```

The list is a PM/product workstream timeline, not a transient engineering
checklist. Do not add typecheck, diff-check, Simulator QA, build readiness, or
"waiting for development-session result" as standalone workstreams. Build
numbers can be supporting evidence, not the workstream itself.

Unless the Founder explicitly asks for a summary, subset, or priority-only
answer, show the full canonical list from the project repo, including the
complete `완료` section.

If a future session answers from only the immediate chat topic, treat that as a
workflow miss and re-read the ASJ project `README.md`, `docs/PROJECT_MEMORY.md`,
`docs/CURRENT_STAGE.md`, and `docs/HANDOFF.md` before answering again.

If a response intentionally covers only a narrow area, name that scope first so
it cannot be mistaken for the full list. For example: "Startup Performance
기준으로는...".

## Session Bootstrap Prompts

The canonical CTO-session and development-session initial setup prompts live in
the ASJ project repository:

```text
action-sports-journal-app/README.md
```

Use the `CTO Session Bootstrap Prompt` section when the Founder asks for a new
CTO-session setup prompt.

Use the `Development Session Bootstrap Prompt` section when the Founder asks a
CTO session for the development-session setup prompt.

Do not keep second copies of these prompts here.

## Temporary Pause Checkpoint (2026-07-31, history)

As of 2026-07-31, the Founder has temporarily paused ASJ work and intends to
resume it later. This is a pause, not a cancellation of the project.

Cost controls applied for the pause:

- Render automatic payment / saved-card billing has been disabled or removed.
- Expo automatic payment / saved-card billing has been disabled or removed.
- Apple Developer Program remains active because it is an annual membership
  and the next renewal is still far away.
- Supabase remains on the unchanged Free plan according to the current project
  record, so no separate cancellation was performed.
- Gemini and OpenAI API usage are usage-based rather than recorded ASJ monthly
  subscriptions. No separate cancellation was performed, and the paused
  project should make no paid AI/API calls.
- The Founder has already added small prepaid amounts for OpenAI and Gemini API
  use. Leave those existing balances in place and do not pursue a refund during
  the pause. Accept that unused credits may expire under each provider's credit
  policy; do not add more credit or enable automatic top-ups while paused.
- The billing review found no other recorded ASJ recurring project charge.
  GitHub, Postico, Kakao OAuth, APNs Push, and the not-yet-purchased custom
  domain do not add a recorded recurring ASJ charge in the current setup.

When work resumes:

1. Pull this personal-context repository and the ASJ project repository.
2. Follow the documented ASJ read order and verify live Git/project state.
3. Re-enable Render or Expo billing only when the next approved work genuinely
   needs those services.
4. Treat the billing notes above as a dated checkpoint and verify current
   provider settings before incurring new costs.

## 실행 승인 기준

- 사용자가 승인한 범위에서 이 대화가 직접 구현하고 검증합니다. 설계 논의나
  세션 정리 요청만으로 제품 변경을 시작하지 않습니다.
- 빌드(EAS 및 로컬 네이티브), 빌드 번호 변경, 배포(Render 포함), DB 쓰기·
  마이그레이션, 앱 저장소 커밋·푸시·PR, 유료 AI/API 호출 및 결제 재개는 각각
  해당 작업에 대한 명시적 승인이 필요합니다. 단순한 “진행”, “계속”, “좋아”로
  권한을 확대하지 않습니다. 개인 기록의 동기화는 공통 마무리 지침을 따릅니다.

## CTO Handoff Behavior

Apply this section only when the user requests separate sessions for parallel work.

- Keep the main session responsible for coordination and give each approved
  feature one owner. Match the main's current model, reasoning and permissions.
  Confirm registration and handoff, then leave follow-up to the assigned owner.
- State the approval scope before handing off execution. For a read-only check,
  use "검증만 / 수정 금지 / 빌드 금지".
- If the Founder asks a question after a proposed prompt, pause the handoff and
  answer the question without repeating the prompt. Provide one revised final
  prompt when the Founder asks to continue.
- When a development result arrives and the next safe step is clear, provide the
  next prompt without unnecessary confirmation. EAS Build remains a hard final
  confirmation exception.
- Keep operating rules out of ordinary development prompts unless they directly
  affect that task. Preserve deferred concerns in the personal checkpoint or
  backlog so they do not disappear.

## Validation Cost

- Prefer the cheapest proof that validates the behavior: static checks, local
  app, Simulator, or physical-device testing before a new EAS build.
- Use Development Build or Local Build when repeated native validation would
  otherwise consume multiple cloud builds.
- Before every EAS build, finish code and lower-cost QA, report build readiness,
  and obtain final Founder confirmation.
- For upload reliability tests, preserve the production-like app/backend path
  and bypass only the paid AI-provider call when AI quality is not the target.

## Output Format

- Ordinary status and CTO judgment use concise normal prose.
- Put only copyable prompts, commands, or exact values in code blocks.
- When only the development session needs an action, show the development prompt
  without an empty user section.
- Use the owner headings `개발 세션에게` and `사용자에게` only when both lanes
  genuinely have content.

## Durable Product Principles

- ASJ is not an MVP. It is a real service built one reliable foundation at a
  time.
- Upload reliability is survival-critical. AI quality can improve over time,
  but preventable upload failure or unknown loading states must be investigated.
- Device-first Anonymous Auth, Ownership Boundary, Private Realtime,
  Push Observability, and Kakao Recovery are durable foundations.
- The target audience is a small Korean action-sports niche. Instagram and
  KakaoTalk matter because they match actual user behavior.
- The Founder is a web frontend developer. Explain mobile/backend/infra gaps
  clearly when they are the source of confusion, without lowering the technical
  level.
