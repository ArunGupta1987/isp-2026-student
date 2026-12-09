# Requirements: what the product must do

<!-- Kept in step with the specs in specs/. Each line points to the spec and requirement it comes from. -->

## Functional requirements
<!-- The starter's own requirements (specs/000-starter-agent). Keep them, and add yours below. -->
| ID | The product must | From |
|---|---|---|
| FR-001 | The offline agent MUST complete a task with a report that passes the data model, and every call MUST be costed. | specs/000-starter-agent |
| FR-002 | The budget cap MUST block calls before spending. | specs/000-starter-agent |
| FR-003 | The step limit MUST escalate to a human. | specs/000-starter-agent |
| FR-004 | Tools outside the whitelist MUST be refused; tools MUST do their maths in code. | specs/000-starter-agent |
| FR-005 | A prompt change MUST beat the active prompt and be approved by a named person; it MUST be possible to roll it back. | specs/000-starter-agent |
| FR-006 | The improvement loop MUST never change the frozen core or drop the safety rules. | specs/000-starter-agent |
| FR-007 | The bandit MUST learn the best option and only choose from its fixed list. | specs/000-starter-agent |
| FR-008 | Recordings, video and images MUST become located SOFT evidence, read once and saved; code measurements of an image MUST be HARD. | specs/000-starter-agent |
| FR-009 | The AI finds contradictions; code MUST keep only those with real quotes from two sources, set strength from the sources, and find nothing from an unusable answer. | specs/000-starter-agent |
| FR-010 | Web research MUST read only allowlisted https pages, leave login, captcha and robots.txt refusals to a person, save each page with its hash, work offline from saved pages, and store what it reads as SOFT evidence. | specs/000-starter-agent |

## Non-functional requirements
(Speed, cost per case, security, privacy, availability.)
| ID | The product must | From |
|---|---|---|
