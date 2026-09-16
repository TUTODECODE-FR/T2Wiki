<script setup>
// Root layout: header + router-view + footer (TUTODECODE Noir & Beige theme)
</script>

<template>
  <div class="layout">
    <header class="site-header">
      <div class="header-inner">
        <router-link to="/" class="brand">
          <img src="/logo.png" alt="Logo TUTODECODE" class="brand-logo" />
          <span class="brand-copy">
            <span class="brand-name">T2WIKI</span>
            <span class="brand-tagline">Le wiki TUTODECODE</span>
          </span>
        </router-link>
        <nav class="site-nav" aria-label="Navigation principale">
        <router-link to="/" exact-active-class="active">Accueil</router-link>
        <router-link to="/fiches" active-class="active">Fiches</router-link>
        <a href="https://gitlab.com/tutodecode-org/t2wiki/-/merge_requests" target="_blank" rel="noopener">
          Contribuer
        </a>
        </nav>
      </div>
    </header>

    <main class="site-main">
      <router-view />
    </main>

    <footer class="site-footer">
      <p>
        Association <a href="https://tutodecode.org" target="_blank" rel="noopener">TUTODECODE</a>
        — Code sous GPLv3 · Contenu sous CC BY-SA 4.0
      </p>
      <p>
        <a href="https://gitlab.com/tutodecode-org" target="_blank" rel="noopener">GitLab</a>
        ·
        <a href="https://gitlab.com/tutodecode-org/T2DECODE" target="_blank" rel="noopener">T2DECODE</a>
      </p>
    </footer>
  </div>
</template>

<style>
:root {
  --color-bg: #000000;
  --color-surface: #121110;
  --color-accent: #F5EBDA;
  --color-accent-dim: rgba(245, 235, 218, 0.65);
  --color-border: rgba(245, 235, 218, 0.16);
  --color-border-strong: rgba(245, 235, 218, 0.35);
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  background:
    radial-gradient(circle at 12% 0%, rgba(245, 235, 218, 0.08), transparent 28rem),
    var(--color-bg);
  color: var(--color-accent);
  font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
  line-height: 1.6;
}

a {
  color: var(--color-accent);
}

button,
input,
select {
  font: inherit;
}

:focus-visible {
  outline: 2px solid var(--color-accent);
  outline-offset: 4px;
}

.layout {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.site-header {
  padding: 1rem 1.5rem;
  border-bottom: 1px solid var(--color-border);
  background: rgba(0, 0, 0, 0.72);
}

.header-inner {
  width: 100%;
  max-width: 1120px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}

.brand {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  text-decoration: none;
}

.brand-logo {
  height: 42px;
  width: 42px;
  object-fit: contain;
}

.brand-copy {
  display: flex;
  flex-direction: column;
  gap: 0.05rem;
}

.brand-name {
  font-weight: 700;
  font-size: 1.25rem;
  letter-spacing: 0.08em;
}

.brand-tagline {
  color: var(--color-accent-dim);
  font-size: 0.7rem;
  letter-spacing: 0.03em;
}

.site-nav {
  display: flex;
  align-items: center;
  gap: 0.35rem;
}

.site-nav a {
  text-decoration: none;
  color: var(--color-accent-dim);
  padding: 0.45rem 0.8rem;
  border: 1px solid transparent;
  border-radius: 999px;
  transition: color 160ms ease, background 160ms ease, border-color 160ms ease;
}

.site-nav a:hover,
.site-nav a.active {
  color: var(--color-accent);
  background: rgba(245, 235, 218, 0.08);
  border-color: var(--color-border);
}

.site-main {
  flex: 1;
  width: 100%;
  max-width: 1120px;
  margin: 0 auto;
  padding: 2rem 1.5rem 4rem;
}

.site-footer {
  border-top: 1px solid var(--color-border);
  padding: 1.5rem;
  text-align: center;
  font-size: 0.85rem;
  color: var(--color-accent-dim);
}

.site-footer a {
  color: var(--color-accent);
}

@media (max-width: 600px) {
  .site-header {
    padding: 0.85rem 1rem;
  }

  .header-inner {
    align-items: flex-start;
    flex-direction: column;
  }

  .site-nav {
    width: 100%;
    justify-content: space-between;
  }

  .site-nav a {
    padding: 0.35rem 0.55rem;
    font-size: 0.9rem;
  }

  .site-main {
    padding: 1.25rem 1rem 3rem;
  }
}
</style>
