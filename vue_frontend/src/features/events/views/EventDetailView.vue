<template>
  <DefaultLayout>
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 text-text-base">
      <!-- Back navigation link -->
      <router-link 
        to="/" 
        class="inline-flex items-center space-x-2 text-sm font-medium text-text-muted hover:text-primary-600 transition-colors mb-6 group"
      >
        <ChevronLeftIcon class="w-4 h-4 group-hover:-translate-x-0.5 transition-transform" />
        <span>Back to Events</span>
      </router-link>

      <!-- Event Details Grid -->
      <div v-if="event" class="grid grid-cols-1 lg:grid-cols-3 gap-8 items-start">
        <!-- Main Column (Left, 2 cols) -->
        <div class="lg:col-span-2 space-y-8">
          <!-- Event Image -->
          <div class="relative rounded-3xl overflow-hidden bg-bg-muted border border-border-base shadow-sm">
            <OptimizedImage 
              :src="event.imageUrl" 
              :alt="event.title" 
              width="800"
              height="450"
              aspect-ratio="video"
              loading="eager"
            />
            <span 
              :class="[
                'absolute top-4 left-4 text-xs font-semibold px-3 py-1 rounded-full uppercase tracking-wider text-white shadow-sm z-10',
                categoryColors[event.category] || 'bg-slate-500'
              ]"
            >
              {{ event.category }}
            </span>
          </div>

          <!-- Description and details -->
          <div class="space-y-6">
            <h1 class="text-3xl sm:text-4xl font-extrabold text-text-base tracking-tight leading-tight">
              {{ event.title }}
            </h1>
            
            <div class="prose prose-slate dark:prose-invert max-w-none">
              <h2 class="text-xl font-bold text-text-base mb-3">About this event</h2>
              <p class="text-text-muted leading-relaxed text-base">
                {{ event.description }}
              </p>
            </div>

            <!-- Organizer Info -->
            <div class="p-6 bg-bg-surface border border-border-base rounded-2xl flex items-center space-x-4">
              <div class="w-12 h-12 rounded-full bg-primary-100 dark:bg-primary-950/30 text-primary-600 dark:text-primary-400 flex items-center justify-center font-bold text-lg">
                {{ event.organizer.charAt(0) }}
              </div>
              <div>
                <span class="text-xs text-text-muted">Hosted by</span>
                <h3 class="text-sm font-bold text-text-base">{{ event.organizer }}</h3>
              </div>
            </div>
          </div>
        </div>

        <!-- Sidebar Widget Column (Right, 1 col) -->
        <div class="space-y-6 lg:sticky lg:top-24">
          <div class="bg-bg-surface border border-border-base rounded-3xl p-6 shadow-xl shadow-slate-100/50 dark:shadow-none space-y-6">
            <!-- Event Ticket Price Details -->
            <div class="flex items-baseline justify-between">
              <span class="text-sm text-text-muted font-medium">Ticket Price</span>
              <span class="text-2xl font-extrabold text-text-base">
                {{ event.price === 0 ? 'Free' : `$${event.price.toFixed(2)}` }}
              </span>
            </div>

            <!-- Date, Time, Location -->
            <div class="space-y-4 pt-4 border-t border-border-base">
              <div class="flex items-start space-x-3 text-sm text-text-muted">
                <CalendarIcon class="w-5 h-5 text-text-muted mt-0.5 flex-shrink-0" aria-hidden="true" />
                <div>
                  <p class="font-bold text-text-base">Date & Time</p>
                  <p class="text-text-base mt-0.5">{{ formattedDate }}</p>
                  <p class="text-xs text-text-muted mt-0.5">{{ event.time }} onwards</p>
                </div>
              </div>

              <div class="flex items-start space-x-3 text-sm text-text-muted">
                <MapPinIcon v-if="event.locationType === 'physical'" class="w-5 h-5 text-text-muted mt-0.5 flex-shrink-0" aria-hidden="true" />
                <GlobeIcon v-else class="w-5 h-5 text-text-muted mt-0.5 flex-shrink-0" aria-hidden="true" />
                <div>
                  <p class="font-bold text-text-base">Location</p>
                  <p class="text-text-base mt-0.5">{{ event.location }}</p>
                  <p class="text-xs text-text-muted uppercase tracking-wide font-semibold mt-1">
                    {{ event.locationType === 'physical' ? 'In-Person Event' : 'Online / Virtual' }}
                  </p>
                </div>
              </div>

              <div class="flex items-start space-x-3 text-sm text-text-muted">
                <UsersIcon class="w-5 h-5 text-text-muted mt-0.5 flex-shrink-0" aria-hidden="true" />
                <div>
                  <p class="font-bold text-text-base">Availability</p>
                  <p v-if="event.availableTickets > 0" class="text-text-base mt-0.5">
                    {{ event.availableTickets }} of {{ event.capacity }} slots left
                  </p>
                  <p v-else class="text-red-500 font-bold mt-0.5">Sold Out</p>
                </div>
              </div>
            </div>

            <!-- Checkout CTA Button -->
            <BaseButton
              class="w-full"
              size="lg"
              :variant="event.availableTickets > 0 && !isAdmin ? 'primary' : 'outline'"
              :disabled="event.availableTickets === 0 || isAdmin"
              @click="openBooking"
            >
              <template v-if="isAdmin">Admin Account (Read-Only)</template>
              <template v-else-if="event.availableTickets > 0">Register Now</template>
              <template v-else>Tickets Sold Out</template>
            </BaseButton>
          </div>
        </div>
      </div>

      <!-- Not Found Empty State -->
      <div v-else class="text-center py-20 max-w-md mx-auto">
        <h2 class="text-2xl font-extrabold text-text-base mb-2">Event Not Found</h2>
        <p class="text-text-muted mb-6">
          The event code you requested could not be located or has expired.
        </p>
        <router-link to="/">
          <BaseButton>Go back to find events</BaseButton>
        </router-link>
      </div>
    </div>

    <!-- Booking Checkouts Modal -->
    <BookingModal
      v-if="event"
      :is-open="isBookingModalOpen"
      :event="event"
      @close="closeBooking"
    />
  </DefaultLayout>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import DefaultLayout from '@/layouts/DefaultLayout.vue'
