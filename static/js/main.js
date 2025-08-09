// Audio Player functionality
let currentAudio = null;
let isPlaying = false;

// Initialize audio player
document.addEventListener('DOMContentLoaded', function() {
    initializeAudioPlayer();
});

function initializeAudioPlayer() {
    const audioPlayer = document.getElementById('audioPlayer');
    const audioElement = document.getElementById('audioElement');
    const playPauseBtn = document.getElementById('playPauseBtn');
    const progress = document.getElementById('progress');
    const progressBar = document.querySelector('.progress-bar');
    const currentTimeDisplay = document.getElementById('currentTime');
    const durationDisplay = document.getElementById('duration');

    if (!audioElement) return;

    // Update progress bar
    audioElement.addEventListener('timeupdate', function() {
        if (audioElement.duration) {
            const progressPercent = (audioElement.currentTime / audioElement.duration) * 100;
            progress.style.width = progressPercent + '%';
            currentTimeDisplay.textContent = formatTime(audioElement.currentTime);
        }
    });

    // Update duration when metadata loads
    audioElement.addEventListener('loadedmetadata', function() {
        durationDisplay.textContent = formatTime(audioElement.duration);
    });

    // Progress bar click handler
    if (progressBar) {
        progressBar.addEventListener('click', function(e) {
            if (audioElement.duration) {
                const clickX = e.offsetX;
                const width = progressBar.offsetWidth;
                const newTime = (clickX / width) * audioElement.duration;
                audioElement.currentTime = newTime;
            }
        });
    }

    // Audio ended handler
    audioElement.addEventListener('ended', function() {
        isPlaying = false;
        updatePlayButton();
    });
}

function playEpisode(audioUrl, title) {
    const audioPlayer = document.getElementById('audioPlayer');
    const audioElement = document.getElementById('audioElement');
    const playerTitle = document.getElementById('playerTitle');

    if (!audioUrl || audioUrl === '#') {
        showToast('عذراً، رابط الحلقة غير متوفر', 'No audio URL available', 'warning');
        return;
    }

    // Show player
    audioPlayer.classList.add('active');
    
    // Set title
    playerTitle.textContent = title;
    
    // Load and play audio
    audioElement.src = audioUrl;
    audioElement.load();
    
    audioElement.play().then(() => {
        isPlaying = true;
        updatePlayButton();
        currentAudio = audioElement;
    }).catch(error => {
        console.error('Error playing audio:', error);
        showToast('خطأ في تشغيل الحلقة', 'Error playing episode', 'error');
    });
}

function togglePlayPause() {
    const audioElement = document.getElementById('audioElement');
    
    if (!audioElement.src) return;

    if (isPlaying) {
        audioElement.pause();
        isPlaying = false;
    } else {
        audioElement.play().then(() => {
            isPlaying = true;
        }).catch(error => {
            console.error('Error playing audio:', error);
            showToast('خطأ في تشغيل الحلقة', 'Error playing episode', 'error');
        });
    }
    
    updatePlayButton();
}

function updatePlayButton() {
    const playPauseBtn = document.getElementById('playPauseBtn');
    const icon = playPauseBtn.querySelector('i');
    
    if (isPlaying) {
        icon.className = 'fas fa-pause';
    } else {
        icon.className = 'fas fa-play';
    }
}

function closePlayer() {
    const audioPlayer = document.getElementById('audioPlayer');
    const audioElement = document.getElementById('audioElement');
    
    audioElement.pause();
    audioElement.src = '';
    audioPlayer.classList.remove('active');
    isPlaying = false;
    updatePlayButton();
    
    // Reset progress
    const progress = document.getElementById('progress');
    const currentTimeDisplay = document.getElementById('currentTime');
    const durationDisplay = document.getElementById('duration');
    
    progress.style.width = '0%';
    currentTimeDisplay.textContent = '00:00';
    durationDisplay.textContent = '00:00';
}

function formatTime(seconds) {
    if (isNaN(seconds)) return '00:00';
    
    const minutes = Math.floor(seconds / 60);
    const remainingSeconds = Math.floor(seconds % 60);
    
    return `${minutes.toString().padStart(2, '0')}:${remainingSeconds.toString().padStart(2, '0')}`;
}

// Toast notification system
function showToast(messageAr, messageEn, type = 'info') {
    // Get current language from document
    const lang = document.documentElement.lang === 'ar' ? 'ar' : 'en';
    const message = lang === 'ar' ? messageAr : messageEn;
    
    // Create toast element
    const toast = document.createElement('div');
    toast.className = `toast-notification toast-${type}`;
    toast.textContent = message;
    
    // Style the toast
    toast.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${type === 'error' ? '#dc3545' : type === 'warning' ? '#ffc107' : '#28a745'};
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        z-index: 9999;
        font-weight: 500;
        max-width: 300px;
        opacity: 0;
        transform: translateX(100%);
        transition: all 0.3s ease;
    `;
    
    document.body.appendChild(toast);
    
    // Animate in
    setTimeout(() => {
        toast.style.opacity = '1';
        toast.style.transform = 'translateX(0)';
    }, 100);
    
    // Remove after 3 seconds
    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateX(100%)';
        setTimeout(() => {
            document.body.removeChild(toast);
        }, 300);
    }, 3000);
}

// Smooth scrolling for anchor links
document.addEventListener('DOMContentLoaded', function() {
    const anchors = document.querySelectorAll('a[href^="#"]');
    
    anchors.forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
});

// Mobile menu handling
document.addEventListener('DOMContentLoaded', function() {
    const navbarToggler = document.querySelector('.navbar-toggler');
    const navbarCollapse = document.querySelector('.navbar-collapse');
    
    if (navbarToggler && navbarCollapse) {
        // Close mobile menu when clicking on a link
        const navLinks = navbarCollapse.querySelectorAll('.nav-link');
        navLinks.forEach(link => {
            link.addEventListener('click', () => {
                if (navbarCollapse.classList.contains('show')) {
                    navbarToggler.click();
                }
            });
        });
    }
});

// Keyboard accessibility for audio player
document.addEventListener('keydown', function(e) {
    // Space bar to play/pause
    if (e.code === 'Space' && document.activeElement.tagName !== 'INPUT' && document.activeElement.tagName !== 'TEXTAREA') {
        e.preventDefault();
        togglePlayPause();
    }
    
    // Escape to close player
    if (e.code === 'Escape') {
        closePlayer();
    }
});

// Intersection Observer for animations
document.addEventListener('DOMContentLoaded', function() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);
    
    // Observe cards for animation
    const cards = document.querySelectorAll('.episode-card, .team-card, .vmv-card, .goal-card, .contact-card, .social-card');
    cards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(card);
    });
});

// Service Worker registration for offline support
if ('serviceWorker' in navigator) {
    window.addEventListener('load', function() {
        navigator.serviceWorker.register('/sw.js').then(function(registration) {
            console.log('ServiceWorker registration successful');
        }, function(err) {
            console.log('ServiceWorker registration failed: ', err);
        });
    });
}

// Download episode functionality
function downloadEpisode(url, filename) {
    if (!url || url === '#') {
        showToast('رابط التحميل غير متوفر', 'Download link not available', 'warning');
        return;
    }
    
    const a = document.createElement('a');
    a.href = url;
    a.download = filename || 'episode.mp3';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    
    showToast('بدء التحميل...', 'Download started...', 'info');
}
