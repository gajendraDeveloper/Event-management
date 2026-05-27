import { defineStore } from 'pinia'
import { ref, computed, watch } from 'vue'
import type { Event, Booking } from '@/types'
import { useUiStore } from './ui'
import { useAuthStore } from './auth'

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'

export const useEventsStore = defineStore('events', () => {
  const events = ref<Event[]>([])
  const bookings = ref<Booking[]>([])
  
  // Favorites State (load from cache)
  const favoritedIds = ref<string[]>(
    JSON.parse(localStorage.getItem('eventsphere_favorites') || '[]')
  )

  // Sync favorites changes to LocalStorage
  watch(favoritedIds, (newFavs) => {
    localStorage.setItem('eventsphere_favorites', JSON.stringify(newFavs))
  }, { deep: true })

  // Getters
  const getEventById = computed(() => {
    return (id: string) => events.value.find(e => e.id === id)
  })

  const isEventFavorited = computed(() => {
    return (id: string) => favoritedIds.value.includes(id)
  })

  // Actions
  const fetchEvents = async () => {
    try {
      const res = await fetch(`${API_BASE}/events`)
      if (res.ok) {
        const data = await res.json()
        events.value = data.map((e: any) => ({
          id: e.id,
          title: e.title,
          description: e.description,
          category: e.category,
          date: e.date,
          time: e.time,
          locationType: e.locationType || e.location_type,
          location: e.location,
          price: e.price,
          imageUrl: e.imageUrl || e.image_url,
          organizer: e.organizer,
          capacity: e.capacity,
          availableTickets: e.availableTickets || e.available_tickets
        }))
      }
    } catch (err) {
      console.error('Error fetching events:', err)
    }
  }

  const fetchBookings = async () => {
    const authStore = useAuthStore()
    if (!authStore.token) return
    try {
      const res = await fetch(`${API_BASE}/bookings`, {
        headers: {
          'Authorization': `Bearer ${authStore.token}`
        }
      })
      if (res.ok) {
        const data = await res.json()
        bookings.value = data.map((b: any) => ({
          id: b.id,
          eventId: b.eventId || b.event_id,
          eventTitle: b.eventTitle || b.event_title,
          customerName: b.customerName || b.customer_name,
          customerEmail: b.customerEmail || b.customer_email,
          quantity: b.quantity,
          totalPrice: b.totalPrice || b.total_price,
          status: b.status,
          bookingDate: b.bookingDate || b.booking_date
        }))
      }
    } catch (err) {
      console.error('Error fetching bookings:', err)
    }
  }

  const createBooking = async (
    eventId: string,
    eventTitle: string,
    customerName: string,
    customerEmail: string,
    quantity: number,
    _totalPrice: number
  ): Promise<boolean> => {
    const authStore = useAuthStore()
    const uiStore = useUiStore()
    if (!authStore.token) return false

    try {
      const res = await fetch(`${API_BASE}/bookings/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${authStore.token}`
        },
        body: JSON.stringify({
          eventId,
          customerName,
          customerEmail,
          quantity
        })
      })

      if (res.ok) {
        uiStore.addToast(`Successfully booked ${quantity} ticket(s) for "${eventTitle}"!`, 'success')
        await fetchEvents() // Refresh capacities
        await fetchBookings() // Refresh user bookings
        return true
      } else {
        const errData = await res.json()
        uiStore.addToast(errData.detail || 'Booking failed', 'error')
        return false
      }
    } catch (err) {
      console.error('Error creating booking:', err)
      return false
    }
  }

  const cancelBooking = async (bookingId: string): Promise<boolean> => {
    const authStore = useAuthStore()
    const uiStore = useUiStore()
    if (!authStore.token) return false

    try {
      const res = await fetch(`${API_BASE}/bookings/${bookingId}/cancel`, {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${authStore.token}`
        }
      })

      if (res.ok) {
        uiStore.addToast('Successfully cancelled booking.', 'success')
        await fetchEvents()
        await fetchBookings()
        return true
      } else {
        const errData = await res.json()
        uiStore.addToast(errData.detail || 'Cancellation failed', 'error')
        return false
      }
    } catch (err) {
      console.error('Error cancelling booking:', err)
      return false
    }
  }

  // Admin Event CRUD
  const createEvent = async (eventData: Partial<Event>): Promise<boolean> => {
    const authStore = useAuthStore()
    const uiStore = useUiStore()
    if (!authStore.token) return false

    try {
      const res = await fetch(`${API_BASE}/events/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${authStore.token}`
        },
        body: JSON.stringify({
          id: eventData.id,
          title: eventData.title,
          description: eventData.description,
          category: eventData.category,
          date: eventData.date,
          time: eventData.time,
          locationType: eventData.locationType,
          location: eventData.location,
          price: Number(eventData.price),
          imageUrl: eventData.imageUrl,
          organizer: eventData.organizer,
          capacity: Number(eventData.capacity),
          availableTickets: Number(eventData.availableTickets || eventData.capacity)
        })
      })

      if (res.ok) {
        uiStore.addToast(`Successfully created event "${eventData.title}"!`, 'success')
        await fetchEvents()
        return true
      } else {
        const errData = await res.json()
        uiStore.addToast(errData.detail || 'Failed to create event', 'error')
        return false
      }
    } catch (err) {
      console.error('Error creating event:', err)
      return false
    }
  }

  const updateEvent = async (eventId: string, eventData: Partial<Event>): Promise<boolean> => {
    const authStore = useAuthStore()
    const uiStore = useUiStore()
    if (!authStore.token) return false

    try {
      const res = await fetch(`${API_BASE}/events/${eventId}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${authStore.token}`
        },
        body: JSON.stringify({
          title: eventData.title,
          description: eventData.description,
          category: eventData.category,
          date: eventData.date,
          time: eventData.time,
          locationType: eventData.locationType,
          location: eventData.location,
          price: Number(eventData.price),
          imageUrl: eventData.imageUrl,
          organizer: eventData.organizer,
          capacity: Number(eventData.capacity),
          availableTickets: Number(eventData.availableTickets)
        })
      })

      if (res.ok) {
        uiStore.addToast(`Successfully updated event "${eventData.title}"!`, 'success')
        await fetchEvents()
        return true
      } else {
        const errData = await res.json()
        uiStore.addToast(errData.detail || 'Failed to update event', 'error')
        return false
      }
    } catch (err) {
      console.error('Error updating event:', err)
      return false
    }
  }

  const deleteEvent = async (eventId: string): Promise<boolean> => {
    const authStore = useAuthStore()
    const uiStore = useUiStore()
    if (!authStore.token) return false

    try {
      const res = await fetch(`${API_BASE}/events/${eventId}`, {
        method: 'DELETE',
        headers: {
          'Authorization': `Bearer ${authStore.token}`
        }
      })

      if (res.ok) {
        uiStore.addToast('Successfully deleted event.', 'success')
        await fetchEvents()
        return true
      } else {
        const errData = await res.json()
        uiStore.addToast(errData.detail || 'Failed to delete event', 'error')
        return false
      }
    } catch (err) {
      console.error('Error deleting event:', err)
      return false
    }
  }

  const toggleFavorite = (eventId: string) => {
    const index = favoritedIds.value.indexOf(eventId)
    if (index === -1) {
      favoritedIds.value.push(eventId)
    } else {
      favoritedIds.value.splice(index, 1)
    }

    const uiStore = useUiStore()
    const event = events.value.find(e => e.id === eventId)
    if (event) {
      const isNowFav = favoritedIds.value.includes(eventId)
      uiStore.addToast(
        isNowFav ? `Added "${event.title}" to favorites` : `Removed "${event.title}" from favorites`,
        'success'
      )
    }
  }

  return {
    events,
    bookings,
    favoritedIds,
    getEventById,
    isEventFavorited,
    fetchEvents,
    fetchBookings,
    createBooking,
    cancelBooking,
    createEvent,
    updateEvent,
    deleteEvent,
    toggleFavorite
  }
})
