import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', name: 'Dashboard', component: () => import('../views/Dashboard.vue') },
  { path: '/authors', name: 'Authors', component: () => import('../views/AuthorList.vue') },
  { path: '/authors/:id/videos', name: 'Videos', component: () => import('../views/VideoList.vue') },
  { path: '/videos/:id/analysis', name: 'Analysis', component: () => import('../views/VideoAnalysis.vue') },
  { path: '/prompts', name: 'Prompts', component: () => import('../views/PromptLibrary.vue') },
  { path: '/generate', name: 'Generate', component: () => import('../views/GenerateTask.vue') },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
