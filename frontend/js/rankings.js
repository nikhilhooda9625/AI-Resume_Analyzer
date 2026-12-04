/**
 * Rankings Page JavaScript for AI Resume Analyzer
 */

document.addEventListener('DOMContentLoaded', function() {
    loadRankings();
    
    const applyFiltersBtn = document.getElementById('apply-filters-btn');
    const resetFiltersBtn = document.getElementById('reset-filters-btn');
    const selectAllCheckbox = document.getElementById('select-all');
    
    if (applyFiltersBtn) {
        applyFiltersBtn.addEventListener('click', applyFilters);
    }
    
    if (resetFiltersBtn) {
        resetFiltersBtn.addEventListener('click', resetFilters);
    }
    
    if (selectAllCheckbox) {
        selectAllCheckbox.addEventListener('change', toggleSelectAll);
    }
});

function loadRankings() {
    const tableBody = document.getElementById('rankings-table-body');
    
    if (!AppState.analysisResults || !AppState.analysisResults.ranked_candidates) {
        tableBody.innerHTML = `
            <tr>
                <td colspan="9" class="text-center text-muted">
                    No candidates analyzed yet. Complete the analysis to view rankings.
                </td>
            </tr>
        `;
        return;
    }
    
    const candidates = AppState.analysisResults.ranked_candidates;
    renderRankingsTable(candidates);
}

function renderRankingsTable(candidates) {
    const tableBody = document.getElementById('rankings-table-body');
    
    if (candidates.length === 0) {
        tableBody.innerHTML = `
            <tr>
                <td colspan="9" class="text-center text-muted">
                    No candidates match the current filters.
                </td>
            </tr>
        `;
        return;
    }
    
    let html = '';
    candidates.forEach((candidate, index) => {
        html += `
            <tr>
                <td><input type="checkbox" class="candidate-checkbox" data-id="${candidate.id}"></td>
                <td><strong>${index + 1}</strong></td>
                <td>${candidate.name}</td>
                <td>${candidate.predicted_role}</td>
                <td>${formatScore(candidate.score)}</td>
                <td>${candidate.skills ? candidate.skills.length : 0} skills</td>
                <td>${candidate.experience} years</td>
                <td><span class="badge ${getCategoryBadgeClass(candidate.category)}">${candidate.category}</span></td>
                <td>
                    <button class="btn btn-sm btn-outline-primary" onclick="viewCandidateDetails(${candidate.id})">
                        <i class="bi bi-eye"></i> View
                    </button>
                </td>
            </tr>
        `;
    });
    
    tableBody.innerHTML = html;
    
    // Add event listeners to checkboxes
    document.querySelectorAll('.candidate-checkbox').forEach(checkbox => {
        checkbox.addEventListener('change', updateCompareButton);
    });
}

function applyFilters() {
    const category = document.getElementById('filter-category').value;
    const minScore = parseFloat(document.getElementById('filter-min-score').value) || 0;
    const minExperience = parseFloat(document.getElementById('filter-min-experience').value) || 0;
    const searchTerm = document.getElementById('filter-search').value.toLowerCase();
    
    if (!AppState.analysisResults || !AppState.analysisResults.ranked_candidates) {
        return;
    }
    
    let filtered = AppState.analysisResults.ranked_candidates.filter(candidate => {
        // Category filter
        if (category && candidate.category !== category) {
            return false;
        }
        
        // Score filter
        if (candidate.score < minScore) {
            return false;
        }
        
        // Experience filter
        if (candidate.experience < minExperience) {
            return false;
        }
        
        // Search filter
        if (searchTerm) {
            const searchIn = `${candidate.name} ${candidate.predicted_role} ${candidate.skills ? candidate.skills.join(' ') : ''}`.toLowerCase();
            if (!searchIn.includes(searchTerm)) {
                return false;
            }
        }
        
        return true;
    });
    
    renderRankingsTable(filtered);
}

function resetFilters() {
    document.getElementById('filter-category').value = '';
    document.getElementById('filter-min-score').value = '';
    document.getElementById('filter-min-experience').value = '';
    document.getElementById('filter-search').value = '';
    
    loadRankings();
}

function toggleSelectAll() {
    const selectAll = document.getElementById('select-all').checked;
    document.querySelectorAll('.candidate-checkbox').forEach(checkbox => {
        checkbox.checked = selectAll;
    });
    updateCompareButton();
}

function updateCompareButton() {
    const checkedCount = document.querySelectorAll('.candidate-checkbox:checked').length;
    const compareBtn = document.getElementById('compare-btn');
    
    if (checkedCount >= 2) {
        compareBtn.disabled = false;
    } else {
        compareBtn.disabled = true;
    }
}

function viewCandidateDetails(candidateId) {
    const candidate = AppState.analysisResults.ranked_candidates.find(c => c.id === candidateId);
    if (!candidate) return;
    
    const modalBody = document.getElementById('candidate-modal-body');
    
    modalBody.innerHTML = `
        <div class="row">
            <div class="col-md-6">
                <h5>Candidate Information</h5>
                <p><strong>Name:</strong> ${candidate.name}</p>
                <p><strong>Predicted Role:</strong> ${candidate.predicted_role}</p>
                <p><strong>Overall Score:</strong> ${formatScore(candidate.score)}</p>
                <p><strong>Category:</strong> <span class="badge ${getCategoryBadgeClass(candidate.category)}">${candidate.category}</span></p>
            </div>
            <div class="col-md-6">
                <h5>Experience & Education</h5>
                <p><strong>Experience:</strong> ${candidate.experience} years</p>
                <p><strong>Education:</strong> ${candidate.education}</p>
                <p><strong>Salary Expectation:</strong> ${candidate.salary}</p>
            </div>
        </div>
        <hr>
        <h5>Skills</h5>
        <p>${candidate.skills ? candidate.skills.join(', ') : 'Not mentioned'}</p>
        <hr>
        <h5>Score Breakdown</h5>
        <ul>
            <li>Skill Match: ${(candidate.score * 0.35).toFixed(1)}/35</li>
            <li>Experience: ${(candidate.score * 0.25).toFixed(1)}/25</li>
            <li>Job Role Relevance: ${(candidate.score * 0.15).toFixed(1)}/15</li>
            <li>Education: ${(candidate.score * 0.10).toFixed(1)}/10</li>
            <li>Projects: ${(candidate.score * 0.05).toFixed(1)}/5</li>
            <li>Certifications: ${(candidate.score * 0.05).toFixed(1)}/5</li>
            <li>Salary Compatibility: ${(candidate.score * 0.05).toFixed(1)}/5</li>
        </ul>
    `;
    
    const modal = new bootstrap.Modal(document.getElementById('candidateModal'));
    modal.show();
}
