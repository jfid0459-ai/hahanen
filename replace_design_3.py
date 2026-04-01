import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

new_css = """<style>
@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Inter:wght@300;400;500;600&display=swap');

:root {
  --bg-color: #070707;
  --surface: #121212;
  --text-main: #ffffff;
  --text-muted: #999999;
  --accent: #ccff00; /* Electric Lime/Yellow */
  --border: #222222;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  background-color: var(--bg-color);
  color: var(--text-main);
  font-family: 'Inter', sans-serif;
  overflow-x: hidden;
  line-height: 1.6;
}

/* Scrollbar */
::-webkit-scrollbar { width: 10px; }
::-webkit-scrollbar-track { background: var(--bg-color); }
::-webkit-scrollbar-thumb { background: var(--border); }
::-webkit-scrollbar-thumb:hover { background: var(--accent); }

/* Typography */
h1, h2, h3, .logo-text, .tagline span, .nav-links a {
  font-family: 'Oswald', sans-serif;
  text-transform: uppercase;
}

/* Background Marquee */
.bg-marquee {
  position: fixed;
  top: 40%;
  left: 0;
  width: 100vw;
  transform: translateY(-50%) rotate(-5deg);
  font-family: 'Oswald', sans-serif;
  font-size: clamp(8rem, 15vw, 20rem);
  font-weight: 700;
  color: transparent;
  -webkit-text-stroke: 2px rgba(255,255,255,0.03);
  white-space: nowrap;
  z-index: -1;
  pointer-events: none;
  user-select: none;
}
.marquee-content {
  display: inline-block;
  animation: scrollText 50s linear infinite;
}
@keyframes scrollText {
  0% { transform: translateX(0); }
  100% { transform: translateX(-50%); } 
}

/* Layout */
.container { max-width: 1280px; margin: 0 auto; padding: 0 5%; }

/* Nav */
nav {
  display: flex; justify-content: space-between; align-items: center;
  padding: 1.5rem 5%;
  position: fixed; top: 0; width: 100%;
  z-index: 1000;
  background: rgba(7, 7, 7, 0.9);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--border);
}

.logo { display: flex; align-items: center; gap: 15px; }
.logo-circle {
  width: 30px; height: 30px;
  background: var(--accent);
  box-shadow: 0 0 15px rgba(204, 255, 0, 0.5);
  clip-path: polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%);
}
.logo-text { font-size: 1.8rem; font-weight: 700; letter-spacing: 2px; }

.nav-links { display: flex; gap: 2.5rem; list-style: none; }
.nav-links a { color: var(--text-main); text-decoration: none; font-size: 1.1rem; letter-spacing: 1px; transition: color 0.3s; position: relative; }
.nav-links a::before {
  content: ''; position: absolute; bottom: -5px; left: 0; width: 0; height: 3px; background: var(--accent); transition: width 0.3s;
}
.nav-links a:hover { color: var(--accent); }
.nav-links a:hover::before { width: 100%; }

.mobile-menu { display: none; font-size: 1.8rem; cursor: pointer; color: var(--accent); }

/* Hero */
.hero {
  min-height: 100vh;
  display: flex; flex-direction: column; justify-content: center; align-items: center;
  text-align: center;
  padding-top: 100px;
  position: relative;
}
.hero-circle-logo {
  width: 120px; height: 120px;
  background: var(--surface);
  border: 2px solid var(--accent);
  margin: 0 auto 2rem;
  display: flex; justify-content: center; align-items: center;
  box-shadow: 0 0 40px rgba(204, 255, 0, 0.2);
  transform: rotate(45deg);
}
.hero-circle-logo::after {
  content: "IC"; font-size: 3rem; font-weight: 700; font-family: 'Oswald', sans-serif;
  color: var(--accent);
  transform: rotate(-45deg);
}
.hero h1 {
  font-size: clamp(3.5rem, 9vw, 8rem);
  line-height: 1;
  margin-bottom: 2rem;
  letter-spacing: 2px;
  color: var(--text-main);
  text-shadow: 4px 4px 0px rgba(204,255,0,0.2);
}
.tagline {
  display: flex; gap: 1.5rem; flex-wrap: wrap; justify-content: center; margin-bottom: 2rem;
}
.tagline span {
  padding: 0.5rem 1.5rem;
  background: var(--surface);
  color: var(--accent);
  border: 1px solid var(--border);
  font-size: 1.1rem; letter-spacing: 2px;
  box-shadow: 4px 4px 0px var(--border);
  transition: all 0.2s;
}
.tagline span:hover {
  transform: translate(-2px, -2px);
  box-shadow: 6px 6px 0px var(--accent);
  border-color: var(--accent);
}
.hero p {
  color: var(--text-muted);
  font-size: 1.3rem; max-width: 650px; font-weight: 300;
}

/* Grid & Cards - Brutalist Athletic Style */
.section-title {
  font-size: 3rem; letter-spacing: 1px;
  margin: 5rem 0 3rem; display: inline-block;
  border-bottom: 4px solid var(--accent);
  padding-bottom: 10px;
}

.grid-3 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 2.5rem;
}

.card {
  background: var(--surface);
  border: 2px solid var(--border);
  padding: 3rem 2.5rem;
  position: relative;
  transition: all 0.3s ease;
}

.card::after {
  content: '';
  position: absolute;
  top: 10px; left: 10px;
  width: 100%; height: 100%;
  background: transparent;
  border: 2px solid transparent;
  z-index: -1;
  transition: all 0.3s;
}

.card:hover {
  transform: translate(-5px, -5px);
  border-color: var(--text-main);
}
.card:hover::after {
  transform: translate(10px, 10px);
  border-color: var(--accent);
  background: rgba(204,255,0,0.02);
}

.card i {
  font-size: 3rem;
  color: var(--accent);
  margin-bottom: 2rem;
  display: inline-block;
}
.card h3 { font-size: 2rem; margin-bottom: 1rem; letter-spacing: 1px; }
.card p, .card li { color: var(--text-muted); font-size: 1.1rem; }
.card ul { list-style: none; margin-top: 1.5rem; }
.card ul li { margin-bottom: 1rem; display: flex; align-items: center; gap: 15px; }
.card ul li i { font-size: 1.2rem; margin-bottom: 0; color: var(--accent); }

/* Buttons & Badges */
.event-list { display: flex; gap: 1rem; flex-wrap: wrap; margin-top: 2rem; }
.event-badge {
  padding: 0.6rem 1.2rem;
  background: transparent;
  color: var(--accent);
  font-size: 0.9rem; font-weight: 600; font-family: 'Oswald', sans-serif; letter-spacing: 1px; text-transform: uppercase;
  border: 1px solid var(--accent);
}

.charity-row {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 3rem;
  background: var(--surface);
  border: 2px solid var(--border);
  padding: 4rem;
  position: relative;
  transition: all 0.3s;
}
.charity-row:hover {
  border-color: var(--text-main);
}

.btn {
  display: inline-flex; align-items: center; gap: 1rem;
  padding: 1.2rem 2.5rem;
  background: transparent; color: var(--accent);
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 1.2rem; letter-spacing: 2px; text-transform: uppercase;
  border: 2px solid var(--accent); cursor: pointer; transition: all 0.3s;
  text-decoration: none; position: relative; overflow: hidden; z-index: 1;
}
.btn::before {
  content: ''; position: absolute; top: 0; left: -100%; width: 100%; height: 100%; background: var(--accent); transition: left 0.3s; z-index: -1;
}
.btn:hover::before { left: 0; }
.btn:hover { color: #000; box-shadow: 0 0 20px rgba(204,255,0,0.5); transform: translateY(-3px); }

.btn-outline {
  color: var(--text-main); border-color: var(--text-main);
}
.btn-outline::before { background: var(--text-main); }
.btn-outline:hover { color: #000; box-shadow: 0 0 20px rgba(255,255,255,0.3); }

footer {
  text-align: center; padding: 4rem 5%;
  border-top: 1px solid var(--border); margin-top: 6rem;
  color: var(--text-muted); font-size: 1.1rem;
}
.social-icons { display: flex; justify-content: center; gap: 1.5rem; margin: 2rem 0; }
.social-icons a {
  width: 60px; height: 60px;
  background: var(--surface); border: 2px solid var(--border);
  display: flex; justify-content: center; align-items: center;
  font-size: 1.5rem; color: var(--text-main); transition: all 0.3s;
  text-decoration: none;
}
.social-icons a:hover {
  border-color: var(--accent); color: var(--accent); transform: rotate(10deg) scale(1.1);
  box-shadow: 5px 5px 0px rgba(204,255,0,0.2);
}

/* Animations */
.reveal { opacity: 0; transform: translateY(50px); filter: grayscale(100%); transition: all 0.6s cubic-bezier(0, 0.7, 0.3, 1); }
.reveal.active { opacity: 1; transform: translateY(0); filter: grayscale(0%); }

@media (max-width: 768px) {
  .nav-links {
    position: absolute; top: 100%; left: 0; width: 100%;
    background: var(--bg-color); padding: 3rem; flex-direction: column; align-items: center;
    display: none; border-bottom: 2px solid var(--border); text-align: center;
  }
  .nav-links a { font-size: 1.5rem; }
  .nav-links.active { display: flex; }
  .mobile-menu { display: block; }
  .grid-3 { grid-template-columns: 1fr; }
  .card::after { display: none; }
}
</style>"""

