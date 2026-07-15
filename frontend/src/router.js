import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: () => import('@/views/Dashboard.vue'),
  },
]

let router = createRouter({
  history: createWebHistory(''),
  routes,
})

export default router
