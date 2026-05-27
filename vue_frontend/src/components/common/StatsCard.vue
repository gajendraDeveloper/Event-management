<template>
  <div 
    class="bg-bg-surface border border-border-base rounded-2xl p-6 shadow-sm flex items-center space-x-4 hover:scale-[1.02] hover:shadow-md transition-all duration-300"
  >
    <div 
      class="w-12 h-12 rounded-xl flex items-center justify-center flex-shrink-0"
      :class="iconBgClass"
    >
      <slot name="icon" />
    </div>
    <div class="min-w-0 flex-1">
      <span class="text-xs text-text-muted font-semibold block uppercase tracking-wider">{{ title }}</span>
      <span class="text-2xl font-extrabold text-text-base mt-0.5 block truncate">{{ value }}</span>
      <span v-if="subtitle" class="text-xs text-text-muted mt-1 block truncate">{{ subtitle }}</span>
    </div>
  </div>
</template>

<script setup lang="ts">
interface Props {
  title: string
  value: string | number
  subtitle?: string
  iconBgClass?: string
}

withDefaults(defineProps<Props>(), {
  iconBgClass: 'bg-primary-50 text-primary-600 dark:bg-primary-950/20 dark:text-primary-400'
})
</script>
