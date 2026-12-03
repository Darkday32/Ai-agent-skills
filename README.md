# Skills Every AI Needs

A FaidaFlow research catalogue and practical guide to turning an AI assistant into a useful AI worker.

**Status: first research milestone, 3 December 2026.** This is an early evidence catalogue. No production deployment or cross-platform certification has been completed.

A chatbot responds to a prompt. An effective worker can interpret a brief, choose permitted tools, carry context, produce an inspectable result, verify it and hand over responsibly. Model capability helps; the operating environment, permissions and evaluation matter just as much.

## Start here

- [Ranked catalogue](catalogue/README.md): two source-verified skills with narrow manual research-workflow exercises; one research candidate. These are not certified installations.
- [Essential and specialist categories](categories/README.md)
- [How we research and rank](research/METHODOLOGY.md)
- [Install, evaluate, update and remove](docs/OPERATIONS.md)
- [Downloadable checklist](downloads/ai-worker-checklist.md)
- [Demonstration briefs](demonstrations/README.md): Zara SkinAI, FaidaFlow and AI UGC Media Factory. Briefs are not completed customer case studies.
- [Product progression](docs/PRODUCT.md), [editorial backlog](EDITORIAL_BACKLOG.md) and [changelog](CHANGELOG.md)
- [Contribution guidelines](CONTRIBUTING.md), [security policy](SECURITY.md), [rights and attribution](RIGHTS.md)

## Scope and evidence

A **capability** is something an agent must do. A **skill** is reusable guidance and optional resources. A **tool** performs an operation. A **platform** discovers skills, enforces permissions and supplies tools. A skill cannot create access that its host lacks.

Essential capabilities are verification, source judgement, task planning, safe tool use, context and handoff. Specialist capabilities depend on the job: skincare claim review, video editing, financial operations or software debugging. Every worker needs a way to investigate failures; every worker does not need the same programming skill package.

Read the status on each card. Source verification checks authorship, revision and licence. A manual exercise checks only the stated procedure on one task. Installed behavioral validation and live business validation are separate gates. No star count is treated as proof of quality.

## Reproduce the catalogue checks

Python 3.10+ and Git are sufficient for local checks; no API key or paid model is required.

```sh
python3 scripts/validate_catalogue.py
python3 scripts/check_source_paths.py
```

The second command reads public GitHub endpoints and needs network access. It does not install third-party code or contact client systems. See `research/tests/` for commands, outcomes and limitations.

## Repository and licences

Hosted at [Darkday32/Ai-agent-skills](https://github.com/Darkday32/Ai-agent-skills), the founder-selected public repository. Original editorial material is CC BY 4.0; original utility scripts are MIT. See [rights and attribution](RIGHTS.md) for scope, full licence texts and third-party exceptions.
