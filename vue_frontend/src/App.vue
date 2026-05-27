<template>
  <div class="relative min-h-screen">
    <!-- Top-aligned linear route transition loading bar -->
    <div 
      v-if="isRouteLoading"
      class="fixed top-0 left-0 right-0 h-1 bg-gradient-to-r from-primary-400 via-primary-600 to-indigo-600 z-[9999] overflow-hidden"
      role="progressbar"
      aria-label="Loading page"
      aria-valuemin="0"
      aria-valuemax="100"
    >
      <div class="h-full w-full bg-white/40 animate-slide-progress"></div>
    </div>
    
    <router-view v-slot="{ Component }">
      <transition
        mode="out-in"
        :css="false"
        @enter="onRouteEnter"
        @leave="onRouteLeave"
      >
        <component :is="Component" />
      </transition>
    </router-view>

    <!-- Global Toast Feed Container Overlay -->
    <div 
      class="fixed bottom-4 right-4 z-[9999] flex flex-col space-y-3 max-w-sm w-full px-4"
      aria-live="assertive"
      aria-atomic="true"
    >
      <transition-group
        enter-active-class="transition duration-300 ease-out transform"
        enter-from-class="translate-y-2 opacity-0 sm:translate-y-0 sm:translate-x-4"
        enter-to-class="translate-y-0 opacity-100 sm:translate-x-0"
        leave-active-class="transition duration-200 ease-in"
        leave-from-class="opacity-100"
        leave-to-class="opacity-0"
        move-class="transition duration-300 ease"
      >
        <div
          v-for="toast in uiStore.toasts"
          :key="toast.id"
          class="flex items-start space-x-3 p-4 rounded-2xl shadow-xl border border-border-base bg-bg-surface/95 backdrop-blur-md transition-all duration-200"
        >
          <!-- Status Icon Indicator -->
          <span :class="['p-1 rounded-lg flex-shrink-0 flex items-center justify-center', typeStyles[toast.type].iconBg]">
            <CheckIcon v-if="toast.type === 'success'" class="w-4 h-4 text-emerald-600" />
            <AlertIcon v-else-if="toast.type === 'error'" class="w-4 h-4 text-red-600" />
            <InfoIcon v-else class="w-4 h-4 text-blue-600" />
          </span>

          <!-- Message Body -->
          <p class="text-sm font-semibold text-text-base flex-grow pt-0.5 leading-snug">
            {{ toast.message }}
          </p>

          <!-- Manual Close Trigger -->
          <button
            type="button"
            class="text-text-muted hover:text-text-base p-1 hover:bg-bg-muted rounded-lg transition-colors flex-shrink-0"
            aria-label="Dismiss notification"
            @click="uiStore.removeToast(toast.id)"
          >
            <XIcon class="w-3.5 h-3.5" />
          </button>
        </div>
      </transition-group>
    </div>
  </div>
</template>

<script setup lang="ts">
import { isRouteLoading } from '@/router'
import { useUiStore } from '@/stores/ui'
import { 
  Check as CheckIcon, 
  AlertTriangle as AlertIcon, 
  Info as InfoIcon,
  X as XIcon 
} from '@lucide/vue'
import { gsap } from 'gsap'

const uiStore = useUiStore()

const typeStyles = {
  success: {
    iconBg: 'bg-emerald-50 text-emerald-600'
  },
  error: {
    iconBg: 'bg-red-50 text-red-600'
  },
  info: {
    iconBg: 'bg-blue-50 text-blue-600'
  }
}

const onRouteEnter = (el: Element, done: () => void) => {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    gsap.set(el, { opacity: 1, y: 0 })
    done()
    return
  }

  // Slide up and fade in
  gsap.fromTo(el, 
    { opacity: 0, y: 15 }, 
    { opacity: 1, y: 0, duration: 0.35, ease: 'power2.out', onComplete: done }
  )
}

const onRouteLeave = (el: Element, done: () => void) => {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    done()
    return
  }

  // Slide up slightly and fade out
  gsap.to(el, { opacity: 0, y: -15, duration: 0.25, ease: 'power2.in', onComplete: done })
}
</script>

<style>
@keyframes slide-progress {
  0% {
    transform: translateX(-100%);
  }
  50% {
    transform: translateX(-15%);
  }
  100% {
    transform: translateX(100%);
  }
}

.animate-slide-progress {
  animation: slide-progress 1.6s infinite ease-in-out;
  transform-origin: left;
}
</style>
