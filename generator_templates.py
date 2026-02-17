"""
NEO Landing Page Template Engine v2.0
Provides reusable HTML template with dynamic content injection and theming support
"""

# ===== THEME DEFINITIONS =====
THEMES = {
    "midnight_pro": {
        "name": "Midnight Pro",
        "description": "Classic dark theme with electric blue and violet accents",
        "colors": {
            "bg_primary": "#0a0a0f",
            "bg_secondary": "#131318",
            "accent_1": "#4f6ef7",
            "accent_2": "#8b5cf6",
            "text_primary": "#f0f0f0",
            "text_secondary": "#9ca3af",
            "card_bg": "rgba(255,255,255,0.04)",
            "card_border": "rgba(255,255,255,0.08)",
            "card_border_hover": "rgba(79,110,247,0.3)",
            "card_shadow_hover": "rgba(79,110,247,0.3)",
            "gradient": "linear-gradient(135deg, #4f6ef7, #8b5cf6)",
            "badge_bg": "rgba(79,110,247,0.1)",
            "badge_border": "rgba(79,110,247,0.3)",
            "badge_text": "#4f6ef7",
            "terminal_bg": "rgba(0,0,0,0.6)",
            "terminal_text": "#27c93f"
        }
    },
    "neon_tokyo": {
        "name": "Neon Tokyo",
        "description": "Vibrant cyberpunk theme with hot pink and cyan",
        "colors": {
            "bg_primary": "#0d0221",
            "bg_secondary": "#1a0a3e",
            "accent_1": "#ff006e",
            "accent_2": "#00d9ff",
            "text_primary": "#ffffff",
            "text_secondary": "#b8b8ff",
            "card_bg": "rgba(255,0,110,0.05)",
            "card_border": "rgba(255,0,110,0.15)",
            "card_border_hover": "rgba(255,0,110,0.5)",
            "card_shadow_hover": "rgba(255,0,110,0.4)",
            "gradient": "linear-gradient(135deg, #ff006e, #00d9ff)",
            "badge_bg": "rgba(255,0,110,0.15)",
            "badge_border": "rgba(255,0,110,0.4)",
            "badge_text": "#ff006e",
            "terminal_bg": "rgba(26,10,62,0.8)",
            "terminal_text": "#00d9ff"
        }
    },
    "swiss_minimal": {
        "name": "Swiss Minimal",
        "description": "Clean, minimalist theme with subtle grays and green accent",
        "colors": {
            "bg_primary": "#fafafa",
            "bg_secondary": "#f0f0f0",
            "accent_1": "#2e7d32",
            "accent_2": "#1b5e20",
            "text_primary": "#212121",
            "text_secondary": "#616161",
            "card_bg": "rgba(0,0,0,0.02)",
            "card_border": "rgba(0,0,0,0.08)",
            "card_border_hover": "rgba(46,125,50,0.3)",
            "card_shadow_hover": "rgba(46,125,50,0.2)",
            "gradient": "linear-gradient(135deg, #2e7d32, #1b5e20)",
            "badge_bg": "rgba(46,125,50,0.08)",
            "badge_border": "rgba(46,125,50,0.25)",
            "badge_text": "#2e7d32",
            "terminal_bg": "rgba(33,33,33,0.95)",
            "terminal_text": "#2e7d32"
        }
    }
}

def get_available_themes():
    """
    Return list of available theme names and descriptions
    
    Returns:
        List of tuples: [(theme_id, theme_name, description), ...]
    """
    return [(key, theme["name"], theme["description"]) for key, theme in THEMES.items()]


def get_theme_css_variables(theme_id="midnight_pro"):
    """
    Generate CSS custom property declarations for a theme
    
    Args:
        theme_id: Theme identifier (midnight_pro, neon_tokyo, swiss_minimal)
    
    Returns:
        CSS string with :root custom properties
    """
    theme = THEMES.get(theme_id, THEMES["midnight_pro"])
    colors = theme["colors"]
    
    css_vars = f"""        :root {{
            /* Theme: {theme["name"]} */
            --bg-primary: {colors["bg_primary"]};
            --bg-secondary: {colors["bg_secondary"]};
            --accent-1: {colors["accent_1"]};
            --accent-2: {colors["accent_2"]};
            --text-primary: {colors["text_primary"]};
            --text-secondary: {colors["text_secondary"]};
            --card-bg: {colors["card_bg"]};
            --card-border: {colors["card_border"]};
            --card-border-hover: {colors["card_border_hover"]};
            --card-shadow-hover: {colors["card_shadow_hover"]};
            --gradient: {colors["gradient"]};
            --badge-bg: {colors["badge_bg"]};
            --badge-border: {colors["badge_border"]};
            --badge-text: {colors["badge_text"]};
            --terminal-bg: {colors["terminal_bg"]};
            --terminal-text: {colors["terminal_text"]};
        }}"""
    
    return css_vars


