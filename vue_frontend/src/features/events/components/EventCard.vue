<template>
  <!-- SKELETON LOADING STATE -->
  <div 
    v-if="loading"
    class="flex flex-col bg-bg-surface border border-border-base rounded-2xl overflow-hidden h-full shadow-sm animate-pulse"
    aria-hidden="true"
  >
    <!-- Skeleton Image Cover -->
    <div class="aspect-video w-full bg-bg-muted"></div>

    <!-- Skeleton Content Box -->
    <div class="p-5 flex-grow flex flex-col justify-between space-y-6">
      <div class="space-y-3">
        <!-- Date/Time info line -->
        <div class="h-3 w-1/3 bg-bg-muted rounded"></div>
        <!-- Title line -->
        <div class="h-5 w-3/4 bg-bg-muted rounded"></div>
        <!-- Description lines -->
        <div class="space-y-2">
          <div class="h-3 w-full bg-bg-muted rounded"></div>
          <div class="h-3 w-5/6 bg-bg-muted rounded"></div>
        </div>
      </div>

      <!-- Skeleton Footer -->
      <div class="space-y-4 pt-4 border-t border-border-base">
        <!-- Location details -->
        <div class="space-y-2">
          <div class="h-3 w-2/3 bg-bg-muted rounded font-medium"></div>
          <div class="h-3 w-1/2 bg-bg-muted rounded"></div>
        </div>
        <!-- Price and CTA -->
        <div class="flex items-center justify-between pt-2">
          <div class="space-y-1 w-1/4">
            <div class="h-2.5 w-1/2 bg-bg-muted rounded"></div>
            <div class="h-4 w-full bg-bg-muted rounded"></div>
          </div>
          <div class="h-8.5 w-24 bg-bg-muted rounded-lg"></div>
        </div>
      </div>
    </div>
  </div>

  <!-- ACTUAL EVENT CARD CONTENT -->
  <article 
    v-else-if="event"
    ref="cardRef"
    class="event-card-item flex flex-col bg-bg-surface border border-border-base rounded-2xl overflow-hidden h-full relative shadow-sm transition-colors duration-200"
    @mouseenter="handleMouseEnter"
    @mouseleave="onMouseLeave"
    @focusin="prefetchEventDetails"
  >
    <!-- Favorite Icon Button -->
    <button 
      type="button" 
      class="absolute top-3 left-3 p-1.5 rounded-full bg-bg-surface/90 backdrop-blur-sm text-text-muted hover:text-red-500 shadow-sm border border-border-base hover:scale-115 active:scale-90 transition-all duration-200 outline-none focus:ring-2 focus:ring-primary-500 focus:ring-offset-1 z-10"
      :aria-label="isFavorited ? 'Remove from favorites' : 'Add to favorites'"
      :aria-pressed="isFavorited"
      @click.prevent="toggleFavorite"
    >
      <HeartIcon 
        class="w-4 h-4 transition-all duration-300"
        :class="isFavorited ? 'fill-red-500 text-red-500 scale-105' : 'text-text-muted'" 
        aria-hidden="true"
      />
    </button>

    <!-- Card Cover Image & Category Badge -->
    <div class="relative w-full overflow-hidden bg-bg-muted">
      <OptimizedImage 
        :src="event.imageUrl" 
        :alt="event.title" 
        classes="hover:scale-105 transition-all duration-500"
        width="384"
        height="216"
        aspect-ratio="video"
        loading="lazy"
      />
      <span 
        :class="[
          'absolute top-3 right-3 text-xs font-semibold px-2.5 py-1 rounded-full uppercase tracking-wider text-white shadow-sm z-10',
          categoryColors[event.category] || 'bg-slate-500'
        ]"
      >
        {{ event.category }}
      </span>
    </div>

    <!-- Card Content -->
    <div class="p-5 flex-grow flex flex-col justify-between">
      <div>
        <!-- Date / Time Info -->
        <div class="flex items-center space-x-2 text-xs font-semibold text-primary-600 mb-2">
          <CalendarIcon class="w-3.5 h-3.5" aria-hidden="true" />
          <time :datetime="event.date">{{ formattedDate }}</time>
          <span>&bull;</span>
          <span>{{ event.time }}</span>
        </div>

        <!-- Title -->
        <h3 class="text-lg font-bold text-text-base mb-2 leading-snug line-clamp-1">
          {{ event.title }}
        </h3>

        <!-- Description -->
        <p class="text-text-muted text-sm line-clamp-2 mb-4 leading-relaxed">
          {{ event.description }}
        </p>
      </div>

      <!-- Footer Info -->
      <div class="space-y-4 pt-4 border-t border-border-base flex-shrink-0">
        <!-- Location / Tickets info -->
        <div class="flex flex-col space-y-1.5 text-xs text-text-muted">
          <div class="flex items-center space-x-2">
            <MapPinIcon v-if="event.locationType === 'physical'" class="w-4 h-4 text-text-muted flex-shrink-0" aria-hidden="true" />
            <GlobeIcon v-else class="w-4 h-4 text-text-muted flex-shrink-0" aria-hidden="true" />
            <span class="truncate">{{ event.location }}</span>
          </div>
          <div class="flex items-center space-x-2">
            <UsersIcon class="w-4 h-4 text-text-muted flex-shrink-0" aria-hidden="true" />
            <span v-if="event.availableTickets > 0">
              {{ event.availableTickets }} of {{ event.capacity }} tickets left
            </span>
            <span v-else class="text-red-500 font-medium">Sold Out</span>
          </div>
        </div>

        <!-- Price and CTA -->
        <div class="flex items-center justify-between pt-2">
          <div class="flex flex-col">
            <span class="text-xs text-text-muted">Price</span>
            <span class="text-lg font-extrabold text-text-base">
              {{ event.price === 0 ? 'Free' : `$${event.price.toFixed(2)}` }}
            </span>
          </div>
          
          <router-link :to="authStore.isAuthenticated ? `/events/${event.id}` : `/login?redirect=/events/${event.id}`" class="no-underline">
            <BaseButton size="sm" :variant="event.availableTickets > 0 && !isAdmin ? 'primary' : 'outline'" :disabled="event.availableTickets === 0 && !isAdmin">
              <template v-if="isAdmin">View Details</template>
              <template v-else-if="event.availableTickets > 0">Get Tickets</template>
              <template v-else>Closed</template>
            </BaseButton>
          </router-link>
        </div>
      </div>
    </div>
  </article>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { gsap } from 'gsap'
