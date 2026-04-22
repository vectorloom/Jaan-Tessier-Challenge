# Web Validation Harness - Design Document

**Date**: April 22, 2026  
**Challenge**: Website validation orchestration for `https://tessier.ai`

## 1. Executive Summary

This harness implements a **multi-agent orchestration system** that validates website quality across five critical dimensions: link integrity, SEO optimization, accessibility compliance, and performance. Rather than a monolithic validation script, the design emphasizes **decomposition, context management, and reproducibility**.

### Why This Architecture?

Each validation domain requires different expertise, tool interactions, and context. By separating concerns into specialized agents, we achieve:
- **Focused responsibilities**: Each agent owns one validation domain
- **Parallelizable tasks**: Link validation, SEO analysis, and accessibility audits can run in parallel
- **Context efficiency**: Agents only receive the data they need
- **Reproducibility**: Configuration files define the entire system; running it again with different sites requires only URL changes

---

## 2. Agent Topology

```
                    ┌─────────────────┐
                    │  ORCHESTRATOR   │
                    │  (Crawl & Sync) │
                    └────────┬────────┘
                             │
                 ┌───────────┼───────────┐
                 │           │           │
        ┌────────▼────┐  ┌───▼──────┐  ┌▼────────────┐
        │LINK         │  │SEO       │  │ACCESSIBILITY│
        │VALIDATOR    │  │ANALYZER  │  │AUDITOR      │
        └─────────────┘  └──────────┘  └─────────────┘
                 │           │           │
                 │      ┌────▼──────┐    │
                 │      │PERFORMANCE│    │
                 │      │ANALYZER   │    │
                 │      └───────────┘    │
                 └───────────┬───────────┘
                             │
                    ┌────────▼────────┐
                    │  ORCHESTRATOR   │
                    │  (Synthesize)   │
                    └─────────────────┘
```

### 2.1 Agent Definitions

#### **Orchestrator Agent**
- **Responsibility**: Coordinate entire workflow
- **Phase 1**: Crawl site, build page inventory, discover internal/external links
- **Phase 3**: Collect subagent findings, synthesize into unified report
- **Context**: Site URL, page manifest, aggregated findings
- **Tokens**: ~2-3K per phase (focused scope)

#### **Link Validator Agent**
- **Responsibility**: Test all links for accessibility and HTTP status
- **Inputs**: Page-to-links mapping from orchestrator
- **Processing**: Batch links (5-10 per page), test HTTP status, follow redirects
- **Outputs**: Broken links, redirect chains, response times
- **Context**: Links only (not page content)
- **Tokens**: ~1.5K per invocation

#### **SEO Analyzer Agent**
- **Responsibility**: Evaluate search engine optimization
- **Inputs**: Page HTML, metadata, structure
- **Processing**: Check meta tags, headings, alt text, structured data, sitemap
- **Outputs**: Compliance issues, specific recommendations
- **Context**: Single page per invocation
- **Tokens**: ~1.5K per page

#### **Accessibility Auditor Agent**
- **Responsibility**: Verify WCAG 2.1 AA compliance
- **Inputs**: Page rendered HTML, form elements, interactive components
- **Processing**: Semantic HTML, ARIA, contrast, keyboard navigation
- **Outputs**: WCAG violations mapped to success criteria
- **Context**: Page structure, focus on interactive elements
- **Tokens**: ~1.5K per page

#### **Performance Analyzer Agent**
- **Responsibility**: Profile Core Web Vitals and asset optimization
- **Inputs**: URLs of key pages
- **Processing**: Measure LCP, INP, CLS, analyze asset sizes and types
- **Outputs**: Performance metrics, optimization recommendations
- **Context**: Performance data, asset manifest
- **Tokens**: ~1.5K per batch

---

## 3. Context Management Strategy

### 3.1 Input Context Per Agent

| Agent | Input Type | Size | Refresh |
|-------|-----------|------|---------|
| Orchestrator | Site URL | ~500B | Once per phase |
| Link Validator | Links (batched) | ~2-5K | Per batch |
| SEO Analyzer | Page HTML + metadata | ~10-15K | Per page |
| Accessibility Auditor | Page structure + forms | ~8-12K | Per page |
| Performance Analyzer | URLs + config | ~2K | Per batch |

### 3.2 Context Bloat Prevention

1. **Batching**: Process 5-10 pages per subagent invocation, not all at once
2. **Summarization**: Link validator receives URL summaries, not full page content
3. **Specialization**: SEO agent doesn't receive performance data; performance agent doesn't receive heading structure
4. **Result Compression**: Before final synthesis, each subagent returns JSON summary (structured, not prose)

### 3.3 Context Refresh Rules

- **Orchestrator**: Reset between phases (crawl → subagent invocation → synthesis)
- **Subagents**: Fresh context for each page/batch
- **Synthesis**: Aggregated JSON only (verified to fit within single context window)

---

## 4. Orchestration Flow

### Phase 1: Discovery & Crawl
```
Orchestrator sends:
  - Target URL (https://tessier.ai)
  - Max pages (20)
  - Crawl depth (2)

Orchestrator receives:
  - discovered_pages: ["https://tessier.ai", "https://tessier.ai/about", ...]
  - internal_links: {"https://tessier.ai": [...], ...}
  - external_links: [...]
```

### Phase 2: Parallel Validation
```
Orchestrator spawns (in parallel calls to LLM):
  - Link Validator with all discovered links
  - SEO Analyzer with each page (batched)
  - Accessibility Auditor with each page (batched)
  - Performance Analyzer with top 3 pages

Each subagent returns:
  - Findings (array of issues)
  - Summary (count of red/yellow/green)
  - Recommendations (actionable improvements)
```

