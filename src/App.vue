<script setup>
// Root layout: header + router-view + footer (TUTODECODE Noir & Beige theme)
</script>

<template>
  <div class="layout">
    <header class="site-header">
      <router-link to="/" class="brand">
        <img src="/logo.png" alt="Logo TUTODECODE" class="brand-logo" />
        <span class="brand-name">T2WIKI</span>
      </router-link>
      <nav class="site-nav">
        <router-link to="/" exact-active-class="active">Accueil</router-link>
        <router-link to="/fiches" active-class="active">Fiches</router-link>
        <a href="https://gitlab.com/tutodecode-org/t2wiki/-/merge_requests" target="_blank" rel="noopener">
          Contribuer
        </a>
      </nav>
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
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  background: var(--color-bg);
  color: var(--color-accent);
  font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
  line-height: 1.6;
}

a {
  color: var(--color-accent);
}

.layout {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.site-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1rem 2rem;
  border-bottom: 1px solid var(--color-border);
}

.brand {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  text-decoration: none;
}

.brand-logo {
  height: 36px;
  width: 36px;
  object-fit: contain;
}

.brand-name {
  font-weight: 700;
  font-size: 1.25rem;
  letter-spacing: 0.08em;
}

.site-nav {
  display: flex;
  gap: 1.5rem;
}

.site-nav a {
  text-decoration: none;
  color: var(--color-accent-dim);
  padding-bottom: 2px;
  border-bottom: 2px solid transparent;
}

.site-nav a:hover,
.site-nav a.active {
  color: var(--color-accent);
  border-bottom-color: var(--color-accent);
}

.site-main {
  flex: 1;
  width: 100%;
  max-width: 960px;
  margin: 0 auto;
  padding: 2rem 1.5rem;
}

.site-footer {
  border-top: 1px solid var(--color-border);
  padding: 1.5rem 2rem;
  text-align: center;
  font-size: 0.85rem;
  color: var(--color-accent-dim);
}

.site-footer a {
  color: var(--color-accent);
}
</style>