import type { Event } from '@/types'
import { 
  Calendar as CalendarIcon, 
  MapPin as MapPinIcon, 
  Globe as GlobeIcon, 
  Users as UsersIcon,
  Heart as HeartIcon
} from '@lucide/vue'
import BaseButton from '@/components/common/BaseButton.vue'
import OptimizedImage from '@/components/common/OptimizedImage.vue'

import { useAuthStore } from '@/stores/auth'

interface Props {
  event?: Event
  loading?: boolean
  isFavorited?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  loading: false,
  isFavorited: false,
})

const emit = defineEmits<{
  (e: 'toggle-favorite', eventId: string): void
}>()

const authStore = useAuthStore()
const isAdmin = computed(() => authStore.currentUser?.role === 'admin')

const prefetchEventDetails = () => {
  // Trigger component chunk prefetch
  import('@/features/events/views/EventDetailView.vue')
}

const handleMouseEnter = () => {
  onMouseEnter()
  prefetchEventDetails()
}

// Date Formatting
const formattedDate = computed(() => {
  if (!props.event) return ''
  return new Date(props.event.date).toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric'
  })
})

const toggleFavorite = (e: MouseEvent) => {
  e.preventDefault()
  if (props.event) {
    emit('toggle-favorite', props.event.id)
  }
}

const categoryColors: Record<string, string> = {
  music: 'bg-indigo-600',
  technology: 'bg-violet-600',
  workshop: 'bg-teal-600',
  comedy: 'bg-amber-600',
  design: 'bg-rose-600',
}

const cardRef = ref<HTMLElement | null>(null)

const onMouseEnter = () => {
  if (!cardRef.value || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
  gsap.to(cardRef.value, {
    y: -8,
    scale: 1.01,
    boxShadow: '0 20px 25px -5px rgb(0 0 0 / 0.08), 0 8px 10px -6px rgb(0 0 0 / 0.08)',
    duration: 0.3,
    ease: 'power2.out',
    overwrite: 'auto'
  })
}

const onMouseLeave = () => {
  if (!cardRef.value || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
  gsap.to(cardRef.value, {
    y: 0,
    scale: 1,
    boxShadow: '0 1px 2px 0 rgb(0 0 0 / 0.05)',
    duration: 0.35,
    ease: 'power2.out',
    overwrite: 'auto'
  })
}
</script>
