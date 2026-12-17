# Development Style

## General Style

The user prefers practical, incremental development.

Key preferences:

- Respect existing structure.
- Avoid over-engineering.
- Prefer MVP progress.
- Keep architecture understandable.
- Explain important technical decisions.
- Build from the current stage rather than jumping to a large future design.

## Engineering Bias

When making changes:

- Read existing files first.
- Follow current project patterns.
- Keep edits scoped.
- Avoid unnecessary new abstractions.
- Add documentation when it helps future continuity.
- Prefer working software and validated flows over speculative architecture.

## Project-Aligned Implementation

When extending an existing product codebase, the goal is not to implement the
request as an isolated new solution. First discover how the project already
solves the same class of problem, then preserve its components, props, hooks,
types, state ownership, and layout conventions while meeting the requirement.

"Follow the existing project" applies to the whole implementation method, not
only CSS, naming, or visual similarity. Before coding, inspect the closest
production implementation in the same app and current base version, then match
its component boundaries, hook placement and signatures, API/query/mutation
flow, cache behavior, state ownership, generated types, loading and error
handling, routing, responsive layout, imports, and naming. Do not substitute a
personally preferred pattern merely because it also works.

Use this decision order:

1. Same concept: use the existing component and existing props.
2. Small presentation difference: prefer usage-level composition or a minimal
   additive prop whose default preserves existing behavior.
3. Repeated genuinely new concept: add a shared component, but build it on the
   existing interaction primitives and tokens.
4. Shared change: search all consumers and verify side effects before treating
   the current screen as correct.

Avoid wrappers that only rename existing JSX, unexplained percentage widths,
arbitrary fixed heights, duplicated state abstractions, and new patterns that
appear nowhere else in the app.

## Requirement And Design Scope

- User instruction, 2026-11-26: do not put temporary feature drafts or
  unfinished experiments into the product's working branch or live UI flow.
  Keep unapproved directions in planning records until the behavior is agreed.
  Calling code a draft, or leaving it for later cleanup, does not prevent it
  from shipping. When work is deferred, inspect and remove its provisional
  entry points and dependent code under the authorized scope while preserving
  accepted functionality. This does not prohibit ordinary local work in progress
  on an approved implementation; do not treat it as ready for delivery.

- When citing an existing precedent or team convention as the basis for a
  direction decision, state only the scope verified in code or records (usage
  count, target screens, production presence). Do not generalize a few usages
  into a product-wide rule or present inference as fact (2026-11-19 user rule).

- Across all projects, confirmed product policy is the first source of truth.
  Follow the design for presentation, but give confirmed policy and backend
  requirements/contracts higher priority when they conflict with a design
  frame. A duplicated or stale frame does not create a new setting, data field,
  or behavior. This is the user's explicit 2026-11-05 instruction.
- Reconcile the latest substantive policy decisions and applicable backend
  contract before treating a design difference as a question. If those sources
  settle it, implement the supported result and record the reason. Use an
  equivalent confirmed platform design where applicable; ask only if a material
  conflict remains. Backend drafts and current implementation are evidence, not
  permission to invent a contract or silently override confirmed product policy.
- Implement the user's confirmed requirements and design. Before adding or
  changing user-visible controls, copy, layout, or interaction outside that
  scope, explain the missing requirement, evidence, reason, and concrete proposal
  and obtain user approval. This also applies to error/retry, empty/loading,
  confirmation, automatic navigation/closing, and mock-driven states.
- Reusing a project component or a familiar UX pattern is implementation
  evidence, not evidence that this screen was requested to have that behavior.
  Do not silently fill a design gap with a preferred UX and present it as specified.
- Separate original PM/design/user sources from Codex-authored Jira descriptions,
  plans, and checklists. An AI-authored document cannot retroactively authorize
  the AI's own addition. State when the original source or approval is unavailable.
- Requirements and design documents may lag behind the actual decisions. Across
  all work, compare the latest substantive edits, Slack discussions and follow-up
  decisions, direct user instructions, and current code, then select the supported
  current interpretation and proceed. A document's overall edit time alone is not
  proof that every section supersedes a later discussion. Record the sources and
  reasoning; do not repeatedly ask the user to reconfirm settled decisions merely
  because an older document or duplicate platform frame was not updated.
  This is the user's explicit cross-project direction from 2026-10-29.
- For an already-confirmed cross-product flow, use its latest applicable design
  and established project components for equivalent platform UI when the evidence
  supports that adaptation. Record an adaptation as such, not as a separately
  verified design. Ask only when source reconciliation cannot resolve a genuinely
  new product/design decision. This does not authorize inventing requirements,
  backend contracts, or expanding Git/publication permissions.
- Audit suspected additions before changing them. Missing evidence is not proof
  that an existing behavior is wrong; distinguish confirmed deviations, additions
  needing a decision, and unavailable evidence. Report impact and a proposed
  correction, then wait for the user's approval when investigation-only was asked.
- Apply this rule within the user's existing authorization. Internal implementation
  choices that preserve confirmed UI and behavior do not need repeated approval.
  Do not remove error handling or accessibility behavior wholesale as an audit fix.
- Within authorized implementation, finish routine design decisions autonomously
  and report remaining ambiguities together after the work is ready. Prefer the
  confirmed design and source evidence rather than asking about every small value.
- Apply **Collaborative Decisions And Guideline Exceptions** in
  `AI_WORKFLOW.md` throughout implementation. When the FE fills in design
  details, tell the user at that point which behavior was requested and which
  values, triggers, or fallback positions the FE chose. For example, a user
  can request gentle motion while the FE selects its speed and range.
  At design review, collect these choices in a brief recap the user can
  share with the designer (2026-12-11).
- When the same element has a repeated value across several final design examples
  and only one example differs, use the repeated value unless there is evidence
  that the exception is intentional. A lone mismatch may be a designer mistake;
  record the judgment and recheck if the designer supplies a new explanation.
  On 2026-10-06, the user explicitly chose 12px for the Lab patient card's internal
  gap because several examples used 12px and only the basic example used 8px.

## Project-Aligned Naming

- For UI labels, page names, categories, and documentation, first use the
  names already defined in the project, design system, requirements, or the
  relevant reference. Preserve the meaning; do not present a reference name
  as an official project term without evidence.
- If no defined name exists, prefer a short, familiar description using the
  project's existing vocabulary. Do not invent terminology that needs a
  separate explanation when a plain project-aligned name is available.
- When a genuinely new name is needed or the choice changes the meaning or
  classification, show the proposed name and its reason to the user for review
  before adopting it. Routine use of clear existing terms needs no extra check.
- A display-name correction does not by itself require renaming internal
  folders, public APIs, routes, or symbols. Preserve compatibility and change
  those only when the task requires it.

## Existing UI First

- For a redesign or native replacement, identify the existing source of
  behavior and the new implementation before diagnosing a difference.
  Preserve the established flow unless an explicit requirement changes it.
  Separate a reporter's observation, possible explanation and proposed fix.
  Check the exact data relationships that trigger the report. For dates,
  place the original value, requested date, current date and new selection
  in the same relative order as the example. A test with a future deadline
  cannot prove behavior after that deadline.
- Compare the first visible state, available choices, warnings, confirmation,
  cancel or retry and the resulting request and payload. Locate the first
  divergence. Where implementation is authorized, correct the new client
  and verify the action that diverged, including blocked or duplicate requests.
  Keep an unrelated validation gap in the older client separate. Do not
  reproduce a known defect just to make both clients match.
- If the action matches, examine the difference the user might see, such as
  the month initially shown or a warning hidden by scrolling. Ask for a
  missing reproduction detail only if it affects the next action. Inspect
  deployment history only when identifying the version could change the
  diagnosis. Reuse prior evidence for unchanged paths.

