
import os
import re

# Define the HTML for the new Forum link
new_link_html = """
                <li class="nav-item" id="nav-forum">
                    <a href="forum.html" class="nav-link">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" class="nav-icon">
                           <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                        </svg>
                        Forum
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
    'suggestions.html',
    'suggestion_details.html',
    'forum.html',
    'forum_topic.html'
]

# Regex to find where to insert.
# Let's insert it BEFORE "Help & Support" (`id="nav-support"`) or after "Suggestions" if it exists.
# We will target inserting it BEFORE `id="nav-suggestions"` if possible, or `id="nav-support"` to better organize community features.
# Let's put Forum BEFORE Suggestions.

search_pattern = re.compile(r'(<li class="nav-item" id="nav-suggestions">)', re.MULTILINE)

def update_file(filename):
    if not os.path.exists(filename):
        print(f"File not found: {filename}")
        return

    with open(filename, 'r') as f:
        content = f.read()

    # Check if already added
    if 'id="nav-forum"' in content:
        print(f"Skipping {filename}, already has forum link.")
        return

    # Try inserting before Suggestions
    if search_pattern.search(content):
        new_content = search_pattern.sub(new_link_html + '\n' + r'\1', content)
        with open(filename, 'w') as f:
            f.write(new_content)
        print(f"Updated {filename}")
    else:
        # Fallback: Insert before Help & Support
        fallback_pattern = re.compile(r'(<li class="nav-item" id="nav-support">)', re.MULTILINE)
        if fallback_pattern.search(content):
            new_content = fallback_pattern.sub(new_link_html + '\n' + r'\1', content)
            with open(filename, 'w') as f:
                f.write(new_content)
            print(f"Updated {filename} (Fallback)")
        else:
            print(f"Could not find insertion point in {filename}")

if __name__ == "__main__":
    for file in files_to_update:
        update_file(file)
