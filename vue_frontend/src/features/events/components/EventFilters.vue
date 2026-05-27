<template>
  <div class="bg-bg-surface border border-border-base rounded-2xl p-5 shadow-sm">
    <div class="flex items-center space-x-2 text-text-base font-bold text-base mb-4">
      <SlidersHorizontalIcon class="w-4 h-4 text-primary-500" aria-hidden="true" />
      <h2>Filter Events</h2>
    </div>

    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      <!-- Search Input -->
      <div class="flex flex-col space-y-1.5">
        <label for="search-filter" class="text-xs font-semibold text-text-muted tracking-wide">
          Search Keywords
        </label>
        <div class="relative">
          <input
            id="search-filter"
            type="text"
            :value="search"
            placeholder="Search by title, location..."
            class="w-full pl-9 pr-4 py-2 text-sm border border-border-muted rounded-lg outline-none focus:border-primary-500 focus:ring-2 focus:ring-primary-500/20 transition-all bg-bg-surface text-text-base"
            @input="onSearchInput"
          />
          <SearchIcon class="absolute left-3 top-2.5 w-4 h-4 text-text-muted" aria-hidden="true" />
        </div>
      </div>

      <!-- Category Filter -->
      <div class="flex flex-col space-y-1.5">
        <label for="category-filter" class="text-xs font-semibold text-text-muted tracking-wide">
          Category
        </label>
        <select
          id="category-filter"
          :value="category"
          class="w-full px-3 py-2 text-sm border border-border-muted rounded-lg outline-none focus:border-primary-500 focus:ring-2 focus:ring-primary-500/20 transition-all bg-bg-surface text-text-base cursor-pointer"
          @change="onCategoryChange"
        >
          <option value="" class="bg-bg-surface text-text-base">All Categories</option>
          <option value="music" class="bg-bg-surface text-text-base">Music & Concerts</option>
          <option value="technology" class="bg-bg-surface text-text-base">Technology & Devs</option>
          <option value="workshop" class="bg-bg-surface text-text-base">Workshops & Classes</option>
          <option value="comedy" class="bg-bg-surface text-text-base">Comedy & Shows</option>
          <option value="design" class="bg-bg-surface text-text-base">Art & Design</option>
        </select>
      </div>

      <!-- Format Filter (Location type) -->
      <div class="flex flex-col space-y-1.5">
        <label for="location-type-filter" class="text-xs font-semibold text-text-muted tracking-wide">
          Event Format
        </label>
        <select
          id="location-type-filter"
          :value="locationType"
          class="w-full px-3 py-2 text-sm border border-border-muted rounded-lg outline-none focus:border-primary-500 focus:ring-2 focus:ring-primary-500/20 transition-all bg-bg-surface text-text-base cursor-pointer"
          @change="onLocationTypeChange"
        >
          <option value="" class="bg-bg-surface text-text-base">All Formats</option>
          <option value="physical" class="bg-bg-surface text-text-base">Physical (In-Person)</option>
          <option value="virtual" class="bg-bg-surface text-text-base">Virtual (Online)</option>
        </select>
      </div>

      <!-- Reset Action -->
      <div class="flex items-end">
        <button
          type="button"
          class="w-full px-4 py-2 text-sm font-medium text-text-muted hover:text-primary-600 border border-border-muted hover:border-primary-200 hover:bg-primary-50/30 rounded-lg outline-none focus:ring-2 focus:ring-primary-500/20 transition-all active:scale-[0.98]"
          @click="resetFilters"
        >
          Clear Filters
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { 
  Search as SearchIcon, 
  SlidersHorizontal as SlidersHorizontalIcon 
} from '@lucide/vue'

defineProps<{
  search: string
  category: string
  locationType: string
}>()

const emit = defineEmits<{
  (e: 'update:search', val: string): void
  (e: 'update:category', val: string): void
  (e: 'update:locationType', val: string): void
  (e: 'reset'): void
}>()

const onSearchInput = (event: Event) => {
  emit('update:search', (event.target as HTMLInputElement).value)
}

const onCategoryChange = (event: Event) => {
  emit('update:category', (event.target as HTMLSelectElement).value)
}

const onLocationTypeChange = (event: Event) => {
  emit('update:locationType', (event.target as HTMLSelectElement).value)
}

const resetFilters = () => {
  emit('reset')
}
</script>
