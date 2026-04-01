import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

new_css = """<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;700;900&display=swap');

:root {
  --bg-color: #030305;
  --text-main: #ffffff;
  --text-muted: #8b8b99;
  --accent-1: #ff0055;
  --accent-2: #4d00ff;
  --accent-3: #00f0ff;
  --glass-bg: rgba(255, 255, 255, 0.03);
  --glass-border: rgba(255, 255, 255, 0.08);
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
  font-family: 'Outfit', sans-serif;
  cursor: none;
}

body {
  background-color: var(--bg-color);
  color: var(--text-main);
  overflow-x: hidden;
  position: relative;
  line-height: 1.6;
}

/* Background Mesh */
.bg-mesh {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  z-index: -1;
  overflow: hidden;
  background: var(--bg-color);
}
.mesh-blob {
  position: absolute;
  filter: blur(120px);
  border-radius: 50%;
  opacity: 0.6;
  animation: float 20s infinite ease-in-out alternate;
}
.mesh-1 { top: -10%; left: -10%; width: 50vw; height: 50vw; background: var(--accent-1); animation-delay: 0s; }
.mesh-2 { bottom: -20%; right: -10%; width: 60vw; height: 60vw; background: var(--accent-2); animation-delay: -5s; }
.mesh-3 { top: 40%; left: 30%; width: 40vw; height: 40vw; background: var(--accent-3); animation-delay: -10s; }

@keyframes float {
  0% { transform: translate(0, 0) scale(1); }
  50% { transform: translate(10%, 10%) scale(1.1); }
  100% { transform: translate(-5%, 5%) scale(0.9); }
}

/* Custom Cursor */
.cursor-dot,
.cursor-outline {
  position: fixed;
  top: 0; left: 0;
  transform: translate(-50%, -50%);
  border-radius: 50%;
  z-index: 9999;
  pointer-events: none;
}
.cursor-dot {
  width: 8px;
  height: 8px;
  background-color: var(--text-main);
}
.cursor-outline {
  width: 40px;
  height: 40px;
  border: 1px solid rgba(255,255,255,0.5);
  transition: width 0.2s, height 0.2s, background-color 0.2s;
}

::-webkit-scrollbar { width: 10px; }
::-webkit-scrollbar-track { background: var(--bg-color); }
::-webkit-scrollbar-thumb { background: var(--glass-border); border-radius: 5px; }
::-webkit-scrollbar-thumb:hover { background: var(--accent-1); }

.container {
  max-width: 1300px;
  margin: 0 auto;
  padding: 0 5%;
}

a {
  color: var(--text-main);
  text-decoration: none;
  cursor: none;
}

nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem 5%;
  position: fixed;
  width: 100%;
  top: 0;
  z-index: 100;
  background: rgba(3, 3, 5, 0.4);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-bottom: 1px solid var(--glass-border);
}

.logo {
  display: flex;
  align-items: center;
  gap: 15px;
  font-weight: 900;
  font-size: 1.8rem;
  letter-spacing: 2px;
  text-transform: uppercase;
}

.logo-circle {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: linear-gradient(45deg, var(--accent-1), var(--accent-2));
  box-shadow: 0 0 20px rgba(255, 0, 85, 0.5);
}

.nav-links {
  display: flex;
  gap: 2rem;
  list-style: none;
}

.nav-links a {
  font-size: 1rem;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 1px;
  position: relative;
  transition: color 0.3s;
}

.nav-links a::after {
  content: '';
  position: absolute;
  width: 0%;
  height: 2px;
  bottom: -4px;
  left: 0;
  background: var(--accent-3);
  transition: width 0.3s cubic-bezier(0.25, 1, 0.5, 1);
}

.nav-links a:hover { color: var(--accent-3); }
.nav-links a:hover::after { width: 100%; }

.mobile-menu { display: none; font-size: 1.5rem; }

.hero {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding-top: 80px;
  position: relative;
}

.hero-logo { margin-bottom: 2rem; }

.hero-circle-logo {
  width: 120px;
  height: 120px;
  margin: 0 auto;
  border-radius: 50%;
  background: linear-gradient(135deg, var(--accent-1), var(--accent-2));
  box-shadow: 0 0 40px rgba(77, 0, 255, 0.6);
  display: flex;
  justify-content: center;
  align-items: center;
  position: relative;
}

.hero-circle-logo::after {
  content: "IC";
  font-size: 3rem;
  font-weight: 900;
}

.hero h1 {
  font-size: clamp(3rem, 8vw, 6rem);
  font-weight: 900;
  text-transform: uppercase;
  line-height: 1.1;
  background: linear-gradient(to right, #fff, rgba(255,255,255,0.3));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  margin-bottom: 1.5rem;
}

.tagline {
  display: flex;
  justify-content: center;
  gap: 1rem;
  flex-wrap: wrap;
  margin-bottom: 2rem;
}

.tagline span {
  padding: 0.5rem 1.5rem;
  border-radius: 100px;
  background: var(--glass-bg);
  border: 1px solid var(--glass-border);
  font-weight: 600;
  letter-spacing: 1px;
  backdrop-filter: blur(10px);
  box-shadow: 0 4px 15px rgba(0,0,0,0.2);
  transition: transform 0.3s;
}

.tagline span:hover {
  transform: translateY(-5px);
  border-color: var(--accent-3);
  box-shadow: 0 0 20px rgba(0, 240, 255, 0.2);
}

.hero p {
  font-size: 1.2rem;
  color: var(--text-muted);
  max-width: 600px;
  margin: 0 auto;
}

.section-title {
  font-size: clamp(2rem, 5vw, 3.5rem);
  font-weight: 900;
  text-transform: uppercase;
  margin-bottom: 3rem;
  display: flex;
  align-items: center;
  gap: 1rem;
}
.section-title i {
  color: var(--accent-1);
}

.grid-3 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
  margin-bottom: 4rem;
}

.card {
  background: rgba(255, 255, 255, 0.02);
  border: 1px solid var(--glass-border);
  border-radius: 20px;
  padding: 2.5rem;
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
  position: relative;
  overflow: hidden;
  transform-style: preserve-3d;
}

.card::before {
  content: '';
  position: absolute;
  top: 0; left: -100%;
  width: 50%;
  height: 100%;
  background: linear-gradient(to right, transparent, rgba(255,255,255,0.05), transparent);
  transform: skewX(-20deg);
  transition: left 0.5s ease;
}

.card:hover::before {
  left: 150%;
}

.card:hover {
  border-color: rgba(255, 255, 255, 0.15);
  box-shadow: 0 20px 40px rgba(0,0,0,0.4), 0 0 40px rgba(77, 0, 255, 0.1);
  z-index: 10;
}

.card i {
  font-size: 2.5rem;
  background: linear-gradient(135deg, var(--accent-1), var(--accent-2));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  margin-bottom: 1.5rem;
  transform: translateZ(30px);
  display: inline-block;
}

.card h3 {
  font-size: 1.5rem;
  font-weight: 700;
  margin-bottom: 1rem;
  transform: translateZ(20px);
}

.card p, .card li {
  color: var(--text-muted);
  font-size: 1.05rem;
  transform: translateZ(10px);
}

.card ul { list-style: none; margin-top: 1rem; }
.card ul li {
  margin-bottom: 0.8rem;
  display: flex;
  align-items: center;
  gap: 10px;
}
.card ul li i {
  font-size: 1rem;
  margin-bottom: 0;
  -webkit-text-fill-color: initial;
  color: var(--accent-3);
  background: none;
  transform: translateZ(0);
}

.event-list {
  display: flex;
  flex-wrap: wrap;
  gap: 0.8rem;
  margin-top: 1.5rem;
  transform: translateZ(20px);
}

.event-badge {
  padding: 0.4rem 1rem;
  border-radius: 100px;
  background: rgba(0, 240, 255, 0.1);
  border: 1px solid rgba(0, 240, 255, 0.2);
  color: var(--accent-3);
  font-size: 0.85rem;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 6px;
}

.charity-row {
  display: flex;
  flex-wrap: wrap;
  gap: 2rem;
  background: linear-gradient(135deg, rgba(255, 0, 85, 0.05), rgba(77, 0, 255, 0.05));
  border: 1px solid var(--glass-border);
  border-radius: 20px;
  padding: 3rem;
  align-items: center;
  justify-content: space-between;
  transform-style: preserve-3d;
  transition: transform 0.3s ease;
}

.charity-row:hover {
  transform: translateY(-5px);
  box-shadow: 0 20px 40px rgba(0,0,0,0.4);
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 1rem 2rem;
  background: var(--text-main);
  color: var(--bg-color);
  border-radius: 100px;
  font-weight: 700;
  font-size: 1rem;
  border: none;
  transition: transform 0.3s, box-shadow 0.3s;
  cursor: none;
}

.btn:hover {
  transform: translateY(-3px) scale(1.02);
  box-shadow: 0 10px 20px rgba(255,255,255,0.2);
}

.btn-outline {
  background: transparent;
  color: var(--text-main);
  border: 2px solid var(--text-main);
}
.btn-outline:hover {
  background: var(--text-main);
  color: var(--bg-color);
}

footer {
  text-align: center;
  padding: 3rem 5%;
  border-top: 1px solid var(--glass-border);
  margin-top: 4rem;
  color: var(--text-muted);
}

.social-icons {
  display: flex;
  justify-content: center;
  gap: 1.5rem;
  margin: 2rem 0;
}
.social-icons a {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background: var(--glass-bg);
  border: 1px solid var(--glass-border);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  transition: all 0.3s ease;
}
.social-icons a:hover {
  background: var(--text-main);
  color: var(--bg-color);
  transform: translateY(-5px);
  box-shadow: 0 10px 20px rgba(255,255,255,0.1);
}

.reveal {
  opacity: 0;
  transform: translateY(30px);
  transition: all 0.8s cubic-bezier(0.5, 0, 0, 1);
}
.reveal.active {
  opacity: 1;
  transform: translateY(0);
}

@media (max-width: 768px) {
  .nav-links {
    position: absolute;
    top: 100%;
    left: 0;
    width: 100%;
    flex-direction: column;
    background: rgba(3, 3, 5, 0.95);
    backdrop-filter: blur(20px);
    padding: 2rem;
    gap: 1.5rem;
    clip-path: circle(0% at 100% 0);
    transition: clip-path 0.4s ease-out;
    display: flex;
  }
  .nav-links.active {
    clip-path: circle(150% at 100% 0);
  }
  .mobile-menu { display: block; }
  .grid-3 { grid-template-columns: 1fr; }
  .cursor-dot, .cursor-outline { display: none; }
  * { cursor: auto !important; }
}
</style>"""