### Phase 3: Synthesis
```
Orchestrator collects all JSON results
Orchestrator sends to synthesis prompt:
  - Aggregated findings (red severity highest)
  - Executive summary
  - Detailed breakdown
  - Priority recommendations

Output: Unified markdown report
```

---

## 5. Tool Configuration

### 5.1 Why These Tools?

- **HTTP Client**: Direct link validation without browser overhead
- **DOM Parser (BeautifulSoup)**: Extract metadata, structure, alt text
- **Playwright (MCP, if available)**: Render pages for accessibility testing
- **No external APIs**: All analysis uses local tools + Claude's knowledge

### 5.2 MCP Considerations

If adding MCP servers:
- **Playwright MCP**: Browser automation for interactive validation
- **Search MCP**: Cross-reference claims (e.g., "is this domain registered?")
- Evaluated but optional; harness works without them

---

## 6. Quality Gates & Severity Classification

### 6.1 Severity Levels

| Level | Criteria | Action |
|-------|----------|--------|
| **RED** | WCAG AA violations, broken links (5% +), missing critical meta tags | Immediate fix required |
| **YELLOW** | Slow LCP, alt text coverage <80%, redirect chains >2 hops | Improvement recommended |
| **GREEN** | Passing checks | No action |

### 6.2 Aggregate Thresholds

- **Overall Status Red** if: >3 critical issues OR >20% broken links OR WCAG violations
- **Overall Status Yellow** if: Performance issues OR >50% SEO gaps
- **Overall Status Green** if: Minor warnings only

---

## 7. Reproducibility & Adaptability

### 7.1 Configuration Surface

1. **CLAUDE.md** — System architecture and agent topology
2. **agents.md** — Specific agent instructions and scoping
3. **orchestrate.py** — LangGraph workflow (entry point)
4. **TARGET_URL** — Single variable to change for different sites

### 7.2 Running Against Different Sites

To validate a different site:
```python
# Edit orchestrate.py
TARGET_URL = "https://example.com"
python orchestrate.py
```

Agent instructions don't change; they automatically adapt.

### 7.3 Extensibility

Adding a new validation agent:
1. Define in **agents.md**
2. Add node function in **orchestrate.py**
3. Wire into graph (add edge from orchestrator)
4. Update synthesis prompt to include new findings

---

## 8. Execution Flow & Failure Handling

```python
graph.invoke(initial_state)
  ├─ orchestrator_crawl()
  │  └─ on_failure: log + continue to synthesis
  ├─ validate_links()
  │  └─ on_failure: log + move to next agent
  ├─ analyze_seo()
  │  └─ on_failure: log + move to next agent
  ├─ audit_accessibility()
  │  └─ on_failure: log + move to next agent
  ├─ analyze_performance()
  │  └─ on_failure: log + move to next agent
  └─ synthesize_report()
     └─ return final_state with report + logs
```

**Error Resilience**: Each subagent failure is logged but doesn't block the workflow. Synthesis still occurs with partial data.

---

## 9. Deliverables

```
challenge-1-web-validation-harness/
├── CLAUDE.md                    # Architecture overview
├── agents.md                    # Agent definitions & scoping
├── orchestrate.py               # LangGraph orchestration (executable)
├── report/
│   ├── DESIGN.md               # This document
│   └── VALIDATION_REPORT.md    # Sample run output
└── artifacts/
    └── validation_data.json    # Structured findings
```

---

## 10. Architectural Decisions & Tradeoffs

### Decision 1: Specialized Agents vs. Monolithic
**Chosen**: Specialized agents  
**Rationale**: 
- Clearer responsibility boundaries
- Easier to debug (which agent produced which finding?)
- Parallelizable (though orchestrated sequentially here for clarity)
- Testable (can validate each agent independently)

### Decision 2: Sequential vs. Parallel Execution
**Chosen**: Sequential orchestration (for clarity)  
**Rationale**:
- Easier to trace execution flow
- Simpler error handling
- Could be parallelized with minimal changes (add parallel dispatch in orchestrator)

### Decision 3: Subagent Context Size
**Chosen**: Small, focused contexts (1.5-2K tokens per agent)  
**Rationale**:
- Reduces hallucination risk
- Faster API calls
- Cheaper (fewer tokens)
- Matches real-world validation (specialists get focused brief, not full report)

### Decision 4: JSON Output Format
**Chosen**: Structured JSON summaries (not prose)  
**Rationale**:
- Machine-parseable for synthesis
- Prevents information loss in handoffs
- Enables cross-agent filtering and aggregation
- Reduces synthesis complexity

### Decision 5: Tool Integration
**Chosen**: Minimal external tool dependencies  
**Rationale**:
- Harness is lightweight and reproducible
- Claude can reason about HTTP status codes, HTML structure, performance
- MCP servers optional enhancements (not required path)

---

## 11. Future Enhancements

1. **Parallel Execution**: Dispatch subagents in parallel using async/await
2. **Interactive Feedback Loop**: Operator approval gates before synthesis
3. **Historical Trending**: Store results over time, track improvements
4. **Automation**: Schedule runs weekly, alert on regressions
5. **MCP Integration**: Add Playwright for real browser testing, Search for claim verification
6. **Custom Rules**: Plug-in validation rules per domain

---

## 12. Conclusion

This harness demonstrates a **principled, scalable approach** to multi-agent orchestration:

- **Clear agent boundaries** prevent scope creep and enable focused expertise
- **Deliberate context management** avoids bloat while preserving information flow
- **Explicit orchestration** in LangGraph makes the system transparent and testable
- **Configuration-first design** enables reproducibility and adaptability
- **Incremental enhancement** allows adding complexity (parallelization, MCP, gates) without refactoring

The result is a harness that **validates websites effectively** while demonstrating **software engineering discipline** in agent design.
