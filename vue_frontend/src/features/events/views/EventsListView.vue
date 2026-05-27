<template>
  <DefaultLayout>
    <!-- 1. LANDING PAGE STATE (Unauthenticated Users) -->
    <div v-if="!authStore.isAuthenticated" class="space-y-20 pb-24 text-text-base">
      <!-- Premium Hero Section with Animated Mesh Glow -->
      <section 
        class="relative bg-slate-950 text-white py-24 md:py-32 overflow-hidden border-b border-slate-900"
        aria-label="Welcome Banner"
      >
        <!-- Background decorative details -->
        <div class="absolute inset-0 bg-[linear-gradient(to_bottom,rgba(255,255,255,0.02)_1px,transparent_1px),linear-gradient(to_right,rgba(255,255,255,0.02)_1px,transparent_1px)] bg-[size:32px_32px] opacity-40"></div>
        <div class="absolute inset-0 bg-[radial-gradient(circle_at_top_right,rgba(99,102,241,0.18),transparent_55%)]"></div>
        <div class="absolute -left-16 -bottom-16 w-96 h-96 rounded-full bg-indigo-600/10 blur-[100px]"></div>

        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 flex flex-col lg:flex-row items-center justify-between gap-16">
          <div class="max-w-2xl space-y-6 text-center lg:text-left">
            <span class="inline-flex items-center px-3.5 py-1 rounded-full text-xs font-semibold bg-primary-500/10 text-primary-300 border border-primary-500/25 uppercase tracking-widest">
              ✨ Experience Elevated
            </span>
            <h1 class="text-4xl sm:text-5xl lg:text-6xl font-extrabold tracking-tight leading-none">
              Where Moments Turn <br class="hidden sm:inline" />
              <span class="text-transparent bg-clip-text bg-gradient-to-r from-primary-400 via-indigo-300 to-violet-400">
                Into Memories
              </span>
            </h1>
            <p class="text-base sm:text-lg text-slate-300 max-w-xl font-normal leading-relaxed">
              Discover and reserve tickets for the world's leading technology summits, intimate acoustic live shows, stand-up comedy showcases, and design workshops.
            </p>
            <div class="pt-4 flex flex-col sm:flex-row items-center justify-center lg:justify-start gap-4">
              <router-link to="/login" custom v-slot="{ navigate }">
                <BaseButton size="lg" class="w-full sm:w-auto px-8 shadow-lg shadow-primary-500/25 font-bold" @click="navigate">
                  Explore Events Now
                </BaseButton>
              </router-link>
              <router-link to="/register" custom v-slot="{ navigate }">
                <BaseButton size="lg" variant="outline" class="w-full sm:w-auto px-8 border-slate-700 !text-white !bg-transparent hover:!bg-slate-800/50 font-bold" @click="navigate">
                  Create Free Account
                </BaseButton>
              </router-link>
            </div>
          </div>
          
          <!-- Visual Hero Feature Card Preview -->
          <div class="hidden lg:block w-96 bg-slate-900/40 border border-slate-800 rounded-3xl p-6 relative backdrop-blur-md shadow-2xl">
            <div class="absolute inset-0 bg-gradient-to-br from-indigo-500/5 to-violet-500/5 rounded-3xl"></div>
            <div class="space-y-4">
              <div class="w-full h-44 rounded-2xl bg-slate-800 overflow-hidden relative border border-slate-850">
                <img 
                  src="https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=600&auto=format&fit=crop&q=60" 
                  alt="Vue Advanced Workshop" 
                  class="w-full h-full object-cover opacity-85"
                />
                <span class="absolute top-3 right-3 text-[10px] font-bold px-2 py-0.5 rounded bg-teal-600 text-white shadow-sm uppercase tracking-wider">
                  Workshop
                </span>
              </div>
              <div class="space-y-2">
                <div class="flex justify-between items-center">
                  <span class="text-xs font-bold text-primary-400">JUNE 30, 2026</span>
                  <span class="text-xs text-slate-400">25 slots remaining</span>
                </div>
                <p class="font-bold text-white text-base">Mastering Advanced Composables</p>
                <div class="flex items-center justify-between text-xs text-slate-300 pt-1 border-t border-slate-800/50">
                  <span>Interactive Zoom Webinar</span>
                  <span class="font-extrabold text-primary-300">$99.00</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Platform Statistics Metrics Showcase -->
      <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid grid-cols-2 md:grid-cols-4 gap-6 bg-bg-surface border border-border-base rounded-3xl p-8 shadow-sm">
          <div class="text-center space-y-1 p-2">
            <span class="text-3xl sm:text-4xl font-black text-transparent bg-clip-text bg-gradient-to-r from-primary-500 to-indigo-500">50K+</span>
            <span class="text-xs text-text-base font-bold block uppercase tracking-wider pt-1">Tickets Booked</span>
            <span class="text-[11px] text-text-muted">Seamless automated delivery</span>
          </div>
          <div class="text-center space-y-1 p-2 border-l border-border-base/50">
            <span class="text-3xl sm:text-4xl font-black text-transparent bg-clip-text bg-gradient-to-r from-primary-500 to-indigo-500">120+</span>
            <span class="text-xs text-text-base font-bold block uppercase tracking-wider pt-1">Trusted Hosts</span>
            <span class="text-[11px] text-text-muted">Top global companies & brands</span>
          </div>
          <div class="text-center space-y-1 p-2 border-l border-border-base/50">
            <span class="text-3xl sm:text-4xl font-black text-transparent bg-clip-text bg-gradient-to-r from-primary-500 to-indigo-500">99.9%</span>
            <span class="text-xs text-text-base font-bold block uppercase tracking-wider pt-1">Success Rate</span>
            <span class="text-[11px] text-text-muted">Instant validation and security</span>
          </div>
          <div class="text-center space-y-1 p-2 border-l border-border-base/50">
            <span class="text-3xl sm:text-4xl font-black text-transparent bg-clip-text bg-gradient-to-r from-primary-500 to-indigo-500">4.9/5</span>
            <span class="text-xs text-text-base font-bold block uppercase tracking-wider pt-1">Rating Value</span>
            <span class="text-[11px] text-text-muted">From 15k+ active reviews</span>
          </div>
        </div>
      </section>

      <!-- Key Benefits / Why Choose EventSphere -->
      <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-12">
        <div class="text-center space-y-3">
          <h2 class="text-2xl md:text-3xl font-extrabold text-text-base tracking-tight">Standard Platform Quality Features</h2>
          <p class="text-sm text-text-muted max-w-md mx-auto">Discover the state-of-the-art capabilities making booking events easier and faster than ever.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <!-- Benefit 1 -->
          <div class="bg-bg-surface border border-border-base p-7 rounded-3xl space-y-4 hover:scale-[1.02] hover:shadow-md transition-all duration-300">
            <div class="w-10 h-10 rounded-xl bg-indigo-50 dark:bg-indigo-950/20 text-indigo-600 dark:text-indigo-400 flex items-center justify-center">
              <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="2.5" stroke="currentColor" class="w-5 h-5">
                <path stroke-linecap="round" stroke-linejoin="round" d="M16.5 6v.75m0 3v.75m0 3v.75m0 3V18m-9-5.25h5.25M7.5 15h3M3.375 5.25c-.621 0-1.125.504-1.125 1.125v3.026a2.999 2.999 0 0 1 0 5.198v3.026c0 .621.504 1.125 1.125 1.125h17.25c.621 0 1.125-.504 1.125-1.125v-3.026a2.999 2.999 0 0 1 0-5.198V6.375c0-.621-.504-1.125-1.125-1.125H3.375Z" />
              </svg>
            </div>
            <h3 class="font-bold text-text-base">Instant Ticket Reservation</h3>
            <p class="text-xs text-text-muted leading-relaxed">
              Book digital entry keys inside 15 seconds. High-speed, secure payments accompanied by print-ready ticket code slips.
            </p>
          </div>

          <!-- Benefit 2 -->
          <div class="bg-bg-surface border border-border-base p-7 rounded-3xl space-y-4 hover:scale-[1.02] hover:shadow-md transition-all duration-300">
            <div class="w-10 h-10 rounded-xl bg-violet-50 dark:bg-violet-950/20 text-violet-600 dark:text-violet-400 flex items-center justify-center">
              <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="2.5" stroke="currentColor" class="w-5 h-5">
                <path stroke-linecap="round" stroke-linejoin="round" d="M21 8.25c0-2.485-2.099-4.5-4.688-4.5-1.935 0-3.597 1.126-4.312 2.733-.715-1.607-2.377-2.733-4.313-2.733C5.1 3.75 3 5.765 3 8.25c0 7.22 9 12 9 12s9-4.78 9-12Z" />
              </svg>
            </div>
            <h3 class="font-bold text-text-base">Reactive Favorites Boards</h3>
            <p class="text-xs text-text-muted leading-relaxed">
              Save interest matches in a clean local dashboard, keep tabs on capacity fill rates, and organize custom scheduling lists.
            </p>
          </div>

          <!-- Benefit 3 -->
          <div class="bg-bg-surface border border-border-base p-7 rounded-3xl space-y-4 hover:scale-[1.02] hover:shadow-md transition-all duration-300">
            <div class="w-10 h-10 rounded-xl bg-emerald-50 dark:bg-emerald-950/20 text-emerald-600 dark:text-emerald-400 flex items-center justify-center">
              <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="2.5" stroke="currentColor" class="w-5 h-5">
                <path stroke-linecap="round" stroke-linejoin="round" d="M9 12.75 11.25 15 15 9.75M21 12c0 1.268-.63 2.39-1.593 3.068a3.745 3.745 0 0 1-1.043 3.296 3.745 3.745 0 0 1-3.296 1.043A3.745 3.745 0 0 1 12 21c-1.268 0-2.39-.63-3.068-1.593a3.746 3.746 0 0 1-3.296-1.043 3.745 3.745 0 0 1-1.043-3.296A3.745 3.745 0 0 1 3 12c0-1.268.63-2.39 1.593-3.068a3.746 3.746 0 0 1 1.043-3.296 3.746 3.746 0 0 1 3.296-1.043A3.746 3.746 0 0 1 12 3c1.268 0 2.39.63 3.068 1.593a3.746 3.746 0 0 1 3.296 1.043 3.746 3.746 0 0 1 1.043 3.296A3.745 3.745 0 0 1 21 12Z" />
              </svg>
            </div>
            <h3 class="font-bold text-text-base">Verified Security Standard</h3>
            <p class="text-xs text-text-muted leading-relaxed">
              Enjoy verified host credentials, full refund options on cancellation, and zero double-selling ticket risks.
            </p>
          </div>
        </div>
      </section>

      <!-- Trending Category Showcase Blocks -->
      <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-8">
        <h2 class="text-2xl font-extrabold text-text-base tracking-tight text-center lg:text-left">Trending Event Formats</h2>
        <div class="grid grid-cols-2 md:grid-cols-5 gap-4">
          <div class="bg-bg-surface border border-border-base rounded-2xl p-5 text-center flex flex-col items-center justify-center space-y-2 hover:border-primary-500/50 hover:bg-bg-muted/10 transition-all duration-200 cursor-pointer">
            <span class="p-2.5 rounded-xl bg-indigo-50 dark:bg-indigo-950/20 text-indigo-600 dark:text-indigo-400">🎤</span>
            <span class="text-xs font-extrabold text-text-base uppercase tracking-wider pt-1">Music</span>
          </div>
          <div class="bg-bg-surface border border-border-base rounded-2xl p-5 text-center flex flex-col items-center justify-center space-y-2 hover:border-primary-500/50 hover:bg-bg-muted/10 transition-all duration-200 cursor-pointer">
            <span class="p-2.5 rounded-xl bg-violet-50 dark:bg-violet-950/20 text-violet-600 dark:text-violet-400">💻</span>
            <span class="text-xs font-extrabold text-text-base uppercase tracking-wider pt-1">Technology</span>
          </div>
          <div class="bg-bg-surface border border-border-base rounded-2xl p-5 text-center flex flex-col items-center justify-center space-y-2 hover:border-primary-500/50 hover:bg-bg-muted/10 transition-all duration-200 cursor-pointer">
            <span class="p-2.5 rounded-xl bg-teal-50 dark:bg-teal-950/20 text-teal-600 dark:text-teal-400">🛠️</span>
            <span class="text-xs font-extrabold text-text-base uppercase tracking-wider pt-1">Workshops</span>
          </div>
          <div class="bg-bg-surface border border-border-base rounded-2xl p-5 text-center flex flex-col items-center justify-center space-y-2 hover:border-primary-500/50 hover:bg-bg-muted/10 transition-all duration-200 cursor-pointer">
            <span class="p-2.5 rounded-xl bg-amber-50 dark:bg-amber-950/20 text-amber-600 dark:text-amber-400">🎭</span>
            <span class="text-xs font-extrabold text-text-base uppercase tracking-wider pt-1">Comedy</span>
          </div>
          <div class="bg-bg-surface border border-border-base rounded-2xl p-5 text-center flex flex-col items-center justify-center space-y-2 hover:border-primary-500/50 hover:bg-bg-muted/10 transition-all duration-200 cursor-pointer">
            <span class="p-2.5 rounded-xl bg-rose-50 dark:bg-rose-950/20 text-rose-600 dark:text-rose-400">🎨</span>
            <span class="text-xs font-extrabold text-text-base uppercase tracking-wider pt-1">Visual Design</span>
          </div>
        </div>
      </section>

      <!-- Highlights Preview Section -->
      <section id="highlights" class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-8">
        <h2 class="text-2xl font-extrabold text-text-base tracking-tight text-center lg:text-left">Upcoming Event Highlights</h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-8">
          <div v-for="event in eventsStore.events.slice(0, 3)" :key="event.id">
            <EventCard 
              :event="event"
              :is-favorited="eventsStore.isEventFavorited(event.id)"
              @toggle-favorite="eventsStore.toggleFavorite"
            />
          </div>
        </div>
      </section>

      <!-- Attendees Testimonials -->
      <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-10">
        <div class="text-center space-y-2">
          <h2 class="text-2xl md:text-3xl font-extrabold text-text-base tracking-tight">Loved by Event Attendees</h2>
          <p class="text-xs text-text-muted">Read direct feedback from active professional developers and music lovers.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <!-- Card 1 -->
          <div class="bg-bg-surface border border-border-base p-6 rounded-2xl flex flex-col justify-between space-y-4 shadow-sm">
            <div class="flex items-center space-x-1 text-amber-500 text-sm">
              <span>★</span><span>★</span><span>★</span><span>★</span><span>★</span>
            </div>
            <p class="text-xs text-text-muted italic leading-relaxed">
              "Booking tickets for developer summits used to be a hassle. EventSphere's dashboard allowed me to book my Synergy seat in under 20 seconds, and the print slips are beautiful."
            </p>
            <div class="flex items-center space-x-3 pt-2">
              <div class="w-8 h-8 rounded-full bg-indigo-500 text-white flex items-center justify-center text-xs font-black">MW</div>
              <div>
                <span class="text-xs font-bold text-text-base block leading-none">Marcus Wood</span>
                <span class="text-[10px] text-text-muted">Software Architect</span>
              </div>
            </div>
          </div>

          <!-- Card 2 -->
          <div class="bg-bg-surface border border-border-base p-6 rounded-2xl flex flex-col justify-between space-y-4 shadow-sm">
            <div class="flex items-center space-x-1 text-amber-500 text-sm">
              <span>★</span><span>★</span><span>★</span><span>★</span><span>★</span>
            </div>
            <p class="text-xs text-text-muted italic leading-relaxed">
              "The capacity fill rates indicator is amazing! I tracked ticket scarcity for Acoustic Waves in Austin and booked immediately when I saw 85% occupancy was reached."
            </p>
            <div class="flex items-center space-x-3 pt-2">
              <div class="w-8 h-8 rounded-full bg-teal-500 text-white flex items-center justify-center text-xs font-black">EC</div>
              <div>
                <span class="text-xs font-bold text-text-base block leading-none">Elisa Chen</span>
                <span class="text-[10px] text-text-muted">Live Music Enthusiast</span>
              </div>
            </div>
          </div>

          <!-- Card 3 -->
          <div class="bg-bg-surface border border-border-base p-6 rounded-2xl flex flex-col justify-between space-y-4 shadow-sm">
            <div class="flex items-center space-x-1 text-amber-500 text-sm">
              <span>★</span><span>★</span><span>★</span><span>★</span><span>★</span>
            </div>
            <p class="text-xs text-text-muted italic leading-relaxed">
              "I love the global class-based dark mode theme support. Swapping themes transitions beautifully on mobile, and the interface reads cleanly in evening light."
            </p>
            <div class="flex items-center space-x-3 pt-2">
              <div class="w-8 h-8 rounded-full bg-violet-500 text-white flex items-center justify-center text-xs font-black">JP</div>
              <div>
                <span class="text-xs font-bold text-text-base block leading-none">James Peterson</span>
                <span class="text-[10px] text-text-muted">UX/UI Designer</span>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Bottom Marketing Signup Banner -->
      <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="bg-gradient-to-r from-indigo-950 via-indigo-900 to-slate-900 rounded-3xl p-10 md:p-14 text-center text-white space-y-6 shadow-xl relative overflow-hidden">
          <div class="absolute inset-0 bg-[radial-gradient(circle_at_bottom_left,rgba(99,102,241,0.12),transparent_40%)]"></div>
          <h3 class="text-2xl sm:text-4xl font-extrabold tracking-tight">Ready to Find Your Next Experience?</h3>
          <p class="text-xs sm:text-sm text-slate-300 max-w-md mx-auto leading-relaxed">
            Create your account today and unlock full access to ticket bookings, favorites registries, and real-time scheduling updates.
          </p>
          <div class="pt-2">
            <router-link to="/register" custom v-slot="{ navigate }">
              <BaseButton size="lg" class="px-10 shadow-lg shadow-indigo-500/25 font-bold" @click="navigate">
                Get Started Free
              </BaseButton>
            </router-link>
          </div>
        </div>
      </section>
    </div>

    <!-- 2. HOME CATALOG VIEW STATE (Authenticated Users) -->
    <div v-else class="space-y-8 text-text-base">
      <!-- Hero Directory header banner -->
      <section 
        class="relative bg-gradient-to-br from-slate-900 via-indigo-950 to-slate-900 text-white py-12 md:py-16 overflow-hidden"
        aria-label="Events Search Banner"
      >
        <div class="absolute inset-0 bg-[radial-gradient(circle_at_top_right,rgba(139,92,246,0.12),transparent_40%)]"></div>
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 text-center md:text-left space-y-3">
          <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold bg-primary-500/10 text-primary-300 border border-primary-500/20 uppercase tracking-widest">
            Welcome Back
          </span>
          <h1 class="text-3xl md:text-4xl font-extrabold tracking-tight bg-gradient-to-r from-white to-slate-100 bg-clip-text text-transparent">
            Find Your Next Experience
          </h1>
          <p class="text-xs md:text-sm text-slate-300 max-w-md leading-relaxed">
            Search our verified database of events, filter by category or locations, and register instantly.
          </p>
        </div>
      </section>

      <!-- Filters & Directory Section -->
      <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 space-y-8" aria-label="Events Directory">
        <!-- Reusable EventFilters Component -->
        <EventFilters
          v-model:search="searchQuery"
          v-model:category="selectedCategory"
          v-model:locationType="selectedLocationType"
          @reset="resetAllFilters"
        />

        <!-- Dynamic Header Info -->
        <div class="flex items-center justify-between border-b border-border-base pb-4">
          <h2 class="text-lg font-extrabold text-text-base tracking-tight">
            {{ filteredEvents.length }} {{ filteredEvents.length === 1 ? 'Event' : 'Events' }} Available
          </h2>
        </div>

        <!-- Events Grid / Empty States with Virtual Scroll -->
        <VirtualGrid 
          v-if="filteredEvents.length > 0" 
          :items="filteredEvents"
          key-field="id"
        >
          <template #default="{ item: event }">
            <EventCard 
              :event="event" 
              :is-favorited="eventsStore.isEventFavorited(event.id)"
              @toggle-favorite="eventsStore.toggleFavorite"
            />
          </template>
        </VirtualGrid>

        <!-- Empty State -->
        <div 
          v-else 
          class="text-center py-16 bg-bg-surface border border-border-base rounded-2xl p-8 max-w-md mx-auto shadow-sm"
          role="region"
          aria-live="polite"
        >
          <div class="mx-auto w-16 h-16 rounded-full bg-bg-muted flex items-center justify-center mb-4 border border-border-base text-text-muted">
            <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="w-8 h-8">
              <path stroke-linecap="round" stroke-linejoin="round" d="m21 21-5.197-5.197m0 0A7.5 7.5 0 1 0 5.196 5.196a7.5 7.5 0 0 0 10.637 10.637Z" />
            </svg>
          </div>
          <h3 class="text-base font-bold text-text-base mb-1">No events match your criteria</h3>
          <p class="text-sm text-text-muted mb-6 leading-relaxed">
            Try expanding your search parameters, changing categories, or clearing filters.
          </p>
          <button
            type="button"
            class="inline-flex items-center px-4 py-2 border border-border-muted hover:border-primary-200 text-sm font-medium rounded-lg text-text-base hover:text-primary-600 hover:bg-primary-50/30 transition-colors"
            @click="resetAllFilters"
          >
            Clear Filters
          </button>
        </div>
      </section>
    </div>
  </DefaultLayout>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch, nextTick } from 'vue'
