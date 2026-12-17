# Changelog

## Unreleased

### Breaking

- Distribution name is `adlc`. It was `ai-code-change-agent`. `pyproject.toml` `[project].name` is `adlc`.
- CLI command is `adlc`. It was `ai-code-change`. The console script is `adlc = "adlc.cli.main:main"`. Use `uv run adlc` (for example `uv run adlc worker`). The `ai-code-change` command is gone.
- Local image tags and OCI labels use the `adlc` prefix. Tags were `ai-code-change-agent/execution-python`, `ai-code-change-agent/execution-node`, `ai-code-change-agent/execution-java`, and `ai-code-change-agent/browser`. Label keys were `ai-code-change-agent.test-result-protocol`, `ai-code-change-agent.toolchain`, and `ai-code-change-agent.playwright-version`. Rebuild with `make image-build`, `make image-build-node`, `make image-build-java`, and `make image-build-browser` before starting the worker. Images built before this change do not carry the new labels.
- User-Agent strings are `adlc`, `adlc/<version>`, and `adlc-reference-fetcher`.
- Local image tags are `1.0.0`: `adlc/execution-python`, `adlc/execution-node`, `adlc/execution-java`, and `adlc/browser`. There is no 0.x image to keep. The worker still requires the result-protocol label `v4` on the Python image.
