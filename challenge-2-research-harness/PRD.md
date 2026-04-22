# PRD: Research & Document Generation Harness

## Overview

Build an **agent harness** that orchestrates multi-source research on a topic and produces a structured PDF report. The topic is `how to do bird breeding` with Wikipedia as a primary source — but the challenge is the harness, not the essay.

We want to see how you architect a system where one agent gathers sources, another synthesizes, another formats — with each one operating in a controlled context, spawned and coordinated by an explicit orchestration layer.

## Task

Design and implement a harness that:

### 1. Separates research from synthesis from formatting

The pipeline should have distinct phases with distinct agents (or subagents). A reasonable split might be:

- **Source discovery agent** — finds and retrieves relevant Wikipedia articles, extracts key sections, builds a source index
- **Synthesis agent** — receives the source index (not the raw pages), produces structured prose with inline citations
- **Document agent** — takes the synthesized content and generates a properly formatted PDF with citations, links, and structure

You may slice it differently. The point is: each phase has its own agent with its own scoped context, and the handoffs between them are explicit.

### 2. Manages context across the pipeline

Research generates a lot of raw material. Show how you:

- Prevent the synthesis agent from being overwhelmed by raw source text — what gets summarized, chunked, or indexed before handoff?
- Keep the document agent focused on formatting, not re-researching
- Handle context refresh if a research agent hits the limits of its window mid-task
- Decide what intermediate artifacts to persist to disk vs. pass in-context

### 3. Makes the orchestration explicit

Show the control flow:

- What spawns what, in what order
- How does the harness decide when research is "done enough" to move to synthesis?
- How do errors or gaps propagate (e.g., if a source can't be fetched, does the synthesis agent know?)
- Is the pipeline linear, or do some agents run in parallel?

### 4. Leverages framework-native features

If using Claude Code: we expect `CLAUDE.md` files per agent scope, skills for PDF generation or research workflows, MCP servers for web fetching, and possibly hooks for quality gates between phases.

If using another framework: show equivalent constructs — tool bindings, workflow definitions, agent cards, memory stores, etc.

## Expected Output

Produce a submission that includes:

- **The harness itself** — all configuration files, agent definitions, orchestration scripts, and pipeline logic needed to run it
- **A design doc** (`report/DESIGN.md`) explaining: agent pipeline, context management strategy, handoff protocol between agents, and tradeoffs
- **The final PDF** — produced by running the harness, placed in `output/`
- **Intermediate artifacts** — source indexes, synthesis drafts, agent logs, placed in `artifacts/`
- **Source traceability** — it should be clear which claims in the PDF came from which sources

## What we're evaluating

| Dimension | What we look for |
|---|---|
| Pipeline design | Are phases cleanly separated with well-defined inputs and outputs? |
| Context management | Is raw research material compressed/indexed before handoff? Is each agent working within a manageable context? |
| Handoff protocol | Are the boundaries between agents explicit? Can you trace what data flows where? |
| Configuration quality | Are agent definitions, CLAUDE.md files, skills, or equivalent configs purposeful and well-structured? |
| Reproducibility | Could we re-run this on a different topic with minimal changes? |
| Output quality | The PDF should be coherent and cited — but a great harness with a decent PDF beats a manual PDF with no harness |

## Constraints

- The harness must be runnable, not just a design document.
- The pipeline should be adaptable — changing the topic from "bird breeding" to another subject should require changing a config value, not rewriting the system.
- The approach is intentionally not prescribed. The candidate decides the framework, the pipeline shape, and the tooling.