new_script = """<script>
// Inject background mesh
const mesh = document.createElement('div');
mesh.className = 'bg-mesh';
mesh.innerHTML = '<div class="mesh-blob mesh-1"></div><div class="mesh-blob mesh-2"></div><div class="mesh-blob mesh-3"></div>';
document.body.prepend(mesh);

// Custom Cursor
if (window.innerWidth > 768) {
  const cursorDot = document.createElement('div');
  cursorDot.className = 'cursor-dot';
  const cursorOutline = document.createElement('div');
  cursorOutline.className = 'cursor-outline';
  document.body.appendChild(cursorDot);
  document.body.appendChild(cursorOutline);

  window.addEventListener('mousemove', (e) => {
    cursorDot.style.left = e.clientX + 'px';
    cursorDot.style.top = e.clientY + 'px';
    
    // smooth outline follow
    cursorOutline.animate({
      left: e.clientX + 'px',
      top: e.clientY + 'px'
    }, { duration: 500, fill: "forwards" });
  });

  document.querySelectorAll('a, .btn, .card, .mobile-menu, span').forEach(el => {
    el.addEventListener('mouseenter', () => {
      cursorOutline.style.transform = 'translate(-50%, -50%) scale(1.5)';
      cursorOutline.style.backgroundColor = 'rgba(255, 255, 255, 0.1)';
    });
    el.addEventListener('mouseleave', () => {
      cursorOutline.style.transform = 'translate(-50%, -50%) scale(1)';
      cursorOutline.style.backgroundColor = 'transparent';
    });
  });

  // 3D Tilt Effect
  const cards = document.querySelectorAll('.card');
  cards.forEach(card => {
    card.addEventListener('mousemove', (e) => {
      const rect = card.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      
      const centerX = rect.width / 2;
      const centerY = rect.height / 2;
      
      const rotateX = ((y - centerY) / centerY) * -10;
      const rotateY = ((x - centerX) / centerX) * 10;
      
      card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) scale3d(1.02, 1.02, 1.02)`;
    });
    
    card.addEventListener('mouseleave', () => {
      card.style.transform = `perspective(1000px) rotateX(0deg) rotateY(0deg) scale3d(1, 1, 1)`;
    });
  });
}

// Mobile menu toggle
const mobileBtn = document.getElementById('mobileMenuBtn');
const navLinks = document.getElementById('navLinks');
if(mobileBtn) {
  mobileBtn.addEventListener('click', () => {
    navLinks.classList.toggle('active');
  });
}

document.querySelectorAll('.nav-links a').forEach(link => {
  link.addEventListener('click', () => {
    navLinks.classList.remove('active');
  });
});

// Intersection observer for reveal
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('active');
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.1 });

// Add reveal class to animated elements
document.querySelectorAll('.card, .section-title, .charity-row, .tagline span, .hero h1, .hero p').forEach((el, i) => {
  el.classList.add('reveal');
  el.style.transitionDelay = (i % 5) * 0.1 + 's';
  observer.observe(el);
});

console.log("%c🔵 INCEPTION CLUB UCD 🔵 | PREMIUM ESPORT DESIGN ACTIVATED", "color: #00f0ff; font-size: 14px; font-weight: bold; background: #030305; padding: 6px 12px; border-radius: 8px; border: 1px solid #ff0055;");
</script>"""

content_new = re.sub(r'<style>.*?</style>', new_css, content, flags=re.DOTALL)
content_new = re.sub(r'<script>.*', new_script + "\\n</body>\\n</html>\\n", content_new, flags=re.DOTALL)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content_new)
