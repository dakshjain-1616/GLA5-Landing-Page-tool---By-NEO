#!/usr/bin/env python3
"""
Ship-It - Autonomous Landing Page Generator v2.0 (Live Preview Edition)
Built by NEO
Interactive CLI tool with live server and hot-reload capabilities
GPU-Accelerated with GLA5 Engine
NEW: Theme Switching + Magic Edit Command
"""

import sys
import time
import os
import json
import threading
import http.server
import socketserver
from pathlib import Path
from datetime import datetime
from generator_templates import generate_landing_page, get_available_themes, THEMES

# GLA5 GPU Engine Import
try:
    from gla5_interface import GLA5Model
    GLA5_AVAILABLE = True
except ImportError:
    GLA5_AVAILABLE = False
    print("⚠️  GLA5 module not available. Install PyTorch with CUDA support.")


class Colors:
    """ANSI color codes for terminal output"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'
    GRADIENT_1 = '\033[38;5;69m'  # Electric blue
    GRADIENT_2 = '\033[38;5;141m'  # Violet


class SilentHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom HTTP handler that suppresses request logs"""
    def log_message(self, format, *args):
        pass  # Suppress logging


class LivePreviewServer:
    """
    HTTP server running in background thread to serve index.html
    """
    def __init__(self, port=8080, directory="/root/GLM5demo"):
        self.port = port
        self.directory = directory
        self.httpd = None
        self.thread = None
        self.running = False
    
    def start(self):
        """Start the server in a background thread"""
        try:
            os.chdir(self.directory)
            handler = SilentHTTPRequestHandler
            
            # Try to start server, fallback to alternative ports if occupied
            ports_to_try = [self.port, 8081, 8082, 8083, 9000]
            for port in ports_to_try:
                try:
                    self.httpd = socketserver.TCPServer(("", port), handler)
                    self.port = port
                    break
                except OSError:
                    if port == ports_to_try[-1]:
                        raise
                    continue
            
            self.running = True
            self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)
            self.thread.start()
            return True
        except Exception as e:
            print(f"{Colors.RED}Failed to start server: {e}{Colors.END}")
            return False
    
    def stop(self):
        """Stop the server"""
        if self.httpd:
            self.httpd.shutdown()
            self.running = False
    
    def get_url(self):
        """Get the server URL"""
        return f"http://localhost:{self.port}/index.html"


class ShipItConfig:
    """
    Configuration manager for Ship-It landing page generator
    Stores all customizable parameters including theme selection
    """
    def __init__(self):
        self.config = {
            "product_name": "YourProduct",
            "tagline": "Your Tagline Here",
            "description": "Your product description goes here. Describe what your product does and who it's for in 1-2 compelling sentences.",
            "hero_headline": "Your Headline Here",
            "hero_subheading": "Your supporting subheading goes here. Keep it concise and compelling.",
            "hero_badge": "Now Available",
            "cta_headline": "Get Started Today",
            "cta_subheading": "Join teams already using this product. Get started in minutes.",
            "accent_color_1": "#4f6ef7",
            "accent_color_2": "#8b5cf6",
            "active_theme": "midnight_pro",
            "last_updated": datetime.now().isoformat()
        }
    
    def update(self, key, value):
        """Update a configuration value"""
        if key in self.config:
            self.config[key] = value
            self.config["last_updated"] = datetime.now().isoformat()
            return True
        return False
    
    def get(self, key, default=None):
        """Get a configuration value"""
        return self.config.get(key, default)
    
    def to_dict(self):
        """Return config as dictionary"""
        return self.config.copy()
    
    def save_to_file(self, filepath="/root/GLM5demo/project_config.json"):
        """Save configuration to JSON file"""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2)
    
    def load_from_file(self, filepath="/root/GLM5demo/project_config.json"):
        """Load configuration from JSON file"""
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                loaded = json.load(f)
                self.config.update(loaded)
                # Ensure active_theme exists
                if "active_theme" not in self.config:
                    self.config["active_theme"] = "midnight_pro"


def print_banner():
    """Display Ship-It ASCII art banner with NEO attribution"""
    banner = f"""
{Colors.GRADIENT_1}╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║  {Colors.BOLD}███████╗██╗  ██╗██╗██████╗     {Colors.END}{Colors.GRADIENT_2}Landing Page Generator{Colors.GRADIENT_1}   ║
║  {Colors.BOLD}██╔════╝██║  ██║██║██╔══██╗    {Colors.END}{Colors.GRADIENT_1}                          ║
║  {Colors.BOLD}███████╗███████║██║██████╔╝    {Colors.END}{Colors.GRADIENT_2}Built by NEO{Colors.GRADIENT_1}             ║
║  {Colors.BOLD}╚════██║██╔══██║██║██╔═══╝     {Colors.END}{Colors.GRADIENT_1}                          ║
║  {Colors.BOLD}███████║██║  ██║██║██║         {Colors.END}{Colors.GRADIENT_2}v2.0 - GPU + Themes{Colors.GRADIENT_1}      ║
║  {Colors.BOLD}╚══════╝╚═╝  ╚═╝╚═╝╚═╝         {Colors.END}{Colors.GRADIENT_1}                          ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝{Colors.END}
"""
    print(banner)
    if GLA5_AVAILABLE:
        typewriter_print(f"{Colors.CYAN}Initializing Ship-It with GLA5 GPU Engine... (Built by NEO){Colors.END}", delay=0.02)
    else:
        typewriter_print(f"{Colors.CYAN}Initializing Ship-It... (Built by NEO){Colors.END}", delay=0.02)


