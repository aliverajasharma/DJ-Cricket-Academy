// static/js/script.js
$(document).ready(function() {
    // Initialize components
    initializeComponents();
    
    // Session countdown timers
    initializeCountdowns();
    
    // Form validations
    initializeFormValidations();
    
    // Gallery functionality
    initializeGallery();
    
    // Dashboard charts
    initializeCharts();
});

function initializeComponents() {
    // Tooltips
    $('[data-bs-toggle="tooltip"]').tooltip();
    
    // Popovers
    $('[data-bs-toggle="popover"]').popover();
    
    // Auto-dismiss alerts
    $('.alert-auto-dismiss').delay(5000).fadeOut(300);
    
    // Image preview
    $('.image-preview-input').on('change', function() {
        const input = this;
        const preview = $(this).siblings('.image-preview');
        
        if (input.files && input.files[0]) {
            const reader = new FileReader();
            reader.onload = function(e) {
                preview.attr('src', e.target.result).removeClass('d-none');
            };
            reader.readAsDataURL(input.files[0]);
        }
    });
}

function initializeCountdowns() {
    $('.countdown-timer').each(function() {
        const endTime = new Date($(this).data('end-time'));
        const timerElement = $(this);
        
        function updateTimer() {
            const now = new Date();
            const timeLeft = endTime - now;
            
            if (timeLeft > 0) {
                const days = Math.floor(timeLeft / (1000 * 60 * 60 * 24));
                const hours = Math.floor((timeLeft % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
                const minutes = Math.floor((timeLeft % (1000 * 60 * 60)) / (1000 * 60));
                const seconds = Math.floor((timeLeft % (1000 * 60)) / 1000);
                
                timerElement.html(`
                    <div class="d-flex justify-content-center">
                        <div class="text-center mx-2">
                            <div class="display-6 fw-bold">${days.toString().padStart(2, '0')}</div>
                            <small>Days</small>
                        </div>
                        <div class="text-center mx-2">
                            <div class="display-6 fw-bold">${hours.toString().padStart(2, '0')}</div>
                            <small>Hours</small>
                        </div>
                        <div class="text-center mx-2">
                            <div class="display-6 fw-bold">${minutes.toString().padStart(2, '0')}</div>
                            <small>Mins</small>
                        </div>
                        <div class="text-center mx-2">
                            <div class="display-6 fw-bold">${seconds.toString().padStart(2, '0')}</div>
                            <small>Secs</small>
                        </div>
                    </div>
                `);
            } else {
                timerElement.html('<div class="alert alert-info">Session has started</div>');
                clearInterval(timerInterval);
            }
        }
        
        updateTimer();
        const timerInterval = setInterval(updateTimer, 1000);
    });
}

function initializeFormValidations() {
    // Password strength indicator
    $('#id_password1').on('input', function() {
        const password = $(this).val();
        const strength = checkPasswordStrength(password);
        updatePasswordStrengthIndicator(strength);
    });
    
    // Confirm password matching
    $('#id_password2').on('input', function() {
        const password1 = $('#id_password1').val();
        const password2 = $(this).val();
        
        if (password1 !== password2) {
            $(this).addClass('is-invalid');
            $(this).siblings('.invalid-feedback').text('Passwords do not match');
        } else {
            $(this).removeClass('is-invalid');
        }
    });
    
    // Date validation - future dates only
    $('input[type="date"]').on('change', function() {
        const selectedDate = new Date($(this).val());
        const today = new Date();
        today.setHours(0, 0, 0, 0);
        
        if (selectedDate < today) {
            $(this).addClass('is-invalid');
            $(this).siblings('.invalid-feedback').text('Date cannot be in the past');
        } else {
            $(this).removeClass('is-invalid');
        }
    });
    
    // Time validation - end time after start time
    $('.time-end').on('change', function() {
        const startTime = $('.time-start').val();
        const endTime = $(this).val();
        
        if (startTime && endTime && startTime >= endTime) {
            $(this).addClass('is-invalid');
            $(this).siblings('.invalid-feedback').text('End time must be after start time');
        } else {
            $(this).removeClass('is-invalid');
        }
    });
    
    // Phone number validation
    $('input[type="tel"]').on('input', function() {
        const phone = $(this).val();
        const phoneRegex = /^[0-9]{10}$/;
        
        if (!phoneRegex.test(phone)) {
            $(this).addClass('is-invalid');
            $(this).siblings('.invalid-feedback').text('Please enter a valid 10-digit phone number');
        } else {
            $(this).removeClass('is-invalid');
        }
    });
    
    // Email validation
    $('input[type="email"]').on('blur', function() {
        const email = $(this).val();
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        
        if (email && !emailRegex.test(email)) {
            $(this).addClass('is-invalid');
            $(this).siblings('.invalid-feedback').text('Please enter a valid email address');
        } else {
            $(this).removeClass('is-invalid');
        }
    });
}

function checkPasswordStrength(password) {
    let strength = 0;
    
    if (password.length >= 8) strength++;
    if (/[a-z]/.test(password)) strength++;
    if (/[A-Z]/.test(password)) strength++;
    if (/[0-9]/.test(password)) strength++;
    if (/[^a-zA-Z0-9]/.test(password)) strength++;
    
    return strength;
}

function updatePasswordStrengthIndicator(strength) {
    const indicator = $('#password-strength');
    const text = $('#password-strength-text');
    
    indicator.removeClass('bg-danger bg-warning bg-info bg-success');
    text.removeClass('text-danger text-warning text-info text-success');
    
    switch(strength) {
        case 0:
        case 1:
            indicator.addClass('bg-danger').css('width', '20%');
            text.addClass('text-danger').text('Very Weak');
            break;
        case 2:
            indicator.addClass('bg-warning').css('width', '40%');
            text.addClass('text-warning').text('Weak');
            break;
        case 3:
            indicator.addClass('bg-info').css('width', '60%');
            text.addClass('text-info').text('Fair');
            break;
        case 4:
            indicator.addClass('bg-info').css('width', '80%');
            text.addClass('text-info').text('Good');
            break;
        case 5:
            indicator.addClass('bg-success').css('width', '100%');
            text.addClass('text-success').text('Strong');
            break;
    }
}

function initializeGallery() {
    // Filter functionality
    $('.gallery-filter').click(function(e) {
        e.preventDefault();
        const filter = $(this).data('filter');
        
        $('.gallery-filter').removeClass('active');
        $(this).addClass('active');
        
        if (filter === 'all') {
            $('.gallery-item').show();
        } else {
            $('.gallery-item').hide();
            $(`.gallery-item[data-category="${filter}"]`).show();
        }
    });
    
    // Lightbox
    $('.gallery-item img').click(function() {
        const src = $(this).attr('src');
        const title = $(this).attr('alt');
        
        $('#lightboxImage').attr('src', src);
        $('#lightboxTitle').text(title);
        $('#lightboxModal').modal('show');
    });
    
    // Load more
    $('#load-more').click(function() {
        const hiddenItems = $('.gallery-item:hidden');
        hiddenItems.slice(0, 8).show();
        
        if ($('.gallery-item:hidden').length === 0) {
            $(this).hide();
        }
    });
}

function initializeCharts() {
    // Performance Chart
    if ($('#performanceChart').length) {
        const ctx = $('#performanceChart')[0].getContext('2d');
        new Chart(ctx, {
            type: 'radar',
            data: {
                labels: ['Batting', 'Bowling', 'Fielding', 'Fitness', 'Theory'],
                datasets: [{
                    label: 'Current Scores',
                    data: [85, 70, 90, 75, 80],
                    backgroundColor: 'rgba(26, 95, 180, 0.2)',
                    borderColor: 'rgba(26, 95, 180, 1)',
                    borderWidth: 2,
                    pointBackgroundColor: 'rgba(26, 95, 180, 1)'
                }]
            },
            options: {
                scale: {
                    ticks: {
                        beginAtZero: true,
                        max: 100
                    }
                }
            }
        });
    }
    
    // Attendance Chart
    if ($('#attendanceChart').length) {
        const ctx = $('#attendanceChart')[0].getContext('2d');
        new Chart(ctx, {
            type: 'line',
            data: {
                labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
                datasets: [{
                    label: 'Attendance %',
                    data: [85, 88, 90, 82, 95, 92],
                    borderColor: 'rgba(26, 95, 180, 1)',
                    backgroundColor: 'rgba(26, 95, 180, 0.1)',
                    borderWidth: 2,
                    fill: true
                }]
            },
            options: {
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100
                    }
                }
            }
        });
    }
    
    // Progress Chart
    if ($('#progressChart').length) {
        const ctx = $('#progressChart')[0].getContext('2d');
        new Chart(ctx, {
            type: 'bar',
            data: {
                labels: ['Batting', 'Bowling', 'Fielding', 'Fitness', 'Theory'],
                datasets: [{
                    label: 'Scores',
                    data: [85, 70, 90, 75, 80],
                    backgroundColor: [
                        'rgba(220, 53, 69, 0.8)',
                        'rgba(40, 167, 69, 0.8)',
                        'rgba(23, 162, 184, 0.8)',
                        'rgba(255, 193, 7, 0.8)',
                        'rgba(26, 95, 180, 0.8)'
                    ]
                }]
            },
            options: {
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100
                    }
                }
            }
        });
    }
}

