<script setup>
import { computed, ref } from 'vue'
import ficheIndex from '../../content/fiches/index.json'

const fiches = ficheIndex
const search = ref('')
const selectedCategory = ref('')
const selectedLevel = ref('')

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

const levelLabels = {
  beginner: 'Débutant',
  intermediate: 'Intermédiaire',
  advanced: 'Avancé'
}

const categories = computed(() => [
  ...new Set(fiches.map((fiche) => fiche.category))
].sort((first, second) => getCategoryLabel(first).localeCompare(getCategoryLabel(second), 'fr')))

const levels = ['beginner', 'intermediate', 'advanced'].filter((level) =>
  fiches.some((fiche) => fiche.level === level)
)

function normalize(value) {
  return value
    .toLocaleLowerCase('fr')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
}

function getCategoryLabel(category) {
  return categoryLabels[category] ?? category
}

function getLevelLabel(level) {
  return levelLabels[level] ?? level
}

const filteredFiches = computed(() => {
  const query = normalize(search.value.trim())

  return fiches.filter((fiche) => {
    const searchableText = normalize([
      fiche.title,
      fiche.description,
      getCategoryLabel(fiche.category),
      getLevelLabel(fiche.level),
      ...(fiche.keywords ?? [])
    ].join(' '))

    const matchesSearch = !query || searchableText.includes(query)
    const matchesCategory = !selectedCategory.value || fiche.category === selectedCategory.value
    const matchesLevel = !selectedLevel.value || fiche.level === selectedLevel.value

    return matchesSearch && matchesCategory && matchesLevel
  })
})

const resultLabel = computed(() => filteredFiches.value.length === 1 ? 'fiche trouvée' : 'fiches trouvées')
const hasFilters = computed(() => Boolean(search.value || selectedCategory.value || selectedLevel.value))

function clearFilters() {
  search.value = ''
  selectedCategory.value = ''
  selectedLevel.value = ''
}
</script>

<template>
  <section class="fiches-page" aria-labelledby="fiches-title">
    <div class="catalogue-header">
      <div>
        <p class="eyebrow">Le catalogue T2WIKI</p>
        <h1 id="fiches-title">Toutes les fiches</h1>
        <p class="intro">
          Des ressources claires pour comprendre les outils, les concepts et les pratiques qui font
          l’informatique d’aujourd’hui.
        </p>
      </div>
      <div class="catalogue-count" aria-label="Nombre total de fiches">
        <strong>{{ fiches.length }}</strong>
        <span>fiches<br />à explorer</span>
      </div>
    </div>

    <div class="catalogue-toolbar">
      <div class="search-field">
        <label for="fiche-search">Rechercher une fiche</label>
        <span class="search-icon" aria-hidden="true">⌕</span>
        <input
          id="fiche-search"
          v-model="search"
          type="search"
          placeholder="Ex. réseau, Python, sécurité…"
          autocomplete="off"
        />
      </div>

      <div class="select-fields">
        <label>
          <span>Catégorie</span>
          <select v-model="selectedCategory">
            <option value="">Toutes les catégories</option>
            <option v-for="category in categories" :key="category" :value="category">
              {{ getCategoryLabel(category) }}
            </option>
          </select>
        </label>
        <label>
          <span>Niveau</span>
          <select v-model="selectedLevel">
            <option value="">Tous les niveaux</option>
            <option v-for="level in levels" :key="level" :value="level">
              {{ getLevelLabel(level) }}
            </option>
          </select>
        </label>
      </div>
    </div>

    <div class="results-header" aria-live="polite">
      <span><strong>{{ filteredFiches.length }}</strong> {{ resultLabel }}</span>
      <button v-if="hasFilters" type="button" class="clear-button" @click="clearFilters">
        Réinitialiser les filtres <span aria-hidden="true">×</span>
      </button>
    </div>

    <p v-if="filteredFiches.length === 0" class="empty">
      <span class="empty-mark" aria-hidden="true">∅</span>
      <strong>Aucune fiche ne correspond à ta recherche.</strong>
      <span>Essaie un autre terme ou réinitialise les filtres.</span>
      <button type="button" class="clear-button" @click="clearFilters">Voir toutes les fiches</button>
    </p>

    <div v-else class="fiche-grid">
      <router-link
        v-for="fiche in filteredFiches"
        :key="fiche.id"
        :to="`/fiches/${fiche.id}`"
        class="fiche-card"
      >
        <div class="fiche-card-top">
          <span class="fiche-category">{{ getCategoryLabel(fiche.category) }}</span>
          <span class="fiche-arrow" aria-hidden="true">↗</span>
        </div>
        <h2>{{ fiche.title }}</h2>
        <p class="fiche-desc">{{ fiche.description }}</p>
        <div class="fiche-card-bottom">
          <div class="fiche-meta">
            <span>{{ getLevelLabel(fiche.level) }}</span>
            <span>{{ fiche.duration }}</span>
          </div>
          <div v-if="fiche.keywords?.length" class="keywords" aria-label="Mots-clés">
            <span v-for="keyword in fiche.keywords.slice(0, 2)" :key="keyword">#{{ keyword }}</span>
          </div>
        </div>
      </router-link>
    </div>
  </section>
</template>

