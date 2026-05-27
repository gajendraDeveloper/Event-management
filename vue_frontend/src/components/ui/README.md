# EventSphere UI Design System

A collection of accessible, highly customizable, and theme-aware UI components built on top of **Radix Vue** and **Tailwind CSS**.

These components are designed with a **variant-first** methodology using `class-variance-authority` (CVA) and utilize a path mapping import syntax (e.g. `@/components/ui/...`).

---

## Central Utility Helper (`cn`)

Located at `@/lib/utils.ts`. Combines class inputs and handles Tailwind CSS variant merge overrides correctly:
```typescript
import { type ClassValue, clsx } from 'clsx'
import { twMerge } from 'tailwind-merge'

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}
```

---

## 1. Button Component (`@/components/ui/button`)

An accessibility-compliant button wrapping the Radix `<Primitive>` component, which supports rendering custom HTML elements (such as `router-link` or `a` tags) via the `asChild` prop.

### Variants (CVA)
- **variant**: `default` (violet), `destructive` (red), `outline` (bordered), `secondary` (emerald), `ghost` (no background), `link` (underline text).
- **size**: `default` (h-10), `sm` (h-9), `lg` (h-11), `icon` (w-10 square).

### Usage
```vue
<script setup lang="ts">
import { Button } from '@/components/ui/button'
import { ArrowRight } from '@lucide/vue'
</script>

<template>
  <div class="flex gap-4">
    <Button>Default Button</Button>
    <Button variant="secondary" size="sm">Secondary Sm</Button>
    <Button variant="outline" asChild>
      <router-link to="/admin">Go to Console</router-link>
    </Button>
    <Button variant="ghost" size="icon" aria-label="Next step">
      <ArrowRight class="w-4 h-4" />
    </Button>
  </div>
</template>
```

---

## 2. Input Component (`@/components/ui/input`)

A standard, styled `<input>` wrapper that integrates with dark/light mode, disabled states, error boundaries, and provides high keyboard focus visibility.

### Props
- Supports all standard HTML input attributes.
- Integrated with Vue 3.4+ native `defineModel` for clean `v-model` binding.

### Usage
```vue
<script setup lang="ts">
import { ref } from 'vue'
import { Input } from '@/components/ui/input'

const emailValue = ref('')
</script>

<template>
  <Input 
    v-model="emailValue"
    type="email" 
    placeholder="you@example.com" 
    required
  />
</template>
```

---

## 3. Modal (Dialog) Components (`@/components/ui/dialog`)

A portal-supported dialog wrapper built on Radix Dialog primitives. It automatically handles background overlay locking, keyboard focus trapping inside the modal view, escape key triggers, and focus restoration to the trigger element on close.

### Usage
```vue
<script setup lang="ts">
import {
  Dialog,
  DialogTrigger,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
  DialogFooter,
  DialogClose,
} from '@/components/ui/dialog'
import { Button } from '@/components/ui/button'
</script>

<template>
  <Dialog>
    <DialogTrigger asChild>
      <Button variant="outline">Open Modal</Button>
    </DialogTrigger>
    
    <DialogContent>
      <DialogHeader>
        <DialogTitle>Confirm Registration</DialogTitle>
        <DialogDescription>
          Are you sure you want to book tickets for this event? This action cannot be undone.
        </DialogDescription>
      </DialogHeader>
      
      <div class="py-4">
        <!-- Content Body -->
      </div>
      
      <DialogFooter>
        <DialogClose asChild>
          <Button variant="outline">Cancel</Button>
        </DialogClose>
        <Button>Confirm Booking</Button>
      </DialogFooter>
    </DialogContent>
  </Dialog>
</template>
```

---

## 4. Dropdown Menu Components (`@/components/ui/dropdown-menu`)

A keyboard-navigable overlay menu that supports subheadings, visual separator lines, and fully styled menu item buttons.

### Usage
```vue
<script setup lang="ts">
import {
  DropdownMenu,
  DropdownMenuTrigger,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuSeparator,
  DropdownMenuGroup,
} from '@/components/ui/dropdown-menu'
import { Button } from '@/components/ui/button'
import { User, Settings, LogOut } from '@lucide/vue'
</script>

<template>
  <DropdownMenu>
    <DropdownMenuTrigger asChild>
      <Button variant="outline">My Account</Button>
    </DropdownMenuTrigger>
    
    <DropdownMenuContent class="w-56">
      <DropdownMenuLabel>My Account</DropdownMenuLabel>
      <DropdownMenuSeparator />
      
      <DropdownMenuGroup>
        <DropdownMenuItem>
          <User class="mr-2 h-4 w-4" />
          <span>Profile</span>
        </DropdownMenuItem>
        <DropdownMenuItem>
          <Settings class="mr-2 h-4 w-4" />
          <span>Settings</span>
        </DropdownMenuItem>
      </DropdownMenuGroup>
      
      <DropdownMenuSeparator />
      
      <DropdownMenuItem class="text-red-600 dark:text-red-400 focus:bg-red-50 dark:focus:bg-red-950/20">
        <LogOut class="mr-2 h-4 w-4" />
        <span>Log out</span>
      </DropdownMenuItem>
    </DropdownMenuContent>
  </DropdownMenu>
</template>
```

---

## 5. Toast Components (`@/components/ui/toast`)

A notification system built on Radix Toast. It structures custom alert banners that stack and clear automatically, maintaining full keyboard accessibility and screen-reader announcements.

### Usage
```vue
<script setup lang="ts">
import { ref } from 'vue'
import {
  ToastProvider,
  ToastViewport,
  ToastRoot,
  ToastTitle,
  ToastDescription,
  ToastClose,
  ToastAction,
} from '@/components/ui/toast'
import { Button } from '@/components/ui/button'

const isToastOpen = ref(false)

const triggerToast = () => {
  isToastOpen.value = true
}
</script>

<template>
  <ToastProvider>
    <Button @click="triggerToast">Show Notification</Button>

    <ToastRoot v-model:open="isToastOpen" variant="success">
      <div class="grid gap-1">
        <ToastTitle>Success!</ToastTitle>
        <ToastDescription>Your event has been favorited.</ToastDescription>
      </div>
      <ToastClose />
    </ToastRoot>

    <ToastViewport />
  </ToastProvider>
</template>
```

---

## 6. Tabs Components (`@/components/ui/tabs`)

A tabbed interface component built on Radix Tabs. Fully supports arrow key navigation to jump between tabs, updating visibility instantly.

### Usage
```vue
<script setup lang="ts">
import {
  Tabs,
  TabsList,
  TabsTrigger,
  TabsContent,
} from '@/components/ui/tabs'
</script>

<template>
  <Tabs default-value="all-events" class="w-full">
    <TabsList class="grid w-full grid-cols-2">
      <TabsTrigger value="all-events">All Events</TabsTrigger>
      <TabsTrigger value="favorites">My Favorites</TabsTrigger>
    </TabsList>
    
    <TabsContent value="all-events" class="py-4">
      <p>Displaying all available events in the grid.</p>
    </TabsContent>
    
    <TabsContent value="favorites" class="py-4">
      <p>Displaying events you have added to your bookmarks.</p>
    </TabsContent>
  </Tabs>
</template>
```
