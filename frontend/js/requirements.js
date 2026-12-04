/**
 * Requirements Page JavaScript for AI Resume Analyzer
 */

document.addEventListener('DOMContentLoaded', function() {
    loadJobRoles();
    loadSavedRequirements();
    
    const form = document.getElementById('requirements-form');
    form.addEventListener('submit', saveRequirements);
});

async function loadJobRoles() {
    try {
        const roles = await getJobRoles();
        const select = document.getElementById('job-role');
        
        roles.forEach(role => {
            const option = document.createElement('option');
            option.value = role;
            option.textContent = role;
            select.appendChild(option);
        });
    } catch (error) {
        console.error('Error loading job roles:', error);
    }
}

function loadSavedRequirements() {
    const saved = AppState.jobRequirements;
    if (saved) {
        document.getElementById('job-role').value = saved.job_role || '';
        document.getElementById('custom-role').value = saved.custom_role || '';
        document.getElementById('required-skills').value = saved.required_skills || '';
        document.getElementById('min-experience').value = saved.min_experience || 0;
        document.getElementById('min-salary').value = saved.min_salary || 0;
        document.getElementById('max-salary').value = saved.max_salary || 50;
        document.getElementById('education').value = saved.education || '';
        document.getElementById('location').value = saved.location || '';
        document.getElementById('additional-requirements').value = saved.additional_requirements || '';
        
        if (saved.weights) {
            document.getElementById('weight-skill').value = saved.weights.skill || 35;
            document.getElementById('weight-experience').value = saved.weights.experience || 25;
            document.getElementById('weight-role').value = saved.weights.role || 15;
            document.getElementById('weight-education').value = saved.weights.education || 10;
        }
    }
}

function saveRequirements(e) {
    e.preventDefault();
    
    const jobRole = document.getElementById('job-role').value;
    const customRole = document.getElementById('custom-role').value;
    const selectedRole = customRole || jobRole;
    
    if (!selectedRole) {
        showAlert('Please select or enter a job role', 'warning');
        return;
    }
    
    const skillsText = document.getElementById('required-skills').value;
    const requiredSkills = skillsText.split('\n').map(s => s.trim()).filter(s => s);
    
    const requirements = {
        job_role: selectedRole,
        custom_role: customRole,
        required_skills: requiredSkills,
        min_experience: parseFloat(document.getElementById('min-experience').value) || 0,
        min_salary: parseFloat(document.getElementById('min-salary').value) || 0,
        max_salary: parseFloat(document.getElementById('max-salary').value) || 50,
        education: document.getElementById('education').value,
        location: document.getElementById('location').value,
        additional_requirements: document.getElementById('additional-requirements').value,
        weights: {
            skill: parseFloat(document.getElementById('weight-skill').value) || 35,
            experience: parseFloat(document.getElementById('weight-experience').value) || 25,
            role: parseFloat(document.getElementById('weight-role').value) || 15,
            education: parseFloat(document.getElementById('weight-education').value) || 10
        }
    };
    
    AppState.jobRequirements = requirements;
    saveToLocalStorage('jobRequirements', requirements);
    
    showAlert('Requirements saved successfully!', 'success');
}
