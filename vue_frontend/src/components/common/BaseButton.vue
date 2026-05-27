<template>
  <button
    :type="type"
    :disabled="disabled || isLoading"
    :class="[
      'inline-flex items-center justify-center font-medium rounded-lg transition-all duration-200 outline-none focus:ring-2 focus:ring-offset-2',
      variantClasses[variant],
      sizeClasses[size],
      (disabled || isLoading) ? 'opacity-60 cursor-not-allowed' : 'active:scale-[0.98]'
    ]"
    :aria-busy="isLoading"
    :aria-disabled="disabled || isLoading"
  >
    <!-- Loading spinner -->
    <svg 
      v-if="isLoading" 
      class="animate-spin -ml-1 mr-2 h-4 w-4 text-current" 
      xmlns="http://www.w3.org/2000/svg" 
      fill="none" 
      viewBox="0 0 24 24"
      aria-hidden="true"
    >
      <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
      <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
    </svg>

    <!-- Slot for icon left -->
    <span v-if="$slots.iconLeft && !isLoading" class="mr-2 inline-flex items-center">
      <slot name="iconLeft" />
    </span>

    <slot />

    <!-- Slot for icon right -->
    <span v-if="$slots.iconRight" class="ml-2 inline-flex items-center">
      <slot name="iconRight" />
    </span>
  </button>
</template>

<script setup lang="ts">
interface Props {
  type?: 'button' | 'submit' | 'reset'
  variant?: 'primary' | 'secondary' | 'outline' | 'ghost' | 'danger'
  size?: 'sm' | 'md' | 'lg'
  disabled?: boolean
  isLoading?: boolean
}

withDefaults(defineProps<Props>(), {
  type: 'button',
  variant: 'primary',
  size: 'md',
  disabled: false,
  isLoading: false,
})

const variantClasses = {
  primary: 'bg-primary-600 hover:bg-primary-700 text-white focus:ring-primary-500 shadow-md shadow-primary-100 hover:shadow-lg hover:shadow-primary-200',
  secondary: 'bg-secondary-600 hover:bg-secondary-700 text-white focus:ring-secondary-500 shadow-md shadow-secondary-100',
  outline: 'border border-slate-200 bg-white hover:bg-slate-50 text-slate-700 focus:ring-primary-500 hover:border-slate-300',
  ghost: 'text-slate-600 hover:bg-slate-50 hover:text-slate-900 focus:ring-primary-500',
  danger: 'bg-red-600 hover:bg-red-700 text-white focus:ring-red-500 shadow-md shadow-red-100'
}

const sizeClasses = {
  sm: 'px-3 py-1.5 text-xs',
  md: 'px-4 py-2 text-sm',
  lg: 'px-5 py-2.5 text-base'
}
</script>
