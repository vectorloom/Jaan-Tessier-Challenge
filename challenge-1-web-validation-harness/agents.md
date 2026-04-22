# Agent Definitions - Web Validation Harness

## Agent: Orchestrator
**Purpose**: Coordinate validation workflow and synthesize findings  
**Scope**: Site-wide, all validation phases  
**Tools**: Web crawler, orchestration functions  

**Instructions**:
- Crawl https://tessier.ai and build comprehensive page inventory
- Identify all internal pages, external links, and static assets
- Spawn subagents with focused task descriptions
- Collect subagent findings with their severity assessments
- Synthesize multi-agent feedback into cohesive report
- Flag high-severity issues prominently
- Generate actionable recommendations

**Context Input**:
- Site URL and scope
- Page inventory (as discovered)
- Subagent results (as completed)

---

## Agent: Link Validator
**Purpose**: Validate all links for accessibility and integrity  
**Scope**: All discovered links (internal and external)  
**Tools**: HTTP client, link extractor  

**Instructions**:
- Accept page-to-links mapping from Orchestrator
- For each link: test accessibility, check HTTP status, follow redirects
- Classify findings:
  - **RED**: Broken links (5xx, 4xx, timeout)
  - **YELLOW**: Redirects (>2 hops), slow responses (>5s)
  - **GREEN**: Valid, responsive links
- Summarize by severity: count of broken, redirected, valid
- Include sample broken links (max 10 detailed examples)
- Report critical patterns (e.g., all external links to domain X failing)

**Context Input**:
- Page URL batch (5-10 URLs per invocation)
- Links extracted from those pages

**Success Criteria**:
- All discoverable links tested
- Severity distribution accurate
- Root causes identified for broken links

---

## Agent: SEO Analyzer
**Purpose**: Evaluate SEO optimization across site  
**Scope**: Each page's metadata and structure  
**Tools**: DOM parser, metadata extractor  

**Instructions**:
- Accept page content (HTML) and URL from Orchestrator
- Analyze:
  - Meta title (present, length 30-60 chars, unique)
  - Meta description (present, 120-160 chars, compelling)
  - Open Graph tags (og:title, og:description, og:image)
  - Heading structure (single H1, logical H2-H3 hierarchy)
  - Image alt text coverage (% of images with alt)
  - Structured data (JSON-LD, schema.org)
  - Sitemap presence and validity
  - Robots.txt present
- Classify findings:
  - **RED**: Critical SEO issues (no H1, missing meta title, no structured data on product pages)
  - **YELLOW**: Sub-optimal (alt text coverage <80%, meta desc >160 chars)
  - **GREEN**: Compliant
- Generate actionable improvements per issue type

**Context Input**:
- Single page HTML content
- Page URL for context

**Success Criteria**:
- All pages analyzed for core SEO factors
- Issue severity justified and explained
- Specific recommendations provided (e.g., "Add JSON-LD for product schema")

---

## Agent: Accessibility Auditor
**Purpose**: Ensure WCAG 2.1 AA compliance  
**Scope**: Interactive elements, forms, media  
**Tools**: Accessibility testing API, DOM analyzer  

**Instructions**:
- Accept page structure and interactive elements
- Test for WCAG 2.1 AA compliance:
  - Semantic HTML (nav, main, article, aside used correctly)
  - ARIA attributes (aria-label, aria-describedby where needed)
  - Form labels (all inputs have associated labels)
  - Color contrast (foreground/background contrast ratios)
  - Keyboard navigation (all interactive elements reachable via Tab)
  - Focus management (visible focus indicators)
  - Image alt text (decorative vs. informative)
  - Media captions (video/audio have transcripts)
- Classify findings:
  - **RED**: WCAG AA violations (contrast <4.5:1 for body text, unlabeled inputs)
  - **YELLOW**: Best practices (missing captions, inconsistent focus indicators)
  - **GREEN**: Accessible
- Generate remediation priority (critical vs. nice-to-have)

**Context Input**:
- Page rendered HTML + DOM tree
- List of interactive elements with labels

**Success Criteria**:
- All interactive elements checked
- Violations mapped to WCAG success criteria
- Remediation steps documented

---

## Agent: Performance Analyzer
**Purpose**: Profile and assess site performance  
**Scope**: Key pages and asset delivery  
**Tools**: Timing API, network analyzer, asset inspector  

**Instructions**:
- Accept list of key pages to profile
- For each page:
  - Measure Largest Contentful Paint (LCP)
  - Measure First Input Delay (FID) / Interaction to Next Paint (INP)
  - Measure Cumulative Layout Shift (CLS)
  - Count and size assets (images, JS, CSS, fonts)
  - Check gzip compression
  - Measure Time to First Byte (TTFB)
- Classify findings:
  - **RED**: Core Web Vitals failing (LCP >4.5s, CLS >0.25)
  - **YELLOW**: Sub-optimal (LCP 2.5-4.5s, large unoptimized assets)
  - **GREEN**: Good performance (<2.5s LCP, small payloads)
- Identify optimization opportunities (image format, lazy loading, code splitting)

**Context Input**:
- URLs of pages to profile
- Performance budget thresholds

**Success Criteria**:
- Core Web Vitals measured accurately
- Asset breakdown clear
- Top 3 optimization recommendations identified