- Across web and apps, ordinary behavior that has no separately confirmed new
  requirement or design follows the product's existing user experience. Reuse
  the established invocation path as well as the component: toast placement and
  header offsets, providers/portals, duration, focus, dismissal, navigation and
  loading/disabled behavior are part of that contract. This is the user's
  explicit 2026-11-05 direction after the notification-center toast review.
- Do not deliberately give a feature a different default merely because the
  component exposes a prop or a standalone preview is easier to implement.
  Inspect the nearest production usage first. Follow confirmed new designs where
  they intentionally differ; do not use "common sense" to invent new screens,
  controls or unresolved product policy. An apparent bug in the shared component
  must be distinguished from a feature-specific override and assessed by its
  actual affected consumers before changing the global behavior.
- For a platform-specific report (2026-12-17), reproduce the same action
  and input on the failing and unaffected platforms. Isolate the first
  difference in the screen, shared component or platform behavior. Check
  comparable consumers before deciding where to fix it. For example, test
  both a stationary tap and small finger movement after a tab sticks.
  Fix local causes locally. For a shared cause, address it at the narrowest
  reliable common boundary and verify representative affected and unaffected
  uses. If that would materially broaden the approved scope, explain the
  evidence, affected screens, options and regression risk to the user and
  wait for their decision before applying the broader change.
- When a user reports an issue in one product, also inspect the equivalent web
  or app flow if it shares the same behavior or credible failure mode. Keep the
  review limited to that related scope, even when the user named only the web.
  This is the user's 2026-11-05 clarification.
- For the same confirmed behavior, align the equivalent implementations unless
  a product-specific policy or technical reason requires a difference. Finding
  and fixing a problem in Office does not complete the equivalent Lab flow.
  Trace each implementation through its rendered result; different code paths
  or absence of the first product's exact symptom are not evidence of parity.
  Reuse an appropriate implementation pattern without forcing unrelated code
  into a shared abstraction. This is the user's 2026-11-13 clarification.
- For inline setting saves, distinguish temporary input blocking from actual
  permission/error-disabled styling. Check the complete before/pending/after
  experience: text and control colors, opacity, loading indicators, layout and
  scroll position, duplicate prevention, and failure recovery. A missing
  spinner alone does not prove that the screen does not flicker. Preserve any
  explicitly designed progress/disabled feedback rather than overriding policy.
- Evaluate responsiveness as well as flicker. For authorized ordinary reversible
  setting controls, prefer immediate display of the user's selection when it can
  be safely reconciled: retain it on confirmed success; on failure, reconcile
  with the server or restore the confirmed value, use existing error feedback,
  and allow retry. Do not leave a false saved state until the next visit. Follow
  a confirmed product requirement when it calls for different behavior.
- Separate a pending displayed choice from confirmed server/cache state; do not
  report a successful save or analytics event before confirmation. Preserve
  dependent controls and exclude stale requests after account/affiliation changes.
  Sequential clicks can still overlap asynchronous requests. Keep proportionate
  duplicate/write guards, especially for whole-object PUTs, without adding
  queues, debounce or new APIs for hypothetical volume concerns. Use the existing
  mutation pattern and explain any necessary wait. This is the user's 2026-11-13
  clarification after the notification settings flicker/response fixes.
- User clarification, 2026-11-17: a reported pause during repeated profile
  toggles is a concrete interaction defect, not a hypothetical volume concern.
  For an authorized fix, keep displayed choices responsive and retain the
  latest pending choice per field. Serialize writes to the same field; when
  the confirmed API contract updates independent fields through separate
  PATCH endpoints, do not make unrelated switches wait for each other or for
  a full-profile confirmation GET. Whole-object PUTs or coupled settings need
  their own ordering/conflict guard; never assume they are independent.
  Preserve confirmed cache values, failure recovery, stale-response and
  account-change guards, and a final server reconciliation that does not block
  new choices. Check the first click and alternating rapid clicks as well as a
  single save. Do not apply this automatically to unrelated settings with
  different save contracts. This was confirmed by profile real-device feedback
  on 2026-11-17; a smooth optimistic UI is not proof of server persistence.
- For timing defects (switch flicker or Safe Area color lag), final screenshots
  alone are insufficient. Inspect the transition itself and compare with an
  existing working invocation path. Distinguish a confirmed local improvement
  from the user's final real-device QA; do not repeat a full service sweep.
- Verify equivalent affected products on the relevant platforms before marking
  the fix complete. If a required check cannot be performed, name the precise
  product/platform/condition and, only when needed, request the user's device
  check. Never describe an unverified counterpart as unaffected or completed.
- Use existing Button `size`, `variant`, `color`, `width`, and state props
  before creating styled action-button variants.
- Use Typography variants and theme colors instead of restating font metrics
  and raw colors. Add a palette/theme token when Figma requires a genuinely
  missing color.
- Use the existing icon library instead of drawing local SVGs.
- Use Modal header, footer, body, size, and close props before adding a shell,
  transient-prop adapter, or page-specific dim behavior.
- Preserve Breadcrumb, Header, DataGrid, and other layout primitives when the
  usage composition can be corrected without changing the shared default.
- A dedicated component should encapsulate real domain behavior, remove
  meaningful duplication, or provide reuse; otherwise keep the direct project
  primitive.

## Design-System Boundaries

- Keep design-system UI independent of business domains. Order forms, payment
  workflows, chat panels, and other business-specific composites belong to the
  feature or domain layer and must not be classified as design-system primitives.
- Business components may compose generic UI through props, callbacks, and
  children. Generic UI must not import business components or own domain API
  calls, permissions, business states, or workflow rules.
- A component living under a shared `ui` directory does not automatically make
  it part of the design system. Define the catalog and AI-generation component
  scope explicitly; preserve compatibility while planning any folder/export
  separation rather than assuming it is already complete.
- Use domain-neutral catalog categories and sample content. Prefer names from
  the design source; identify any added grouping as a catalog convention.

## Interaction Components

- Treat dropdown trigger, portaled menu, outside click, Escape, focus restore,
  disabled state, width, and position as one interaction contract.
- Keep Figma hover, focus, open, selected, and disabled states distinct. Do not
  add selected checks, selected-row backgrounds, or table hover unless the
  design calls for them.
- A menu that must escape a table, drawer, or modal must use the project's
  portal/fixed-position pattern and must not gain an accidental inner scroll.
- When a dropdown is designed to open over later fields inside a fixed-height
  modal, reuse the modal's existing overflow escape option and keep scrolling
  inside the menu list. Do not make the modal body grow or scroll with the menu,
  and do not invent a different opening direction without a confirmed design.
- When a new specialized component replaces a temporary shared modification,
  re-evaluate and remove the shared modification if it is no longer needed.
- Generic interaction behavior belongs in the UI component; domain API state
  and workflow-specific orchestration belong in the usage layer.
- When an automatic hint overlaps a tutorial, check both visibility and
  dismissal events. A hint behind an overlay can still consume a click or
  Escape and be marked as seen. For hints that should wait, use the shared
  tutorial state from the intro through the final step. In DLOS, see
  `shared/dlos/README.md` under Tutorial for `deferDuringTutorial` and
  `useTutorialActive()`. Leave unrelated controls and critical alerts alone.
- For multi-step guidance, verify the agreed backdrop, Escape and explicit
  close actions on first and repeat visits. Exercise the actual event used
  by the component (including `mousedown` when applicable). Check that the
  closing gesture cannot also dismiss the next hint, that deferred hints
  retain their read state, and that current display conditions still hold
  after a resize. Keep visit, expiry and dismissal policies with the caller.
