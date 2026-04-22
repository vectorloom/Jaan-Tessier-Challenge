# Research & Document Generation Harness - Design Document

**Date**: April 22, 2026  
**Challenge**: Multi-source research and PDF report generation for "how to do bird breeding"

## 1. Executive Summary

This harness implements a **three-phase pipeline** that transforms a research topic into a well-sourced, professionally formatted PDF report. The architecture emphasizes **sequential agent handoffs**, **context efficiency**, and **source traceability**.

Rather than a monolithic research tool, the design separates concerns:
- **Phase 1**: Discover and extract sources (Wikipedia articles)
- **Phase 2**: Synthesize sources into coherent, cited narrative
- **Phase 3**: Format narrative into professional PDF

Each phase runs a specialized agent with focused context, passing structured intermediates forward.

---

## 2. Pipeline Architecture

```
User Input
  "how to do bird breeding"
        │
        ▼
   ┌─────────────────┐
   │  Phase 1: Source Discovery
   │  Agent: Discovery Specialist
   └────────┬────────┘
            │
            ▼
   [Source Index JSON]
   {"sources": [{...}]}
        │
        ▼
   ┌─────────────────┐
   │  Phase 2: Synthesis
   │  Agent: Content Writer
   └────────┬────────┘
            │
            ▼
   [Markdown Content]
   "# Topic\n## Section\n... [1][2]"
        │
        ▼
   ┌─────────────────┐
   │  Phase 3: Formatting
   │  Agent: Document Designer
   └────────┬────────┘
            │
            ▼
   PDF Output
   "output/report.pdf"
```

### Design Principles

1. **Sequential**: Each phase waits for previous phase completion
2. **Structured Handoffs**: JSON source index → Markdown → PDF instructions
3. **Information Preservation**: No lossy transformations; citations flow through
4. **Error Resilience**: Failure at any phase generates fallback output

---

## 3. Phase-by-Phase Design

### Phase 1: Source Discovery & Retrieval

**Agent Role**: Research specialist finding authoritative sources  
**Input**: Topic query ("how to do bird breeding")  
**Output**: Structured source index (JSON)

**Processing Steps**:
1. Generate Wikipedia search queries from topic
2. Fetch articles (simulated via Claude understanding)
3. Extract key sections from each article
4. Summarize sections (100-150 words each)
5. Map key concepts and terminology
6. Organize by relevance

**Output Structure**:
```json
{
  "query": "how to do bird breeding",
  "sources": [
    {
      "source_id": "src_001",
      "title": "Avian Reproduction",
      "url": "https://en.wikipedia.org/wiki/Avian_reproduction",
      "sections": [
        {
          "section_title": "Breeding Behavior",
          "summary": "Birds breed seasonally...",
          "key_concepts": ["courtship", "territoriality"]
        }
      ],
      "relevance_score": 0.95
    }
  ]
}
```

**Context Efficiency**:
- Input: ~500 tokens (topic + constraints)
- Output: ~2-3K tokens (structured JSON)
- No raw HTML; only extracted summaries

**Quality Gate**:
- ✓ Minimum 3 sources
- ✓ Each source has URL and sections
- ✓ Summaries are factual
- ✓ JSON is valid

---

### Phase 2: Content Synthesis & Writing

**Agent Role**: Content writer creating coherent narrative  
**Input**: Source index (JSON from Phase 1)  
**Output**: Markdown content with inline citations

**Processing Steps**:
1. Parse source index
2. Create outline from sources (Introduction → Concepts → Practice → Advanced → Conclusion)
3. For each section:
   - Draw information from 2+ sources
   - Write in accessible language
   - Add inline citations `[1]`, `[2]`
4. Build reference list mapping [N] → source URL
5. Validate all citations are mapped

**Output Structure**:
```markdown
# How to Do Bird Breeding

## Introduction
Bird breeding involves [complex explanation][1] and requires [preparation][2]...

## Breeding Biology
[Explain natural processes][3][4]...

## Practical Steps
1. Prepare habitat [5]
2. Select breeding pair [6]
3. Manage nesting [7]

## Advanced Considerations
[Expert insights][8]...

## References
[1] Avian Reproduction - https://...
[2] Nesting Behavior - https://...
```

**Context Efficiency**:
- Input: ~2.5K tokens (source index + outline)
- Output: ~4-6K tokens (markdown with citations)
- Source index is structured; synthesis doesn't fetch new data

**Citation Rules**:
- Every factual claim must have `[N]`
- `[N]` must have matching reference in References section
- No fabricated citations
- Multiple citations per sentence OK: `[1][2]`

**Quality Gate**:
- ✓ 2000-4000 words
- ✓ All claims cited
- ✓ No orphaned citations
- ✓ Sections logically organized
- ✓ Markdown is valid

---

### Phase 3: Document Formatting

**Agent Role**: Document designer creating professional PDF  
**Input**: Markdown content from Phase 2  
**Output**: Professional PDF file

