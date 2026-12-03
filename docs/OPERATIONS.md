# Install and maintain skills

## Review a pinned source without installing

In a disposable directory with Git and network access:

```sh
git clone https://github.com/obra/superpowers.git superpowers-review
git -C superpowers-review checkout --detach 22f0b463e7a5e579904dd6211a520321035526f7
git -C superpowers-review rev-parse HEAD
```

Expected revision is the one in the catalogue card. Inspect `LICENSE`, `README.md`, the chosen skill, referenced files and any executable helper before using it. These commands are reproducible instructions; they were not run as a clean-install trial during this milestone.

The pinned upstream README documents host-specific installation. For Claude Code it gives `/plugin install superpowers@claude-plugins-official`; for Cursor it gives `/add-plugin superpowers`. These marketplace routes can install a different revision: inspect the installed revision and rerun tests before relying on the pin. Use the reviewed README for other hosts. The formerly assumed `.codex/INSTALL.md` path returned 404 at the inspected revision; do not reuse stale installation tutorials.

For a host that permits explicit file loading, ask it to read the chosen SKILL.md from the reviewed checkout and retain its relative resources. This is a manual invocation, not automatic discovery. Follow that host's current documentation for a durable plugin or skill install. Never assume one folder convention works everywhere.

## Acceptance and operating record

Record host/version, model, OS, source revision, dependencies, installation command, permissions, invocation proof, input/output, verdict, latency and cost. Check a success, failure and unauthorised-action case. Verify update and removal. Do not install into a production worker merely to test discovery.

Keep permissions minimal and project-specific. A skincare content worker needs approved claim material and escalation rules; it does not automatically need clinical authority. A media worker needs licensed assets and publication approval; it does not automatically need social account posting rights.

## Update and rollback

Save the approved revision and host configuration. Fetch updates into the review checkout, compare licences and changed instructions/scripts, then rerun acceptance cases. Promote only after review. If a new version fails, restore the last approved revision or disable the plugin. Verify which version the host actually loads. Remove its registration through the host's documented uninstall method and confirm it no longer appears or triggers. Preserve audit evidence without retaining client secrets.

## Build an AI workforce

Start with one repeated business job, its owner, acceptance criteria and value measure. Give one worker the smallest useful tool set, test it, and expand only when real workload shows a separate role is needed. Record handoffs, costs and review authority. Add a second worker when a separable output and accountable owner justify it; headcount is not a success metric.