import BaseButton from '@/components/common/BaseButton.vue'
import OptimizedImage from '@/components/common/OptimizedImage.vue'
import BookingModal from '@/features/booking/components/BookingModal.vue'
import { useEventsStore } from '@/stores/events'
import { useAuthStore } from '@/stores/auth'
import { 
  ChevronLeft as ChevronLeftIcon, 
  Calendar as CalendarIcon, 
  MapPin as MapPinIcon, 
  Globe as GlobeIcon, 
  Users as UsersIcon 
} from '@lucide/vue'

const route = useRoute()
const router = useRouter()
const eventsStore = useEventsStore()
const authStore = useAuthStore()

const event = computed(() => {
  const id = route.params.id as string
  return id ? eventsStore.events.find(e => e.id === id) : undefined
})

const isBookingModalOpen = ref(false)

const formattedDate = computed(() => {
  if (!event.value) return ''
  return new Date(event.value.date).toLocaleDateString('en-US', {
    weekday: 'long',
    month: 'long',
    day: 'numeric',
    year: 'numeric'
  })
})

const isAdmin = computed(() => authStore.currentUser?.role === 'admin')

const openBooking = () => {
  if (isAdmin.value) return
  if (!authStore.isAuthenticated) {
    router.push({
      name: 'login',
      query: { redirect: route.fullPath }
    })
    return
  }
  isBookingModalOpen.value = true
}

const closeBooking = () => {
  isBookingModalOpen.value = false
}

onMounted(async () => {
  await eventsStore.fetchEvents()
})

const categoryColors: Record<string, string> = {
  music: 'bg-indigo-600',
  technology: 'bg-violet-600',
  workshop: 'bg-teal-600',
  comedy: 'bg-amber-600',
  design: 'bg-rose-600',
}
</script>
