# Review SOLID evidence case by case

Use a SOLID report to choose where to read, and judge each concern in the role
the code actually plays. Apply the same review to code selected by the user
even if the report has no corresponding row. When the request concerns a diff,
inspect the changed code and the callers or contracts needed to understand it.

## Establish the evidence

- Check the selected executable's `--help` or the supplied report's version and
  scope. Codemetr.CSharp.Tool 0.5.0 adds SOLID options. For older versions, preserve the
  pin and proceed with a source review when dedicated SOLID measurement is
  unavailable. Ordinary metrics can help choose where to look.
- Where the selected version supports it, use `analyze --solid` or
  `analyze --solid-principle S` for focused review. Read `solid` with
  `solidCoverage` before drawing conclusions. Use existing, applicable
  `--project-context` captures when confirming cross-project binding or
  target-specific behavior. Record missing inputs, unresolved symbols,
  unmeasured parts and the relevant build configuration.
- Inspect the reported declaration and expression, the relevant callers and
  implementations, and the contract or tests. Explain what fails or becomes
  harder to change. Check whether an established design pattern or deliberate
  constraint accounts for the observation.

## What to check

| Principle | Question to answer in the code |
| --- | --- |
| S | Which independent changes would affect the type? Check whether isolated methods still serve one responsibility, as with an enumerator whose empty `Dispose` shares a cursor contract with `MoveNext` and `Reset`. Shared fields can also connect methods with different reasons to change. |
| O | For which actual extension should existing code stay stable? Trace the extension point and the switches it affects. Repeated dispatch over a deliberate closed set can be appropriate. |
| L | What does the caller rely on through the base type or interface? Check expected results, exceptions and state changes against the contract and tests. A throw can be permitted in the reviewed role, and a behavioral violation can return normally. |
| I | Which operations does each client need, and which does each implementation have to supply on the active target framework? Check default methods and whether split usage follows a visitor or phases of one lifecycle. |
| D | What direction does the declared architecture require, and what bound reference crosses it? Check project references when the claim concerns assemblies or packages. A Codemetr D rule checks an explicitly configured namespace boundary. |

## Independent architecture review and handover

For a SOLID design review, delegate a read-only review of the frozen source to a
separate architecture subagent that did not author the changes. Give it this
guide and any applicable repository architecture instructions or skill. One
handover can cover all concerns in the same snapshot.

1. **Freeze the review inputs.** In Git, record the base commit for a comparison,
   the candidate tree ID, and the SHA-256 of the exact patch when reviewing a
   diff. Include in-scope uncommitted and new source in the frozen snapshot.
   For source supplied outside Git, preserve the input files or snippets with
   content digests. Give the reviewer read-only access to the frozen inputs.
2. **Hand off the evidence.** Supply the snapshot identity and location,
   scope, relevant architecture rules, contracts, callers and tests, and the
   available Codemetr report with its command, tool version and limitations.
   Identify each concern by principle and source location and flag missing
   evidence. Ask the subagent to reach its own judgment from the sources,
   including evidence for and against each concern.
3. **Require a return handover.** Require the reviewer to echo the snapshot
   identity and record a verdict per concern, with source locations, evidence
   and limitations. Classify each concern as confirmed, justified in context,
   or unresolved. For unresolved concerns, include the missing evidence and
   the next concrete check. For a proposed fix, state whether the reviewed
   candidate resolves the concern while preserving the relevant behavior.
   Preserve the handover with the review results.
4. **Verify before closing.** Check that the returned identity matches the active
   candidate and reconcile disagreements against the sources. A change to the
   base, candidate snapshot or patch invalidates the previous sign-off. Freeze
   the new contents and request a fresh review before accepting the result.
   If delegation is unavailable or the return handover is missing or
   mismatched, report the source assessment as provisional and state why
   independent review is pending. The numerical guard keeps its own result.

## Report the judgment

For each reviewed concern, cite the source location and the evidence that supports
a change, explains a justified pattern or leaves the judgment open. Give the
analyzer row and the source judgment separately. A `review` row identifies a
candidate. An `observed` row or a missing row can coexist with a design issue.
Report unavailable evidence explicitly and identify what would resolve it.
Summarize confirmed concerns without giving the code a single SOLID score.
Include the reviewed snapshot identity and the independent review status.

Keep design observations advisory. When the repository already enforces a
configured D boundary, preserve the policy and report its pass, violation or
inconclusive result for the measured scope. Recommend code changes only when
the source evidence supports them and edit within the user's requested scope.

[Codemetr SOLID measurement guide](https://github.com/codemetr/Codemetr.CSharp/blob/main/docs/solid-observations.md) ·
[Serilog and Polly calibration](https://github.com/codemetr/Codemetr.CSharp/blob/main/docs/github-solid-calibration.md)
