<script setup>
// Home page: vision + entry points
</script>

<template>
  <section class="hero">
    <h1>Le wiki pédagogique <span class="accent">TUTODECODE</span></h1>
    <p class="tagline">
      Des fiches claires en informatique et cybersécurité, écrites et relues par la communauté.
    </p>
    <div class="actions">
      <router-link to="/fiches" class="btn">Parcourir les fiches</router-link>
      <a
        class="btn btn-outline"
        href="https://gitlab.com/tutodecode-org/t2wiki/-/blob/main/CONTRIBUTING.md"
        target="_blank"
        rel="noopener"
      >Proposer du contenu</a>
    </div>
  </section>

  <section class="cards">
    <article class="card">
      <h2>Contenu validé par la communauté</h2>
      <p>
        Chaque fiche est proposée par <strong>Merge Request</strong> puis validée par les
        mainteneurs avant publication : exactitude, pédagogie et sources vérifiées.
      </p>
    </article>
    <article class="card">
      <h2>Synchronisé avec T2DECODE</h2>
      <p>
        Les fiches de référence sont issues des cours de l'application
        <a href="https://gitlab.com/tutodecode-org/T2DECODE" target="_blank" rel="noopener">T2DECODE</a>,
        synchronisées automatiquement dans ce dépôt.
      </p>
    </article>
    <article class="card">
      <h2>Libre et ouvert</h2>
      <p>
        Code sous <strong>GPLv3</strong>, contenu sous <strong>CC BY-SA 4.0</strong>. Un projet de
        l'<a href="https://tutodecode.org" target="_blank" rel="noopener">association TUTODECODE</a>.
      </p>
    </article>
  </section>
</template>

<style scoped>
.hero {
  text-align: center;
  padding: 3rem 1rem;
}

.hero h1 {
  font-size: 2.2rem;
  margin-bottom: 0.5rem;
}

.accent {
  color: var(--color-accent);
  text-decoration: underline;
  text-underline-offset: 6px;
}

.tagline {
  color: var(--color-accent-dim);
  font-size: 1.1rem;
}

.actions {
  margin-top: 1.75rem;
  display: flex;
  gap: 1rem;
  justify-content: center;
  flex-wrap: wrap;
}

.btn {
  display: inline-block;
  padding: 0.7rem 1.4rem;
  border-radius: 6px;
  background: var(--color-accent);
  color: #000000;
  font-weight: 600;
  text-decoration: none;
}

.btn-outline {
  background: transparent;
  color: var(--color-accent);
  border: 1px solid var(--color-accent);
}

.cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 1.25rem;
  margin-top: 2rem;
}

.card {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: 8px;
  padding: 1.25rem;
}

.card h2 {
  font-size: 1.05rem;
  margin-top: 0;
}

.card p {
  color: var(--color-accent-dim);
  font-size: 0.95rem;
}
</style>
