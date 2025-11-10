// src/utils/api.js
import axios from 'axios'

const api = axios.create({
  baseURL: import.meta?.env?.VITE_API_BASE_URL || 'http://localhost:8000/api',
  headers: { 'Content-Type': 'application/json' },
  timeout: 15000,          
  withCredentials: false,   
})

const NO_AUTH_PATHS = ['/auth/login/', '/auth/register/', '/auth/google/']

api.interceptors.request.use((config) => {
  const needsAuth = !NO_AUTH_PATHS.some(p => config.url?.endsWith(p))
  const token = localStorage.getItem('token')
  if (needsAuth && token) {
    config.headers.Authorization = `Token ${token}`
  } else {
    delete config.headers.Authorization
  }
  return config
})


api.interceptors.response.use(
  (res) => res,
  (error) => {
    const status = error?.response?.status

    if (status === 401) {
      localStorage.removeItem('token')
      if (!location.pathname.startsWith('/login')) {
        window.location.href = '/login'
      }
    }

    
    if (status === 403) {
      console.warn('Forbidden (403):', error?.response?.data)
    }

    if (!status) {
      console.error('Network/CORS error:', error?.message)
      // ช่วยดีบัก: ชี้ให้เช็ค CORS ใน backend
      // - settings.py: CORS_ALLOWED_ORIGINS ต้องมี http://localhost:3002
      // - CorsMiddleware ต้องอยู่ก่อน CommonMiddleware
    }

    return Promise.reject(error)
  }
)

export default api
