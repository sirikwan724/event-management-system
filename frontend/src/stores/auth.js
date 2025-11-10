// src/stores/auth.js
import { defineStore } from 'pinia'
import api from '@/utils/api'
import router from '@/router'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    token: localStorage.getItem('token'),
    loading: false
  }),

  getters: {
    isAuthenticated: (state) => !!state.token,
    userEmail: (state) => state.user?.email || ''
  },

  actions: {
    async login(credentials) {
      this.loading = true
      try {
        const response = await api.post('/auth/login/', credentials)
        this.token = response.data.token
        this.user = response.data.user
        localStorage.setItem('token', this.token)
        router.push('/dashboard')
        return response.data
      } catch (error) {
        throw error.response?.data || error
      } finally {
        this.loading = false
      }
    },

    async register(userData) {
      this.loading = true
      try {
        const response = await api.post('/auth/register/', userData)
        this.token = response.data.token
        this.user = response.data.user
        localStorage.setItem('token', this.token)
        router.push('/dashboard')
        return response.data
      } catch (error) {
        throw error.response?.data || error
      } finally {
        this.loading = false
      }
    },

    async logout() {
      try {
        await api.post('/auth/logout/')
      } catch (error) {
        console.error('Logout error:', error)
      } finally {
        this.token = null
        this.user = null
        localStorage.removeItem('token')
        router.push('/login')
      }
    },

    async fetchProfile() {
      try {
        const response = await api.get('/auth/profile/')
        this.user = response.data
      } catch (error) {
        console.error('Profile fetch error:', error)
      }
    },

    async loginWithGoogle(idToken) {
      this.loading = true
      try {
        const res = await api.post('/auth/google/', { id_token: idToken })
        this.token = res.data.token
        this.user = res.data.user
        localStorage.setItem('token', this.token)
        router.push('/dashboard')
        return res.data
      } catch (error) {
        const detail = error?.response?.data?.detail || error?.message || 'Google login failed'
        // โยน detail ขึ้นไปให้หน้า Login แสดง
        throw { detail }
      } finally {
        this.loading = false
      }
    }

  }
});