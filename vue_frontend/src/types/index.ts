export interface Event {
  id: string
  title: string
  description: string
  category: 'music' | 'technology' | 'workshop' | 'comedy' | 'design'
  date: string       // ISO format (YYYY-MM-DD)
  time: string       // HH:MM format
  locationType: 'physical' | 'virtual'
  location: string   // Venue name or Zoom link description
  price: number      // Ticket price in USD
  imageUrl: string   // Image link
  organizer: string
  capacity: number
  availableTickets: number
}

export interface Booking {
  id: string
  eventId: string
  eventTitle: string
  customerName: string
  customerEmail: string
  quantity: number
  totalPrice: number
  status: 'pending' | 'confirmed' | 'cancelled'
  bookingDate: string
}

export interface User {
  id: string
  name: string
  email: string
  role: 'attendee' | 'admin'
}