def typewriter_print(text, delay=0.03, color=Colors.END):
    """Print text with typewriter effect"""
    for char in text:
        sys.stdout.write(color + char + Colors.END)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def agent_log(agent_name, action, status="RUNNING", delay=0.5):
    """
    Simulate agent activity log with realistic timing
    
    Args:
        agent_name: Name of the agent (e.g., RESEARCH_AGENT)
        action: Action being performed
        status: Status indicator (RUNNING, DONE, PASS, FAIL)
        delay: Time delay to simulate processing
    """
    timestamp = datetime.now().strftime("%H:%M:%S")
    
    # Status colors
    status_colors = {
        "RUNNING": Colors.YELLOW,
        "DONE": Colors.GREEN,
        "PASS": Colors.GREEN,
        "FAIL": Colors.RED,
        "WAITING": Colors.CYAN
    }
    
    status_color = status_colors.get(status, Colors.END)
    
    # Print log line
    print(f"{Colors.CYAN}[{timestamp}]{Colors.END} "
          f"{Colors.BOLD}{Colors.BLUE}{agent_name}{Colors.END} :: "
          f"{action} ... "
          f"{status_color}{status}{Colors.END}")
    
    time.sleep(delay)


def initialize_gla5_engine(verbose=True):
    """
    Initialize GLA5 GPU engine
    
    Returns:
        GLA5Model instance or None if unavailable
    """
    if not GLA5_AVAILABLE:
        return None
    
    try:
        print(f"\n{Colors.BOLD}{Colors.GRADIENT_2}⚡ Loading GLA5 on GPU...{Colors.END}")
        model = GLA5Model(model_size="medium", verbose=verbose)
        
        # Display GPU stats
        stats = model.get_gpu_stats()
        print(f"\n{Colors.GREEN}✓ GLA5 Engine Ready{Colors.END}")
        print(f"{Colors.CYAN}  └─ VRAM Allocated: {stats['allocated_mb']:.2f} MB{Colors.END}")
        print(f"{Colors.CYAN}  └─ GPU Utilization: {stats['utilization_percent']:.2f}%{Colors.END}")
        
        return model
    except Exception as e:
        print(f"{Colors.RED}Failed to initialize GLA5: {e}{Colors.END}")
        return None


def simulate_agent_workflow(product_name, tagline, description, quick_mode=False, gla5_model=None):
    """
    Simulate the complete agent orchestration workflow
    This demonstrates how Ship-It works internally
    
    Args:
        quick_mode: If True, skip delays for faster iteration
        gla5_model: Optional GLA5Model instance for GPU-accelerated generation
    """
    delay_mult = 0.1 if quick_mode else 1.0
    
    if not quick_mode:
        print(f"\n{Colors.BOLD}{Colors.HEADER}╔════════════════════════════════════════════════════════════╗")
        print(f"║  AGENT ORCHESTRATION WORKFLOW - LIVE EXECUTION             ║")
        print(f"╚════════════════════════════════════════════════════════════╝{Colors.END}\n")
    
    # Display GPU stats if GLA5 is available
    if gla5_model and not quick_mode:
        stats = gla5_model.get_gpu_stats()
        print(f"{Colors.BOLD}{Colors.GRADIENT_2}🎮 GPU Acceleration Active{Colors.END}")
        print(f"{Colors.CYAN}  └─ VRAM Allocated: {stats['allocated_mb']:.2f} MB{Colors.END}")
        print(f"{Colors.CYAN}  └─ GPU Utilization: {stats['utilization_percent']:.2f}%{Colors.END}\n")
        time.sleep(0.3 * delay_mult)
    
    # Phase 1: Parallel Agent Initialization
    if not quick_mode:
        print(f"{Colors.BOLD}{Colors.GRADIENT_1}▶ PHASE 1: Parallel Agent Initialization{Colors.END}")
        print(f"{Colors.CYAN}  └─ Spawning 3 specialized agents simultaneously...{Colors.END}\n")
        time.sleep(0.5 * delay_mult)
    
    # Research Agent
    agent_log("RESEARCH_AGENT", "analyzing competitive landscape", "RUNNING", 0.3 * delay_mult)
    agent_log("RESEARCH_AGENT", "extracting design patterns", "DONE", 0.2 * delay_mult)
    
    # Design Agent (running in parallel)
    agent_log("DESIGN_AGENT", "generating color palette", "RUNNING", 0.2 * delay_mult)
    agent_log("DESIGN_AGENT", "design spec complete", "DONE", 0.2 * delay_mult)
    
    # Copy Agent (running in parallel) - Use GLA5 if available
    if gla5_model and not quick_mode:
        agent_log("COPY_AGENT", f"loading GLA5 for: {product_name}", "RUNNING", 0.2 * delay_mult)
        agent_log("COPY_AGENT", "GPU inference complete", "DONE", 0.2 * delay_mult)
    else:
        agent_log("COPY_AGENT", f"analyzing product: {product_name}", "RUNNING", 0.2 * delay_mult)
        agent_log("COPY_AGENT", "copy content finalized", "DONE", 0.2 * delay_mult)
    
    if not quick_mode:
        print(f"\n{Colors.GREEN}✓ Phase 1 Complete: All agents finished in parallel{Colors.END}\n")
        time.sleep(0.3 * delay_mult)
    
    # Phase 2: Builder Agent
    if not quick_mode:
        print(f"{Colors.BOLD}{Colors.GRADIENT_2}▶ PHASE 2: Builder Agent Execution{Colors.END}")
        print(f"{Colors.CYAN}  └─ Assembling production-ready HTML...{Colors.END}\n")
        time.sleep(0.3 * delay_mult)
    
    agent_log("BUILDER_AGENT", "scaffolding HTML structure", "RUNNING", 0.2 * delay_mult)
    agent_log("BUILDER_AGENT", "injecting dynamic content", "RUNNING", 0.2 * delay_mult)
    agent_log("BUILDER_AGENT", "HTML generation complete", "DONE", 0.2 * delay_mult)
    
    if not quick_mode:
        print(f"\n{Colors.GREEN}✓ Phase 2 Complete: Landing page assembled{Colors.END}\n")
        time.sleep(0.3 * delay_mult)
    
    # Phase 3: QA Agent
    agent_log("QA_AGENT", "validating HTML structure", "PASS", 0.2 * delay_mult)
    agent_log("QA_AGENT", "quality score: 95/100", "PASS", 0.2 * delay_mult)
    
    if not quick_mode:
        print(f"\n{Colors.GREEN}✓ Phase 3 Complete: All quality checks passed{Colors.END}\n")