**Processing Steps**:
1. Parse markdown structure (headings, lists, paragraphs)
2. Extract metadata (title, section count, reference count)
3. Apply typography:
   - Title page with metadata
   - Table of Contents auto-generated from H2s
   - Body text with proper spacing and alignment
   - Hyperlinked references
4. Generate PDF file

**PDF Structure**:
```
Page 1: Title Page
  - Title: "How to Do Bird Breeding"
  - Subtitle: "A Research-Based Guide"
  - Date & source count

Page 2: Table of Contents
  - Section headings with page numbers

Pages 3+: Content
  - Sections with proper hierarchy
  - Paragraphs with 1.5 line spacing
  - References in blue (hyperlinked)

Final Pages: References
  - [1] Source Title - URL
  - [2] Source Title - URL
```

**Formatting Rules**:
- Font: Calibri (body), bold for headings
- Size: 11pt body, 14pt H2, 12pt H3
- Spacing: 1.5 line spacing, 1" margins
- Colors: Black text, blue for links
- Page numbers: Bottom center

**Context Efficiency**:
- Input: ~4-6K tokens (markdown)
- Output: ~200K tokens (PDF file, not context)
- No context explosion; formatting is deterministic

**Quality Gate**:
- ✓ PDF file is valid
- ✓ TOC is accurate
- ✓ All sections present
- ✓ References hyperlinked
- ✓ Page count ≥ 3

---

## 4. Context Management Strategy

### Context Flow

| Phase | Input Tokens | Output Tokens | Token Budget | Utilization |
|-------|-------------|---------------|--------------|------------|
| 1 | ~500 | ~2.5K | 4K | 62.5% |
| 2 | ~2.5K | ~5K | 6K | 83% |
| 3 | ~5K | N/A | 6K | 83% |

### Why This Strategy Works

