// Floating Label Functionality
document.addEventListener('DOMContentLoaded', function () {
    const inputs = document.querySelectorAll('.input');

    // Initialize floating labels for inputs with existing values
    inputs.forEach(input => {
        checkValue(input);

        // Listen to input changes
        input.addEventListener('input', function () {
            checkValue(this);
        });

        // Listen to focus
        input.addEventListener('focus', function () {
            this.classList.add('focused');
        });

        // Listen to blur
        input.addEventListener('blur', function () {
            this.classList.remove('focused');
            checkValue(this);
        });
    });

    function checkValue(input) {
        if (input.value.trim() !== '') {
            input.classList.add('has-value');
        } else {
            input.classList.remove('has-value');
        }
    }
});
