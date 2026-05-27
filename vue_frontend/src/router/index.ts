import { createRouter, createWebHistory } from 'vue-router'
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'

// Reactive global router loading indicator for fallbacks
export const isRouteLoading = ref(false)

const routes = [
  {
    path: '/',
    name: 'events-list',
    component: () => import('@/features/events/views/EventsListView.vue'),
    meta: {
      title: 'Discover Events',
      description: 'Explore and book tickets for the most popular concerts, workshops, comedy shows, and events near you.'
    }
  },
  {
    path: '/events/:id',
    name: 'event-detail',
    component: () => import('@/features/events/views/EventDetailView.vue'),
    meta: {
      title: 'Event Details',
      description: 'View schedule, location, prices, and reserve tickets for this event.'
    }
  },
  {
    path: '/login',
    name: 'login',
    component: () => import('@/features/auth/views/LoginView.vue'),
    meta: {
      title: 'Login to EventSphere',
      description: 'Access your account, track tickets, and check your event schedule.'
    }
  },
  {
    path: '/register',
    name: 'register',
    component: () => import('@/features/auth/views/RegisterView.vue'),
    meta: {
      title: 'Sign Up for EventSphere',
      description: 'Create your account to discover and book tickets for popular concerts, classes, and shows.'
    }
  },
  {
    path: '/bookings',
    name: 'my-bookings',
    component: () => import('@/features/booking/views/MyBookingsView.vue'),
    meta: {
      title: 'My Tickets',
      description: 'Track your tickets, view schedules, and print order receipts.',
      requiresAuth: true,
      roles: ['attendee']
    }
  },
  {
    path: '/admin',
    name: 'admin-dashboard',
    component: () => import('@/features/admin/views/AdminDashboardView.vue'),
    meta: {
      title: 'Admin Dashboard',
      description: 'System control panel, event analytics, and tickets distribution charts.',
      requiresAuth: true,
      roles: ['admin']
    }
  },
  {
    path: '/404',
    name: 'not-found',
    component: () => import('@/features/errors/NotFoundView.vue'),
    meta: {
      title: 'Page Not Found',
      description: 'Oops! The page you were looking for could not be found.'
    }
  },
  // Fallback redirect
  {
    path: '/:pathMatch(.*)*',
    redirect: '/404'
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, _from, savedPosition) {
    if (savedPosition) {
      return savedPosition
    }
    if (to.hash) {
      return { el: to.hash, behavior: 'smooth' }
    }
    return { top: 0 }
  }
})

// Dynamic SEO updates and route permissions validation
router.beforeEach((to, _from, next) => {
  // Start linear top loading bar
  isRouteLoading.value = true

  const authStore = useAuthStore()

  // 1. Check Authentication Guard
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next({
      name: 'login',
      query: { redirect: to.fullPath }
    })
    return
  }

  // 2. Check Role-based authorization
  if (to.meta.requiresAuth && to.meta.roles) {
    const allowedRoles = to.meta.roles as string[]
    if (authStore.currentUser && !allowedRoles.includes(authStore.currentUser.role)) {
      alert(`Access Denied: Your account role does not permit access to this section.`)
      next({ name: 'events-list' })
      return
    }
  }

  // 3. Dynamic SEO updates
  const baseTitle = 'EventSphere'
  const pageTitle = to.meta.title ? `${to.meta.title} | ${baseTitle}` : baseTitle
  document.title = pageTitle

  const descriptionMeta = document.querySelector('meta[name="description"]')
  if (descriptionMeta && to.meta.description) {
    descriptionMeta.setAttribute('content', to.meta.description as string)
  }

  next()
})

router.afterEach(() => {
  // Turn off linear top loading bar
  isRouteLoading.value = false
})

export default router
