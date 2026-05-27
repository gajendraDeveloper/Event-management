import { defineStore } from 'pinia'
import { ref, watch } from 'vue'

export interface Toast {
  id: string
  message: string
  type: 'success' | 'error' | 'info'
  duration?: number
}

export const useUiStore = defineStore('ui', () => {
  // Load persisted theme or default to light
  const persistedTheme = localStorage.getItem('eventsphere_theme') as 'light' | 'dark' | null
  const theme = ref<'light' | 'dark'>(persistedTheme || 'light')
  const sidebarOpen = ref(false)
  const toasts = ref<Toast[]>([])

  // Watch for theme adjustments to persist and apply styles to DOM root element
  watch(theme, (newTheme) => {
    localStorage.setItem('eventsphere_theme', newTheme)
    applyTheme(newTheme)
  }, { immediate: true })

  // Inline DOM theme toggling utility
  function applyTheme(activeTheme: 'light' | 'dark') {
    const root = document.documentElement
    if (activeTheme === 'dark') {
      root.classList.add('dark')
    } else {
      root.classList.remove('dark')
    }
  }

  const toggleTheme = () => {
    theme.value = theme.value === 'light' ? 'dark' : 'light'
  }

  const toggleSidebar = () => {
    sidebarOpen.value = !sidebarOpen.value
  }

  const addToast = (message: string, type: 'success' | 'error' | 'info' = 'success', duration = 3000) => {
    const id = `toast-${Math.random().toString(36).substring(2, 9)}`
    const toast: Toast = { id, message, type, duration }
    toasts.value.push(toast)

    if (duration > 0) {
      setTimeout(() => {
        removeToast(id)
      }, duration)
    }
  }

  const removeToast = (id: string) => {
    toasts.value = toasts.value.filter(t => t.id !== id)
  }

  return {
    theme,
    sidebarOpen,
    toasts,
    toggleTheme,
    toggleSidebar,
    addToast,
    removeToast
  }
})
