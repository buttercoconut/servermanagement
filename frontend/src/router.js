import { createRouter, createWebHistory } from 'vue-router'
import ServerList from './components/ServerList.vue'

const routes = [
  { path: '/', component: ServerList },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