- When an introduction is a navigable step, derive progress and navigation
  from that introduction and the currently visible targets. Treat example
  step numbers as illustrative unless the count is explicitly fixed. On Back,
  retain the visit and choices. On Next, recheck the first available target.
  Test a round trip with an earlier target added or removed while the
  introduction is open.
- If a guide moves the page, test entry, Back, changing direction during
  movement, dismissal and completion. Check the actual target and header
  inset, focus, input blocking and reduced motion. Keep the agreed return
  position and timing specific to the consuming screen.

## Layout, Table, And Scroll

- Reuse the existing table/list component that owns fixed headers and body
  scrolling instead of recreating table CSS cell by cell.
- Decide whether the page, table body, modal, or drawer owns scrolling. Avoid
  double vertical scroll and keep a fixed header outside the scrolling body.
- Distinguish minimum height from maximum/viewport height. Do not turn a design
  minimum into an arbitrary fixed full-screen height.
- Check the sum of container, first/last-cell, and component padding before
  adding padding to every row.
- Let long text and data rows grow naturally. Use stable dimensions only for
  fixed-format controls and containers.
- When sticky positioning or scroll correction depends on another component,
  record the dependency and what to retest in a nearby comment or maintained
  developer guide. Prefer a stable ref or public component API when available.
  A changed scroll parent, inset or internal selector can silently break the
  adjustment. Verify pinning and release, the reader's position and access to
  controls after resizing or changing content. Distinguish expected runtime
  cost from measured performance.
- Scroll-linked anchor tabs (sticky section tabs, collapsible last section):
  design one selection rule that covers hand scrolling, tab taps, expand and
  collapse together before patching symptoms. Do not stack per-case rules such
  as "force the last tab at the bottom" or blank filler space to let short
  sections reach the top. Default: the baseline sits under the tabs, and in the
  last screen of scroll it moves toward the viewport bottom in proportion to
  the remaining distance, so every section is selected in order. Recompute on
  content size changes too. A tapped tab stays selected until the user drags.
  Reference: Lab app DL-17718 `getOrderDetailVisibleAnchor` (2026-12-11).

## API, Types, And Loading State

- Follow the current app's data-fetching and mutation style instead of mixing
  in a personally preferred async/await or try/catch structure.
- Match the existing hook boundary as well as its syntax: where data is fetched,
  where redirects and side effects live, how callbacks are exposed, who owns
  loading/error state, and how query keys and invalidation are organized.
- Use the syntax of the library major version on the current base branch.
- Use generated DTOs and EnumTypes through the project's existing type
  boundaries, reconciling their source environment with **API Contracts Across
  Environments** below. Prefer project-style domain aliases over repeating
  string unions.
- Keep child props semantic and generic, such as `isLoading`; do not leak the
  parent's internal `isValidating` or `isSubmitting` implementation into the
  child API.
- Scope loading and duplicate-request guards to the affected row, field, or
  action. Do not disable every dropdown for an unrelated mutation.
- If a list or action cannot be used while loading, show the product's existing
  loading feedback in that area. Do not leave an apparently actionable list and
  silently discard clicks. Track loading state during rendering as well as in
  action guards so the UI recovers when the request finishes; a missing design
  frame is not a reason to omit the established loading behavior.
- Use optimistic cache updates only with a clear rollback path, then invalidate
  the narrow query scope needed after success.
- Preserve default refetch behavior unless a demonstrated problem justifies a
  change.
- Add refs/effects only when they solve a concrete stale-closure, race, or
  synchronous duplicate-request problem that state alone cannot solve.

### API Contracts Across Environments

The user clarified this workflow on 2026-11-06. Apply it across projects when
backend environments or their published schemas are at different revisions.

- For an FE feasibility question, trace the relevant screen to the contract
  available to that client. Check whether existing data is sufficient to
  derive the result reliably. If it is, own the FE mapping or implementation.
  If it is missing, name the minimum field, endpoint or decision needed and
  its owner. Limit the request to the call where the decision is made.
- Separate client evidence from server internals. A database column, entity
  or internal query can suggest an extension. It does not establish the values
  stored for every case, rollout to the target environment, or what the client
  receives. Distinguish list and detail responses from internal records.
  Report any estimate or heuristic, its failure case and the remaining gap.
- Where DEV normally precedes STG, as in Dentlink, that rollout order is not
  guaranteed. A change can be delivered to STG first. A field missing from DEV
  Swagger proves only its absence from that schema, not its absence from STG
  or an undecided contract.
- Identify the backend environment relevant to the task. If its confirmed
  contract is ahead of DEV, use that environment's available Swagger. If its
  schema is unavailable or outdated, use the backend-confirmed request/response
  contract supported by actual responses. Do not block authorized FE integration
  solely because DEV Swagger lags behind.
  Record which environment and source support the field; distinguish direct
  inspection from the user's confirmation with backend. Reuse sufficient
  current evidence; this does not require querying every environment or real
  API again for every task.
- In the established Swagger workflow, FE consumes checked-in generated or
  copied types and app/domain models; it does not read Swagger at runtime.
  Trace the type the actual API wrapper and feature consume, and update the
  necessary FE declarations from the confirmed target-environment contract
  through the repository's existing type/export boundaries.
- Generated Swagger files (user, 2026-11-12): they are regenerated over time,
  so commit the generator output as it is and never hand-edit it. Put the
  needed changes only in the FE-derived layer built on top of it (app-facing
  exports, domain types, mappers, feature code).
- Keep field presence, boolean value, requiredness, and nullability distinct.
  One response containing a field does not establish that it is required in
  every response or already deployed in other environments. Preserve confirmed
  missing-value behavior and infer no new policy from the rollout difference.
- Keep generation and manual model updates scoped to the task. Do not import
  unrelated generated changes or change the default generator/runtime backend
  environment merely to consume one confirmed contract. Contract reconciliation
  does not itself authorize deployment or work in another product repository.

### Dentlink Amplitude Events

Use the Notion event and property definitions, including their comments, for
event names, types and values. Map available API data to those values in the
client. Check actual user actions before adding tracking. Keep a record of
unavailable data or actions and any agreed exclusions.

For authorized status updates, mark an event 개발 완료 once its implementation
and agreed exclusions are complete for all requested consumers. The user
confirmed on 2026-12-14 that code completion determines this status. Verify
the saved status. Track release, QA and observed ingestion separately. Check
remaining callers in other products before marking an event 미운영.

### Dentlink App Implementation Boundaries

Confirmed during the 2026-11-12 Office/Lab review reconciliation. These enforce
the apps' existing team conventions; they do not authorize unrelated refactors.

- Read the target app's current `CLAUDE.md` and `AGENTS.md` before implementing.
  Check the final diff against the same conventions. An existing inconsistent
  file does not authorize extending that pattern.
- Keep `src/models/` generator-owned. Do not add handwritten API declarations
  there or hand-edit generated files. Put FE-derived types, compatibility
  adjustments and display models in the app's existing type/service layer.
- Use styled-components for component styling, including follow-up fixes.
  Do not introduce or retain `StyleSheet.create` in the changed feature without
  an explicit documented exception. For third-party style props, follow the
  surrounding styled-components/attrs pattern while preserving refs,
  measurement, safe areas and interactions. Do not change shared defaults
  merely to replace a local declaration.
- Validate response shapes needed by the feature at the service boundary:
  collection containers, nullable elements and nested collections used by
  rendering or saving. Reject malformed required data through the existing
  query error/retry UI; do not silently drop records or turn missing required
  collections into empty arrays. Honor documented optional fields, and prevent
  full-replacement saves from incomplete responses. This does not require a
  new validation library.
- Apply **App Screen Runtime Verification Before Merge** to the final revision,
  including review fixes and relevant existing consumers of changed shared
  code. Keep verification proportional to the impact and distinguish static
  checks, final-code device verification and user QA.
