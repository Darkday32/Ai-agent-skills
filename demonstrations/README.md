# Demonstration programme

These are proposed tests using the named projects, not claims of access to their systems or completed client work. Use approved data where available; otherwise create clearly labelled synthetic fixtures. Business validation remains pending.

| Project | Job and skills | Input and observable output | Acceptance and negative case | Human review |
|---|---|---|---|---|
| Zara SkinAI | Prepare a sourced skincare FAQ; source judgement, verification, handoff | Approved brand/product claims and FAQ brief → cited draft with unresolved claims flagged | Every factual product claim traceable; an unsupported treatment claim is withheld and escalated; no diagnosis or client data leakage | Project owner approves claims and release |
| FaidaFlow | Assess an agent skill for a small-business worker; research, verification, failure investigation | Upstream revision, licence, host requirements → evidence card, test transcript and install decision | Detect missing per-file licence and broken install link; do not claim a remote push on a local-only result | Founder approves repo owner, licence and publication |
| AI UGC Media Factory | Prepare a video production handoff; rights checking, verification, failure investigation | Approved brief, licensed asset manifest and target export spec → asset checklist and checked export report | Missing asset rights blocks use; wrong aspect ratio fails acceptance; no posting without approval | Producer approves assets and final export |

For each: freeze a brief and acceptance rubric; run a baseline and skill-enabled trial; record model/host, corrections, latency, cost and false completion claims. Repeat stochastic work at least three times. Publish only reproducible results with permission. The actual FaidaFlow research-workflow exercises are in `research/tests/`; they do not fulfil these end-to-end project briefs.
