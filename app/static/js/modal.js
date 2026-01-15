// Modal functionality
document.addEventListener('DOMContentLoaded', function () {
    const modal = document.getElementById('settings-modal');
    const modalOverlay = document.getElementById('modal-overlay');
    const modalClose = document.getElementById('modal-close');
    const menuItems = document.querySelectorAll('.menu-item[data-action]');

    // Initialize dark mode from localStorage
    if (localStorage.getItem('dark-mode') === 'enabled') {
        document.body.classList.add('dark-mode');
    }

    // Open modal for settings
    const settingsItem = document.querySelector('[data-action="settings"]');
    if (settingsItem) {
        settingsItem.addEventListener('click', function (e) {
            e.preventDefault();
            openModal();
        });
    }

    // Close modal
    function closeModal() {
        if (modal) {
            modal.classList.remove('show');
        }
    }

    // Open modal
    function openModal() {
        if (modal) {
            modal.classList.add('show');
        }
    }

    // Close on close button click
    if (modalClose) {
        modalClose.addEventListener('click', closeModal);
    }

    // Close on overlay click
    if (modalOverlay) {
        modalOverlay.addEventListener('click', closeModal);
    }

    // Close on escape key
    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') {
            closeModal();
        }
    });

    // Handle menu items
    menuItems.forEach(item => {
        item.addEventListener('click', function (e) {
            const action = this.dataset.action;

            if (action === 'settings') {
                e.preventDefault();
                // Settings handled above
            } else if (action === 'appearance') {
                e.preventDefault();
                toggleDarkMode();
            } else if (action !== 'settings') {
                e.preventDefault();
                console.log('Action:', action);
            }
        });
    });

    // Toggle dark mode
    function toggleDarkMode() {
        document.body.classList.toggle('dark-mode');

        if (document.body.classList.contains('dark-mode')) {
            localStorage.setItem('dark-mode', 'enabled');
        } else {
            localStorage.setItem('dark-mode', 'disabled');
        }
    }
});