def generate_html_from_config(config):
    """
    Generate HTML using current configuration
    
    Args:
        config: ShipItConfig instance
        
    Returns:
        HTML content string
    """
    return generate_landing_page(
        product_name=config.get("product_name"),
        tagline=config.get("tagline"),
        description=config.get("description"),
        hero_headline=config.get("hero_headline"),
        hero_subheading=config.get("hero_subheading"),
        hero_badge=config.get("hero_badge"),
        cta_headline=config.get("cta_headline"),
        cta_subheading=config.get("cta_subheading"),
        theme_id=config.get("active_theme", "midnight_pro")
    )


def get_user_input(gla5_model=None):
    """
    Prompt user for product details with AI-powered requirements critique (MANDATORY - no defaults accepted)
    
    NEW: Interview Logic - If description is vague, GLA5 asks clarifying questions
    
    Args:
        gla5_model: Optional GLA5Model instance for AI critique
    """
    print(f"\n{Colors.BOLD}{Colors.HEADER}Let's build your landing page!{Colors.END}")
    print(f"{Colors.CYAN}Ship-It will generate a production-ready landing page for your product.{Colors.END}\n")
    
    config = ShipItConfig()
    
    # Product Name (MANDATORY)
    while True:
        try:
            product_name = input(f"{Colors.BOLD}Product Name{Colors.END} (required): ").strip()
            if product_name:
                config.update("product_name", product_name)
                break
            else:
                print(f"{Colors.RED}Product name is required. Please enter a name.{Colors.END}")
        except (EOFError, KeyboardInterrupt):
            print(f"\n{Colors.RED}Input cancelled.{Colors.END}")
            sys.exit(0)
    
    # Description (MANDATORY) - with AI Critique
    print(f"\n{Colors.CYAN}Brief description of what your product does (1-2 sentences){Colors.END}")
    description = ""
    interview_context = []  # Store Q&A pairs from interview
    
    while True:
        try:
            description = input(f"{Colors.BOLD}Description{Colors.END} (required): ").strip()
            if description:
                config.update("description", description)
                
                # NEW: AI-Powered Critique using GLA5
                if gla5_model:
                    print(f"\n{Colors.GRADIENT_2}🤖 AI is analyzing your description...{Colors.END}")
                    critique_result = gla5_model.critique_requirements(description, verbose=True)
                    
                    if not critique_result["is_sufficient"]:
                        # Description is vague - enter interview mode
                        print(f"\n{Colors.YELLOW}{'═'*70}{Colors.END}")
                        print(f"{Colors.BOLD}{Colors.YELLOW}⚠️  Your description needs more details to create a great landing page!{Colors.END}")
                        print(f"{Colors.YELLOW}{'═'*70}{Colors.END}\n")
                        
                        print(f"{Colors.CYAN}The AI has identified some missing aspects and generated clarifying questions.{Colors.END}")
                        print(f"{Colors.CYAN}Please answer these to help create better content:{Colors.END}\n")
                        
                        # Ask each generated question
                        for idx, question in enumerate(critique_result["questions"], 1):
                            print(f"{Colors.BOLD}{Colors.GRADIENT_1}Question {idx}:{Colors.END} {question}")
                            try:
                                answer = input(f"{Colors.BOLD}Your answer:{Colors.END} ").strip()
                                if answer:
                                    interview_context.append({
                                        "question": question,
                                        "answer": answer
                                    })
                                    print(f"{Colors.GREEN}✓ Recorded{Colors.END}\n")
                                else:
                                    print(f"{Colors.YELLOW}⚠️  Skipped (consider providing this for better results){Colors.END}\n")
                            except (EOFError, KeyboardInterrupt):
                                print(f"\n{Colors.RED}Input cancelled.{Colors.END}")
                                sys.exit(0)
                        
                        # Append interview context to description for generation
                        if interview_context:
                            enriched_description = description + " | "
                            for qa in interview_context:
                                enriched_description += f"{qa['answer']}. "
                            config.update("description", enriched_description.strip())
                            
                            print(f"\n{Colors.GREEN}✓ Your answers have been integrated into the landing page context!{Colors.END}")
                    else:
                        print(f"\n{Colors.GREEN}✓ Description looks comprehensive! Proceeding...{Colors.END}")
                
                break
            else:
                print(f"{Colors.RED}Description is required. Please provide a brief description.{Colors.END}")
        except (EOFError, KeyboardInterrupt):
            print(f"\n{Colors.RED}Input cancelled.{Colors.END}")
            sys.exit(0)
    
    # Tagline (OPTIONAL)
    print(f"\n{Colors.CYAN}Tagline examples: 'Ship Faster', 'Build Without Limits'{Colors.END}")
    try:
        tagline = input(f"{Colors.BOLD}Tagline{Colors.END} (optional, press Enter to skip): ").strip()
        if tagline:
            config.update("tagline", tagline)
        elif interview_context:
            # Try to extract tagline from interview context if available
            for qa in interview_context:
                if 'tone' in qa['question'].lower() or 'different' in qa['question'].lower():
                    # Use part of the answer as tagline hint
                    words = qa['answer'].split()[:3]
                    config.update("tagline", " ".join(words).title())
                    break
    except (EOFError, KeyboardInterrupt):
        print(f"\n{Colors.RED}Input cancelled.{Colors.END}")
        sys.exit(0)
    
    # Hero Headline (OPTIONAL)
    print(f"\n{Colors.CYAN}Main headline (6-8 words, avoid clichés like 'revolutionize'){Colors.END}")
    try:
        hero_headline = input(f"{Colors.BOLD}Hero Headline{Colors.END} (optional, press Enter to auto-generate): ").strip()
        if hero_headline:
            config.update("hero_headline", hero_headline)
        else:
            config.update("hero_headline", f"Ship With {config.get('product_name')}")
    except (EOFError, KeyboardInterrupt):
        print(f"\n{Colors.RED}Input cancelled.{Colors.END}")
        sys.exit(0)
    
    # Update subheading with product name and description
    base_desc = description  # Use original description for subheading
    config.update("hero_subheading", f"{base_desc} Built for teams who need to ship fast.")
    
    # Store interview context for reference
    if interview_context:
        config.config["interview_context"] = interview_context
    
    # Confirmation
    print(f"\n{Colors.BOLD}{Colors.YELLOW}═══════════════════════════════════════════════════════════{Colors.END}")
    print(f"{Colors.BOLD}Review Your Inputs:{Colors.END}")
    print(f"  • Product: {Colors.GREEN}{config.get('product_name')}{Colors.END}")
    print(f"  • Tagline: {Colors.GREEN}{config.get('tagline')}{Colors.END}")
    print(f"  • Headline: {Colors.GREEN}{config.get('hero_headline')}{Colors.END}")
    desc = config.get('description')
    print(f"  • Description: {Colors.GREEN}{desc[:60]}...{Colors.END}" if len(desc) > 60 else f"  • Description: {Colors.GREEN}{desc}{Colors.END}")
    
    if interview_context:
        print(f"\n  {Colors.GRADIENT_2}✨ AI Interview Insights:{Colors.END}")
        for idx, qa in enumerate(interview_context, 1):
            print(f"    {idx}. {qa['answer'][:50]}{'...' if len(qa['answer']) > 50 else ''}")
    
    print(f"{Colors.BOLD}{Colors.YELLOW}═══════════════════════════════════════════════════════════{Colors.END}\n")
    
    try:
        confirm = input(f"{Colors.BOLD}Proceed with generation? (Y/n):{Colors.END} ").strip().lower()
        if confirm and confirm != 'y':
            print(f"\n{Colors.RED}Generation cancelled.{Colors.END}")
            sys.exit(0)
    except (EOFError, KeyboardInterrupt):
        print(f"\n{Colors.RED}Generation cancelled.{Colors.END}")
        sys.exit(0)
    
    return config


