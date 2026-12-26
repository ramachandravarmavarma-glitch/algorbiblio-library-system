// AlgorBiblio Main Client JavaScript
// Enhanced with Ripple Physics, 3D Card Tilts, and Easing Counters
document.addEventListener("DOMContentLoaded", function () {
    // 1. Auto-dismiss alert banners after 5 seconds with fade
    const alerts = document.querySelectorAll('.alert-dismissible');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            if (bsAlert) bsAlert.close();
        }, 5000);
    });

    // 2. Button Click Ripple Physics
    document.querySelectorAll('.btn').forEach(button => {
        button.addEventListener('click', function (e) {
            const rect = this.getBoundingClientRect();
            const circle = document.createElement('span');
            const diameter = Math.max(rect.width, rect.height);
            const radius = diameter / 2;

            circle.style.width = circle.style.height = `${diameter}px`;
            circle.style.left = `${e.clientX - rect.left - radius}px`;
            circle.style.top = `${e.clientY - rect.top - radius}px`;
            circle.classList.add('ripple-circle');

            const existingRipple = this.querySelector('.ripple-circle');
            if (existingRipple) {
                existingRipple.remove();
            }

            this.appendChild(circle);
            setTimeout(() => circle.remove(), 600);
        });
    });

    // 3. Subtle 3D Card Tilt on Interactive Cards
    const interactiveCards = document.querySelectorAll('.glass-card-interactive');
    interactiveCards.forEach(card => {
        card.addEventListener('mousemove', function (e) {
            const rect = this.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            const centerX = rect.width / 2;
            const centerY = rect.height / 2;

            const rotateX = ((y - centerY) / centerY) * -6; // max 6 deg
            const rotateY = ((x - centerX) / centerX) * 6;  // max 6 deg

            this.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateY(-8px) scale(1.02)`;
        });

        card.addEventListener('mouseleave', function () {
            this.style.transform = '';
        });
    });

    // 4. Animated Number Counters on Dashboard
    function animateValue(obj, start, end, duration) {
        if (!obj) return;
        let startTimestamp = null;
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);
            // Ease-out cubic formula
            const easeOutProgress = 1 - Math.pow(1 - progress, 3);
            const currentVal = Math.floor(easeOutProgress * (end - start) + start);
            obj.innerHTML = currentVal;
            if (progress < 1) {
                window.requestAnimationFrame(step);
            } else {
                obj.innerHTML = end;
            }
        };
        window.requestAnimationFrame(step);
    }

    const statTotal = document.getElementById('stat-total-books');
    const statAvail = document.getElementById('stat-avail-books');
    const statIssued = document.getElementById('stat-issued-books');
    const statAuthors = document.getElementById('stat-total-authors');

    if (statTotal && statAvail) {
        const valTotal = parseInt(statTotal.textContent.trim(), 10) || 0;
        const valAvail = parseInt(statAvail.textContent.trim(), 10) || 0;
        const valIssued = parseInt(statIssued.textContent.trim(), 10) || 0;
        const valAuthors = parseInt(statAuthors.textContent.trim(), 10) || 0;

        statTotal.textContent = '0';
        statAvail.textContent = '0';
        statIssued.textContent = '0';
        statAuthors.textContent = '0';

        setTimeout(() => {
            animateValue(statTotal, 0, valTotal, 1200);
            animateValue(statAvail, 0, valAvail, 1200);
            animateValue(statIssued, 0, valIssued, 1200);
            animateValue(statAuthors, 0, valAuthors, 1200);
        }, 200);
    }
});
