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
