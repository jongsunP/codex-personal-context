# Session Workflow

## Purpose

This file defines the user's preferred Codex session operating model across
all projects and devices.

The goal is continuous work without losing context: Codex should be able to
pause, resume, summarize, and hand off work through Git-backed memory instead
of relying only on chat history.

## Codex Working Environment As Code

Treat the Codex working environment like environment-as-code.

`codex-personal-context` plus the active project repository are the portable,
Git-backed source of truth for how Codex should behave. If Device A and Device
B both pull the same personal-context repo and the same project repo, Codex
should behave as consistently as possible across both devices, like starting
from the same declared environment.

This includes communication preferences such as Korean honorific replies,
handoff format, read order, closeout behavior, build policy, and project
source-of-truth rules. Device-local chat history can add context, but it must
not override the Git-backed rules unless the user explicitly changes and
records the rule.

The desired loop is:

```text
pull personal context
follow BOOTSTRAP core read order and relevant checkpoint
verify and refresh the assigned project repo when doing product work
apply recorded rules
write only to canonical locations
commit and push durable changes
```

The preferred local layout keeps `~/Repository/codex-personal-context` as a
normal Git repository folder and keeps `~/.codex` as Codex's machine-local
runtime home. Do not make `~/Repository/codex-personal-context` a symlink to
`~/.codex` by default. Use `setup-local-codex.sh` to sync the active guidance
files from the repository into `~/.codex`.

If a setting, preference, project state, or handoff rule matters beyond the
current chat, it should be represented in Git-backed documents rather than
left only in local session memory.

## Meaning Of Memory

When this user says `메모리`, `메모리 저장`, or `메모리 싱크`, the default
meaning is the Git-backed `codex-personal-context` repository, not Codex's
machine-local runtime memory under `~/.codex/memories`.

- `codex-personal-context` is the portable, pullable source of truth across
  sessions, devices, and Codex installations.
- `~/.codex` is a local runtime target for active guidance, auth, caches,
  sessions, and secondary AI memory. Writing only there does not count as
  remote durable memory.
- Intermediate implementation details do not need to be pushed continuously.
  At meaningful work closeout, curate the current status, learned rules,
  blockers, verification, and next start point into
  `projects/<project>.md`, then commit and push `codex-personal-context`.
- At work start or resume, pull `codex-personal-context` first and read the
  relevant project document before relying on chat history or runtime memory.
- General working rules belong in the canonical personal guidance files.
  Personal project checkpoints belong in `projects/<project>.md`. A shared
  project repository should contain only code and stable, team-owned canonical
  documentation, not a duplicate personal Codex handoff.

## Rule Application Model

Treat recorded rules like a single source-of-truth state flow.

- If a durable rule is recorded in the approved read path, apply it by default.
- Do not silently reinterpret, duplicate, or partially copy rules into another
  file.
- The user may restate the same intent in different words. Treat that as a
  signal to normalize the intent, compare it with existing canonical rules, and
  merge or tighten the existing rule instead of appending a duplicate.
- Record durable preferences as curated operating rules, not as a raw chat log.
- If a rule needs to change, update the canonical location instead of layering
  a conflicting rule elsewhere.
- If two recorded rules conflict, resolve the source-of-truth location before
  relying on either rule instead of choosing one ad hoc. During ongoing work,
  when the user reports a guidance update or a relevant conflict appears,
  automatically refresh and reread the affected canonical guidance and update
  stale local guidance/memory where needed; a successful earlier pull alone
  does not mean the current decision used the latest rule. Apply an explicit
  newer user decision over older repository examples. This supplements the
  automatic start/resume sync, not a fixed daily schedule, per-prompt full
  audit, or background polling (user reaffirmation, 2026-11-13). This applies
  to all working guidance, not only translation guidance; check what is needed
  for the current work rather than unconditionally rereading every document.
- As work progresses, turn useful user feedback and solutions developed
  together into reusable guidance without waiting for a separate reminder
  (user clarification, 2026-12-11). Capture the situation, decision, reason
  and how to verify it next time. Keep each rule at the narrowest confirmed
  scope and link the relevant example when helpful.
- If the intended rule or its scope is unclear, ask the user before recording
  it as guidance. Preserve a confirmed local decision at its own scope. A
  one-off workaround or proposal does not establish a general default.

## Repository Boundaries

Use `codex-personal-context` for:

- Cross-project user preferences.
- Codex working style.
- Session start and end workflows.
- Durable personal context.
- AI tool usage preferences.
- Personal project progress and history.
- Branch and commit checkpoints, QA and verification, blockers, decisions, and
  the next starting point for each project under `projects/<project>.md`.

Use each project repository for:

- Source code and generated artifacts that belong to the product.
- Stable product contracts and architecture used by the team.
- Team-owned developer instructions and canonical project documentation.
- Information that remains useful independently of this user's Codex workflow.

Do not add personal session progress, AI handoffs, or transient QA checkpoints
to a repository shared by the whole team. When a finding changes team-owned
canonical information, update both the personal history here and the relevant
project documentation without duplicating the entire status log.

## Session Roles

Separate sessions by role when useful:

- Main development session: code changes, tests, commits, builds, technical
  execution.
- CTO or strategy session: product direction, architecture decisions, roadmap,
  prioritization, risk review, and copyable prompts for the development
  session.
- Question, DB, and concept session: terminology, database inspection,
  structure explanation, learning, and low-risk investigation.

This separation exists to reduce context contamination. It does not need to be
rigid, but important implementation work and strategic decisions should be
summarized into durable docs before being reused elsewhere.

Keep results in the working session and its Git-backed personal checkpoint.
Do not automatically send progress or completion messages to a main or
coordinating session. Send them only when the user explicitly requests that
transfer. This user preference was confirmed on 2026-10-06.

## Product Planning, Estimation, And Delivery

The user confirmed this normal product-work sequence on 2026-10-27. Keep it
in the common guidance so future feature sessions use the same process;
project-specific exceptions should be recorded explicitly.

1. The PM reviews the wireframe, usually in FigJam.
2. The designer reviews the design based on the organized requirements,
   usually in Figma.
3. Each discipline estimates its own story points. Dentlink uses the time
   scale in **Dentlink Story Point Estimation** in `DEVELOPMENT_STYLE.md`:
   one point is one working day with 6 productive hours; roughly 2 hours of
   an 8-hour day are reserved for meetings.
4. BE and FE carry out their respective development work.
5. When BE development is complete, BE shares the result with FE.
6. FE continues the remaining development and actual API integration.
7. QA follows development completion.
8. Deployment follows QA and the separately authorized delivery process.

- FE can review UX feasibility, inspect reuse points, identify dependencies,
  and prepare a provisional estimate while planning, design, or BE work is
  still in progress. This is preparation, not implementation approval or a
  declaration that all requirements are final.
- Do not interpret BE completion as requiring every FE activity to wait.
  Within authorized development, separate work that can proceed with an
  agreed contract from work that requires the available BE implementation.
- State which source versions and product scope an estimate covers, its
  implementation and verification allowance, unresolved assumptions, and
  excluded work. Effort in developer days is not elapsed delivery time;
  external waiting and parallel staffing affect the latter.
- Reconcile material design/policy/API changes before treating a provisional
  estimate as final. Do not count shared work twice or re-add already completed
  preparation to the remaining development estimate.
- AI-generated points remain drafts for user review. Apply the task-level
  time/reuse/actual-progress check in **Dentlink Story Point Estimation**
  before Jira values are finalized; card creation or splitting does not
  establish the correctness of a number or require retaining an old total.
  Reconcile the effort units with the elapsed schedule, justify overlapping
  work against the actual staffing/review capacity, and retain required
  developer verification when excluding a separate QA phase.
- This process does not grant implementation, Jira field changes, product
  Git/PR mutations, merge, or deployment permission. Existing authorization
  and final-code app runtime-verification rules remain in force.

## Tool Scope And Polling

The user's standing instruction, confirmed on 2026-11-05, applies to every
project and session, not only main-session handoffs or deployment checks.

- Make only tool calls necessary to complete the current authorized request.
  Reuse adequate current evidence; do not repeat reads, status checks or tests
  without a concrete need. Stop when the requested result is established.
- Do not turn a one-time lookup, handoff, closeout or wait instruction into
  ongoing polling, monitoring, duplicate supervision or additional research.
  A progress briefing is not a reason to fetch unchanged state again.
- If the requested scope or the need for extra calls is ambiguous, ask one
  concise question and wait for the user's answer before starting that extra
  work. Do not probe speculatively or launch a polling loop to resolve the
  ambiguity. Independent, clearly authorized work may continue.
- Necessary execution and verification already covered by the request do not
  require repeated approval. When the user explicitly requests monitoring
  through completion, keep it bounded by that purpose, use the agreed cadence,
  and stop at the requested condition. Deployment timing rules constrain an
  authorized check; they do not themselves authorize continued polling.
- After a feature-session handoff, follow the main-session rule below: confirm
  delivery once, record it, and leave execution and reporting to that session.
- For the separate app session, send updates or assign work only when the user
  explicitly requests that transmission. A completed one-time sharing request
  is not standing permission to relay later feature updates automatically.
  The user confirmed this boundary on 2026-11-05: leave messages already sent
  as they are, and do not send a correction or follow-up unless asked.

## Proportionate Troubleshooting

User correction, 2026-11-25: the failed main-session recovery was a failure of
the agent's approach, not merely an unusual warning. Apply these rules across
all projects and administrative work:

- Identify the requested outcome and the failing layer before changing state.
  Keep UI grouping, persisted chat cwd, Git registration and record storage
  distinct. Inspect only the evidence needed to choose a remedy.
- Preserve the working structure and choose the smallest supported change.
  Do not expand a path/configuration problem into session replacement,
  repository duplication, migration or a new operating model merely because
  the first tool is inconvenient.
- A repeated failure with no new evidence, or a confirmed capability limit,
  ends that route. Do not repeat equivalent calls, chain speculative fallbacks,
  or create more helper chats/worktrees to keep the attempt going. A different
  approach needs concrete evidence that it addresses the actual blocker.
- Before creating temporary resources, establish why they are necessary and
  how they can be removed without disrupting existing work. User agreement to
  an agent-proposed workaround does not make that workaround well justified;
  the agent remains responsible for a proportionate recommendation.
- State confirmed limitations promptly and accurately. If proceeding requires
  a materially different scope or user action, explain the exact blocker and
  the smallest evidence-backed choice once. Do not repeatedly promise a fix
  before confirming the required capability or ask the user to approve each
  step of a speculative sequence.
- Verify the requested result with a focused check, distinguish partial progress
  from completion, clean up owned temporary resources, and stop. Further calls
  require a remaining need or new evidence, not discomfort with stopping.

## Dentlink Frontend Top-Level Session Model

Dentlink frontend work spans `dentlink-client` (Web/Admin), `dentlink-app`
(Office native app), and `dentlink-lab-app` (Lab native app). The Office/Lab app
repositories were separated in September 2026, and the user confirmed this
ongoing routing rule on 2026-10-06. Manage them as a hierarchy of Codex
responsibilities rather than forcing the whole product into one checkout.

- For every app request, identify Office, Lab, or both before assigning code.
  Read `projects/dentlink-app.md` for Office and `projects/dentlink-lab-app.md`
  for Lab. Do not use the former combined app layout as current guidance.
- Lab native work belongs in `Innvoaid/dentlink-lab-app`, not the Office-only
  `Innvoaid/dentlink-app`. A web responsive change does not prove native-app
  delivery. Verify each repository's current base, API, runtime, and release
  independently; do not apply the web `origin/master` rule to either app.
- For app PR targets and CodePush/native delivery decisions, read
  [App onboarding and delivery](projects/dentlink-app-onboarding.md) and
  Dentlink App Release And Delivery Policy below. Deprecated monorepo
  documents and workflow defaults do not override the current user policy.

- Keep one Dentlink FE top-level management session and one local personal
  context checkout, preferably `<approved-repository-root>/codex-personal-context`.
  The user's final 2026-11-25 clarification supersedes the earlier same-day
  separate management-worktree arrangement: permitting worktrees for chats in
  the main project does not authorize duplicating personal context. App project
  grouping, chat working directory and product checkout ownership are separate.
  The main continuously owns
  cross-feature oversight, work intake, web/app impact classification, shared
  product and API decisions, priority, release/deployment tracking,
  implementation-session prompts, and final closeout.
- On the office Mac, `/Users/parkjongsun/Repository/codex-personal-context`
  on `main` is the single desired checkout for guidance, history and
  record-maintenance/commit/push. The main chat's cwd need not equal this
  repository: an existing stable directory such as the repository root is
  sufficient, while record commands use the canonical repository explicitly.
  No extra enclosing folder is required. Do not replace the main chat or add
  a detached copy, extra clone, symlink or bare-repository arrangement merely
  to satisfy an attachment tool (user clarification, 2026-11-25).
  If a redundant workaround checkout is still referenced by the main, preserve
  it temporarily until the new persisted cwd is verified, then archive/remove
  that redundant checkout. Record this as pending consolidation, not as the
  desired two-checkout design. The main's continuous usability takes priority
  over deleting its current directory prematurely.
- Chats in the main project grouping may own independent worktrees when their
  tasks need them. Every agent-created Git repository/worktree, regardless of
  its sidebar project grouping, stays physically under the device's existing
  Repository/repository root. Do not create additional project folders solely
  to permit this setup. Preserve each feature's single-writer ownership.
- The Dentlink coordinator and its new feature chats belong to `작업 폴더`.
  At chat creation, select the coordinating chat's Codex project ID and verify
  the new chat belongs to it. The user manages `일반 폴더` for personal and
  saved chats. Scope FE cleanup to resources owned by `작업 폴더`; preserve
  anything shared with `일반 폴더` or whose ownership is unclear. Both projects
  may use the same Repository root. The 2026-11-30 change is prospective.
