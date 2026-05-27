import { watch, onUnmounted, type Ref } from 'vue'

// Global counter of active scroll locks to prevent nested overlays from unlocking body scroll prematurely
let activeLocksCount = 0

export function useScrollLock(locked: Ref<boolean>) {
  let isLockedLocally = false

  const lock = () => {
    if (!isLockedLocally) {
      activeLocksCount++
      isLockedLocally = true
      if (activeLocksCount === 1) {
        document.body.classList.add('overflow-hidden')
      }
    }
  }

  const unlock = () => {
    if (isLockedLocally) {
      activeLocksCount = Math.max(0, activeLocksCount - 1)
      isLockedLocally = false
      if (activeLocksCount === 0) {
        document.body.classList.remove('overflow-hidden')
      }
    }
  }

  watch(locked, (newVal) => {
    if (newVal) {
      lock()
    } else {
      unlock()
    }
  }, { immediate: true })

  onUnmounted(() => {
    unlock()
  })
}
