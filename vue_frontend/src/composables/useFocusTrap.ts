import { watch, onUnmounted, ref, nextTick, type Ref } from 'vue'

const FOCUSABLE_SELECTOR = 'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'

export function useFocusTrap(containerRef: Ref<HTMLElement | null>, active: Ref<boolean>) {
  let previousActiveElement: HTMLElement | null = null
  const focusableElements = ref<HTMLElement[]>([])

  const updateFocusables = () => {
    if (containerRef.value) {
      focusableElements.value = Array.from(
        containerRef.value.querySelectorAll(FOCUSABLE_SELECTOR)
      ) as HTMLElement[]
    } else {
      focusableElements.value = []
    }
  }

  const handleKeyDown = (e: KeyboardEvent) => {
    if (e.key !== 'Tab') return
    
    // Refresh the focusable elements list dynamically in case elements have been added/removed
    updateFocusables()
    
    const elements = focusableElements.value
    if (elements.length === 0) {
      e.preventDefault()
      return
    }

    const firstEl = elements[0]
    const lastEl = elements[elements.length - 1]
    const activeEl = document.activeElement as HTMLElement

    if (e.shiftKey) {
      // Shift+Tab: loop from start to end
      if (activeEl === firstEl || !elements.includes(activeEl)) {
        lastEl.focus()
        e.preventDefault()
      }
    } else {
      // Tab: loop from end to start
      if (activeEl === lastEl || !elements.includes(activeEl)) {
        firstEl.focus()
        e.preventDefault()
      }
    }
  }

  const cleanup = () => {
    window.removeEventListener('keydown', handleKeyDown)
    if (previousActiveElement) {
      previousActiveElement.focus()
      previousActiveElement = null
    }
  }

  watch(active, (newVal) => {
    if (newVal) {
      // Save previously focused element to restore it on close
      previousActiveElement = document.activeElement as HTMLElement
      window.addEventListener('keydown', handleKeyDown)
      
      nextTick(() => {
        updateFocusables()
        if (focusableElements.value.length > 0) {
          focusableElements.value[0].focus()
        } else if (containerRef.value) {
          containerRef.value.focus()
        }
      })
    } else {
      cleanup()
    }
  }, { immediate: true })

  onUnmounted(() => {
    cleanup()
  })
}