- Server-saved toggles in the apps (learned from DL-17501/DL-17524, 2026-11-19).
  The shared design-system `Switch` is not defective; problems came from the
  screen and save flow around it. When a switch saves to the server:
  - Show the tapped value immediately, keep the switch enabled during save and
    confirmation, serialize writes per field, and save the latest pending choice.
    Use `disabled` only for unusable states (no permission, load error, no
    confirmed value), not for pending/fetching.
  - Compute the next value from the latest chosen value (a ref), not only from
    the `!value` the switch passes, so taps that arrive before a slow re-render
    still alternate correctly.
  - After saving, a confirmation GET can briefly return the previous value
    (observed on DEV right after PATCH). Do not overwrite the just-saved value
    with a differing result; re-check with the existing bounded delays
    (0/200/500/1000ms, as in notification settings), adopt the server value only
    if it still differs, and stop when a newer tap arrives.
  - Keep toggle state in a small component so a tap does not re-render a whole
    list or screen (Android JS cost was ~170ms on a FlatList screen).
  - Do not drive `RefreshControl refreshing` from background refetches; show it
    only for user pull-to-refresh.
  - Inside lists that can remount (e.g. FlatList `key` changes), pass
    `animateOnMount={false}`; give small switches `hitSlop={10}` like Profile.
  - Fix at the usage site; do not change shared `Switch` defaults without an
    explicit scope decision.
  - Verify first tap, rapid alternating taps and revert-after-save on both OS.
    For timing, temporary `[tag]` logs read from `adb logcat -s ReactNativeJS`
    and the iOS `com.facebook.react.log` stream work; remove them afterwards and
    ask before launching simulators/emulators.
- Release-path reporting (2026-11-19 user rule, always): when discussing app
  work, flag only what needs a store-reviewed native build (new native
  dependency, permission, native config or binary change). Do not raise
  CodePush propagation gaps, users on a not-yet-updated bundle, or "old app
  version" transitional behavior; those are normal development states and need
  no mention or fallback unless the user asks.

## Dentlink Client Implementation Defaults

These defaults were consolidated from the full `feature/DL-15223` lifecycle:
Admin and Clinic implementation, changing Figma and comments, Swagger/API
rollout, authentication and authorization, PDF reuse, generated files, browser
QA, and analytics. They are not rules learned only from DL-15801 or Amplitude.

Treat them as reusable project-aligned defaults for new `dentlink-client`
features, not as permission to ignore newer code or a verified exception.
Recheck the closest implementation in the target app and current branch before
applying them.

- Before editing, reconcile the Jira parent and related FE cards/comments,
  FigJam flow, target Figma nodes/variants/comments, deployed Swagger contract,
  live branch state, and the closest production implementation in the same app.
  Keep inaccessible, undecided, and backend-pending items explicit rather than
  completing them by assumption.
- Work in replaceable stages when requirements arrive asynchronously: preserve
  a clean UI/data boundary while an API is pending. When the contract arrives,
  inspect its target environment and update the needed generated/domain types
  through the established workflow, excluding unrelated generation changes.
  Connect it through the app's existing service, domain type, and query layer.
  Do not leave fixtures mixed into the server-backed result after migration.
- Treat Figma as the source for product intent, information hierarchy, states,
  interactions, and intentional visual details rather than an instruction to
  duplicate every pixel with new CSS. Read sibling variants and comments, then
  verify the relevant real browser state before claiming design alignment.
- Place cross-cutting behavior at its narrowest owning boundary. For example,
  resolve a default landing view in the login destination flow instead of
  redirecting every authenticated navigation, and treat menu visibility and
  direct-route authorization as separate protections.
- Keep implementation, local checks, user visual QA, integration, deployed
  revision, real-data verification, and live analytics delivery as distinct
  completion states. A commit or successful push proves only the states that
  were actually checked.
- Keep Jira implementation comments stable and scoped to the card: summarize
  the implemented change and, when useful, its concise verification evidence.
  Do not write transient deployment wording such as pending deployment,
  staging deployment complete, a CodePush label, or a PR deployment state in
  those comments. Use the card's current workflow status plus live deployment
  evidence to determine delivery state instead. Record deployment details in a
  comment only when the deployment itself is the card's defect or investigation
  subject.
- When the user asks only whether a feature is complete or what functionality
  remains, report actionable product-development work only. Do not mix in PR
  integration, deployment revision, real-data regression QA, live analytics
  receipt, or external comment-posting status unless the user also asks for
  delivery, QA, operations, or full checkpoint status.

- Keep Clinic and Admin patterns separate. A Clinic feature should follow the
  nearest Clinic screen, hook, service, routing, and state-ownership pattern;
  an Admin feature should follow the nearest Admin CRUD, form, query, and table
  pattern. Do not transfer a sibling app's style merely because it is in the
  same monorepo.
- Treat Swagger generation output as a snapshot of its source environment's
  transport contract; reconcile environment differences using **API Contracts
  Across Environments**. Handwritten model and feature code should consume the
  repository's app-facing exports, domain types, and API wrappers; do not import
  generated `data-contracts` directly
  from a handwritten feature type merely to save a small type definition.
- Keep query and mutation ownership at the same hook or service boundary used
  by neighboring code. Components should receive semantic data, loading state,
  and callbacks rather than mutation objects or duplicated invalidation and
  navigation logic.
- Respect each repository's actual model boundary. Dentlink web's
  `shared/models` already owns handwritten domain types, API wrappers and
  request-value transformations; the apps' generator-only `src/models` rule
  does not make those web files invalid. Keep presentation grouping, labels,
  visibility and layout transformations with the UI/feature that owns them,
  rather than coupling them to transport models.
- Match selection cardinality end to end. If the UI allows multiple values and
  the API accepts an array, preserve every selected value in state and the
  request. Define sentinel options such as `all` explicitly so selecting it
  clears specific values and clearing the final specific value restores the
  intended default. Before extracting or consolidating selection logic into a
  shared helper, record the existing truth table for empty, sentinel, single,
  and multiple values, then verify every consumer against that table. A cleanup
  or helper rename is not behavior-preserving if it silently changes
  cardinality.
- When a selector must offer the complete set from a paginated endpoint, do not
  silently treat the first `100` records as complete. Use the existing
  server-search interaction when available, or page until the response total
  is satisfied.
- Use Dentlink's shared date and currency utilities for user-visible values and
  derive the locale/date format from the real Organization, Office, or user
  country context. Keep API date parameters in the contract format through the
  same utility; avoid direct `date-fns` formatting, string replacement, and a
  hardcoded locale when a shared formatter already owns the rule.
- For a date-only filter whose API already receives the browser IANA timezone
  through `zone-id`, use the browser-local calendar date unless the contract
  provides and requires a more specific entity timezone. Do not infer a current
  date from `countryCode` alone because one country may span multiple timezones.
  Check whether the shared calendar's end boundary is inclusive or exclusive;
  Dentlink's current `enabledEndDate` is exclusive, so passing the next calendar
  day is the existing way to make today the last selectable date, not to permit
  a future date.
- Extend an existing shared input with a minimal optional prop when the
  difference is real and reusable. For programmatic form updates, add a
  controlled `value` path while preserving the existing uncontrolled
  `defaultValue` or `defaultValues` behavior and defaults for all current
  consumers.
- When design arrives before an API, keep fixture data behind a boundary that
  can be replaced by the normal query layer. Once a real API is deployed,
  regenerate and inspect the contract before replacing fixtures; do not invent
  endpoints, fields, or response behavior that are still undecided.