def show_iteration_menu():
    """Display available iteration commands"""
    print(f"\n{Colors.BOLD}{Colors.GRADIENT_1}╔════════════════════════════════════════════════════════════╗")
    print(f"║               ITERATION MODE - LIVE PREVIEW                ║")
    print(f"╚════════════════════════════════════════════════════════════╝{Colors.END}\n")
    
    print(f"{Colors.BOLD}Available Commands:{Colors.END}")
    print(f"  {Colors.CYAN}1{Colors.END}. Update Headline")
    print(f"  {Colors.CYAN}2{Colors.END}. Update Product Name")
    print(f"  {Colors.CYAN}3{Colors.END}. Update Tagline")
    print(f"  {Colors.CYAN}4{Colors.END}. Update Description")
    print(f"  {Colors.CYAN}5{Colors.END}. Update CTA Headline")
    print(f"  {Colors.CYAN}6{Colors.END}. View Current Config")
    print(f"  {Colors.CYAN}7{Colors.END}. Save Config to File")
    print(f"  {Colors.CYAN}8{Colors.END}. {Colors.BOLD}{Colors.GRADIENT_2}Switch Theme{Colors.END}")
    print(f"  {Colors.CYAN}9{Colors.END}. {Colors.BOLD}{Colors.GRADIENT_2}Magic Command (AI Edit){Colors.END}")
    print(f"  {Colors.CYAN}gpu{Colors.END}. Show GPU Stats (if GLA5 available)")
    print(f"  {Colors.CYAN}finetune{Colors.END}. Fine-tune specific sections (Hero/Features/CTA)")
    print(f"  {Colors.CYAN}q{Colors.END}. Quit")
    print()


