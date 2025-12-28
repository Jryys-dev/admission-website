document.addEventListener('DOMContentLoaded', function() {
    // Validasi form pendaftaran
    const form = document.querySelector('form');
    if (form) {
        form.addEventListener('submit', function(e) {
            const email = document.querySelector('input[name="email"]');
            if (!email.value.includes('@')) {
                alert('Email tidak valid!');
                e.preventDefault();
            }
        });
    }
});