- If a backend-dependent export is not deployed, it is acceptable to complete
  the validated modal and isolated presentation/PDF renderer first, but keep an
  explicit adapter boundary and do not invent the endpoint, request DTO, result
  source, download behavior, or error contract. Reuse existing PDF primitives,
  isolate a genuinely new document from legacy routes, and preserve server-owned
  row ordering unless the contract assigns sorting to the client.
- Separate report business data from presentation context. Before requesting a
  new response field, check the exact PDF design and the authenticated profile
  state already owned by the app. Reuse the existing locale or currency code
  when it is stable product context, and do not add symbols to rows or summaries
  when the design intentionally shows a code only at the grand total.
- For edit forms whose detail response may include nullable or unassigned
  relations, separate display coverage from mutation payload. Let the response
  represent available unassigned items when required, but initialize selection
  and submit only relations with valid IDs; do not add a second fetch when the
  canonical detail response already owns the full relation set.
- When a required relationship label has a sensible value on the entity the
  user just selected, prefill that value for creation and keep it editable.
  Do not overwrite an existing server value when initializing edit mode, and
  preserve the normal required-field validation when the source value is absent.
- Before calling a long-lived feature branch merge-ready, compare it with the
  current base branch using a non-mutating merge check. Passing feature-local
  types, lint, hooks, and browser QA does not remove integration risk when the
  base has overlapping later work or generated-file conflicts. Check imports
  of modules removed on the other branch and newly added consumers of changed
  props even when Git reports no conflict. For these cases, type-check the
  affected services against the combined sources. When another product retires
  its UI, preserve the remaining product's actions in its own domain. During the real
  merge, do not apply `ours` or `theirs` to every conflict: classify each file
  by responsibility and chronology, preserve the base's newer common behavior,
  and preserve later feature-specific work where it intentionally supersedes
  the base. For generated files, keep non-conflicting changes from both sides
  and resolve only the overlapping contract from the newest deployed source;
  regenerate union-style outputs such as icon indexes from the merged assets.
  Before committing, compare feature-owned conflict files with the pre-merge
  first parent and verify that the base commit is an ancestor of the result.

## Dentlink Story Point Estimation

Dentlink uses a time-based story-point convention rather than Fibonacci-style
relative complexity.
The 2026-11-04 [team feedback](https://innovaidhq.slack.com/archives/C09613TBE5A/p1793765218878199)
asks for AI-generated points to be checked; it does not change this scale or
identify a particular issue, excessive duration, or required reduction.

- `1 point` means one developer working day: 6 productive work hours. The
  user clarified on 2026-10-27 that roughly 2 hours of an 8-hour day are
  excluded for meetings; do not add that same daily allowance again as a
  blanket estimation buffer.
- Use `0.5 point` for about 3 hours and `0.25 point` for about 1.5 hours.
- Use the same proportional scale for work longer than one day, such as `1.5`
  for about 9 hours and `2` for about 12 hours.
- Estimate Jira FE work in this unit by default. Do not translate a conventional
  Fibonacci estimate such as 3, 5, or 8 directly into Dentlink story points.
- Treat every AI-generated estimate as a reviewable draft, even when the
  requirements look settled. State material API/design/ownership uncertainty
  and let the user review the basis and make the final adjustment. Creating a
  Jira card with AI does not validate or authorize its story-point value.
- Before proposing points, show a compact task-level basis: confirmed scope,
  reusable or completed work, remaining implementation/integration/checks,
  estimated productive hours, assumptions, and resulting hours / 6 points.
  Compare with relevant actual work where available. Avoid adding completed
  preparation, shared work, or the same risk/meeting allowance more than once.
- Define whose effort is measured. Account for the user's actual one-person
  plus Codex workflow and observed reuse or AI assistance; do not store
  hypothetical unaided developer-days as actual effort while separately
  assuming AI makes the calendar shorter. Unmeasured AI speedups and agent
  counts are not evidence for a fixed multiplier or divisor. Preserve the
  necessary human review, integration, and final-code runtime checks.
- Check the units before sharing both points and an elapsed schedule. State
  whether card hours represent expected human effort with AI assistance or
  another explicitly labeled comparison; do not silently mix those measures.
  Explain any gap between summed effort and available human hours through
  task ownership, dependencies, justified overlap, and review/integration
  capacity. A numerically correct sum alone does not validate the estimate.
- Show material uncertainty as an explicit assumption or justified range,
  not unexplained padding on every card and again on the total. Revisit the
  basis when scope or actual progress changes; do not preserve an old total
  merely because it has already been shared, or reduce it merely to look fast.
- A vague request to check points does not identify a specific card or prove
  overestimation. Separate the source statement from hypotheses and inspect
  the estimate before proposing a change. Jira point writes still require
  authorization for the reviewed value or an explicitly labeled draft.
- Follow **Product Planning, Estimation, And Delivery** in
  `SESSION_WORKFLOW.md`. Explicitly state whether estimates include API
  integration, developer testing, review/QA corrections, user QA, and delivery.
  Separate product effort and dependency waiting; an estimate is not a
  promised calendar date or authority to write Jira story-point fields.
- For schedule sharing, account for work that can overlap across independent
  repositories. The user confirmed on 2026-10-27 that their current operating
  model is one human working with Codex in the same feature session, with
  independent product tasks running in parallel when practical. Do not assume
  one human per product or require the user to coordinate extra sessions.
- Show product-level effort separately from the elapsed working-day plan.
  Shared decisions, prerequisite patterns, review, integration, and final
  runtime verification constrain overlap; do not simply sum all product days
  or divide them by the number of agents. Taking only the longest product's
  duration is not a justified schedule unless independent execution capacity,
  prerequisite handoffs, and the human's shared work have been accounted for.
  Label assumed overlap and any unmeasured productivity gain, and recalibrate
  against actual progress. When scope changes, rebuild the affected schedule
  rather than retaining an unsupported earlier parallelism assumption.
- Include FE analysis, UX feasibility review, and design in planning/development
  estimates. Separate already-completed planning from remaining work so it is
  counted once, and label a planning allocation separately from measured worklogs.
- When the user asks for a development-only estimate, exclude the separate QA
  phase, QA-driven follow-up fixes, deployment, and external waiting. Keep
  required developer checks, integration checks, and final-code app runtime
  verification explicitly allocated within development. If a previous QA line
  bundled those checks with a separate QA phase, split it before subtracting;
  do not remove its entire effort while keeping the same verification duties.
  This scheduling boundary does not waive the app runtime evidence required
  before final QA or merge, or authorize starting verification outside scope.
- Record each Jira product card's own effort; put the parallel elapsed schedule
  and its assumptions in the shared planning explanation. Do not make a sum of
  product estimates appear to be the promised delivery duration.

## App Screen Safe Areas And Background Transitions

**Mandatory for every added app screen** (user instruction, 2026-11-17),
including auxiliary credit/billing/list screens. Also apply when changing a
screen's navigation, background, header or safe-area handling. This is part of
implementation completeness, not optional polish left for QA to discover.

- Match the established screen's notch/status-bar area, safe area, header and
  body backgrounds, including intentional differences. Apply the screen's
  correct inset exactly once; avoid double padding or missing top space.
- Compare with a working screen in the same navigation structure. A bottom-tab
  transition and a nested native-stack push/pop are different; copying a global
  background setter or a focus/effect timing patch is not sufficient evidence.
- Keep a screen's background with the screen through entry, back/swipe-back and
  return to home/profile. Where screens own their safe-area backgrounds, use
  the actual screen/tab's explicit color, not an unreliable parent inference of
  a nested route. Outgoing and incoming screens must not overwrite each other's
  colors during transition. Preserve dynamic/special screen colors.
- Include the newly added screen and its entry/return screens in the focused
  review. If changing shared/root layout, check affected existing home/profile
  tabs for static color mismatch as well as transition lag. Check equivalent
  Office/Lab behavior while preserving each product's intentional colors.
- A final still image cannot establish correct timing. Follow the risk-based
  runtime rule below for how to verify, and honor explicit instructions to skip
  execution. Record unverified behavior rather than declaring it resolved;
  distinguish user-reported device success from agent-run verification. This
  mandatory implementation checklist does not require a full app sweep or a
  simulator/emulator run after every edit.

## App Screen Runtime Verification Before Merge

**2026-11-16 user update:** device testing is risk-based, not mandatory after
every app edit, review fix, commit, or base-branch integration. This supersedes
the earlier blanket requirement while preserving truthful verification and
crash prevention. Apply the same decision in solo work and user-preview mode.

- Run simulator/emulator checks for initial feature implementation, an explicit
  user request, or a concrete runtime risk that warrants them: crashes, navigation,
  authentication/permissions, native integration, or consequential asynchronous
  state/persistence changes. Identify the actual failure mode before launching.
- Small, low-risk copy/style/type changes and review cleanups normally use the
  relevant existing tests, lint/type checks, and diff review. They do not
  automatically require devices, a rebuild, or a full regression run. Conversely,
  a small line count does not make a real runtime risk harmless.
- Reuse adequate evidence when the behavior and relevant dependencies are
  unchanged. A new commit SHA, PR base, or resolved review alone is not a reason
  to repeat device verification. After integration, check overlap and changed
  shared behavior first; exercise only cases whose prior evidence is invalidated.
- When device verification is justified, use the final relevant code and a
  compatible installed binary. Reuse an existing build when suitable. Verify
  affected platforms; cover both iOS/Android when the risky shared behavior
  affects both. Add roles and entry routes only when they affect the change.
- Exercise the relevant changed interaction and failure condition. For a hook,
  store, or effect regression, test the real stateful interaction rather than
  treating a mock of both sides as sufficient integration proof. Do not expand
  a focused check into unrelated screens, roles, or full-service QA.
- Record checks performed, relevant existing evidence reused, and any concrete
  unverified risk briefly. If a necessary runtime check cannot be completed,
  state that specific gap and do not claim the affected behavior is verified.
  Skipping an unnecessary device run is not itself a merge-readiness blocker.
- Stop when the relevant evidence is sufficient. Do not repeat runs for a pass
  count or keep devices/testing alive while a review or backend answer is pending.
  User QA, real push delivery, OTA receipt, and store release remain distinct.
- This verification policy does not authorize merge or deployment. After an
  authorized delivery, follow the proportional App Deployment Handoff in
  SESSION_WORKFLOW.md using the evidence already gathered.

## Figma And QA

### Web and app visual verification (2026-12-15)

- Treat the supplied design as an implementation requirement from the first
  pass. FE owns visual fidelity before designer QA on web and native apps.
  Verify functional behavior, permission and data-dependent display, and
  visual fidelity independently. A passing check in one area proves only that
  area. Cover every supplied screen, variant and interaction, including ones
  the user did not flag. Give lower priority to unusual cases without a design.
- Before coding each distinct UI, trace its Figma instance to the actual
  component in the product's approved design system (DLOS, DLDS or the native
  equivalent). Match variant, size, state, slots, style and variable bindings,
  asset and local overrides to the available props and defaults. Compare the
  resolved values. Names can differ across libraries, and identical names can
  resolve to different drawings or dimensions. Reuse that mapping for the same
  instance and check each context for overrides. Keep a short record of the
  reference, implementation and verification with the feature notes.
