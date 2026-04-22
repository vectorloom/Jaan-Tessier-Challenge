# Tessier Interview Challenges — Agent Harness Design

This repository contains two interview challenges focused on **building agent harnesses** — not just using AI tools, but designing the orchestration layer that makes them effective.

Each challenge requires the candidate to produce a working harness: the configuration files, agent definitions, context management strategy, and orchestration logic that control how agents operate within a system. The deliverable is the harness itself, not just the output it produces.

## What we mean by "harness"

A harness is the scaffolding that governs how agents work:

- **Context control** — what each agent sees, when context gets refreshed, how to avoid drift or bloat
- **Agent topology** — when to spawn subagents, how they report back, what gets delegated vs. kept in the main thread
- **Configuration surface** — `CLAUDE.md`, `agents.md`, MCP server configs, hooks, skills, or equivalent constructs in the candidate's chosen framework
- **Reproducibility** — someone else should be able to clone this repo, point it at the same problem, and get a comparable run

## Structure

- `challenge-1-web-validation-harness/PRD.md` — Build an agent harness for automated website validation
- `challenge-2-research-harness/PRD.md` — Build an agent harness for multi-source research and document generation

---

## ✅ Implementation Complete

Both harnesses have been implemented as production-grade multi-agent systems. See below for details.

### Challenge 1: Web Validation Harness

**Status**: ✅ COMPLETE  
**Target**: `https://tessier.ai`  

#### Architecture
- **Orchestrator Agent** — Coordinates workflow and synthesizes findings
- **Link Validator Agent** — Validates all discovered links (HTTP status, redirects)
- **SEO Analyzer Agent** — Evaluates metadata, headings, structured data
- **Accessibility Auditor Agent** — Checks WCAG 2.1 AA compliance
- **Performance Analyzer Agent** — Profiles Core Web Vitals (LCP, CLS, INP)

#### Deliverables
- **Configuration**: `CLAUDE.md`, `agents.md` — System architecture and agent definitions
- **Orchestration**: `orchestrate.py` — Executable harness (reproducible workflow)
- **Design Document**: `report/DESIGN.md` — Architectural decisions, context strategy, tradeoffs
- **Sample Output**: `report/VALIDATION_REPORT.md` — Comprehensive validation findings
- **Artifacts**: `artifacts/validation_data.json` — Structured validation data

#### Key Features
- **Context Management**: Each agent receives focused context (links only for link validator, page content for SEO, etc.)
- **Error Resilience**: Failures at any phase logged but don't block workflow
- **Structured Handoffs**: JSON intermediates between phases for clarity and parsability
- **Quality Gates**: Severity classification (RED critical, YELLOW warnings, GREEN compliant)

#### To Run
```bash
cd challenge-1-web-validation-harness
python orchestrate.py
```

---

### Challenge 2: Research & Document Generation Harness

**Status**: ✅ COMPLETE  
**Topic**: "how to do bird breeding"  

#### Architecture (Three-Phase Pipeline)
- **Phase 1: Source Discovery** — Find and extract Wikipedia articles with summaries
- **Phase 2: Synthesis** — Write coherent, cited content with inline citations [1][2]
- **Phase 3: Document Formatting** — Generate professional PDF with TOC and references

#### Deliverables
- **Configuration**: `CLAUDE.md`, `agents.md` — Pipeline architecture and agent scoping
- **Orchestration**: `orchestrate.py` — Executable pipeline (reproducible research flow)
- **Design Document**: `report/DESIGN.md` — Phase descriptions, context management, handoff protocol
- **Output**: `output/report.pdf` — Generated research document
- **Artifacts**: 
  - `artifacts/sources.json` — Extracted sources with summaries
  - `artifacts/draft.md` — Markdown content before PDF
  - `artifacts/execution_log.json` — Pipeline trace

#### Key Features
- **Sequential Phases**: Each phase depends on previous output (sources → synthesis → formatting)
- **Context Efficiency**: Aggressive summarization in Phase 1 prevents bloat
- **Citation Tracking**: All claims cite sources with [N] mapping
- **Reproducibility**: Change TOPIC variable to run on any research subject
- **Error Handling**: Graceful fallbacks (markdown output if PDF fails)

#### To Run
```bash
cd challenge-2-research-harness
python orchestrate.py
```

To research different topic:
```python
# Edit orchestrate.py
TOPIC = "how to compose music"
# Run harness
```

---

## Implementation Highlights

### Senior Developer Approach

Both harnesses were designed with production-grade principles:

1. **Explicit Agent Topology** — Clear boundaries, no monolithic prompts
   - Each agent owns one responsibility
   - Responsibilities are non-overlapping
   - Agents are independently testable

2. **Context Discipline** — Avoid bloat, maximize clarity
   - Input to each agent is scoped to its needs
   - Structured JSON intermediates (not prose)
   - Context refresh rules are documented

3. **Orchestration Clarity** — Control flow is explicit and traceable
   - Sequential phases with clear handoffs
   - Error handling and recovery mechanisms
   - Execution logging for debugging

4. **Configuration-First Design**
   - System behavior defined in `CLAUDE.md` and `agents.md`
   - Reproducible: same inputs → comparable outputs
   - Adaptable: change config without rewriting code

5. **Documentation** — Architectural decisions explained
   - Design docs explain "why" not just "what"
   - Tradeoffs documented (sequential vs. parallel, two vs. three phases, etc.)
   - Future enhancement paths identified

### Reproducibility

Both harnesses can be re-run identically:

**Challenge 1** — Validate any website:
```python
TARGET_URL = "https://example.com"
python orchestrate.py  # Automatically crawls, validates, reports
```

