import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

new_css = """<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&display=swap');

:root {
  --bg-dark: #050505;
  --card-bg: rgba(20, 20, 22, 0.4);
  --card-border: rgba(255, 255, 255, 0.08);
  --text-main: #ffffff;
  --text-dim: #a0a0ab;
  --primary: #ff3366;
  --secondary: #00e5ff;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
  font-family: 'Space Grotesk', sans-serif;
}

body {
  background-color: var(--bg-dark);
  color: var(--text-main);
  overflow-x: hidden;
  line-height: 1.5;
}

/* Moving Aura Background */
.aura {
  position: fixed;
  top: 0; left: 0; width: 100vw; height: 100vh;
  z-index: -1;
  background: var(--bg-dark);
  overflow: hidden;
}
.aura::before, .aura::after {
  content: '';
  position: absolute;
  width: 60vw; height: 60vw;
  border-radius: 50%;
  filter: blur(140px);
  opacity: 0.4;
  animation: auraAnim 15s infinite alternate ease-in-out;
}
.aura::before {
  background: var(--primary);
  top: -20%; left: -20%;
}
.aura::after {
  background: var(--secondary);
  bottom: -20%; right: -20%;
  animation-delay: -5s;
}
@keyframes auraAnim {
  0% { transform: scale(1) translate(0, 0); }
  100% { transform: scale(1.2) translate(10%, 10%); }
}

/* Layout */
.container { max-width: 1200px; margin: 0 auto; padding: 0 5%; }

::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-track { background: var(--bg-dark); }
::-webkit-scrollbar-thumb { background: var(--card-border); border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: var(--text-dim); }

/* Nav */
nav {
  display: flex; justify-content: space-between; align-items: center;
  padding: 1.2rem 5%;
  position: fixed; top: 0; width: 100%;
  z-index: 1000;
  background: rgba(5, 5, 5, 0.6);
  backdrop-filter: blur(25px);
  border-bottom: 1px solid var(--card-border);
}

.logo { display: flex; align-items: center; gap: 1rem; }
.logo-circle {
  width: 35px; height: 35px; border-radius: 50%;
  background: linear-gradient(45deg, var(--primary), var(--secondary));
}
.logo-text { font-weight: 700; font-size: 1.5rem; letter-spacing: -1px; }

.nav-links { display: flex; gap: 2rem; list-style: none; }
.nav-links a { color: var(--text-main); text-decoration: none; font-weight: 500; transition: color 0.3s; }
.nav-links a:hover { color: var(--secondary); }

.mobile-menu { display: none; font-size: 1.5rem; cursor: pointer; }

/* Hero */
.hero {
  min-height: 100vh;
  display: flex; flex-direction: column; justify-content: center; align-items: center;
  text-align: center;
  padding-top: 100px;
}
.hero-circle-logo {
  width: 100px; height: 100px; border-radius: 50%;
  background: linear-gradient(135deg, var(--primary), var(--secondary));
  margin: 0 auto 2rem;
  display: flex; justify-content: center; align-items: center;
  box-shadow: 0 0 50px rgba(255, 51, 102, 0.4);
}
.hero-circle-logo::after {
  content: "IC"; font-size: 2.5rem; font-weight: 700;
}
.hero h1 {
  font-size: clamp(3rem, 8vw, 6.5rem);
  font-weight: 700;
  letter-spacing: -3px;
  line-height: 1;
  margin-bottom: 1.5rem;
}
.tagline {
  display: flex; gap: 1rem; flex-wrap: wrap; justify-content: center; margin-bottom: 2rem;
}
.tagline span {
  padding: 0.6rem 1.8rem;
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-radius: 30px;
  backdrop-filter: blur(10px);
  font-weight: 500;
}
.hero p {
  color: var(--text-dim);
  font-size: 1.25rem;
  max-width: 600px;
}

/* Grid & Cards - Bento Box Style */
.section-title {
  font-size: 2.5rem; font-weight: 700; letter-spacing: -1px;
  margin: 4rem 0 2rem; display: flex; align-items: center; gap: 1rem;
}

.grid-3 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 1.5rem;
}

.card {
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-radius: 24px;
  padding: 2.5rem;
  backdrop-filter: blur(20px);
  transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
  position: relative;
  overflow: hidden;
}

/* Large span for certain cards to make Bento look */
.card:nth-child(4) { grid-column: 1 / -1; }

.card:hover {
  transform: translateY(-8px);
  border-color: rgba(255,255,255,0.2);
  background: rgba(40, 40, 45, 0.4);
  box-shadow: 0 20px 40px rgba(0,0,0,0.5);
}

.card i {
  font-size: 2.5rem;
  margin-bottom: 1.5rem;
  background: linear-gradient(135deg, var(--primary), var(--secondary));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  display: inline-block;
}

.card h3 { font-size: 1.5rem; font-weight: 600; margin-bottom: 1rem; }
.card p, .card li { color: var(--text-dim); }
.card ul { list-style: none; margin-top: 1rem; }
.card ul li { margin-bottom: 0.8rem; display: flex; align-items: center; gap: 10px; }
.card ul li i { font-size: 1.2rem; margin-bottom: 0; background: none; -webkit-text-fill-color: var(--secondary); }

/* Buttons & Badges */
.event-list { display: flex; gap: 0.8rem; flex-wrap: wrap; margin-top: 1.5rem; }
.event-badge {
  padding: 0.5rem 1rem;
  border-radius: 20px;
  background: rgba(0, 229, 255, 0.1);
  color: var(--secondary);
  font-size: 0.85rem; font-weight: 600;
  border: 1px solid rgba(0, 229, 255, 0.2);
}

.charity-row {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 2rem;
  background: linear-gradient(135deg, rgba(255,51,102,0.1), rgba(0,229,255,0.1));
  border: 1px solid var(--card-border);
  border-radius: 24px;
  padding: 3rem;
  backdrop-filter: blur(20px);
  transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

.charity-row:hover {
  transform: translateY(-8px);
  border-color: rgba(255,255,255,0.2);
  box-shadow: 0 20px 40px rgba(0,0,0,0.5);
}

.btn {
  display: inline-flex; align-items: center; gap: 0.8rem;
  padding: 1rem 2rem;
  background: var(--text-main); color: var(--bg-dark);
  border-radius: 30px; font-weight: 600; font-size: 1rem;
  border: none; cursor: pointer; transition: all 0.3s;
  text-decoration: none;
}

.btn-outline {
  background: transparent; color: var(--text-main); border: 1px solid var(--card-border);
}
.btn-outline:hover { background: var(--text-main); color: var(--bg-dark); }

footer {
  text-align: center; padding: 3rem 5%;
  border-top: 1px solid var(--card-border); margin-top: 5rem;
  color: var(--text-dim);
}
.social-icons { display: flex; justify-content: center; gap: 1rem; margin: 1.5rem 0; }
.social-icons a {
  width: 50px; height: 50px; border-radius: 50%;
  background: var(--card-bg); border: 1px solid var(--card-border);
  display: flex; justify-content: center; align-items: center;
  font-size: 1.2rem; color: var(--text-main); transition: transform 0.3s;
  text-decoration: none;
}

/* Animations */
.reveal { opacity: 0; transform: translateY(40px); transition: all 0.8s cubic-bezier(0.16, 1, 0.3, 1); }
.reveal.active { opacity: 1; transform: translateY(0); }

@media (max-width: 768px) {
  .nav-links {
    position: absolute; top: 100%; left: 0; width: 100%;
    background: rgba(5, 5, 5, 0.95); padding: 2rem; flex-direction: column;
    display: none; border-bottom: 1px solid var(--card-border);
    backdrop-filter: blur(20px);
  }
  .nav-links.active { display: flex; }
  .mobile-menu { display: block; }
  .grid-3 { grid-template-columns: 1fr; }
  .card:nth-child(4) { grid-column: auto; }
}
</style>"""

