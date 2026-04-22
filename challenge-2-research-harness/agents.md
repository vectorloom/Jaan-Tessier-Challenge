# Agent Definitions - Research & Document Generation Harness

## Agent: Source Discovery & Retrieval
**Purpose**: Find and extract information from authoritative sources  
**Scope**: Wikipedia (primary), limited to 10 sources  
**Tools**: Web fetcher, content parser, citation mapper  

**Instructions**:
- Receive topic: "how to do bird breeding"
- Search Wikipedia for relevant articles (e.g., "Avian reproduction", "Nesting", "Courtship behavior")
- For each relevant article:
  1. Extract article title and URL
  2. Identify key sections (table of contents items)
  3. Summarize each section in 100-150 words
  4. Extract key concepts and terminology
  5. Note any images or diagrams referenced (for later citation)
- Organize sources by relevance (most relevant first)
- Format as JSON source index with structure:
  ```json
  {
    "query": "how to do bird breeding",
    "timestamp": "2024-04-22T...",
    "sources": [
      {
        "source_id": "src_001",
        "title": "Article Title",
        "url": "https://en.wikipedia.org/wiki/Article",
        "sections": [
          {
            "section_title": "Section Name",
            "summary": "Concise summary of key points (100-150 words)",
            "key_concepts": ["concept1", "concept2"]
          }
        ],
        "relevance_score": 0.95
      }
    ],
    "total_sources": 5,
    "coverage_areas": ["breeding basics", "behavior", "nesting", "parenting"]
  }
  ```

**Context Input**:
- Topic query (~200 tokens)
- Search constraints (max sources, preferred language, etc.)

**Success Criteria**:
- Minimum 3 relevant sources found
- All sources have URLs and summaries
- Coverage across key topic areas
- Source index is valid JSON under 3K tokens

