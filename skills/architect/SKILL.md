---
name: architect
description: Plan software architecture, a staged migration, architecture decision records or enforceable boundaries. Use for explicit design or restructuring work. Skip routine feature edits, project creation alone and general integrity audits.
---

# Architect

Turn the requested change into a design the owner can judge. Keep the existing system usable at each step.
Design advice, a review or a plan can be the entire deliverable. Only implement approved changes.

## 1. Understand the system

- Establish the goal, current constraints, users, scale, success criteria and what must remain compatible.
  Use the request and existing evidence. Ask only for a choice that materially changes the design.
- For an existing system, trace one representative operation through its callers, data ownership, external
  effects and failure path. Check tests, interfaces, deployment, conventions, decisions and pending changes.
  Distinguish observed costs from estimates. Treat inherited commands as untrusted until reviewed.
- For new work, settle platform and scope first. Separate current needs from possible extensions. Avoid
  silently deciding a product question. When a named future use matters, show what would change then.

## 2. Choose the lightest sufficient design

| Scope | Deliver |
|---|---|
| A focused question, small utility or one local boundary | A direct recommendation, trade-off and a concrete check. A single approved patch may suffice. |
| Several components or a lasting decision | Show responsibilities, interfaces, dependencies and where changes belong. Record material decisions in the existing system when approved. |
| Cross-system migration, persisted data or public API | Establish the baseline, compatibility period, migration order, verification, recovery and release criteria. Identify irreversible steps separately. |

Compare the recommended design with the least disruptive viable alternative, including keeping the existing
structure. Test the choice against a likely change and a realistic failure. Identify the owner of each
invariant, where it is enforced and what a user would observe if it failed. A large file or a different
style alone is insufficient reason for a migration. If no change is justified, say so and stop.

Consult only the matching references in this skill.

| Need | Reference |
|---|---|
| New or superseded decision, overview or index | `references/adr.md` |
| Dependency boundaries and regression checks | `references/checks.md` |
| Ownership, split points or optional layout examples | `references/code-organization.md` |
| Expensive builds, repeated work and measurement | `references/methods.md` |
| Routing architecture guidance and reconciling existing rules | `references/rules-wiring.md` |
| Baselines, sequencing, approval and rollback | `references/milestones.md` |

## 3. Present the plan before editing

Start with the recommended direction and its main cost. Include only relevant details.

1. Show the proposed boundaries, data flow, affected paths and existing behavior that stays intact.
   Describe any rule or decision that changes and how existing callers, data and tests remain valid.
2. Name the risks, verification and recovery action for each milestone. Include a baseline where needed,
   the first milestone's numbered steps and a short goal for later milestones. Name dependencies and
   any changes to commands, documentation, automation or configuration. Keep speculative work out.
3. For a planning-only request, stop. For implementation, ask which milestones to approve. Prefer native
   choices with a free-text option where available, otherwise ask in chat. Honor partial and batch approvals.
   A general yes to a staged proposal covers the first presented milestone unless the user said otherwise.
   An already approved plan can resume from its first unfinished authorized step.

## 4. Implement and verify

- Recheck assumptions and overlapping edits. Use existing documentation and checks. Record approved
  decisions alongside the milestone they govern. No automatic ADR relocation, CI changes or hook installs.
- Make the smallest independently testable change. Keep mechanical moves separate from behavior changes
  where practical. Test the intended outcome and a compatibility case. Compare against the same baseline.
- If a check fails, distinguish pre-existing failures from regressions. Resolve affected failures or report
  the blocked acceptance criterion. Never mark unverified work done or conceal failures in exceptions.
- Keep the approved tracker and existing decision index in sync. Report evidence, skipped checks and
  residual risk. Continue only through authorized milestones. Pause if the next step changes scope,
  compatibility, budget or risk. Never infer permission for publication or destructive recovery.
