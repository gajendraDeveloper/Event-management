<template>
  <DefaultLayout>
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 md:py-16 space-y-8 text-text-base">
      
      <!-- Heading Info -->
      <div class="flex flex-col md:flex-row md:items-center md:justify-between border-b border-border-base pb-6 gap-4">
        <div>
          <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold bg-red-50 text-red-700 border border-red-100 dark:bg-red-950/20 dark:text-red-400 dark:border-red-900/50 uppercase tracking-wider mb-2">
            System Control Panel
          </span>
          <h1 class="text-3xl font-extrabold text-text-base tracking-tight flex flex-col sm:flex-row sm:items-center sm:gap-3">
            <span>Admin Console</span>
            <span class="inline-flex items-center space-x-1.5 px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-50 text-emerald-700 border border-emerald-100 dark:bg-emerald-950/20 dark:text-emerald-400 dark:border-emerald-900/50 uppercase tracking-widest mt-2 sm:mt-0 w-max">
              <span class="relative flex h-1.5 w-1.5">
                <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
                <span class="relative inline-flex rounded-full h-1.5 w-1.5 bg-emerald-500"></span>
              </span>
              <span>Live Sync</span>
            </span>
          </h1>
          <p class="text-sm text-text-muted mt-1">
            Logged in as <span class="font-semibold text-text-base">{{ authStore.currentUser?.name }}</span>
          </p>
        </div>
        
        <div class="flex items-center space-x-3">
          <router-link to="/">
            <BaseButton variant="outline" size="sm">View Site</BaseButton>
          </router-link>
          <BaseButton variant="ghost" size="sm" class="text-red-500 hover:bg-red-50 dark:hover:bg-red-950/10" @click="handleLogout">
            Sign Out
          </BaseButton>
        </div>
      </div>

      <!-- Analytic Metrics Grid (StatsCard Common Component) -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        <!-- Card: Events -->
        <StatsCard
          title="Total Events"
          :value="totalEvents"
          subtitle="Catalog size"
          icon-bg-class="bg-violet-50 text-violet-600 dark:bg-violet-950/20 dark:text-violet-400"
        >
          <template #icon>
            <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="2" stroke="currentColor" class="w-6 h-6">
              <path stroke-linecap="round" stroke-linejoin="round" d="M6.75 3v2.25M17.25 3v2.25M3 18.75V7.5a2.25 2.25 0 0 1 2.25-2.25h13.5A2.25 2.25 0 0 1 21 7.5v11.25m-18 0A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75m-18 0v-7.5A2.25 2.25 0 0 1 5.25 9h13.5A2.25 2.25 0 0 1 21 11.25v7.5m-9-6h.008v.008H12v-.008ZM12 15h.008v.008H12V15Zm0 2.25h.008v.008H12v-.008ZM9.75 15h.008v.008H9.75V15Zm0 2.25h.008v.008H9.75v-.008ZM7.5 15h.008v.008H7.5V15Zm0 2.25h.008v.008H7.5v-.008Zm6.75-4.5h.008v.008h-.008v-.008Zm0 2.25h.008v.008h-.008V15Zm0 2.25h.008v.008h-.008v-.008Zm2.25-4.5h.008v.008H16.5v-.008Zm0 2.25h.008v.008H16.5V15Z" />
            </svg>
          </template>
        </StatsCard>

        <!-- Card: Tickets Booked -->
        <StatsCard
          title="Tickets Issued"
          :value="ticketsIssued"
          subtitle="User checkouts"
          icon-bg-class="bg-emerald-50 text-emerald-600 dark:bg-emerald-950/20 dark:text-emerald-400"
        >
          <template #icon>
            <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="2" stroke="currentColor" class="w-6 h-6">
              <path stroke-linecap="round" stroke-linejoin="round" d="M16.5 6v.75m0 3v.75m0 3v.75m0 3V18m-9-5.25h5.25M7.5 15h3M3.375 5.25c-.621 0-1.125.504-1.125 1.125v3.026a2.999 2.999 0 0 1 0 5.198v3.026c0 .621.504 1.125 1.125 1.125h17.25c.621 0 1.125-.504 1.125-1.125v-3.026a2.999 2.999 0 0 1 0-5.198V6.375c0-.621-.504-1.125-1.125-1.125H3.375Z" />
            </svg>
          </template>
        </StatsCard>

        <!-- Card: Platform Revenue -->
        <StatsCard
          title="Total Revenue"
          :value="`$${revenue.toFixed(2)}`"
          subtitle="Gross ticket sales"
          icon-bg-class="bg-sky-50 text-sky-600 dark:bg-sky-950/20 dark:text-sky-400"
        >
          <template #icon>
            <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="2" stroke="currentColor" class="w-6 h-6">
              <path stroke-linecap="round" stroke-linejoin="round" d="M12 6v12m-3-2.818.879.659c1.171.879 3.07.879 4.242 0 1.172-.879 1.172-2.303 0-3.182C13.536 12.219 12.768 12 12 12c-.725 0-1.45-.22-2.003-.659-1.106-.879-1.106-2.303 0-3.182s2.9-.879 4.006 0l.415.33M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z" />
            </svg>
          </template>
        </StatsCard>

        <!-- Card: Average Occupancy -->
        <StatsCard
          title="Avg Occupancy"
          :value="`${avgOccupancy.toFixed(1)}%`"
          subtitle="Capacity utilization"
          icon-bg-class="bg-amber-50 text-amber-600 dark:bg-amber-950/20 dark:text-amber-400"
        >
          <template #icon>
            <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="2" stroke="currentColor" class="w-6 h-6">
              <path stroke-linecap="round" stroke-linejoin="round" d="M10.5 6a7.5 7.5 0 1 0 7.5 7.5h-7.5V6Z" />
              <path stroke-linecap="round" stroke-linejoin="round" d="M13.5 10.5H21A7.5 7.5 0 0 0 13.5 3v7.5Z" />
            </svg>
          </template>
        </StatsCard>
      </div>

      <!-- Charts Visualization Area -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <!-- SVG Capacity Fill Rate Chart (Left 2 cols) -->
        <div class="lg:col-span-2 bg-bg-surface border border-border-base rounded-3xl p-6 shadow-sm space-y-4 flex flex-col justify-between">
          <div class="flex items-center justify-between">
            <h2 class="text-base font-bold text-text-base">Event Capacity Fill Rates</h2>
            <span class="text-[11px] font-semibold text-text-muted uppercase tracking-wider">Tickets Sold vs Cap</span>
          </div>
          
          <div class="h-56 w-full pt-4">
            <svg class="w-full h-full" viewBox="0 0 500 180" preserveAspectRatio="none">
              <!-- Grid lines -->
              <line x1="45" y1="20" x2="480" y2="20" stroke="var(--color-border-muted)" stroke-dasharray="4" />
              <line x1="45" y1="65" x2="480" y2="65" stroke="var(--color-border-muted)" stroke-dasharray="4" />
              <line x1="45" y1="110" x2="480" y2="110" stroke="var(--color-border-muted)" stroke-dasharray="4" />
              <line x1="45" y1="150" x2="480" y2="150" stroke="var(--color-border-base)" stroke-width="1.5" />
              
              <!-- Y Axis labels -->
              <text x="35" y="24" text-anchor="end" class="fill-text-muted text-[8px] font-semibold">100%</text>
              <text x="35" y="69" text-anchor="end" class="fill-text-muted text-[8px] font-semibold">60%</text>
              <text x="35" y="114" text-anchor="end" class="fill-text-muted text-[8px] font-semibold">30%</text>
              <text x="35" y="154" text-anchor="end" class="fill-text-muted text-[8px] font-semibold">0%</text>
              
              <!-- Dynamic Bars -->
              <g v-for="(event, idx) in eventsStore.events.slice(0, 5)" :key="event.id">
                <rect 
                  :x="65 + idx * 85" 
                  :y="150 - (((event.capacity - event.availableTickets) / event.capacity) * 130)" 
                  width="36" 
                  :height="(((event.capacity - event.availableTickets) / event.capacity) * 130) || 2"
                  rx="6"
                  class="fill-primary-500 hover:fill-primary-600 transition-colors duration-200 cursor-pointer"
                >
                  <title>{{ event.title }}: {{ Math.round(((event.capacity - event.availableTickets) / event.capacity) * 100) }}% Filled</title>
                </rect>
                
                <!-- X labels -->
                <text 
                  :x="83 + idx * 85" 
                  y="168" 
                  text-anchor="middle" 
                  class="fill-text-muted text-[9px] font-bold"
                >
                  {{ event.id }}
                </text>
              </g>
            </svg>
          </div>
          
          <div class="grid grid-cols-2 sm:grid-cols-5 gap-2 pt-2 border-t border-border-base text-[10px] text-text-muted font-semibold">
            <div v-for="event in eventsStore.events.slice(0, 5)" :key="event.id" class="truncate flex items-center space-x-1.5">
              <span class="w-2.5 h-2.5 rounded bg-primary-500 inline-block flex-shrink-0"></span>
              <span class="truncate" :title="event.title">{{ event.id }}: {{ event.title }}</span>
            </div>
          </div>
        </div>
        
        <!-- Category Sales Share Chart (Right 1 col) -->
        <div class="bg-bg-surface border border-border-base rounded-3xl p-6 shadow-sm flex flex-col justify-between space-y-4">
          <h2 class="text-base font-bold text-text-base">Revenue Distribution</h2>
          
          <div class="h-40 flex items-center justify-center relative">
            <svg class="w-32 h-32 transform -rotate-90" viewBox="0 0 36 36">
              <circle cx="18" cy="18" r="15.915" fill="none" stroke="var(--color-bg-base)" stroke-width="3" />
              <circle 
                cx="18" 
                cy="18" 
                r="15.915" 
                fill="none" 
                stroke="var(--color-primary-500)" 
                stroke-width="3.2" 
                stroke-dasharray="60 40" 
                stroke-dashoffset="0" 
              />
              <circle 
                cx="18" 
                cy="18" 
                r="15.915" 
                fill="none" 
                stroke="rgb(59,130,246)" 
                stroke-width="3.2" 
                stroke-dasharray="25 75" 
                stroke-dashoffset="-60" 
              />
              <circle 
                cx="18" 
                cy="18" 
                r="15.915" 
                fill="none" 
                stroke="rgb(245,158,11)" 
                stroke-width="3.2" 
                stroke-dasharray="15 85" 
                stroke-dashoffset="-85" 
              />
            </svg>
            <div class="absolute flex flex-col items-center justify-center text-center">
              <span class="text-[9px] text-text-muted uppercase font-bold tracking-wider">Top Category</span>
              <span class="text-xs font-extrabold text-text-base mt-0.5">Technology</span>
            </div>
          </div>

          <div class="space-y-2 text-xs font-semibold text-text-muted border-t border-border-base pt-3">
            <div class="flex items-center justify-between">
              <div class="flex items-center space-x-1.5">
                <span class="w-2 h-2 rounded bg-primary-500 inline-block"></span>
                <span>Technology</span>
              </div>
              <span class="text-text-base">60%</span>
            </div>
            <div class="flex items-center justify-between">
              <div class="flex items-center space-x-1.5">
                <span class="w-2 h-2 rounded bg-[rgb(59,130,246)] inline-block"></span>
                <span>Music</span>
              </div>
              <span class="text-text-base">25%</span>
            </div>
            <div class="flex items-center justify-between">
              <div class="flex items-center space-x-1.5">
                <span class="w-2 h-2 rounded bg-[rgb(245,158,11)] inline-block"></span>
                <span>Workshops & Other</span>
              </div>
              <span class="text-text-base">15%</span>
            </div>
          </div>
        </div>
      </div>
      
      <!-- Controls Panel (Search & Add Event Button) -->
      <div class="flex flex-col sm:flex-row items-center justify-between gap-4 bg-bg-surface border border-border-base p-5 rounded-2xl shadow-sm">
        <div class="relative w-full sm:max-w-md">
          <span class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-text-muted">
            <SearchIcon class="w-4.5 h-4.5" />
          </span>
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search events by title, organizer, location, category..."
            class="w-full pl-10 pr-4 py-2.5 rounded-xl border border-border-base bg-bg-base text-text-base placeholder-text-muted outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all text-sm"
          />
        </div>
        <BaseButton size="md" class="w-full sm:w-auto flex items-center justify-center space-x-1.5" @click="openAddModal">
          <PlusIcon class="w-4 h-4" />
          <span>Add New Event</span>
        </BaseButton>
      </div>

      <!-- Events Sales & Management Table -->
      <div class="bg-bg-surface border border-border-base rounded-3xl overflow-hidden shadow-sm">
        <div class="p-6 border-b border-border-base flex items-center justify-between">
          <h2 class="text-lg font-bold text-text-base">Event Sales & Capacity Ratios</h2>
          <span class="text-xs text-text-muted font-medium">{{ filteredEvents.length }} event(s) found</span>
        </div>
        
        <div class="overflow-x-auto">
          <table class="w-full text-left text-sm text-text-base">
            <thead class="bg-bg-muted/50 text-text-muted uppercase text-[10px] tracking-wider font-bold border-b border-border-base">
              <tr>
                <th class="px-6 py-4">Event Name</th>
                <th class="px-6 py-4">Tickets Sold</th>
                <th class="px-6 py-4">Capacity</th>
                <th class="px-6 py-4">Fill Rate</th>
                <th class="px-6 py-4">Status</th>
                <th class="px-6 py-4 text-right">Actions</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-border-base">
              <tr v-for="event in filteredEvents" :key="event.id" class="hover:bg-bg-muted/10 transition-colors">
                <td class="px-6 py-4 font-bold text-text-base truncate max-w-xs">{{ event.title }}</td>
                <td class="px-6 py-4">{{ event.capacity - event.availableTickets }}</td>
                <td class="px-6 py-4">{{ event.capacity }}</td>
                <td class="px-6 py-4">
                  <div class="flex items-center space-x-2">
                    <div class="w-16 bg-bg-muted h-2 rounded-full overflow-hidden">
                      <div 
                        class="bg-primary-500 h-full rounded-full" 
                        :style="{ width: `${Math.round(((event.capacity - event.availableTickets) / event.capacity) * 100)}%` }"
                      ></div>
                    </div>
                    <span class="text-xs font-semibold">{{ Math.round(((event.capacity - event.availableTickets) / event.capacity) * 100) }}%</span>
                  </div>
                </td>
                <td class="px-6 py-4">
                  <span 
                    v-if="event.availableTickets === 0" 
                    class="inline-flex px-2 py-0.5 rounded text-[10px] font-bold bg-red-50 text-red-600 border border-red-100 dark:bg-red-950/20 dark:text-red-400 dark:border-red-900/50"
                  >
                    Sold Out
                  </span>
                  <span 
                    v-else 
                    class="inline-flex px-2 py-0.5 rounded text-[10px] font-bold bg-emerald-50 text-emerald-600 border border-emerald-100 dark:bg-emerald-950/20 dark:text-emerald-400 dark:border-emerald-900/50"
                  >
                    Open
                  </span>
                </td>
                <td class="px-6 py-4 text-right space-x-2">
                  <button 
                    type="button" 
                    class="inline-flex items-center justify-center p-1.5 rounded-lg border border-border-base hover:bg-bg-muted/50 text-text-muted hover:text-primary-600 transition-all focus:ring-2 focus:ring-primary-500 focus:outline-none"
                    title="Edit Event"
                    @click="openEditModal(event)"
                  >
                    <EditIcon class="w-4 h-4" />
                  </button>
                  <button 
                    type="button" 
                    class="inline-flex items-center justify-center p-1.5 rounded-lg border border-border-base hover:bg-bg-muted/50 text-text-muted hover:text-red-600 transition-all focus:ring-2 focus:ring-red-500 focus:outline-none"
                    title="Delete Event"
                    @click="handleDelete(event)"
                  >
                    <TrashIcon class="w-4 h-4" />
                  </button>
                </td>
              </tr>
              <tr v-if="filteredEvents.length === 0">
                <td colspan="6" class="px-6 py-12 text-center text-text-muted">
                  No events match the search query. Try clearing filters or creating a new event.
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

    </div>

    <!-- Create / Edit Event Modal -->
    <BaseModal
      :is-open="isModalOpen"
      :title="isEditMode ? 'Edit Event Details' : 'Add New Event'"
      @close="closeModal"
    >
      <form @submit.prevent="handleSubmit" class="space-y-4 pt-2">
        <BaseInput
          id="event-title"
          v-model="form.title"
          label="Event Title"
          placeholder="e.g. Synergy Tech Conference 2026"
          required
          :error="errors.title"
        />

        <div class="space-y-1">
          <label for="event-description" class="block text-xs font-bold uppercase tracking-wider text-text-muted mb-1.5">Description</label>
          <textarea
            id="event-description"
            v-model="form.description"
            rows="3"
            class="w-full px-4 py-2.5 rounded-xl border border-border-base bg-bg-base text-text-base outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all placeholder-text-muted text-sm"
            placeholder="Describe the schedule, outline speakers, workshops, or amenities..."
            required
          ></textarea>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div class="space-y-1">
            <label for="event-category" class="block text-xs font-bold uppercase tracking-wider text-text-muted mb-1.5">Category</label>
            <select
              id="event-category"
              v-model="form.category"
              class="w-full px-4 py-2.5 rounded-xl border border-border-base bg-bg-base text-text-base outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all text-sm"
            >
              <option value="music">Music</option>
              <option value="technology">Technology</option>
              <option value="workshop">Workshop</option>
              <option value="comedy">Comedy</option>
              <option value="design">Design</option>
            </select>
          </div>

          <BaseInput
            id="event-organizer"
            v-model="form.organizer"
            label="Organizer"
            placeholder="e.g. TechSynergy Group"
            required
            :error="errors.organizer"
          />
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <BaseInput
            id="event-date"
            v-model="form.date"
            type="date"
            label="Date"
            required
          />

          <BaseInput
            id="event-time"
            v-model="form.time"
            type="time"
            label="Start Time"
            required
          />
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div class="space-y-1">
            <label for="event-location-type" class="block text-xs font-bold uppercase tracking-wider text-text-muted mb-1.5">Location Type</label>
            <select
              id="event-location-type"
              v-model="form.locationType"
              class="w-full px-4 py-2.5 rounded-xl border border-border-base bg-bg-base text-text-base outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all text-sm"
            >
              <option value="physical">Physical / In-Person</option>
              <option value="virtual">Virtual / Online</option>
            </select>
          </div>

          <BaseInput
            id="event-location"
            v-model="form.location"
            label="Location / Access Link"
            placeholder="e.g. Metropolitan Pavilion, NY or Zoom Link"
            required
            :error="errors.location"
          />
        </div>

        <div class="grid grid-cols-3 gap-3">
          <BaseInput
            id="event-price"
            v-model.number="form.price"
            type="number"
            min="0"
            step="0.01"
            label="Price ($)"
            required
          />

          <BaseInput
            id="event-capacity"
            v-model.number="form.capacity"
            type="number"
            min="1"
            label="Capacity"
            required
          />

          <BaseInput
            id="event-available"
            v-model.number="form.availableTickets"
            type="number"
            min="0"
            :max="form.capacity"
            label="Available"
            required
          />
        </div>

        <BaseInput
          id="event-image-url"
          v-model="form.imageUrl"
          label="Banner Image URL"
          placeholder="https://images.unsplash.com/..."
        />

        <!-- Action Row -->
        <div class="flex items-center space-x-3 pt-4 border-t border-border-base">
          <BaseButton 
            type="button" 
            variant="outline" 
            class="w-1/3" 
            @click="closeModal"
          >
            Cancel
          </BaseButton>
          <BaseButton 
            type="submit" 
            class="w-2/3"
            :is-loading="isSubmitting"
          >
            {{ isEditMode ? 'Save Changes' : 'Create Event' }}
          </BaseButton>
        </div>
      </form>
    </BaseModal>
  </DefaultLayout>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { 
  Search as SearchIcon, 
  Plus as PlusIcon, 
  Edit3 as EditIcon, 
  Trash2 as TrashIcon
} from '@lucide/vue'
import type { Event } from '@/types'
import DefaultLayout from '@/layouts/DefaultLayout.vue'
import BaseButton from '@/components/common/BaseButton.vue'
import BaseInput from '@/components/common/BaseInput.vue'
import BaseModal from '@/components/common/BaseModal.vue'
import StatsCard from '@/components/common/StatsCard.vue'
import { useAuthStore } from '@/stores/auth'
import { useEventsStore } from '@/stores/events'

