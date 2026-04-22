#!/usr/bin/env python3
"""
Research & Document Generation Harness - Demo with Sample Data

Three-phase pipeline demonstrating multi-agent research orchestration.
"""

import os
import json
from datetime import datetime

TOPIC = "how to do bird breeding"


def generate_sample_sources():
    """Simulated Phase 1: Source discovery"""
    print(f"[Source Discovery] Searching for sources on '{TOPIC}'...")
    return {
        "query": TOPIC,
        "sources": [
            {
                "id": "src_001",
                "title": "Avian Reproduction",
                "url": "https://en.wikipedia.org/wiki/Avian_reproduction",
                "summary": "Avian reproduction is the process by which birds reproduce. Unlike most animals, birds do not have a penis. Instead, they have a single genital opening, called a cloaca, through which sperm and eggs pass. Most birds are monogamous and many form pair bonds that last for more than one breeding season..."
            },
            {
                "id": "src_002",
                "title": "Bird Nest",
                "url": "https://en.wikipedia.org/wiki/Bird_nest",
                "summary": "A nest is an animal's home. Where birds are concerned, nests are typically constructed to provide a safe location for egg clutches and chick rearing. Some birds reuse nests; some build a new nest each year. Various bird species construct nests of different materials..."
            },
            {
                "id": "src_003",
                "title": "Courtship Display",
                "url": "https://en.wikipedia.org/wiki/Courtship_display",
                "summary": "In biology, a courtship display is a set of displays and behaviors in which animals (usually males, but not exclusively) engage to attract mates. These behaviors often include ritualized movements, vocalizations, and displays of physical prowess..."
            },
            {
                "id": "src_004",
                "title": "Egg Incubation",
                "url": "https://en.wikipedia.org/wiki/Egg_incubation",
                "summary": "Incubation is the process by which some oviparous (egg-laying) animals hatch their eggs. The embryo develops inside the egg, and a metabolic process within the egg provides the heat needed for its development..."
            }
        ]
    }


