document.addEventListener('DOMContentLoaded', function() {
    console.log('AI Resume Analyzer loaded with modern UI');
    
    // Form submission with loading animation
    const form = document.getElementById('resumeForm');
    const analyzeBtn = document.getElementById('analyzeBtn');
    
    if (form && analyzeBtn) {
        const btnText = analyzeBtn.querySelector('.btn-text');
        const btnLoading = analyzeBtn.querySelector('.btn-loading');
        
        form.addEventListener('submit', function(e) {
            const resume = form.querySelector("input[type='file']");
            const jd = form.querySelector("textarea");
            
            // Validation
            if (!resume.value && !jd.value.trim()) {
                e.preventDefault();
                showNotification('Please upload a resume and enter a job description to proceed.', 'error');
                return;
            }
            
            if (!resume.value) {
                e.preventDefault();
                showNotification('Please upload your resume file.', 'error');
                return;
            }
            
            if (!jd.value.trim()) {
                e.preventDefault();
                showNotification('Please enter the job description.', 'error');
                return;
            }
            
            // Show loading state
            if (btnText && btnLoading) {
                btnText.style.display = 'none';
                btnLoading.style.display = 'flex';
                analyzeBtn.disabled = true;
                analyzeBtn.style.transform = 'scale(0.98)';
            }
            
            console.log('Analyzing resume...');
        });
    }
    
    // Enhanced file upload with drag and drop
    const fileInput = document.getElementById('resume');
    if (fileInput) {
        const fileInputContainer = fileInput.parentElement;
        
        // Add drag and drop styling
        ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
            fileInputContainer.addEventListener(eventName, preventDefaults, false);
        });
        
        function preventDefaults(e) {
            e.preventDefault();
            e.stopPropagation();
        }
        
        ['dragenter', 'dragover'].forEach(eventName => {
            fileInputContainer.addEventListener(eventName, highlight, false);
        });
        
        ['dragleave', 'drop'].forEach(eventName => {
            fileInputContainer.addEventListener(eventName, unhighlight, false);
        });
        
        function highlight(e) {
            fileInputContainer.style.borderColor = 'rgba(102, 126, 234, 0.8)';
            fileInputContainer.style.backgroundColor = 'rgba(102, 126, 234, 0.05)';
        }
        
        function unhighlight(e) {
            fileInputContainer.style.borderColor = '';
            fileInputContainer.style.backgroundColor = '';
        }
        
        fileInput.addEventListener('change', function(e) {
            const file = e.target.files[0];
            if (file) {
                console.log('File selected:', file.name, file.size, 'bytes');
                
                // Validate file size (5MB limit)
                if (file.size > 5 * 1024 * 1024) {
                    showNotification('File size should be less than 5MB.', 'error');
                    fileInput.value = '';
                    return;
                }
                
                // Show file info
                const existingInfo = fileInputContainer.querySelector('.file-info');
                if (existingInfo) existingInfo.remove();
                
                const fileInfo = document.createElement('div');
                fileInfo.className = 'file-info';
                fileInfo.style.cssText = `
                    margin-top: 0.5rem;
                    padding: 0.5rem;
                    background: rgba(76, 175, 80, 0.1);
                    border: 1px solid rgba(76, 175, 80, 0.3);
                    border-radius: 8px;
                    font-size: 0.9rem;
                    color: #2e7d32;
                `;
                fileInfo.innerHTML = `
                    ✅ <strong>${file.name}</strong><br>
                    <small>Size: ${(file.size / 1024 / 1024).toFixed(2)} MB</small>
                `;
                
                fileInputContainer.appendChild(fileInfo);
            }
        });
    }
    
    // Add smooth scrolling for results
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    });
    
    // Observe all sections for animation
    document.querySelectorAll('.section, .ai-section').forEach(section => {
        section.style.opacity = '0';
        section.style.transform = 'translateY(20px)';
        section.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(section);
    });
    
    // Add typing effect for job description placeholder
    const jobDescTextarea = document.getElementById('job_description');
    if (jobDescTextarea) {
        const originalPlaceholder = jobDescTextarea.placeholder;
        const shortPlaceholder = 'Paste job description here for AI analysis...';
        
        jobDescTextarea.placeholder = shortPlaceholder;
        
        jobDescTextarea.addEventListener('focus', function() {
            this.placeholder = originalPlaceholder;
        });
        
        jobDescTextarea.addEventListener('blur', function() {
            if (!this.value) {
                this.placeholder = shortPlaceholder;
            }
        });
    }
    
    // Notification system
    function showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 1rem 1.5rem;
            border-radius: 10px;
            color: white;
            font-weight: 500;
            z-index: 10000;
            animation: slideInRight 0.3s ease-out;
            max-width: 300px;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
        `;
        
        // Set background color based on type
        switch(type) {
            case 'error':
                notification.style.background = 'linear-gradient(135deg, #ff6b6b 0%, #ee5a52 100%)';
                break;
            case 'success':
                notification.style.background = 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)';
                break;
            default:
                notification.style.background = 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)';
        }
        
        notification.textContent = message;
        document.body.appendChild(notification);
        
        // Auto remove after 5 seconds
        setTimeout(() => {
            notification.style.animation = 'slideOutRight 0.3s ease-in forwards';
            setTimeout(() => {
                if (document.body.contains(notification)) {
                    document.body.removeChild(notification);
                }
            }, 300);
        }, 5000);
    }
    
    // Add CSS animations for notifications
    const style = document.createElement('style');
    style.textContent = `
        @keyframes slideInRight {
            from {
                transform: translateX(100%);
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
                transform: translateX(100%);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(style);
    
    console.log('Enhanced interactions loaded successfully!');
});
