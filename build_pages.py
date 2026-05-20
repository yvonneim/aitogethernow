import os
import re

# 1. Fully updated layout template featuring a safe Home/Root path configuration
MASTER_NAV_HTML = """        <nav>
            <div class="logo">
                <a href="index.html" style="text-decoration: none; color: inherit; display: flex; align-items: center; gap: 12px;">
                    <span class="logo-circle">F.</span> Forward Moves
                </a>
            </div>
            
            <input type="checkbox" id="menu-toggle" class="menu-toggle" style="display: none !important;">
            
            <label for="menu-toggle" class="hamburger">
                <span></span>
                <span></span>
                <span></span>
            </label>

            <div class="nav-links">
                <a href="../index.html" style="color: #2563eb; font-weight: 800;">🏠 Home</a>
                
                <a href="comparison.html" data-page="comparison">Comparison</a>
                <a href="reskilling.html" data-page="reskilling">Reskilling</a>
                <a href="careers.html" data-page="careers">National Careers</a>
                <a href="scout.html" data-page="scout">AI Career Scout</a>
                <a href="resume.html" data-page="resume">Resume Prep</a>
                <a href="glossary.html" data-page="glossary">Glossary</a>
            </div>
        </nav>"""

# Target all our operational environment files to inject the updated navbar structure
target_files = [
    "index.html", "comparison.html", "reskilling.html", 
    "careers.html", "glossary.html", "scout.html", "resume.html"
]

print("🚀 AI Global Sync Engine Injecting Home Tab to Layouts...")

for filename in target_files:
    if not os.path.exists(filename):
        continue
        
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
        
    universal_nav_pattern = r"(\s*)?<nav>.*?</nav>"
    
    current_page_id = filename.replace(".html", "")
    page_specific_nav = MASTER_NAV_HTML
    
    # If processing the core hub file, tweak the internal logo string redirect cleanly
    if current_page_id == "index":
        page_specific_nav = page_specific_nav.replace('href="index.html"', 'href="#"')
        
    # Mark the current sub-page location element with the visual selection ring CSS asset highlight
    page_specific_nav = page_specific_nav.replace(
        f'data-page="{current_page_id}"', 
        f'data-page="{current_page_id}" class="active"'
    )
    
    updated_content = re.sub(universal_nav_pattern, page_specific_nav, content, flags=re.DOTALL)
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(updated_content)
        
    print(f"🏠 Synced Home link + Navbar into: {filename}")

print("🎉 Complete! Global Home configuration is now deployed across all active pages.")