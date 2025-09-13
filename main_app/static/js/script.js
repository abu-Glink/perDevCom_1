


//  _______________________Scroll Up Button
const scrollUpBtn = document.getElementById('scrollUpBtn');
window.addEventListener('scroll', () => {
  if (window.scrollY > 300) {
    scrollUpBtn.classList.add('show');
  } else {
    scrollUpBtn.classList.remove('show');
  }
});
scrollUpBtn.addEventListener('click', () => {
  window.scrollTo({ top: 0, behavior: 'smooth' });
});

//  _______________________Scroll Up Button




// _______________________text color chage

// Contact text color change every 5 seconds
const contactText = document.getElementById('contact-dynamic-text');
const colorClasses = [
  'contact-dynamic-color-1',
  'contact-dynamic-color-2',
  'contact-dynamic-color-3',
  'contact-dynamic-color-4'
];
let colorIndex = 0;

function changeContactTextColor() {
  contactText.classList.remove(...colorClasses);
  contactText.classList.add(colorClasses[colorIndex]);
  colorIndex = (colorIndex + 1) % colorClasses.length;
}

// Initial color
changeContactTextColor();
setInterval(changeContactTextColor, 5000);
// _______________________end




// Auto-sliding banner text
const autoText = document.getElementById('auto-text');
const roles = ['Blogger', 'Developer', 'YouTuber', 'ContentCreator'];
let roleIndex = 0;

function slideText() {
  roleIndex = (roleIndex + 1) % roles.length;
  autoText.style.opacity = 0;
  setTimeout(() => {
    autoText.textContent = roles[roleIndex];
    autoText.style.opacity = 1;
  }, 500);
}

setInterval(slideText, 3000); // Change every 3 seconds
// Auto-sliding existing text








// Animated Skill Bars
function animateSkills() {
  const bars = document.querySelectorAll('.bar-fill');
  bars.forEach(bar => {
    const percent = bar.getAttribute('data-percent');
    bar.style.width = percent + '%';
  });
}

// Trigger animation when skills section is in viewport
function isInViewport(element) {
  const rect = element.getBoundingClientRect();
  return (
    rect.top < window.innerHeight && rect.bottom > 0
  );
}

let skillsAnimated = false;
window.addEventListener('scroll', () => {
  const skillsSection = document.querySelector('.skills');
  if (skillsSection && !skillsAnimated && isInViewport(skillsSection)) {
    animateSkills();
    skillsAnimated = true;
  }
});

// Optional: Animate if already in view on load
window.addEventListener('DOMContentLoaded', () => {
  const skillsSection = document.querySelector('.skills');
  if (skillsSection && isInViewport(skillsSection)) {
    animateSkills();
    skillsAnimated = true;
  }
});
// Trigger animation when skills section is in viewport






// for portfolio filter start
document.addEventListener("DOMContentLoaded", function() {
        const filterBtns = document.querySelectorAll('.filter-btn');
        const portfolioItems = document.querySelectorAll('.portfolio_box_item');

        filterBtns.forEach(btn => {
            btn.addEventListener('click', function() {
                filterBtns.forEach(b => b.classList.remove('active'));
                this.classList.add('active');
                const filter = this.getAttribute('data-filter');
                portfolioItems.forEach(item => {
                    if (filter === 'all' || item.getAttribute('data-category') === filter) {
                        item.style.display = '';
                    } else {
                        item.style.display = 'none';
                    }
                });
            });
        });
    });
// for portfolio filter end







// Smooth Scrolling for Navigation Links
const navLinks = document.querySelectorAll('nav a');
navLinks.forEach(link => {
  link.addEventListener('click', function(event) {
    event.preventDefault();
    const targetId = this.getAttribute('href').substring(1);
    const targetSection = document.getElementById(targetId);
    if (targetSection) {
      window.scrollTo({
        top: targetSection.offsetTop - 60, // Adjust for fixed header
        behavior: 'smooth'
      });
    }
  });
});
// Responsive Navbar Toggle
const menuIcon = document.getElementById('menu-icon');
const navbar = document.querySelector('nav ul');
menuIcon.addEventListener('click', () => {
  navbar.classList.toggle('active');
});
window.addEventListener('scroll', () => {
  navbar.classList.remove('active');
});
// End of script.js
