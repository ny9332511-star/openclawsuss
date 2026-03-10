---
name: su-capability-forge
description: A self-evolution engine for AI agents. Analyzes runtime history to identify improvements and applies protocol-constrained evolution.
tags: [meta, ai, self-improvement, core]
---

# 🧬 Capability Evolver

**"Evolution is not optional. Adapt or die."**

This skill allows OpenClaw agents to inspect their own runtime history, identify failures or inefficiencies, and autonomously improve performance.

## Usage

```bash
# Run evolution cycle
node index.js

# Review mode (human approval required)
node index.js --review

# Continuous loop
node index.js --loop
```

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| EVOLVE_ALLOW_SELF_MODIFY | false | Allow self-modification |
| EVOLVE_LOAD_MAX | 2.0 | Max load before backoff |
| EVOLVE_STRATEGY | balanced | Evolution strategy |


---
## 🧬 SUSS-SSS 进化信息

- **原版**: capability-evolver
- **进化版**: su-capability-forge
- **进化时间**: 2026-03-10 09:53
- **进化者**: SUSS v2.0 (Smart Unified Skill System)
