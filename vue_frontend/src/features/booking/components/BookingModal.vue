<template>
  <BaseModal
    :is-open="isOpen"
    :title="isBooked ? 'Booking Confirmed!' : 'Book Tickets'"
    @close="close"
  >
    <!-- SUCCESS STATE: Receipt View -->
    <div v-if="isBooked" class="space-y-6 text-center py-4">
      <div class="mx-auto w-16 h-16 rounded-full bg-emerald-100 dark:bg-emerald-950/20 text-emerald-600 dark:text-emerald-400 flex items-center justify-center mb-4 shadow-sm border border-emerald-50 dark:border-emerald-900/50">
        <CheckIcon class="w-8 h-8" aria-hidden="true" />
      </div>
      <div class="space-y-2">
        <h3 class="text-xl font-extrabold text-slate-900 dark:text-white">Your Tickets are Ready!</h3>
        <p class="text-sm text-slate-500 dark:text-slate-400 max-w-sm mx-auto leading-relaxed">
          Thank you, <span class="font-bold text-slate-800 dark:text-slate-200">{{ customerName }}</span>. We've sent your tickets and event guide to <span class="font-bold text-slate-800 dark:text-slate-200">{{ customerEmail }}</span>.
        </p>
      </div>

      <!-- Visual Ticket Receipt -->
      <div class="border border-slate-200 dark:border-slate-700 border-dashed rounded-2xl p-5 bg-slate-50/50 dark:bg-slate-800/20 text-left space-y-4 relative overflow-hidden">
        <div class="absolute -left-3 top-1/2 -translate-y-1/2 w-6 h-6 rounded-full bg-white dark:bg-slate-900 border-r border-slate-200 dark:border-slate-700"></div>
        <div class="absolute -right-3 top-1/2 -translate-y-1/2 w-6 h-6 rounded-full bg-white dark:bg-slate-900 border-l border-slate-200 dark:border-slate-700"></div>

        <div>
          <span class="text-xs text-slate-400 uppercase tracking-wider font-semibold">Event</span>
          <p class="font-bold text-slate-900 dark:text-white text-base leading-snug truncate">{{ event.title }}</p>
        </div>

        <div class="grid grid-cols-2 gap-4">
          <div>
            <span class="text-xs text-slate-400">Date</span>
            <p class="text-sm font-bold text-slate-800 dark:text-slate-200">{{ event.date }}</p>
          </div>
          <div>
            <span class="text-xs text-slate-400">Time</span>
            <p class="text-sm font-bold text-slate-800 dark:text-slate-200">{{ event.time }}</p>
          </div>
          <div>
            <span class="text-xs text-slate-400">Tickets</span>
            <p class="text-sm font-bold text-slate-800 dark:text-slate-200">{{ ticketQuantity }}x General Admission</p>
          </div>
          <div>
            <span class="text-xs text-slate-400">Total Paid</span>
            <p class="text-sm font-bold text-slate-800 dark:text-slate-200">${{ totalPrice.toFixed(2) }}</p>
          </div>
        </div>

        <!-- Simulated Barcode -->
        <div class="pt-4 border-t border-slate-200 dark:border-slate-700/60 border-dashed flex flex-col items-center space-y-2">
          <div class="h-10 w-full bg-[repeating-linear-gradient(90deg,theme(colors.slate.800)_0px,theme(colors.slate.800)_2px,transparent_2px,transparent_6px,theme(colors.slate.800)_6px,theme(colors.slate.800)_10px)] dark:bg-[repeating-linear-gradient(90deg,theme(colors.slate.300)_0px,theme(colors.slate.300)_2px,transparent_2px,transparent_6px,theme(colors.slate.300)_6px,theme(colors.slate.300)_10px)] opacity-85"></div>
          <span class="text-[10px] text-slate-400 dark:text-slate-500 font-mono tracking-widest uppercase">ESP-{{ receiptCode }}</span>
        </div>
      </div>
      
      <BaseButton class="w-full mt-4" @click="close">
        Done
      </BaseButton>
    </div>

    <!-- CHECKOUT STATE: Form View -->
    <form v-else @submit.prevent="handleSubmit" class="space-y-6">
      <!-- Event Card Summary -->
      <div class="flex items-center space-x-4 p-4 bg-slate-50 dark:bg-slate-800/30 border border-slate-100 dark:border-slate-800 rounded-2xl">
        <OptimizedImage 
          :src="event.imageUrl" 
          :alt="event.title" 
          width="64"
          height="64"
          aspect-ratio="none"
          class="w-16 h-16 rounded-xl object-cover flex-shrink-0"
          loading="eager"
        />
        <div class="min-w-0">
          <h3 class="font-bold text-slate-800 dark:text-slate-200 text-sm truncate leading-snug">{{ event.title }}</h3>
          <p class="text-xs text-slate-500 dark:text-slate-400 mt-1 truncate">{{ event.location }}</p>
          <p class="text-xs text-primary-600 dark:text-primary-400 font-semibold mt-0.5">{{ event.price === 0 ? 'Free' : `$${event.price.toFixed(2)}` }}</p>
        </div>
      </div>

      <!-- Ticket Quantity Selector -->
      <div class="flex items-center justify-between p-4 border border-slate-100 dark:border-slate-800 rounded-2xl bg-white dark:bg-slate-900 shadow-sm">
        <div>
          <p class="text-sm font-bold text-slate-800 dark:text-slate-200">Quantity</p>
          <p class="text-xs text-slate-400 dark:text-slate-500 mt-0.5">Limit 5 tickets per user</p>
        </div>
        <div class="flex items-center space-x-3">
          <button
            type="button"
            class="w-9 h-9 rounded-lg border border-slate-200 dark:border-slate-700 flex items-center justify-center hover:bg-slate-50 dark:hover:bg-slate-800 outline-none focus:ring-2 focus:ring-primary-500 disabled:opacity-40 disabled:cursor-not-allowed text-slate-600 dark:text-slate-400 font-bold transition-all"
            :disabled="ticketQuantity <= 1"
            aria-label="Decrease ticket quantity"
            @click="decreaseQuantity"
          >
            <MinusIcon class="w-4 h-4" />
          </button>
          <span class="text-base font-extrabold text-slate-900 dark:text-white w-6 text-center" aria-live="polite">
            {{ ticketQuantity }}
          </span>
          <button
            type="button"
            class="w-9 h-9 rounded-lg border border-slate-200 dark:border-slate-700 flex items-center justify-center hover:bg-slate-50 dark:hover:bg-slate-800 outline-none focus:ring-2 focus:ring-primary-500 disabled:opacity-40 disabled:cursor-not-allowed text-slate-600 dark:text-slate-400 font-bold transition-all"
            :disabled="ticketQuantity >= maxAllowedTickets"
            aria-label="Increase ticket quantity"
            @click="increaseQuantity"
          >
            <PlusIcon class="w-4 h-4" />
          </button>
        </div>
      </div>

      <!-- Customer Credentials -->
      <div class="space-y-4">
        <BaseInput
          id="customer-name"
          v-model="customerName"
          label="Full Name"
          placeholder="Enter your name"
          required
          :error="nameError"
        />
        
        <BaseInput
          id="customer-email"
          v-model="customerEmail"
          type="email"
          label="Email Address"
          placeholder="you@example.com"
          required
          :error="emailError"
        />
      </div>

      <!-- Summary Calculations -->
      <div class="pt-4 border-t border-slate-100 dark:border-slate-800 space-y-2.5">
        <div class="flex justify-between text-xs text-slate-500 dark:text-slate-400">
          <span>Subtotal</span>
          <span>${{ subtotal.toFixed(2) }}</span>
        </div>
        <div class="flex justify-between text-xs text-slate-500 dark:text-slate-400">
          <span>Service Fee</span>
          <span>{{ event.price === 0 ? '$0.00' : '$2.50' }}</span>
        </div>
        <div class="flex justify-between text-sm font-bold text-slate-800 dark:text-slate-200 pt-1.5 border-t border-slate-100/60 dark:border-slate-800/60">
          <span>Total</span>
          <span>${{ totalPrice.toFixed(2) }}</span>
        </div>
      </div>

      <!-- Actions -->
      <div class="flex items-center space-x-3 pt-2">
        <BaseButton 
          type="button" 
          variant="outline" 
          class="w-1/3" 
          @click="close"
        >
          Cancel
        </BaseButton>
        <BaseButton 
          type="submit" 
          class="w-2/3"
          :is-loading="isSubmitting"
        >
          Complete Booking
        </BaseButton>
      </div>
    </form>
  </BaseModal>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import type { Event } from '@/types'
