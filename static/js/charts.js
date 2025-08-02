// Function to create circular progress chart
function createCircularChart(canvasId, percentage, color = '#007bff') {
    const canvas = document.getElementById(canvasId);
    if (!canvas) return;
    
    const ctx = canvas.getContext('2d');
    const centerX = canvas.width / 2;
    const centerY = canvas.height / 2;
    const radius = 60;
    const lineWidth = 8;
    
    // Clear canvas
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
    // Background circle
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, 0, 2 * Math.PI);
    ctx.strokeStyle = '#e9ecef';
    ctx.lineWidth = lineWidth;
    ctx.stroke();
    
    // Progress circle
    const progressAngle = (percentage / 100) * 2 * Math.PI;
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, -Math.PI / 2, -Math.PI / 2 + progressAngle);
    ctx.strokeStyle = color;
    ctx.lineWidth = lineWidth;
    ctx.lineCap = 'round';
    ctx.stroke();
}

// Initialize charts when page loads
document.addEventListener('DOMContentLoaded', function() {
    // Get the overall score from the page
    const overallScoreElement = document.querySelector('.h2.fw-bold.text-primary');
    if (overallScoreElement) {
        const overallScore = parseFloat(overallScoreElement.textContent.replace('%', ''));
        createCircularChart('overallChart', overallScore, '#0d6efd');
    }
});