import { gsap } from 'gsap'
import DefaultLayout from '@/layouts/DefaultLayout.vue'
import EventFilters from '../components/EventFilters.vue'
import EventCard from '../components/EventCard.vue'
import VirtualGrid from '@/components/common/VirtualGrid.vue'
import BaseButton from '@/components/common/BaseButton.vue'
import { useEventsStore } from '@/stores/events'
import { useAuthStore } from '@/stores/auth'

const eventsStore = useEventsStore()
const authStore = useAuthStore()

// Reactive Filter Values
const searchQuery = ref('')
const debouncedSearchQuery = ref('')
const selectedCategory = ref('')
const selectedLocationType = ref('')

let debounceTimeout: any = null
watch(searchQuery, (newVal) => {
  if (debounceTimeout) clearTimeout(debounceTimeout)
  debounceTimeout = setTimeout(() => {
    debouncedSearchQuery.value = newVal
  }, 300)
})

// Computed Filtered Events
const filteredEvents = computed(() => {
  return eventsStore.events.filter(event => {
    // 1. Filter by keyword
    const query = debouncedSearchQuery.value.trim()
    const matchesKeyword = query === '' || 
      event.title.toLowerCase().includes(query.toLowerCase()) ||
      event.description.toLowerCase().includes(query.toLowerCase()) ||
      event.location.toLowerCase().includes(query.toLowerCase())

    // 2. Filter by category
    const matchesCategory = selectedCategory.value === '' || 
      event.category === selectedCategory.value

    // 3. Filter by location format (physical vs virtual)
    const matchesFormat = selectedLocationType.value === '' || 
      event.locationType === selectedLocationType.value

    return matchesKeyword && matchesCategory && matchesFormat
  })
})

const resetAllFilters = () => {
  searchQuery.value = ''
  debouncedSearchQuery.value = ''
  selectedCategory.value = ''
  selectedLocationType.value = ''
  if (debounceTimeout) clearTimeout(debounceTimeout)
}

const animateCards = () => {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
  gsap.killTweensOf('.event-card-item')
  gsap.fromTo('.event-card-item', 
    { opacity: 0, y: 25 },
    { 
      opacity: 1, 
      y: 0, 
      duration: 0.4, 
      stagger: 0.04, 
      ease: 'power2.out',
      clearProps: 'transform'
    }
  )
}

onMounted(async () => {
  await eventsStore.fetchEvents()
  animateCards()
})

watch(filteredEvents, () => {
  nextTick(() => {
    animateCards()
  })
})
</script>
