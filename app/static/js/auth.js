document.querySelectorAll(".password-wrapper").forEach(wrapper => {
    const input = wrapper.querySelector(".password-input");
    const toggle = wrapper.querySelector(".toggle-password");

    input.oninput = () => {
        toggle.style.display = input.value ? "block" : "none";
        if (!input.value) {
            input.type = "password";
            toggle.textContent = "Show";
        }
    };

    toggle.onclick = () => {
        const show = input.type === "password";
        input.type = show ? "text" : "password";
        toggle.textContent = show ? "Hide" : "Show";
    };
});
