// ============================================
// AUTH.JS - Login & Registration Functionality
// ============================================

document.addEventListener('DOMContentLoaded', function() {
    console.log('Auth page loaded successfully');
    
    // Auto-dismiss messages after 5 seconds
    const messages = document.querySelectorAll('.alert');
    messages.forEach(message => {
        setTimeout(() => {
            message.style.transition = 'opacity 0.5s ease';
            message.style.opacity = '0';
            setTimeout(() => {
                message.remove();
            }, 500);
        }, 5000);
    });
});

// ============================================
// PASSWORD VISIBILITY TOGGLE
// ============================================

function togglePassword(inputId) {
    const input = document.getElementById(inputId);
    const icon = document.getElementById(`${inputId}-eye`);
    
    if (input.type === 'password') {
        input.type = 'text';
        icon.classList.remove('fa-eye');
        icon.classList.add('fa-eye-slash');
    } else {
        input.type = 'password';
        icon.classList.remove('fa-eye-slash');
        icon.classList.add('fa-eye');
    }
}

// ============================================
// PASSWORD STRENGTH CHECKER
// ============================================

function checkPasswordStrength() {
    const password = document.getElementById('password').value;
    const strengthFill = document.getElementById('strengthFill');
    const strengthText = document.getElementById('strengthText');
    
    if (!strengthFill || !strengthText) return;
    
    let strength = 0;
    let strengthLabel = '';
    
    // Check password criteria
    if (password.length >= 8) strength += 25;
    if (password.length >= 12) strength += 25;
    if (/[a-z]/.test(password) && /[A-Z]/.test(password)) strength += 25;
    if (/\d/.test(password)) strength += 15;
    if (/[^a-zA-Z\d]/.test(password)) strength += 10;
    
    // Remove existing classes
    strengthFill.classList.remove('weak', 'medium', 'strong');
    
    // Set strength level and styling
    if (strength < 40) {
        strengthLabel = 'Weak';
        strengthFill.classList.add('weak');
        strengthText.innerHTML = 'Password strength: <span style="color: #f56565;">Weak</span>';
    } else if (strength < 70) {
        strengthLabel = 'Medium';
        strengthFill.classList.add('medium');
        strengthText.innerHTML = 'Password strength: <span style="color: #ed8936;">Medium</span>';
    } else {
        strengthLabel = 'Strong';
        strengthFill.classList.add('strong');
        strengthText.innerHTML = 'Password strength: <span style="color: #48bb78;">Strong</span>';
    }
    
    // Also check password match when typing
    checkPasswordMatch();
}

// ============================================
// PASSWORD MATCH CHECKER
// ============================================

function checkPasswordMatch() {
    const password = document.getElementById('password');
    const confirmPassword = document.getElementById('confirm_password');
    const matchIndicator = document.getElementById('passwordMatch');
    
    if (!password || !confirmPassword || !matchIndicator) return;
    
    if (confirmPassword.value === '') {
        matchIndicator.textContent = '';
        matchIndicator.classList.remove('match', 'no-match');
        return;
    }
    
    if (password.value === confirmPassword.value) {
        matchIndicator.textContent = '✓ Passwords match';
        matchIndicator.classList.remove('no-match');
        matchIndicator.classList.add('match');
    } else {
        matchIndicator.textContent = '✗ Passwords do not match';
        matchIndicator.classList.remove('match');
        matchIndicator.classList.add('no-match');
    }
}

// ============================================
// FORM VALIDATION
// ============================================

// Login Form Validation
const loginForm = document.getElementById('loginForm');
if (loginForm) {
    loginForm.addEventListener('submit', function(e) {
        const username = document.getElementById('username').value.trim();
        const password = document.getElementById('password').value;
        
        if (!username || !password) {
            e.preventDefault();
            alert('Please fill in all required fields');
            return false;
        }
    });
}

// Registration Form Validation
const registerForm = document.getElementById('registerForm');
if (registerForm) {
    registerForm.addEventListener('submit', function(e) {
        const username = document.getElementById('username').value.trim();
        const email = document.getElementById('email').value.trim();
        const password = document.getElementById('password').value;
        const confirmPassword = document.getElementById('confirm_password').value;
        const terms = document.getElementById('terms').checked;
        
        // Check required fields
        if (!username || !email || !password || !confirmPassword) {
            e.preventDefault();
            alert('Please fill in all required fields (marked with *)');
            return false;
        }
        
        // Check password length
        if (password.length < 8) {
            e.preventDefault();
            alert('Password must be at least 8 characters long');
            return false;
        }
        
        // Check password match
        if (password !== confirmPassword) {
            e.preventDefault();
            alert('Passwords do not match!');
            return false;
        }
        
        // Check terms acceptance
        if (!terms) {
            e.preventDefault();
            alert('Please accept the Terms & Conditions');
            return false;
        }
        
        // Show loading state
        const submitBtn = document.getElementById('registerBtn');
        if (submitBtn) {
            submitBtn.disabled = true;
            submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Creating Account...';
        }
    });
}

// ============================================
// EMAIL VALIDATION
// ============================================

function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

// Real-time email validation
const emailInput = document.getElementById('email');
if (emailInput) {
    emailInput.addEventListener('blur', function() {
        const email = this.value.trim();
        if (email && !validateEmail(email)) {
            this.style.borderColor = '#f56565';
            // You can add error message here
        } else {
            this.style.borderColor = '#e2e8f0';
        }
    });
}

// ============================================
// USERNAME VALIDATION (no spaces, special chars)
// ============================================

const usernameInput = document.getElementById('username');
if (usernameInput) {
    usernameInput.addEventListener('input', function() {
        // Remove spaces and special characters
        this.value = this.value.replace(/[^a-zA-Z0-9_]/g, '');
    });
}

// ============================================
// PHONE NUMBER FORMATTING
// ============================================

const phoneInput = document.getElementById('phone_number');
if (phoneInput) {
    phoneInput.addEventListener('input', function(e) {
        // Allow only numbers, +, -, and spaces
        this.value = this.value.replace(/[^\d\+\-\s]/g, '');
    });
}

// ============================================
// SMOOTH ANIMATIONS ON LOAD
// ============================================

window.addEventListener('load', function() {
    const authCard = document.querySelector('.auth-card');
    if (authCard) {
        authCard.style.opacity = '0';
        authCard.style.transform = 'translateY(30px)';
        
        setTimeout(() => {
            authCard.style.transition = 'all 0.6s ease';
            authCard.style.opacity = '1';
            authCard.style.transform = 'translateY(0)';
        }, 100);
    }
});

// ============================================
// ENTER KEY SUBMISSION
// ============================================

document.addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        const activeForm = document.activeElement.closest('form');
        if (activeForm) {
            const submitBtn = activeForm.querySelector('button[type="submit"]');
            if (submitBtn && !submitBtn.disabled) {
                submitBtn.click();
            }
        }
    }
});