// Utility Functions
function formatDate(date) {
    return new Date(date).toLocaleDateString('en-US', {
        weekday: 'short',
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}

function formatTime(time) {
    return new Date('1970-01-01T' + time + 'Z').toLocaleTimeString('en-US', {
        hour: '2-digit',
        minute: '2-digit'
    });
}

function showToast(message, type = 'success') {
    toastr[type](message);
}

function confirmAction(message) {
    return confirm(message);
}

// Ajax Functions
function registerForSession(sessionId) {
    if (!confirmAction('Are you sure you want to register for this session?')) {
        return;
    }
    
    $.ajax({
        url: `/session/register/${sessionId}/`,
        method: 'POST',
        data: {
            csrfmiddlewaretoken: $('input[name="csrfmiddlewaretoken"]').val()
        },
        beforeSend: function() {
            $('#registerBtn').html('<i class="fas fa-spinner fa-spin me-2"></i> Registering...');
            $('#registerBtn').prop('disabled', true);
        },
        success: function(response) {
            showToast('Successfully registered for the session!');
            setTimeout(function() {
                window.location.href = '/dashboard/student/';
            }, 1500);
        },
        error: function(xhr) {
            showToast(xhr.responseJSON.error || 'Registration failed', 'error');
            $('#registerBtn').html('<i class="fas fa-user-plus me-2"></i> Register Now');
            $('#registerBtn').prop('disabled', false);
        }
    });
}

function markAttendance(studentId, sessionId, status) {
    $.ajax({
        url: `/api/attendance/mark/`,
        method: 'POST',
        data: {
            student_id: studentId,
            session_id: sessionId,
            status: status,
            csrfmiddlewaretoken: $('input[name="csrfmiddlewaretoken"]').val()
        },
        success: function(response) {
            showToast('Attendance marked successfully!');
        },
        error: function() {
            showToast('Failed to mark attendance', 'error');
        }
    });
}

// Export functions for global use
window.CricketAcademy = {
    formatDate,
    formatTime,
    showToast,
    confirmAction,
    registerForSession,
    markAttendance
};