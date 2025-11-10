// src/router/index.js
import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

import LoginPage from '@/views/LoginPage.vue'
import RegisterPage from '@/views/RegisterPage.vue'
import DashboardPage from '@/views/DashboardPage.vue'
import CreateEventPage from '@/views/CreateEventPage.vue'
import EditEventPage from '@/views/EditEventPage.vue'
// import PublicEvents from '@/views/PublicEvents.vue'        
import MyBookmarks from '@/views/MyBookmarks.vue'
import MyRegistrations from '@/views/MyRegistrations.vue'
import EventDetailPage from '@/views/EventDetailPage.vue'
import ProfilePage from '@/views/ProfilePage.vue'


const routes = [
  {
    path: '/',
    redirect: '/login'  
  },
  {
    path: '/login',
    name: 'Login',
    component: LoginPage,
    meta: { requiresGuest: true }
  },
  {
    path: '/register',
    name: 'Register',
    component: RegisterPage,
    meta: { requiresGuest: true }
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: DashboardPage,
    meta: { requiresAuth: true }
  },
  {
    path: '/events/create',
    name: 'CreateEvent',
    component: CreateEventPage,
    meta: { requiresAuth: true }
  },
  {
    path: '/events/:id/edit',
    name: 'EditEvent',
    component: EditEventPage,
    meta: { requiresAuth: true }
  },
  // {
  // path: '/events/:id',
  // name: 'EventDetail',
  // component: () => import('@/views/EventDetailPage.vue'),
  // meta: { requiresAuth: true }
  // },
  {
  path: '/events/:id(\\d+)',
  name: 'event.detail',
  component: () => import('@/views/EventDetailPage.vue')
  },
  {
    path: '/profile',
    name: 'ProfilePage',
    component: () => import('@/views/ProfilePage.vue')
  },
  { path: '/', redirect: '/dashboard' },
  { path: '/dashboard', component: DashboardPage, meta: { requiresAuth: true } },
  { path: '/me/bookmarks', component: MyBookmarks, meta: { requiresAuth: true } },
  { path: '/me/registrations', component: MyRegistrations, meta: { requiresAuth: true } },
  { path: '/login', component: LoginPage, meta: { requiresGuest: true } },
  

  { path: '/events/create', component: CreateEventPage },
  { path: '/events/:id/edit', component: EditEventPage },

  { path: '/register', component: RegisterPage },
  { path: '/profile', component: ProfilePage },
]

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', redirect: '/dashboard' },

    // protected
    { path: '/dashboard', component: () => import('@/views/DashboardPage.vue'), meta: { requiresAuth: true } },
    { path: '/events/create', component: () => import('@/views/CreateEventPage.vue'), meta: { requiresAuth: true } },
    { path: '/events/:id/edit', component: () => import('@/views/EditEventPage.vue'), meta: { requiresAuth: true } },
    { path: '/events/:id', name: 'EventDetail', component: () => import('@/views/EventDetailPage.vue'), meta: { requiresAuth: true } },
    { path: '/me/bookmarks', component: () => import('@/views/MyBookmarks.vue'), meta: { requiresAuth: true } },
    { path: '/me/registrations', component: () => import('@/views/MyRegistrations.vue'), meta: { requiresAuth: true } },
    // src/router/index.js
    { path: '/events/:id/public', name: 'PublicEventDetail', component: () => import('@/views/PublicEventDetail.vue'), meta: { public: true }},

    // guest-only
    { path: '/login', component: () => import('@/views/LoginPage.vue'), meta: { requiresGuest: true } },
    { path: '/register', component: () => import('@/views/RegisterPage.vue'), meta: { requiresGuest: true } },

    { path: '/profile', component: () => import('@/views/ProfilePage.vue'), meta: { requiresAuth: true } },
  ],
})


router.beforeEach((to, from, next) => {
  const auth = useAuthStore()
  if (to.meta.requiresAuth && !auth.isAuthenticated) {
    return next({ path: '/login', query: { redirect: to.fullPath } })
  } else if (to.meta.requiresGuest && auth.isAuthenticated) {
    return next('/dashboard')
  } else {
    return next()
  }
})

export default router
