/**
 * Dashboard JavaScript for AI Resume Analyzer
 */

document.addEventListener('DOMContentLoaded', function() {
    updateDashboard();
    
    // Top candidates count selector
    const topCandidatesSelect = document.getElementById('top-candidates-count');
    if (topCandidatesSelect) {
        topCandidatesSelect.addEventListener('change', updateTopCandidates);
    }
});

function updateDashboard() {
    // Update resume count
    const resumeCount = AppState.uploadedResumes.length;
    document.getElementById('resumes-uploaded').textContent = `${resumeCount}/50`;
    
    // Update selected job role
    const selectedRole = AppState.jobRequirements ? AppState.jobRequirements.job_role : 'Not Selected';
    document.getElementById('selected-role').textContent = selectedRole;
    
    // Update average score
    if (AppState.analysisResults && AppState.analysisResults.ranked_candidates) {
        const scores = AppState.analysisResults.ranked_candidates.map(c => c.score);
        const avgScore = scores.length > 0 ? (scores.reduce((a, b) => a + b, 0) / scores.length).toFixed(1) : 0;
        document.getElementById('avg-score').textContent = `${avgScore}%`;
        
        // Update strong candidates count
        const strongCandidates = AppState.analysisResults.ranked_candidates.filter(
            c => c.category === 'Strongly Recommended'
        ).length;
        document.getElementById('strong-candidates').textContent = strongCandidates;
        
        // Update charts
        updateCategoryChart();
        updateScoreChart();
        updateTopCandidates();
    }
}

function updateCategoryChart() {
    const ctx = document.getElementById('categoryChart');
    if (!ctx || !AppState.analysisResults) return;
    
    const categoryDistribution = AppState.analysisResults.statistics.category_distribution || {};
    const labels = Object.keys(categoryDistribution);
    const data = Object.values(categoryDistribution);
    
    if (data.length === 0) return;
    
    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels,
            datasets: [{
                data: data,
                backgroundColor: [
                    '#198754',
                    '#0dcaf0',
                    '#ffc107',
                    '#dc3545',
                    '#6c757d'
                ]
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    position: 'bottom'
                }
            }
        }
    });
}

function updateScoreChart() {
    const ctx = document.getElementById('scoreChart');
    if (!ctx || !AppState.analysisResults) return;
    
    const candidates = AppState.analysisResults.ranked_candidates || [];
    const scores = candidates.map(c => c.score);
    
    if (scores.length === 0) return;
    
    // Create score ranges
    const scoreRanges = {
        '90-100': 0,
        '75-89': 0,
        '60-74': 0,
        '40-59': 0,
        '0-39': 0
    };
    
    scores.forEach(score => {
        if (score >= 90) scoreRanges['90-100']++;
        else if (score >= 75) scoreRanges['75-89']++;
        else if (score >= 60) scoreRanges['60-74']++;
        else if (score >= 40) scoreRanges['40-59']++;
        else scoreRanges['0-39']++;
    });
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: Object.keys(scoreRanges),
            datasets: [{
                label: 'Number of Candidates',
                data: Object.values(scoreRanges),
                backgroundColor: [
                    '#198754',
                    '#0dcaf0',
                    '#ffc107',
                    '#dc3545',
                    '#6c757d'
                ]
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1
                    }
                }
            }
        }
    });
}

function updateTopCandidates() {
    const count = parseInt(document.getElementById('top-candidates-count')?.value || '5');
    const container = document.getElementById('top-candidates-list');
    
    if (!container || !AppState.analysisResults) return;
    
    const candidates = AppState.analysisResults.ranked_candidates || [];
    const topCandidates = candidates.slice(0, count);
    
    if (topCandidates.length === 0) {
        container.innerHTML = '<p class="text-muted">No candidates analyzed yet. Upload resumes to see top candidates.</p>';
        return;
    }
    
    let html = '<div class="list-group">';
    topCandidates.forEach((candidate, index) => {
        const medal = index === 0 ? '🥇' : index === 1 ? '🥈' : index === 2 ? '🥉' : `${index + 1}.`;
        html += `
            <div class="list-group-item d-flex justify-content-between align-items-center">
                <div>
                    <span class="me-2">${medal}</span>
                    <strong>${candidate.name || 'Candidate ' + (index + 1)}</strong>
                </div>
                <span class="badge ${getCategoryBadgeClass(candidate.category)}">${candidate.score.toFixed(1)}%</span>
            </div>
        `;
    });
    html += '</div>';
    
    container.innerHTML = html;
}