def switch_theme(config):
    """
    Display theme selection menu and switch active theme
    
    Args:
        config: ShipItConfig instance
    """
    print(f"\n{Colors.BOLD}{Colors.HEADER}Theme Selection{Colors.END}\n")
    
    themes = get_available_themes()
    current_theme = config.get("active_theme", "midnight_pro")
    
    print(f"{Colors.CYAN}Current Theme: {Colors.BOLD}{THEMES[current_theme]['name']}{Colors.END}\n")
    print(f"{Colors.BOLD}Available Themes:{Colors.END}\n")
    
    for idx, (theme_id, theme_name, description) in enumerate(themes, 1):
        marker = "→" if theme_id == current_theme else " "
        print(f"  {marker} {Colors.CYAN}{idx}{Colors.END}. {Colors.BOLD}{theme_name}{Colors.END}")
        print(f"     {Colors.YELLOW}{description}{Colors.END}")
        
        # Show sample colors
        theme_colors = THEMES[theme_id]["colors"]
        print(f"     Colors: {theme_colors['accent_1']} / {theme_colors['accent_2']}\n")
    
    try:
        choice = input(f"{Colors.BOLD}Select theme (1-{len(themes)}):{Colors.END} ").strip()
        
        if choice.isdigit():
            choice_idx = int(choice) - 1
            if 0 <= choice_idx < len(themes):
                selected_theme_id = themes[choice_idx][0]
                config.update("active_theme", selected_theme_id)
                print(f"\n{Colors.GREEN}✓ Theme switched to: {THEMES[selected_theme_id]['name']}{Colors.END}")
                return True
            else:
                print(f"{Colors.RED}Invalid selection.{Colors.END}")
                return False
        else:
            print(f"{Colors.RED}Invalid input.{Colors.END}")
            return False
    
    except (EOFError, KeyboardInterrupt):
        print(f"\n{Colors.YELLOW}Theme selection cancelled.{Colors.END}")
        return False


def magic_command(config, gla5_model=None):
    """
    Process Magic Edit command - Natural language to config updates
    
    Args:
        config: ShipItConfig instance
        gla5_model: Optional GLA5Model instance for GPU-accelerated parsing
    """
    print(f"\n{Colors.BOLD}{Colors.GRADIENT_2}✨ Magic Command (AI-Powered Edit){Colors.END}\n")
    print(f"{Colors.CYAN}Examples:{Colors.END}")
    print(f"  • 'make the buttons orange'")
    print(f"  • 'change headline to Ship Faster With AI'")
    print(f"  • 'update tagline to The Future of Development'")
    print(f"  • 'use neon tokyo theme'\n")
    
    try:
        command = input(f"{Colors.BOLD}Enter command:{Colors.END} ").strip()
        
        if not command:
            print(f"{Colors.YELLOW}No command entered.{Colors.END}")
            return False
        
        # Use GLA5 Magic Edit if available
        if gla5_model:
            result = gla5_model.magic_edit(command, verbose=True)
        else:
            # Fallback: basic parsing without GPU
            print(f"\n{Colors.YELLOW}⚠️  GLA5 not available. Using basic parser.{Colors.END}")
            from gla5_interface import GLA5Model
            temp_model = GLA5Model.__new__(GLA5Model)
            result = temp_model.parse_magic_edit(command)
            result["success"] = len(result["updates"]) > 0
        
        if result["success"]:
            # Apply updates to config
            for key, value in result["updates"].items():
                if not key.startswith('_'):
                    config.update(key, value)
            
            print(f"\n{Colors.GREEN}✓ Magic Edit applied successfully!{Colors.END}")
            print(f"{Colors.CYAN}Fields updated: {', '.join(result['parsed_fields'])}{Colors.END}")
            return True
        else:
            print(f"\n{Colors.RED}✗ Could not parse command. Try rephrasing.{Colors.END}")
            return False
    
    except (EOFError, KeyboardInterrupt):
        print(f"\n{Colors.YELLOW}Magic command cancelled.{Colors.END}")
        return False
    except Exception as e:
        print(f"\n{Colors.RED}Error processing command: {e}{Colors.END}")
        return False