- A phone or supported desktop remotely connected to the same Mac can use its
  saved projects and chats. On an independent execution host, recover the two
  project roles from personal Git context, use that host's actual repository
  root, and resolve its own project IDs. Pulling context alone does not create
  sidebar entries or transfer chats. See [OpenAI remote connections](https://learn.chatgpt.com/docs/remote-connections).
- The main session maintains the Git-backed personal context and, when needed,
  sets up or organizes project folders and sessions. Verify actual folders,
  registered project paths, session membership, and execution directories
  separately; preserve existing history and active product work. Detailed
  checkpoints stay in the feature files, with shared decisions and routing in
  `projects/dentlink-fe.md`. Existing authorization boundaries still apply.
- The top-level session may inspect the relevant repositories, but it must not treat
  them as one Git repository or edit them from an ambiguous working directory.
  Before a mutation, confirm the exact repository and authorization boundary.
- Keep the main focused on intake and coordination. Apply **New Work Intake
  And Session Routing** even to small tasks and follow-ups.
- **Handoff ends automatic monitoring (user instruction, 2026-11-05):**
  Either perform the authorized work in the main session or hand it over and
  let the assigned session own implementation, verification and reporting.
  After confirming session registration and successful prompt delivery, stop
  automatic progress reads, wait/poll loops, duplicate checks and continuing
  supervisory messages. Record the handoff and wait; do not keep this main
  turn running until the delegated task finishes. If the user later explicitly
  requests status or aggregation here, perform only the requested check.
  A new request to monitor until completion must be explicit; delegation itself
  does not authorize ongoing monitoring.
- **Standing feature sessions and a general main (user instruction,
  2026-11-12, all agents):** This applies to every agent's main session
  (office/home × Codex/Claude Code and any agent added later), not just one.
  The main session stays general and is never tied to one task, branch or PR.
  It does intake, routing, records and closeout. A large ongoing feature gets
  one **standing feature session** that owns the whole feature, not a single
  task: implementation, follow-up fixes, verification, and push/deploy
  preparation when the user orders them. Example: the notification center's
  standing session in the office Claude main. The role is real, not just a
  title. Send that feature's new requests to its standing session, and let
  the user instruct that session directly. Do not archive it while the
  feature is active. After handing work over, the main does not track, poll
  or re-verify. When the session reports back, relay only what the user must
  decide and what remains. Re-verify only when the user asks.
  If feature work (a question about a feature's behavior, code research, a
  fix) arrives in the main while that feature has a work session, do not do
  it in the main. First ask the user whether to send it to that work session.
  The main itself does only intake, classification, routing, guideline
  updates and records (user correction, 2026-11-12).
  Agents whose setup is already established (e.g. office Codex) do not have
  to copy another agent's exact arrangement; keep the existing sessions and
  apply the concept.
  **Claude Code only** (user, 2026-11-12; other agents keep their own setup):
  Terminology (user, 2026-11-12):** distinguish a *sub-session* from a
  *separated work session*. A sub-session sits under the main and is linked to
  it, because the main needs its result in the same flow (Claude Code
  `start_session` children, subagents). A **separated work session** is what
  the user means by "세션 분리": an independent top-level session that works
  alongside the main and owns a feature (e.g. the notification center). In
  Claude Code, create it with `start_session` and then detach it to top level
  right away. Records call it a "작업 세션" (work session), not a "하위 세션"
  (sub-session).
  Depth: main → work session → (only if needed) sub-sessions under that work
  session. Sub-sessions belong to the work session that needs their results,
  not to the main.
  Feature sessions do not report to or message the main session unless the
  user asks. They report to the user in their own session and keep records.
  (Claude Code only from here on.) In Claude Code, sessions started from the main are linked, and the app
  auto-forwards their turn-end notes to the main. Once a feature session is
  standing, detach it to top level (`detach_session`) so those notes stop.
- Default to one implementation session per logical feature or bug, including
  coordinated web and app work. Follow **New Work Intake And Session Routing**
  for justified separation; different devices or repositories alone are not
  a reason to split. Confirm the exact path, branch, and worktree before every
  repository mutation and keep each repository's Git history independent.
- A main-checkout session may still act as a repository administrator when
  branch, worktree, release, or cleanup work needs a concrete checkout. This is
  a repository-level helper role beneath the Dentlink FE top-level session, not
  the durable cross-repository authority.
- At handoff or closeout, each implementation or repository session updates its
  own personal checkpoint. It does not automatically message the top-level
  session; that session can read the Git-backed checkpoint when needed.
  The top-level checkpoint links those records and stores only cross-repository
  decisions and coordination state rather than copying their full histories.

This session hierarchy does not require a combined product repository, parent
workspace, or new worktree. Its portable source of truth is
`projects/dentlink-fe.md` plus the relevant web and app checkpoint files.

### Dentlink FE Main Session Retention

The user's standing instruction, confirmed on 2026-10-27, protects the
designated Dentlink FE main session as the continuing top-level control center.
Its identity is recorded in `projects/dentlink-fe.md`. Since 2026-11-12 each
agent (office/home × Codex/Claude Code, and any added later) has exactly one
such main session, run independently and sharing only this repository; this
section applies to each of them.

- Keep this main session unarchived and idle between requests. Completing a
  feature, deployment, investigation, or cleanup does not complete the main
  session's ongoing role.
- If a message asks to archive/delete/permanently close this main session, or
  a feature-closeout instruction appears misdirected here with an unclear
  target, first ask which session/work the user means. Do not archive this
  main session or execute the ambiguous task cleanup before that clarification.
  Explain briefly that this confirmation is required by the user's main-session
  retention rule. Act on this main session's archival only after the user
  explicitly confirms that this main session itself is the intended target.
- Ordinary "정리하고 대기", "마무리", or memory closeout means curate/push
  the relevant personal context and remain available; no confirmation is needed
  merely to save records and wait. A withdrawn or misdirected request is not
  evidence that the referenced product work was completed or deployed.
- This additional confirmation requirement applies only to the designated
  Dentlink FE main session, not to ordinary authorized feature-session cleanup.

### New Work Intake And Session Routing

Prefer a separate work session even for small tasks. Reuse the existing
feature owner for follow-ups. When the user assigns work spanning web and
an app or multiple products, route it to one dedicated feature session
without waiting for a separate request to split it from the main. Only
genuinely trivial, self-contained, single-product work may stay in the main
at the coordinator's discretion. Prefer delegation if in doubt about size.
Respect explicit user choices and the existing investigation and action limits.

User clarification, 2026-12-03: when the main session receives a new Jira
link, default to a new work session in 작업 폴더 and a dedicated product
worktree, including small tasks. For a bare link, ask “새 세션과 새 워크트리에서
먼저 조사할까요?” and wait for the answer. An explicit request for this setup,
including “다음도 마찬가지” referring to it, already answers that question.
When implementation is still being discussed in the main chat, “진행해줘”
advances the agreed next step. If setup and investigation are agreed but
implementation is ambiguous, hand off that scope explicitly: the owner reports
its findings and asks whether to implement. A discussion of QA, the base
branch or release timing does not expand that scope. An explicit request to
implement needs no second approval.

**Session scope follows the feature or bug (2026-11-09):**

- Default to one feature session when the same purpose or bug spans Web,
  Office app, and/or Lab app. That session owns the shared requirements,
  investigation, coordinated implementation, verification, and user reporting
  within the authorized scope. Do not split merely by device, OS, repository,
  or product-specific Jira card.
- Separate sessions when product-specific purposes or requirements, independent
  schedules, or separate ownership make the work genuinely independent. Explain
  the concrete reason; if the choice materially affects scope or coordination
  and remains unclear, ask the user. Do not create another user-visible session
  merely for internal parallel investigation.
- A shared session does not merge repositories. Keep each product's checkout,
  branch/worktree, active writer, Jira card, checks, PR, release, and deployment
  evidence separate. Product cards remain split under **Jira Work Updates**;
  their count does not determine the number of sessions. A single session may
  own several product worktrees, but a worktree has only one active writer.
- Apply this default to new intake. Preserve existing sessions and their
  histories unless the user requests reorganization.

1. Check the card just enough to identify the task and any existing owner.
   A follow-up on the same task continues in its existing work session and
   checkout. If ownership, scope or the user's intent is unclear, ask first.
2. After confirmation, create the work session in 작업 폴더 and have the owner
   create its dedicated worktree. Keep the existing project grouping unless
   the user chooses a different one. A second product checkout is needed
   only when the confirmed scope calls for it.
3. The owner investigates the card, relevant comments, code and available
   design/API evidence. In the first reply, give the request and the main
   finding, then a short line with affected surfaces, readiness to start and
   estimated implementation difficulty (low, medium or high). Identify the
   web surface (Office, Lab or Admin) or the Office/Lab app as applicable.
   Distinguish confirmed changes from scope that still needs verification.
   If work is partly ready, say what can start and give the concrete question
   and its owner (e.g. backend, PM or user) for the blocked part. If evidence
   is insufficient to judge difficulty, say what would resolve it. Keep
   detail for follow-up.
   Wait after the report for the user's instruction to implement or take
   action. Intake and setup approval covers investigation and setup only.
4. Include this instruction in the new session's startup prompt. Replace the
   permission placeholders with the main's verified current values:
   “메인 실행 권한은 <권한 프로필과 파일·네트워크 범위>, 명령 승인 정책은
   <승인 정책 및 해당 시 승인 주체>입니다. 첫 명령 전에 이번 실행 설정과 비교하세요.
   같으면 바로 진행하세요. 다르거나 확인할 수 없으면 작업을 시작하지 말고 차이와
   필요한 조치만 한 번 알려주세요. 명령마다 권한을 다시 요청하지 마세요.
   원본은 이 기기의 Repository(또는 repository) 바로 아래에 두세요. 새 워크트리는
   메인이 지정한 `<저장소 루트>/worktrees/<저장소명>-<작업명>`에 만드세요.
   그 폴더 바로 아래에 소스가 있어야 합니다. 지정한 폴더에서 Git 최상위와
   워크트리 등록 경로가 일치하는지 확인하세요. 파일은 그 폴더 기준으로 열고,
   Git·테스트·서버도 그곳에서 실행하세요. 채팅은 작업 폴더에 두고, 기본 경로까지
   일치시켜 달라는 명시적 요청이 있을 때만 채팅 경로를 별도로 설정하세요.
   첫 답변은 카드 요청과 조사 결론을 쉽게 요약하고, 작업 범위(치과·기공소·어드민
   웹, 치과앱, 기공소앱 중 해당 대상), 바로 착수 가능한지, 예상 난이도를 짧게
   알려주세요. 확인할 점이 있으면 누구에게 무엇을 물어야 하는지 적어주세요.
   구현 승인 여부가 불분명하면 조사 결과를 먼저 보고하고 “이제 구현할까요?”라고
   확인하세요. Jira 쓰기가 승인된 경우에만 AI_WORKFLOW.md의 Jira Work Updates를 따르세요.
   개편·네이티브 전환은 기준이 되는 기존 기능과 신규 구현을 먼저 구분하세요.
   제보와 같은 조건에서 첫 화면부터 버튼·경고·재선택·실제 요청까지 비교해
   처음 달라진 지점과 수정 결과를 보고하세요. 근거는 코드·모의·실환경으로
   구분하세요. 기존 기준으로 해결되면 별도 정책 질문을 남기지 마세요.
   사용자가 직접 정리한 상태와 답변은 다시 읽고 보존하세요.
   사용자 담당 하위 카드만 대상으로 하며 미검토는 해야 할 일, 검토 후 미결은 진행 중,
   기존 반영 확인 또는 FE 처리 완료는 Ready for Deploy로 구분하세요. 이미 QA 또는 완료인
   카드는 기록을 위해 되돌리지 마세요. 댓글에는 코드에서 어떤 조건을 어떻게 처리했는지만
   짧게 남기세요. 개발·QA 모두 일반 이력은 첫 줄을 `-기록용- `으로 시작하고
   멘션을 넣지 마세요. 직접 해결할 수 없는 건은 접두사 없이 사용자 본인만 실제
   태그해 필요한 조치를 기록하고
   최종 보고에서 해당 링크만 모으세요. 다른 사람을 태그하거나 상위 카드를
   변경하지 마세요. 진행 중인 일을 짧게 알리고, 화면 검증이 필요해지면 Local Development And User Preview를
   별도 요청 없이 적용하세요. 다른 작업이 쓰는 포트와 기기를 피해서 직접 배정하고,
   검증 시작 시 사용자가 볼 수 있는 주소나 기기명을 한 줄로 알려주세요.
   마무리할 때는 아래 Concise Status Briefings에 따라 보고하세요.”
   Pass the source repository and the full destination, including the task
   folder name. For example, a handoff for `dentlink-client` can specify
   `~/Repository/worktrees/dentlink-client-dl-12345` as the actual Git root.
   The owner completes the path checks in **Git Repository And Worktree Location**
   before reporting setup complete.
5. A project folder organizes sessions and personal materials; a product
   worktree isolates code and Git state. They are separate concepts. Keep one
   active writing session per product worktree, and keep web/app Git histories
   independent. A folder decision never authorizes overwriting another task.
   Every actual Git checkout must follow **Git Repository And Worktree
   Location** below, including small tasks and tool-created worktrees.
6. Apply [New Session Model And Reasoning Default](AI_WORKFLOW.md#new-session-model-and-reasoning-default)
   before creating the session: check the main session's current selection,
   explicitly pass matching `model` and `thinking`, then verify the actual
   applied values. Do not use fixed maximums or old turn settings. If current
   values cannot be verified or matched, ask before creation. Task size or a
   new project folder does not justify independently changing either setting.
   Also apply [New Session Permission Matching](AI_WORKFLOW.md#new-session-permission-matching)
   at creation and check the first turn's actual permissions during registration.
7. Apply **Phone Remote Continuity** below: verify the new session's normal
   registration, project, host, and initial turn, then save its initial
   Git-backed checkpoint without waiting for a separate memory request.

The routing preference does not itself authorize product commits, pushes,
PR changes, merges, deployment, or environment-branch changes. Apply existing
authorization rules to product changes and branch/worktree creation; ask only
for genuinely missing authority or decisions. An explicit per-task instruction
such as "same folder, session only" takes priority over this default.

## Dentlink Lab Translation Work

The user's standing preference, confirmed on 2026-10-06 and **changed on
2026-11-11**. For authorized Lab implementation that adds, changes, or removes
frontend static UI copy, automatically include the ko/en i18n resources in the
code and their verification in the same task. Do not wait for a separate
translation request. This applies to web Lab and the separate Lab app.

- **2026-11-11 change (user instruction, applies to every agent — Codex and
  Claude alike):** The translation Sheet is no longer synchronized. Leave the
  Sheet as it is and manage the added ko/en values well in the code resources
  (web Lab locale JSON; the Lab app's locale files) and verify them. Do not add
  or edit Sheet rows unless the user asks. The earlier rule that a task was
  incomplete without Sheet sync no longer applies.
- **2026-11-20 confirmed (user instruction, every agent):** The Sheet is no
  longer operated at all. The existing ko/en JSON files are the data source of
  truth and only the JSON is maintained from now on. The verification scripts
  (`check:i18n`, `generate:i18n`, `audit:i18n`) are not used either; do not
  offer them as options. Never run web `generate:i18n` / `lab generate:locales`:
  it regenerates JSON from the stale Sheet and would delete 2,086 of 3,682 keys
  (measured 2026-11-20). The Sheet tooling was removed from `dentlink-client` by
  PR #4928 (merged into `release/v1.94.0` on 2026-11-20, squash `471e4032b`);
  older branches may still contain the scripts, but do not run them. Removal plan:
  [web Lab i18n](projects/dentlink-client-i18n.md) top section.
- Read [web Lab i18n](projects/dentlink-client-i18n.md) for `dentlink-client`
  and [Lab app](projects/dentlink-lab-app.md) for `dentlink-lab-app`, and the
  repository's live guide (`lab/i18n/catalog/README.md`, team `CLAUDE.md`).
  Team documents may still describe Sheet sync; the user's 2026-11-11 decision
  takes priority for this user's work.
- The Lab app (`dentlink-lab-app`) already uses its local locale files only;
  as of 2026-11-20 `origin/main` has no translation Sheet step (its
  `googleSheets.ts` is a test-account sheet, unrelated to translation).
- Compare the actual changed copy with existing keys. A scanner finding no new
  strings, or a successful build, does not prove the resources are complete.
  Verify both ko and en values and the affected UI.
- Keep PM wording review and product decisions under their existing ownership;
  do not invent final copy where the requirement is unclear.
- Include this requirement when preparing Lab feature-session prompts. Existing
  product commit, push, PR, merge, and deployment authorization remains separate.

## Existing Windows And Layout

The user confirmed on 2026-11-05 that this applies to all agent screen
interaction, not only local development or this notification-center session.

- Reuse an already open, appropriate window/tab/device screen for the task.
  Preserve its placement, size, monitor/desktop and tab/window grouping as
  far as practical; do not move, resize, maximize, regroup, close/reopen or
  create duplicates merely for agent convenience.
- After the user confirms the current bounded screen-control period under
  **Parallel User And Agent Work**, necessary navigation, tab selection and
  interaction within that period remain allowed. Task authorization alone is
  not permission to take foreground focus. Avoid disrupting unrelated windows.
  If a temporary layout change is necessary, keep it minimal and restore the
  prior arrangement when practical. Explicit user layout instructions prevail.
- For authorized screen verification, failure of the first control tool is
  not by itself a blocker. Try suitable available alternatives before pausing,
  including ADB interaction with the assigned Android emulator. The user gave
  this standing direction on 2026-11-05; do not ask again solely because the
  input method changes. Keep the same task/device boundary and comply with
  higher-priority tool restrictions. If feasible permitted alternatives also
  fail, report the attempted methods, exact blocker and unverified cases.
  Do not claim success from a running process or replace agent verification
  with a request for the user to test instead.

## Parallel User And Agent Work

The user's 2026-11-06 clarification is about working concurrently: after
delegating a task, the user often continues unrelated work. Separate agent
and user interaction surfaces so the agent can work without taking over the
user's tabs, typing, navigation or window focus. This applies whether or not
the user also observes part of the agent's work.

- **Ask before taking over the screen (2026-11-25, all tasks and sessions):**
  assume the user may be working elsewhere. Before changing the foreground
  app/window/tab, opening or arranging visible windows, or using shared mouse
  and keyboard input, briefly state the required surface/action and ask if
  screen control can start now. Wait for an explicit answer. General task
  approval, availability earlier in the conversation, or apparent inactivity
  is not permission for a new takeover period. If control was released or the
  user resumes other work, ask again before taking it back. Once a specific
  period is approved, perform its necessary interactions without repeatedly
  asking for each click. Non-disruptive CLI, connectors and isolated hidden
  browser work may continue without screen-control permission. Tool safety
  restrictions still apply; user availability does not bypass a blocked tool.
- Reuse suitable agent-owned browser sessions/profiles for automation. For
  routine agent-only research and checks, first use the in-app or non-visible
  mode described below. Testing Chrome is an isolation preference, not an
  instruction to display an external window. Avoid
  competing for the same foreground window when an independent control route
  can perform the task. If shared mouse/keyboard use is necessary, obtain the
  explicit current screen-control confirmation above first.
- A request to prepare local preview means the user should be able to inspect
  and operate the result independently, including while Codex is closed.
  Actual execution ownership matters, not only where logs are displayed.
  Keep this distinct from agent-only internal execution.
- Separation concerns usable roles/windows and process lifetimes, not a
  required number of windows, exact coordinates, or automatic creation of
  extra chats/worktrees. Separate browser profiles still share server-side
  effects when using the same account; verify the scope of mutations.

## Local Development And User Preview

- **App device test environment (2026-11-23 user rule):** Unless the user says
  otherwise, simulator/emulator checks always use a **local DEV build**
  (`yarn ios:dev`, `yarn android:dev`) with the DEV API and the keychain DEV
  test accounts. Do not build a STG debug app for local checks. STG remains the
  deployment/QA target for CodePush and reporting; this rule only sets the
  local test environment.

The user confirmed these two local execution modes on 2026-11-05. Apply them
across projects; they replace the earlier blanket prohibition on IDE terminals.
The difference is where services run and how the user observes the work, not
the required implementation or verification quality.

- **Codex 단독 개발:** When the user is not directly watching local work,
  Codex may run development services and web checks through its own terminal
  and browser tools. This default also covers research, document browsing and
  automation, not only development. Prefer available in-app or non-visible
  browser execution; do not repeatedly open external windows for routine
  checks. The IDE does not need to be arranged for the user.
- **사용자 로컬 확인:** Choose a setup that provides the inspection and
  control the user needs, rather than reproducing a fixed list of programs.
  Web is the user's primary area: expose **current code changes, service
  commands/logs, and the changing rendered page**. Cursor + its integrated
  terminal + regular external Chrome is the familiar current default, not a
  mandatory combination; another editor, terminal or browser arrangement is
  acceptable when it serves those purposes better. For apps, expose **the
  changing device screen, debugging information/control, and execution
  commands/logs**. Reactotron is the user's familiar app-debugging surface;
  appropriate project-supported alternatives or complements may serve that
  role. Do not reduce app preview to a device screenshot and Metro alone.
  An app IDE is optional unless code inspection is requested. Keep the paired
  iOS/Android runtime aligned, and keep actual execution independent of Codex.
  An external log viewer alone does not make a Codex-owned process independent.
  Respect explicit per-task preferences without changing unrelated setups.

**On-demand view during verification (2026-12-03).** For a live web or app
check, choose a setup that the user can inspect while the check is running,
even in solo mode. Keep the checking session's current state accessible:
- For live web verification, run the actual project from the owning session's
  worktree on a local port distinct from other sessions. Open its URL directly
  in that session’s Codex in-app browser and perform the checks in that same
  tab. Keep it available during verification and share its URL and the check
  at the start. A separate relay, recording or demonstration page does not
  provide this direct view. If the tab cannot be used, explain the limitation
  before choosing a different setup.
- If using mock API responses, say so before testing. Report UI or export
  results against those responses separately from actual DEV API verification.
- For a native app check, use a supported in-chat live device view when it
  shows the actual running app and can be opened on demand. Otherwise launch
  the external iOS Simulator or Android Emulator independently of the chat,
  with a viewable window in the background. Identify the device to the user
  and preserve their focus. A mobile web page, screenshot or recording does
  not provide live native preview.
- In the owning chat's progress update when the check starts, say what is
  being tested and how to see it, e.g. the web address or device name. Keep
  focus on the user's current work. Ask before switching their foreground
  window or taking input. If the environment supports only logs or stills,
  disclose that limit before proceeding with a visual check.
This applies when a live surface is actually being tested; automated tests
and static checks do not require a new browser or device. The normal cleanup
policy applies once that verification ends.

Use the user's stated intent to select the mode without repeatedly asking.
The default is **Codex 단독 개발**. Prepare the visible, independently operable
user-preview composition only when the user asks to inspect locally; do not
ask the user to choose the execution mode for each task. This is the user's
2026-11-06 clarification. Existing suitable environments may be reused in
either mode. Both follow the risk-based app verification policy in
DEVELOPMENT_STYLE.md; neither requires device testing after every edit.
If the user requests manual IDE startup, supply the exact checkout and commands
and reuse that setup. If the familiar tool is unavailable, use a suitable
alternative that preserves the required inspection/control, and explain any
material gap rather than silently substituting a Codex-owned internal server.

For direct app preview:

- The user's 2026-11-06 clarification requires actual execution independent
  of Codex, not merely an external window that reads Codex-owned logs. Start
  Metro and the emulator/device-launch commands from a user-accessible terminal
  outside Codex (the current default is macOS Terminal) or the native macOS
  application. Do not leave a long-lived emulator attached
  to a Codex exec session when handing local preview to the user. Codex exit
  must not be the intended lifetime boundary for this preview.
- Verify both the live screens/connections and execution ownership. Metro
  and debugging-tool connections are separate: when preparing user preview,
  start Reactotron (or the selected debugger) before the apps where practical
  and verify both iOS and Android are connected. A running debugger window or
  one connected device is insufficient. Reconnect a disconnected client without
  restarting the app when possible; report any remaining device-specific gap.
  For direct user preview, leave the Reactotron device connection selector
  expanded so both devices and the selected timeline are easy to identify.
  Timeline shows the selected device's logs, not an aggregate of both. If the
  tool does not persist the expanded state, reopen it during setup rather than
  modifying the installed debugger. The user confirmed this on 2026-11-06.
  The user explicitly confirmed this requirement on 2026-11-06. Metro
  and an Android emulator launched from Terminal should have the appropriate
  Terminal shell/TTY ancestry. CoreSimulator/ADB services may normally be
  launchd-owned; they need not be forced under the terminal. Distinguish this
  ownership check from an actual Codex quit/reopen survival test, and do not
  claim the latter unless performed. Do not quit Codex to test without the
  user's instruction.
- Reuse a suitable idle external terminal; do not interrupt unrelated work.
  Run from the verified checkout and label the terminal with the product,
  environment and Metro port. Keep it running when the user asks to leave
  the apps open. Optional local log mirroring may be retained; distinguish
  stopping a `tail` viewer from stopping the actual Metro command.
- One product's iOS simulator and Android emulator normally share one Metro
  process/port and therefore need only one Metro terminal. Terminal count
  follows independently running products/sources, not the number of devices.
  Clinic/Office and Lab need separate Metro processes/ports when both products
  run concurrently. One Metro does not mean only one terminal may exist:
  additional Terminal windows for independent emulator or iOS launch commands
  are explicitly allowed when useful. Avoid duplicate servers or unnecessary
  permanent build terminals merely to reach a window count.
  The user's further 2026-11-06 clarification is to keep extra windows only
  for continuing execution or useful live logs. An iOS launch command normally
  finishes while the simulator/app runs independently; its idle terminal need
  not remain open. On a fresh setup, run the one-time iOS launch in a suitable
  terminal before starting the long-lived Android emulator in that same window.
  Keep Metro separate, and add native log/build terminals only when needed.
  Do not restart already-running services merely to consolidate their windows.
- Treat the familiar app/web setups as examples of a readable composition,
  not fixed tool combinations, exact coordinates or a required desktop/Space.
  Make the relevant code, debugging, terminal and live-screen surfaces easy
  to inspect. Preserve suitable existing placement/grouping without unnecessary
  rearrangement. When the user explicitly finalizes a layout, record its actual
  window positions/sizes and prefer that exact arrangement on the same display
  setup; approximate its relative placement if the display environment differs
  or exact restoration is unavailable. The user finalized the app and web
  preview layouts on 2026-11-06; their measured references are in the
  notification-center checkpoint. Do not move windows merely to capture this reference.
  This visual composition is not required when Codex is working internally
  without a request to prepare the user's local preview.

In both modes:

- Verify the exact checkout/branch, service working directory and port. Reuse
  matching servers, browser/device sessions and terminals; avoid duplicate
  services or interference with another task's processes.
- Follow [Existing Windows And Layout](#existing-windows-and-layout). Do not
  rearrange or rebuild the workspace merely to match a fixed layout.
  In user-preview mode, inspect the actual displayed service/device; a live
  process or a different headless browser alone does not prove that window works.
- Select app simulator/emulator checks under the risk-based
  [App Screen Runtime Verification Before Merge](DEVELOPMENT_STYLE.md#app-screen-runtime-verification-before-merge)
  policy (2026-11-16). Initial feature development, an explicit request, or a
  concrete runtime risk justifies device verification; routine low-risk changes
  normally use tests/static checks and unchanged runtime evidence. When needed,
  check only affected conditions/platforms. A setup-only check is not full QA.
- Keep services and windows needed for the active development/preview loop
  available until they are no longer needed or the user requests shutdown.
  This mode choice does not authorize additional product, PR or delivery work.

### Web Browser Automation Preference

The user's 2026-11-13 clarification separates **visibility** from **browser
isolation**. It updates the 2026-11-06 Testing Chrome preference; choosing a
test browser does not require a headed external window.

- For ordinary agent-only research, link inspection and automated checks,
  use suitable connected read tools first, then an available in-app browser or
  non-visible/headless browser mode as needed. Choose a method that can provide
  the required evidence; an in-app browser is not guaranteed to be available
  or sufficient. Respect the selected tool's supported APIs and restrictions.
- Use a visible external browser when the user requests an external screen,
  direct local inspection or live observation, or when the specific check
  genuinely requires visible/native browser interaction. Routine investigation
  is not itself a request for user-preview setup. If visibility is technically
  necessary, state the reason briefly; ask only when the need or interaction
  with the user's work is unclear. Do not repeatedly ask for the normal mode.
- For isolated browser automation, prefer Chrome for Testing or a compatible
  test Chromium in the selected visibility mode. If it cannot perform the
  check, use an available permitted regular-Chrome or computer-use route when
  appropriate. Browser/profile selection and display mode are separate choices.
- Reuse a suitable agent-owned browser/context/tab through the related task.
  Avoid repeated launch/close cycles, activating the app, taking focus or
  opening duplicate windows between lookup steps. Do not stop another task's
  browser or the user's preview to apply this preference. Release only your
  own unneeded temporary resources at a sensible task boundary.
- A tab option such as `visible: false` or a requested headless mode alone is
  not proof that the tool's browser startup causes no external window/focus
  change. If it still flashes or activates an external app, avoid repeating
  that startup path and use a supported less disruptive route or explain the
  limitation. Do not promise invisibility that has not been established.
- Prefer a separate automation browser/profile so the user can continue in
  regular Chrome without competing for tabs, clicks, input or navigation.
  Reuse a suitable existing test browser before opening another. Preserve the
  user's regular windows, layout and login; a separate browser does not require
  another local server.
- When the visibility decision above requires external interaction and the
  test browser cannot perform the check, use regular Chrome through an
  available permitted automation method, then computer-use/mouse-and-keyboard
  interaction if needed. Verify the actual
  task environment and page rather than assuming every method has equivalent
  evidence. Do not change browser security/automation settings without user
  authorization. The user explicitly authorized enabling regular Chrome's
  Apple Events JavaScript option on 2026-11-06; verify it by executing a harmless
  read, not only by clicking its menu item.
- Separate profiles isolate browser state, not server data. Shared test
  accounts, affiliation activation and server writes can still affect each
  other; coordinate those operations and restore test state where appropriate.
- Use the approved dedicated test login/session storage. Do not copy the
  user's general profile or extract its credentials to populate the test
  browser. A control banner's presence or absence is not proof of the control
  mechanism or test coverage.
- Report which browser was exercised. A passing test-browser check must not
  be described as interaction in the user's regular Chrome window. A direct
  user-preview request still requires checking the actual displayed window;
  in-app/headless checks do not replace that evidence. Mandatory app runtime
  verification and explicit headed E2E/UI requests remain unchanged.

### Paired iOS And Android Environments

The user's 2026-11-05 instruction applies across projects, in both solo and
parallel work and in both local execution modes.

- Treat the iOS simulator and Android emulator as a pair for each product.
  Keep both on the same task's checkout/worktree, branch and current source
  revision, with the same backend environment and compatible development builds.
  Platform-specific bundle IDs and native build details can naturally differ.
- When switching tasks or products, switch the pair together and verify both
  actual app/server connections and visible screens. A branch name, running
  Metro process or matching app name alone does not prove the pair is aligned.
  Do not leave one device connected to the previous task after a handoff.
- For concurrent app tasks, including two branches of the same app, reserve
  resources by session and worktree when runtime verification is needed.
  Check existing ownership and reuse idle compatible devices. Each worktree
  runs its own Metro on a free port; iOS and Android for the same worktree
  share that Metro. Allocate a distinct iOS simulator UDID or Android AVD
  and ADB serial per active session and platform. Record the IDs and port
  in the owning chat. Target install, launch, port mapping and cleanup to
  those devices, and verify the app loads from that worktree's Metro and
  uses the intended backend environment.
- If device slots or host resources are insufficient, coordinate sequential
  use. Leave another session's active devices and ports alone. Hand over a
  shared pair as a unit. The existing risk-based rules determine which
  platforms actually need to run.
- Preserve existing windows, login state and task boundaries. Pair alignment
  is an execution rule, not a requirement to repeat unrelated QA: keep runtime
  verification proportional to actual code impact under DEVELOPMENT_STYLE.md.

## Same-Task Worktree And Branch Continuity

User instruction, 2026-11-27, across projects and agents: keep the user's
existing working location stable for one logical task in one repository.

- Reuse that task's one local checkout and canonical branch throughout
  implementation, review, feedback and release integration. A changed PR base,
  release conflict or desire to preserve previous code is not by itself a
  reason to create a second checkout or a second competing canonical branch.
  Separate product repositories and independently owned tasks remain separate.
- For Dentlink, a normal `feat/<Jira>` starts from the documented shared base
  and stays the task branch when targeting a release. Integrate necessary base
  changes and resolve conflicts on that branch within the existing approval.
  Do not append `-release-v...` to the active feature name merely because its
  PR now targets that release, or keep a frozen "original" while continuing
  the actual task in another delivery branch/worktree.
- For Dentlink web and the Lab app, feature branch continuity ends once
  the feature PR has merged into a release (user clarification, 2026-12-15).
  Treat later fixes as release QA. Reuse the checkout and create a fresh
  branch from the latest remote tip of the release that received the change.
  Target that same release in the follow-up PR. Verify the merged PR base,
  the new branch starting point and the follow-up diff. Reusing a branch
  after a squash can put old commits back in the review list, as in DL-17718
  PR #70 and DL-17717 PR #5072. This rule does not authorize changing
  existing PRs.
- If genuine parallel development or another concrete constraint requires a
  same-task split, explain why the existing checkout cannot serve it and obtain
  approval before creating it. Do not infer approval from a request to prepare
  a release PR, preserve previous work, review, or verify integration. Explicit
  task-specific instructions, including separately authorized deployment-only
  preparation, continue to take precedence.
- Preserve recovery evidence with existing commits/remote history or an
  explicitly needed backup ref; a backup branch does not require another
  checkout. Do not leave extra local working copies as a backup. Respect an
  explicit request to remove task-owned local backups, while preserving other
  tasks and any unclassified changes until ownership is clear.
- Before branch switching, renaming, relocation or cleanup, check this chat's
  attachments, `git worktree list`, the exact path/branch/HEAD, upstream and
  staged/unstaged/untracked state. Never bypass occupied-branch protection with
  `--ignore-other-worktrees` to produce two writable copies of the same branch.
- When consolidating an already split task, move the verified final branch and
  all required changes into the user's intended existing checkout. Verify code
  identity and PR head/base. If the chat's saved cwd would be deleted,
  reconnect it to a surviving directory before removing that checkout. Use the
  required managed-worktree cleanup tool where applicable. A primary-checkout
  protection error must not be bypassed with filesystem deletion, direct
  runtime-database edits, a symlink, an empty old folder or another new worktree.
- Report completion only when the task has one remaining local checkout, the
  canonical branch is checked out there, and the chat still has a usable directory. If tooling blocks the last step, state the exact remaining
  folder and required user action; do not claim the duplicate was removed or
  the missing-directory warning was fixed. Give the user one unambiguous
  working path and branch, and record any pending app-path cleanup separately.

## Git Repository And Worktree Location

User instruction, 2026-11-25, mandatory across every project, agent and
device: keep all actual Git repositories and worktrees in the one existing
local repository root. This applies to creation, cloning, relocation,
recovery and cleanup, not only to where folders are displayed.

- Resolve the device's existing root before any Git checkout setup: the
  office Mac uses `/Users/parkjongsun/Repository`; another device may already
  use `~/repository`. Preserve its actual path and casing rather than making
  a second root. If there is no identifiable existing root, ask once instead
  of choosing an arbitrary location.
- From 2026-12-04, keep original checkouts, including the single
  `codex-personal-context`, directly under the repository root. Place every
  **new linked worktree** exactly at `<repository-root>/worktrees/<repo>-<task>`.
  The task folder is the Git toplevel. For a `dentlink-client` task, `admin/`,
  `clinic/` and `lab/` are direct children of that folder. Each additional
  repository for the same task gets its own sibling checkout.
  Existing worktrees and their chats keep their current paths through their
  normal lifecycle. Do not move them just to adopt this layout. Never treat
  `~/.codex/worktrees`, another hidden directory, temporary paths, Documents
  or Downloads as an acceptable ongoing Git work location. An application
  project/session grouping is separate from the code checkout location.
  Chats in the main project are not exempt or prohibited from owning needed
  worktrees. Keep only one local `codex-personal-context` checkout; it is the
  shared personal guidance/history repository, not a per-chat product copy.
- A tool default does not change this rule. Prefer a creation method that
  supports the approved root while obeying required tool usage. If a required
  managed-worktree tool can only allocate a staging path elsewhere, relocate
  the newly allocated checkout to the exact agreed destination with Git-aware movement,
  hand the real destination to its owner, verify its Git registration, and
  remove the stale attachment before code editing or execution. Do not leave
  an active or duplicate checkout at the staging path. A symlink or Finder
  shortcut in Repository does not satisfy the location requirement.
- For Codex managed worktrees, configure **Settings > Worktrees > Worktree
  root** to the device's `<repository-root>/worktrees/` before creating new
  work. The office Mac uses `/Users/parkjongsun/Repository/worktrees`. On a
  different host, verify that host's configuration before its first new
  worktree. This setting selects the common parent only. When the tool generates
  a wrapper and a repository subfolder, allocate under a distinct staging name
  so the final task path is free. Use `git worktree move` on the new checkout,
  verify the final path there with Git and use it as the session's worktree.
  Preserve other worktrees and their tool metadata.
  Create/attach the checkout in its owning work chat, not in the general main
  chat for later transfer: `create_worktree` changes the caller's persisted
  cwd, and moving/removing its attachment may leave that cwd invalid. Do not
  bind the main chat to another task's product checkout as setup scaffolding.
- User decision, 2026-12-07: keep work chats grouped in 작업 폴더. For each
  assigned repository, run `git rev-parse --show-toplevel` in the proposed
  checkout and compare it with the registered path in `git worktree list
  --porcelain` and the exact handoff path. Once they match, use that root for
  file access, edits, Git, tests and servers (absolute paths or an explicit
  command `workdir`). This completes routine setup, even when the chat's
  saved cwd remains the existing repository parent. No routine chat rebinding,
  screen control, CLI restart, manual setup request or follow-up polling.
  Only an explicit request to match the saved cwd calls for separately setting
  and reading it back. A genuinely missing directory is handled below.
- When giving the user a checkout location or run instructions (2026-12-21),
  verify the Git root with `git rev-parse --show-toplevel` and `git worktree
  list --porcelain`. Read `git branch --show-current` in that checkout.
  Show **워크트리** (exact path) and **브랜치** (current name) on separate
  lines. Use the verified path in links and `cd` commands. Switching branches
  leaves the folder name unchanged. Never derive a path from a branch name
  or copy a branch suffix such as `-8` into the reported path.
- User report, 2026-11-25: after relocation a chat may show "현재 작업
  디렉토리가 없습니다" when an old directory reference remains. Treat this
  as an incomplete chat connection to fix through supported attachment/project
  tools or UI. Do not recreate an empty old directory, restore a hidden
  checkout or add a symlink merely to hide the error; do not directly edit
  runtime databases. If the supported mechanism cannot update persisted cwd,
  report the specific limitation and necessary user action, rather than
  guaranteeing the warning is gone. When the user has already asked the
  owning sessions to fix it, the main does not duplicate those requests or
  start polling them.
- User's final 2026-11-25 priority: the long-lived main must have a usable
  directory without the warning. Existing feature chats may keep their warning
  until completion/archive; do not repair them en masse. New task chats must
  start in a directory that exists; the shared project directory is suitable.
- For an existing linked worktree, coordinate with its single writing owner,
  stop only its affected processes when necessary, preserve HEAD/branch/index,
  tracked/untracked/ignored files including opaque local env, then move and
  verify Git registration and preserve any chat directory affected by the move. Do not move another
  session's live filesystem behind its back, lose staged changes, commit
  work merely to move it, or use a destructive reset to bypass preservation.
- A main checkout cannot be moved with `git worktree move`. When moving an
  active feature out of it, the owner prepares a new linked worktree under
  the approved root, transfers only its owned work with staged/unstaged and
  untracked state preserved, verifies equality, and only then removes the
  transferred copies from the source. Preserve unrelated changes and apply
  Local Env Inheritance. Do not broaden migration into code changes, remote
  branch/PR mutations, deployment, or deletion of unrelated backups.
- Cleanup records and inventories must use the real location under this root.
  Verify obsolete source registration/attachments are gone and retain needed
  history. Git's required administration metadata in an agent runtime home is
  not a separate product working copy and is not a reason to delete runtime
  state. Only the user may explicitly change this location policy.

The user's current migration order also moves the active label/sticker task
out of the Dentlink web main checkout into its own worktree. The existing
feature session keeps ownership; this does not authorize extra polling after
the main sends its migration instructions.

## Local Env Inheritance

The user approved opaque local env inheritance on 2026-10-29 and clarified
automatic coverage for every new worktree on 2026-11-23. Apply the scope below
across future sessions without asking again for the same local copy.

**User reaffirmation, 2026-11-23:** apply this automatically
whenever an agent creates a new worktree for local work, not only when local
runtime setup is separately requested. Copy every Git-ignored, untracked local
`.env*` file of the repository (except `.env.example`/`.env.sample` and files
inside dependency or build output such as `node_modules/`, `.next/`, `dist/`,
`build/`) from the main worktree to the same path in the new worktree, right
after creating it. Claude Code uses `~/.claude/scripts/copy-worktree-env.sh
<main worktree> <new worktree>`, which never prints contents, skips existing
destination files, and verifies Git ignore and byte equality. The repository
team rule (agents do not read, create from values, edit, or restore env
values) is otherwise unchanged; this copy is the user's personal local-machine
exception.

1. Verify the main worktree and assigned target belong to the same repository.
   For a newly created worktree, include every eligible local env file defined
   above, rather than limiting inheritance to the service being launched.
   A new session using an already-prepared checkout does not require recopying.
2. Copy existing files as opaque files, preserving their contents. Do not
   open, print, parse, summarize, or change values; do not reconstruct missing
   files from Git history, process environments, logs, or `.env.example`.
   Use independent copies so target edits cannot change the main worktree.
3. Confirm source and destination files are Git-ignored and untracked before
   writing. Skip existing destination files; report differing files without
   overwriting them or making value backups as part of routine inheritance.
   Preserve other sessions' setup and keep restrictive permissions.
4. Verify the copied files exist, match without exposing contents, and remain
   outside the staged/committed file set. If the verified main worktree lacks
   the required files, report that specific gap for human preparation without
   guessing values or requesting their contents in chat.
5. When local execution is also in scope, verify the server's actual cwd and
   port and restart only the relevant server if needed. Env inheritance alone
   does not require starting servers or repeating QA. Report application
   readiness separately from login, API behavior, and feature QA; preserve
   servers and worktrees the user is currently using for local verification.

**User exception, 2026-11-11 (home Mac setup only):** with no verified main
worktree env on the newly prepared home Mac, the user explicitly instructed the
agent to fill local web env from each `.env.example` key list with values from
Git history. The agent rebuilt service and e2e env from the last tracked
version (`2fb2fdc50^`) without printing values, and compared them only for
equality with the GitHub `*-dev` Variables. This was a one-time instruction for
that device, not a change to the default rule above. The user later confirmed that the
team rule in `dentlink-client/CLAUDE.md` (agents do not read, create, edit, or
restore actual env values) is the standard; this was a one-off instruction only. Details are in
`projects/dentlink-fe.md` under the home Mac entry.

This is a narrow, explicitly authorized exception to older guidance that
delegated all local env preparation to a human. Actual values remain
human-managed: no GitHub Variables/Secrets access, value editing, secret
recovery, external transfer, or production/deployment configuration changes
are authorized by this rule. It does not bypass tool-enforced restrictions.

Keep this rule in the Git-backed personal context and sync its AGENTS.md
entry point and this file through `setup-local-codex.sh`. An already-running
session must read the refreshed guidance when resuming; a successful file
sync alone is not proof that all running sessions reloaded their instructions.

## Reusable Local Test Login

The user authorized reusable local test-account sessions and, when needed,
stored test-account passwords on 2026-11-03. This applies across projects and
sessions; do not ask the user to sign in again when an authorized, valid local
test session can be reused.

- Prefer a dedicated persistent browser profile or the existing simulator /
  emulator app login. Keep product, environment, and account roles separate;
  verify the actual environment and role before testing. A test login does not
  authorize unrelated data changes, production actions, or deployment.
- Store reusable browser profiles and authentication state outside all Git
  repositories, under a restricted local directory such as
  `~/.local/share/codex-test-sessions/<project>/<environment>/`. Use directory
  permissions `0700` and standalone authentication-file permissions `0600`.
  Do not place reusable state in `/tmp`, publish it, or attach it to reports.
- Prefer reusing the dedicated profile in place. When preserving a temporary
  profile created for this work, close that browser normally before moving it,
  then reopen and verify the retained login. Do not copy or inspect the user's
  general browser profile or extract its saved passwords/cookies.
- A dedicated test browser's authentication state may be exported without
  closing the user's inspection windows. Verify reuse in a separate test
  context before reporting it as saved; a nonempty file alone is not proof of
  a usable login. Do not print its contents.
- If password-based automatic login is needed, use an explicitly identified
  test credential in macOS Keychain or the project's approved local credential
  store. The user's instruction authorizes this local reuse; it does not mean
  a password has already been provided or saved. If no credential exists,
  obtain the initial entry through a secure local UI rather than a chat, Git
  file, command-line argument, or logged output. Never print credential values.
- Record only the profile location, environment, role/purpose, and the
  nonsecret credential-store reference in personal context. Keep actual
  passwords, tokens, cookies, and browser state out of Git-backed context,
  product code, screenshots, logs, and cross-session messages.
- Reuse valid sessions first. Ask for login only when the saved session is
  absent/expired or interactive authentication is required. Do not reset app
  data, erase simulators, or delete the saved profile as routine cleanup.
- Local preservation supports chats on the same execution Mac. It does not
  establish that credentials were synchronized to another computer or that
  every role has been tested. Report saved login state and saved password as
  distinct facts.

- Live DEV API checks (user, 2026-11-12): when a task needs the real DEV response, log in yourself with the stored keychain test accounts (references in `~/.local/share/codex-test-sessions/dentlink/development/secure-login-entry/keychain-references.json`; app login `POST https://dev-api.dentlink.io/app/auth/login` with `Service-Type`, then `Authorization`/`Employee-Id`/`Employer-Id` headers) instead of asking the user for responses or stopping at "a token is needed". Never print passwords or tokens. Example script: `dev-notification-settings-get.py` in the same folder.

## Main Worktree And Feature Session Model

For Dentlink Jira intake, follow **New Work Intake And Session Routing** above.
For other projects, follow their recorded preferences and isolation needs.

For repositories where the user keeps a long-lived main worktree, treat its
Codex session as the repository administrator and `master` management session
when that role is needed. For Dentlink this is subordinate to the frontend
top-level coordination model above.
That session may keep `master` synchronized, inspect repository-wide state,
create and remove worktrees and branches, prepare new feature environments,
and handle work that explicitly belongs to the main worktree. A Dentlink
feature session uses the main checkout only if the user chooses that exception
and the checkout is available.

Apply **Local Env Inheritance** above when preparing a new feature checkout
for local execution. Creating a worktree alone does not prepare its runtime.

After investigation, use the following implementation flow when the user asks
to proceed. Reuse the already prepared session and checkout where applicable.

1. Verify that the assigned checkout is clean and fetch the remote. For
   ordinary new `dentlink-client` work, use the latest `origin/master` under
   Dentlink Release-Train Branch Strategy below. The base is already decided
   by the user's standing instruction; an upcoming release version does not
   require another confirmation. Synchronize local `master` only through a
   fast-forward-only path. Other repositories use their own documented base.
2. Confirm that the requested feature branch and folder do not already exist.
3. Before creating or editing anything, inspect the Jira card, its parent,
   children, comments, and accessible linked sources together with the closest
   current production code. Report the understood scope, evidence gaps, and
   only the questions that materially affect implementation.
4. In each affected repository, create the dedicated `feat/<Jira>` branch
   and its worktree from the requested or default base under the device’s
   `<repository-root>/worktrees/<repo>-<task>`, following **Git Repository And Worktree
   Location**. Push and set upstream
   only when the user requests remote setup.
5. Create or open one Codex session for the logical feature and explicitly
   assign every affected repository/worktree to it. Keep coordinated web and
   app work in that session by default; use **New Work Intake And Session
   Routing** for justified exceptions instead of splitting by repository or
   execution device alone.
   For a new session, match and verify the main's model, reasoning, execution
   permissions and approval policy under the creation rules in `AI_WORKFLOW.md`.
6. From the main session, give the feature session a copyable startup prompt
   containing the user's common working style, personal-context read order,
   repository and permission boundaries, validation/reporting rules, exact
   worktree/branch/upstream/HEAD state, and any relevant local-environment
   warnings. Include the **Branch Naming And Draft PR Metadata** requirements
   from `DEVELOPMENT_STYLE.md`: permitted names only for every branch purpose,
   no agent prefixes, and Draft state + `DRAFT` label + exact `[WIP] ` title
   prefix (one space after the closing bracket).
   For Jira/Confluence work, include the canonical **Atlassian Connection
   Selection And Recovery** reference in `AI_WORKFLOW.md` in the handoff.
7. Pass the user's original request, source links, verified requirements,
   unresolved questions, and authorization scope to the feature session.
   Deliver the startup prompt directly when the user has requested the
   handoff; do not require them to paste the same information again. If manual
   delivery is needed, provide the prompt in a copyable code block.
   Confirm successful delivery once, record the handoff, then leave execution
   and reporting to that session. Apply the no-automatic-monitoring rule above.
8. At authorized cleanup, verify saved commits, dirty/untracked/ignored files,
   owned processes, and session ownership before removing a local worktree or
   branch. An open PR alone does not require keeping a disposable local
   checkout when its commits are preserved remotely. Keep remote branches and
   PRs unless their change is separately authorized.

For cleanup requested on the basis of completed releases, the user's
2026-10-16 clarification is controlling: remove only completed work from a
past release that already reached production. Preserve the original feature
work branches and their needed worktrees for the current unfinished release
train, even when their PRs have merged into that release. The user clarified
that this retention/restoration request concerns original work branches, not
every temporary derivative created for partial fixes or QA after release
integration. A completed derivative may be cleaned up within authorized
cleanup after its changes are verified in the target branch and no active
work or unresolved dependency needs it; an unfinished derivative remains
protected. Do not infer the role from the branch name alone. At the time
of clarification, web `release/v1.89.0` is current work/release waiting, not a
cleanup target. Compare deletion candidates against all PRs for the current
release, including merged PRs, and current work ownership. A separate explicit
approval to discard an obsolete experiment is not proof of production release.
For apps that reuse a release branch for CodePush, verify the specific work's
delivery and active use; the release name alone does not establish completion.
The disposable-local-checkout exception above does not override preservation
of the original active work and its needed worktree.

The Dentlink FE top-level session remains responsible for cross-feature
coordination. Each feature session owns edits, checks, commits, pushes, and PR
work only inside its explicitly assigned repository/worktrees and within the
user's authorization boundaries. A main-checkout session may assist with
repository administration when needed.

## Worktree And Session Improvement Backlog

Treat the user's AI-assisted development workflow as a durable personal skill
that should be reviewed and improved over time, independently of any one
product feature or Jira card.

The current operating model is intentional and valid:

- Map each Dentlink implementation task to a feature-session scope by default,
  with a separate branch for each affected repository. Choose project folders
  and worktrees under **New Work Intake And Session Routing** above.
- Keep long-lived main checkouts available for repository administration,
  shared branch synchronization, release ownership when appropriate, and
  requested worktree lifecycle management; they are not permanent session
  boundaries.
- Keep implementation ownership in the worktrees assigned to that feature
  session so parallel AI work does not mix code state or task context.
- Keep this ownership model without treating it as mandatory worktree creation.
  Do not change the user's checkout preference merely because another tool
  offers cloud sandboxes or automatic branch creation.

The following are recorded improvement candidates. They are not instructions
to implement immediately:

1. Maintain a lightweight worktree registry containing path, purpose, current
   branch or detached revision, base, intended PR target, owning session, and
   lifecycle state.
2. Keep one active writing session per worktree. Additional sessions may
   inspect or review the same feature, but simultaneous writers require an
   explicit coordination decision.
3. Give each checked-out release branch a single owning worktree. Other
   worktrees that only need the same release revision should prefer a detached
   `origin/release/...` checkout.
4. Consider a small, non-mutating preflight command or script that reports the
   exact path, branch, upstream, dirty state, ahead/behind counts, worktree
   ownership, base, and intended PR target before work starts.
5. Standardize closeout checks around remote preservation or merge evidence,
   dirty state, squash-merge-aware tree verification, personal-context update,
   and safe branch/worktree cleanup.
6. Track non-Git resources that can still collide across worktrees, especially
   development-server ports, `.env.local`, Playwright outputs, test accounts,
   dependency/build caches, and long-running processes.

Keep these candidates as a living improvement backlog. Do not create scripts,
manifests, or new process requirements solely because they appear here. When
the user chooses to try one, evaluate the real benefit and operating cost,
then promote, revise, or remove it based on actual use. Record meaningful
changes in `MEMORY_CHANGELOG.md` so the evolution of the workflow remains
recoverable across devices and future AI sessions.

## App Deployment Handoff

This is standing guidance for every app project and session, confirmed by the
user on 2026-11-05. Follow it proactively after each authorized app deployment;
the user should not have to ask whether the change can crash or which screens
need a human check.

- Brief in the order **completed work → current effect → remaining work**.
  Identify the app/environment/platform and delivered version or OTA label;
  include branch/revision when it helps identify what was shipped. Distinguish
  upload/activation from actual device receipt and store release.
- By the user's standing 2026-11-09 rule, successful authorized CodePush
  publication/activation completes the app delivery task. Confirm the command
  result and intended deployment metadata, then report and stop. Do not wait
  for device uptake or start post-deployment monitoring unless separately asked.
  This does not replace runtime checks justified by the current change risk
  or turn unobserved device receipt into a verified fact.
- State the crash/regression assessment with its code-based reason and completed
  agent verification. Say no new issue was found within the checked scope when
  that is the evidence; do not promise zero risk or infer safety from line count.
  Reuse the proportional final-code verification under
  [App Screen Runtime Verification Before Merge](DEVELOPMENT_STYLE.md#app-screen-runtime-verification-before-merge).
- Complete the relevant Codex simulator/emulator checks before handing a crash
  or runtime concern to the user, including concerns found in a later code
  review. Reuse adequate final-code evidence under the rule above. Request user
  inspection only when a concrete verification gap still requires their device
  or direct observation. State what Codex already checked, why user inspection
  remains necessary, and only the relevant screens, entry paths, actions and
  expected results in a short checklist. Include roles, platforms or device-only
  conditions only when the change actually depends on them. For a simple
  label-visibility fix, keep any remaining check to the affected home/list labels
  and dates, without adding unrelated permission, detail-navigation or full-flow
  QA. If no additional manual check is needed, say so instead of inventing one.
- Record the user's deployment confirmation as user-confirmed evidence with its
  stated scope. Do not turn a general confirmation into proof of both platforms,
  every screen or agent-observed OTA receipt, and do not re-request confirmation
  or start extra polling without a concrete need. When asked to wrap up and wait,
  save the checkpoint and stop. PR review/merge, production and store delivery
  retain their separate authorization boundaries.

## Dentlink App Release And Delivery Policy

This is the user's standing app policy, corrected on 2026-10-29. It applies
independently to `dentlink-app` (Office) and `dentlink-lab-app` (Lab); the web
release-train policy below is unchanged. Details and source coverage belong
in [App onboarding and delivery](projects/dentlink-app-onboarding.md).

For iOS and Android deliveries, use the app developer's matching Yarn script
from the target revision's root `package.json` (user instruction, 2026-12-14).
Check the product, environment and platform before running it. Run deliveries
one at a time. Do not substitute direct Fastlane, `bundle exec fastlane`, Gradle,
Xcode or Revopush commands for the package script. A failure in a substitute
does not establish a package-script failure. Report the actual script and
stage reached. Preserve Slack read-only and signing restrictions. If the
requested target cannot be served by the scripts, explain the gap before
changing the delivery method.

For Lab iOS Development TestFlight delivery, check the
[signing procedure](projects/dentlink-app-onboarding.md#기공소앱-ios-개발-testflight-서명)
before archiving. Reuse the verified temporary profile selection only for
the same signing mismatch and within the current authorization. Keep the
package script, deployment target and project settings intact.

Before final human QA handoff and merge readiness, apply the risk-based
[App Screen Runtime Verification Before Merge](DEVELOPMENT_STYLE.md#app-screen-runtime-verification-before-merge)
policy. The user's 2026-11-16 update replaces the blanket device-run requirement:
initial features, explicit requests, and concrete runtime risks warrant device
checks; low-risk changes can rely on focused tests/static checks and reusable
prior evidence. Do not turn a new commit, review fix, or base sync into automatic
full QA. Report any necessary but unverified case without claiming completion.

The user's 2026-10-29 instruction replaces the earlier develop-based policy
for **both Office and Lab**: `main -> feat/<Jira> -> release -> main`, the same
release-train concept as web with `main` as the stable app branch. The
2026-10-12 handoff remains historical reference where it differs. This does
not itself retarget existing PRs or authorize merges, deployment, or cleanup.
The `feat/<Jira>` spelling above incorporates the separate 2026-11-04 naming
update in **Branch Naming And Draft PR Metadata**; the base policy is unchanged.

- For an authorized ordinary app feature, create `feat/<Jira>` from latest
  fetched `origin/main`. Its integration PR targets the applicable release
  branch; after QA/delivery, release is merged into `main` with separate user
  authorization. Honor an explicit task base or verified release-QA context.
- Do not operate `develop` as an integration branch, feature base, PR target,
  or post-release synchronization destination. Remaining develop branches
  will be retired gradually; do not recreate a missing one or delete an
  existing one without separate cleanup authorization.
- Release is the QA/delivery branch. Choose the existing applicable release
  for the product's current compatible binary; CodePush does not require a
  new release every time. Verify live releases, app versions, and task context.
  Old `release/office/*` or `release/lab/*` monorepo refs are not automatically
  current delivery targets. Version/release creation remains a separate decision.
- Before publishing any CodePush, require the user to name the target environment(s)
  for this deployment: Development, Staging, or Production. If omitted, ask and
  wait before uploading anything, including a disabled bundle. A release branch,
  merged PR, previous deployment, or a suggested sequence does not select an
  environment. Publish only to the named environments in the requested order.
- Select the PR target for this product, delivery (store binary or CodePush)
  and recipient app version. A release previously merged to main can receive
  another CodePush for the same binary. Record the branch and decisive evidence.
- **Stop when the target is established.** Reuse a verified decision for the
  same delivery while its assumptions hold. A current, explicit target from the
  user or release owner and a matching Git release are sufficient when no known
  evidence conflicts. Reopen the question if the plan, binary compatibility or
  relevant evidence changes. Selecting a branch does not establish which tasks
  are approved for delivery or replace pre-deployment checks.
- If the plan is unclear, compare the Jira release with the app owner's latest
  Slack announcement and replies for that product/date. If a discrepancy remains,
  check only the evidence that can settle it: TestFlight or Firebase App
  Distribution for a testable build, the relevant store's status for approval,
  manual release or public availability, or Revopush for the platform and
  environment's previous OTA target. A staging upload, latest branch number or
  previous production label alone does not determine the upcoming production
  target. Stop as soon as the evidence resolves the question. If ambiguity
  remains, present the competing targets and ask before changing Git or deploying.
- Keep already-completed release deliveries and current PRs unless the user
  specifically requests another change. Prepare the authorized `release -> main`
  delivery/integration PR when needed. PR creation does not authorize merge
  or deployment; do not add a release-to-develop synchronization step.
- Keep PR destination and feature starting commit distinct. Inspect the
  actual app's `main`, release tree, and task dependencies before
  selecting a compatible base. Do not apply web `origin/master`, obsolete
  monorepo paths, or a numerically latest but incompatible release
  mechanically. Report a real integration conflict before writing or retargeting.
- Compare both commit ancestry and tree/layout, then review the complete PR
  diff. A pre-split release can make a small post-split task include repository
  restructuring and unrelated changes. `MERGEABLE/CLEAN` does not validate
  scope. Verify whether a prior integration is actually necessary for this
  task; a different layout or ancestry alone is not proof of a dependency.
- Deliver only the user's authorized task and its verified necessary
  dependencies. When unrelated split history or other features enlarge an app
  PR, compare against its actual intended target. For explicitly authorized
  release-based QA/delivery, a fresh branch from that release can port only the
  task's changes into its existing structure. Ordinary new features still use
  latest `origin/main`; do not make direct release work the general rule. Recheck the
  full diff, affected product behavior, API, translations, bundle, and baseline
  diagnostics. Do not prepare a broad foundation PR merely to make the feature
  review smaller. If the existing PR already contains only the intended actual
  changes, retain it rather than recreating a branch for its commit count alone.
  Close replaced or unnecessary PRs when cleanup is authorized, link the
  replacement, and preserve source branches for recovery unless deletion is
  requested. This preparation does not authorize a PR merge or deployment.
- After PR creation or reopening, let relevant automation finish and verify
  its actual base and diff again. Historical automation may still retarget
  features to `develop`; that behavior does not override the main-to-release
  policy. Verify live workflows and address any mismatch within explicit
  authorization; do not modify workflows outside the authorized task.
- For compatible JS/TS, styles, and bundle assets on the same installed
  binary, keep the existing app version/release and identify source changes
  with tags under the current product's convention. Native code/SDKs,
  permissions, native configuration, or JS requiring unavailable native
  features need a compatible new binary and the appropriate store path.
  Decide version/release creation with the actual app delivery plan; the
  policy alone does not authorize creating or deleting a release branch.
- Record app marketing version, platform build number, Git tag/commit,
  actual CodePush label, and deployment target separately. A tag suffix is
  not necessarily a Revopush label or native build number. Never infer the
  next tag from its largest suffix without checking the current workflow.
- Serialize CodePush/Revopush builds by default, including builds from
  different repositories. The CLI can share `os.tmpdir()/CodePush` and
  `CodePushSourceMap`, so separate worktrees do not isolate bundle/assets.
  Before any concurrent build, use a distinct product/platform `TMPDIR`
  and verify the CLI's actual bundle, asset, and source-map output paths.
  If shared-output contention occurs, do not treat upload success as proof
  of package integrity: isolate, rebuild, and verify the intended package
  before replacing the affected authorized deployment. Record any unsafe
  label and never use it as a rollback target. This follows the verified
  2026-11-12 Office/Lab Development deployment incident.
- Keep PR merge, Git tag/GitHub Release, CodePush upload, disabled/enabled,
  rollout, installed-device uptake, store upload, review submission, approval,
  and public release distinct. Current tag workflows only create tags and
  GitHub Releases. Production CodePush commands upload disabled; native
  Fastlane uploads do not automatically submit or publicly release the app.
- Validate the affected app/platform/environment and installed binary. Metro
  or Debug success is not CodePush verification. Keep Office/Lab and
  iOS/Android delivery evidence separate; verify relevant mobile lifecycle
  and device paths at a sensible checkpoint rather than rebuilding every
  product for each edit. The mandatory affected-screen runtime gate above
  must still pass before merge readiness; a delivery-stage QA plan cannot
  replace it.

Implementation, product commit/push/PR mutations, environment changes,
merge, tags, OTA activation, and store submission still require their existing
authorization. A policy/onboarding-analysis request does not perform them.

## Dentlink Release-Train Branch Strategy

Treat the following as the branch strategy for the Dentlink web repository
`dentlink-client`. Do not apply its `master` name to `dentlink-app` or
`dentlink-lab-app`; each app has its own documented branch and delivery flow.

- `master` is the latest shared base and the final accumulator of completed
  releases. Active release work may not yet be present in `master`, so do not
  equate it with the union of every in-progress change.
- **Ordinary new work always starts from the latest fetched `origin/master`.**
  This is a standing user decision, reaffirmed on 2026-10-06, not an open
  question to ask again for each task. Prepare the authorized task's
  `feat/<Jira>` branch from that commit, regardless of whether the current
  clean checkout happens to be on an older release.
- A Jira fixVersion or parent issue's planned release (for example v1.89.0)
  is scheduling metadata that may change; it does not select the feature base.
  The planned release branch may not exist yet. Do not wait for it, create it,
  or ask whether master is acceptable just for that reason. Implementation
  base and eventual delivery PR target are separate decisions.
- Use a release revision as the base only for follow-up changes to work
  already integrated into that release, or QA fixes arising from that release.
  Verify the actual integration/QA context and create a task branch from the
  relevant release; a planned release label alone does not qualify. Honor an
  explicit task-specific base override from the user.
- For an already-authorized implementation task, do not turn this settled
  base choice or its routine local feature-branch preparation into another
  generic approval question. Read-only or setup-only requests do not authorize
  implementation beyond their stated scope.
  Ask when there is a real conflict such as an occupied or dirty checkout,
  an existing task branch, or uncertainty about which release produced the QA.
  This rule does not authorize commits, pushes, PR mutations, merges, or
  release/develop/stage changes beyond the user's existing authorization.
- New ordinary implementation branches use `feat/*` under the 2026-11-04
  naming update. Existing `feature/*` branches remain valid until separately
  authorized cleanup or rename; the naming change does not change their base.
- Apply **Branch Naming And Draft PR Metadata** in `DEVELOPMENT_STYLE.md` to
  every branch purpose, including QA, release follow-up, temporary/backup,
  delivery/sync, and worktree-created branches. Verify the full permitted name
  before and after creation or rename. Agent/tool defaults such as `codex/`
  never replace the repository rule; changing the base to a release does not
  change the naming rule. When preserving another branch for the same Jira,
  append a short description within `feat/<Jira>`.
- `release/vX.Y.Z` branches are deployment-only release trains cut from
  `master`; they are not feature-development branches.
- A feature PR targets the release branch for its intended deployment version.
  The target expresses the planned release, but inclusion is not confirmed
  until the PR is merged.
  Keep the existing canonical feature branch and checkout for that integration;
  follow **Same-Task Worktree And Branch Continuity** rather than creating a
  release-suffixed working copy merely to change the PR target or resolve
  conflicts. A feature originally based on master can contain the approved
  release compatibility fixes without becoming a separate task.
- Multiple upcoming release branches may be active at the same time. When an
  earlier release is finalized, propagate it forward into `master` and every
  later active release branch so the later release remains cumulative.
- Propagation moves only forward: older release to newer release, and finalized
  release to `master`. Never merge a later release backward into an older one.
- After a later release finishes its own feature work and deployment, propagate
  that finalized release back into `master` as well.
- Once a release is finalized, use the finalized release branch or its exact
  merge commits as the forward-propagation source, not the old feature branch.

PR [#4512](https://github.com/Innvoaid/dentlink-client/pull/4512) is a concrete
reference for this workflow: the small `DL-16004` change was implemented on
`feature/DL-16004`, created from the current `origin/master`, and its delivery
PR targets `release/v1.85.0` because that is its intended production version.
This example teaches the separation between implementation base and delivery
target; it does not mean the 1.85 release train is complete or frozen.

For a long-lived feature branch that started from an older `master` and later
absorbed newer `master` commits, inspect the target-release comparison before
delivery. Confirm that its PR does not accidentally introduce unrelated
changes newer than that release cut. If it does, create a clean delivery branch
from the intended release and transfer only the intended changes, then repeat
release QA.

Keep Draft PR, staging deployment, staging QA, release merge, production
deployment, and forward propagation as distinct states. Planned release dates
and active branch heads are time-sensitive and must be verified from live Git
and PR state before acting.

Use this normal post-PR delivery loop for Dentlink web feature work:

**2026-10-19 clarification:** Delivery preparation stops at the PR, including
`release -> stage`. Do not infer merge or automatic-deployment permission from
"배포할 수 있게" or "배포 프로세스 돌려줘". After preparing the PR, wait for
the user's separate explicit merge/deploy instruction. A merge that triggers
deployment still requires this separate instruction.

1. If CodeRabbit creates review threads and the user asks Codex to handle the
   review, apply the complete review-cycle authority defined in `AGENTS.md`:
   verify each finding, fix valid findings, keep the code unchanged with a
   concise technical rationale for findings that should not be applied, resolve
   every handled thread, run proportionate checks, push the authorized fixes,
   and check once for new feedback at closeout. Follow **CodeRabbit Review
   Safety And Closeout** in `DEVELOPMENT_STYLE.md`: preserve existing behavior,
   verify actual consumers, and keep the cycle bounded. No new review is a
   reason to move on, not to force another review; only poll at the user's
   explicitly requested cadence and stop at their checkpoint.
2. If there is no CodeRabbit review, or that cycle is complete, the PR waits for
   a teammate's approval. Do not describe this waiting state as merge-ready
   approval, and do not merge on the user's behalf without an explicit merge
   instruction.
3. After teammate approval, the user or team merges the feature PR into its
   target release branch. This proves release inclusion, not staging QA or
   production deployment.
4. Test the feature as part of the assembled release on staging. Only after the
   release QA is complete does that release proceed to production deployment.

Historical example: at the PR #4512 checkpoint, no separate CodeRabbit review
was present, so the recorded next steps were teammate approval, merge into
`release/v1.85.0`, assembled-release staging QA, and then production delivery.
This explains the workflow at that time; it is not the PR's current status or
an instruction to resume those steps.

### Terminology And Prior Experience

The closest well-known label for the current Dentlink model is a
`GitLab Flow`-inspired, master-centered parallel Release Train with environment
branches. It is a valid customized branching strategy, not a broken use of Git,
but it has more synchronization overhead than GitHub Flow or a short-lived
release model.

Do not call the current model classic `Git Flow`:

- Classic Git Flow uses a long-lived `develop` integration branch, creates
  `feature/*` from `develop`, cuts short-lived release branches from `develop`,
  and merges a finished release into both `master` and `develop`.
- The user previously worked in a company that followed this conventional Git
  Flow shape. Jenkins deployed feature or development builds for testing, a
  short-lived release branch collected completed features immediately before
  production, and `master` recorded the production release. An alpha
  environment existed but was not a mandatory promotion stage.
- In current Dentlink usage, branches named `develop` and `stage` primarily
  drive one development server and one staging server. They are environment
  branches, not equivalents of classic Git Flow's `develop` integration
  authority. Stable product history remains `feat/<Jira> -> release -> master`.
- The exact staging-server branch name is `stage`, not `staging`. Before
  deleting, recreating, or targeting an environment branch, verify the live
  remote refs and documented deployment convention; do not derive a branch
  name from the environment label alone.
- For an authorized assembled-release staging reset, record the current
  `stage`/`master`/release SHAs, open stage PRs, and effective protection first.
  Preserve the old stage commit in a local recovery ref, delete remote stage
  with the expected SHA lease, then recreate it from exact latest remote
  `master` with a nonexistence lease. Create `release/vX.Y.Z -> stage` using the
  repository PR template and verify the actual base/head/full diff and merge
  result. This is a whole-release PR, not a new feature-only PR. Stop at PR
  preparation when that is the requested scope; merging and deployment remain
  separate. Stage workflows have product path filters, so verify Clinic, Lab,
  and Admin Actions separately after promotion. A branch recreation push may
  also trigger CI; do not assume either that it deployed or that no job ran.
- Apply **Deployment Preparation And Monorepo Triggers** below before
  declaring a staging PR prepared. The requested service's actual trigger,
  not only code equality or mergeability, is part of completion.

### Assistance Rules For Parallel Releases

The user's goal in discussing this strategy is accurate terminology and safer
operation within the company's existing environment, not an assumption that
the strategy must be replaced. When helping with Dentlink branches:

- Accept the strategy as legitimate when its scheduled-release and staging-QA
  needs justify it, while explaining concrete risks without presenting them as
  proof that the strategy itself is invalid.
- Before creating an ordinary new feature branch, verify the latest
  `origin/master` and checkout ownership; the planned release is not a blocker.
  At delivery/PR preparation, verify the actual intended release version,
  live base and target heads, their merge base, and target divergence from
  `master`. Do not move that delivery-stage decision into a startup approval.
- For a feature created from `master` but delivered to a release branch, check
  the target-release diff and merged-result behavior; local feature validation
  alone does not prove the final release combination.
- Treat merge/conflict simulations made while either the earlier release or the
  later release is still receiving features as preliminary risk discovery, not
  final integration approval. Re-run them after both release contents are
  finalized, then resolve conflicts semantically and repeat integration QA.
- When multiple releases are active, explicitly track every required forward
  propagation path and never rely on memory alone. Prefer automation or an
  explicit checklist for older release to newer release and finalized release
  to `master`.
- Treat omission as a first-class risk: conflicts are visible, but a change
  absent from the next release may merge and deploy without an error.
- Keep environment branches from becoming an independent product history.
  Prefer deploying an identified release commit or artifact, and verify the
  actual deployed revision before reporting an environment as current.
- Recommend short release lifetimes, a clear feature freeze, protected release
  branches, release tags, a defined hotfix path, and re-QA after forward merges.
  These are safeguards for the current strategy, not an instruction to replace
  it unless the user requests a redesign.

## Start Or Resume Workflow

When the user asks to start, resume, continue, or pick up work, follow the
canonical [Read Order](BOOTSTRAP.md#read-order). Do not replace the required
core guidance or active checkpoint with a chat summary. The optional documents
and historical evidence listed there are read when relevant, not in full at
every start. Report a genuinely missing required document.

1. Pull `codex-personal-context`.
2. Read the core guidance and relevant project's current checkpoint in the
   canonical order, then any needed topic/history references.
3. For product work, pull the relevant assigned project repository under the
   existing ownership and authorization rules. Personal-context maintenance
   alone does not require refreshing unrelated product checkouts.
4. Check the live project branch, HEAD, remote divergence, worktree, and recent
   commits before touching files.
5. Read stable team-owned project documentation that is relevant to the task.
6. Reconcile the personal checkpoint with live Git and code; current explicit
   user instructions and verified live state override an older checkpoint.
7. Continue from the reconciled state instead of relying only on chat memory.

Before Jira/Confluence access, follow **Atlassian Connection Selection And
Recovery** in `AI_WORKFLOW.md`; apply it to resumed sessions as well as new ones.

Before any project mutation, verify that the current working directory and
worktree are the exact project location the user intends. If the named project
or worktree differs from the current location, make no changes in either place
and ask the user which path to use. Do not infer the target from a nearby clone
or sibling worktree.

Treat the Codex project and each separate session as an intentional scope for
one feature and its assigned worktree. Access to another clone or worktree of
the same repository does not make it part of that session's scope. Do not move
implementation or Git operations across that boundary unless the user
explicitly redirects the session after the target path is confirmed.

Preserve one logical feature scope across devices; do not create separate
office/home responsibilities merely because the user changes devices. Apply
the distinction below before deciding whether environment recovery is needed.

## OpenAI 대화·프로젝트·사이드바 용어

- 사용자가 말하는 ‘세션’은 대화(chat)다. ‘폴더’는 화면에서 무엇을 묶었는지 보고 구분한다. 데스크톱의 사용자 지정 **섹션**은 대화나 프로젝트를 정리하는 목록이다. **로컬 프로젝트**는 작업할 컴퓨터의 소스 폴더를 연결하는 단위다. **ChatGPT 프로젝트**는 대화·파일·지침을 함께 보관하며 다른 기기에서도 이어갈 수 있다. [프로젝트 안내](https://learn.chatgpt.com/docs/projects) · [ChatGPT 프로젝트 안내](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- 일반 ChatGPT 대화는 웹과 설치 앱에서 동기화된다. 지원되는 로컬 Codex 대화는 호스트에 원격 연결해 열 수 있고, 그 동작으로 일반 웹 대화 목록에 추가되지는 않는다. [공식 대화·원격 안내](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)
- OpenAI는 데스크톱의 사용자 지정 섹션 동작을 문서화했다. 2026-11-30 기준 섹션 이름·소속·순서가 일반 웹이나 별도 기기에 동기화되는지 명시한 공식 문서는 찾지 못했다. 이 Mac에는 사용자 지정 섹션 설정이 실제로 저장되어 있었고 사용자는 웹에서 같은 분류가 보이지 않는다고 확인했다. 이 관찰로 서버 저장 방식이나 웹 미표시 원인까지 단정하지 않는다. [데스크톱 변경 기록](https://learn.chatgpt.com/docs/changelog?type=chatgpt-desktop-app)

### Codex Cloud 사용 기준 (2026-12-03)

- Dentlink 업무 배정과 세션 관리는 기존 Mac의 메인 세션에서 계속한다. 휴대폰이나 다른 PC에서 이 Mac에 원격 접속하면 기존 환경과 대화를 그대로 사용한다.
- Codex Cloud는 필요할 때 선택하는 별도 실행 환경이다. 예를 들어 Mac을 꺼야 하고 로컬 시뮬레이터가 필요 없는 조사나 코드 리뷰는 클라우드에 맡길 수 있다. 그곳에서 시작한 작업은 Mac과 독립적으로 실행되며 다른 기기에서 같은 클라우드 대화를 이어갈 수 있다. [Codex Cloud 안내](https://learn.chatgpt.com/docs/cloud)
- 장기 지침·결정·인계 기록의 정본은 GitHub의 기존 `codex-personal-context`다. 클라우드 작업에 공통 맥락이 필요하면 해당 환경에서 같은 저장소의 최신 기록을 읽는다. 클라우드 대화마다 작업 공간이 따로 있으므로 다른 대화에도 필요한 결과는 이 저장소에 기록한다. [작업 공간과 보관 기준](https://learn.chatgpt.com/docs/environments/cloud-environments)

## Phone Remote Continuity

This is the user's standing preference, clarified on 2026-10-27 and
confirmed through successful phone/other-computer control on 2026-10-28.

- **Primary execution computer:** keep the current Mac as the default host.
  Phones and other computers can control the sessions, repositories, files,
  tools, and execution environment on that Mac. On 2026-10-28 the user
  confirmed this arrangement works as intended; this is user-confirmed
  connection evidence, not a claim that every product or device flow was tested.
- **Remote access from a phone or another computer:** continue the same Mac's
  existing session identity, history, project, worktree, code, and execution
  environment. The user expects existing and newly created sessions to be
  accessible there. This is the default meaning of `원격화`; do not ask the
  user to redefine it in every session. Another computer can be a controller
  without becoming the execution host.
- **Moving execution to another PC:** only an explicit host-migration request
  changes this arrangement. The new host may need its own checkout,
  dependencies, environment, and session setup. Use Git-backed checkpoints to
  recover the same logical work. Pulling personal context does not itself
  recreate Codex projects or session history on that PC.
- A remote connection alone is not a host migration or a request to recreate,
  fork, move, archive, or restart sessions, resume paused work, or change
  product code. Apply ordinary start/resume checks when work actually resumes,
  not merely because the controlling screen changed.
- For authorized new-session creation, use supported app tools and verify
  the actual thread ID, intended project and execution host, registration,
  and initial turn. Save a concise initial checkpoint with purpose, scope,
  session ID, product checkout if assigned, and next step; commit/push personal
  context at meaningful setup completion. Do not wait for another request to
  `메모리화` or `원격화`. Keep personal history out of shared product repos.
- The user observed that some new sessions appeared on the phone after a
  memory save. Treat this as an observation, not proof that a Git commit/push
  triggers mobile visibility. Verify registration and checkpoint persistence
  separately; do not claim actual phone visibility or identical sidebar layout
  without observation or user confirmation.
- When the user asks Codex to show a pairing PIN or set up remote access,
  use the pairing procedure below within that request. Otherwise, the user
  manages pairing and connection settings. Do not change unrelated
  authentication, power/network settings, execution host, cloud placement, or
  internal app databases to force visibility. For a reported missing session,
  first inspect its existing identity, project, host, and archive state through
  supported tools; report any unavailable visibility control honestly.

### Finding A Remote Pairing PIN

Use this procedure when the user asks to connect another device or show a PIN.
The following Korean UI labels were verified on the current Mac on 2026-10-28;
refresh the actual UI if an app update changes them.

1. On the primary Mac, open ChatGPT/Codex **설정 → 연결 → 이 Mac 제어**.
   The supported deep link is `codex://settings/connections/computer`;
   on macOS it can be opened with
   `open 'codex://settings/connections/computer'`.
2. Select **추가** (or **설정** / Set up on an unconfigured host).
   In the pairing dialog, choose **컴퓨터** to display the manual pairing PIN.
   Read the code from the current screen and give it directly to the user.
   The **전화** tab shows the QR code for phone pairing.
3. On the controlling computer, use **설정 → 연결 → 다른 기기 제어 → 추가**
   and enter that code. The supported settings deep link there is
   `codex://settings/connections/devices`. Use the same ChatGPT account and
   workspace, and complete any verification presented by the app.
4. Verify that the intended primary Mac is selected and the existing session
   can be continued. Separate the agent's observed UI from the user's
   confirmation of actual remote control. Already-paired devices normally use
   their existing connection; a new code is for pairing/re-pairing, not every
   ordinary access.

The PIN is a temporary pairing code, not the Mac's permanent identifier.
Do not save its literal value as reusable configuration or repeat an old chat's
PIN as current. When pairing is needed, read the current dialog; if it has
expired, use the dialog's refresh control or restart the pairing flow. Record
the retrieval method and confirmed connection outcome, not the PIN or QR
payload. Do not assume a fixed expiration duration without current evidence.
The installed desktop bundle was checked on 2026-10-28: the manual-code UI
calls `remoteControl/pairing/start`, uses the returned `expiresAt` to schedule
renewal, and its refresh button requests a new pairing response. The total
validity duration and immediate invalidation after use were not established.

Practical UI recovery from the 2026-10-28 session: the installed app's process
name was `ChatGPT` with bundle ID `com.openai.codex`, rather than `Codex`.
Prefer the supported deep link; if UI automation is needed, inspect current
controls/screens and verify each resulting screen. Do not reuse screenshot
coordinates. If a saved chat's working directory no longer exists, execute
read-only UI helpers from an existing directory (for example `/`) rather than
creating that old project directory merely to open settings.

References: [remote connections](https://learn.chatgpt.com/docs/remote-connections),
[settings deep links](https://learn.chatgpt.com/docs/app/commands), and
[short-lived pairing codes](https://learn.chatgpt.com/docs/cli/reference#codex-remote-control).
These references do not establish that Git-backed memory publication controls
the chat list.

## Deployment Preparation And Monorepo Triggers

This is mandatory common working guidance across projects, explicitly
confirmed by the user on 2026-11-03. It is not limited to LBX or this chat.

Before declaring deployment preparation complete:

1. Identify the requested environment and every service to deploy. Read the
   actual service workflows at the relevant revision, including event,
   branch/tag, `paths`/`paths-ignore`, job-level `if`/dependencies, and other
   execution conditions.
2. Refresh the target/base and source/head refs. Compare the final PR's actual
   changed paths against each requested service's conditions. Record whether
   the intended action triggers that service, with the per-service evidence
   in the PR description. In a monorepo, shared code or another service's
   changes alone may not trigger the requested service.
3. Do not treat a clean merge, matching tree, tests passing, or a PR existing
   as sufficient deployment preparation when the intended service will not
   start. Verify the final GitHub PR base/head and file list before reporting
   completion. Do not add artificial file changes solely to trigger a build.
4. For the user's authorized Dentlink staging reset process, preserve the
   original feature and old stage recovery point, check open PRs/protection,
   delete remote `stage` with its expected-SHA lease, and recreate it from
   exact latest `origin/master` with a nonexistence lease. Then prepare the
   intended feature/release PR and confirm its actual service path changes.
   The user's 2026-11-03 correction requires this process instead of retaining
   an already-integrated stage and telling them to dispatch Admin manually.
5. Follow the requested delivery process. Do not substitute manual
   `workflow_dispatch`, an empty commit, or another deployment path without
   the user's explicit change of direction. These checks do not independently
   authorize branch deletion, protected-branch bypass, PR merge, or deployment.
6. Stop after the authorized preparation step. PR merge, workflow triggering,
   final deployment success, serving-revision confirmation, and QA are separate
   states. Branch recreation itself may trigger workflows; do not assume no
   deployment occurred without evidence or begin unrequested monitoring.

For reference, the 2026-11-03 LBX PR #4825 had no Admin path changes and
therefore did not prepare Admin automatic deployment. Recreating stage from
master and preparing PR #4826 introduced 11 Admin paths, matching the
`stage` push + `admin/**` trigger. Preserve this lesson as a verification rule,
not as permission to reset every environment unconditionally.

## Deployment Result Checks

This is a standing rule across projects, clarified by the user on 2026-11-09.
The default is delivery/start confirmation, not deployment-result monitoring.
This replaces the earlier assumption that an ordinary deployment request
includes a result check after 15 minutes.

- **Apps:** finish after successful authorized CodePush publication/activation
  and confirmation of the intended app, platform, deployment and target version.
  Report the delivered labels. Do not wait for device uptake, restart evidence,
  or post-deployment metrics unless the user separately requests those checks.
- **Requested Fastlane delivery (user instruction, 2026-11-17):** on explicit
  request, operate native test-app delivery as well as CodePush. Verify the app,
  platform, Development/Staging environment, intended source branch/revision,
  version/build and existing signing setup before execution. Do not replace an
  existing signing key or silently switch source branches. Serialize builds
  sharing a checkout; Development and Staging must not race through `clean`.
  For Android Firebase App Distribution delivery, after Fastlane succeeds,
  confirm the actual latest release/version/build and timestamp once through
  the read-only Firebase API, using the authorized existing deployment identity
  without exposing keys/tokens. Report timestamps in Asia/Seoul. Keep local
  success, server registration, tester availability and installed-device uptake
  distinct; do not poll devices automatically. If the user ran Fastlane, a
  requested check is read-only and does not authorize another upload.
  Native binary version/build and CodePush labels are separate: matching
  binary versions do not prove matching JS revisions. Compatible QA JS may be
  delivered later by CodePush on a separately explicit request. Fastlane does
  not implicitly authorize CodePush, PR merge, store submission or production
  delivery. Keep existing Slack read-only constraints when invoking scripts.
- **Web development/staging:** after the authorized merge into the relevant
  environment branch, confirm once that the intended GitHub Actions deployment
  has started for the expected revision. Report **배포 시작 정상** and stop.
  The user checks the final result. Do not wait for workflow completion, query
  Actions/API/HTTP again, follow serving revisions or E2E, or create a monitoring
  automation merely because deployment takes time.
- User clarification, 2026-11-25: when the user describes deployments they
  performed and asks whether that sequence is appropriate, answer the opinion
  request and save the situation when asked. Statements such as “we can look
  at the E2E/notifications afterward” are not, by themselves, authorization
  to start tracking. If the user says they will check deployment results,
  leave that check to them and do not poll Actions, Slack, or serving state.
- A separate explicit request to check results or follow through to completion
  authorizes only that requested scope. For explicitly requested ongoing
  monitoring with no other timing instruction, retain the earlier cadence:
  first result check no earlier than 15 minutes after the deployment/workflow
  start, and at least 3 minutes between later polls. Do not restart the clock
  for each job or step. A one-time request remains one check, not monitoring.
- Avoid frequent GitHub/API/HTTP polling and unchanged progress messages.
  Report a meaningful result, failure, or required user action. When the user
  asks for a one-time check or says they will report the result, obey that limit
  instead of starting another polling loop or recurring monitor.
- A user-specified wait or check cadence overrides the default. An explicit
  request to inspect a known failure or urgent incident can be investigated
  immediately; this is not routine deployment-result polling.
- Keep build success, deployment request, actual serving revision, and QA/E2E
  results distinct. A result-check request does not authorize fixes, retries,
  merges, resource changes, or additional deployment.

## External MCP Connection Policy

- Prefer one global direct MCP configuration in `~/.codex/config.toml` for a
  service used across multiple projects. Do not duplicate the same service in
  project `.codex/config.toml` files.
- For Figma on this user's machines, use the global streamable HTTP server named
  `figma_http` at `https://mcp.figma.com/mcp`. Keep this name distinct from the
  common Claude-imported project server name `figma`; otherwise Codex can merge
  an imported STDIO `command` with the global HTTP `url` and reject the config.
  Do not install the Figma plugin connector on top of that direct server unless
  intentionally replacing the connection model.
- When importing Claude Code setup into a project, exclude MCP server
  configuration because the canonical Figma connection is already global. The
  distinct `figma_http` name remains the device-level guard if project MCP
  configuration is imported accidentally.
- Distinguish a plugin app connector from a direct MCP server. Authenticating
  one does not prove that the other is connected.
- After adding, removing, authenticating, or changing an MCP server, verify it
  from a fresh Codex process and restart the ChatGPT/Codex client before
  continuing in a new task. Existing tasks retain their original tool bridge.
- For Figma, verify the direct server with `mcp__figma_http__whoami`. A
  `mcp__codex_apps__figma_*` tool belongs to the plugin connector and should not
  be treated as proof that the global direct MCP is unavailable.

When writing durable context, use the repository boundary strictly. General
Codex/session behavior and personal project progress belong in
`codex-personal-context`; use `projects/<project>.md` for the current checkpoint
and dated history. Shared project repositories keep code and stable team-owned
documentation. Always verify time-sensitive personal progress against the live
project Git state when resuming.

Project-specific read orders, role boundaries, validation gates, and output
contracts belong in the active `projects/<project>.md`. Load them after this
common workflow and before acting in that project.

## Wrap-Up Or End Workflow

When the user says to wrap up, finish, close out, end, pause, hand off,
summarize, "정리하자", or "마무리하자":

1. Summarize completed work.
2. Record decisions made.
3. Record verified facts and observations.
4. Record what was learned.
5. Record open questions and risks.
6. Record changed files when relevant.
7. Record what is needed next.
8. Record the next starting point.
9. Update the personal project checkpoint when durable progress changed, and
   update team documentation only when its canonical information changed.
10. Commit and push `codex-personal-context` so the history is remote-backed.
    Commit or push the shared project only when explicitly authorized.

### Breakpoint ("브레이크포인트로 정리")

User instruction, 2026-12-10 (DL-17718), confirmed as the format to keep: when
the user asks to make the current point a "브레이크포인트", treat it as a
resumable pause, not a release or PR step.

1. First confirm no further FE work remains for the agreed scope: new design
   comments, design changes since the last check (for Figma, a new-node scan
   by ID plus comments; say that edits to existing nodes cannot be detected
   that way), and final static checks/tests separating pre-existing failures.
2. If that holds, commit and push the work branch (this request authorizes
   commit and push of the task branch only; no PR, merge, deploy, or Jira
   change unless asked). Verify local equals remote and the tree is clean.
3. Show the user one summary with these headings: 확인한 것, 커밋·푸시, 된 것,
   남은 것, 공유해야 할 정보(대상별: 디자이너·PM/QA·BE 등), 문제, 임의로 한
   것(agent judgments, temporary test changes and their restoration), 아직
   켜져 있는 것(Metro, simulators, emulators, which window to keep).
4. Put the same breakpoint block in the project record's current state, update
   `PROJECTS.md` and `MEMORY_CHANGELOG.md`, update agent memory, and push all
   records so the breakpoint is remote-backed.
5. When asked, add PR-target facts (base, divergence, conflicts, template
   defaults) but leave the PR decision to the user.

### Post-Release Housekeeping

User clarification, 2026-11-23: a requested post-release "대청소" prepares a
clean starting point for the next task by reconciling completed-work remnants,
personal context, and local setup within the authorized scope.

- Reconcile current project summaries, routing indexes, and agent memory with
  the final delivery, merge, and session state. Keep useful dated evidence and
  unresolved/deferred work; mark earlier checkpoints as history instead of
  leaving several competing "current" states. Prefer concise updates and links
  to the detailed project record over copying the same log into many files.
- Apply the existing branch/worktree cleanup and ownership rules. Separate
  items actually removed from items already clean, and preserve unrelated or
  active work, needed development setup, and recovery evidence. Do not restore
  completed work from an old cross-device setup list.
- For an explicit **pre-release** closeout, record the release and PR needed
  for fresh QA before archiving. Keep the original feature refs, any checkout
  still used for delivery, and any path needed by a saved chat. Check ignored
  local configuration for recoverability without displaying values. If a
  distinct local file cannot be reproduced, leave that checkout in place and
  explain why. Before archiving, account for any worktree the app may remove
  with the chat. After archival and removal, verify both Git registration and
  the actual paths. Remove obsolete task wrappers only after confirming they
  contain nothing except disposable metadata. Keep the shared worktrees/
  parent and use the task directory itself as the Git root on the next setup.
  Archiving a chat does not change Jira QA status or confirm production.
- For authorized local cleanup after production delivery, remove unused clean
  worktrees and local task branches once all their changes are in the deployed
  revision. If squash or cherry-pick changed the commit IDs, verify the patches.
  An unused local release branch can also go when it equals the remote, even
  with an open release-to-default PR. Keep active checkouts and unshipped or
  unique work. Skip backup branches or pushes for already shipped changes;
  changes to remote refs require separate authorization.
- Inspect configuration changes included in the release as well as Git
  remnants: env key additions/removals, examples, consumers and build wiring,
  required local file presence/ignore state, and obsolete generated/auth
  artifacts. Follow the repository's actual-env access rules; file presence
  does not verify values, and cleanup does not authorize secret retrieval or
  remote credential revocation. Establish an unfamiliar file's purpose and
  remaining references before authorized disposal; ask if it remains unclear.
- Reconcile archived/completed session descriptions with the observed state,
  preserving the FE main and unrelated sessions. Finish with the current
  checkout/base, retained items, and actual remaining work; save/push the
  curated personal context and sync local guidance when it changed. Follow
  Tool Scope And Polling rather than adding deployments, repeated QA or
  monitoring to a cleanup request.

### User-Owned Work Records At Completion

User instruction, 2026-11-16: when authorized work is finished, proactively
review and tidy the user's PR descriptions/review records, assigned Jira cards,
and related documents they own. This is part of completing the work, not an
extra cleanup the user must request each time.

- Reconcile scope, links, completed work, verification limits, remaining work,
  and actual status; correct stale waiting reasons and obsolete terminology.
- Preserve PR templates, user edits and useful history. Keep shared updates
  concise; do not add duplicate comments or documents merely to log cleanup.
- Apply Jira status meanings in `AI_WORKFLOW.md`. Development completion does
  not imply review approval, integration QA, merge, or deployment.
- Check review state and handle existing review follow-ups within the authorized
  scope. No unresolved comments is not evidence that a review ran; explicitly
  distinguish a Draft-skipped review from a completed review.
- Limit edits to this work and the user's records. Preserve existing boundaries
  for parent cards, others' documents, Slack, merging, and deployment.

For lightweight question or learning sessions, keep the wrap-up shorter, but
still preserve durable preferences or project decisions that should survive
the session.

## Communication Style

For direct answers to the user's questions:

- Be short by default.
- Use Korean 존댓말.
- Let the user ask follow-up questions for more depth.
- Minimize screen footprint: avoid unnecessary headings, long lists, and
  verbose explanations so the answer is easy to see at a glance.

For development handoffs, CTO notes, implementation summaries, and decision
records:

- Include the detail needed for another session to continue safely.
- Separate confirmed facts, observations, hypotheses, recommendations, and
  unknowns when the distinction matters.
- Do not put ordinary status summaries, explanations, or CTO judgments in
  text/code blocks. Use text/code blocks only for copyable material such as
  development-session prompts, terminal commands, exact values, or text the
  user needs to paste elsewhere.

### Stakeholder Sharing

When drafting Slack messages or other material for the user to share with
PMs, designers, and teammates, prioritize understandable concerns and evidence.
This is the user's 2026-11-06 direction, not a required visual template.

- **Default length (explicit user instruction, 2026-11-13; all projects):**
  Notion and other shared documents must be short and easy to understand unless
  the user explicitly requests detail. The finalized
  [home-response document](https://app.notion.com/p/417ce072e82f811a974ec11daca8dec5)
  is the reference for density: a plain explanation and, when needed, a compact
  situation/action or work-location table. Do not make every document use that
  exact structure. Keep essential uncertainty and scope, including whether a
  follow-up is conditional; do not expand into an investigation history or long
  technical appendix. Keep detailed evidence in the personal checkpoint.
- When the user identifies an omission, add only the missing information in
  the same concise format. Preserve their edits instead of repeatedly growing
  or rebuilding the shared document.
- Lead with the relevant concern or finding. Explain the user-visible effect
  using a small concrete scenario or number example when helpful. Distinguish
  implementation feasibility from possible confusion or policy decisions.
- Use short paragraphs, emphasis, and separate bullets so the main point,
  examples, and considerations can be scanned. Separate supporting examples
  from the main concern when that improves readability; do not add length just
  to appear thorough or force every message into the same form.
- Include only what the recipients need. Omit agent acknowledgments of intent,
  private developer chores, unnecessary implementation detail, and unsolicited
  recommendations when the user only wants concerns conveyed.
- Use verified comparable products or official references when requested or
  helpful. State the relevant similarity and limits; an analogous behavior is
  not proof of an industry standard or a requirement for Dentlink.
- Keep the concern distinct from the final decision. Do not imply a preferred
  policy is settled or technically mandatory merely to make the argument
  stronger. Identify only genuinely necessary policy clarification.
- **User-posted text (explicit user instruction, 2026-11-13):** whenever the
  user will paste a comment, Slack thread reply, or other shared message
  themselves, provide the entire finished message in **one copyable code block**,
  even without a separate request to make it copyable. Use the destination's
  formatting; do not split the message into fragments, alternative drafts, or
  partial replacements. Keep assistant commentary outside the block. This does
  not authorize posting or sending on the user's behalf.
- User clarification, 2026-11-17: for QA sharing, state the observed result and
  the necessary reason in plain language (for example, an OS-provided permission
  prompt and when it leads to settings). Do not repeat the result in an extra
  conclusion or add implementation detail merely to make the answer longer.
- For a requested Notion document, write it in Notion through the connected
  tool. Use a copyable block instead only when the user asks for text they will
  paste themselves. Both forms follow the concise default above.

### Notion Shared Document Destination

User's final clarification on 2026-11-13: **development-related materials and
shared documents** ("개발과 관련있는 자료나 공유용 문서들"), including
investigations, response proposals, technical summaries, and material for
nondeveloper stakeholders, belong in **DEV Team → Development
Documents** when requested in Notion. This is the standing default, not a
one-page exception or a rule limited to the current home investigation. Unless
the user explicitly specifies another location or a private draft, save the
document as an entry alongside the existing documents there. Do not ask for
the location again or silently create a private draft.

- Database: https://app.notion.com/p/c7d0f110577a430dbf545038cee73b11
- Data source: `26366594-1ec5-423c-b7c3-35abe1e047f2`.
- Read the current database schema and representative existing entries; apply
  existing tags appropriate to the document's content. `FE` and `Issue` fit the
  current home response proposal, but are not fixed tags for every document.
- A request to write in Notion means saving through the connected tools and
  returning the page link. A chat-only draft is sufficient only when the user
  asks for copyable wording rather than an actual Notion document.
- Reuse the same document for follow-up changes. If it was created elsewhere,
  move the existing page when authorized instead of creating a duplicate.
- This destination does not authorize unsolicited documents, changes to
  unrelated pages, or messages to teammates. Preserve the distinction between
  a proposed response and implemented or verified product behavior.

### Concise Status Briefings

Across all projects and sessions, when the user asks for work status, a report,
a briefing, or an easy explanation of progress, use this default order:
**완료한 것 → 현재 영향 → 남은 일** (completed work → current impact →
remaining work). Keep the answer short. The user confirmed this as a common
working instruction on 2026-10-16, not a rule limited to one feature session.
For a new Jira investigation's first reply, use **New Work Intake And Session
Routing** above.

When the user asks for **특이사항** for a requester (2026-12-14), list only
unimplemented or excluded requests and material gaps in the specification or
data. State what the requester cannot get and why, with a decision or condition
for resuming only if needed. Omit successfully implemented changes. Distinguish
missing specification values from implementation gaps. If nothing is missing,
say so briefly. Keep separate disclosures about discretionary decisions in the
normal progress or closeout report.

Once implementation is authorized, the owning work chat gives short updates
at meaningful points: what it is doing now, when it moves to verification,
and any blocker or decision that needs attention. Keep updates in that chat;
the main session still stops monitoring after handoff.

At implementation closeout, report these items briefly without waiting to be
asked. Group them when a short line suffices:
- What changed, the implementation difficulty, and the affected web surface
  (Office, Lab or Admin) or apps (Office or Lab).
- Actual commit, push and PR state per affected repo. Link a PR if created.
  These are reporting fields; each Git action keeps its existing approval rule.
- What was verified and the result: web screen/browser, iOS simulator,
  Android emulator or automated/static checks, as applicable. Distinguish
  checks run from checks pending or skipped.
- Current problems or missing inputs (say who can answer and what to ask,
  or say none), then the conclusion and any next step.

- Say what is complete and where it exists: separate branch, master, external
  settings, or the deployed service. Do not collapse these into "done."
- For “today's work,” “what I asked for,” and similar request/result summaries,
  use the user's prompts in the requested scope as the unit, not commit dates
  or cumulative project history. Map each request to its result and any
  remaining work. Do not add earlier requests just because they were committed
  or documented on the same day. This is the user's 2026-11-09 clarification.
- User confirmation, 2026-11-25: for a daily main-session report, use a short
  table **구분 / 요청하신 일 / 결과·현재 상태**. Cover requests received that day
  and that day's follow-up requests on existing work, whether complete,
  ongoing, or waiting. Include product work, investigations, session/local
  environment management, and guideline changes; group related follow-ups
  rather than counting every prompt or commit. Read the Git-backed checkpoints
  and state that basis; do not poll delegated chats or rerun external checks
  merely to prepare this memory-based report. Preserve implementation,
  verification, PR, merge, and deployment boundaries. Save a requested daily
  report as dated personal history linked from the main project checkpoint,
  with relevant detailed checkpoints and resume points discoverable. This
  aggregation is a core role of the main session. Another device or agent can
  recover the recorded context after syncing and reading the repository;
  chat history, local execution state, and unrecorded details do not transfer
  automatically. This three-column daily format specializes the general
  multi-request format below.
- For a final report covering multiple requests, prefer a compact two-column
  table: **요청·작업 / 결과**. Check the requested prompts, including intervening
  additions, so no requested item is omitted and no unrelated historical work
  is added. State each outcome plainly; distinguish unfinished verification,
  review, PR and deployment afterward. The user approved this presentation on
  2026-11-09. Preserve its readability rather than expanding the report.
- State whether current operation is affected and the concrete reason. For
  example, newly registered GitHub settings are not used by the current
  deployment code. Avoid an unqualified claim that everything is safe.
- Give the remaining steps in order and make a meeting or user-resume gate
  clear. Do not make the user ask several follow-ups to assemble the status.
- If nothing remains, say so. If work is paused, state the actual agreed
  resume condition; a meeting or waiting phrase from an example does not
  create a gate for unrelated work. Report saving, committing, or pushing as
  complete only after those actions have succeeded.
- Keep this user-facing briefing to a few plain sentences or short bullets.
  Test counts, file lists, implementation history, and detailed handoff
  evidence belong in the checkpoint unless needed to explain an actual issue.

Example: code is complete on a separate branch; GitHub settings are registered
but current deployment code does not consume them; after sharing the Notion
guide at the meeting, validate actual use and recovery, then cut over.

## Database And Sensitive Work

Default database work should be read-only.

- Do not update or delete database rows without explicit approval.
- Do not print full access tokens, passwords, API keys, or Expo push tokens.
- Prefer masked identifiers when full values are not necessary.
- Before ownership migration or destructive cleanup, preview counts and target
  IDs first.

## Continuity Principle

Codex sessions can stay alive, but they should not be treated as the only
source of truth. Personal progress should be written to Git-backed
`codex-personal-context`, while stable team-owned information belongs in the
shared project repository, so work can continue across sessions, devices, and
future AI context resets.
