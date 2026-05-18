/* ============================================================
   Novo Farol da Barra — JavaScript Principal
   ============================================================ */

document.addEventListener('DOMContentLoaded', () => {

    /* ----------------------------------------------------------
       1. Navbar — scroll effect & mobile toggle
    ---------------------------------------------------------- */
    const navbar = document.getElementById('navbar');
    const mobileToggle = document.getElementById('mobile-toggle');
    const navLinks = document.getElementById('nav-links');

    const handleScroll = () => {
        if (window.scrollY > 60) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    };
    window.addEventListener('scroll', handleScroll);
    handleScroll();

    if (mobileToggle) {
        mobileToggle.addEventListener('click', () => {
            navLinks.classList.toggle('active');
            mobileToggle.classList.toggle('active');
        });
    }

    document.querySelectorAll('.nav-links a').forEach(link => {
        link.addEventListener('click', () => {
            navLinks.classList.remove('active');
            mobileToggle.classList.remove('active');
        });
    });

    /* ----------------------------------------------------------
       2. Smooth scrolling for anchor links
    ---------------------------------------------------------- */
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                const navHeight = navbar.offsetHeight;
                const targetPos = target.getBoundingClientRect().top + window.scrollY - navHeight - 20;
                window.scrollTo({ top: targetPos, behavior: 'smooth' });
            }
        });
    });

    /* ----------------------------------------------------------
       3. Scroll-reveal animations
    ---------------------------------------------------------- */
    const revealElements = document.querySelectorAll('.reveal');
    const revealObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('revealed');
                revealObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    revealElements.forEach(el => revealObserver.observe(el));

    /* ----------------------------------------------------------
       4. Counter animation
    ---------------------------------------------------------- */
    const counters = document.querySelectorAll('.counter');
    let countersDone = false;

    const animateCounters = () => {
        if (countersDone) return;
        counters.forEach(counter => {
            const target = +counter.getAttribute('data-target');
            const suffix = counter.getAttribute('data-suffix') || '';
            const duration = 2000;
            const step = target / (duration / 16);
            let current = 0;
            const tick = () => {
                current += step;
                if (current >= target) {
                    counter.textContent = target.toLocaleString('pt-BR') + suffix;
                    return;
                }
                counter.textContent = Math.floor(current).toLocaleString('pt-BR') + suffix;
                requestAnimationFrame(tick);
            };
            tick();
        });
        countersDone = true;
    };

    if (counters.length) {
        const statsSection = counters[0].closest('section') || counters[0].parentElement;
        const statsObserver = new IntersectionObserver((entries) => {
            if (entries[0].isIntersecting) animateCounters();
        }, { threshold: 0.3 });
        statsObserver.observe(statsSection);
    }

    /* ----------------------------------------------------------
       5. Avaliações — carousel
    ---------------------------------------------------------- */
    const reviewTrack = document.getElementById('review-track');
    const reviewPrev = document.getElementById('review-prev');
    const reviewNext = document.getElementById('review-next');
    const reviewDots = document.querySelectorAll('.review-dot');

    if (reviewTrack) {
        let currentReview = 0;
        const reviewCards = reviewTrack.querySelectorAll('.review-card');
        const totalReviews = reviewCards.length;

        const goToReview = (index) => {
            currentReview = ((index % totalReviews) + totalReviews) % totalReviews;
            reviewTrack.style.transform = `translateX(-${currentReview * 100}%)`;
            reviewDots.forEach((dot, i) => {
                dot.classList.toggle('active', i === currentReview);
            });
        };

        if (reviewPrev) reviewPrev.addEventListener('click', () => goToReview(currentReview - 1));
        if (reviewNext) reviewNext.addEventListener('click', () => goToReview(currentReview + 1));

        reviewDots.forEach((dot, i) => {
            dot.addEventListener('click', () => goToReview(i));
        });

        let reviewInterval = setInterval(() => goToReview(currentReview + 1), 5000);
        reviewTrack.addEventListener('mouseenter', () => clearInterval(reviewInterval));
        reviewTrack.addEventListener('mouseleave', () => {
            reviewInterval = setInterval(() => goToReview(currentReview + 1), 5000);
        });
    }

    /* ----------------------------------------------------------
       6. Back-to-top button
    ---------------------------------------------------------- */
    const backToTop = document.getElementById('back-to-top');
    if (backToTop) {
        window.addEventListener('scroll', () => {
            backToTop.classList.toggle('visible', window.scrollY > 500);
        });
        backToTop.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    /* ----------------------------------------------------------
       7. Parallax effect on hero
    ---------------------------------------------------------- */
    const hero = document.getElementById('hero');
    if (hero) {
        window.addEventListener('scroll', () => {
            const scrolled = window.scrollY;
            hero.style.backgroundPositionY = `${scrolled * 0.4}px`;
        });
    }

    /* ----------------------------------------------------------
       8. Typing effect on hero subtitle
    ---------------------------------------------------------- */
    const typingEl = document.getElementById('hero-typing');
    if (typingEl) {
        const phrases = [
            'Comida caseira com sabor de verdade',
            'Prato Feito bem servido e preço justo',
            'Delivery rápido pelo iFood',
            'Aberto todos os dias das 08h às 22h'
        ];
        let phraseIdx = 0;
        let charIdx = 0;
        let deleting = false;

        const typeSpeed = 60;
        const deleteSpeed = 30;
        const pauseEnd = 2000;
        const pauseStart = 500;

        const type = () => {
            const current = phrases[phraseIdx];
            if (!deleting) {
                typingEl.textContent = current.substring(0, charIdx + 1);
                charIdx++;
                if (charIdx === current.length) {
                    deleting = true;
                    setTimeout(type, pauseEnd);
                    return;
                }
                setTimeout(type, typeSpeed);
            } else {
                typingEl.textContent = current.substring(0, charIdx - 1);
                charIdx--;
                if (charIdx === 0) {
                    deleting = false;
                    phraseIdx = (phraseIdx + 1) % phrases.length;
                    setTimeout(type, pauseStart);
                    return;
                }
                setTimeout(type, deleteSpeed);
            }
        };
        setTimeout(type, 1000);
    }

});