new_script = """<script>
// Clean up existing tags created from previous designs
const cleanup = () => {
  document.querySelectorAll('.bg-mesh, .cursor-dot, .cursor-outline, .floating-particle, .aura, .bg-marquee').forEach(el => el.remove());
};
cleanup();

// Background Marquee
const marquee = document.createElement('div');
marquee.className = 'bg-marquee';
const text = 'INCEPTION CLUB • SPORT & GAMING • '.repeat(5);
marquee.innerHTML = `<div class="marquee-content">${text}</div>`;
document.body.prepend(marquee);

// Mobile Menu
const mobileBtn = document.getElementById('mobileMenuBtn');
const navLinks = document.getElementById('navLinks');
if(mobileBtn) {
  mobileBtn.addEventListener('click', () => {
    navLinks.classList.toggle('active');
  });
}

// Reveal on Scroll
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('active');
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.1, rootMargin: "0px 0px -50px 0px" });

document.querySelectorAll('.card, .section-title, .charity-row, .tagline span, .hero h1, .hero p').forEach((el, i) => {
  el.classList.add('reveal');
  el.style.transitionDelay = (i % 3) * 0.1 + 's';
  observer.observe(el);
});

console.log("%c⚠️ INCEPTION CLUB | ATHLETIC NEON MODE ARMED ⚠️", "color: #000; font-size: 14px; font-weight: bold; background: #ccff00; padding: 6px 12px; border-radius: 0px; border: 2px solid #fff;");
</script>"""

content_new = re.sub(r'<style>.*?</style>', new_css, content, flags=re.DOTALL)
content_new = re.sub(r'<script>.*', new_script + "\\n</body>\\n</html>\\n", content_new, flags=re.DOTALL)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content_new)
