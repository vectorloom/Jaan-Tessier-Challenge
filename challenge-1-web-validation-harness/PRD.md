# PRD: Web Validation Agent Harness

## Overview

Build an **agent harness** that orchestrates the automated validation of a public website (`https://tessier.ai`). The challenge is not "review a website" — it is "design a system of agents that reviews a website, and show us the system."

We want to see how you decompose the problem into agent responsibilities, how you manage context across those agents, and how you wire it all together into something repeatable.

## Task

Design and implement a harness that:

### 1. Defines agent roles and boundaries

Break the validation work into distinct agent responsibilities. For example, you might have separate agents (or subagents) for link checking, SEO analysis, responsive layout testing, and accessibility review — or you might slice it differently. The decomposition is yours to decide, but we want to see explicit agent definitions with scoped instructions, not a single monolithic prompt.

### 2. Controls context per agent

Each agent should receive only the context it needs. Demonstrate how you:

- Seed each agent with the right starting instructions (via `CLAUDE.md`, `agents.md`, system prompts, or equivalent)
- Prevent context bloat — an agent checking broken links doesn't need the full SEO analysis in its window
- Refresh or rotate context when an agent's task is long-running or produces large intermediate output

### 3. Orchestrates agent coordination

Show how agents communicate and hand off work:

- Which agent spawns which subagents, and why
- How findings from one agent feed into another (e.g., a crawler agent discovers pages, then hands URLs to a validation agent)
- How the harness collects and merges results into a final report

### 4. Uses tooling configuration as a first-class concern

If using Claude Code: we expect to see `CLAUDE.md` files scoped per agent/directory, MCP server configurations where they add value (e.g., Playwright MCP for browser testing, Brave Search for cross-referencing), and hooks or skills if they improve the workflow.

If using another framework: show the equivalent configuration surface — tool definitions, agent cards, workflow graphs, etc.

## Expected Output

Produce a submission that includes:

- **The harness itself** — all configuration files, agent definitions, orchestration scripts, and instructions needed to run it
- **A design doc** (`report/DESIGN.md`) explaining: agent topology, context management strategy, why you chose this decomposition, and what tradeoffs you made
- **A sample run** — the findings report produced by actually running the harness against `https://tessier.ai`, placed in `report/`
- **Artifacts** — any intermediate outputs, logs, or evidence from the run, placed in `artifacts/`

## What we're evaluating

| Dimension | What we look for |
|---|---|
| Agent decomposition | Are responsibilities cleanly scoped? Do agents have focused, non-overlapping concerns? |
| Context discipline | Does each agent get only what it needs? Is there a strategy for context refresh? |
| Orchestration logic | Is the coordination explicit and traceable, not implicit in a giant prompt? |
| Configuration quality | Are CLAUDE.md / agent definitions / tool configs well-structured and purposeful? |
| Reproducibility | Could we clone this and re-run it? |
| Tooling choices | Are MCP servers, skills, hooks used where they genuinely help? |

## Constraints

- The harness must be runnable, not just a design document.
- Do not over-engineer — a focused harness with 3 well-defined agents beats a sprawling system with 10 half-configured ones.
- The approach is intentionally not prescribed. The candidate decides the framework, the agent topology, and the tooling.