const router = useRouter()
const authStore = useAuthStore()
const eventsStore = useEventsStore()

let pollingInterval: any = null

// Hydrate event list from API on load and set up live polling
onMounted(async () => {
  await eventsStore.fetchEvents()
  pollingInterval = setInterval(async () => {
    await eventsStore.fetchEvents()
  }, 5000)
})

onUnmounted(() => {
  if (pollingInterval) {
    clearInterval(pollingInterval)
  }
})

const handleLogout = () => {
  authStore.logout()
  router.push('/')
}

// Compute dynamic metrics
const totalEvents = computed(() => eventsStore.events.length)

const ticketsIssued = computed(() => {
  return eventsStore.events.reduce((sum, e) => sum + (e.capacity - e.availableTickets), 0)
})

const revenue = computed(() => {
  return eventsStore.events.reduce((sum, e) => {
    const sold = e.capacity - e.availableTickets
    return sum + (sold * e.price)
  }, 0)
})

const avgOccupancy = computed(() => {
  if (eventsStore.events.length === 0) return 0
  const totalOccupancy = eventsStore.events.reduce((sum, e) => {
    return sum + (((e.capacity - e.availableTickets) / e.capacity) * 100)
  }, 0)
  return totalOccupancy / eventsStore.events.length
})

// Search query filtering
const searchQuery = ref('')
const filteredEvents = computed(() => {
  if (!searchQuery.value.trim()) return eventsStore.events
  const q = searchQuery.value.toLowerCase().trim()
  return eventsStore.events.filter(e => 
    e.title.toLowerCase().includes(q) || 
    e.location.toLowerCase().includes(q) ||
    e.organizer.toLowerCase().includes(q) ||
    e.category.toLowerCase().includes(q) ||
    e.description.toLowerCase().includes(q)
  )
})