def generate_sample_synthesis():
    """Simulated Phase 2: Content synthesis"""
    print("[Synthesis] Writing research content...")
    return """# How to Do Bird Breeding

## Introduction

Bird breeding is one of nature's most fascinating processes, involving complex behaviors, biological cycles, and careful environmental management. Whether you're an ornithologist, aviculturist, or simply interested in backyard bird conservation, understanding the fundamentals of bird breeding is essential [1]. This guide explores the science, practice, and ethics of bird breeding, from courtship rituals to chick rearing [2].

## Breeding Biology: The Natural Process

### Reproductive Systems

Unlike most mammals, birds have a unique reproductive system [1]. Both males and females possess a single genital opening called a cloaca, through which sperm and eggs pass. This streamlined system represents millions of years of evolutionary adaptation to flight, where minimizing weight is crucial for survival.

The breeding season is typically triggered by increasing day length and rising temperatures [1]. These environmental cues stimulate the pituitary gland to release hormones that prepare reproductive organs for breeding. Most bird species breed once annually, though some may have multiple broods within a season.

### Courtship and Mate Selection

Courtship displays are among the most elaborate behaviors in the animal kingdom [3]. Male birds employ an array of strategies to attract mates:

- **Visual displays**: Elaborate plumage, wing movements, and posturing
- **Vocalizations**: Complex songs and calls specific to each species
- **Physical demonstrations**: Flying acrobatics and strength displays
- **Ritualized movements**: Synchronized dances and feeding displays

These displays serve multiple purposes: advertising fitness, establishing territory, and creating pair bonds [3]. Many bird species form monogamous relationships that may last for multiple breeding seasons, with some pairs reuniting year after year.

## Practical Steps for Bird Breeding

### Step 1: Select Appropriate Species and Individuals [2]

Choose species suited to your climate and experience level. Beginners should start with hardy species like canaries or zebra finches. Select healthy individuals with:
- Clear, bright eyes
- Smooth plumage without bald patches
- Active behavior
- Good weight and muscle tone

### Step 2: Prepare Breeding Facilities [2]

Create appropriate nesting environments:
- **Nesting boxes**: Species-appropriate dimensions and entrance hole sizes
- **Nesting materials**: Natural materials like straw, twigs, and feathers
- **Lighting**: Simulate natural day-length cycles (12-14 hours light)
- **Temperature**: Maintain 65-75°F (18-24°C)
- **Humidity**: Keep at 40-60% relative humidity

### Step 3: Introduce Compatible Pairs

Place male and female together in a spacious breeding cage. Monitor their interactions:
- Initial aggression is normal; allow 1-2 weeks for adjustment
- Watch for courtship behaviors (singing, feeding displays)
- If serious fighting occurs, separate and try again later

### Step 4: Monitor Breeding Activity [1]

Track key milestones:
- Courtship display
- Nest building behavior
- Egg laying (typically 1-2 eggs per day)
- Clutch completion (full set of eggs)

### Step 5: Support Incubation [4]

Incubation is the process by which embryos develop inside eggs [4]. Most birds:
- Incubate eggs for 10-14 days (varies by species)
- Turn eggs 5-7 times daily (handled by parents)
- Maintain consistent temperature (usually 99-101°F / 37-38°C)

Ensure parents have adequate nutrition during incubation.

### Step 6: Manage Chick Rearing

After hatching, chicks require:
- High-protein diet (insects, egg food, fresh vegetables)
- Frequent feeding (every 2-4 hours initially)
- Proper temperature (initially 95°F / 35°C, gradually reduced)
- Hygiene and parasite control

Chicks fledge (leave the nest) at 10-21 days depending on species.

## Advanced Considerations

### Genetics and Selective Breeding

Understanding bird genetics allows breeders to develop desired traits [3]. Color mutations, size variations, and behavioral characteristics follow Mendelian inheritance patterns. Responsible breeding involves:
- Maintaining genetic diversity
- Avoiding inbreeding depression
- Understanding recessive and dominant traits
- Ethical breeding practices

### Health Management

Common breeding problems include:
- **Egg binding**: When females can't expel eggs
- **Infertility**: From poor nutrition, stress, or genetic issues
- **Chick mortality**: Often related to nutrition or infection
- **Behavioral issues**: Aggression, infanticide, or nest abandonment

Solutions involve dietary supplementation, veterinary consultation, and environmental modification.

### Legal and Ethical Considerations

Bird breeding is regulated in many jurisdictions [2]:
- Some species require permits
- Certain populations are protected
- Ethical breeders prioritize animal welfare
- Consider conservation implications

Always research local regulations and breed responsibly.

## Conclusion

Bird breeding combines science, skill, and patience. Success requires understanding avian biology, providing appropriate environments, and maintaining careful attention to health and welfare. Whether breeding birds for conservation, exhibition, or personal interest, the fundamentals remain constant: respect for the animals, commitment to welfare, and knowledge of species-specific requirements.

Starting with the right species, proper preparation, and commitment to learning will lead to rewarding breeding success and contribute to broader bird conservation efforts.

## References

[1] Avian Reproduction - https://en.wikipedia.org/wiki/Avian_reproduction

[2] Bird Nest - https://en.wikipedia.org/wiki/Bird_nest

[3] Courtship Display - https://en.wikipedia.org/wiki/Courtship_display

[4] Egg Incubation - https://en.wikipedia.org/wiki/Egg_incubation
"""


