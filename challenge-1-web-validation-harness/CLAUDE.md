# Web Validation Harness - Orchestration Layer

## System Architecture

This harness validates `https://tessier.ai` through decomposed agent responsibilities:

1. **Orchestrator Agent** — Main coordinator, responsible for:
   - Initial site crawl and page discovery
   - Spawning specialized validation subagents
   - Collecting results and generating final report
   - Context refresh management

2. **Link Validator Agent** — Validates all links on discovered pages:
   - Internal link integrity
   - External link accessibility
   - Redirect chain analysis
   - HTTP status codes

3. **SEO Analyzer Agent** — Evaluates search engine optimization:
   - Meta tags (title, description, og:*)
   - Heading hierarchy (H1, H2, H3)
   - Image alt text coverage
   - Structured data (JSON-LD)
   - Sitemap presence

4. **Accessibility Auditor Agent** — Checks accessibility standards:
   - WCAG 2.1 AA compliance
   - Semantic HTML structure
   - ARIA attributes
   - Color contrast
   - Keyboard navigation

5. **Performance Analyzer Agent** — Assesses performance metrics:
   - Page load time
   - Core Web Vitals (LCP, FID, CLS)
   - Asset optimization
   - Response times

## Context Management Strategy

- **Orchestrator**: Full site context (URLs, page structure)
- **Link Validator**: Receives page URLs + link inventory
- **SEO Analyzer**: Receives page content + URL context
- **Accessibility Auditor**: Receives HTML structure + form elements
- **Performance Analyzer**: Receives asset manifest + load time data

Each agent operates on focused inputs to avoid context bloat. Large results are summarized before handoff to next phase.

## Orchestration Flow

1. Orchestrator crawls site and builds page inventory
2. Orchestrator spawns subagents in parallel:
   - Link Validator processes all discovered links
   - SEO Analyzer evaluates each page
   - Accessibility Auditor checks interactive elements
   - Performance Analyzer profiles key pages
3. Subagents report findings with severity levels
4. Orchestrator synthesizes findings into unified report
5. Report includes recommendations and severity distribution

## Tool Configuration

- **Playwright MCP**: Browser automation for rendering and accessibility testing
- **HTTP Client**: Direct link validation and status checking
- **DOM Parser**: Extract structure, links, and metadata
- **BeautifulSoup**: Parse and analyze HTML content

## Quality Gates

- Link validation: Red flag if >5% broken links
- SEO: Warning if critical meta tags missing
- Accessibility: Error if WCAG AA violations exceed threshold
- Performance: Warning if LCP > 4.5s or CLS > 0.25

## Context Refresh Rules

- Orchestrator context reset after collecting each subagent result
- Subagents get fresh context if task-specific data exceeds 60K tokens
- Summary generation occurs before final report creation
