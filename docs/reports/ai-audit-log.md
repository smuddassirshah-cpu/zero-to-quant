# AI strand concept audit log (rule: `docs/briefs/concept-audit.md`, `docs/briefs/ai-audit-ao.md`)

| Course | Levels | Round | Wrong | Imprecise | Misleading | Audit only | Review only | Both | Closed | Serious | Minor | Fix-pass read |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ml-int | L1 to L3 | 1 | 2 | 11 | 3 | 16 | 22 (all fixed before the audit) | 0 | no (2 new wrong in 3 levels; fix pass 16 fixed, 0 disputed; round 2 due) | 3 | 13 | 49 rows, 0 wrong, 1 imprecise (fixed) |
| nn-train | L1 to L4 | 1 | 0 | 9 | 1 | 8 | 17 (all fixed before the audit) | 2 | yes (0 new wrong; fix pass 10 fixed, 0 disputed; read findings fixed; 89 feedback lines added, sampled read pending) | 3 | 7 | 46 rows, 0 wrong, 3 imprecise (fixed) |
| post-train | L1 to L4 | 1 | 3 | 10 | 3 | 15 | 27 (all fixed before the audit) | 1 | no (3 new wrong in 4 levels; fix pass 16 fixed, 0 disputed; round 2 due) | 3 | 13 | 46 rows, 0 wrong, 2 imprecise (fixed) |
| ml-int | L1 to L3 | 2 | 3 | 8 | 0 | 11 | 39 (all fixed before the audit) | 0 | no (3 new wrong; fix pass 11 fixed, 0 disputed; read 4 findings fixed, l11 key set now {lin}; round 3 due) | 2 | 9 | 17 rows, 0 wrong, 3 imprecise, 1 misleading (fixed) |
| post-train | L1 to L4 | 2 | 3 | 7 | 0 | 10 | 45 (all fixed before the audit) | 0 | yes (1 content wrong in 4 levels; 2 miscounted test totals counted minor, DECISIONS session AO; fix pass 10 fixed, 0 disputed) | 0 | 10 | 28 rows, all correct |
| llm-apps | L1 to L3 | 1 | 1 | 12 | 0 | 12 | 21 (all fixed before the audit) | 1 | yes (1 new wrong in 3 levels; fix pass 13 fixed, 0 disputed; read findings fixed; voice gate restored, 7 long sentences split) | 2 | 11 | 27 rows, 0 wrong, 4 imprecise (fixed) |
| interp | L1 to L4 | 1 | 1 | 6 | 2 | 9 | 47 (all fixed before the audit) | 0 | yes (1 new wrong in 4 levels; fix pass 8 fixed, 1 disputed: unverified (paper credit, KNOWN_ISSUES); read findings fixed; 24 rows paper not reachable) | 1 | 8 | 41 rows, 0 wrong, 4 imprecise (fixed) |
| ml-int | L1 to L3 | 3 | 1 | 2 | 0 | 3 | 54 (all fixed before the audit) | 0 | rule met; fix pass 3 fixed, 0 disputed (1c6d6af, merged); fix-pass read pending (Fable limit) | 1 | 2 |  |
| backprop | L1 to L4 | 1 | 2 | 4 | 1 | 6 | 19 (all fixed before the audit) | 1 | no (2 new wrong in 4 levels; fix pass 7 fixed, 0 disputed; read finding fixed; round 2 due) | 2 | 5 | 20 rows, 0 wrong, 2 imprecise (fixed) |
| cnn | L1 to L3 | 1 | 3 | 5 | 1 | 9 | 23 (all fixed before the audit) | 0 | no (3 new wrong, all minor; fix pass then round 2) | 0 | 9 |  |
| ai-safety | L1 to L3 | 1 | 1 | 9 | 0 | 7 | 18 (all fixed before the audit) | 3 | pending fix pass and fix-pass read (1 new wrong in 3 levels: rule met; 11 rows paper or policy not reachable) | 0 | 10 |  |

Paused (session AO, 1 Dec): the Fable limit was reached and resets 7 Dec 08:00 UTC. Not substituted with another model (the auditor brief binds Fable). Open: backprop round 2 (worktree `ao-audit-backprop-r2`, nothing saved); makemore round 1 (`ao-audit-makemore`, nothing saved); info round 1 (`ao-audit-info`, partial ledger and concepts script uncommitted); ml-int round 3 fix-pass read (`ao-audit-ml-int-r3`, fix pass committed, read not started or not saved); fix-pass reads due for cnn and ai-safety once their Opus fix passes land. Not started: ai-basics, ai-use, ai-papers, gpt, representations, rl, sequence.
