/**
 * Upload Page JavaScript for AI Resume Analyzer
 */

const MAX_FILES = 50;
let selectedFiles = [];

document.addEventListener('DOMContentLoaded', function() {
    const uploadArea = document.getElementById('upload-area');
    const fileInput = document.getElementById('file-input');
    const uploadBtn = document.getElementById('upload-btn');
    const clearBtn = document.getElementById('clear-btn');

    // Click to browse
    uploadArea.addEventListener('click', () => fileInput.click());

    // Drag and drop
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = '#0d6efd';
        uploadArea.style.backgroundColor = '#f8f9fa';
    });

    uploadArea.addEventListener('dragleave', () => {
        uploadArea.style.borderColor = '#ccc';
        uploadArea.style.backgroundColor = '';
    });

    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = '#ccc';
        uploadArea.style.backgroundColor = '';
        
        const files = Array.from(e.dataTransfer.files);
        handleFiles(files);
    });

    // File input change
    fileInput.addEventListener('change', (e) => {
        const files = Array.from(e.target.files);
        handleFiles(files);
    });

    // Upload button
    uploadBtn.addEventListener('click', uploadFiles);

    // Clear button
    clearBtn.addEventListener('click', clearFiles);
});

function handleFiles(files) {
    if (selectedFiles.length + files.length > MAX_FILES) {
        showAlert(`Maximum ${MAX_FILES} files allowed. You have ${selectedFiles.length} files selected.`, 'warning');
        return;
    }

    files.forEach(file => {
        const ext = file.name.split('.').pop().toLowerCase();
        if (['pdf', 'docx', 'txt'].includes(ext)) {
            selectedFiles.push(file);
        }
    });

    updateFileList();
}

function updateFileList() {
    const fileList = document.getElementById('file-list');
    const fileCount = document.getElementById('file-count');
    const fileListItems = document.getElementById('file-list-items');
    const uploadBtn = document.getElementById('upload-btn');
    const clearBtn = document.getElementById('clear-btn');

    if (selectedFiles.length > 0) {
        fileList.style.display = 'block';
        fileCount.textContent = selectedFiles.length;
        uploadBtn.disabled = false;
        clearBtn.disabled = false;

        let html = '';
        selectedFiles.forEach((file, index) => {
            html += `
                <li class="file-item">
                    <div>
                        <span class="file-name">${file.name}</span>
                        <span class="file-size ms-2">(${formatFileSize(file.size)})</span>
                    </div>
                    <span class="remove-btn" onclick="removeFile(${index})">
                        <i class="bi bi-x"></i>
                    </span>
                </li>
            `;
        });
        fileListItems.innerHTML = html;
    } else {
        fileList.style.display = 'none';
        uploadBtn.disabled = true;
        clearBtn.disabled = true;
    }
}

function removeFile(index) {
    selectedFiles.splice(index, 1);
    updateFileList();
}

function clearFiles() {
    selectedFiles = [];
    updateFileList();
}

function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

async function uploadFiles() {
    const uploadProgress = document.getElementById('upload-progress');
    const progressBar = document.getElementById('progress-bar');
    const progressText = document.getElementById('progress-text');
    const uploadResults = document.getElementById('upload-results');
    const uploadSummary = document.getElementById('upload-summary');
    const uploadErrors = document.getElementById('upload-errors');
    const errorList = document.getElementById('error-list');

    uploadProgress.style.display = 'block';
    progressBar.style.width = '0%';
    progressText.textContent = 'Uploading...';

    const formData = new FormData();
    selectedFiles.forEach(file => {
        formData.append('files', file);
    });

    try {
        const response = await fetch(`${API_BASE_URL}/upload-resumes`, {
            method: 'POST',
            body: formData
        });

        const result = await response.json();

        if (result.success) {
            progressBar.style.width = '100%';
            progressText.textContent = 'Upload complete!';

            // Save parsed resumes
            AppState.uploadedResumes = result.resumes;
            saveToLocalStorage('uploadedResumes', AppState.uploadedResumes);

            // Show results
            uploadResults.style.display = 'block';
            uploadSummary.textContent = `Successfully parsed ${result.parsed_count} resumes.`;

            if (result.error_count > 0) {
                uploadErrors.style.display = 'block';
                errorList.innerHTML = result.errors.map(err => 
                    `<li>${err.filename}: ${err.error}</li>`
                ).join('');
            }
        } else {
            showAlert(result.error, 'danger');
            uploadProgress.style.display = 'none';
        }
    } catch (error) {
        showAlert('Error uploading files: ' + error.message, 'danger');
        uploadProgress.style.display = 'none';
    }
}
