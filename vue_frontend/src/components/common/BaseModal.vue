<template>
  <teleport to="body" :disabled="!teleport">
    <transition
      :css="false"
      @enter="onEnter"
      @leave="onLeave"
    >
      <div
        v-if="isOpen"
        class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/60 backdrop-blur-sm"
        role="dialog"
        aria-modal="true"
        aria-labelledby="modal-title"
        @click="handleBackdropClick"
      >
        <!-- Modal Box -->
        <div
          ref="modalRef"
          class="modal-box bg-white dark:bg-slate-900 rounded-3xl max-w-lg w-full overflow-hidden shadow-2xl border border-slate-100 dark:border-slate-800 flex flex-col max-h-[90vh] outline-none"
          tabindex="-1"
          @click.stop
        >
          <!-- Header (with close trigger by default) -->
          <header class="px-6 py-5 border-b border-slate-100 dark:border-slate-800 flex items-center justify-between flex-shrink-0 bg-slate-50/50 dark:bg-slate-800/40">
            <slot name="header">
              <h2 id="modal-title" class="text-lg font-extrabold text-slate-900 dark:text-white tracking-tight">
                {{ title }}
              </h2>
            </slot>
            <button
              v-if="showCloseButton"
              type="button"
              class="p-2 rounded-xl text-slate-400 dark:text-slate-500 hover:text-slate-600 dark:hover:text-slate-300 hover:bg-slate-50 dark:hover:bg-slate-800 outline-none focus:ring-2 focus:ring-primary-500 transition-colors"
              aria-label="Close modal"
              @click="$emit('close')"
            >
              <XIcon class="w-4.5 h-4.5" aria-hidden="true" />
            </button>
          </header>

          <!-- Main Body Content Slot -->
          <div class="p-6 overflow-y-auto flex-grow text-slate-600 dark:text-slate-300">
            <slot />
          </div>

          <!-- Footer Actions Slot -->
          <footer
            v-if="$slots.footer"
            class="px-6 py-4 border-t border-slate-100 dark:border-slate-800 flex items-center justify-end space-x-3 bg-slate-50/50 dark:bg-slate-800/40 flex-shrink-0"
          >
            <slot name="footer" />
          </footer>
        </div>
      </div>
    </transition>
  </teleport>
</template>

<script setup lang="ts">
import { ref, toRef } from 'vue'
import { gsap } from 'gsap'
import { X as XIcon } from '@lucide/vue'
import { useScrollLock } from '@/composables/useScrollLock'
import { useFocusTrap } from '@/composables/useFocusTrap'
import { useEscapeKey } from '@/composables/useEscapeKey'

interface Props {
  isOpen: boolean
  title?: string
  teleport?: boolean
  closeOnBackdropClick?: boolean
  showCloseButton?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  title: '',
  teleport: true,
  closeOnBackdropClick: true,
  showCloseButton: true
})

const emit = defineEmits<{
  (e: 'close'): void
}>()

const modalRef = ref<HTMLElement | null>(null)
const isOpenRef = toRef(props, 'isOpen')

// Register composables for clean architecture, modularity, and accessibility
useScrollLock(isOpenRef)
useFocusTrap(modalRef, isOpenRef)
useEscapeKey(() => emit('close'), isOpenRef)

const handleBackdropClick = () => {
  if (props.closeOnBackdropClick) {
    emit('close')
  }
}

// GSAP Modal pop-in elastic spring animations
const onEnter = (el: Element, done: () => void) => {
  const modalBox = el.querySelector('.modal-box')
  if (!modalBox) {
    done()
    return
  }

  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    gsap.set(el, { opacity: 1 })
    gsap.set(modalBox, { scale: 1, y: 0 })
    done()
    return
  }

  gsap.fromTo(el, { opacity: 0 }, { opacity: 1, duration: 0.25, ease: 'power2.out' })
  gsap.fromTo(modalBox, 
    { scale: 0.92, y: 20 }, 
    { scale: 1, y: 0, duration: 0.35, ease: 'back.out(1.5)', onComplete: done }
  )
}

const onLeave = (el: Element, done: () => void) => {
  const modalBox = el.querySelector('.modal-box')
  if (!modalBox) {
    done()
    return
  }

  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    done()
    return
  }

  gsap.to(el, { opacity: 0, duration: 0.2, ease: 'power2.in' })
  gsap.to(modalBox, 
    { scale: 0.96, y: 15, duration: 0.2, ease: 'power2.in', onComplete: done }
  )
}
</script>
