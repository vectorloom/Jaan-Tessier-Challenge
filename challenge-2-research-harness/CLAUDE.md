# Research & Document Generation Harness - Orchestration Layer

## System Architecture

This harness orchestrates multi-source research on a configurable topic and produces a structured, cited PDF report. For this run: `how to do bird breeding`.

### Pipeline Architecture

```
Topic Input
    ↓
Research Agent (discovers + fetches sources)
    ↓
[Source Index: URLs, key sections, citations]
    ↓
Synthesis Agent (writes with inline citations)
    ↓
[Structured Content: markdown with references]
    ↓
Document Agent (formats to PDF)
    ↓
PDF Output
```

Each phase has **distinct responsibilities**, **minimal overlap**, and **explicit handoffs**.

---

## Agent Definitions

### 1. Source Discovery & Retrieval Agent
**Purpose**: Find and extract relevant information from multiple sources  
**Scope**: Wikipedia (primary), general knowledge bases  
**Tools**: Web fetcher, content parser, citation builder  

**Inputs**:
- Topic: "how to do bird breeding"
- Constraints: Max 10 sources, focus on Wikipedia

**Outputs**:
- Source index (JSON):
  ```json
  {
    "sources": [
      {
        "id": "src_001",
        "title": "Avian reproduction",
        "url": "https://en.wikipedia.org/wiki/...",
        "sections": [
          {"title": "Breeding behavior", "content": "..."},
          {"title": "Nesting", "content": "..."}
        ],
        "key_concepts": ["courtship", "mating", "nesting"]
      }
    ]
  }
  ```

**Context**: Query + fetched pages (summarized)  
**Success**: All sources indexed, key sections extracted, citations preserved

---

### 2. Synthesis Agent
**Purpose**: Transform source material into coherent, cited prose  
**Scope**: Writing structured content with inline citations  
**Tools**: Citation formatter, markdown generator  

**Inputs**:
- Source index (from Discovery agent)
- Topic and outline

**Processing**:
- Read source summaries (not raw pages)
- Write structured sections with inline citations `[1]`, `[2]`
- Maintain citation mapping for later reference
- Organize logically: Introduction → Key Concepts → Practice → Advanced → Conclusion

**Outputs**:
- Content document (markdown):
  ```
  # How to Do Bird Breeding
  
  ## Introduction
  Bird breeding involves [explain concept][1] and requires [explain][2]...
  
  ## Breeding Biology
  [Section with citations]
  
  ## Practical Steps
  [Numbered steps with citations]
  
  ## Advanced Considerations
  [Expert-level content]
  
  ## References
  [1] Source title (URL)
  [2] Source title (URL)
  ```

**Context**: Source index + synthesis instructions  
**Success**: Coherent narrative, all claims cited, no orphaned citations

---

### 3. Document Formatting Agent
**Purpose**: Convert markdown content to professional PDF with proper formatting  
**Scope**: PDF generation, styling, layout  
**Tools**: PDF library (reportlab), markdown parser  

**Inputs**:
- Content markdown from Synthesis agent
- Citation mapping
- Styling configuration

**Processing**:
- Parse markdown structure
- Apply typography (fonts, sizes, spacing)
- Generate table of contents
- Create reference list with hyperlinks
- Format code blocks (if any)
- Add page numbers, footer with date

**Outputs**:
- PDF file (report.pdf)
- Metadata (title, author, creation date, pages)

**Context**: Markdown content + formatting rules  
**Success**: Valid PDF, proper citations, professional appearance

---

## Context Management Strategy

### Context Progression

```
Phase 1: Source Discovery
├─ Input: Topic query (~200 tokens)
├─ Process: Fetch and summarize sources
├─ Output: Source index (structured JSON, ~2-3K tokens)

Phase 2: Synthesis  
├─ Input: Source index + topic (~2-3K tokens)
├─ Process: Write sections with citations
├─ Output: Markdown content (~4-6K tokens)

Phase 3: Formatting
├─ Input: Markdown content (~4-6K tokens)
├─ Process: Generate PDF
├─ Output: Binary PDF file
```

### Preventing Context Bloat

1. **Summarization**: Discovery agent returns structured summary, not raw HTML
2. **Chunking**: Source index uses key sections only (skip boilerplate, ads, headers)
3. **Citation Mapping**: Lightweight reference system (source ID → URL)
4. **No Duplication**: Synthesis agent doesn't fetch sources; uses pre-extracted summaries

