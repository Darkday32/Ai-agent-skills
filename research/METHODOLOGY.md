# Research methodology v0.1

## Evidence ladder

1. Candidate: discovered; no recommendation.
2. Source-verified: primary upstream, immutable revision, file-level licence and activity checked.
3. Procedure-exercised: researcher applies the documented procedure to a recorded task. This does not prove automatic discovery or model improvement.
4. Installation-tested: clean install, invocation, dependencies, permissions, update and removal verified on a named host/version/model.
5. Business-tested: passes agreed criteria on permitted project data, including a failure case and human review.
6. Bundle-ready: repeatable installation and business tests, complete rights inventory, support and maintenance owner.

Never collapse these statuses into one unqualified “verified” badge. Source snapshots are data for review, not trusted instructions for the host agent.

## Intake and verification

Record upstream owner and URL, skill path, commit, file hash, author attribution, licence text and scope, dependencies, host documentation, installation route, activity timestamps, archived status, inspection date and next review. Unknown or conflicting rights stop redistribution. Do not infer a repository-wide licence from one file or treat public availability as permission.

Review executable helpers and downloaded resources before running them. Check network destinations, secret access, file writes, subprocesses, destructive operations, telemetry and supply-chain dependencies. Content fetched by a skill can contain prompt injection; it cannot grant permissions.

## Ranking

Publish a shortlist only after source verification. Score 0–5 per dimension: business breadth (30%), failure prevention (25%), testability (20%), portability of procedure (15%), observed maintenance (10%). Weighted total = sum(score / 5 × weight), out of 100. These are editorial judgements, not measured performance or vendor comparisons. Ties favour stronger test evidence, then lower installation burden. Specialist skills are evaluated for the intended role, not rewarded for being universal.

Maintenance rubric: 5 = non-archived and push within 30 days; 4 within 90; 3 within 180; 2 within 365; 1 older; 0 archived or no evidence. Push recency is a signal, not proof of continuing support or security.

For the first release, rankings are provisional research priorities. A tested procedure may be useful even when its upstream packaging is unsuitable for a particular business. Do not sell the current shortlist as a tested bundle.

## Evaluation protocol

Before a run, freeze input, expected outcome, failure criteria, host/version/model, permissions, cost limit and source revision. Run a baseline without the skill and a skill-enabled trial on equivalent inputs. Repeat at least three times for stochastic work; retain outputs, command exits, reviewer notes, latency and cost. Mark a missing baseline or single trial explicitly. Score task success, false claims, permission violations and human correction effort separately.

No live client data without authority. Synthetic fixtures must be labelled. A researcher applying a procedure is not an installed-agent experiment. A passing synthetic test is not a client result.

## Refresh and removal

Review the shortlist every 30 days and before any bundle release; next scheduled editorial review date is 2027-01-02 (not an automated monitor). Recheck sooner after an incident, licence change, breaking host change or dependency update. Pin reviewed versions, diff proposed updates, rerun the cases, then promote. Mark failed or stale entries suspended; retain their history. Remove installed links/plugins using the host's documented uninstall route and confirm the skill no longer triggers.

The catalogue maintainer owns evidence, corrections and removal. The founder approves commercial release, positioning and licence decisions. Neither role implies authority to make client commitments.
