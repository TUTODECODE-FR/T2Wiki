import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import FichesView from '../views/FichesView.vue'
import FicheView from '../views/FicheView.vue'

const routes = [
  { path: '/', name: 'home', component: HomeView },
  { path: '/fiches', name: 'fiches', component: FichesView },
  { path: '/fiches/:id', name: 'fiche', component: FicheView, props: true },
  { path: '/:pathMatch(.*)*', redirect: '/' }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
