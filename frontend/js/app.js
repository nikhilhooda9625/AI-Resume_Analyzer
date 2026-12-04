/**
 * AI Resume Analyzer - Main Application JavaScript
 * Shared utilities and API communication
 */

const API_BASE_URL = 'http://localhost:5000/api';

// Global state
const AppState = {
    uploadedResumes: [],
    jobRequirements: null,
    analysisResults: null,
    modelStatus: null
};

/**
 * Make API call
 */
async function apiCall(endpoint, method = 'GET', data = null) {
    const options = {
        method,
        headers: {
            'Content-Type': 'application/json'
        }
    };

    if (data) {
        options.body = JSON.stringify(data);
    }

    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
        const result = await response.json();
        
        if (!response.ok) {
            throw new Error(result.error || 'API call failed');
        }
        
        return result;
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

/**
 * Get job roles from dataset
 */
async function getJobRoles() {
    try {
        const result = await apiCall('/job-roles');
        return result.roles;
    } catch (error) {
        console.error('Error fetching job roles:', error);
        return [];
    }
}

/**
 * Get job role details
 */
async function getJobRoleDetails(jobTitle) {
    try {
        const result = await apiCall(`/job-role-details?job_title=${encodeURIComponent(jobTitle)}`);
        return result.data;
    } catch (error) {
        console.error('Error fetching job role details:', error);
        return null;
    }
}

/**
 * Check model status
 */
async function checkModelStatus() {
    try {
        const result = await apiCall('/model-status');
        AppState.modelStatus = result;
        return result;
    } catch (error) {
        console.error('Error checking model status:', error);
        return { model_trained: false, model_loaded: false };
    }
}

/**
 * Save data to localStorage
 */
function saveToLocalStorage(key, data) {
    try {
        localStorage.setItem(key, JSON.stringify(data));
    } catch (error) {
        console.error('Error saving to localStorage:', error);
    }
}

/**
 * Load data from localStorage
 */
function loadFromLocalStorage(key) {
    try {
        const data = localStorage.getItem(key);
        return data ? JSON.parse(data) : null;
    } catch (error) {
        console.error('Error loading from localStorage:', error);
        return null;
    }
}

/**
 * Clear data from localStorage
 */
function clearFromLocalStorage(key) {
    try {
        localStorage.removeItem(key);
    } catch (error) {
        console.error('Error clearing from localStorage:', error);
    }
}

/**
 * Show alert message
 */
function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        
        // Auto-dismiss after 5 seconds
        setTimeout(() => {
            alertDiv.remove();
        }, 5000);
    }
}

/**
 * Show alert with download link
 */
function showAlertWithDownload(message, downloadUrl, type = 'success') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <a href="${downloadUrl}" class="btn btn-sm btn-${type} ms-2" download>
            <i class="bi bi-download"></i> Download File
        </a>
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        
        // Auto-dismiss after 10 seconds
        setTimeout(() => {
            alertDiv.remove();
        }, 10000);
    }
}

/**
 * Format score with color
 */
function formatScore(score) {
    if (score >= 90) {
        return `<span class="score-high">${score.toFixed(1)}%</span>`;
    } else if (score >= 75) {
        return `<span class="score-medium">${score.toFixed(1)}%</span>`;
    } else {
        return `<span class="score-low">${score.toFixed(1)}%</span>`;
    }
}

/**
 * Get category badge class
 */
function getCategoryBadgeClass(category) {
    switch (category) {
        case 'Strongly Recommended':
            return 'badge-strongly-recommended';
        case 'Recommended':
            return 'badge-recommended';
        case 'Consider':
            return 'badge-consider';
        case 'Low Match':
            return 'badge-low-match';
        case 'Not Recommended':
            return 'badge-not-recommended';
        default:
            return 'bg-secondary';
    }
}

/**
 * Initialize application
 */
document.addEventListener('DOMContentLoaded', function() {
    // Load saved state
    AppState.uploadedResumes = loadFromLocalStorage('uploadedResumes') || [];
    AppState.jobRequirements = loadFromLocalStorage('jobRequirements') || null;
    AppState.analysisResults = loadFromLocalStorage('analysisResults') || null;
    
    // Check model status
    checkModelStatus();
    
    console.log('AI Resume Analyzer initialized');
});