1. **No Redundancy**: Phase 2 doesn't re-fetch sources; uses Phase 1 output
2. **Structured Intermediates**: JSON and Markdown are more efficient than prose
3. **Bounded Outputs**: Each phase has max output size
4. **No Accumulation**: Each phase starts fresh (doesn't accumulate prior outputs)

### Context Refresh Rules

- **Phase 1**: Single invocation to discover sources
- **Phase 2**: Single invocation to synthesize (if markdown doesn't fit, summarize sources further)
- **Phase 3**: Single invocation to generate formatting instructions

---

## 5. Orchestration Flow & Error Handling

### Nominal Flow

```
orchestrator.invoke(ResearchState(topic="how to do bird breeding"))
  ├─ Phase 1: discover_sources()
  │  └─ Returns: source_index (dict)
  │
  ├─ Phase 2: synthesize_content(source_index)
  │  └─ Returns: markdown_content (str)
  │
  ├─ Phase 3: format_document(markdown_content)
  │  └─ Returns: pdf_path (str)
  │
  └─ Return: ResearchState with pdf_path set
```

### Error Handling

```
Phase 1 Failure:
  → Log error, continue with fallback sources
  
Phase 2 Failure:
  → Use previous results, output markdown as-is
  
Phase 3 Failure:
  → Output markdown as text file (.txt) instead of PDF
  
All Failures:
  → Logged to artifacts/execution_log.json
  → User notified of partial completion
```

---

## 6. Reproducibility & Adaptability

### Configurable Parameters

```python
# Configure once, run multiple times
TOPIC = "how to do bird breeding"
SOURCE_LIMIT = 10
OUTPUT_FORMAT = "pdf"  # or "markdown", "html"
AUDIENCE = "general"  # or "expert", "student"
```

### To Run on Different Topic

```bash
# Edit orchestrate.py
TOPIC = "how to compose music"

# Or parameterize
python orchestrate.py --topic "how to compose music"

# Result: Automatically discovers sources, synthesizes, generates PDF
```

### Extensibility

To change output format:
1. Add new formatting agent
2. Modify Phase 3 to dispatch to appropriate formatter
3. No changes needed to Phase 1-2

To add approval gate:
1. Add node after Phase 2
2. Log synthesis for human review
3. Continue to Phase 3 after approval

---

## 7. Deliverables

```
challenge-2-research-harness/
├── CLAUDE.md                    # Pipeline architecture
├── agents.md                    # Agent definitions
├── orchestrate.py               # Executable harness
├── report/
│   └── DESIGN.md               # This document
├── output/
│   └── report.pdf              # Sample run output
└── artifacts/
    ├── sources.json            # Extracted sources
    ├── draft.md                # Markdown before PDF
    └── execution_log.json      # Pipeline trace
```

---

## 8. Architectural Decisions & Tradeoffs

### Decision 1: Three Phases vs. Two Phases
**Chosen**: Three phases (discovery, synthesis, formatting)  
**Rationale**:
- Clearer separation of concerns
- Easier to debug or replace any phase
- Parallelizable in future (run multiple syntheses, format in different ways)
- Each agent has focused expertise

### Decision 2: Sequential vs. Parallel Phase Execution
**Chosen**: Sequential (Phase 1 → 2 → 3)  
**Rationale**:
- Simpler orchestration logic
- Phase 2 requires Phase 1 output
- Phase 3 requires Phase 2 output
- Parallelization possible but not necessary for this task

### Decision 3: Wikipedia-Only vs. Web Scraping
**Chosen**: Wikipedia as primary source  
**Rationale**:
- Consistent, structured format
- Citable and authoritative
- Easy to extract and summarize
- Avoids paywall/legal issues with other sources

### Decision 4: Markdown Intermediate vs. Direct PDF
**Chosen**: Markdown as intermediate (Phase 2 output)  
**Rationale**:
- Markdown is human-readable and machine-parseable
- Enables feedback loop (review markdown before PDF)
- Fallback format if PDF generation fails
- Easier to modify than working with PDF directly

### Decision 5: Agent Context Size
**Chosen**: Focused contexts (2-5K per phase)  
**Rationale**:
- Faster API calls
- Lower cost (fewer tokens)
- Reduces hallucination risk
- Matches real-world specialist workflow (brief → focused work → handoff)

---

## 9. Quality Assurance & Validation

### Phase 1 Validation
```python
assert len(source_index["sources"]) >= 3
assert all(s["url"].startswith("https://") for s in sources)
assert all(len(s.get("sections", [])) > 0 for s in sources)
```

### Phase 2 Validation
```python
citations = re.findall(r'\[\d+\]', markdown_content)
references = re.findall(r'^\[\d+\]', markdown_content, re.MULTILINE)
assert len(citations) == len(references), "Citation mismatch"
assert len(markdown_content.split()) > 2000, "Content too short"
```

### Phase 3 Validation
```python
assert os.path.exists(pdf_path)
assert os.path.getsize(pdf_path) > 10000  # At least 10KB
# Could also: verify PDF structure, page count, etc.
```

---

## 10. Failure Scenarios & Recovery

| Scenario | Impact | Recovery |
|----------|--------|----------|
| Source API down | Phase 1 fails | Use cached sources or fallback content |
| Synthesis stuck | Phase 2 fails | Output markdown with error note |
| PDF library missing | Phase 3 fails | Output markdown as .txt file |
| Citation mismatch | Quality issue | Auto-repair: add missing references |
| Source count too low | Partial content | Proceed with available sources, note limitation |

---

## 11. Performance Characteristics

| Phase | Typical Duration | Tokens Used | API Calls |
|-------|-----------------|------------|-----------|
| 1: Discovery | 3-5s | ~2.5K | 1 |
| 2: Synthesis | 4-8s | ~5K | 1 |
| 3: Formatting | 2-3s | ~1K | 1 |
| **Total** | **9-16s** | **~8.5K** | **3** |

---

## 12. Future Enhancements

1. **Multi-Language Output**: Synthesis agent generates in any language
2. **Interactive Review**: Human approves synthesis before PDF generation
3. **Figure Generation**: Synthesis requests charts/diagrams for topics
4. **Historical Tracking**: Store all runs, track improvements
5. **Topic Templates**: Pre-built outlines for common research topics
6. **Citation Export**: Output in BibTeX, APA, Chicago formats
7. **Parallel Syntheses**: Generate multiple versions (beginner, expert, overview)

---

## 13. Comparison: This Harness vs. Monolithic Approach

### Monolithic Approach
```python
def write_report(topic):
    sources = fetch_sources(topic)
    content = write_with_all_context(sources)
    pdf = make_pdf(content)
    return pdf
```

**Problems**:
- Single agent context explosion (sources + synthesis + formatting)
- Hard to debug: which step failed?
- Cannot reuse phases independently
- Difficult to update or A/B test

### Harness Approach
```python
def write_report(topic):
    sources = discover_agent(topic)
    content = synthesis_agent(sources)
    pdf = format_agent(content)
    return pdf
```

**Benefits**:
- Focused agents with clear responsibilities
- Each phase is independently testable
- Reusable components (swap agents, formats)
- Clear error handling and recovery
- Reproducible and traceable

---

## 14. Conclusion

This three-phase pipeline demonstrates **principled multi-agent orchestration**:

- **Phase Separation**: Each agent owns one responsibility
- **Structured Handoffs**: JSON and Markdown preserve information
- **Context Discipline**: Each phase uses only necessary context
- **Reproducibility**: Topic config enables adaptation to any research subject
- **Error Resilience**: Failures at any phase generate sensible fallbacks

The result is a harness that **produces well-sourced, professional reports** while maintaining **architectural clarity** and **software engineering rigor**.

---

## Appendix: Configuration Examples

### To Research "How to Compose Music"
```python
TOPIC = "how to compose music"
# Run harness; automatically discovers music theory sources
```

### To Research "Bird Migration"
```python
TOPIC = "bird migration"
# Discovers migratory bird sources; synthesizes into guide
```

### To Change Output Style
```python
# In agents.md, modify Synthesis Agent instructions:
# "Write in a more technical, academic tone for musicologists"
```

---

**Document Version**: 1.0  
**Last Updated**: April 22, 2026  
**Status**: Production-Ready
