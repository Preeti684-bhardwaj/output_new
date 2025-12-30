
import os
import re

# Define the HTML for the new Committee Members link
# Using a "users" or "users-three" type icon
new_link_html = """
                <li class="nav-item" id="nav-committee">
                    <a href="committee_members.html" class="nav-link">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" class="nav-icon">
                           <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                           <circle cx="9" cy="7" r="4" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                           <path d="M23 21v-2a4 4 0 0 0-3-3.87" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                           <path d="M16 3.13a4 4 0 0 1 0 7.75" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                        </svg>
                        Committee Members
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
    'committee_members.html', # Update self too
    'add_committee_member.html' # Update self too
]

# Regex to find where to insert.
# Let's insert it AFTER "User Management" (`id="nav-users"`)
search_pattern = re.compile(r'(<li class="nav-item" id="nav-users">[\s\S]*?</li>)', re.MULTILINE)

def update_file(filename):
    if not os.path.exists(filename):
        print(f"File not found: {filename}")
        return

    with open(filename, 'r') as f:
        content = f.read()

    # Check if already added
    if 'id="nav-committee"' in content:
        print(f"Skipping {filename}, already has committee link.")
        return

    # Insert after User Management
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