// Modal states
const isModalOpen = ref(false)
const isEditMode = ref(false)
const isSubmitting = ref(false)
const editEventId = ref<string | null>(null)

// Form states
const form = reactive<{
  title: string
  description: string
  category: 'music' | 'technology' | 'workshop' | 'comedy' | 'design'
  date: string
  time: string
  locationType: 'physical' | 'virtual'
  location: string
  price: number
  imageUrl: string
  organizer: string
  capacity: number
  availableTickets: number
}>({
  title: '',
  description: '',
  category: 'technology',
  date: '',
  time: '',
  locationType: 'physical',
  location: '',
  price: 0,
  imageUrl: '',
  organizer: '',
  capacity: 100,
  availableTickets: 100
})

// Validation states
const errors = reactive({
  title: '',
  organizer: '',
  location: ''
})

const openAddModal = () => {
  isEditMode.value = false
  editEventId.value = null
  
  // Reset form to defaults
  form.title = ''
  form.description = ''
  form.category = 'technology'
  form.date = ''
  form.time = ''
  form.locationType = 'physical'
  form.location = ''
  form.price = 0
  form.imageUrl = ''
  form.organizer = ''
  form.capacity = 100
  form.availableTickets = 100

  // Clear errors
  errors.title = ''
  errors.organizer = ''
  errors.location = ''

  isModalOpen.value = true
}

