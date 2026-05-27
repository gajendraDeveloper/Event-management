<template>
  <div
    :class="[
      'bg-bg-surface border border-border-base rounded-2xl overflow-hidden transition-all duration-300',
      hoverable ? 'hover:shadow-xl hover:shadow-slate-100/50 dark:hover:shadow-none hover:-translate-y-1' : '',
    ]"
  >
    <!-- Header slot -->
    <div 
      v-if="$slots.header" 
      class="px-5 py-4 border-b border-border-base bg-bg-muted/30"
    >
      <slot name="header" />
    </div>

    <!-- Body slot -->
    <div :class="paddingClasses[padding]">
      <slot />
    </div>

    <!-- Footer slot -->
    <div 
      v-if="$slots.footer" 
      class="px-5 py-4 border-t border-border-base bg-bg-muted/30"
    >
      <slot name="footer" />
    </div>
  </div>
</template>

<script setup lang="ts">
interface Props {
  hoverable?: boolean
  padding?: 'none' | 'sm' | 'md' | 'lg'
}

withDefaults(defineProps<Props>(), {
  hoverable: false,
  padding: 'md',
})

const paddingClasses = {
  none: '',
  sm: 'p-4',
  md: 'p-6',
  lg: 'p-8',
}
</script>
