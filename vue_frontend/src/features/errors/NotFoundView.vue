<template>
  <DefaultLayout>
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 flex flex-col items-center justify-center text-center space-y-6">
      
      <!-- Visual indicator -->
      <div class="relative w-48 h-48 flex items-center justify-center bg-primary-50 rounded-full border border-primary-100 shadow-inner">
        <!-- Huge 404 text -->
        <span class="text-7xl font-extrabold text-primary-600 select-none font-sans">404</span>
        
        <!-- Floating details decoration -->
        <div class="absolute top-4 right-4 w-4 h-4 bg-secondary-400 rounded-full animate-bounce"></div>
        <div class="absolute bottom-6 left-6 w-3 h-3 bg-indigo-400 rounded-full"></div>
      </div>

      <!-- Description content -->
      <div class="max-w-md space-y-3">
        <h1 class="text-2xl font-extrabold text-slate-900 tracking-tight">Oops! Page Not Found</h1>
        <p class="text-slate-500 text-sm leading-relaxed">
          The page link you followed may have expired, or the event directory path has changed. Double check the address or return home.
        </p>
      </div>

      <!-- Call to Actions -->
      <div class="flex items-center space-x-4 pt-4">
        <router-link to="/">
          <BaseButton size="md">Discover Events</BaseButton>
        </router-link>
        <button 
          type="button"
          class="px-4 py-2 border border-slate-200 hover:border-slate-300 text-sm font-medium rounded-lg text-slate-700 hover:bg-slate-50 transition-colors"
          @click="goBack"
        >
          Go Back
        </button>
      </div>

    </div>
  </DefaultLayout>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import DefaultLayout from '@/layouts/DefaultLayout.vue'
import BaseButton from '@/components/common/BaseButton.vue'

const router = useRouter()

const goBack = () => {
  router.go(-1)
}
</script>