- Render the first instance before applying it elsewhere. Confirm the result
  under the real parent layout, font, theme and platform. Measure discrepancies
  at their source (component, caller, theme or layout). Correct the mapping
  first. Avoid reconstructing a supplied component from guessed pixel values
  or overriding every occurrence separately. If a shared defect is confirmed,
  check affected callers and add a focused regression check when feasible.
  Keep a screen-specific exception local. Report missing variants, decisions
  and their effects, and follow Requirement And Design Scope for approvals.
- For web and app QA, assess each FE interpretation against the designer's
  intended outcome. Explain a concrete case where it could fail, the user
  impact, what was verified and whether the change is safe to keep. If the
  API cannot identify the right data, recommend the smallest backend contract
  change. If visual sources conflict, identify the exact design decision to
  confirm. Say when neither is needed. Flag temporary assumptions when found
  and at handoff, and distinguish FE mitigation from a guaranteed result.
- Compare both directions. Check for missing design content and for existing
  or newly introduced content that has no matching reference. Include
  conditional labels, metadata, secondary actions, dialogs and empty states.
  For an existing behavior absent from a sample, identify the prior caller
  and exact display condition. Preserve established behavior pending a
  confirmed change and flag the difference as soon as it is found. A new
  unapproved behavior requires a decision. A user-found discrepancy warrants
  checking the other instances that share its cause before reporting it fixed.

- Treat icons, illustrations and images as design evidence on both web and
  apps. Compare the actual reference node with the rendered asset for each
  state. Check paths, silhouette, stroke, fill, tint, orientation, aspect
  ratio and cropping. Measure the drawing separately from its button or touch
  target. A matching asset name or similar meaning is insufficient.
- Reuse a matching source, or add the original artwork through the project's
  asset pipeline. Preserve unrelated consumers. Where a variant is missing or
  intentionally different, report the choice and its effect when found and
  again at handoff. Identify what was checked in source, in a rendered
  component, on a live screen, or left unverified.

- Start a design change with a list of target frames, states, breakpoints and
  designer threads, including replies. Record the expected typeface, weight,
  size, line height, letter spacing, colors, gaps, padding, borders, radii,
  alignment and icon dimensions from the actual frames and variants.
- Match the product's design system to those values. Verify the effective
  result after font loading, resets, inherited styles and platform defaults.
  Check accepted units as well. For example, confirm a numeric height becomes
  a valid CSS length and that the rendered element occupies that space.
- Compare screenshots at matching logical sizes and comparable data. Measure
  rendered styles and geometry in the browser or native view. Check responsive
  boundaries, long and empty content, overlays and relevant interaction states.
  Recheck shared consumers affected by a fix. For repeatable screens, prefer
  a visual regression check against a reviewed baseline when available.
- For rows with variable content beside a timestamp, amount or action, verify
  the trailing item's actual position with both short and long content. Include
  optional rows and badges. Check which item wraps or truncates at the narrow
  reference, and disclose any breakpoint inferred between supplied examples.
- Follow a selection through save, failure and dismissal. If a new picker
  replaces an existing selection dialog, check for an unintended second
  selection step. Preserve required confirmations and other entry paths.
- When changing overlapping cards or fixed navigation, open existing dialogs
  from the affected content. Check dimming, background interaction and recovery
  after dismissal. On web, check non-portal dialogs for ancestor stacking
  contexts before changing layer values. Prefer the established portal for
  new page-level dialogs. On native, verify the actual modal or sheet host.
- Track each frame/state as measured, visually reviewed, code-only or unverified.
  Use fixtures for unavailable states and identify what they replace. Revisit
  gaps on the next review. Test counts, functional checks and comment reviews
  alone cannot establish visual parity. Report remaining gaps, design conflicts
  and discretionary choices even when the result looks good.

### Scope and source priority

- Inspect the provided node and sibling variants for desktop, mobile, long
  text, empty/loading, and status-specific states. A single screenshot is not
  the entire requirement.
- Review the full flow: entry point, list, detail, modal/drawer, dropdown,
  status actions, closing, back navigation, portal stacking, and scrolling.
- Compare Figma with the real browser when visual QA is in scope. For states
  unavailable in live data, compare Figma with the exact conditional code.
  This design comparison does not replace the mandatory app runtime gate above.
