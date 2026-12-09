# Feature Specification: The starter agent (worked example)

**Feature Branch**: `000-starter-agent`

**Created**: Starter template

**Status**: Implemented

**Input**: User description: "Every team needs a safe, working base: one door to the LLM with costs and a budget cap, an agent loop that stops and hands over to a person, checked outputs, a tool whitelist, and governed learning."

This is a worked example of a Spec Kit spec. Your own features come after it (`/speckit-specify` will number the next one `001`). The `plan.md` and `tasks.md` for a feature are written by `/speckit-plan` and `/speckit-tasks`.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - The agent stops and asks a person when it is stuck or over budget (Priority: P1)

As a team, we want the agent to stop and ask a person when it is stuck or over budget, so that it never guesses.

**Why this priority**: An agent that guesses or overspends is unsafe to run, so this comes before anything it can do.

**Independent Test**: Run the offline agent, set a tiny budget, and force a step limit (`tests/test_agent.py`).

**Acceptance Scenarios**:

1. **Given** the offline agent and a task, **When** it completes, **Then** its report passes the data model and every call is costed (FR-001).
2. **Given** a budget cap, **When** a call would exceed it, **Then** the call is blocked before any money is spent (FR-002).
3. **Given** a step limit, **When** the agent reaches it, **Then** the case escalates to a human (FR-003).
4. **Given** a tool that is not on the whitelist, **When** the agent asks for it, **Then** it is refused; and tools do their maths in code (FR-004).

---

### User Story 2 - Prompt changes are proven better and approved by name (Priority: P2)

As a reviewer, we want prompt changes to be proven better and approved by name, so that the agent only improves in ways we can defend.

**Why this priority**: Learning is useful only once the base is safe.

**Independent Test**: Propose a candidate prompt and walk it through evaluation, approval and rollback (`tests/test_improve.py`, `tests/test_bandit.py`).

**Acceptance Scenarios**:

1. **Given** a candidate prompt, **When** it is not better than the active one, **Then** it is not offered for approval; when it is better, a named person must approve it, and it can be rolled back (FR-005).
2. **Given** the improvement loop, **When** it tries to change the frozen core or drop the safety rules, **Then** it is stopped (FR-006).
3. **Given** a fixed list of options, **When** the bandit learns, **Then** it finds the best option for each context and only ever chooses from the list (FR-007).

---

### User Story 3 - Evidence from media, contradictions and the web is graded in code (Priority: P3)

As a team, we want everything the agent reads or hears to be graded as HARD or SOFT evidence by code and checked before anyone sees it.

**Why this priority**: These features extend the base and depend on it.

**Independent Test**: Run the multimodal, contradiction and web research tests (`tests/test_multimodal.py`, `tests/test_contradictions.py`, `tests/test_web_research.py`).

**Acceptance Scenarios**:

1. **Given** recordings, video and images, **When** they are read, **Then** they become located SOFT evidence, read once and saved; code measurements of an image are HARD (FR-008).
2. **Given** the AI's proposed contradictions, **When** code checks them, **Then** only those with real quotes from two sources are kept, strength comes from the sources, and an unusable answer finds nothing (FR-009).
3. **Given** a web research request, **When** it runs, **Then** it reads only allowlisted https pages, leaves login, captcha and robots.txt refusals to a person, saves each page with its hash, works offline from saved pages, and stores what it reads as SOFT evidence (FR-010).

---

### Edge Cases

- A budget cap that is already used up blocks every further call before any spending.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The offline agent MUST complete a task with a report that passes the data model, and every call MUST be costed. *(Proven by `tests/test_agent.py::test_mock_agent_completes_with_valid_report`)*
- **FR-002**: The budget cap MUST block calls before spending. *(Proven by `tests/test_agent.py::test_budget_cap_blocks_calls_before_spending`)*
- **FR-003**: The step limit MUST escalate to a human. *(Proven by `tests/test_agent.py::test_step_limit_escalates_to_human`)*
- **FR-004**: Tools outside the whitelist MUST be refused; tools MUST do their maths in code. *(Proven by `tests/test_agent.py::test_unknown_tool_is_refused`, `tests/test_agent.py::test_tools_compute_facts_in_code`)*
- **FR-005**: A prompt change MUST beat the active prompt and be approved by a named person; it MUST be possible to roll it back. *(Proven by `tests/test_improve.py::test_candidate_that_is_not_better_is_not_offered_for_approval`, `tests/test_improve.py::test_better_candidate_needs_named_human_then_becomes_active_and_can_roll_back`)*
- **FR-006**: The improvement loop MUST never change the frozen core or drop the safety rules. *(Proven by `tests/test_improve.py::test_frozen_core_cannot_be_written`, `tests/test_improve.py::test_candidate_that_drops_safety_rules_is_rejected`)*
- **FR-007**: The bandit MUST learn the best option and only choose from its fixed list. *(Proven by `tests/test_bandit.py::test_learns_the_best_option_for_each_context`, `tests/test_bandit.py::test_only_chooses_from_the_fixed_list`)*
- **FR-008**: Recordings, video and images MUST become located SOFT evidence, read once and saved; code measurements of an image MUST be HARD. *(Proven by `tests/test_multimodal.py::test_saved_readings_are_reused_located_and_soft`, `tests/test_multimodal.py::test_code_measurements_of_an_image_are_hard`, `tests/test_multimodal.py::test_a_new_image_is_read_by_the_model_once_and_saved`)*
- **FR-009**: The AI finds contradictions; code MUST keep only those with real quotes from two sources, set strength from the sources, and find nothing from an unusable answer. *(Proven by `tests/test_contradictions.py::test_real_quotes_are_verified_and_strength_comes_from_the_sources`, `tests/test_contradictions.py::test_invented_misplaced_or_single_source_contradictions_are_rejected`, `tests/test_contradictions.py::test_the_ai_finds_contradictions_across_numbers_and_media_and_code_rejects_invented_quotes`, `tests/test_contradictions.py::test_an_unusable_answer_finds_nothing`, `tests/test_api.py::test_contradictions_are_checked_by_code_before_anyone_sees_them`)*
- **FR-010**: Web research MUST read only allowlisted https pages, leave login, captcha and robots.txt refusals to a person, save each page with its hash, work offline from saved pages, and store what it reads as SOFT evidence. *(Proven by `tests/test_web_research.py::test_saved_pages_become_soft_located_evidence_offline`, `tests/test_web_research.py::test_only_https_sites_on_the_allowlist_are_read`, `tests/test_web_research.py::test_live_pages_behind_a_login_or_captcha_are_left_to_a_person`, `tests/test_web_research.py::test_a_live_page_is_read_once_and_saved_with_its_hash`, `tests/test_web_research.py::test_offline_mode_never_touches_the_network`)*

### Key Entities

- **Report**: the agent's checked output, validated by a Pydantic model before use.
- **Evidence**: a piece of information graded HARD or SOFT by its source.
- **Prompt version**: a candidate or active prompt, with its evaluation score and named approver.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All ten requirements are proven by passing tests, and the whole starter runs offline with the scripted model.
- **SC-002**: No call is made after the budget cap is reached.

## Assumptions

- Out of scope for this feature: your product's own workflow, data and rules. Write them as the next specs (001, 002, ...).
- All data is synthetic.