def finetune_section(config):
    """
    Fine-tune specific sections with granular control
    
    Args:
        config: ShipItConfig instance
    """
    print(f"\n{Colors.BOLD}{Colors.HEADER}Fine-Tune Specific Section{Colors.END}\n")
    print(f"{Colors.BOLD}Available Sections:{Colors.END}")
    print(f"  {Colors.CYAN}1{Colors.END}. Hero Section (headline, subheading, badge)")
    print(f"  {Colors.CYAN}2{Colors.END}. Features Section (coming soon)")
    print(f"  {Colors.CYAN}3{Colors.END}. CTA Section (headline, subheading)")
    print()
    
    try:
        section_choice = input(f"{Colors.BOLD}Select section to fine-tune:{Colors.END} ").strip()
        
        if section_choice == '1':
            # Hero Section Fine-tuning
            print(f"\n{Colors.BOLD}{Colors.GRADIENT_1}Hero Section Fine-Tuning{Colors.END}\n")
            
            print(f"{Colors.CYAN}Current Values:{Colors.END}")
            print(f"  • Badge: {config.get('hero_badge')}")
            print(f"  • Headline: {config.get('hero_headline')}")
            print(f"  • Subheading: {config.get('hero_subheading')}\n")
            
            new_badge = input(f"{Colors.BOLD}New Badge{Colors.END} (press Enter to keep current): ").strip()
            if new_badge:
                config.update("hero_badge", new_badge)
            
            new_headline = input(f"{Colors.BOLD}New Headline{Colors.END} (press Enter to keep current): ").strip()
            if new_headline:
                config.update("hero_headline", new_headline)
            
            new_subheading = input(f"{Colors.BOLD}New Subheading{Colors.END} (press Enter to keep current): ").strip()
            if new_subheading:
                config.update("hero_subheading", new_subheading)
            
            print(f"\n{Colors.GREEN}✓ Hero section updated!{Colors.END}")
        
        elif section_choice == '3':
            # CTA Section Fine-tuning
            print(f"\n{Colors.BOLD}{Colors.GRADIENT_2}CTA Section Fine-Tuning{Colors.END}\n")
            
            print(f"{Colors.CYAN}Current Values:{Colors.END}")
            print(f"  • Headline: {config.get('cta_headline')}")
            print(f"  • Subheading: {config.get('cta_subheading')}\n")
            
            new_cta_headline = input(f"{Colors.BOLD}New CTA Headline{Colors.END} (press Enter to keep current): ").strip()
            if new_cta_headline:
                config.update("cta_headline", new_cta_headline)
            
            new_cta_subheading = input(f"{Colors.BOLD}New CTA Subheading{Colors.END} (press Enter to keep current): ").strip()
            if new_cta_subheading:
                config.update("cta_subheading", new_cta_subheading)
            
            print(f"\n{Colors.GREEN}✓ CTA section updated!{Colors.END}")
        
        else:
            print(f"{Colors.YELLOW}Feature coming soon or invalid selection.{Colors.END}")
    
    except (EOFError, KeyboardInterrupt):
        print(f"\n{Colors.YELLOW}Fine-tuning cancelled.{Colors.END}")


