<script setup lang="ts">
import { type HTMLAttributes, computed } from 'vue'
import { ToastClose, type ToastCloseProps } from 'radix-vue'
import { X } from '@lucide/vue'
import { cn } from '@/lib/utils'

const props = defineProps<ToastCloseProps & { class?: HTMLAttributes['class'] }>()

const delegatedProps = computed(() => {
  const { class: _, ...delegated } = props
  return delegated
})
</script>

<template>
  <ToastClose
    v-bind="delegatedProps"
    :class="
      cn(
        'absolute right-2 top-2 rounded-lg p-1.5 text-slate-400 hover:text-slate-600 hover:bg-slate-100/50 focus:outline-none focus:ring-2 focus:ring-primary-500 transition-all dark:text-slate-500 dark:hover:text-slate-300 dark:hover:bg-slate-800/40',
        props.class,
      )
    "
  >
    <X class="w-4 h-4" />
  </ToastClose>
</template>
