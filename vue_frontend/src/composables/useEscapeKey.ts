import { watch, onUnmounted, type Ref } from 'vue'

export function useEscapeKey(callback: () => void, active: Ref<boolean>) {
  const handleKeyDown = (e: KeyboardEvent) => {
    if (e.key === 'Escape') {
      callback()
    }
  }

  watch(active, (newVal) => {
    if (newVal) {
      window.addEventListener('keydown', handleKeyDown)
    } else {
      window.removeEventListener('keydown', handleKeyDown)
    }
  }, { immediate: true })

  onUnmounted(() => {
    window.removeEventListener('keydown', handleKeyDown)
  })
}