<style scoped>
.fiches-page {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.eyebrow {
  margin: 0;
  color: var(--color-accent-dim);
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-transform: uppercase;
}

.catalogue-header {
  display: flex;
  align-items: end;
  justify-content: space-between;
  gap: 2rem;
  padding: 1.5rem 0 0.5rem;
}

h1 {
  margin: 0.5rem 0 0.75rem;
  font-size: clamp(2.4rem, 5vw, 4rem);
  line-height: 1;
  letter-spacing: -0.045em;
}

.intro {
  max-width: 600px;
  margin: 0;
  color: var(--color-accent-dim);
  font-size: 1.05rem;
}

.catalogue-count {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.75rem 0;
  border-top: 1px solid var(--color-border-strong);
  border-bottom: 1px solid var(--color-border-strong);
  color: var(--color-accent-dim);
  line-height: 1.15;
  text-transform: uppercase;
}

.catalogue-count strong {
  color: var(--color-accent);
  font-size: 2.5rem;
  line-height: 1;
}

.catalogue-count span {
  font-size: 0.7rem;
  font-weight: 700;
  letter-spacing: 0.12em;
}

.catalogue-toolbar {
  display: grid;
  grid-template-columns: minmax(260px, 1.4fr) minmax(300px, 1fr);
  gap: 1rem;
  padding: 1rem;
  border: 1px solid var(--color-border);
  background: var(--color-surface);
}

.search-field,
.select-fields label {
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
}

.search-field {
  position: relative;
}

.search-field label,
.select-fields label span {
  color: var(--color-accent-dim);
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
}

.search-icon {
  position: absolute;
  bottom: 0.55rem;
  left: 0.8rem;
  color: var(--color-accent-dim);
  font-size: 1.4rem;
  line-height: 1;
}

input,
select {
  width: 100%;
  min-height: 2.75rem;
  border: 1px solid var(--color-border-strong);
  border-radius: 3px;
  background: #080807;
  color: var(--color-accent);
}

input {
  padding: 0.65rem 0.8rem 0.65rem 2.35rem;
}

select {
  padding: 0.65rem 2rem 0.65rem 0.8rem;
}

input::placeholder {
  color: rgba(245, 235, 218, 0.42);
}

input:hover,
select:hover,
input:focus,
select:focus {
  border-color: var(--color-accent);
}

.select-fields {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0.75rem;
}

.results-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  color: var(--color-accent-dim);
  font-size: 0.9rem;
}

.results-header strong {
  color: var(--color-accent);
}

.clear-button {
  border: 0;
  padding: 0;
  background: transparent;
  color: var(--color-accent);
  cursor: pointer;
  font-size: 0.85rem;
  text-decoration: underline;
  text-underline-offset: 0.2rem;
}

.clear-button:hover {
  color: #fff8ee;
}

.fiche-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1rem;
}

.fiche-card {
  display: flex;
  min-height: 285px;
  flex-direction: column;
  padding: 1.25rem;
  border: 1px solid var(--color-border);
  border-radius: 4px;
  background: var(--color-surface);
  color: var(--color-accent);
  text-decoration: none;
  transition: border-color 160ms ease, transform 160ms ease, background 160ms ease;
}

.fiche-card:hover {
  border-color: var(--color-accent);
  background: #181613;
  transform: translateY(-4px);
}

.fiche-card-top,
.fiche-card-bottom {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}

.fiche-category {
  color: var(--color-accent-dim);
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
}

.fiche-arrow {
  font-size: 1.25rem;
  transition: transform 160ms ease;
}

.fiche-card:hover .fiche-arrow {
  transform: translate(2px, -2px);
}

.fiche-card h2 {
  margin: 2.4rem 0 0.75rem;
  font-size: 1.25rem;
  line-height: 1.2;
}

.fiche-desc {
  margin: 0;
  color: var(--color-accent-dim);
  font-size: 0.9rem;
}

.fiche-card-bottom {
  align-items: end;
  flex-wrap: wrap;
  margin-top: auto;
  padding-top: 1.5rem;
}

.fiche-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  color: var(--color-accent);
  font-size: 0.75rem;
  font-weight: 600;
}

.fiche-meta span + span::before {
  margin-right: 0.5rem;
  color: var(--color-accent-dim);
  content: '·';
}

.keywords {
  display: flex;
  flex-wrap: wrap;
  gap: 0.35rem;
  color: var(--color-accent-dim);
  font-size: 0.7rem;
}

.empty {
  display: flex;
  align-items: center;
  flex-direction: column;
  gap: 0.5rem;
  padding: 3rem 1rem;
  border: 1px dashed var(--color-border-strong);
  color: var(--color-accent-dim);
  text-align: center;
}

.empty-mark {
  color: var(--color-accent);
  font-size: 2rem;
}

.empty strong {
  color: var(--color-accent);
}

.empty .clear-button {
  margin-top: 0.75rem;
}

@media (max-width: 900px) {
  .fiche-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 700px) {
  .catalogue-header,
  .catalogue-toolbar {
    grid-template-columns: 1fr;
  }

  .catalogue-header {
    align-items: start;
    flex-direction: column;
  }

  .catalogue-count {
    align-self: flex-start;
  }
}

@media (max-width: 540px) {
  .select-fields,
  .fiche-grid {
    grid-template-columns: 1fr;
  }

  .results-header {
    align-items: start;
    flex-direction: column;
  }
}
</style>