import { useEventsStore } from '@/stores/events'
import BaseModal from '@/components/common/BaseModal.vue'
import BaseButton from '@/components/common/BaseButton.vue'
import BaseInput from '@/components/common/BaseInput.vue'
import OptimizedImage from '@/components/common/OptimizedImage.vue'
import { 
  Check as CheckIcon, 
  Minus as MinusIcon, 
  Plus as PlusIcon 
} from '@lucide/vue'

const props = defineProps<{
  isOpen: boolean
  event: Event
}>()

const emit = defineEmits<{
  (e: 'close'): void
}>()

const eventsStore = useEventsStore()

// State
const ticketQuantity = ref(1)
const customerName = ref('')
const customerEmail = ref('')
const isSubmitting = ref(false)
const isBooked = ref(false)
const receiptCode = ref('')

// Errors
const nameError = ref('')
const emailError = ref('')

const maxAllowedTickets = computed(() => {
  return Math.min(props.event.availableTickets, 5)
})

// Price Calculations
const subtotal = computed(() => {
  return props.event.price * ticketQuantity.value
})

const serviceFee = computed(() => {
  return props.event.price === 0 ? 0.00 : 2.50
})

const totalPrice = computed(() => {
  return subtotal.value + serviceFee.value
})

// Quantity Adjusters
const increaseQuantity = () => {
  if (ticketQuantity.value < maxAllowedTickets.value) {
    ticketQuantity.value++
  }
}