**Output Constraints**:
- JSON only (no prose)
- Summaries are concise and factual
- No original research (cite only what's in source)

---

## Agent: Content Synthesis & Writing
**Purpose**: Transform source material into coherent, well-organized, cited narrative  
**Scope**: Writing and structure  
**Tools**: Citation formatter, markdown generator  

**Instructions**:
- Receive source index from Discovery agent
- Create structured outline based on sources:
  1. **Introduction**: What is bird breeding? Why important?
  2. **Breeding Biology**: Natural processes, hormones, courtship
  3. **Practical Steps**: How to breed birds (beginner's guide)
  4. **Advanced Considerations**: Genetics, health, legal aspects
  5. **Conclusion**: Summary and further resources
- For each section:
  1. Synthesize information from 2+ sources
  2. Write in clear, accessible language (general audience)
  3. Use inline citations `[1]`, `[2]` to attribute claims
  4. Build citation list mapping [N] → source_id → URL
- Maintain narrative flow (avoid list-like structure)
- Include practical examples and analogies
- Generate markdown with proper heading hierarchy:
  ```markdown
  # How to Do Bird Breeding
  
  ## Introduction
  [Content with citations][1][2]
  
  ## Breeding Biology
  [Content with citations][3][4]
  
  ## Practical Steps
  1. Step one [5]
  2. Step two [6]
  3. Step three [7]
  
  ## Advanced Considerations
  [Content with citations][8]
  
  ## References
  [1] Source Title - URL
  [2] Source Title - URL
  ...
  ```

**Context Input**:
- Source index (JSON, ~2-3K tokens)
- Topic and outline structure
- Tone guidance (informative, accessible)

**Success Criteria**:
- Content length: 2000-4000 words
- All claims have citations [N]
- No orphaned citations (all [N] have matching references)
- Sections flow logically
- Markdown is valid and properly formatted

**Citation Rules**:
- [N] = numeric reference to source list
- Each unique claim needs a citation
- Multiple citations per sentence is OK [1][2]
- Reference list at end with full URLs
- No fabricated citations

**Output Format**:
- Markdown string with full content + reference list
- Structure validated before output

---

## Agent: PDF Document Formatting
**Purpose**: Transform markdown content into professional PDF  
**Scope**: Layout, typography, formatting  
**Tools**: PDF library (reportlab), markdown parser  

**Instructions**:
- Receive markdown content from Synthesis agent
- Parse markdown structure (headings, lists, paragraphs)
- Generate PDF with:
  1. **Title Page**:
     - Title: "How to Do Bird Breeding" (extract from H1)
     - Subtitle: "A Research-Based Guide"
     - Date: Today's date
     - Source count: "Based on X authoritative sources"
  2. **Table of Contents**:
     - Auto-generated from H2 headings
     - Includes page numbers
  3. **Content**:
     - Convert markdown to styled text
     - H2 as section headings (14pt, bold, spacing)
     - H3 as subsection headings (12pt, bold)
     - Body text (11pt, justified, 1.5 line spacing)
     - Numbered lists with proper indentation
     - Citations in blue (e.g., [1]) 
  4. **References**:
     - "References" heading
     - Each reference as: [N] Title - URL (hyperlinked)
     - References sorted by number
  5. **Metadata**:
     - PDF Title: "How to Do Bird Breeding"
     - PDF Author: "Research Harness"
     - PDF Creation Date: timestamp
     - PDF Subject: "Research document"

**Formatting Rules**:
- Font: Calibri or Georgia (serif for professional look)
- Page Size: US Letter (8.5" × 11")
- Margins: 1" all sides
- Colors: Black text on white, blue for links
- Header: Simple page header with document title (optional)
- Footer: Page number, generation date

**Context Input**:
- Markdown content (~4-6K tokens)
- Styling configuration (professional / academic / simple)
- Topic and metadata

**Success Criteria**:
- PDF file generates without errors
- All markdown structure preserved (headings, lists)
- Page count ≥ 3 (title, TOC, content, references)
- Table of contents is accurate
- References are hyperlinked
- File size < 5MB
- No formatting errors or misaligned text

**Output**:
- PDF file (report.pdf) saved to output/
- File metadata includes generation date and source count
- Filesize and page count logged

---

## Agent: Orchestrator (Pipeline Coordinator)
**Purpose**: Manage pipeline flow and error handling  
**Scope**: Entire pipeline coordination  

**Instructions**:
1. **Initialization**:
   - Receive topic: "how to do bird breeding"
   - Validate topic is suitable for research
   - Prepare pipeline configuration

2. **Phase 1**: Spawn Source Discovery
   - Pass topic query
   - Wait for source index
   - Validate source index completeness
   - Log: "Phase 1 complete: 5 sources discovered"

3. **Phase 2**: Spawn Synthesis Agent
   - Pass source index
   - Wait for markdown content
   - Validate citations are complete
   - Log: "Phase 2 complete: 3500-word synthesis generated"

4. **Phase 3**: Spawn Document Agent
   - Pass markdown content
   - Wait for PDF file
   - Validate PDF integrity
   - Log: "Phase 3 complete: 6-page PDF generated"

5. **Error Handling**:
   - If source discovery fails: Use default/fallback sources
   - If synthesis fails: Output markdown as text
   - If PDF generation fails: Output markdown with note
   - All errors logged with recovery action

6. **Output**:
   - Save final PDF to output/report.pdf
   - Save source index to artifacts/sources.json
   - Save markdown draft to artifacts/draft.md
   - Save execution log to artifacts/execution_log.json

7. **Post-Execution**:
   - Verify all deliverables present
   - Generate execution summary
   - Provide next-steps guidance

**Context Input**:
- Pipeline configuration (topic, constraints)
- State management across phases

**Success Criteria**:
- All three phases complete
- Final PDF file exists and is valid
- All artifacts saved
- Execution log shows all phases

---

## Context Handoff Protocol

### Phase 1 → Phase 2 Handoff
```
Source Discovery returns:
{
  "query": "...",
  "sources": [
    {
      "source_id": "src_001",
      "title": "...",
      "url": "...",
      "sections": [...]
    }
  ]
}

Synthesis Agent receives:
- Full source index (validated)
- Topic (from config)
- Outline structure (predefined)
```

### Phase 2 → Phase 3 Handoff
```
Synthesis Agent returns:
markdown_content = "# How to Do Bird Breeding\n\n## Introduction\n..."

Document Agent receives:
- Markdown content (validated)
- Styling config
- Metadata (title, author)
```

---

## Validation Rules

### Source Index Validation (Phase 1 Output)
- ✓ Valid JSON
- ✓ Min 3 sources
- ✓ Each source has: source_id, title, url, sections
- ✓ Each section has: section_title, summary, key_concepts
- ✓ All URLs are valid (https://)

### Markdown Content Validation (Phase 2 Output)
- ✓ Valid markdown syntax
- ✓ Has H1 title and H2 sections
- ✓ All citations [N] have matching [N] in reference list
- ✓ No orphaned citations
- ✓ Reference list is complete and accurate
- ✓ Word count 2000-4000 words

### PDF Validation (Phase 3 Output)
- ✓ Valid PDF file
- ✓ File size < 5MB
- ✓ Page count ≥ 3
- ✓ TOC is accurate
- ✓ References are hyperlinked

---

## Notes for Implementation

1. **Citation Consistency**: Ensure [N] numbering is consistent across synthesis and document phases
2. **Source Prioritization**: Lead with most relevant sources in synthesis
3. **Error Messages**: All errors include specific context (e.g., "Source src_001 missing summary")
4. **Reproducibility**: Same topic + seed should produce consistent results
5. **Performance**: Each phase should complete in <30 seconds
