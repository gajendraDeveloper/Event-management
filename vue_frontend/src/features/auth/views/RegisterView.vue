<template>
  <DefaultLayout>
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 flex items-center justify-center min-h-[calc(100vh-16rem)]">
      <!-- Register Container Card -->
      <div class="max-w-md w-full bg-bg-surface border border-border-base rounded-3xl p-8 shadow-xl shadow-slate-100/50 dark:shadow-none space-y-6">
        
        <!-- Header info -->
        <div class="text-center space-y-2">
          <h1 class="text-2xl font-extrabold text-text-base tracking-tight">Create Account</h1>
          <p class="text-sm text-text-muted">Sign up today to discover and book extraordinary events.</p>
        </div>

        <!-- Form fields -->
        <form @submit.prevent="handleRegister" class="space-y-5" novalidate>
          <BaseInput
            id="register-name"
            v-model="name"
            type="text"
            label="Full Name"
            placeholder="John Doe"
            required
            :error="nameError"
          />

          <BaseInput
            id="register-email"
            v-model="email"
            type="email"
            label="Email Address"
            placeholder="you@example.com"
            required
            :error="emailError"
          />

          <BaseInput
            id="register-password"
            v-model="password"
            type="password"
            label="Password"
            placeholder="&bull;&bull;&bull;&bull;&bull;&bull;&bull;&bull;"
            required
            :error="passwordError"
          />

          <BaseInput
            id="register-confirm-password"
            v-model="confirmPassword"
            type="password"
            label="Confirm Password"
            placeholder="&bull;&bull;&bull;&bull;&bull;&bull;&bull;&bull;"
            required
            :error="confirmPasswordError"
          />

          <!-- Submit Button -->
          <BaseButton
            type="submit"
            class="w-full mt-2"
            size="lg"
            :is-loading="authStore.isRegistering"
          >
            Create Account
          </BaseButton>
        </form>

        <!-- Divider line -->
        <div class="relative flex py-2 items-center">
          <div class="flex-grow border-t border-border-base"></div>
          <span class="flex-shrink mx-4 text-text-muted text-xs uppercase tracking-wider font-semibold">Already have an account?</span>
          <div class="flex-grow border-t border-border-base"></div>
        </div>

        <!-- Secondary action -->
        <div class="text-center">
          <p class="text-sm text-text-muted">
            Already have an account?
            <router-link to="/login" class="font-bold text-primary-600 hover:text-primary-700 transition-colors ml-1">
              Sign in instead
            </router-link>
          </p>
        </div>

      </div>
    </div>
  </DefaultLayout>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import DefaultLayout from '@/layouts/DefaultLayout.vue'
import BaseInput from '@/components/common/BaseInput.vue'
import BaseButton from '@/components/common/BaseButton.vue'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

// Form States
const name = ref('')
const email = ref('')
const password = ref('')
const confirmPassword = ref('')

// Errors
const nameError = ref('')
const emailError = ref('')
const passwordError = ref('')
const confirmPasswordError = ref('')

// Reset validation states on change
watch(name, () => {
  if (name.value.trim()) nameError.value = ''
})
watch(email, () => {
  if (email.value.trim()) emailError.value = ''
})
watch(password, () => {
  if (password.value.trim()) passwordError.value = ''
})
watch(confirmPassword, () => {
  if (confirmPassword.value.trim()) confirmPasswordError.value = ''
})

const handleRegister = async () => {
  let hasError = false

  // Validate Name
  if (!name.value.trim()) {
    nameError.value = 'Full name is required'
    hasError = true
  }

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

  // Validate Confirm Password
  if (confirmPassword.value !== password.value) {
    confirmPasswordError.value = 'Passwords do not match'
    hasError = true
  }

  if (hasError) return

  const success = await authStore.register(name.value, email.value, password.value)
  
  if (success) {
    router.push('/')
  }
}
</script>
