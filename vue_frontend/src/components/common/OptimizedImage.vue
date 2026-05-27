<template>
  <div 
    class="relative overflow-hidden bg-slate-100 dark:bg-slate-800"
    :class="[aspectRatioClass, containerClass]"
    :style="containerStyle"
  >
    <!-- Blur placeholder/pulsing skeleton -->
    <div 
      v-if="!isLoaded" 
      class="absolute inset-0 transition-opacity duration-300 z-10"
      :style="placeholderStyle"
      :class="{ 'animate-pulse bg-slate-200 dark:bg-slate-700': !hasPlaceholderImage }"
    >
      <img 
        v-if="hasPlaceholderImage"
        :src="placeholderUrl" 
        alt="" 
        class="w-full h-full object-cover filter blur-md scale-105"
        width="20"
        height="20"
        aria-hidden="true"
      />
    </div>

    <!-- Main optimized image -->
    <img 
      v-if="currentSrc"
      :src="currentSrc" 
      :srcset="srcset"
      :sizes="sizes"
      :alt="alt" 
      :width="width"
      :height="height"
      :loading="loading"
      decoding="async"
      class="w-full h-full object-cover transition-opacity duration-500 ease-out"
      :class="[isLoaded ? 'opacity-100' : 'opacity-0', classes]"
      @load="onLoad"
      @error="onError"
    />
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'

const props = withDefaults(defineProps<{
  src: string
  alt: string
  width?: string | number
  height?: string | number
  aspectRatio?: 'video' | 'square' | 'portrait' | 'wide' | 'none'
  loading?: 'lazy' | 'eager'
  sizes?: string
  classes?: string
  containerClass?: string
}>(), {
  aspectRatio: 'video',
  loading: 'lazy',
  sizes: '(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw',
  classes: '',
  containerClass: ''
})

const isLoaded = ref(false)
const hasError = ref(false)

const isUnsplash = computed(() => {
  return props.src.includes('images.unsplash.com')
})

const hasPlaceholderImage = computed(() => {
  return isUnsplash.value && !hasError.value
})

const placeholderUrl = computed(() => {
  if (!isUnsplash.value) return ''
  // Use a tiny 20px image as a blur placeholder
  return props.src.split('?')[0] + '?w=20&auto=format&fit=crop&q=20'
})

const placeholderStyle = computed(() => {
  return hasPlaceholderImage.value ? { filter: 'blur(10px)', transform: 'scale(1.1)' } : {}
})

const currentSrc = computed(() => {
  if (hasError.value) {
    // Fallback Unsplash image
    return 'https://images.unsplash.com/photo-1501281668745-f7f57925c3b4?w=800&auto=format&fit=crop&q=80'
  }
  if (!isUnsplash.value) return props.src

  // Clean the source url of any w= parameter
  const baseUrl = props.src.split('?')[0]
  return `${baseUrl}?w=800&auto=format&fit=crop&q=80`
})

const srcset = computed(() => {
  if (!isUnsplash.value || hasError.value) return undefined

  const baseUrl = props.src.split('?')[0]
  // Generate a set of responsive image widths
  const widths = [320, 480, 640, 800, 1024, 1200, 1600]
  return widths
    .map(w => `${baseUrl}?w=${w}&auto=format&fit=crop&q=80 ${w}w`)
    .join(', ')
})

const aspectRatioClass = computed(() => {
  switch (props.aspectRatio) {
    case 'video': return 'aspect-video w-full'
    case 'square': return 'aspect-square w-full'
    case 'portrait': return 'aspect-[3/4] w-full'
    case 'wide': return 'aspect-[21/9] w-full'
    default: return ''
  }
})

const containerStyle = computed(() => {
  if (props.aspectRatio === 'none' && props.width && props.height) {
    return {
      width: typeof props.width === 'number' ? `${props.width}px` : props.width,
      height: typeof props.height === 'number' ? `${props.height}px` : props.height,
    }
  }
  return {}
})

const onLoad = () => {
  isLoaded.value = true
}

const onError = () => {
  hasError.value = true
}
</script>
