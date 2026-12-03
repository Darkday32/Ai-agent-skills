# Systematic debugging — narrow manual exercise

Date: 2026-12-03. Project context: actual FaidaFlow catalogue research. Researcher applied the source-inspection and single-hypothesis procedure manually in this task; no plugin install or skill-enabled/baseline model comparison occurred.

## Failure, hypothesis and correction

A request to the Anthropic skills repository's licence endpoint returned HTTP 404. The initial retrieval assumed a repository-root licence and top-level skill folders. That assumption did not fit the current repository layout. Directory inspection showed `skills/skill-creator/LICENSE.txt` and `skills/pdf/LICENSE.txt`; retrieving these yielded Apache 2.0 text. A successful file fetch disproved “404 means no licence”. Root metadata had `license: null`, which is not a per-file rights determination.

Separately, `.codex/INSTALL.md` in the pinned Superpowers revision returned 404. The pinned README contained current host-specific instructions. The correction was to cite the inspected README and explicitly disclose that installation was not tested, rather than repeat a stale tutorial.

## Reproduction and observed result

Run `python3 scripts/check_source_paths.py` from the repository root. `source-path-results.json` stores the observed four cases: absent root licence 404, per-skill licence 200, stale install document 404, current README 200. The test passes only if each matches its expected status. It is a read-only network check of pinned public paths, not an installation test.

## Verdict and limits

The narrow method exercise located a faulty source-path assumption and verified the corrected source. It does not establish that the full debugging package works automatically, that copying a single skill is sufficient, or that this approach outperforms an unassisted model. No Zara SkinAI or UGC business process was changed. Those tests remain in the demonstration backlog.
