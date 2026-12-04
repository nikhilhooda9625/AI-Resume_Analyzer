/**
 * Export Page JavaScript for AI Resume Analyzer
 */

document.addEventListener('DOMContentLoaded', function() {
    updateExportPreview();
    
    const exportCsvBtn = document.getElementById('export-csv-btn');
    const exportExcelBtn = document.getElementById('export-excel-btn');
    const exportPdfBtn = document.getElementById('export-pdf-btn');
    
    if (exportCsvBtn) {
        exportCsvBtn.addEventListener('click', () => exportResults('csv'));
    }
    
    if (exportExcelBtn) {
        exportExcelBtn.addEventListener('click', () => exportResults('excel'));
    }
    
    if (exportPdfBtn) {
        exportPdfBtn.addEventListener('click', () => exportResults('pdf'));
    }
});

function updateExportPreview() {
    const preview = document.getElementById('export-preview');
    
    if (!AppState.analysisResults || !AppState.analysisResults.ranked_candidates) {
        preview.innerHTML = '<p class="text-muted">Complete the analysis to preview export data.</p>';
        return;
    }
    
    const candidates = AppState.analysisResults.ranked_candidates.slice(0, 5);
    
    let html = `
        <h6>Preview (First 5 Candidates)</h6>
        <div class="table-responsive">
            <table class="table table-sm">
                <thead>
                    <tr>
                        <th>Rank</th>
                        <th>Name</th>
                        <th>Score</th>
                        <th>Category</th>
                    </tr>
                </thead>
                <tbody>
    `;
    
    candidates.forEach((candidate, index) => {
        html += `
            <tr>
                <td>${index + 1}</td>
                <td>${candidate.name}</td>
                <td>${candidate.score.toFixed(1)}%</td>
                <td><span class="badge ${getCategoryBadgeClass(candidate.category)}">${candidate.category}</span></td>
            </tr>
        `;
    });
    
    html += `
                </tbody>
            </table>
        </div>
        <p class="text-muted small mt-2">Total candidates: ${AppState.analysisResults.ranked_candidates.length}</p>
    `;
    
    preview.innerHTML = html;
}

async function exportResults(format) {
    if (!AppState.analysisResults || !AppState.analysisResults.ranked_candidates) {
        showAlert('No analysis results to export. Complete the analysis first.', 'warning');
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/export-results`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                results: AppState.analysisResults.ranked_candidates,
                format: format
            })
        });
        
        const result = await response.json();
        
        if (result.success) {
            // Show success message with download link
            const downloadUrl = `http://localhost:5000${result.download_url}`;
            showAlertWithDownload(`Export successful! File saved to: ${result.filename}`, downloadUrl, 'success');
        } else {
            showAlert(result.error || 'Export failed', 'danger');
        }
    } catch (error) {
        // Fallback: client-side export
        clientSideExport(format);
    }
}

function clientSideExport(format) {
    const candidates = AppState.analysisResults.ranked_candidates;
    
    if (format === 'csv') {
        exportToCSV(candidates);
    } else if (format === 'excel') {
        showAlert('Excel export requires backend. Use CSV export instead.', 'info');
    } else if (format === 'pdf') {
        showAlert('PDF export requires backend. Use CSV export instead.', 'info');
    }
}

function exportToCSV(candidates) {
    const headers = ['Rank', 'Name', 'Predicted Role', 'Score', 'Category', 'Skills', 'Experience', 'Education', 'Salary'];
    
    let csvContent = headers.join(',') + '\n';
    
    candidates.forEach((candidate, index) => {
        const row = [
            index + 1,
            candidate.name,
            candidate.predicted_role,
            candidate.score.toFixed(2),
            candidate.category,
            candidate.skills ? candidate.skills.join('; ') : '',
            candidate.experience,
            candidate.education,
            candidate.salary
        ];
        csvContent += row.join(',') + '\n';
    });
    
    const blob = new Blob([csvContent], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'candidate_rankings.csv';
    a.click();
    window.URL.revokeObjectURL(url);
    
    showAlert('CSV export successful!', 'success');
}
