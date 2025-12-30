
import os
import re

# Define the HTML for the new Help & Support link
# Using a question-circle icon or life-buoy
new_link_html = """
                <li class="nav-item" id="nav-support">
                    <a href="help_support.html" class="nav-link">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" class="nav-icon">
                           <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="2"/>
                           <path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                           <line x1="12" y1="17" x2="12.01" y2="17" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                        </svg>
                        Help & Support
                    </a>
                </li>"""

# Files to update (excluding the new ones if they already have it, but they don't yet)
files_to_update = [
    'dashboard.html',
    'users.html',
    'members.html',
    'announcements.html',
    'whats_new.html',
    'publications.html',
    'events.html',
    'notifications.html',
    'add_user.html',
    'create_content.html',
    'create_event.html',
    'add_whats_new.html',
    'add_announcement.html',
    'profile.html',
    'event_details.html',
    'send_notification.html',
    'help_support.html', # Update self too
    'support_ticket.html' # Update self too
]

# Regex to find where to insert. We'll insert it before "Activity Logs" or after "Notifications".
# Let's insert after Notifications.
# Pattern looks for the closing </li> of notifications and inserts after it.
# We look for id="nav-notifications" ... </li>
search_pattern = re.compile(r'(<li class="nav-item" id="nav-notifications">[\s\S]*?</li>)', re.MULTILINE)

def update_file(filename):
    if not os.path.exists(filename):
        print(f"File not found: {filename}")
        return

    with open(filename, 'r') as f:
        content = f.read()

    # Check if already added
    if 'id="nav-support"' in content:
        print(f"Skipping {filename}, already has support link.")
        return

    # Insert after Notifications
    if search_pattern.search(content):
        new_content = search_pattern.sub(r'\1' + '\n' + new_link_html, content)
        with open(filename, 'w') as f:
            f.write(new_content)
        print(f"Updated {filename}")
    else:
        print(f"Could not find insertion point in {filename}")

if __name__ == "__main__":
    for file in files_to_update:
        update_file(file)
