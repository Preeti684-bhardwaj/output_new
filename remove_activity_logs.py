import os
import re

def remove_activity_logs():
    directory = "/Users/suneel/Desktop/Apprikart_CA/output"
    
    # Regex to match the Activity Logs list item
    # It looks for <li class="nav-item" id="nav-logs"> ... </li>
    # allowing for whitespace and newlines.
    regex_pattern = re.compile(r'<li\s+class="nav-item"\s+id="nav-logs">.*?</li>', re.DOTALL)

    for filename in os.listdir(directory):
        if filename.endswith(".html"):
            filepath = os.path.join(directory, filename)
            
            with open(filepath, "r") as f:
                content = f.read()
            
            if 'id="nav-logs"' in content:
                new_content = regex_pattern.sub('', content)
                
                # Check if actually changed to avoid touching files unnecessarily (though regex sub returns original if no match)
                if new_content != content:
                    with open(filepath, "w") as f:
                        f.write(new_content)
                    print(f"Removed logs from {filename}")
                else:
                    print(f"Pattern not matched in {filename} despite ID presence.")
            else:
                print(f"Skipping {filename}: 'nav-logs' ID not found.")

if __name__ == "__main__":
    remove_activity_logs()
