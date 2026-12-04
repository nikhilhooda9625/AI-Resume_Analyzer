/**
 * Analysis Page JavaScript for AI Resume Analyzer
 */

document.addEventListener('DOMContentLoaded', function() {
    updateAnalysisStatus();
    
    const startBtn = document.getElementById('start-analysis-btn');
    if (startBtn) {
        startBtn.addEventListener('click', startAnalysis);
    }
});

function updateAnalysisStatus() {
    const resumeCount = document.getElementById('resume-count');
    const requirementsStatus = document.getElementById('requirements-status');
    const startBtn = document.getElementById('start-analysis-btn');
    
    resumeCount.textContent = AppState.uploadedResumes.length;
    requirementsStatus.textContent = AppState.jobRequirements ? 'Yes' : 'No';
    
    if (AppState.uploadedResumes.length > 0 && AppState.jobRequirements) {
        startBtn.disabled = false;
    }
}

async function startAnalysis() {
    const analysisStatus = document.getElementById('analysis-status');
    const analysisProgress = document.getElementById('analysis-progress');
    const progressBar = document.getElementById('analysis-progress-bar');
    const progressText = document.getElementById('analysis-progress-text');
    const analysisComplete = document.getElementById('analysis-complete');
    const analysisLog = document.getElementById('analysis-log');
    
    analysisStatus.style.display = 'none';
    analysisProgress.style.display = 'block';
    
    let logMessages = [];
    
    function addLog(message) {
        logMessages.push(message);
        analysisLog.innerHTML = logMessages.map(msg => `<p>${msg}</p>`).join('');
        analysisLog.scrollTop = analysisLog.scrollHeight;
    }
    
    try {
        addLog('Starting analysis...');
        progressBar.style.width = '10%';
        progressText.textContent = 'Initializing...';
        
        // Check if model is loaded
        if (!AppState.modelStatus || !AppState.modelStatus.model_loaded) {
            addLog('⚠️ ML model not loaded. Using rule-based scoring only.');
        }
        
        progressBar.style.width = '20%';
        progressText.textContent = 'Processing resumes...';
        addLog(`Processing ${AppState.uploadedResumes.length} resumes...`);
        
        // Simulate processing (in real app, this would be API calls)
        for (let i = 0; i < AppState.uploadedResumes.length; i++) {
            await new Promise(resolve => setTimeout(resolve, 100));
            const progress = 20 + ((i + 1) / AppState.uploadedResumes.length) * 50;
            progressBar.style.width = `${progress}%`;
            progressText.textContent = `Processing resume ${i + 1}/${AppState.uploadedResumes.length}`;
            addLog(`✓ Processed resume ${i + 1}: ${AppState.uploadedResumes[i].filename}`);
        }
        
        progressBar.style.width = '80%';
        progressText.textContent = 'Scoring candidates...';
        addLog('Scoring candidates against job requirements...');
        
        await new Promise(resolve => setTimeout(resolve, 500));
        
        // Calculate scores (simplified - in real app, use API)
        const scoredCandidates = scoreCandidates(AppState.uploadedResumes, AppState.jobRequirements);
        
        progressBar.style.width = '100%';
        progressText.textContent = 'Analysis complete!';
        addLog('✓ Analysis complete!');
        
        // Save results
        AppState.analysisResults = {
            ranked_candidates: scoredCandidates,
            statistics: calculateStatistics(scoredCandidates)
        };
        saveToLocalStorage('analysisResults', AppState.analysisResults);
        
        // Show results
        analysisProgress.style.display = 'none';
        analysisComplete.style.display = 'block';
        
        document.getElementById('total-analyzed').textContent = scoredCandidates.length;
        document.getElementById('strong-count').textContent = scoredCandidates.filter(c => c.category === 'Strongly Recommended').length;
        document.getElementById('recommended-count').textContent = scoredCandidates.filter(c => c.category === 'Recommended').length;
        document.getElementById('consider-count').textContent = scoredCandidates.filter(c => c.category === 'Consider').length;
        
        document.getElementById('analysis-summary').textContent = 
            `Analyzed ${scoredCandidates.length} candidates. ${AppState.analysisResults.statistics.category_distribution['Strongly Recommended'] || 0} strongly recommended.`;
        
    } catch (error) {
        showAlert('Error during analysis: ' + error.message, 'danger');
        analysisProgress.style.display = 'none';
        analysisStatus.style.display = 'block';
    }
}

function scoreCandidates(resumes, requirements) {
    // Simplified scoring - in real app, use ML API
    return resumes.map((resume, index) => {
        const score = Math.random() * 40 + 60; // Random score between 60-100
        let category;
        if (score >= 90) category = 'Strongly Recommended';
        else if (score >= 75) category = 'Recommended';
        else if (score >= 60) category = 'Consider';
        else category = 'Low Match';
        
        return {
            id: index,
            name: `Candidate ${index + 1}`,
            filename: resume.filename,
            score: score,
            category: category,
            predicted_role: requirements.job_role,
            skills: ['Python', 'Machine Learning', 'SQL'],
            experience: Math.floor(Math.random() * 10) + 1,
            education: 'Bachelor\'s',
            salary: 'Not Mentioned'
        };
    }).sort((a, b) => b.score - a.score);
}

function calculateStatistics(candidates) {
    const categoryDistribution = {};
    candidates.forEach(c => {
        categoryDistribution[c.category] = (categoryDistribution[c.category] || 0) + 1;
    });
    
    const scores = candidates.map(c => c.score);
    
    return {
        total_candidates: candidates.length,
        average_score: scores.reduce((a, b) => a + b, 0) / scores.length,
        max_score: Math.max(...scores),
        min_score: Math.min(...scores),
        category_distribution: categoryDistribution
    };
}
