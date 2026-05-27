<template>
  <DefaultLayout>
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 flex items-center justify-center min-h-[calc(100vh-16rem)]">
      <!-- Login Container Card -->
      <div class="max-w-md w-full bg-bg-surface border border-border-base rounded-3xl p-8 shadow-xl shadow-slate-100/50 dark:shadow-none space-y-6">
        
        <!-- Header info -->
        <div class="text-center space-y-2">
          <h1 class="text-2xl font-extrabold text-text-base tracking-tight">Welcome Back</h1>
          <p class="text-sm text-text-muted">Sign in to manage your tickets and bookings.</p>
        </div>

        <!-- Form fields -->
        <form @submit.prevent="handleLogin" class="space-y-5" novalidate>
          <BaseInput
            id="login-email"
            v-model="email"
            type="email"
            label="Email Address"
            placeholder="you@example.com"
            required
            :error="emailError"
          />

          <div class="space-y-1">
            <BaseInput
              id="login-password"
              v-model="password"
              type="password"
              label="Password"
              placeholder="&bull;&bull;&bull;&bull;&bull;&bull;&bull;&bull;"
              required
              :error="passwordError"
            />
            <div class="flex justify-end pt-1">
              <a href="#" class="text-xs font-semibold text-primary-600 hover:text-primary-700 transition-colors">
                Forgot password?
              </a>
            </div>
          </div>

          <!-- Submit Button -->
          <BaseButton
            type="submit"
            class="w-full mt-2"
            size="lg"
            :is-loading="authStore.isLoggingIn"
          >
            Sign In
          </BaseButton>
        </form>

        <!-- Divider line -->
        <div class="relative flex py-2 items-center">
          <div class="flex-grow border-t border-border-base"></div>
          <span class="flex-shrink mx-4 text-text-muted text-xs uppercase tracking-wider font-semibold">New to EventSphere?</span>
          <div class="flex-grow border-t border-border-base"></div>
        </div>

        <!-- Secondary action -->
        <div class="text-center">
          <p class="text-sm text-text-muted">
            Don't have an account?
            <router-link to="/register" class="font-bold text-primary-600 hover:text-primary-700 transition-colors ml-1">
              Sign up today
            </router-link>
          </p>
        </div>

      </div>
    </div>
  </DefaultLayout>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import DefaultLayout from '@/layouts/DefaultLayout.vue'
import BaseInput from '@/components/common/BaseInput.vue'
import BaseButton from '@/components/common/BaseButton.vue'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()

// Form States
const email = ref('')
const password = ref('')

// Errors
const emailError = ref('')
const passwordError = ref('')

// Reset validation states on change
watch(email, () => {
  if (email.value.trim()) emailError.value = ''
})
watch(password, () => {
  if (password.value.trim()) passwordError.value = ''
})

const handleLogin = async () => {
  let hasError = false

  // Validate Email
  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  if (!email.value.trim()) {
    emailError.value = 'Email address is required'
    hasError = true
  } else if (!emailPattern.test(email.value)) {
    emailError.value = 'Please enter a valid email address'
    hasError = true
  }

  // Validate Password
  if (!password.value) {
    passwordError.value = 'Password is required'
    hasError = true
  } else if (password.value.length < 6) {
    passwordError.value = 'Password must be at least 6 characters'
    hasError = true
  }

  if (hasError) return

  const success = await authStore.login(email.value, password.value)
  
  if (success) {
    const redirectPath = route.query.redirect as string || '/'
    router.push(redirectPath)
  } else {
    passwordError.value = 'Invalid credentials. Use user@eventsphere.com (pwd: password) or admin@gmail.com (pwd: Admin@123)'
  }
}
</script>