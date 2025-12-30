import os

def add_surveys_link():
    directory = "/Users/suneel/Desktop/Apprikart_CA/output"
    
    link_html = """
                <li class="nav-item" id="nav-surveys">
                    <a href="surveys.html" class="nav-link">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" class="nav-icon">
                           <path d="M9 11l3 3L22 4" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                           <path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                        </svg>
                        Forms & Surveys
                    </a>
                </li>"""

    # Target: Before Help & Support
    target_str = '<li class="nav-item" id="nav-support">'

    for filename in os.listdir(directory):
        if filename.endswith(".html"):
            filepath = os.path.join(directory, filename)
            
            with open(filepath, "r") as f:
                content = f.read()
            
            # Check if link already exists
            if 'id="nav-surveys"' in content:
                print(f"Skipping {filename}: Link already exists.")
                continue
            
            if target_str in content:
                new_content = content.replace(target_str, link_html + "\n" + target_str)
                
                with open(filepath, "w") as f:
                    f.write(new_content)
                print(f"Updated {filename}")
            else:
                print(f"Skipping {filename}: Target anchor not found.")

if __name__ == "__main__":
    add_surveys_link()
