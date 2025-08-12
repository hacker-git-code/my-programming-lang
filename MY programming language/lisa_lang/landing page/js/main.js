// Wait for the DOM to be fully loaded
document.addEventListener('DOMContentLoaded', function() {
    // Mobile Navigation Toggle
    const hamburger = document.querySelector('.hamburger');
    const navLinks = document.querySelector('.nav-links');
    const ctaButton = document.querySelector('.cta-button');
    
    if (hamburger) {
        hamburger.addEventListener('click', function() {
            navLinks.classList.toggle('mobile-active');
            ctaButton.classList.toggle('mobile-active');
            hamburger.classList.toggle('active');
        });
    }
    
    // Animated Typing Effect for the Retro Computer Screen
    const screenContent = document.querySelector('.screen-content');
    if (screenContent) {
        const text = `> Hello, World!
> Welcome to LISA
> The easiest programming language
> to learn and master.
> Start coding today...`;
        
        let i = 0;
        let speed = 50; // typing speed in milliseconds
        
        function typeWriter() {
            if (i < text.length) {
                if (text.charAt(i) === '\n') {
                    screenContent.innerHTML += '<br>';
                } else {
                    screenContent.innerHTML += text.charAt(i);
                }
                i++;
                setTimeout(typeWriter, speed);
            } else {
                // Add blinking cursor at the end
                const cursor = document.createElement('span');
                cursor.className = 'cursor';
                screenContent.appendChild(cursor);
            }
        }
        
        // Start the typing animation
        typeWriter();
    }
    
    // Testimonial Slider
    const dots = document.querySelectorAll('.dot');
    const testimonials = document.querySelectorAll('.testimonial');
    let currentSlide = 0;
    
    // Only initialize if we have testimonials
    if (dots.length > 0 && testimonials.length > 0) {
        // Hide all testimonials except the first one
        for (let i = 1; i < testimonials.length; i++) {
            testimonials[i].style.display = 'none';
        }
        
        // Add click event to dots
        dots.forEach((dot, index) => {
            dot.addEventListener('click', () => {
                showSlide(index);
            });
        });
        
        // Function to show a specific slide
        function showSlide(index) {
            // Hide current slide
            testimonials[currentSlide].style.display = 'none';
            dots[currentSlide].classList.remove('active');
            
            // Show new slide
            testimonials[index].style.display = 'block';
            dots[index].classList.add('active');
            
            // Update current slide
            currentSlide = index;
        }
        
        // Auto-advance slides every 5 seconds
        setInterval(() => {
            let nextSlide = (currentSlide + 1) % testimonials.length;
            showSlide(nextSlide);
        }, 5000);
    }
    
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            
            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // Animate elements when they come into view
    const animateOnScroll = function() {
        const elements = document.querySelectorAll('.feature-card, .step, .testimonial');
        
        elements.forEach(element => {
            const elementPosition = element.getBoundingClientRect().top;
            const screenPosition = window.innerHeight / 1.3;
            
            if (elementPosition < screenPosition) {
                element.classList.add('animate');
            }
        });
    };
    
    // Add animation class to CSS
    const style = document.createElement('style');
    style.textContent = `
        .feature-card, .step, .testimonial {
            opacity: 0;
            transform: translateY(20px);
            transition: opacity 0.5s ease, transform 0.5s ease;
        }
        
        .feature-card.animate, .step.animate, .testimonial.animate {
            opacity: 1;
            transform: translateY(0);
        }
        
        .hamburger.active span:nth-child(1) {
            transform: rotate(45deg) translate(5px, 5px);
        }
        
        .hamburger.active span:nth-child(2) {
            opacity: 0;
        }
        
        .hamburger.active span:nth-child(3) {
            transform: rotate(-45deg) translate(7px, -6px);
        }
        
        .nav-links.mobile-active, .cta-button.mobile-active {
            display: flex;
            flex-direction: column;
            position: absolute;
            top: 70px;
            left: 0;
            width: 100%;
            background-color: var(--dark-color);
            padding: 1rem;
            z-index: 100;
            align-items: center;
        }
        
        .nav-links.mobile-active a {
            margin: 0.5rem 0;
        }
    `;
    document.head.appendChild(style);
    
    // Run the animation check on load and scroll
    window.addEventListener('load', animateOnScroll);
    window.addEventListener('scroll', animateOnScroll);
    
    // Newsletter Form Submission
    const newsletterForm = document.querySelector('.newsletter-form');
    if (newsletterForm) {
        newsletterForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const emailInput = this.querySelector('input[type="email"]');
            const email = emailInput.value.trim();
            
            if (email) {
                // In a real application, you would send this to your backend
                console.log('Subscribed email:', email);
                
                // Show a success message
                const successMessage = document.createElement('p');
                successMessage.textContent = 'Thank you for subscribing!';
                successMessage.style.color = 'white';
                successMessage.style.marginTop = '1rem';
                
                // Clear the form and add success message
                emailInput.value = '';
                this.appendChild(successMessage);
                
                // Remove the message after 3 seconds
                setTimeout(() => {
                    successMessage.remove();
                }, 3000);
            }
        });
    }
});
