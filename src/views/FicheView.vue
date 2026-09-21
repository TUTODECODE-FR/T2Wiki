<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { marked } from 'marked'
import ficheIndex from '../../content/fiches/index.json'

// Fiche detail: renders the Markdown file matching the route param
const props = defineProps({
  id: {
    type: String,
    required: true
  }
})

const raw = ref('')
const notFound = ref(false)
const fiches = ficheIndex

const mdModules = import.meta.glob('../../content/fiches/*.md', {
  query: '?raw',
  import: 'default'
})

function stripFrontMatter(md) {
  return md.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n?/, '')
}

function wrapTables(content) {
  return content.replace(
    /<table(?:\s[^>]*)?>[\s\S]*?<\/table>/g,
    (table) => `<div class="table-scroll" tabindex="0" role="region" aria-label="Tableau défilable horizontalement">${table}</div>`
  )
}

async function load(id) {
  notFound.value = false
  raw.value = ''
  const loader = mdModules[`../../content/fiches/${id}.md`]
  if (!loader) {
    notFound.value = true
    return
  }
  raw.value = await loader()
}

onMounted(() => load(props.id))
watch(() => props.id, (id) => load(id))

const html = computed(() => wrapTables(marked.parse(stripFrontMatter(raw.value))))
const currentPosition = computed(() => fiches.findIndex((fiche) => fiche.id === props.id))
const previousFiche = computed(() => currentPosition.value > 0 ? fiches[currentPosition.value - 1] : null)
const nextFiche = computed(() => currentPosition.value >= 0 && currentPosition.value < fiches.length - 1
  ? fiches[currentPosition.value + 1]
  : null)
</script>

<template>
  <article>
    <p class="back">
      <router-link to="/fiches">← Toutes les fiches</router-link>
    </p>

    <div v-if="notFound" class="not-found">
      <h1>Fiche introuvable</h1>
      <p>
        La fiche « {{ id }} » n'existe pas (encore).
        <router-link to="/fiches">Retour à la liste</router-link>.
      </p>
    </div>

    <!-- Content is authored in-repo Markdown, rendered as-is -->
    <!-- eslint-disable-next-line vue/no-v-html -->
    <div v-else class="fiche-content" v-html="html"></div>

    <nav v-if="!notFound && raw" class="fiche-navigation" aria-label="Navigation entre les fiches">
      <div class="section-links">
        <router-link to="/" class="home-link">
          <span aria-hidden="true">⌂</span>
          Accueil
        </router-link>
        <router-link to="/fiches" class="all-fiches">
          <span aria-hidden="true">←</span>
          Toutes les fiches
        </router-link>
      </div>

      <div class="adjacent-fiches" :class="{ 'only-next': !previousFiche }">
        <router-link
          v-if="previousFiche"
          :to="`/fiches/${previousFiche.id}`"
          class="adjacent-link previous-link"
        >
          <span class="adjacent-label"><span aria-hidden="true">←</span> Fiche précédente</span>
          <strong>{{ previousFiche.title }}</strong>
        </router-link>

        <router-link
          v-if="nextFiche"
          :to="`/fiches/${nextFiche.id}`"
          class="adjacent-link next-link"
        >
          <span class="adjacent-label">Fiche suivante <span aria-hidden="true">→</span></span>
          <strong>{{ nextFiche.title }}</strong>
        </router-link>
      </div>
    </nav>
  </article>
</template>

<style scoped>
.back a {
  color: var(--color-accent-dim);
  text-decoration: none;
  font-size: 0.9rem;
}

.back a:hover {
  color: var(--color-accent);
}

.fiche-content {
  margin-top: 1rem;
  min-width: 0;
  max-width: 100%;
}

.fiche-content :deep(h1) {
  border-bottom: 1px solid var(--color-border);
  padding-bottom: 0.4rem;
}

.fiche-content :deep(h2) {
  margin-top: 2rem;
}

.fiche-content :deep(code) {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: 4px;
  padding: 0.1em 0.35em;
  font-size: 0.9em;
}

.fiche-content :deep(pre) {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: 8px;
  padding: 1rem;
  overflow-x: auto;
}

.fiche-content :deep(pre code) {
  background: none;
  border: none;
  padding: 0;
}

.fiche-content :deep(blockquote) {
  margin: 1rem 0;
  padding: 0.5rem 1rem;
  border-left: 3px solid var(--color-accent);
  background: var(--color-surface);
  color: var(--color-accent-dim);
}

.fiche-content :deep(table) {
  border-collapse: collapse;
  width: max-content;
  min-width: 38rem;
}

.fiche-content :deep(.table-scroll) {
  width: 100%;
  max-width: 100%;
  margin: 1rem 0;
  overflow-x: auto;
  overflow-y: hidden;
  border: 1px solid var(--color-border);
  border-radius: 8px;
  -webkit-overflow-scrolling: touch;
  overscroll-behavior-x: contain;
  scrollbar-color: var(--color-accent-dim) var(--color-surface);
  touch-action: pan-x;
}

.fiche-content :deep(th),
.fiche-content :deep(td) {
  border: 1px solid var(--color-border);
  padding: 0.5rem 0.75rem;
}

.not-found {
  border: 1px dashed var(--color-border);
  border-radius: 8px;
  padding: 1.5rem;
  margin-top: 1.5rem;
}

.fiche-navigation {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
  margin-top: 4rem;
  padding-top: 1.25rem;
  border-top: 1px solid var(--color-border);
}

.all-fiches {
  display: inline-flex;
  align-items: center;
  align-self: flex-start;
  gap: 0.45rem;
  color: var(--color-accent-dim);
  font-size: 0.9rem;
  text-decoration: none;
}

.section-links {
  display: flex;
  flex-wrap: wrap;
  gap: 1.25rem;
}

.home-link {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  color: var(--color-accent-dim);
  font-size: 0.9rem;
  text-decoration: none;
}

.home-link:hover {
  color: var(--color-accent);
}

.all-fiches:hover {
  color: var(--color-accent);
}

.adjacent-fiches {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 1rem;
}

.adjacent-fiches.only-next .next-link {
  grid-column: 2;
}

.adjacent-link {
  display: flex;
  min-height: 100px;
  flex-direction: column;
  justify-content: space-between;
  gap: 1rem;
  padding: 1rem 1.15rem;
  border: 1px solid var(--color-border);
  border-radius: 4px;
  color: var(--color-accent);
  text-decoration: none;
  transition: border-color 160ms ease, transform 160ms ease;
}

.adjacent-link:hover {
  border-color: var(--color-accent);
  transform: translateY(-2px);
}

.adjacent-label {
  color: var(--color-accent-dim);
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.adjacent-link strong {
  font-size: 0.95rem;
  line-height: 1.25;
}

.next-link {
  text-align: right;
}

@media (max-width: 600px) {
  .fiche-navigation {
    margin-top: 3rem;
  }

  .adjacent-fiches {
    grid-template-columns: 1fr;
  }

  .adjacent-fiches.only-next .next-link {
    grid-column: auto;
  }

  .next-link {
    text-align: left;
  }
}
</style>