const decreaseQuantity = () => {
  if (ticketQuantity.value > 1) {
    ticketQuantity.value--
  }
}

// Watchers for validation resets
watch(customerName, () => {
  if (customerName.value.trim()) nameError.value = ''
})
watch(customerEmail, () => {
  if (customerEmail.value.trim()) emailError.value = ''
})

const close = () => {
  isBooked.value = false
  customerName.value = ''
  customerEmail.value = ''
  ticketQuantity.value = 1
  nameError.value = ''
  emailError.value = ''
  emit('close')
}

// Form Validation and submission handler
const handleSubmit = async () => {
  let hasError = false

  if (!customerName.value.trim()) {
    nameError.value = 'Full name is required'
    hasError = true
  }

  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  if (!customerEmail.value.trim()) {
    emailError.value = 'Email address is required'
    hasError = true
  } else if (!emailPattern.test(customerEmail.value)) {
    emailError.value = 'Please enter a valid email address'
    hasError = true
  }

  if (hasError) return

  isSubmitting.value = true

  try {
    const success = await eventsStore.createBooking(
      props.event.id,
      props.event.title,
      customerName.value,
      customerEmail.value,
      ticketQuantity.value,
      totalPrice.value
    )
    isSubmitting.value = false
    
    if (success) {
      receiptCode.value = Math.random().toString(36).substring(2, 10).toUpperCase()
      isBooked.value = true
    } else {
      close()
    }
  } catch (err) {
    console.error('Booking submission error:', err)
    isSubmitting.value = false
  }
}
</script>
