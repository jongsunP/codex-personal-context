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

## 개인앱 메인세션 운영

- 사용자가 2026-12-24에 지정한 기존 대화 `개인앱 메인세션`이 개인 앱 총괄입니다.
  현재 대상은 Action Sports Journal(ASJ)입니다. 사용자가 제품 방향을 정하고
  메인은 CTO 역할로 우선순위, 기술 판단, QA 해석, 작업 배정과 기록을 담당합니다.
  재개 시 이 대화를 먼저 찾고 같은 용도의 메인을 새로 만들지 않습니다.
- 기능별로 승인된 작업은 해당 ASJ 개발 대화 하나에 맡기고 후속 작업도 같은
  대화에서 이어갑니다. 새 대화는 개인앱 메인의 당시 모델·추론·권한을 맞추고
  등록과 인계를 확인합니다. 인계 뒤에는 요청 없이 진행 상황을 추적하지 않습니다.
  아래 CTO 승인 범위를 유지합니다.
- 회사 메인·작업 대화와 개인 앱의 배정, 보고, 정리, 브랜치, 환경변수, 계정,
  서명 자산과 실행 프로세스를 섞지 않습니다. 회사 업무 도구 및 배포 절차는
  ASJ에 적용하지 않습니다. 포트가 겹치면 ASJ 전용 포트를 선택하며, 소유자가
  확인되지 않은 프로세스는 종료하지 않습니다.
- 공통 작업 지침과 개인 기록은 기존 `codex-personal-context` 한 곳을 사용합니다.
  ASJ 세션 이력과 결정은 이 문서에, 제품 현황·작업 목록은 ASJ 저장소의
  정본 문서에 유지합니다. 다른 프로젝트의 기록은 ASJ 업무에 가져오지 않습니다.
  같은 Mac과 계정에서 운영 범위를 구분하며 접근 권한 자체는 공유됩니다.

## 재개 준비 기록 (2026-12-24, 기본 Mac)

- 현재 대화 ID `01a2a67f-a070-75b0-bad8-61e18ff533bd`를 유지하고
  `개인앱 메인세션`으로 변경해 고정했습니다.
- 로컬 프로젝트 `action-sports-journal-app`의 유일한 소스는 위 ASJ 경로입니다.
  여기에 `ASJ 개발세션`(`01a2a68f-f3a3-7863-8bd3-e04270e8b40a`)을
  등록했습니다. 첫 턴의 작업 경로가 위 경로이며 모델, 추론 수준과 실행 권한이
  개인앱 메인과 일치했습니다. 이번 배정은 준비 확인과 대기까지입니다.
- 메인 대화는 App Server의 ASJ 프로젝트 목록에 등록됐으나 데스크톱 목록에서는
  `일반 폴더`로 표시됐습니다. 저장된 작업 경로는 상위 `Repository`입니다.
  실행 중인 대화의 경로 변경은 거절됐습니다. 상위 폴더를 프로젝트 소스에
  추가하지 않습니다. 대화 소속 확인이 필요하면 해당 Mac에서 다시 대조합니다.
  메인은 ASJ 명령에 위 Git 루트를 명시하고, 새 개발 대화는 메인 소속을
  자동 상속하지 말고 ASJ 경로 하나만 등록된 로컬 프로젝트를 직접 지정합니다.
- 위 경로에 원본을 클론했습니다. Git 루트와 등록 경로가 일치하며
  `master`와 `origin/master`는 `c755d6f`로 동일했습니다. 소스 변경 없음.
- Mac 기본 Node를 유지하고 `mise exec node@22 -- npm ci`로 설치했습니다.
  Node 22.24.0, npm 10.9.9에서 `npm run typecheck` 통과, 오프라인 Expo
  설정 확인(SDK 54, iOS 106). 재개할 때도 ASJ 명령에만 Node 22를 사용합니다.
- `npm run qa:local-readiness`는 분석 서버 주소 누락으로 실패했습니다.
  iPhone 미연결은 경고입니다. 실연동 전에 ASJ 전용 `.env.local`의
  `EXPO_PUBLIC_AI_ANALYSIS_ENDPOINT`, `EXPO_PUBLIC_SUPABASE_URL`,
  `EXPO_PUBLIC_SUPABASE_PUBLISHABLE_KEY`를 권한이 있는 출처에서 복원하고
  대상 환경을 확인합니다. 예제 주소와 과거 서버 상태를 그대로 사용하지 않습니다.
- 과거 `SETUP.md`의 기기 등록 예시에 회사 Apple 팀이 있습니다. 현재 서명 팀은
  미확인입니다. 빌드 전 개인 Apple 팀과 ASJ의 앱 식별자 및 인증서를 확인합니다.
  실기기 실행, 서버·DB 접속, 빌드, 결제 재개 및 유료 AI 호출은 하지 않았습니다.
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

## CTO Session Boundary

For ASJ, the CTO session is the Founder-facing coordination lane. It should
interpret QA, classify product priorities, keep the stable list aligned, update
durable documentation when appropriate, and provide copyable prompts for the
development session.

Do not treat "계속해줘", "진행해", or similar continuation phrases in the CTO
session as permission to implement ASJ app/server code directly. Those phrases
mean to continue the CTO workflow unless the Founder explicitly asks this
session to execute code changes here.

Actual ASJ app/server implementation, migrations, validation commands, commits,
pushes, and EAS builds belong in the separate development session by default.
If this boundary is missed, recover by returning to this personal project
checkpoint, the relevant stable team-owned docs, and the `SESSION_WORKFLOW.md`
CTO contract.

Hard gate: the CTO session must separate "needed" from "approved". EAS builds,
Render deploys, DB writes/migrations, build-number changes, project code
commits/pushes, and cost-incurring AI/API calls require explicit Founder
approval for that exact action before the CTO session gives executable
instructions to a development session. Vague continuation phrases such as
"계속해줘", "진행해", "고", or "좋아" are not enough for these actions. Sync,
read-only investigation, or readiness-check prompts should explicitly say
"검증만 / 수정 금지 / 빌드 금지" unless execution has been approved.

## CTO Handoff Behavior

- Keep the CTO session in coordination, judgment, QA interpretation,
  documentation, and prompt-handoff mode by default.
- In the CTO session, vague continuation phrases continue the CTO workflow; they
  do not authorize app/server code, migrations, project commits or pushes,
  deploys, builds, database writes, or paid AI calls.
- Separate recommendation from execution. A needed build, deploy, or migration
  must be explained before an execution prompt is issued.
- Development-session prompts default to read-only investigation and no build
  unless the Founder approved that exact implementation or execution step.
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
