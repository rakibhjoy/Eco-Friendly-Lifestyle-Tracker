/* ============================================
   EcoTracker - Main JavaScript
   ============================================ */

document.addEventListener('DOMContentLoaded', function() {

    // ─── Mobile Menu Toggle ───
    const mobileMenuBtn = document.getElementById('mobile-menu-btn');
    const mobileMenu = document.getElementById('mobile-menu');

    if (mobileMenuBtn && mobileMenu) {
        mobileMenuBtn.addEventListener('click', function() {
            mobileMenu.classList.toggle('hidden');
            const icon = mobileMenuBtn.querySelector('i');
            if (icon) {
                icon.classList.toggle('fa-bars');
                icon.classList.toggle('fa-times');
            }
        });
    }

    // ─── Auto-dismiss flash messages after 5 seconds ───
    const alerts = document.querySelectorAll('[data-auto-dismiss]');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.transition = 'opacity 0.5s ease';
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 500);
        }, 5000);
    });

    // ─── Confirm delete actions ───
    document.querySelectorAll('[data-confirm]').forEach(el => {
        el.addEventListener('click', function(e) {
            if (!confirm(this.dataset.confirm || 'Are you sure?')) {
                e.preventDefault();
            }
        });
    });

    // ─── Animate numbers on scroll ───
    const animateCounters = () => {
        document.querySelectorAll('[data-counter]').forEach(counter => {
            const target = parseFloat(counter.dataset.counter);
            const duration = 1000;
            const start = 0;
            const startTime = performance.now();

            function update(currentTime) {
                const elapsed = currentTime - startTime;
                const progress = Math.min(elapsed / duration, 1);
                const eased = 1 - Math.pow(1 - progress, 3); // ease out cubic
                const current = start + (target - start) * eased;
                counter.textContent = current.toFixed(1);

                if (progress < 1) {
                    requestAnimationFrame(update);
                } else {
                    counter.textContent = target;
                }
            }

            requestAnimationFrame(update);
        });
    };

    // Run counter animation if elements exist
    if (document.querySelector('[data-counter]')) {
        animateCounters();
    }

    // ─── Tooltip initialization ───
    document.querySelectorAll('[title]').forEach(el => {
        el.addEventListener('mouseenter', function() {
            this.dataset.originalTitle = this.title;
            this.title = '';
        });
        el.addEventListener('mouseleave', function() {
            if (this.dataset.originalTitle) {
                this.title = this.dataset.originalTitle;
            }
        });
    });

    // ─── Fade-in on scroll ───
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const fadeObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
                fadeObserver.unobserve(entry.target);
            }
        });
    }, observerOptions);

    document.querySelectorAll('.animate-on-scroll').forEach(el => {
        fadeObserver.observe(el);
    });

    // ─── Set default date to today for date inputs ───
    document.querySelectorAll('input[type="date"]').forEach(input => {
        if (!input.value) {
            const today = new Date().toISOString().split('T')[0];
            input.value = today;
        }
    });

    // ─── Smooth scroll for anchor links ───
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });

    console.log('🌍 EcoTracker loaded successfully!');
});