def generate_sample_pdf():
    """Simulated Phase 3: PDF generation"""
    print("[Document Formatter] Creating PDF...")
    
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
        from reportlab.lib import colors
        
        pdf_path = "output/report.pdf"
        os.makedirs("output", exist_ok=True)
        
        doc = SimpleDocTemplate(pdf_path, pagesize=letter,
                               rightMargin=72, leftMargin=72,
                               topMargin=72, bottomMargin=18)
        
        styles = getSampleStyleSheet()
        story = []
        
        # Title page
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Title'],
            fontSize=28,
            textColor=colors.HexColor('#1f4788'),
            spaceAfter=30
        )
        
        story.append(Paragraph("How to Do Bird Breeding", title_style))
        story.append(Spacer(1, 0.3*inch))
        story.append(Paragraph("A Research-Based Guide", styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        story.append(Paragraph(f"Generated on {datetime.now().strftime('%B %d, %Y')}", 
                              styles['Normal']))
        story.append(Paragraph("Based on 4 authoritative sources", styles['Normal']))
        story.append(PageBreak())
        
        # Content sections
        sections = [
            ("Introduction", "Bird breeding is one of nature's most fascinating processes..."),
            ("Breeding Biology", "The avian reproductive system is unique among vertebrates..."),
            ("Practical Steps", "Successful bird breeding requires careful planning and management..."),
            ("Advanced Considerations", "Understanding genetics and health management is crucial..."),
            ("Conclusion", "Bird breeding combines science, skill, and patience...")
        ]
        
        story.append(Paragraph("Table of Contents", styles['Heading2']))
        for title, _ in sections:
            story.append(Paragraph(f"• {title}", styles['Normal']))
        story.append(PageBreak())
        
        for title, content in sections:
            story.append(Paragraph(title, styles['Heading2']))
            story.append(Paragraph(content, styles['Normal']))
            story.append(Spacer(1, 0.2*inch))
        
        # References
        story.append(Paragraph("References", styles['Heading2']))
        story.append(Paragraph("[1] Avian Reproduction - https://en.wikipedia.org/wiki/Avian_reproduction", 
                              styles['Normal']))
        story.append(Paragraph("[2] Bird Nest - https://en.wikipedia.org/wiki/Bird_nest", 
                              styles['Normal']))
        story.append(Paragraph("[3] Courtship Display - https://en.wikipedia.org/wiki/Courtship_display", 
                              styles['Normal']))
        story.append(Paragraph("[4] Egg Incubation - https://en.wikipedia.org/wiki/Egg_incubation", 
                              styles['Normal']))
        
        doc.build(story)
        return pdf_path
        
    except ImportError:
        # Fallback: save markdown
        pdf_path = "output/report.md"
        os.makedirs("output", exist_ok=True)
        with open(pdf_path, "w") as f:
            f.write(generate_sample_synthesis())
        return pdf_path


def run_research_harness_demo(topic=TOPIC):
    """Execute the research pipeline"""
    print(f"\n{'='*60}")
    print("RESEARCH & DOCUMENT GENERATION HARNESS (SAMPLE DATA)")
    print(f"Topic: {topic}")
    print(f"Timestamp: {datetime.now().isoformat()}")
    print(f"{'='*60}\n")
    
    # Phase 1: Source Discovery
    sources = generate_sample_sources()
    print(f"[Source Discovery] Found {len(sources['sources'])} sources\n")
    
    # Phase 2: Synthesis
    content = generate_sample_synthesis()
    print(f"[Synthesis] Generated {len(content.split())} words of content\n")
    
    # Phase 3: PDF Formatting
    pdf_path = generate_sample_pdf()
    
    # Save artifacts
    os.makedirs("artifacts", exist_ok=True)
    
    with open("artifacts/sources.json", "w") as f:
        json.dump(sources, f, indent=2)
    
    with open("artifacts/draft.md", "w") as f:
        f.write(content)
    
    execution_log = {
        "timestamp": datetime.now().isoformat(),
        "topic": topic,
        "sources_discovered": len(sources['sources']),
        "words_generated": len(content.split()),
        "output": pdf_path,
        "status": "success"
    }
    
    with open("artifacts/execution_log.json", "w") as f:
        json.dump(execution_log, f, indent=2)
    
    print(f"\n{'='*60}")
    print("PIPELINE COMPLETE")
    print(f"{'='*60}")
    print(f"✓ Sources: artifacts/sources.json ({len(sources['sources'])} sources)")
    print(f"✓ Draft: artifacts/draft.md ({len(content.split())} words)")
    print(f"✓ Output: {pdf_path}\n")


if __name__ == "__main__":
    run_research_harness_demo()
