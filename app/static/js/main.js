// Flash Message Helper
function showFlashMessage(message, type = 'info') {
    const flashContainer = document.getElementById('flash-container');
    if (!flashContainer) {
        // Create container if it doesn't exist
        const container = document.createElement('div');
        container.id = 'flash-container';
        container.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            z-index: 10000;
            max-width: 400px;
        `;
        document.body.appendChild(container);
    }

    const flashDiv = document.createElement('div');
    flashDiv.className = `flash-message flash-${type}`;
    flashDiv.style.cssText = `
        background-color: ${type === 'success' ? '#d4edda' : type === 'error' ? '#f8d7da' : '#d1ecf1'};
        border-left: 4px solid ${type === 'success' ? '#22c55e' : type === 'error' ? '#e74c3c' : '#3b82f6'};
        color: ${type === 'success' ? '#155724' : type === 'error' ? '#721c24' : '#004085'};
        padding: 12px 16px;
        border-radius: 6px;
        margin-bottom: 10px;
        animation: slideInRight 0.3s ease-out;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    `;
    flashDiv.textContent = message;

    document.getElementById('flash-container').appendChild(flashDiv);

    // Auto remove after 4 seconds
    setTimeout(() => {
        flashDiv.style.animation = 'slideOutRight 0.3s ease-out forwards';
        setTimeout(() => {
            flashDiv.remove();
        }, 300);
    }, 4000);
}

// Add animation styles if not exists
if (!document.querySelector('#flash-styles')) {
    const style = document.createElement('style');
    style.id = 'flash-styles';
    style.textContent = `
        @keyframes slideInRight {
            from {
                transform: translateX(400px);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }

        @keyframes slideOutRight {
            from {
                transform: translateX(0);
                opacity: 1;
            }
            to {
                transform: translateX(400px);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(style);
}
document.addEventListener("click", e => {
    const item = e.target.closest("[data-action]");
    if (!item) return;

    if (item.dataset.action === "logout") {
        fetch("/logout", {
            method: "POST",
            headers: {
                "X-Requested-With": "XMLHttpRequest"
            }
        }).then(() => {
            window.location.href = "/login";
        });
    }
});
