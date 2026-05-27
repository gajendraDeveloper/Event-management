<template>
  <div class="flex flex-col space-y-1.5 w-full">
    <!-- Input Label -->
    <label 
      v-if="label" 
      :for="inputId" 
      class="text-xs font-semibold text-text-muted tracking-wide flex items-center justify-between"
    >
      <span>{{ label }} <span v-if="required" class="text-red-500" aria-hidden="true">*</span></span>
      <span v-if="required" class="sr-only">(required)</span>
    </label>

    <div class="relative">
      <input
        :id="inputId"
        :type="type"
        :value="modelValue"
        :placeholder="placeholder"
        :required="required"
        :disabled="disabled"
        :aria-invalid="!!error"
        :aria-describedby="error ? `${inputId}-error` : undefined"
        :class="[
          'w-full px-3.5 py-2.5 text-sm bg-bg-surface border rounded-lg transition-all outline-none focus:ring-2',
          error 
            ? 'border-red-300 text-red-900 placeholder-red-300 focus:border-red-500 focus:ring-red-500/20' 
            : 'border-border-muted text-text-base placeholder-text-muted/50 focus:border-primary-500 focus:ring-primary-500/20',
          disabled ? 'bg-bg-muted opacity-60 cursor-not-allowed' : ''
        ]"
        @input="onInput"
      />
    </div>

    <!-- Error message for accessibility screen readers -->
    <p 
      v-if="error" 
      :id="`${inputId}-error`" 
      class="text-xs text-red-600 font-medium flex items-center space-x-1"
      role="alert"
    >
      <svg class="w-3.5 h-3.5 flex-shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
      </svg>
      <span>{{ error }}</span>
    </p>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  modelValue: string | number
  label?: string
  type?: string
  placeholder?: string
  required?: boolean
  disabled?: boolean
  error?: string
  id?: string
}

const props = withDefaults(defineProps<Props>(), {
  type: 'text',
  placeholder: '',
  required: false,
  disabled: false,
  error: '',
})

const emit = defineEmits<{
  (e: 'update:modelValue', value: string): void
}>()

// Generate unique id for association if none provided
const inputId = computed(() => {
  return props.id || `input-${Math.random().toString(36).substring(2, 9)}`
})

const onInput = (event: Event) => {
  emit('update:modelValue', (event.target as HTMLInputElement).value)
}
</script>
