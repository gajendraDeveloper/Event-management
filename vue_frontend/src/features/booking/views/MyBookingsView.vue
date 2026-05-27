<template>
  <DefaultLayout>
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 md:py-16 space-y-8">
      
      <!-- Heading Info -->
      <div class="flex flex-col md:flex-row md:items-center md:justify-between border-b border-slate-100 pb-6 gap-4">
        <div>
          <h1 class="text-3xl font-extrabold text-slate-900 tracking-tight">My Tickets</h1>
          <p class="text-sm text-slate-500 mt-1">
            Logged in as <span class="font-semibold text-slate-800">{{ authStore.currentUser?.name }}</span> ({{ authStore.currentUser?.role }})
          </p>
        </div>
        
        <div class="flex items-center space-x-3">
          <router-link to="/">
            <BaseButton variant="outline" size="sm">Find Events</BaseButton>
          </router-link>
          <BaseButton variant="ghost" size="sm" class="text-red-500 hover:bg-red-50" @click="handleLogout">
            Sign Out
          </BaseButton>
        </div>
      </div>

      <!-- Bookings List -->
      <div v-if="eventsStore.bookings.length > 0" class="grid grid-cols-1 md:grid-cols-2 gap-8">
        <!-- Ticket voucher layout -->
        <div 
          v-for="booking in eventsStore.bookings" 
          :key="booking.id"
          class="bg-white border border-slate-200 rounded-3xl overflow-hidden shadow-lg shadow-slate-100/40 relative flex flex-col md:flex-row"
        >
          <!-- Left Ticket Stub decoration -->
          <div class="p-6 bg-slate-900 text-white flex flex-col justify-between md:w-1/3 relative border-r border-slate-800 border-dashed">
            <!-- Cutout notches (simulated) -->
            <div class="absolute -top-3 -right-3 w-6 h-6 rounded-full bg-slate-50"></div>
            <div class="absolute -bottom-3 -right-3 w-6 h-6 rounded-full bg-slate-50"></div>
            
            <div class="space-y-4">
              <span class="inline-flex items-center px-2 py-0.5 rounded text-[10px] font-bold bg-primary-500/20 text-primary-300 border border-primary-500/20 uppercase tracking-widest">
                ADMIT ONE
              </span>
              <div>
                <span class="text-[10px] text-slate-400 uppercase font-semibold">TICKET ID</span>
                <p class="font-mono text-xs font-bold">{{ booking.id }}</p>
              </div>
            </div>
            
            <div class="pt-6 md:pt-0">
              <span class="text-[10px] text-slate-400 uppercase font-semibold block">Date Registered</span>
              <span class="text-xs font-semibold text-slate-200">{{ booking.bookingDate }}</span>
            </div>
          </div>

          <!-- Right Ticket Main Body -->
          <div class="p-6 flex-grow flex flex-col justify-between space-y-6">
            <div class="space-y-3">
              <div class="flex items-center justify-between">
                <span class="text-xs font-bold text-emerald-600 uppercase tracking-wide flex items-center space-x-1">
                  <span class="w-1.5 h-1.5 rounded-full bg-emerald-500 inline-block"></span>
                  <span>{{ booking.status }}</span>
                </span>
                <span class="text-xs font-bold text-slate-700">{{ booking.quantity }} {{ booking.quantity === 1 ? 'ticket' : 'tickets' }}</span>
              </div>
              <h2 class="text-lg font-bold text-slate-900 leading-snug line-clamp-1">
                {{ booking.eventTitle }}
              </h2>
              <div class="text-xs text-slate-500 space-y-1">
                <p><span class="font-semibold text-slate-600">Holder:</span> {{ booking.customerName }}</p>
                <p><span class="font-semibold text-slate-600">Email:</span> {{ booking.customerEmail }}</p>
              </div>
            </div>

            <!-- Price and Barcode simulation -->
            <div class="pt-4 border-t border-slate-100 flex items-center justify-between gap-4">
              <div>
                <span class="text-[10px] text-slate-400 block uppercase font-semibold">Total Paid</span>
                <span class="text-base font-extrabold text-slate-900">${{ booking.totalPrice.toFixed(2) }}</span>
              </div>

              <!-- Mini simulated barcode barcode -->
              <div class="flex flex-col items-end space-y-1.5">
                <div class="h-8 w-28 bg-[repeating-linear-gradient(90deg,theme(colors.slate.800)_0px,theme(colors.slate.800)_2px,transparent_2px,transparent_4px,theme(colors.slate.800)_4px,theme(colors.slate.800)_8px)] opacity-80"></div>
                <span class="text-[8px] text-slate-400 font-mono tracking-widest">{{ booking.id }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Empty State -->
      <div 
        v-else 
        class="text-center py-20 bg-white border border-slate-100 rounded-3xl p-8 max-w-md mx-auto shadow-sm"
      >
        <div class="mx-auto w-16 h-16 rounded-full bg-slate-50 flex items-center justify-center mb-4 border border-slate-100 text-slate-400">
          <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="w-8 h-8">
            <path stroke-linecap="round" stroke-linejoin="round" d="M16.5 6v.75m0 3v.75m0 3v.75m0 3V18m-9-5.25h5.25M7.5 15h3M3.375 5.25c-.621 0-1.125.504-1.125 1.125v3.026a2.999 2.999 0 0 1 0 5.198v3.026c0 .621.504 1.125 1.125 1.125h17.25c.621 0 1.125-.504 1.125-1.125v-3.026a2.999 2.999 0 0 1 0-5.198V6.375c0-.621-.504-1.125-1.125-1.125H3.375Z" />
          </svg>
        </div>
        <h3 class="text-base font-bold text-slate-900 mb-1">No tickets booked yet</h3>
        <p class="text-sm text-slate-500 mb-6 leading-relaxed">
          You haven't purchased or registered for any events yet. Explore our selection of workshops and festivals.
        </p>
        <router-link to="/">
          <BaseButton>Explore Event Directory</BaseButton>
        </router-link>
      </div>

    </div>
  </DefaultLayout>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import DefaultLayout from '@/layouts/DefaultLayout.vue'
import BaseButton from '@/components/common/BaseButton.vue'
import { useAuthStore } from '@/stores/auth'
import { useEventsStore } from '@/stores/events'

const router = useRouter()
const authStore = useAuthStore()
const eventsStore = useEventsStore()

const handleLogout = () => {
  authStore.logout()
  router.push('/')
}

onMounted(async () => {
  await eventsStore.fetchBookings()
})
</script>
