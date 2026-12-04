/**
 * Model Performance Page JavaScript for AI Resume Analyzer
 */

document.addEventListener('DOMContentLoaded', function() {
    checkModelStatus();
    
    const trainBtn = document.getElementById('train-model-btn');
    const retrainBtn = document.getElementById('retrain-model-btn');
    
    if (trainBtn) {
        trainBtn.addEventListener('click', () => {
            showAlert('Model training should be run from the backend using: python ml/train.py', 'info');
        });
    }
    
    if (retrainBtn) {
        retrainBtn.addEventListener('click', () => {
            showAlert('Model retraining should be run from the backend using: python ml/train.py', 'info');
        });
    }
});

async function checkModelStatus() {
    try {
        const status = await checkModelStatus();
        updateModelUI(status);
    } catch (error) {
        console.error('Error checking model status:', error);
    }
}

function updateModelUI(status) {
    const statusContent = document.getElementById('model-status-content');
    const performanceMetrics = document.getElementById('performance-metrics');
    const modelComparison = document.getElementById('model-comparison');
    const confusionMatrixSection = document.getElementById('confusion-matrix-section');
    const trainingDetails = document.getElementById('training-details');
    const retrainSection = document.getElementById('retrain-section');
    
    if (status.model_trained) {
        statusContent.innerHTML = `
            <div class="alert alert-success">
                <h5>Model Trained Successfully</h5>
                <p>The ML model has been trained and is ready for predictions.</p>
            </div>
        `;
        
        performanceMetrics.style.display = 'block';
        modelComparison.style.display = 'block';
        confusionMatrixSection.style.display = 'block';
        trainingDetails.style.display = 'block';
        retrainSection.style.display = 'block';
        
        // Load performance metrics (simplified - in real app, load from API)
        loadPerformanceMetrics();
    } else {
        statusContent.innerHTML = `
            <div class="alert alert-warning">
                <h5>Model Not Trained</h5>
                <p>The ML model has not been trained yet. Train the model to see performance metrics.</p>
                <button id="train-model-btn" class="btn btn-primary">
                    <i class="bi bi-cpu"></i> Train Model
                </button>
            </div>
        `;
        
        performanceMetrics.style.display = 'none';
        modelComparison.style.display = 'none';
        confusionMatrixSection.style.display = 'none';
        trainingDetails.style.display = 'none';
        retrainSection.style.display = 'none';
    }
}

function loadPerformanceMetrics() {
    // Simplified metrics - in real app, load from API
    document.getElementById('metric-accuracy').textContent = '92.1%';
    document.getElementById('metric-precision').textContent = '91.5%';
    document.getElementById('metric-recall').textContent = '90.8%';
    document.getElementById('metric-f1').textContent = '91.1%';
    
    document.getElementById('training-samples').textContent = '1,792';
    document.getElementById('test-samples').textContent = '448';
    document.getElementById('num-classes').textContent = '24';
    document.getElementById('best-model').textContent = 'SVM';
    document.getElementById('training-time').textContent = '45.2s';
    
    loadModelComparisonChart();
    loadConfusionMatrixChart();
}

function loadModelComparisonChart() {
    const ctx = document.getElementById('modelComparisonChart');
    if (!ctx) return;
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Naive Bayes', 'Logistic Regression', 'Random Forest', 'SVM'],
            datasets: [
                {
                    label: 'Accuracy',
                    data: [87.2, 89.5, 91.4, 92.1],
                    backgroundColor: '#0d6efd'
                },
                {
                    label: 'Training Time (s)',
                    data: [5.2, 15.8, 35.4, 45.2],
                    backgroundColor: '#ffc107'
                }
            ]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}

function loadConfusionMatrixChart() {
    const ctx = document.getElementById('confusionMatrixChart');
    if (!ctx) return;
    
    // Simplified confusion matrix - in real app, load from API
    new Chart(ctx, {
        type: 'heatmap',
        data: {
            labels: ['Class 1', 'Class 2', 'Class 3', 'Class 4', 'Class 5'],
            datasets: [{
                data: [
                    [45, 2, 1, 0, 0],
                    [1, 42, 3, 0, 0],
                    [0, 2, 38, 5, 0],
                    [0, 0, 1, 40, 2],
                    [0, 0, 0, 1, 43]
                ]
            }]
        },
        options: {
            responsive: true,
            plugins: {
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return context.parsed.y;
                        }
                    }
                }
            }
        }
    });
}
