<template>
  <div class="min-h-screen flex flex-col bg-bg-base transition-colors duration-200">
    <!-- Skip to content helper link for keyboard accessibility (a11y) -->
    <a 
      href="#main-content" 
      class="sr-only focus:not-sr-only focus:absolute focus:top-4 focus:left-4 bg-bg-surface text-primary-600 dark:text-primary-400 px-4 py-2 rounded-lg shadow-lg border border-border-base focus:z-50 font-medium transition-all"
    >
      Skip to main content
    </a>

    <!-- Header Navigation -->
    <header class="sticky top-0 z-40 bg-bg-surface/80 backdrop-blur-md border-b border-border-base transition-colors duration-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex items-center justify-between h-16">
          <!-- Logo -->
          <div class="flex-shrink-0 flex items-center">
            <router-link 
              to="/" 
              class="flex items-center space-x-2 text-primary-600 hover:text-primary-700 font-extrabold text-2xl tracking-tight transition-colors"
              aria-label="EventSphere Home"
            >
              <span class="bg-gradient-to-r from-primary-600 to-primary-500 text-white p-2 rounded-xl shadow-md shadow-primary-200">
                <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="2.5" stroke="currentColor" class="w-5 h-5">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M16.5 6v.75m0 3v.75m0 3v.75m0 3V18m-9-5.25h5.25M7.5 15h3M3.375 5.25c-.621 0-1.125.504-1.125 1.125v3.026a2.999 2.999 0 0 1 0 5.198v3.026c0 .621.504 1.125 1.125 1.125h17.25c.621 0 1.125-.504 1.125-1.125v-3.026a2.999 2.999 0 0 1 0-5.198V6.375c0-.621-.504-1.125-1.125-1.125H3.375Z" />
                </svg>
              </span>
              <span class="bg-gradient-to-r from-slate-900 to-slate-700 dark:from-white dark:to-slate-300 bg-clip-text text-transparent">EventSphere</span>
            </router-link>
          </div>

          <!-- Desktop Navigation -->
          <nav class="hidden md:flex space-x-8 text-sm font-medium" aria-label="Main Navigation">
            <router-link 
              :to="authStore.isAuthenticated ? '/' : '/#highlights'" 
              class="text-text-muted hover:text-primary-600 dark:hover:text-primary-400 transition-colors py-2"
              active-class="text-primary-600 dark:text-primary-400 border-b-2 border-primary-500"
            >
              Find Events
            </router-link>
            <router-link 
              v-if="authStore.isAuthenticated && authStore.currentUser?.role !== 'admin'"
              to="/bookings" 
              class="text-text-muted hover:text-primary-600 dark:hover:text-primary-400 transition-colors py-2"
              active-class="text-primary-600 dark:text-primary-400 border-b-2 border-primary-500"
            >
              My Tickets
            </router-link>
            <router-link 
              v-if="authStore.currentUser?.role === 'admin'"
              to="/admin" 
              class="text-text-muted hover:text-primary-600 dark:hover:text-primary-400 transition-colors py-2"
              active-class="text-primary-600 dark:text-primary-400 border-b-2 border-primary-500"
            >
              Admin Console
            </router-link>
          </nav>

          <!-- Desktop Actions -->
          <div class="hidden md:flex items-center space-x-5">
            <!-- Theme Toggle Button -->
            <button 
              type="button" 
              class="p-2 rounded-xl text-text-muted hover:text-primary-600 hover:bg-bg-muted outline-none focus:ring-2 focus:ring-primary-500 transition-all"
              aria-label="Toggle theme mode"
              @click="uiStore.toggleTheme"
            >
              <SunIcon v-if="uiStore.theme === 'dark'" class="w-4.5 h-4.5" />
              <MoonIcon v-else class="w-4.5 h-4.5" />
            </button>

            <!-- User Status -->
            <div v-if="authStore.isAuthenticated && authStore.currentUser" class="flex items-center space-x-4 text-sm font-medium">
              <span class="text-text-muted">
                Hello, <span class="font-extrabold text-text-base">{{ authStore.currentUser.name }}</span>
              </span>
              <button 
                type="button"
                class="text-red-500 hover:text-red-600 font-bold transition-colors outline-none focus:underline"
                @click="handleLogout"
              >
                Sign Out
              </button>
            </div>
            
            <router-link 
              v-else
              to="/login" 
              class="inline-flex items-center space-x-2 text-text-base hover:text-primary-600 dark:hover:text-primary-400 font-semibold text-sm transition-colors"
            >
              <UserIcon class="w-4 h-4" />
              <span>Sign In</span>
            </router-link>
          </div>

          <!-- Mobile menu button -->
          <div class="flex items-center space-x-3 md:hidden">
            <!-- Theme Toggle Mobile -->
            <button 
              type="button" 
              class="p-2 rounded-xl text-text-muted hover:text-primary-600 hover:bg-bg-muted outline-none focus:ring-2 focus:ring-primary-500 transition-all"
              aria-label="Toggle theme mode"
              @click="uiStore.toggleTheme"
            >
              <SunIcon v-if="uiStore.theme === 'dark'" class="w-4.5 h-4.5" />
              <MoonIcon v-else class="w-4.5 h-4.5" />
            </button>

            <button 
              type="button" 
              class="inline-flex items-center justify-center p-2 rounded-lg text-text-muted hover:text-primary-600 hover:bg-bg-muted focus:outline-none focus:ring-2 focus:ring-primary-500" 
              :aria-expanded="isMobileMenuOpen"
              aria-controls="mobile-menu"
              @click="toggleMobileMenu"
            >
              <span class="sr-only">Open main menu</span>
              <MenuIcon v-if="!isMobileMenuOpen" class="block h-6 w-6" aria-hidden="true" />
              <XIcon v-else class="block h-6 w-6" aria-hidden="true" />
            </button>
          </div>
        </div>
      </div>

      <!-- Mobile Menu (Drawer style) -->
      <transition
        enter-active-class="transition duration-150 ease-out"
        enter-from-class="opacity-0 -translate-y-4"
        enter-to-class="opacity-100 translate-y-0"
        leave-active-class="transition duration-100 ease-in"
        leave-from-class="opacity-100 translate-y-0"
        leave-to-class="opacity-0 -translate-y-4"
      >
        <div v-show="isMobileMenuOpen" class="md:hidden border-b border-border-base bg-bg-surface" id="mobile-menu">
          <div class="px-2 pt-2 pb-3 space-y-1">
            <router-link 
              :to="authStore.isAuthenticated ? '/' : '/#highlights'" 
              class="block px-3 py-2.5 rounded-lg text-base font-medium text-text-base hover:text-primary-600 hover:bg-bg-muted transition-colors"
              active-class="bg-bg-muted text-primary-600 dark:text-primary-400"
              @click="closeMobileMenu"
            >
              Find Events
            </router-link>
            
            <router-link 
              v-if="authStore.isAuthenticated && authStore.currentUser?.role !== 'admin'"
              to="/bookings" 
              class="block px-3 py-2.5 rounded-lg text-base font-medium text-text-base hover:text-primary-600 hover:bg-bg-muted transition-colors"
              active-class="bg-bg-muted text-primary-600 dark:text-primary-400"
              @click="closeMobileMenu"
            >
              My Tickets
            </router-link>

            <router-link 
              v-if="authStore.currentUser?.role === 'admin'"
              to="/admin" 
              class="block px-3 py-2.5 rounded-lg text-base font-medium text-text-base hover:text-primary-600 hover:bg-bg-muted transition-colors"
              active-class="bg-bg-muted text-primary-600 dark:text-primary-400"
              @click="closeMobileMenu"
            >
              Admin Console
            </router-link>

            <button
              v-if="authStore.isAuthenticated"
              type="button" 
              class="w-full text-left px-3 py-2.5 rounded-lg text-base font-medium text-red-500 hover:bg-red-50 dark:hover:bg-red-950/20 transition-colors outline-none"
              @click="handleLogout"
            >
              Sign Out
            </button>
            
            <router-link 
              v-else
              to="/login" 
              class="block px-3 py-2.5 rounded-lg text-base font-medium text-text-base hover:text-primary-600 hover:bg-bg-muted transition-colors"
              active-class="bg-bg-muted text-primary-600 dark:text-primary-400"
              @click="closeMobileMenu"
            >
              Sign In
            </router-link>
          </div>
        </div>
      </transition>
    </header>

    <!-- Main Content Area -->
    <main id="main-content" class="flex-grow focus:outline-none" tabindex="-1">
      <slot />
    </main>

    <!-- Footer -->
    <footer class="bg-slate-900 text-slate-400 border-t border-slate-800">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
          <!-- Footer Branding -->
          <div class="md:col-span-2 space-y-4">
            <div class="flex items-center space-x-2 text-white font-extrabold text-2xl tracking-tight">
              <span class="bg-primary-600 text-white p-1.5 rounded-lg">
                <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="2.5" stroke="currentColor" class="w-4 h-4">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M16.5 6v.75m0 3v.75m0 3v.75m0 3V18m-9-5.25h5.25M7.5 15h3M3.375 5.25c-.621 0-1.125.504-1.125 1.125v3.026a2.999 2.999 0 0 1 0 5.198v3.026c0 .621.504 1.125 1.125 1.125h17.25c.621 0 1.125-.504 1.125-1.125v-3.026a2.999 2.999 0 0 1 0-5.198V6.375c0-.621-.504-1.125-1.125-1.125H3.375Z" />
                </svg>
              </span>
              <span>EventSphere</span>
            </div>
            <p class="text-sm max-w-sm">
              Discover, experience, and book your spot at top events around the world. EventSphere powers experiences that bring people together.
            </p>
          </div>

          <!-- Links Column 1 -->
          <div>
            <h3 class="text-white text-sm font-semibold tracking-wider uppercase mb-4">Discover</h3>
            <ul class="space-y-2 text-sm">
              <li><router-link to="/" class="hover:text-white transition-colors">All Events</router-link></li>
              <li><router-link to="/" class="hover:text-white transition-colors">Concerts & Shows</router-link></li>
              <li><router-link to="/" class="hover:text-white transition-colors">Workshops & Classes</router-link></li>
            </ul>
          </div>

          <!-- Links Column 2 -->
          <div>
            <h3 class="text-white text-sm font-semibold tracking-wider uppercase mb-4">Support</h3>
            <ul class="space-y-2 text-sm">
              <li><router-link to="/" class="hover:text-white transition-colors">Help Center</router-link></li>
              <li><router-link to="/" class="hover:text-white transition-colors">Contact Us</router-link></li>
              <li><router-link to="/" class="hover:text-white transition-colors">Privacy Policy</router-link></li>
            </ul>
          </div>
        </div>

        <div class="mt-8 pt-8 border-t border-slate-800 text-center text-xs">
          <p>&copy; {{ new Date().getFullYear() }} EventSphere Inc. All rights reserved. Accessibly designed with heart.</p>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { 
  Menu as MenuIcon, 
  X as XIcon, 
  User as UserIcon,
  Sun as SunIcon,
  Moon as MoonIcon
} from '@lucide/vue'
import { useAuthStore } from '@/stores/auth'
import { useUiStore } from '@/stores/ui'

const router = useRouter()
const authStore = useAuthStore()
const uiStore = useUiStore()

const isMobileMenuOpen = ref(false)

const toggleMobileMenu = () => {
  isMobileMenuOpen.value = !isMobileMenuOpen.value
}

const closeMobileMenu = () => {
  isMobileMenuOpen.value = false
}

const handleLogout = () => {
  authStore.logout()
  closeMobileMenu()
  router.push('/')
}
</script>