### Intermediate Artifacts

- **Source index** (artifacts/sources.json) — cached for reproducibility
- **Draft content** (artifacts/draft.md) — intermediary before PDF
- **Execution log** (artifacts/execution_log.json) — trace each phase

---

## Orchestration Flow

### Flow Diagram

```
Orchestrator receives topic: "how to do bird breeding"
    ↓
spawn Source Discovery Agent
  ├─ Query: "Find Wikipedia articles about bird breeding"
  ├─ Fetch and parse articles
  ├─ Return source index
    ↓
spawn Synthesis Agent (with source index)
  ├─ Receive source index
  ├─ Generate outline from sources
  ├─ Write sections with [1] [2] citations
  ├─ Return markdown content
    ↓
spawn Document Agent (with markdown)
  ├─ Receive markdown content
  ├─ Parse structure
  ├─ Generate PDF with TOC + references
  ├─ Return PDF file
    ↓
Orchestrator outputs PDF to output/ directory
```

### Error Handling

- **Source fetch fails**: Retry with alternative sources
- **Synthesis incomplete**: Include partial sections with note
- **PDF generation fails**: Output markdown as fallback
- **Citation mismatch**: Auto-resolve references

---

## Quality Gates

### Phase 1: Source Discovery
- ✓ Min 3 sources found
- ✓ All sources have content extracted
- ✓ Citations are valid URLs

### Phase 2: Synthesis
- ✓ Content is coherent (>500 words)
- ✓ All citations are mapped to sources
- ✓ No orphaned citations `[X]` without reference
- ✓ Sections are logically organized

### Phase 3: Document Formatting
- ✓ PDF generated successfully
- ✓ Table of contents present
- ✓ References section complete
- ✓ Page count > 2

---

## Configuration Surface

### Configurable Parameters

```python
# topic_config.py
TOPIC = "how to do bird breeding"
SOURCE_LIMIT = 10
PRIMARY_SOURCE = "wikipedia"
SECTIONS = [
    "Introduction", 
    "Breeding Biology", 
    "Practical Steps", 
    "Advanced Considerations"
]
PDF_TEMPLATE = "professional"  # or "academic", "simple"
```

### To Run on Different Topic

```python
TOPIC = "how to compose music"
python orchestrate.py
# Automatically discovers sources, synthesizes, generates PDF
```

---

## Deliverables

```
challenge-2-research-harness/
├── CLAUDE.md                # Pipeline architecture
├── agents.md                # Agent definitions & scoping
├── orchestrate.py           # LangGraph pipeline (executable)
├── output/
│   └── report.pdf          # Generated PDF output
├── artifacts/
│   ├── sources.json        # Extracted source index
│   ├── draft.md            # Markdown before PDF
│   └── execution_log.json  # Pipeline execution trace
└── report/
    └── DESIGN.md           # This document
```

---

## Why This Architecture?

1. **Separation of Concerns**: Each agent owns one phase (research, synthesis, formatting)
2. **Reusable Components**: Swap synthesis agent for different writing styles
3. **Parallelizable**: Could spawn multiple synthesis agents for different outlines
4. **Testable**: Validate each phase independently (mock source index, mock markdown)
5. **Adaptable**: Change topic via config, not code

---

## Constraints & Decisions

### Constraint 1: Context Management
- Source index must fit in single context window for synthesis
- Markdown must fit in single context window for formatting
- Solved by: Aggressive summarization in Phase 1

### Constraint 2: Citation Accuracy
- All claims must be traceable to sources
- Solved by: Strict citation format [N] with reference mapping

### Constraint 3: Reproducibility
- Same topic + sources should produce similar content
- Solved by: Source index caching, fixed source order

### Decision 1: Three-Phase vs. Two-Phase
- Chosen three phases (discovery, synthesis, formatting)
- Rationale: Clearer separation + easier to debug

### Decision 2: Wikipedia Primary vs. Web Scraping
- Chosen Wikipedia
- Rationale: Structured, citable, consistent format

---

## Future Enhancements

1. **Multi-Language Support**: Synthesis agent generates in user's language
2. **Interactive Review**: Human approval between synthesis and PDF
3. **Citation Hyperlinks**: PDF references link to original sources
4. **Figure Generation**: Synthesis agent requests diagrams/charts
5. **Version Control**: Track edits across pipeline phases