new_script = """<script>
const aura = document.createElement('div');
aura.className = 'aura';
document.body.prepend(aura);

// Mobile
const mobileBtn = document.getElementById('mobileMenuBtn');
const navLinks = document.getElementById('navLinks');
if(mobileBtn) {
  mobileBtn.addEventListener('click', () => {
    navLinks.classList.toggle('active');
  });
}

// Magnetic Buttons
if (window.innerWidth > 768) {
  document.querySelectorAll('.btn, .social-icons a').forEach(btn => {
    btn.addEventListener('mousemove', (e) => {
      const rect = btn.getBoundingClientRect();
      const x = e.clientX - rect.left - rect.width / 2;
      const y = e.clientY - rect.top - rect.height / 2;
      btn.style.transform = `translate(${x * 0.3}px, ${y * 0.3}px) scale(1.05)`;
    });
    btn.addEventListener('mouseleave', () => {
      btn.style.transform = 'translate(0px, 0px) scale(1)';
    });
  });
}

// Reveal
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('active');
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.1 });

// Clean up existing tags created from previous injected mesh/cursors
const cleanup = () => {
  document.querySelectorAll('.bg-mesh, .cursor-dot, .cursor-outline, .floating-particle').forEach(el => el.remove());
};
cleanup();

document.querySelectorAll('.card, .section-title, .charity-row, .tagline span, .hero h1, .hero p').forEach((el, i) => {
  el.classList.add('reveal');
  el.style.transitionDelay = (i % 5) * 0.1 + 's';
  observer.observe(el);
});

console.log("%c✨ BENTO BOX LUXURY DESIGN ACTIVATED ✨", "color: #ff3366; font-size: 14px; font-weight: bold; background: #050505; padding: 6px 12px; border-radius: 8px; border: 1px solid #00e5ff;");
</script>"""

content_new = re.sub(r'<style>.*?</style>', new_css, content, flags=re.DOTALL)
content_new = re.sub(r'<script>.*', new_script + "\\n</body>\\n</html>\\n", content_new, flags=re.DOTALL)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content_new)
