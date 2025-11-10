// src/stores/events.js
import { defineStore } from 'pinia'
import api from '@/utils/api'

// helper สำหรับดึง event id จากหลายรูปแบบ
function pickEventId(input) {
  if (input == null) throw new Error('No event id')
  if (typeof input === 'number') return input
  if (input?.id && !input.event) return input.id       // event object
  if (input?.event?.id) return input.event.id         // bookmark object
  throw new Error('Invalid param: cannot extract event id')
}

export const useEventsStore = defineStore('events', {
  state: () => ({
    events: [],
    currentEvent: null,
    loading: false,
    loadedOnce: false,
  }),

  actions: {
    // ===== Events =====
    async fetchEvents() {
      this.loading = true
      try {
        // ใช้ /events/public/ ถ้าต้องการ public events
        const { data } = await api.get('/events/')
        this.events = Array.isArray(data) ? data : []
        this.loadedOnce = true
      } finally { this.loading = false }
    },

    async fetchEvent(id) {
      if (!id) throw new Error('fetchEventPublic: missing id')
      // if (!id) throw new Error('fetchEvent: missing id')
      this.loading = true
      try {
        const { data } = await api.get(`/events/${id}/public/`)
        const i = this.events.findIndex(e => e.id === data.id)
        if (i !== -1) this.events[i] = { ...this.events[i], ...data }
        this.currentEvent = data
        // const { data } = await api.get(`/events/${id}/`)
        // this.currentEvent = data
        // this._mergeEvent(data)
        return data
      } finally { this.loading = false }
    },
    async fetchEventPublic(id) {
      this.loading = true
      try {
        const { data } = await api.get(`/events/${id}/public/`)
        // reuse ยูทิลของคุณถ้ามี
        const i = this.events.findIndex(e => e.id === data.id)
        if (i !== -1) this.events[i] = { ...this.events[i], ...data }
        this.currentEvent = data
        return data
      } finally {
        this.loading = false
      }
    },

    async createEvent(payload) {
      this.loading = true
      try {
        const { data } = await api.post('/events/', payload)
        this.events.unshift(data)
        return data
      } finally { this.loading = false }
    },

    async updateEvent(id, payload) {
      this.loading = true
      try {
        const { data } = await api.put(`/events/${id}/`, payload)
        this._mergeEvent(data)
        this.currentEvent = data
        return data
      } finally { this.loading = false }
    },

    async deleteEvent(id) {
      this.loading = true
      try {
        await api.delete(`/events/${id}/`)
        this.events = this.events.filter(e => e.id !== id)
        if (this.currentEvent?.id === id) this.currentEvent = null
      } finally { this.loading = false }
    },

    async mergeEvent(partial) {
      const clean = Object.fromEntries(Object.entries(partial).filter(([, v]) => v !== undefined))
      const i = this.events.findIndex(e => e.id === clean.id)
      if (i !== -1) this.events[i] = { ...this.events[i], ...clean }
      if (this.currentEvent?.id === clean.id) {
        this.currentEvent = { ...this.currentEvent, ...clean }
      }
    },

    // ===== Bookmarks =====
    async bookmark(item) {
      const id = pickEventId(item)
      await api.post(`/events/${id}/bookmark/`)
      this._mergeEvent({ id, me_bookmarked: true })
    },

    async unbookmark(item) {
      const id = pickEventId(item)
      await api.delete(`/events/${id}/bookmark/`)
      this._mergeEvent({ id, me_bookmarked: false })
    },

    async setBookmarkNote(item, note) {
      const id = pickEventId(item)
      const { data } = await api.patch(`/events/${id}/bookmark/`, { note })
      // const id = pickEventId(item)         
      // await api.patch(`/events/${id}/bookmark/`, { note })
      return data                          
    },

    async fetchMyBookmarks() {
      const { data } = await api.get('/me/bookmarks/')
      return Array.isArray(data) ? data : []
    },

    // ===== Registrations =====
    async register(item) {
      const id = pickEventId(item)
      await api.post(`/events/${id}/register/`)
      this._mergeEvent({ id, me_registered: true })
    },

    async unregister(item) {
      const id = pickEventId(item)
      await api.delete(`/events/${id}/register/`)
      this._mergeEvent({ id, me_registered: false })
    },

    async fetchMyRegistrations() {
      const { data } = await api.get('/me/registrations/')
      return Array.isArray(data) ? data : []
    },

    // ===== Util =====
    _mergeEvent(partial) {
      const i = this.events.findIndex(e => e.id === partial.id)
      if (i !== -1) this.events[i] = { ...this.events[i], ...partial }
      if (this.currentEvent?.id === partial.id) {
        this.currentEvent = { ...this.currentEvent, ...partial }
      }
    }
  }
})
