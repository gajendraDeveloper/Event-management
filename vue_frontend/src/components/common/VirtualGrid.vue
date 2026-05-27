<template>
  <div ref="rootRef" class="w-full relative" :style="{ minHeight: `${totalHeight}px` }">
    <div 
      class="w-full"
      :style="{ 
        transform: `translateY(${offsetY}px)`, 
        position: 'absolute', 
        left: 0, 
        right: 0 
      }"
    >
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-8">
        <!-- Render items by slot, passing the item -->
        <slot 
          v-for="(item, idx) in visibleItems" 
          :key="item[keyField] || idx" 
          :item="item" 
        />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'

const props = withDefaults(defineProps<{
  items: any[]
  itemHeight?: number // Expected height of each grid row (including vertical gap)
  keyField?: string
  overscan?: number // Number of rows to render outside visible viewport
}>(), {
  itemHeight: 520, // Grid card is roughly 480-520px depending on screen width
  keyField: 'id',
  overscan: 1
})

const rootRef = ref<HTMLElement | null>(null)
const scrollTop = ref(0)
const viewportHeight = ref(window.innerHeight)
const cols = ref(3)

// Calculate columns based on width
const updateColsAndHeight = () => {
  const width = window.innerWidth
  if (width < 640) {
    cols.value = 1
  } else if (width < 1024) {
    cols.value = 2
  } else {
    cols.value = 3
  }
  viewportHeight.value = window.innerHeight
}

const handleScroll = () => {
  scrollTop.value = window.scrollY
}

onMounted(() => {
  updateColsAndHeight()
  handleScroll()
  window.addEventListener('scroll', handleScroll, { passive: true })
  window.addEventListener('resize', updateColsAndHeight, { passive: true })
})

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll)
  window.removeEventListener('resize', updateColsAndHeight)
})

// Group items into rows
const rows = computed(() => {
  const result = []
  const list = props.items
  const size = cols.value
  for (let i = 0; i < list.length; i += size) {
    result.push(list.slice(i, i + size))
  }
  return result
})

const totalHeight = computed(() => {
  return rows.value.length * props.itemHeight
})

// Calculate visible row range
const visibleRange = computed(() => {
  if (!rootRef.value) return { start: 0, end: rows.value.length }
  
  const rect = rootRef.value.getBoundingClientRect()
  const elementOffsetTop = rect.top + window.scrollY
  
  // Calculate relative scroll position
  const relativeScrollTop = Math.max(0, window.scrollY - elementOffsetTop)
  
  const startRow = Math.max(0, Math.floor(relativeScrollTop / props.itemHeight) - props.overscan)
  const endRow = Math.min(
    rows.value.length,
    Math.ceil((relativeScrollTop + viewportHeight.value) / props.itemHeight) + props.overscan
  )
  
  return { start: startRow, end: endRow }
})

const visibleItems = computed(() => {
  const { start, end } = visibleRange.value
  const visibleRows = rows.value.slice(start, end)
  // Flatten visible rows back into a single array
  return visibleRows.flat()
})

const offsetY = computed(() => {
  return visibleRange.value.start * props.itemHeight
})
</script>