def generate_landing_page(
    product_name="NEO",
    tagline="The AI Agent That Ships",
    description="NEO is an autonomous AI agent platform for startups that replaces entire workflows (research, code, deploy) with a single prompt.",
    hero_headline="Ship Products While You Sleep",
    hero_subheading="NEO orchestrates autonomous AI agents that replace your entire workflow—from market research to production deployment. One prompt. Zero manual work.",
    hero_badge="Now in Beta — Join 500+ teams",
    social_proof_companies=None,
    nav_links=None,
    features=None,
    how_it_works_steps=None,
    terminal_logs=None,
    cta_headline="Start Shipping Today",
    cta_subheading="Join 500+ technical teams building with autonomous AI agents. Deploy your first workflow in under 5 minutes.",
    cta_footer="No credit card. No setup. Just ship.",
    theme_id="midnight_pro"
):
    """
    Generate a complete landing page HTML with custom content and theming.
    
    Args:
        product_name: Company/product name (displayed in nav and title)
        tagline: Short tagline for meta description
        description: Full product description
        hero_headline: Main headline on hero section
        hero_subheading: Supporting text under headline
        hero_badge: Badge text above headline
        social_proof_companies: List of company names (default: 6 tech companies)
        nav_links: List of nav items (default: How It Works, Features, Pricing, Docs)
        features: List of dicts with 'emoji', 'title', 'description' (default: 6 features)
        how_it_works_steps: List of dicts with 'number', 'title', 'description' (default: 3 steps)
        terminal_logs: List of log strings (default: 12 agent logs)
        cta_headline: Call-to-action headline
        cta_subheading: CTA supporting text
        cta_footer: Small text below CTA button
        theme_id: Theme identifier (midnight_pro, neon_tokyo, swiss_minimal)
    
    Returns:
        Complete HTML string ready to save as index.html
    """
    
    # Set defaults if not provided
    if social_proof_companies is None:
        social_proof_companies = [
            "Axiom Labs", "Particle Systems", "Flux Dynamics",
            "Meridian AI", "Cascade Tech", "Vertex Studio"
        ]
    
    if nav_links is None:
        nav_links = ["How It Works", "Features", "Pricing", "Docs"]
    
    if features is None:
        features = [
            {
                "emoji": "🎭",
                "title": "Multi-Agent Orchestration",
                "description": "Coordinate specialized agents with distinct roles. Research agents feed builders, QA agents validate outputs, deploy agents ship to production."
            },
            {
                "emoji": "⚡",
                "title": "Parallel Execution",
                "description": "Work that takes teams days happens in minutes. Independent tasks run simultaneously with automatic dependency resolution."
            },
            {
                "emoji": "🔧",
                "title": "Tool Use & Integration",
                "description": "Agents call APIs, query databases, manipulate files, and execute code. Full access to your stack without middleware."
            },
            {
                "emoji": "🧠",
                "title": "Persistent Memory",
                "description": "Context survives across sessions. Agents remember project decisions, coding patterns, and infrastructure configs."
            },
            {
                "emoji": "🔄",
                "title": "Self-Healing Workflows",
                "description": "Errors trigger diagnostic agents. Failed deployments auto-rollback. Flaky tests get rerun with adjusted parameters."
            },
            {
                "emoji": "🚀",
                "title": "One-Click Deploy",
                "description": "From prompt to production URL in one flow. Agents handle Docker builds, cloud provisioning, and DNS configuration."
            }
        ]
    
    if how_it_works_steps is None:
        how_it_works_steps = [
            {
                "number": "01",
                "title": "Describe Your Goal",
                "description": "Write a single prompt describing what you want to build, research, or deploy."
            },
            {
                "number": "02",
                "title": "Agents Execute in Parallel",
                "description": f"{product_name} spins up specialized agents that work simultaneously—research, code, test, and deploy."
            },
            {
                "number": "03",
                "title": "Get Production Results",
                "description": "Receive working code, deployed APIs, complete analysis—ready to use, not placeholder demos."
            }
        ]
    
    if terminal_logs is None:
        terminal_logs = [
            "[14:22:31] RESEARCH_AGENT :: scraping competitor pricing pages ... DONE",
            "[14:22:33] RESEARCH_AGENT :: analyzing 47 data points ... DONE",
            "[14:22:35] DESIGN_AGENT :: generating color palette ... DONE",
            "[14:22:36] COPY_AGENT :: writing hero section ... DONE",
            "[14:22:38] BUILDER_AGENT :: scaffolding HTML structure ... DONE",
            "[14:22:41] BUILDER_AGENT :: implementing animations ... DONE",
            "[14:22:44] BUILDER_AGENT :: adding responsive styles ... DONE",
            "[14:22:46] QA_AGENT :: validating accessibility ... DONE",
            "[14:22:48] QA_AGENT :: checking cross-browser compat ... DONE",
            "[14:22:50] QA_AGENT :: performance audit score: 98 ... PASS",
            "[14:22:52] DEPLOY_AGENT :: building production bundle ... DONE",
            "[14:22:55] DEPLOY_AGENT :: site live at neo-demo.app ... DONE"
        ]
    
    # Generate CSS variables for selected theme
    theme_css_vars = get_theme_css_variables(theme_id)
    
    # Generate nav links HTML
    nav_links_html = ""
    for link in nav_links:
        href = f"#{link.lower().replace(' ', '-')}"
        nav_links_html += f'                <li><a href="{href}" class="nav-link">{link}</a></li>\n'
    
    # Generate features HTML
    features_html = ""
    for feature in features:
        features_html += f'''                <div class="feature-card">
                    <div class="feature-emoji">{feature["emoji"]}</div>
                    <h3 class="feature-title">{feature["title"]}</h3>
                    <p class="feature-description">{feature["description"]}</p>
                </div>
'''
    
    # Generate how it works steps HTML
    steps_html = ""
    for step in how_it_works_steps:
        steps_html += f'''                <div class="step-card">
                    <div class="step-number">{step["number"]}</div>
                    <h3 class="step-title">{step["title"]}</h3>
                    <p class="step-description">{step["description"]}</p>
                </div>
'''
    
    # Generate companies HTML
    companies_html = ""
    for company in social_proof_companies:
        companies_html += f'                <div class="company-name">{company}</div>\n'
    
    # Generate terminal logs JavaScript array
    terminal_logs_js = ",\n            ".join([f'"{log}"' for log in terminal_logs])
    
    # Format social proof line
    social_proof_line = f"Trusted by teams at {', '.join(social_proof_companies[:3])}"
    
    # Generate complete HTML
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{product_name} – {tagline}</title>
    <meta name="description" content="{description}">
    
    <style>
        /* ===== FONT IMPORTS ===== */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap');
        
        /* ===== CSS CUSTOM PROPERTIES (THEME VARIABLES) ===== */
{theme_css_vars}
        
        /* ===== CSS RESET & BASE ===== */
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        html {{
            scroll-behavior: smooth;
        }}
        
        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background-color: var(--bg-primary);
            color: var(--text-primary);
            line-height: 1.6;
            overflow-x: hidden;
        }}
        
        /* ===== UTILITY CLASSES ===== */
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 24px;
        }}
        
        .gradient-text {{
            background: var(--gradient);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}
        
        .glass-card {{
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            border: 1px solid var(--card-border);
            border-radius: 16px;
            padding: 32px;
            transition: all 0.3s ease-out;
        }}
        
        .glass-card:hover {{
            transform: translateY(-6px);
            border-color: var(--card-border-hover);
            box-shadow: 0 0 20px var(--card-shadow-hover);
        }}
        
        /* ===== NAVIGATION ===== */
        nav {{
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            z-index: 1000;
            background: rgba(10, 10, 15, 0.8);
            backdrop-filter: blur(12px);
            border-bottom: 1px solid var(--card-border);
        }}
        
        .nav-container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px 24px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        
        .nav-logo {{
            font-size: 24px;
            font-weight: 900;
            background: var(--gradient);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            text-decoration: none;
        }}
        
        .nav-links {{
            display: flex;
            gap: 32px;
            align-items: center;
            list-style: none;
        }}
        
        .nav-links a {{
            color: var(--text-secondary);
            text-decoration: none;
            font-size: 15px;
            font-weight: 500;
            transition: color 0.3s ease;
            position: relative;
        }}
        
        .nav-links a:hover,
        .nav-links a.active {{
            color: var(--text-primary);
        }}
        
        .nav-links a.active::after {{
            content: '';
            position: absolute;
            bottom: -4px;
            left: 0;
            right: 0;
            height: 2px;
            background: var(--gradient);
        }}
        
        .nav-cta {{
            background: var(--gradient);
            color: #ffffff;
            padding: 10px 20px;
            border-radius: 8px;
            text-decoration: none;
            font-weight: 600;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }}
        
        .nav-cta:hover {{
            transform: translateY(-2px);
            box-shadow: 0 8px 20px var(--card-shadow-hover);
        }}
        
        .hamburger {{
            display: none;
            flex-direction: column;
            gap: 4px;
            cursor: pointer;
            padding: 8px;
        }}
        
        .hamburger span {{
            width: 24px;
            height: 2px;
            background: var(--text-primary);
            transition: all 0.3s ease;
        }}
        
        #menu-toggle {{
            display: none;
        }}
        
        /* ===== HERO SECTION ===== */
        .hero {{
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding-top: 100px;
            position: relative;
            overflow: hidden;
        }}
        
        .hero-content {{
            text-align: center;
            max-width: 900px;
            margin: 0 auto;
        }}
        
        .hero-badge {{
            display: inline-block;
            background: var(--badge-bg);
            border: 1px solid var(--badge-border);
            color: var(--badge-text);
            padding: 8px 16px;
            border-radius: 24px;
            font-size: 14px;
            font-weight: 500;
            margin-bottom: 32px;
        }}
        
        .hero h1 {{
            font-size: clamp(48px, 7vw, 96px);
            font-weight: 900;
            line-height: 1.05;
            margin-bottom: 24px;
            letter-spacing: -0.02em;
        }}
        
        .hero h1 .word {{
            display: inline-block;
            opacity: 0;
            transform: translateY(30px);
            animation: fadeUpWord 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        }}
        
        @keyframes fadeUpWord {{
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}
        
        .hero-subheading {{
            font-size: clamp(16px, 1.5vw, 20px);
            color: var(--text-secondary);
            line-height: 1.6;
            margin-bottom: 40px;
            max-width: 700px;
            margin-left: auto;
            margin-right: auto;
        }}
        
        .hero-cta {{
            display: flex;
            gap: 16px;
            justify-content: center;
            flex-wrap: wrap;
            margin-bottom: 48px;
        }}
        
        .btn-primary {{
            background: var(--gradient);
            color: #ffffff;
            padding: 16px 32px;
            border-radius: 12px;
            text-decoration: none;
            font-weight: 600;
            font-size: 16px;
            transition: all 0.3s ease;
            border: none;
            cursor: pointer;
        }}
        
        .btn-primary:hover {{
            transform: translateY(-3px);
            box-shadow: 0 12px 32px var(--card-shadow-hover);
        }}
        
        .btn-secondary {{
            background: transparent;
            color: var(--text-primary);
            padding: 16px 32px;
            border-radius: 12px;
            text-decoration: none;
            font-weight: 600;
            font-size: 16px;
            border: 1px solid var(--card-border);
            transition: all 0.3s ease;
            cursor: pointer;
        }}
        
        .btn-secondary:hover {{
            border-color: var(--card-border-hover);
            background: var(--card-bg);
        }}
        
        .hero-social-proof {{
            font-size: 14px;
            color: var(--text-secondary);
        }}
        
        /* ===== SECTION COMMON STYLES ===== */
        section {{
            padding: 120px 0;
        }}
        
        .section-title {{
            font-size: clamp(32px, 4vw, 52px);
            font-weight: 800;
            text-align: center;
            margin-bottom: 64px;
        }}
        
        .scroll-reveal {{
            opacity: 0;
            transform: translateY(30px);
            transition: all 0.8s ease-out;
        }}
        
        .scroll-reveal.revealed {{
            opacity: 1;
            transform: translateY(0);
        }}
        
        /* ===== HOW IT WORKS SECTION ===== */
        .how-it-works-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 32px;
        }}
        
        .step-card {{
            text-align: center;
        }}
        
        .step-number {{
            font-size: 48px;
            font-weight: 900;
            background: var(--gradient);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 16px;
        }}
        
        .step-title {{
            font-size: 24px;
            font-weight: 700;
            margin-bottom: 12px;
        }}
        
        .step-description {{
            color: var(--text-secondary);
            font-size: 16px;
            line-height: 1.6;
        }}
        
        /* ===== FEATURES SECTION ===== */
        .features-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 24px;
        }}
        
        .feature-card {{
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            border: 1px solid var(--card-border);
            border-radius: 16px;
            padding: 32px;
            transition: all 0.3s ease-out;
        }}
        
        .feature-card:hover {{
            transform: translateY(-6px);
            border-color: var(--card-border-hover);
            box-shadow: 0 0 20px var(--card-shadow-hover);
        }}
        
        .feature-emoji {{
            font-size: 48px;
            margin-bottom: 16px;
        }}
        
        .feature-title {{
            font-size: 20px;
            font-weight: 700;
            margin-bottom: 12px;
        }}
        
        .feature-description {{
            color: var(--text-secondary);
            font-size: 15px;
            line-height: 1.6;
        }}
        
        /* ===== TERMINAL SECTION ===== */
        .terminal-container {{
            max-width: 900px;
            margin: 0 auto;
            background: var(--terminal-bg);
            border: 1px solid var(--card-border);
            border-radius: 12px;
            overflow: hidden;
        }}
        
        .terminal-header {{
            background: var(--card-bg);
            padding: 12px 16px;
            display: flex;
            gap: 8px;
            align-items: center;
            border-bottom: 1px solid var(--card-border);
        }}
        
        .terminal-dot {{
            width: 12px;
            height: 12px;
            border-radius: 50%;
        }}
        
        .terminal-dot.red {{ background: #ff5f56; }}
        .terminal-dot.yellow {{ background: #ffbd2e; }}
        .terminal-dot.green {{ background: #27c93f; }}
        
        .terminal-body {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 14px;
            padding: 24px;
            min-height: 360px;
            color: var(--terminal-text);
        }}
        
        .terminal-line {{
            margin-bottom: 4px;
            opacity: 0;
            animation: fadeInLine 0.3s ease-out forwards;
        }}
        
        @keyframes fadeInLine {{
            to {{ opacity: 1; }}
        }}
        
        .terminal-cursor {{
            display: inline-block;
            width: 8px;
            height: 16px;
            background: var(--terminal-text);
            margin-left: 4px;
            animation: blink 1s step-end infinite;
        }}
        
        @keyframes blink {{
            0%, 50% {{ opacity: 1; }}
            51%, 100% {{ opacity: 0; }}
        }}
        
        /* ===== SOCIAL PROOF SECTION ===== */
        .social-proof {{
            padding: 80px 0;
            background: var(--card-bg);
        }}
        
        .companies-grid {{
            display: grid;
            grid-template-columns: repeat(6, 1fr);
            gap: 32px;
            align-items: center;
            text-align: center;
        }}
        
        .company-name {{
            font-size: 16px;
            font-weight: 600;
            color: var(--text-secondary);
            transition: color 0.3s ease;
        }}
        
        .company-name:hover {{
            color: var(--text-primary);
        }}
        
        /* ===== CTA SECTION ===== */
        .cta-section {{
            text-align: center;
            padding: 120px 0;
        }}
        
        .cta-title {{
            font-size: clamp(36px, 5vw, 64px);
            font-weight: 900;
            margin-bottom: 24px;
        }}
        
        .cta-subheading {{
            font-size: 18px;
            color: var(--text-secondary);
            margin-bottom: 40px;
            max-width: 600px;
            margin-left: auto;
            margin-right: auto;
        }}
        
        .cta-footer {{
            margin-top: 24px;
            font-size: 14px;
            color: var(--text-secondary);
        }}
        
        /* ===== RESPONSIVE DESIGN ===== */
        @media (max-width: 1024px) {{
            .features-grid {{
                grid-template-columns: repeat(2, 1fr);
            }}
            
            .companies-grid {{
                grid-template-columns: repeat(3, 1fr);
            }}
        }}
        
        @media (max-width: 768px) {{
            section {{
                padding: 80px 0;
            }}
            
            .nav-links {{
                position: fixed;
                top: 70px;
                left: 0;
                right: 0;
                background: rgba(10, 10, 15, 0.98);
                backdrop-filter: blur(12px);
                flex-direction: column;
                padding: 24px;
                gap: 16px;
                border-bottom: 1px solid var(--card-border);
                transform: translateY(-100%);
                opacity: 0;
                transition: all 0.3s ease;
                pointer-events: none;
            }}
            
            #menu-toggle:checked ~ .nav-links {{
                transform: translateY(0);
                opacity: 1;
                pointer-events: all;
            }}
            
            .hamburger {{
                display: flex;
            }}
            
            #menu-toggle:checked ~ label .hamburger span:nth-child(1) {{
                transform: rotate(45deg) translate(5px, 5px);
            }}
            
            #menu-toggle:checked ~ label .hamburger span:nth-child(2) {{
                opacity: 0;
            }}
            
            #menu-toggle:checked ~ label .hamburger span:nth-child(3) {{
                transform: rotate(-45deg) translate(6px, -6px);
            }}
            
            .how-it-works-grid {{
                grid-template-columns: 1fr;
                gap: 48px;
            }}
            
            .features-grid {{
                grid-template-columns: 1fr;
            }}
            
            .companies-grid {{
                grid-template-columns: repeat(2, 1fr);
                gap: 24px;
            }}
            
            .hero-cta {{
                flex-direction: column;
                align-items: stretch;
            }}
            
            .btn-primary,
            .btn-secondary {{
                width: 100%;
                text-align: center;
            }}
        }}
        
        @media (max-width: 320px) {{
            .container {{
                padding: 0 16px;
            }}
            
            .terminal-body {{
                font-size: 12px;
                padding: 16px;
            }}
            
            .feature-card,
            .glass-card {{
                padding: 24px;
            }}
        }}
    </style>
