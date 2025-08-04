document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Copy to clipboard functionality
    const copyBtn = document.getElementById('copyBtn');
    if (copyBtn) {
        copyBtn.addEventListener('click', function() {
            const downloadLink = document.getElementById('downloadLink');
            downloadLink.select();
            document.execCommand('copy');
            
            // Update tooltip text
            const tooltip = bootstrap.Tooltip.getInstance(copyBtn);
            const originalTitle = copyBtn.getAttribute('data-bs-original-title');
            copyBtn.setAttribute('data-bs-original-title', 'Copied!');
            tooltip.show();
            
            // Reset tooltip after 2 seconds
            setTimeout(function() {
                copyBtn.setAttribute('data-bs-original-title', originalTitle);
            }, 2000);
        });
    }

    // Show loading spinner on form submission
    const uploadForm = document.getElementById('uploadForm');
    if (uploadForm) {
        uploadForm.addEventListener('submit', function() {
            const uploadBtn = document.getElementById('uploadBtn');
            const spinner = uploadBtn.querySelector('.spinner-border');
            
            uploadBtn.disabled = true;
            spinner.classList.remove('d-none');
        });
    }
});