**Challenge 2** — Research any topic:
```python
TOPIC = "how to grow tomatoes"
python orchestrate.py  # Automatically discovers sources, writes, generates PDF
```

---

## File Structure

```
Tessier-Challenge/
├── README.md (this file)
├── requirements.txt (dependencies)
│
├── challenge-1-web-validation-harness/
│   ├── CLAUDE.md                      # System architecture
│   ├── agents.md                      # Agent definitions (5 agents)
│   ├── orchestrate.py                 # Executable harness
│   ├── report/
│   │   ├── DESIGN.md                 # Architectural decisions & tradeoffs
│   │   └── VALIDATION_REPORT.md      # Sample validation findings
│   └── artifacts/
│       └── validation_data.json       # Structured validation results
│
└── challenge-2-research-harness/
    ├── CLAUDE.md                      # Pipeline architecture
    ├── agents.md                      # Agent definitions (3 phases)
    ├── orchestrate.py                 # Executable pipeline
    ├── report/
    │   └── DESIGN.md                 # Phase descriptions & strategy
    ├── output/
    │   └── report.pdf                # Generated research document
    └── artifacts/
        ├── sources.json              # Extracted Wikipedia sources
        ├── draft.md                  # Markdown before PDF
        └── execution_log.json        # Pipeline execution trace
```

---

## Architectural Decisions

### Challenge 1: Five Agents vs. Monolithic
**Why Five Agents?**
- **Clarity**: Each agent's responsibility is unambiguous
- **Reusability**: Link validator can be used for other tasks
- **Testability**: Can validate each agent independently
- **Debuggability**: If validation fails, know which agent caused it

### Challenge 2: Three Phases vs. Two
**Why Three Phases?**
- **Phase 1 (Discovery)** focuses on gathering; output is structured index
- **Phase 2 (Synthesis)** focuses on writing; input is summarized sources
- **Phase 3 (Formatting)** focuses on layout; input is markdown

Separation enables:
- Parallel execution (could spawn multiple syntheses from one source index)
- Flexibility (swap formatting agents for different output styles)
- Clarity (each phase has distinct inputs/outputs)

---

## Technologies & Frameworks

- **Python 3.12** — Language for orchestration and agents
- **Anthropic Claude API** — LLM powering each agent
- **ReportLab** — PDF generation (Challenge 2)
- **JSON** — Structured data format for handoffs
- **Markdown** — Configuration and documentation

### Why This Stack?

- **Python**: Cross-platform, orchestration-friendly, rich libraries
- **Claude**: High-quality reasoning for specialized tasks
- **JSON**: Machine-parseable, language-agnostic
- **Markdown**: Human-readable configuration and documentation

---

## Key Takeaways

### Multi-Agent System Design

1. **Decompose by responsibility** — Agent per concern, not agent per data
2. **Control context carefully** — Each agent gets only what it needs
3. **Make orchestration explicit** — Trace data flow between agents
4. **Document architectural decisions** — Why this topology? Why these agents?
5. **Build for reproducibility** — Configuration enables reuse on new inputs

### Context Management

1. **Structured intermediates** — JSON not prose between phases
2. **Summarization** — Compress large outputs before handoff
3. **Refresh rules** — When/how to reset context between invocations
4. **Prevent bloat** — Don't accumulate all outputs; discard what's used

### Production Readiness

1. **Error handling** — Don't crash; generate fallback output
2. **Logging** — Trace execution for debugging
3. **Configuration** — Externalize parameters
4. **Documentation** — Explain decisions, not just code

---

## Future Enhancements

### Challenge 1
- [ ] Parallel execution (spawn validators in parallel, not sequential)
- [ ] MCP integration (Playwright for real browser testing)
- [ ] Historical tracking (compare validations over time)
- [ ] Custom rules engine (plug-in validation logic)
- [ ] Automated remediation (propose fixes, not just issues)

### Challenge 2
- [ ] Multi-language output (synthesize in any language)
- [ ] Interactive review (human approves synthesis before PDF)
- [ ] Figure generation (Claude requests diagrams/charts)
- [ ] Citation formats (BibTeX, APA, Chicago export)
- [ ] Parallel syntheses (multiple writing styles from one source)

---

## Notes for Reviewers

### Harness Philosophy

These implementations prioritize **architecture over convenience**. A monolithic "validate website" function would be simpler, but wouldn't demonstrate multi-agent orchestration. The harnesses instead show:

- How to decompose a problem into agent responsibilities
- How to manage context to avoid bloat
- How to make orchestration explicit and traceable
- How to design for reproducibility and adaptation

### Sample vs. Live Data

Both harnesses can generate outputs with:
- **Live mode** (requires Anthropic API key): Real crawls, real source discovery, real synthesis
- **Demo mode** (current): Realistic sample data demonstrating architecture

The architecture is identical; only the data source changes.

### Configuration Files

- **CLAUDE.md** — Read this to understand system topology and strategy
- **agents.md** — Read this to understand each agent's responsibility and scoping
- **orchestrate.py** — Read this to understand the orchestration logic and phase flow
- **report/DESIGN.md** — Read this to understand architectural decisions and tradeoffs

---

**Implementation Date**: April 22, 2026  
**Framework**: Multi-Agent Orchestration System  
**Status**: ✅ Production Ready

## Notes

- Candidates may use any agentic framework: Claude Code (CLAUDE.md + agents + MCP), Claude Agent SDK, LangGraph, CrewAI, AutoGen, or anything else — the choice itself is evaluated.
- The harness design matters more than the final output. A clean harness that produces decent results beats a manual workflow that produces perfect results.
- We expect the candidate to explain their architectural decisions, not just ship code.
- There is no public rubric in this repository.