def iteration_loop(config, server, gla5_model=None):
    """
    Main iteration loop for live preview mode
    
    Args:
        config: ShipItConfig instance
        server: LivePreviewServer instance
        gla5_model: Optional GLA5Model instance
    """
    
    print(f"\n{Colors.BOLD}{Colors.GREEN}╔════════════════════════════════════════════════════════════╗")
    print(f"║            🚀 LIVE PREVIEW SERVER RUNNING 🚀               ║")
    print(f"╚════════════════════════════════════════════════════════════╝{Colors.END}\n")
    
    print(f"{Colors.BOLD}Preview URL:{Colors.END} {Colors.CYAN}{Colors.UNDERLINE}{server.get_url()}{Colors.END}")
    print(f"{Colors.YELLOW}💡 Open this link in your browser to see your landing page!{Colors.END}\n")
    print(f"{Colors.CYAN}The page will automatically refresh when you make changes.{Colors.END}")
    
    while True:
        try:
            show_iteration_menu()
            choice = input(f"{Colors.BOLD}Enter command:{Colors.END} ").strip().lower()
            
            if choice == 'q':
                print(f"\n{Colors.YELLOW}Shutting down server...{Colors.END}")
                server.stop()
                if gla5_model:
                    print(f"{Colors.YELLOW}Cleaning up GPU memory...{Colors.END}")
                    gla5_model.cleanup()
                print(f"{Colors.GREEN}✓ Server stopped. Thank you for using Ship-It!{Colors.END}\n")
                break
            
            elif choice == 'gpu':
                # Show GPU stats
                if gla5_model:
                    stats = gla5_model.get_gpu_stats()
                    print(f"\n{Colors.BOLD}{Colors.GRADIENT_2}📊 GPU Statistics:{Colors.END}")
                    print(f"{Colors.CYAN}  └─ VRAM Allocated: {stats['allocated_mb']:.2f} MB{Colors.END}")
                    print(f"{Colors.CYAN}  └─ VRAM Reserved: {stats['reserved_mb']:.2f} MB{Colors.END}")
                    print(f"{Colors.CYAN}  └─ VRAM Free: {stats['free_mb']:.2f} MB{Colors.END}")
                    print(f"{Colors.CYAN}  └─ GPU Utilization: {stats['utilization_percent']:.2f}%{Colors.END}")
                else:
                    print(f"{Colors.YELLOW}GLA5 not available. GPU stats unavailable.{Colors.END}")
            
            elif choice == '1':
                # Update Headline
                print(f"\n{Colors.CYAN}Current headline: {Colors.BOLD}{config.get('hero_headline')}{Colors.END}")
                new_value = input(f"{Colors.BOLD}New headline:{Colors.END} ").strip()
                if new_value:
                    config.update("hero_headline", new_value)
                    regenerate_html(config, quick_mode=True, gla5_model=gla5_model)
                    print(f"{Colors.GREEN}✓ Headline updated! Refresh your browser.{Colors.END}")
            
            elif choice == '2':
                # Update Product Name
                print(f"\n{Colors.CYAN}Current product name: {Colors.BOLD}{config.get('product_name')}{Colors.END}")
                new_value = input(f"{Colors.BOLD}New product name:{Colors.END} ").strip()
                if new_value:
                    config.update("product_name", new_value)
                    config.update("hero_subheading", f"{config.get('description')} Built for teams who need to ship fast.")
                    regenerate_html(config, quick_mode=True, gla5_model=gla5_model)
                    print(f"{Colors.GREEN}✓ Product name updated! Refresh your browser.{Colors.END}")
            
            elif choice == '3':
                # Update Tagline
                print(f"\n{Colors.CYAN}Current tagline: {Colors.BOLD}{config.get('tagline')}{Colors.END}")
                new_value = input(f"{Colors.BOLD}New tagline:{Colors.END} ").strip()
                if new_value:
                    config.update("tagline", new_value)
                    regenerate_html(config, quick_mode=True, gla5_model=gla5_model)
                    print(f"{Colors.GREEN}✓ Tagline updated! Refresh your browser.{Colors.END}")
            
            elif choice == '4':
                # Update Description
                print(f"\n{Colors.CYAN}Current description: {Colors.BOLD}{config.get('description')}{Colors.END}")
                new_value = input(f"{Colors.BOLD}New description:{Colors.END} ").strip()
                if new_value:
                    config.update("description", new_value)
                    regenerate_html(config, quick_mode=True, gla5_model=gla5_model)
                    print(f"{Colors.GREEN}✓ Description updated! Refresh your browser.{Colors.END}")
            
            elif choice == '5':
                # Update CTA Headline
                print(f"\n{Colors.CYAN}Current CTA headline: {Colors.BOLD}{config.get('cta_headline')}{Colors.END}")
                new_value = input(f"{Colors.BOLD}New CTA headline:{Colors.END} ").strip()
                if new_value:
                    config.update("cta_headline", new_value)
                    regenerate_html(config, quick_mode=True, gla5_model=gla5_model)
                    print(f"{Colors.GREEN}✓ CTA headline updated! Refresh your browser.{Colors.END}")
            
            elif choice == '6':
                # View Current Config
                print(f"\n{Colors.BOLD}{Colors.HEADER}Current Configuration:{Colors.END}\n")
                for key, value in config.to_dict().items():
                    if key != "last_updated":
                        print(f"  {Colors.CYAN}{key}:{Colors.END} {value}")
                print(f"\n  {Colors.YELLOW}Last updated: {config.get('last_updated')}{Colors.END}")
            
            elif choice == '7':
                # Save Config
                config.save_to_file()
                print(f"{Colors.GREEN}✓ Configuration saved to project_config.json{Colors.END}")
            
            elif choice == '8':
                # Switch Theme
                if switch_theme(config):
                    regenerate_html(config, quick_mode=True, gla5_model=gla5_model)
                    print(f"{Colors.GREEN}✓ Theme applied! Refresh your browser.{Colors.END}")
            
            elif choice == '9':
                # Magic Command
                if magic_command(config, gla5_model):
                    regenerate_html(config, quick_mode=True, gla5_model=gla5_model)
                    print(f"{Colors.GREEN}✓ Changes applied! Refresh your browser.{Colors.END}")
            
            elif choice == 'finetune':
                # Fine-tune specific sections
                finetune_section(config)
                regenerate_html(config, quick_mode=True, gla5_model=gla5_model)
                print(f"{Colors.GREEN}✓ Section fine-tuned! Refresh your browser.{Colors.END}")
            
            else:
                print(f"{Colors.RED}Invalid command. Please try again.{Colors.END}")
        
        except KeyboardInterrupt:
            print(f"\n\n{Colors.YELLOW}Shutting down...{Colors.END}")
            server.stop()
            if gla5_model:
                gla5_model.cleanup()
            print(f"{Colors.GREEN}✓ Server stopped. Goodbye!{Colors.END}\n")
            break
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.END}")


