import { defineStore } from 'pinia'
import { ref, computed, watch } from 'vue'
import type { User } from '@/types'

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'

export const useAuthStore = defineStore('auth', () => {
  const currentUser = ref<User | null>(
    JSON.parse(localStorage.getItem('eventsphere_auth') || 'null')
  )
  const token = ref<string | null>(
    localStorage.getItem('eventsphere_token') || null
  )
  const refreshToken = ref<string | null>(
    localStorage.getItem('eventsphere_refresh_token') || null
  )
  const isLoggingIn = ref(false)
  const isRegistering = ref(false)

  // Watch for session changes to serialize to storage
  watch(currentUser, (newUser) => {
    localStorage.setItem('eventsphere_auth', JSON.stringify(newUser))
  }, { deep: true })

  watch(token, (newToken) => {
    if (newToken) {
      localStorage.setItem('eventsphere_token', newToken)
    } else {
      localStorage.removeItem('eventsphere_token')
    }
  })

  watch(refreshToken, (newRefreshToken) => {
    if (newRefreshToken) {
      localStorage.setItem('eventsphere_refresh_token', newRefreshToken)
    } else {
      localStorage.removeItem('eventsphere_refresh_token')
    }
  })

  // Getters
  const isAuthenticated = computed(() => currentUser.value !== null)
  const userRole = computed(() => currentUser.value?.role || null)

  // Actions
  const login = async (email: string, passwordHash: string): Promise<boolean> => {
    isLoggingIn.value = true
    try {
      // 1. Get tokens via OAuth2 Password Flow
      const formData = new URLSearchParams()
      formData.append('username', email.trim().toLowerCase())
      formData.append('password', passwordHash)

      const tokenRes = await fetch(`${API_BASE}/auth/login`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: formData,
      })

      if (!tokenRes.ok) {
        return false
      }

      const tokenData = await tokenRes.json()
      token.value = tokenData.accessToken || tokenData.access_token
      refreshToken.value = tokenData.refreshToken || tokenData.refresh_token

      // 2. Fetch User Profile
      const meRes = await fetch(`${API_BASE}/auth/me`, {
        headers: {
          'Authorization': `Bearer ${token.value}`
        }
      })

      if (!meRes.ok) {
        logout()
        return false
      }

      const userData = await meRes.json()
      currentUser.value = {
        id: String(userData.id),
        name: userData.name,
        email: userData.email,
        role: userData.role
      }
      return true
    } catch (err) {
      console.error('Login error:', err)
      return false
    } finally {
      isLoggingIn.value = false
    }
  }

  const register = async (name: string, email: string, passwordHash: string): Promise<boolean> => {
    isRegistering.value = true
    try {
      const res = await fetch(`${API_BASE}/auth/register`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          name: name.trim(),
          email: email.trim().toLowerCase(),
          password: passwordHash,
          role: 'attendee'
        })
      })

      if (!res.ok) {
        return false
      }

      // Automatically login after successful signup
      return await login(email.trim().toLowerCase(), passwordHash)
    } catch (err) {
      console.error('Registration error:', err)
      return false
    } finally {
      isRegistering.value = false
    }
  }

  const logout = () => {
    currentUser.value = null
    token.value = null
    refreshToken.value = null
  }

  return {
    currentUser,
    token,
    refreshToken,
    isLoggingIn,
    isRegistering,
    isAuthenticated,
    userRole,
    login,
    register,
    logout
  }
})
