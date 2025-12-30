document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('loginForm');

    loginForm.addEventListener('submit', (e) => {
        e.preventDefault();

        const role = document.getElementById('role').value;
        const email = document.getElementById('email').value;
        const password = document.getElementById('password').value;

        // Simulate login process
        const btn = loginForm.querySelector('.login-btn');
        const originalBtnContent = btn.innerHTML;

        btn.innerHTML = '<span>Signing In...</span>';
        btn.style.opacity = '0.7';
        btn.disabled = true;

        setTimeout(() => {
            // Store Role in LocalStorage
            localStorage.setItem('userRole', role);

            // Redirect to dashboard
            window.location.href = 'dashboard.html';
        }, 1000);
    });

    const sspBtn = document.querySelector('.ssp-btn');
    if (sspBtn) {
        sspBtn.addEventListener('click', () => {
            alert('Redirecting to ICAI Self Service Portal (SSP) for Single Sign-On...');
        });
    }

    // --- RBAC Logic ---
    const userRole = localStorage.getItem('userRole') || 'super_admin'; // Default to super_admin for dev
    console.log('Current Role:', userRole);

    function updateSidebarByRole(role) {
        // IDs: nav-dashboard, nav-users, nav-members, nav-announcements, nav-whats-new, nav-publications, nav-events, nav-notifications, nav-logs

        // Hide Access Denied items based on role
        if (role === 'editor') {
            // Editor cannot see User Management, End Customers, Activity Logs (maybe?)
            // Editor CAN see Dashboard, Content (Announcements, Pubs, Events), Notifications
            if (document.getElementById('nav-users')) document.getElementById('nav-users').style.display = 'none';
            if (document.getElementById('nav-members')) document.getElementById('nav-members').style.display = 'none';
            if (document.getElementById('nav-logs')) document.getElementById('nav-logs').style.display = 'none';

            // Editor Action Buttons Logic
            // In pages like announcements/publications, they can create.
            // But they shouldn't see "Delete" or "Approve" (if we add them).
        } else if (role === 'moderator') {
            // Moderator cannot see User Management, End Customers
            // Moderator CAN approve stuff
            if (document.getElementById('nav-users')) document.getElementById('nav-users').style.display = 'none';
            if (document.getElementById('nav-members')) document.getElementById('nav-members').style.display = 'none';
            if (document.getElementById('nav-logs')) document.getElementById('nav-logs').style.display = 'none';
        }

        // Update Profile Info in Sidebar
        const avatar = document.querySelector('.user-profile .avatar');
        const name = document.querySelector('.user-profile .user-info h4');
        const roleLabel = document.querySelector('.user-profile .user-info span');

        if (avatar && name && roleLabel) {
            if (role === 'super_admin') {
                avatar.innerText = 'SA';
                name.innerText = 'Suneel (You)';
                roleLabel.innerText = 'Super Admin';
            } else if (role === 'editor') {
                avatar.innerText = 'ED';
                name.innerText = 'Editor User';
                roleLabel.innerText = 'Editor';
            } else if (role === 'moderator') {
                avatar.innerText = 'MO';
                name.innerText = 'Mod User';
                roleLabel.innerText = 'Moderator';
            }
        }

        // Page Title Update
        const headerTitle = document.querySelector('.header-title p');
        if (headerTitle && window.location.href.includes('dashboard')) {
            if (role === 'editor') headerTitle.innerText = 'Welcome back, Editor!';
            if (role === 'moderator') headerTitle.innerText = 'Welcome back, Moderator!';
        }

        // Approval Buttons Logic
        const approveBtns = document.querySelectorAll('.btn-approve');
        if (role === 'moderator' || role === 'super_admin') {
            approveBtns.forEach(btn => {
                btn.style.display = 'inline-block';
                btn.addEventListener('click', (e) => {
                    if (confirm('Approve this item?')) {
                        // Find the status badge in the same row
                        const row = btn.closest('tr');
                        const badge = row.querySelector('.badge');
                        if (badge) {
                            badge.textContent = 'Published';
                            badge.className = 'badge active';
                            badge.style = ''; // Remove inline styles
                        }
                        btn.style.display = 'none'; // Hide approve button after approval
                    }
                });
            });
        }
    }

    // Run on every page load
    updateSidebarByRole(userRole);

    // --- Share Dropdown Logic ---
    const shareBtn = document.getElementById('shareBtn');
    const shareDropdown = document.getElementById('shareDropdown');

    if (shareBtn && shareDropdown) {
        shareBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            shareDropdown.style.display = shareDropdown.style.display === 'block' ? 'none' : 'block';
        });

        // Close when clicking outside
        document.addEventListener('click', () => {
            shareDropdown.style.display = 'none';
        });

        // Share items click
        const shareItems = shareDropdown.querySelectorAll('.share-item');
        shareItems.forEach(item => {
            item.addEventListener('click', (e) => {
                e.preventDefault();
                const text = item.innerText.trim();
                if (text === 'Copy Link') {
                    alert('Event link copied to clipboard!');
                } else {
                    alert(`Redirecting to ${text} to share this event...`);
                }
                shareDropdown.style.display = 'none';
            });
        });
    }
    // --- Send Reply Logic (Help & Support) ---
    window.sendReply = function () {
        const message = document.getElementById('replyMessage').value;
        if (!message) {
            alert('Please enter a reply message.');
            return;
        }
        // Simulate sending email
        alert('Reply sent successfully to the user via email.');
        // Clear textarea
        document.getElementById('replyMessage').value = '';
    };

    // --- RBAC Update for Help & Support ---
    // Editors shouldn't see Help & Support maybe? Or strictly Admins/Moderators?
    // Let's hide it for Editors for now.
    if (userRole === 'editor') {
        if (document.getElementById('nav-support')) document.getElementById('nav-support').style.display = 'none';
    }

});