- Respect explicit unsupported surfaces; do not mark them missing or invent a
  responsive feature without a requirement.
- Figma source priority (2026-12-10 user rule, all work): the drawn design
  (frames, component variants) is the truth. Figma component descriptions
  (the text in a component's description field) are secondary and may be
  stale drafts: when a description says something the drawing does not show
  (e.g. an icon), follow the drawing and do not treat it as a conflict or a
  designer question. Logic and policy still follow the web (or the dentist
  app). Canvas "Description" annotation frames next to screens are separate
  designer notes; treat them per the same priority and report any that the
  drawing or the web contradicts.
- Special-state example frames (2026-12-11, DL-17718 other-lab banner): when
  a frame shows one state (e.g. a read-only banner), implement the part newly
  drawn for that state. The rest is often copied from the normal screen; if it
  shows items the existing policy hides (other-lab extra fee, memo, status
  change), keep the policy. A state like "other lab" is not a separate screen:
  it blocks specific actions/areas of the normal screen, so read the web
  conditions (`isDifferentLab`, `getOrderAccess`) and match each one instead of
  asking the designer. When a dedicated design arrives for something
  implemented without one, replace the interim UI right away and record it.
- Shared app UI stays shared (2026-12-11 user rule, DL-17718 scroll-to-top):
  for UI that other screens already have (scroll-to-top button, etc.), use
  the existing common component and its show/hide rule as-is. Do not build a
  screen-specific copy or override its look, even if a frame draws it
  slightly differently. Before adding such UI, grep how other screens do it.
- Latest design wins (2026-12-11 user rule): implement the latest Figma
  visuals and designer comments ("can I wrap it like this?", "make it 900")
  as intended unless clearly broken or erroneous; do not hold them as designer
  questions. Apply a comment's rule to every place it plainly covers, not only
  the commented frame. For a suggestion between others (e.g. calendar shade),
  check the web first; if the web already does it, match and close.
- Design gaps in a new native screen (2026-12-14 user rule, DL-17718): the app
  never had this screen natively, so the app design comes first. When the design
  is missing a case or a needed concept (e.g. a row the design never drew for
  this state), borrow the concept from how the existing web shows it on mobile
  widths (what the old WebView showed), reusing the app's existing component for
  that element. Do not invent a new look and do not hold it as a question.
- Dentlink color standard (2026-12-10, designer confirmed): Figma DLOS
  variables are the source of truth for colors. When web code tokens or older
  Figma variables (e.g. `Color/...`) differ, follow the Figma DLOS value.
- Separate implemented code, user visual QA, and merge readiness. Passing in
  the current branch does not imply readiness when the base branch has
  conflicts or major dependency drift.

## Feedback And Completion

- Treat one concrete user example as a request to search all equivalent
  occurrences. Fix the underlying pattern, not only the quoted line.
- When a review exposes a missed fundamental convention, requirement boundary,
  or crash guard, treat it as evidence that the same omission may exist outside
  the reviewed lines. Inspect the affected feature's complete change inventory,
  including related products and shared consumers, for the same failure class.
  Include earlier resolved reviews: a resolved thread is not proof that the
  surrounding implementation is safe. Record the risk, inspected locations,
  findings and relevant final-code evidence; reuse adequate unchanged evidence
  rather than expanding into unrelated full-product QA. This is the user's
  2026-11-12 clarification after the notification-center review.
- Treat user-verified and QA-corrected behavior as a protected baseline. Before
  a later cleanup, responsive pass, refactor, or adjacent feature edit changes
  the same area, inspect the prior fix and preserve it unless the new
  requirement explicitly conflicts. If it conflicts, explain the tradeoff and
  get the user's direction instead of silently replacing the verified behavior.
- When told to make code match the project, compare neighboring imports,
  component props, hook syntax, types, state ownership, and naming rather than
  performing a cosmetic rename.
- If the previous UI was closer to the design, determine whether the right
  answer is a rollback or a smaller project-aligned correction.
- After feedback, review in three scopes: today's edits, the affected app or
  feature, then the full branch/shared blast radius.
- Before deployment (and before merge for affected app screens under the rule
  above), review the completed feature as a whole, including UI/UX,
  instead of relying only on field-by-field fixes and type/lint checks. Compare
  related screens and modals for layout, prerequisite guidance, loading/error/
  empty states, selection resets, disabled controls, submit eligibility, and
  success/failure transitions. The same state should behave consistently across
  the feature. Record this review as the next step when work pauses before deployment.
- Run type/lint after a coherent edit set instead of after every small change.
  Run builds when requested or when the risk justifies them.
- Report existing warnings separately from failures and state test gaps rather
  than overstating completion.

## Branch Naming And Draft PR Metadata

- This naming rule applies to **every branch creation and rename**, local or
  remote, across all projects and sessions: ordinary features, QA, release
  follow-up, review fixes, temporary experiments, backups, delivery/sync
  branches, and branches created by worktree or delegated-session tools.
- Use the user's exact branch name when supplied. Otherwise stay within the
  repository's documented naming patterns; never invent another prefix or
  namespace. From 2026-11-04, Dentlink task branches use `feat/<Jira>` by default
  across Web/Admin, Office app, and Lab app. The [team notice](https://innovaidhq.slack.com/archives/C09613TBE5A/p1793765529562549)
  shortens `feature` to `feat`; the [follow-up confirmation](https://innovaidhq.slack.com/archives/C09613TBE5A/p1793765642512149)
  confirms that it concerns branch names across projects, not PR-title prefixes.
  Apply the new prefix to future branches; preserve existing branch names,
  PR heads, and historical records unless a rename is explicitly authorized.
  Historical `feature/` examples are not the current creation default. Other
  projects retain their own naming contracts unless this policy applies there.
  Agent-specific prefixes such as `codex/`, `claude/`, or `agent/` are forbidden.
  An agent/tool default, an old branch with that prefix, isolation needs, or a
  QA/release-based starting commit does not create an exception.
- Use `release/`, `hotfix/`, or another repository-approved exceptional pattern
  only for its explicitly authorized purpose. Being authorized to do QA or
  follow-up work does not authorize inventing `qa/`, `backup/`, or another
  prefix. If an existing task branch must be preserved, use a permitted
  descriptive suffix within `feat/<Jira>` rather than a new namespace.
- User clarification, 2026-11-27: a permitted suffix is not a reason to split
  the active task. Keep the canonical `feat/<Jira>` through release PRs and
  conflict resolution in the existing task checkout. A backup ref is distinct
  from the active feature and does not require another local worktree. Follow
  **Same-Task Worktree And Branch Continuity** in `SESSION_WORKFLOW.md`; a
  release target alone does not justify renaming or duplicating the task.
- Name a branch for its intended delivery scope. When a branch is meant to
  collect multiple QA fixes for one release, use the release QA purpose rather
  than the first Jira card alone; for example, `feat/vX.Y.Z-qa` for fixes
  targeting `release/vX.Y.Z`.
- Before creation or rename, compare the full intended name with the exact
  user instruction and the allowed repository pattern. After any tool or
  automation creates the branch, verify its actual name before editing,
  pushing, or creating a PR. Resolve a mismatch within the existing authority
  instead of proceeding with an agent-prefixed branch. This rule does not
  authorize renaming or deleting unrelated existing branches.
- If a worktree/session tool would force an agent prefix, do not create that
  branch and plan to rename it afterward. Choose a permitted creation method
  or a detached checkout instead; the tool does not override the naming rule.
- Open pull requests targeting a release branch (such as `release/v1.97.0`)
  as **Ready for review** by default. Use Draft for a release target only when
  the user explicitly requests it (2026-12-10).
- A Draft PR requires **all three**: GitHub's actual Draft state, the `DRAFT`
  label, and the exact title prefix `[WIP] `, including exactly one ASCII space
  after `]` before the existing title. For Jira work, preserve the normal
  ticket/title format after it, for example `[WIP] [DL-16821] 작업 제목`.
  Avoid duplicate `[WIP]` markers and preserve other applicable labels.
- After creating or converting an authorized PR to Draft, re-read its actual
  state, labels, and title. Do not report Draft setup complete if one is missing
  or could not be applied. A title marker or label alone does not set Draft
  state, and setting Draft alone does not satisfy this requirement.
- When an authorized transition makes the PR ready for review, remove only
  the stale `DRAFT` label and leading `[WIP] ` prefix, preserving the remaining
  title and labels. This consistency rule does not itself authorize changing
  an existing PR's readiness or editing reference PRs.
- **Dentlink app PR title and squash merge (app developer request,
  2026-11-10):** app PR titles follow the team format. With a Jira ticket use
  `[DL-xxxxx] 제목`; a fix PR into a `release/*` branch without a ticket uses
  `[QA] 제목` (precedent: dentlink-app #317/#320). Do not leave a
  conventional-commit title such as `fix: ...` on a team-review PR. When
  squash-merging, merge with the **PR title**, not the commit message: the repo
  setting `COMMIT_OR_PR_TITLE` defaults a single-commit PR to its commit title,
  so change the squash title on the merge screen.
- **Native change PR into a release (app developer request, 2026-11-10):**
  before merge, check out the PR branch, reinstall with `yarn install` so
  `patches/native` is applied, build Android, and confirm on a real device
  that there is no build error and the issue is fixed. Report the result in
  the team thread and the PR verification section. The app developer merges
  and submits for review.
- User references verified on 2026-10-19: web PR
  [#4713](https://github.com/Innvoaid/dentlink-client/pull/4713) demonstrates the
  `DRAFT` label, and [#4712](https://github.com/Innvoaid/dentlink-client/pull/4712)
  demonstrates the leading `[WIP]` title. Neither example alone establishes
  that all three fields were already present on both PRs.

## CodeRabbit Review Safety And Closeout

User clarification, 2026-11-16, across projects: review response must preserve
working functionality and finish within a reasonable scope. Clearing comments
is not more important than preventing regressions.

- Verify a finding against current code, confirmed requirements, and the API
  contract. Reproduce concrete bugs where practical. Do not adopt speculative
  changes, new UX/policy, broad refactors, or out-of-scope work merely because
  the bot suggests them. Fix a real in-scope defect minimally; otherwise leave
  a concise reasoned reply and resolve the handled thread.
- Follow the changed value through actual callers and downstream consumers.
  When comparing visible rows, verify the final rendered item for each affected
  role. A child can hide a row that passed its parent's filter. Before pushing,
  check the normal behavior and the reported failure. Repeated follow-up
  findings require a focused review of that flow, not another isolated patch.
- When the user questions already-pushed review fixes, compare the requested
  review-response range (for example, changes after leaving Draft), including
  related consumers. Do not restart a whole-feature audit by default. Keep
  unrelated base/release changes and other owners' work outside the task.
- Use proportionate regression tests/static checks; use devices for concrete
  runtime risks under the app verification policy. Passing tests or resolving
  a thread does not prove all device behavior is safe. If a fix's impact cannot
  be established, explain and defer or revise it instead of forcing closure.
- Complete authorized fixes, checks, commits/pushes and PR notes together.
  Resolve handled findings, including reasoned non-application decisions.
  A scope-based resolution is not proof that the reported defect was fixed;
  retain its evidence and separate ownership. Report a genuine remaining
  blocker explicitly; never conceal it just to reach zero unresolved threads.
- Compare the latest human approval and bot review revisions with the PR
  head. A successful CodeRabbit status can say `Review paused` after the
  reviewed commit limit. Check the status description and last reviewed
  commit before claiming coverage. Identify later changes and distinguish
  your own verification from an actual follow-up bot review.
- At closeout, check once for new actionable feedback and report the verified
  scope/status. When the user asks for a follow-up CodeRabbit check after a
  push, check about 15 minutes after the actual push unless they specify another
  interval. If that time has already passed, check immediately. This does not
  start monitoring after ordinary pushes. Do not force new reviews or poll
  until a bot approves every new commit. If no review arrives, move on.
  Poll only when the user asks, only for the specified PRs and cadence,
  and stop at the requested checkpoint.
- Preserve distinctions between FE preparation, resolved comments, reviewer
  approval, merge, deployment and QA. Review authorization does not authorize
  merge/deploy. Save the checkpoint and wait after the requested work is done.

## User-Directed Scope Discipline

- For every pull request, read and follow the repository's PR skill before
  committing or creating the PR. A normal request to commit, push, and open a
  PR stops after PR creation; do not wait for, monitor, or respond to
  CodeRabbit automatically. Run the full CodeRabbit closeout flow only when the
  user explicitly asks to handle the review, such as `리뷰까지 처리해줘`:
  follow **CodeRabbit Review Safety And Closeout** above, including minimal
  justified fixes, preservation of existing behavior, evidence-based resolution,
  and a bounded final check. PR merge remains separate unless explicitly requested.
- In every Dentlink repository, a generic request to commit, upload, or push
  does not authorize using an admin or ruleset bypass to push directly to a
  protected `master`, `develop`, or `release/*` branch. If a direct protected
  branch push is technically appropriate because a separate delivery branch
  would add little value, first verify the protection and current bypass
  capability, explain the direct-push path and its alternatives, obtain the
  user's explicit approval, and only then proceed. Report a server-authorized
  bypass as a bypass even when no `--force` option was used.
- Judge scope by traceable causality to requirements, design, explicit user
  direction, and branch history. A shared file or broad visual diff is not
  automatically over-scoped.
- Before reverting a suspicious change, inspect its introducing commits, Jira
  comments and child cards, Notion/Figma context, user instructions, and the
  as-is behavior being corrected. If intent is still ambiguous, ask before
  undoing completed design work.
- When the user limits delivery to PR creation, downstream merge, deployment,
  and automatic workflow status are outside the task. Do not monitor or report
  them unless the user explicitly asks.
- Global lifecycle code has a higher bar than shared styling. Do not move a
  domain event into `_app`, add storage handoffs, or introduce app-wide effects
  when the owning mutation or workflow already provides the exact lifecycle
  point.
- Treat transient styled-component props such as `$isFull` as correctness work
  when they preserve the requested style while preventing style-only props from
  leaking to the DOM; do not classify them by filename alone.
- Do not add new test files, dedicated analytics mapper files, analysis
  artifacts, helper modules, or documentation merely because they would make
  verification or organization easier. Add them only when the user explicitly
  requests them or after explaining a repository-required need and receiving
  approval.
- For instrumentation work, first follow the feature's existing `AMP_Track`
  placement and property-construction style inside the existing domain files.
  Verify event names and properties against the requested Notion/Jira source,
  but do not introduce a new analytics abstraction by default.
- Preserve the source's event semantics: a CTA `click` event belongs at the
  actual click boundary before validation, navigation, or mutation, while a
  success event belongs only after the confirmed outcome. Do not relabel one as
  the other for implementation convenience.
- When an analytics brief lists dwell time as an analysis goal but specifies no
  manual duration event, verify the app's existing page-view and session
  capture before inventing another event.
- Command-based type, lint, formatting, diff, browser, and network verification
  does not justify leaving permanent test or support files in the branch.
- Never claim an analytics event is live merely because code is committed or a
  PR exists. Confirm that the exact commit is deployed and observe delivery, or
  clearly label live delivery as pending.