const openEditModal = (event: Event) => {
  isEditMode.value = true
  editEventId.value = event.id

  // Populate form with current values
  form.title = event.title
  form.description = event.description
  form.category = event.category
  form.date = event.date
  form.time = event.time
  form.locationType = event.locationType
  form.location = event.location
  form.price = event.price
  form.imageUrl = event.imageUrl
  form.organizer = event.organizer
  form.capacity = event.capacity
  form.availableTickets = event.availableTickets

  // Clear errors
  errors.title = ''
  errors.organizer = ''
  errors.location = ''

  isModalOpen.value = true
}

const closeModal = () => {
  isModalOpen.value = false
}

// Form Submission logic
const handleSubmit = async () => {
  // Simple validation checks
  let hasError = false
  if (!form.title.trim()) {
    errors.title = 'Event title is required'
    hasError = true
  }
  if (!form.organizer.trim()) {
    errors.organizer = 'Organizer name is required'
    hasError = true
  }
  if (!form.location.trim()) {
    errors.location = 'Location or access URL is required'
    hasError = true
  }

  if (hasError) return

  isSubmitting.value = true
  
  // Set fallback image if empty
  if (!form.imageUrl.trim()) {
    form.imageUrl = 'https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=800&auto=format&fit=crop&q=60'
  }

  try {
    let success = false
    if (isEditMode.value && editEventId.value) {
      success = await eventsStore.updateEvent(editEventId.value, { ...form })
    } else {
      success = await eventsStore.createEvent({ ...form })
    }
    
    if (success) {
      closeModal()
    }
  } catch (err) {
    console.error('CRUD Submit error:', err)
  } finally {
    isSubmitting.value = false
  }
}

// Deletion handler
const handleDelete = async (event: Event) => {
  const confirmMessage = `Are you sure you want to delete the event "${event.title}"?\nThis action cannot be undone.`
  if (window.confirm(confirmMessage)) {
    await eventsStore.deleteEvent(event.id)
  }
}
</script>
