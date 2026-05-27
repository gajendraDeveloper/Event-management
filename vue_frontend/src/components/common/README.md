# Common UI Components Documentation

This directory contains reusable, accessible UI elements designed for the EventSphere application.

---

## BaseModal (`BaseModal.vue`)

The `BaseModal` is a highly responsive, keyboard-accessible modal dialog built using the Vue 3 Composition API and GSAP animations. It renders at the root level of the application using Vue's `<teleport>` to prevent styling truncation or z-index layout bugs.

### Features
- **Focus Trapping**: Dynamically locks tab focus inside the modal frame to meet WAI-ARIA standards.
- **Focus Restoration**: Automatically records the initiating button/element and restores browser focus to it once the modal is closed.
- **Escape Close**: Listens to keyboard interactions and shuts down the modal upon pressing the `Escape` key.
- **Backdrop Dismissal**: Supports closing when clicking on the overlay backdrop, which can be toggled on/off.
- **Elastic Transitions**: Leverages GSAP for a bounce-spring animation on entry and a clean slide-fade on close.
- **Motion Sensitivity**: Automatically detects system accessibility preferences (`prefers-reduced-motion: reduce`) and disables all motion scaling/sliding, falling back to instant opacity fades.

---

### Props

| Prop | Type | Required | Default | Description |
| :--- | :--- | :---: | :---: | :--- |
| `isOpen` | `boolean` | **Yes** | — | Controls the mounting and visibility of the modal dialog. |
| `title` | `string` | No | `""` | Title text displayed in the header. Sets the modal’s visual labeling and links to `aria-labelledby`. |
| `teleport` | `boolean` | No | `true` | When `true`, teleports the element under the `<body>` element. |
| `closeOnBackdropClick` | `boolean` | No | `true` | If set to `true`, clicking the backdrop overlay triggers the `@close` event. |
| `showCloseButton` | `boolean` | No | `true` | Determines whether the close (X) icon button is rendered inside the default header layout. |

### Emits

| Event | Payload | Description |
| :--- | :--- | :--- |
| `close` | `void` | Fired when the user requests to close the modal (via close button, backdrop click, or pressing `Escape`). |

### Slots

| Slot Name | Description |
| :--- | :--- |
| `header` | Overrides the default header section. Renders the modal title and close button by default. |
| `default` | Renders the primary body content (scrollable on viewport overflow). |
| `footer` | Renders actions/buttons at the bottom of the modal wrapper. |

---

### Example Usage

```vue
<script setup lang="ts">
import { ref } from 'vue'
import BaseModal from '@/components/common/BaseModal.vue'
import BaseButton from '@/components/common/BaseButton.vue'

const isModalActive = ref(false)

const openModal = () => {
  isModalActive.value = true
}

const closeModal = () => {
  isModalActive.value = false
}
</script>

<template>
  <div>
    <!-- Button is focused prior to click; focus returns here on close -->
    <BaseButton @click="openModal">Open Settings</BaseButton>

    <BaseModal
      :is-open="isModalActive"
      title="Account Settings"
      @close="closeModal"
    >
      <!-- Main Content Slot -->
      <div class="space-y-4">
        <p>Modify your contact details and notifications preferences below.</p>
        <input 
          type="text" 
          placeholder="First Name" 
          class="w-full px-3 py-2 border rounded-xl"
        />
      </div>

      <!-- Actions Footer Slot -->
      <template #footer>
        <BaseButton variant="outline" @click="closeModal">Cancel</BaseButton>
        <BaseButton variant="primary" @click="closeModal">Save Changes</BaseButton>
      </template>
    </BaseModal>
  </div>
</template>
```

---

## Accessibility (WAI-ARIA) Standard Compliance

To fulfill web accessibility standards, the modal implements the following behaviors:

1. **Role Definition**: The dialog container carries a `role="dialog"` attribute combined with `aria-modal="true"`. This notifies screen readers that the active window demands interaction and blocks the rest of the application context.
2. **Labeling**: The wrapper links to the header label via `aria-labelledby="modal-title"`.
3. **Esc Key Control**: A global key event listener intercepts `keydown` events. If the `Escape` key is pressed, the component dispatches `@close`.
4. **Interactive Focus Trapping**:
   - The system intercepts `Tab` and `Shift + Tab` key presses.
   - It captures all inner focusable components (e.g., inputs, anchors, buttons, selects, textareas).
   - If the user tries to tab out of the modal dialog, focus cycles back to the first interactive node (or the last interactive node on `Shift + Tab`), restricting focus to the overlay container.
5. **Backdrop Click Restraint**: Any click on the modal dialog box itself is stopped using `.stop` propagation, ensuring that clicks inside the container do not close the window.
