import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/login',
      name: 'Login',
      component: () => import('@/views/auth/Login.vue'),
      meta: { requiresAuth: false }
    },
    {
      path: '/register',
      name: 'Register',
      component: () => import('@/views/auth/Register.vue'),
      meta: { requiresAuth: false }
    },
    {
      path: '/',
      component: () => import('@/layouts/MainLayout.vue'),
      meta: { requiresAuth: true },
      children: [
        {
          path: '',
          name: 'Dashboard',
          component: () => import('@/views/Dashboard.vue')
        },
        {
          path: '/trust-items',
          name: 'TrustItems',
          component: () => import('@/views/trust-items/TrustItemList.vue')
        },
        {
          path: '/trust-items/create',
          name: 'CreateTrustItem',
          component: () => import('@/views/trust-items/CreateTrustItem.vue')
        },
        {
          path: '/trust-items/:id',
          name: 'TrustItemDetail',
          component: () => import('@/views/trust-items/TrustItemDetail.vue')
        },
        {
          path: '/dimensions',
          name: 'Dimensions',
          component: () => import('@/views/dimensions/DimensionList.vue')
        },
        {
          path: '/cases',
          name: 'Cases',
          component: () => import('@/views/cases/CaseList.vue')
        },
        {
          path: '/cases/create',
          name: 'CreateCase',
          component: () => import('@/views/cases/CreateCase.vue')
        },
        {
          path: '/cases/:id',
          name: 'CaseDetail',
          component: () => import('@/views/cases/CaseDetail.vue')
        },
        {
          path: '/voting',
          name: 'Voting',
          component: () => import('@/views/voting/VotingList.vue')
        },
        {
          path: '/profile',
          name: 'Profile',
          component: () => import('@/views/auth/Profile.vue')
        }
      ]
    }
  ]
})

// 路由守卫
router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()
  
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next('/login')
  } else if ((to.name === 'Login' || to.name === 'Register') && authStore.isAuthenticated) {
    next('/')
  } else {
    next()
  }
})

export default router