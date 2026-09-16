<script setup>
import ficheIndex from '../../content/fiches/index.json'

const fiches = ficheIndex

const categoryLabels = {
  devops: 'DevOps',
  javascript: 'JavaScript',
  linux: 'Linux',
  network: 'Réseaux',
  programming: 'Programmation',
  python: 'Python',
  security: 'Cybersécurité',
  sql: 'SQL',
  web: 'Web & API'
}

const featuredFiches = fiches.filter((fiche) => fiche.level === 'beginner').slice(0, 3)
const stats = [
  { value: fiches.length, label: 'fiches disponibles' },
  { value: fiches.filter((fiche) => fiche.level === 'beginner').length, label: 'fiches pour débuter' },
  { value: new Set(fiches.map((fiche) => fiche.category)).size, label: 'thèmes à explorer' }
]
</script>

<template>
  <div class="home-page">
    <section class="hero" aria-labelledby="hero-title">
      <div class="hero-copy">
        <p class="eyebrow">Apprendre · Comprendre · Partager</p>
        <h1 id="hero-title">Comprendre la tech, <span class="accent">une fiche</span> à la fois.</h1>
        <p class="tagline">
          Le wiki pédagogique de TUTODECODE pour progresser en informatique et en cybersécurité,
          avec des explications claires et des exemples concrets.
        </p>
        <div class="actions">
          <router-link to="/fiches" class="btn">Explorer les fiches <span aria-hidden="true">→</span></router-link>
          <a
            class="btn btn-outline"
            href="https://gitlab.com/tutodecode-org/t2wiki/-/blob/main/CONTRIBUTING.md"
            target="_blank"
            rel="noopener"
          >Partager ses connaissances</a>
        </div>
      </div>

      <aside class="hero-panel" aria-label="À propos de T2WIKI">
        <span class="panel-mark" aria-hidden="true">T2</span>
        <p class="panel-kicker">Le savoir en accès libre</p>
        <h2>Un point de départ pour chaque curiosité.</h2>
        <p>
          Parcours une fiche, teste un exemple, puis améliore-la avec la communauté.
          Le meilleur apprentissage est celui que l’on peut transmettre.
        </p>
        <router-link to="/fiches" class="panel-link">Voir le catalogue <span aria-hidden="true">↗</span></router-link>
      </aside>
    </section>

    <section class="stats" aria-label="Chiffres clés">
      <div v-for="stat in stats" :key="stat.label" class="stat">
        <strong>{{ stat.value }}</strong>
        <span>{{ stat.label }}</span>
      </div>
    </section>

    <section class="featured-section" aria-labelledby="featured-title">
      <div class="section-heading">
        <div>
          <p class="eyebrow">Pour commencer</p>
          <h2 id="featured-title">Des bases solides pour aller plus loin</h2>
        </div>
        <router-link to="/fiches" class="text-link">Toutes les fiches <span aria-hidden="true">→</span></router-link>
      </div>

      <div class="featured-grid">
        <router-link
          v-for="(fiche, index) in featuredFiches"
          :key="fiche.id"
          :to="`/fiches/${fiche.id}`"
          class="featured-card"
        >
          <span class="card-index" aria-hidden="true">0{{ index + 1 }}</span>
          <div class="card-content">
            <span class="card-category">{{ categoryLabels[fiche.category] ?? fiche.category }}</span>
            <h3>{{ fiche.title }}</h3>
            <p>{{ fiche.description }}</p>
            <span class="card-arrow" aria-hidden="true">↗</span>
          </div>
        </router-link>
      </div>
    </section>

    <section class="principles" aria-labelledby="principles-title">
      <div class="section-heading compact-heading">
        <div>
          <p class="eyebrow">L’esprit TUTODECODE</p>
          <h2 id="principles-title">Apprendre dans un projet ouvert</h2>
        </div>
      </div>

      <div class="principles-grid">
        <article class="principle">
          <span class="principle-number">01</span>
          <h3>Pédagogie concrète</h3>
          <p>Des notions expliquées simplement, des exemples et des repères pour pratiquer.</p>
        </article>
        <article class="principle">
          <span class="principle-number">02</span>
          <h3>Relecture collective</h3>
          <p>Chaque contribution est relue par la communauté avant de rejoindre le wiki.</p>
        </article>
        <article class="principle">
          <span class="principle-number">03</span>
          <h3>Ressources libres</h3>
          <p>Un code ouvert et des contenus partageables pour apprendre sans barrière.</p>
        </article>
      </div>
    </section>
  </div>
</template>

<style scoped>
.home-page {
  display: flex;
  flex-direction: column;
  gap: 5rem;
}

.hero {
  display: grid;
  grid-template-columns: minmax(0, 1.35fr) minmax(260px, 0.65fr);
  align-items: center;
  gap: 4rem;
  min-height: 390px;
  padding: 2.5rem 0 0;
}

.eyebrow,
.panel-kicker,
.card-category,
.principle-number {
  margin: 0;
  color: var(--color-accent-dim);
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-transform: uppercase;
}

.hero h1 {
  max-width: 760px;
  margin: 0.8rem 0 1.25rem;
  font-size: clamp(2.6rem, 6vw, 5rem);
  line-height: 1.02;
  letter-spacing: -0.045em;
}

.accent {
  color: var(--color-accent);
  text-decoration: underline;
  text-decoration-thickness: 0.08em;
  text-underline-offset: 0.12em;
}

.tagline {
  max-width: 620px;
  margin: 0;
  color: var(--color-accent-dim);
  font-size: 1.1rem;
}

.actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
  margin-top: 2rem;
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: 0.65rem;
  padding: 0.75rem 1rem;
  border: 1px solid var(--color-accent);
  border-radius: 5px;
  background: var(--color-accent);
  color: #000000;
  font-weight: 700;
  text-decoration: none;
  transition: transform 160ms ease, background 160ms ease;
}

.btn:hover {
  transform: translateY(-2px);
  background: #fff8ee;
}

.btn-outline {
  background: transparent;
  color: var(--color-accent);
}

.btn-outline:hover {
  background: rgba(245, 235, 218, 0.08);
}

.hero-panel {
  position: relative;
  overflow: hidden;
  min-height: 280px;
  padding: 1.5rem;
  border: 1px solid var(--color-border-strong);
  border-radius: 4px;
  background: linear-gradient(145deg, rgba(245, 235, 218, 0.1), var(--color-surface));
}

.hero-panel::after {
  position: absolute;
  right: -2.5rem;
  bottom: -3rem;
  width: 10rem;
  height: 10rem;
  border: 1px solid var(--color-border);
  border-radius: 50%;
  content: '';
}

.panel-mark {
  display: inline-grid;
  width: 2.8rem;
  height: 2.8rem;
  place-items: center;
  margin-bottom: 2.5rem;
  border: 1px solid var(--color-accent);
  color: var(--color-accent);
  font-size: 0.9rem;
  font-weight: 700;
  letter-spacing: 0.08em;
}

.hero-panel h2 {
  max-width: 280px;
  margin: 0.65rem 0 0.75rem;
  font-size: 1.5rem;
  line-height: 1.2;
}

.hero-panel p:not(.panel-kicker) {
  position: relative;
  z-index: 1;
  margin: 0;
  color: var(--color-accent-dim);
  font-size: 0.95rem;
}

.panel-link,
.text-link {
  position: relative;
  z-index: 1;
  display: inline-flex;
  gap: 0.45rem;
  margin-top: 1.5rem;
  color: var(--color-accent);
  font-size: 0.9rem;
  font-weight: 700;
  text-decoration: none;
}

.panel-link:hover,
.text-link:hover {
  text-decoration: underline;
  text-underline-offset: 0.25rem;
}

.stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  border-top: 1px solid var(--color-border);
  border-bottom: 1px solid var(--color-border);
}

.stat {
  display: flex;
  flex-direction: column;
  gap: 0.1rem;
  padding: 1.1rem 1.25rem;
}

.stat + .stat {
  border-left: 1px solid var(--color-border);
}

.stat strong {
  font-size: 1.7rem;
  line-height: 1;
}

.stat span {
  color: var(--color-accent-dim);
  font-size: 0.85rem;
}

.featured-section,
.principles {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.section-heading {
  display: flex;
  align-items: end;
  justify-content: space-between;
  gap: 1rem;
}

.section-heading h2 {
  max-width: 600px;
  margin: 0.45rem 0 0;
  font-size: clamp(1.6rem, 3vw, 2.25rem);
  line-height: 1.1;
  letter-spacing: -0.025em;
}

.section-heading .text-link {
  flex-shrink: 0;
  margin-top: 0;
}

.featured-grid,
.principles-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1rem;
}

.featured-card {
  display: flex;
  min-height: 260px;
  padding: 1.25rem;
  border: 1px solid var(--color-border);
  border-radius: 4px;
  background: var(--color-surface);
  color: var(--color-accent);
  text-decoration: none;
  transition: border-color 160ms ease, transform 160ms ease;
}

.featured-card:hover {
  border-color: var(--color-accent);
  transform: translateY(-4px);
}

.card-index {
  color: var(--color-accent-dim);
  font-size: 0.8rem;
  font-weight: 700;
}

.card-content {
  position: relative;
  display: flex;
  flex: 1;
  flex-direction: column;
  padding-left: 1rem;
}

.card-content h3 {
  margin: 0.75rem 0 0.6rem;
  font-size: 1.2rem;
  line-height: 1.2;
}

.card-content p {
  margin: 0;
  color: var(--color-accent-dim);
  font-size: 0.9rem;
}

.card-arrow {
  margin-top: auto;
  padding-top: 1.25rem;
  align-self: flex-end;
  font-size: 1.25rem;
}

.compact-heading {
  align-items: start;
}

.principle {
  padding-top: 1rem;
  border-top: 1px solid var(--color-border-strong);
}

.principle h3 {
  margin: 0.8rem 0 0.4rem;
  font-size: 1rem;
}

.principle p {
  margin: 0;
  color: var(--color-accent-dim);
  font-size: 0.9rem;
}

@media (max-width: 800px) {
  .hero {
    grid-template-columns: 1fr;
    gap: 2rem;
  }

  .hero-panel {
    min-height: auto;
  }

  .panel-mark {
    margin-bottom: 1.5rem;
  }
}

@media (max-width: 600px) {
  .home-page {
    gap: 3.5rem;
  }

  .hero {
    min-height: auto;
    padding-top: 1rem;
  }

  .hero h1 {
    font-size: clamp(2.4rem, 13vw, 3.8rem);
  }

  .stats,
  .featured-grid,
  .principles-grid {
    grid-template-columns: 1fr;
  }

  .stat + .stat {
    border-top: 1px solid var(--color-border);
    border-left: 0;
  }

  .section-heading {
    align-items: start;
    flex-direction: column;
  }

  .featured-card {
    min-height: 220px;
  }
}
</style>