</head>
<body>
    <!-- ===== NAVIGATION ===== -->
    <nav>
        <div class="nav-container">
            <a href="#" class="nav-logo">{product_name}</a>
            
            <input type="checkbox" id="menu-toggle">
            <label for="menu-toggle">
                <div class="hamburger">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
            </label>
            
            <ul class="nav-links">
{nav_links_html}                <li><a href="#cta" class="nav-cta">Start Building →</a></li>
            </ul>
        </div>
    </nav>

    <!-- ===== HERO SECTION ===== -->
    <section class="hero" id="hero">
        <div class="container">
            <div class="hero-content">
                <div class="hero-badge">{hero_badge}</div>
                <h1 id="hero-headline"></h1>
                <p class="hero-subheading">{hero_subheading}</p>
                <div class="hero-cta">
                    <a href="#cta" class="btn-primary">Deploy Your First Agent →</a>
                    <a href="#demo" class="btn-secondary">Watch Demo</a>
                </div>
                <p class="hero-social-proof">{social_proof_line}</p>
            </div>
        </div>
    </section>

    <!-- ===== HOW IT WORKS SECTION ===== -->
    <section id="how-it-works" class="scroll-reveal">
        <div class="container">
            <h2 class="section-title">How It Works</h2>
            <div class="how-it-works-grid">
{steps_html}            </div>
        </div>
    </section>

    <!-- ===== FEATURES SECTION ===== -->
    <section id="features" class="scroll-reveal">
        <div class="container">
            <h2 class="section-title">Built for Autonomous Execution</h2>
            <div class="features-grid">
{features_html}            </div>
        </div>
    </section>

    <!-- ===== TERMINAL SECTION ===== -->
    <section id="terminal" class="scroll-reveal">
        <div class="container">
            <h2 class="section-title">Watch Agents Work</h2>
            <div class="terminal-container">
                <div class="terminal-header">
                    <div class="terminal-dot red"></div>
                    <div class="terminal-dot yellow"></div>
                    <div class="terminal-dot green"></div>
                </div>
                <div class="terminal-body" id="terminal-output">
                    <span class="terminal-cursor"></span>
                </div>
            </div>
        </div>
    </section>

    <!-- ===== SOCIAL PROOF SECTION ===== -->
    <section class="social-proof scroll-reveal">
        <div class="container">
            <h2 class="section-title">Shipping With {product_name}</h2>
            <div class="companies-grid">
{companies_html}            </div>
        </div>
    </section>

    <!-- ===== CTA SECTION ===== -->
    <section id="cta" class="cta-section scroll-reveal">
        <div class="container">
            <h2 class="cta-title gradient-text">{cta_headline}</h2>
            <p class="cta-subheading">{cta_subheading}</p>
            <a href="#signup" class="btn-primary">Get Early Access →</a>
            <p class="cta-footer">{cta_footer}</p>
        </div>
    </section>

    <script>
        // ===== HERO HEADLINE ANIMATION =====
        const headline = "{hero_headline}";
        const headlineElement = document.getElementById('hero-headline');
        const words = headline.split(' ');
        
        words.forEach((word, index) => {{
            const span = document.createElement('span');
            span.className = 'word';
            span.textContent = word;
            span.style.animationDelay = `${{index * 0.1}}s`;
            headlineElement.appendChild(span);
            
            if (index < words.length - 1) {{
                headlineElement.appendChild(document.createTextNode(' '));
            }}
        }});

        // ===== SCROLL REVEAL ANIMATION =====
        const observerOptions = {{
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        }};

        const observer = new IntersectionObserver((entries) => {{
            entries.forEach(entry => {{
                if (entry.isIntersecting) {{
                    entry.target.classList.add('revealed');
                }}
            }});
        }}, observerOptions);

        document.querySelectorAll('.scroll-reveal').forEach(el => {{
            observer.observe(el);
        }});

        // ===== ACTIVE NAV LINK HIGHLIGHTING =====
        const sections = document.querySelectorAll('section[id]');
        const navLinks = document.querySelectorAll('.nav-link');

        function setActiveNav() {{
            let current = '';
            sections.forEach(section => {{
                const sectionTop = section.offsetTop;
                const sectionHeight = section.clientHeight;
                if (window.pageYOffset >= sectionTop - 200) {{
                    current = section.getAttribute('id');
                }}
            }});

            navLinks.forEach(link => {{
                link.classList.remove('active');
                if (link.getAttribute('href') === `#${{current}}`) {{
                    link.classList.add('active');
                }}
            }});
        }}

        window.addEventListener('scroll', setActiveNav);
        setActiveNav();

        // ===== TERMINAL TYPEWRITER EFFECT =====
        const terminalLogs = [
            {terminal_logs_js}
        ];

        const terminalOutput = document.getElementById('terminal-output');
        const cursor = terminalOutput.querySelector('.terminal-cursor');
        let currentLogIndex = 0;
        let displayedLines = [];

        function typewriterEffect() {{
            const maxLines = 12;
            
            if (displayedLines.length >= maxLines) {{
                displayedLines.shift();
                const firstLine = terminalOutput.querySelector('.terminal-line');
                if (firstLine) {{
                    firstLine.remove();
                }}
            }}

            const lineElement = document.createElement('div');
            lineElement.className = 'terminal-line';
            lineElement.textContent = terminalLogs[currentLogIndex];
            
            terminalOutput.insertBefore(lineElement, cursor);
            displayedLines.push(lineElement);

            currentLogIndex = (currentLogIndex + 1) % terminalLogs.length;
        }}

        setInterval(typewriterEffect, 800);
        typewriterEffect();

        // ===== MOBILE MENU AUTO-CLOSE =====
        const menuToggle = document.getElementById('menu-toggle');
        const navLinksAll = document.querySelectorAll('.nav-links a');

        navLinksAll.forEach(link => {{
            link.addEventListener('click', () => {{
                menuToggle.checked = false;
            }});
        }});

        // ===== SMOOTH SCROLL POLYFILL FOR OLDER BROWSERS =====
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {{
            anchor.addEventListener('click', function (e) {{
                const href = this.getAttribute('href');
                if (href === '#' || href === '#signup' || href === '#demo') return;
                
                e.preventDefault();
                const target = document.querySelector(href);
                if (target) {{
                    target.scrollIntoView({{
                        behavior: 'smooth',
                        block: 'start'
                    }});
                }}
            }});
        }});
    </script>
</body>
</html>'''
    
    return html
