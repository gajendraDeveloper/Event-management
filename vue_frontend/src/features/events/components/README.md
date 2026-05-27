# EventCard Component Documentation

The `EventCard` is a highly optimized, fully accessible, and responsive presentation component designed to showcase individual event summaries on the EventSphere booking platform.

---

## Purpose
The `EventCard` acts as a card layout in event grids. It abstracts details including imagery, ticketing status, category labels, date/time info, pricing structures, and favorite toggles. It supports skeleton pulse loading to prevent layout shifts during page loading states.

---

## API Reference

### Props

| Prop | Type | Required | Default | Description |
| :--- | :--- | :---: | :---: | :--- |
| `event` | `Event` | No | `undefined` | The Event object containing title, date, pricing, and category. Optional only if `loading` is set to `true`. |
| `loading` | `boolean` | No | `false` | When `true`, displays a animated skeleton pulse placeholder of matching size. |
| `isFavorited` | `boolean` | No | `false` | Dictates the active visual state (filled heart) of the favorite button icon. |

### Emits

| Event | Payload | Description |
| :--- | :--- | :--- |
| `toggle-favorite` | `(eventId: string)` | Dispatched when the user clicks the favorite heart button. Contains the event's unique ID. |

---

## Example Usage

### Standard Dynamic Card
```vue
<script setup lang="ts">
import { ref } from 'vue'
import EventCard from '@/features/events/components/EventCard.vue'
import type { Event } from '@/types'

const mockEvent: Event = {
  id: 'evt-99',
  title: 'Synth & Beats Festival',
  description: 'An open-air electronic live music show.',
  category: 'music',
  date: '2026-09-12',
  time: '18:00',
  locationType: 'physical',
  location: 'Red Rocks, Denver, CO',
  price: 75.00,
  imageUrl: 'https://images.unsplash.com/photo-1470225620780-dba8ba36b745',
  organizer: 'LoudNoise Ent.',
  capacity: 500,
  availableTickets: 120
}

const isFavorite = ref(false)

const handleFavoriteToggle = (id: string) => {
  isFavorite.value = !isFavorite.value
  console.log(`Event ${id} favorited status: ${isFavorite.value}`)
}
</script>

<template>
  <div class="max-w-sm">
    <EventCard
      :event="mockEvent"
      :is-favorited="isFavorite"
      @toggle-favorite="handleFavoriteToggle"
    />
  </div>
</template>
```

### Loading Skeleton Grid Mock
```vue
<template>
  <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
    <EventCard v-for="i in 3" :key="i" loading />
  </div>
</template>
```

---

## Accessibility (a11y) Features

To meet WAI-ARIA standards and screen-reader requirements, the following accessibility structures are implemented:

- **Semantic HTML5 Elements**: Encapsulated inside an `<article>` landmark wrapper rather than a generic `div`. Date/time fields are housed inside a semantic `<time>` tag with correct `datetime` attributes.
- **Button Controls**: The favorite trigger is built with a standard `<button>` tag (not a click-bound icon/div) and features a dynamic `aria-label` matching state updates ("Add to favorites" or "Remove from favorites").
- **Pressed States**: Communicates selected favorites toggle states to screen readers using the `aria-pressed` attribute.
- **Skeleton Hiding**: The skeleton loading loader features `aria-hidden="true"`, ensuring assistive technologies bypass empty placeholder elements.
- **Color Contrast & Focus Rings**: Uses Tailwind high-contrast slate text colors and custom keyboard focus rings (`focus:ring-2 focus:ring-offset-1 focus:ring-primary-500`) to guarantee navigation visibility for motor/vision impaired users.

---

## Performance Optimizations

- **Cumulative Layout Shift (CLS) Reduction**: By giving both the loading skeleton cover and the actual image container a locked aspect ratio (`aspect-video`), we ensure the card layout height remains constant. This secures a CLS score of 0.
- **Lazy Loading**: The card image utilizes native `loading="lazy"`, loading asset images only when they approach the viewport boundary.
- **Load Transition hooks**: Employs a local image loading controller (`@load="onImageLoad"`) to hide broken frames. It pulses a background gradient and performs a fade transition once assets have resolved.
- **Graceful Error Handling**: Includes fallback loading triggers (`@error="onImageError"`). If the image host fails or returns a 404, the card defaults to a standard high-quality generic placeholder graphic, preventing blank images.

---

## Architectural Reusability Approach

- **Unidirectional Data Flow**: The component does not modify properties or stores internally. It accepts data through props and communicates edits through emits, making it compatible with any store framework (Pinia, Vuex, local states).
- **TypeScript Type Safety**: All inputs are checked against defined domain interfaces, minimizing runtime script exceptions.
- **Atomic Modular Style**: Tailwind CSS utility classes are encapsulated locally, removing cross-component side-effects and styling leaks.
