
import os
import re

# Define the HTML for the new Suggestions link
# Using a lightbulb or chat-bubble type icon
new_link_html = """
                <li class="nav-item" id="nav-suggestions">
                    <a href="suggestions.html" class="nav-link">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" class="nav-icon">
                           <path d="M9.663 17h4.673M12 3a7 7 0 0 1 7 7c0 2.33-1 4.31-2.6 5.6C15.5 16.2 15 17 15 18v2h-6v-2c0-1-.5-1.8-1.4-2.4C6 14.3 5 12.3 5 10a7 7 0 0 1 7-7z" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                        </svg>
                        Suggestions
                    </a>
                </li>"""

# Files to update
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
    'help_support.html',
    'support_ticket.html',
    'committee_members.html',
    'add_committee_member.html',
    'suggestions.html', # Update self
    'suggestion_details.html' # Update self
]

# Regex to find where to insert.
# Let's insert it BEFORE "Help & Support" (`id="nav-support"`)
search_pattern = re.compile(r'(<li class="nav-item" id="nav-support">)', re.MULTILINE)

def update_file(filename):
    if not os.path.exists(filename):
        print(f"File not found: {filename}")
        return

    with open(filename, 'r') as f:
        content = f.read()

    # Check if already added
    if 'id="nav-suggestions"' in content:
        print(f"Skipping {filename}, already has suggestions link.")
        return

    # Insert before Help & Support
    if search_pattern.search(content):
        new_content = search_pattern.sub(new_link_html + '\n' + r'\1', content)
        with open(filename, 'w') as f:
            f.write(new_content)
        print(f"Updated {filename}")
    else:
        print(f"Could not find insertion point in {filename}")

if __name__ == "__main__":
    for file in files_to_update:
        update_file(file)