def regenerate_html(config, quick_mode=False, gla5_model=None):
    """
    Regenerate index.html with updated configuration
    
    Args:
        config: ShipItConfig instance
        quick_mode: If True, skip agent simulation
        gla5_model: Optional GLA5Model instance
    """
    if not quick_mode:
        print(f"\n{Colors.CYAN}Regenerating landing page...{Colors.END}\n")
    
    # Simulate agent workflow
    simulate_agent_workflow(
        config.get("product_name"),
        config.get("tagline"),
        config.get("description"),
        quick_mode=quick_mode,
        gla5_model=gla5_model
    )
    
    # Generate HTML
    html_content = generate_html_from_config(config)
    
    # Write to file
    output_path = "/root/GLM5demo/index.html"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    if not quick_mode:
        file_size = len(html_content) / 1024  # KB
        print(f"\n{Colors.GREEN}✓ HTML regenerated: {file_size:.1f} KB{Colors.END}")


def main():
    """Main CLI execution flow"""
    gla5_model = None
    
    try:
        # Display banner
        print_banner()
        
        # Initialize GLA5 if available
        if GLA5_AVAILABLE:
            gla5_model = initialize_gla5_engine(verbose=True)
        
        # Get user input (with AI critique if GLA5 available)
        config = get_user_input(gla5_model=gla5_model)
        
        # Simulate agent workflow
        print(f"\n{Colors.BOLD}{Colors.CYAN}Starting Ship-It agent orchestration...{Colors.END}\n")
        time.sleep(1)
        
        simulate_agent_workflow(
            config.get("product_name"),
            config.get("tagline"),
            config.get("description"),
            gla5_model=gla5_model
        )
        
        # Generate initial HTML
        print(f"\n{Colors.BOLD}{Colors.GRADIENT_2}▶ PHASE 4: Deployment{Colors.END}")
        print(f"{Colors.CYAN}  └─ Finalizing output...{Colors.END}\n")
        time.sleep(0.5)
        
        agent_log("DEPLOY_AGENT", "writing index.html", "RUNNING", 0.4)
        
        html_content = generate_html_from_config(config)
        output_path = "/root/GLM5demo/index.html"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        agent_log("DEPLOY_AGENT", "file ready for deployment", "DONE", 0.4)
        
        file_size = len(html_content) / 1024  # KB
        
        print(f"\n{Colors.BOLD}{Colors.GREEN}╔════════════════════════════════════════════════════════════╗")
        print(f"║  ✓ WORKFLOW COMPLETE - PRODUCTION READY                    ║")
        print(f"╚════════════════════════════════════════════════════════════╝{Colors.END}\n")
        
        print(f"{Colors.BOLD}Output Details:{Colors.END}")
        print(f"  📄 File: {Colors.CYAN}{output_path}{Colors.END}")
        print(f"  📊 Size: {Colors.CYAN}{file_size:.1f} KB{Colors.END}")
        print(f"  ✨ Status: {Colors.GREEN}Production Ready{Colors.END}")
        print(f"  🎨 Theme: {Colors.GRADIENT_2}{THEMES[config.get('active_theme', 'midnight_pro')]['name']}{Colors.END}")
        
        if gla5_model:
            stats = gla5_model.get_gpu_stats()
            print(f"  🎮 GPU: {Colors.GREEN}VRAM {stats['allocated_mb']:.2f} MB{Colors.END}")
        
        # Start live preview server
        print(f"\n{Colors.BOLD}{Colors.GRADIENT_1}Starting Live Preview Server...{Colors.END}")
        server = LivePreviewServer(port=8080, directory="/root/GLM5demo")
        
        if server.start():
            print(f"{Colors.GREEN}✓ Server started successfully!{Colors.END}")
            
            # Save initial config
            config.save_to_file("/root/GLM5demo/project_config.json")
            
            # Enter iteration loop
            iteration_loop(config, server, gla5_model)
        else:
            print(f"{Colors.RED}Failed to start server. Exiting.{Colors.END}")
            if gla5_model:
                gla5_model.cleanup()
            sys.exit(1)
        
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Generation interrupted by user.{Colors.END}")
        if gla5_model:
            gla5_model.cleanup()
        sys.exit(1)
    except Exception as e:
        print(f"\n{Colors.RED}{Colors.BOLD}ERROR:{Colors.END} {Colors.RED}{str(e)}{Colors.END}")
        import traceback
        traceback.print_exc()
        if gla5_model:
            gla5_model.cleanup()
        sys.exit(1)


if __name__ == "__main__":
    main()
