# 📚 Method Catalog — Goal Framing & Detail Deduction

On-demand reference for `supernature-scope` Round 2. After Round 1's idea interview, propose `1` lightweight default directly for simple, crisp scopes, or pick `2–3` domain-matched methods with concise trade-offs for larger/ambiguous initiatives, and confirm with the user before elaborating scope.

## 🎯 Outcome-Definition Methods (Problem & Boundary Framing)

| Method | Best For | Core Output | Trade-Off |
| :--- | :--- | :--- | :--- |
| **Problem-Outcome Brief** | Small tools, CLIs, libraries, refactors. | Problem, desired outcome, explicit non-goals, constraints, success signals. | Minimal ceremony; light on multi-stakeholder dynamics. |
| **Jobs-to-be-Done (JTBD)** | User-facing products and workflows driven by context and motivation. | Job statements (`When <situation>, I want <motivation>, so I can <outcome>`), non-goals. | Clarifies user intent; less direct for pure technical/API contracts. |
| **Shape Up Pitch (Appetite & Boundaries)** | Fixed-appetite initiatives prone to scope creep. | Problem, appetite/time budget, rough solution shape, rabbit holes, no-gos. | Strong scope discipline; requires an explicit appetite constraint. |
| **Impact Mapping** | Metric- or stakeholder-driven initiatives. | `Goal -> Actors -> Impacts -> Deliverables` tree. | Ties scope to measurable behavior change; overkill for solo utilities. |
| **Working Backwards (PR/FAQ)** | Greenfield or ambitious products needing external clarity. | Short mock announcement + hard customer/internal FAQ surfacing assumptions. | Exposes weak value propositions early; heavier prose upfront. |
| **Intent / RFC Summary** | Internal platforms, protocols, or cross-team infrastructure. | Motivation, invariants, compatibility constraints, non-goals, alternatives considered. | High technical precision; less suited to exploratory UX discovery. |
| **Double Diamond (Optional Meta-Method)** | High-ambiguity initiatives needing explicit diverge -> converge checkpoints. | Problem diamond (*Discover -> Define*) + Scope diamond (*Develop -> Deliver*), wrapping any concrete method above/below. | Prevents premature convergence; adds ceremony if the goal is already crisp. |

## 🧩 Detail-Deduction & Slicing Methods (Concrete Scope Elaboration)

| Method | Best For | Core Output | Trade-Off |
| :--- | :--- | :--- | :--- |
| **User Story Mapping** | Multi-step interactive user journeys. | Backbone activities -> walking skeleton -> ordered vertical release slices. | Clear end-to-end narrative; unnecessary for single-command tools. |
| **Example Mapping / Spec by Example** | Rule-heavy or edge-case-dense domains. | Explicit rules -> concrete `Given / When / Then` examples -> open questions. | Eliminates ambiguity and edge-case drift; verbose if rules are trivial. |
| **SPIDR Vertical Slicing** | Breaking any broad capability into thin end-to-end increments. | Slices split by **S**pike, **P**aths, **I**nterface, **D**ata, or **R**ules with cut-lines. | Universal and fast; assumes core behaviors are already understood. |
| **Contract-First / I/O Boundary Deduction** | CLIs, APIs, libraries, data pipelines. | Inputs, outputs, invariants, error/exit modes, and concrete I/O examples. | Crisp testable contracts; does not capture multi-step UI flows. |
| **Lightweight Event Storming** | State-heavy, workflow, or event-driven systems. | Domain events -> triggering commands -> policies -> bounded contexts. | Uncovers hidden state transitions; overkill for stateless tools. |
| **Assumption Mapping / Decision Tree** | High-uncertainty goals with risky unknowns. | Ranked assumptions (risk × uncertainty) -> minimal validation slices / decision branches. | De-risks the riskiest bets first; requires revisiting once unknowns resolve. |
